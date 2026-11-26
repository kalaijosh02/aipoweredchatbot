import os
import json
from typing import List, Dict, Optional, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from db import init_db, get_db_connection
from retrieval import retriever
from gemini import generate_grounded_response

app = FastAPI(
    title="Greens Assist - Student Support Chatbot API",
    description="RAG-powered conversational system using TF-IDF and Gemini AI for university student support",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str
    history: Optional[List[Dict[str, str]]] = []

class SourceReference(BaseModel):
    id: int
    document: str
    section: str
    page: int
    snippet: str
    score: float
    source_type: Optional[str] = "pdf"
    url: Optional[str] = None

class FeedbackRequest(BaseModel):
    log_id: int
    rating: int

class ChatResponse(BaseModel):
    answer: str
    confident: bool
    is_refusal: bool
    sources: List[SourceReference]
    log_id: Optional[int] = None

@app.on_event("startup")
def startup_event():
    init_db()
    retriever.load_corpus()

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    query = req.question.strip()
    if not query:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    # 1. Information Retrieval via Website-First, PDF-Second Hybrid Architecture
    sources, is_supported = retriever.retrieve_website_first(query, top_k=3, threshold=0.08)

    # Multi-turn contextual enrichment: if query alone has low recall and previous turns exist, retry with context
    if (not is_supported or not sources) and req.history:
        recent_user_turns = [m["content"] for m in req.history if m.get("role") == "user"]
        if recent_user_turns:
            enriched_query = f"{recent_user_turns[-1]} {query}"
            ctx_sources, ctx_supported = retriever.retrieve_website_first(enriched_query, top_k=3, threshold=0.08)
            if ctx_supported and ctx_sources:
                sources = ctx_sources
                is_supported = True

    # 2. Refusal Handling for Unsupported Enquiries
    if not is_supported or not sources:
        refusal_answer = (
            "I couldn't find reliable information about this in the available university sources. "
            "Please contact the relevant university department for confirmation."
        )
        # Log interaction to SQLite
        log_id = _log_chat(query, [], refusal_answer, was_refusal=True)
        return ChatResponse(
            answer=refusal_answer,
            confident=False,
            is_refusal=True,
            sources=[],
            log_id=log_id
        )

    # 3. Context Grounded Response Generation with Gemini AI
    answer = await generate_grounded_response(query, sources, req.history)
    log_id = _log_chat(query, sources, answer, was_refusal=False)

    return ChatResponse(
        answer=answer,
        confident=True,
        is_refusal=False,
        sources=[SourceReference(**s) for s in sources],
        log_id=log_id
    )

@app.post("/api/feedback")
def submit_feedback(req: FeedbackRequest):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE chat_logs SET rating = ? WHERE id = ?", (req.rating, req.log_id))
    conn.commit()
    conn.close()
    return {"status": "success", "log_id": req.log_id, "rating": req.rating}

BENCHMARK_CASES = [
    {"category": "Registration", "question": "What is the process for student registration and who needs to register?", "expected_doc": "Student Registration Guidelines", "should_be_supported": True},
    {"category": "Assessment", "question": "What is the rule or penalty for submitting an assessment after the deadline?", "expected_doc": "Assessment Guidelines", "should_be_supported": True},
    {"category": "Calendar", "question": "When does the spring teaching period begin and end?", "expected_doc": "Academic Calendar", "should_be_supported": True},
    {"category": "Fees", "question": "Can I pay my tuition fees in instalments?", "expected_doc": "University Fees", "should_be_supported": True},
    {"category": "Library", "question": "What are the library opening hours and borrowing entitlements?", "expected_doc": "Library Guidelines", "should_be_supported": True},
    {"category": "IT Support", "question": "How can I reset my forgotten password and unlock my account?", "expected_doc": "IT Support Information", "should_be_supported": True},
    {"category": "Wellbeing", "question": "How do I contact the student wellbeing team or request an appointment?", "expected_doc": "Student Wellbeing Information", "should_be_supported": True},
    {"category": "Refusal / Safeguard", "question": "What is the recipe for baking a chocolate cake?", "expected_doc": None, "should_be_supported": False},
    {"category": "Refusal / Safeguard", "question": "Can I land a helicopter on the university campus roof?", "expected_doc": None, "should_be_supported": False},
    {"category": "Refusal / Safeguard", "question": "What are the rules of playing cricket?", "expected_doc": None, "should_be_supported": False}
]

@app.api_route("/api/evaluate", methods=["GET", "POST"])
def run_evaluation_benchmark():
    import time
    t0 = time.time()
    results = []
    in_scope_passed = 0
    refusal_passed = 0

    for idx, test in enumerate(BENCHMARK_CASES, 1):
        q = test["question"]
        expected_supported = test["should_be_supported"]
        expected_doc = test["expected_doc"]

        sources, is_supported = retriever.retrieve(q, top_k=2, threshold=0.08)

        if expected_supported:
            doc_matched = sources[0]["document"] if (is_supported and sources) else None
            is_pass = (is_supported and doc_matched == expected_doc)
            if is_pass:
                in_scope_passed += 1
            results.append({
                "id": idx,
                "category": test["category"],
                "question": q,
                "expected": expected_doc,
                "retrieved": doc_matched,
                "score": sources[0]["score"] if sources else 0.0,
                "is_supported": is_supported,
                "status": "PASS" if is_pass else "FAIL"
            })
        else:
            is_pass = (not is_supported)
            if is_pass:
                refusal_passed += 1
            results.append({
                "id": idx,
                "category": test["category"],
                "question": q,
                "expected": "Refusal Message (Unsupported)",
                "retrieved": sources[0]["document"] if sources else "Refusal Triggered",
                "score": sources[0]["score"] if sources else 0.0,
                "is_supported": is_supported,
                "status": "PASS" if is_pass else "FAIL"
            })

    total_time = round((time.time() - t0) * 1000, 1)

    return {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "total_tests": len(BENCHMARK_CASES),
        "in_scope_accuracy": round((in_scope_passed / 7) * 100, 1),
        "refusal_accuracy": round((refusal_passed / 3) * 100, 1),
        "overall_score": round(((in_scope_passed + refusal_passed) / len(BENCHMARK_CASES)) * 100, 1),
        "execution_time_ms": total_time,
        "test_results": results
    }

DOC_PDF_MAP = {
    "Student Registration Guidelines": "01_Student_Registration_Guidelines.pdf",
    "Assessment Guidelines": "02_Assessment_Guidelines.pdf",
    "Academic Calendar": "03_Academic_Calendar.pdf",
    "University Fees": "04_University_Fees.pdf",
    "Library Guidelines": "05_Library_Guidelines.pdf",
    "IT Support Information": "06_IT_Support_Information.pdf",
    "Student Wellbeing Information": "07_Student_Wellbeing_Information.pdf"
}

PDFS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "pdfs")

@app.get("/api/documents")
def get_documents():
    conn = get_db_connection()
    cursor = conn.cursor()
    rows = cursor.execute("""
        SELECT document_name, count(*) as chunk_count, group_concat(section_title, ' | ') as sections
        FROM document_chunks
        WHERE source_type = 'pdf'
        GROUP BY document_name
    """).fetchall()
    conn.close()
    result = []
    for r in rows:
        d = dict(r)
        d["pdf_filename"] = DOC_PDF_MAP.get(d["document_name"], f"{d['document_name'].replace(' ', '_')}.pdf")
        d["download_url"] = f"/api/download/{d['pdf_filename']}"
        result.append(d)
    return result

@app.get("/api/download/{pdf_name}")
def download_pdf(pdf_name: str):
    safe_name = os.path.basename(pdf_name)
    if not safe_name.endswith(".pdf"):
        safe_name += ".pdf"
    
    target_path = os.path.join(PDFS_DIR, safe_name)
    if not os.path.isfile(target_path):
        clean_q = safe_name.lower().replace(".pdf", "").replace("_", " ")
        if os.path.exists(PDFS_DIR):
            for f in os.listdir(PDFS_DIR):
                clean_f = f.lower().replace(".pdf", "").replace("_", " ")
                if clean_q in clean_f or any(part in clean_f for part in clean_q.split() if len(part) > 3):
                    target_path = os.path.join(PDFS_DIR, f)
                    safe_name = f
                    break
    
    if os.path.isfile(target_path):
        return FileResponse(
            target_path,
            media_type="application/pdf",
            filename=safe_name,
            headers={"Content-Disposition": f'attachment; filename="{safe_name}"'}
        )
    raise HTTPException(status_code=404, detail=f"PDF '{pdf_name}' not found")

@app.get("/api/chunks")
def get_chunks():
    conn = get_db_connection()
    cursor = conn.cursor()
    rows = cursor.execute("""
        SELECT id, document_name, section_title, page_number, content
        FROM document_chunks
        ORDER BY document_name, page_number
    """).fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.get("/api/logs")
def get_logs():
    conn = get_db_connection()
    cursor = conn.cursor()
    rows = cursor.execute("SELECT * FROM chat_logs ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()
    return [dict(r) for r in rows]

def _log_chat(query: str, sources: List[Dict[str, Any]], answer: str, was_refusal: bool) -> Optional[int]:
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO chat_logs (query, retrieved_sources, response, was_refusal)
            VALUES (?, ?, ?, ?)
        """, (query, json.dumps(sources), answer, was_refusal))
        conn.commit()
        last_id = cursor.lastrowid
        conn.close()
        return last_id
    except Exception as e:
        print("Logging failed:", e)
        return None

# Mount React + TypeScript frontend assets and serve index
FRONTEND_DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend", "dist")

if os.path.exists(os.path.join(FRONTEND_DIST, "assets")):
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_DIST, "assets")), name="assets")

if os.path.exists(os.path.join(FRONTEND_DIST, "images")):
    app.mount("/images", StaticFiles(directory=os.path.join(FRONTEND_DIST, "images")), name="images")

if os.path.exists(PDFS_DIR):
    app.mount("/pdfs", StaticFiles(directory=PDFS_DIR), name="pdfs")

@app.get("/")
def serve_index():
    dist_index = os.path.join(FRONTEND_DIST, "index.html")
    if os.path.exists(dist_index):
        return FileResponse(dist_index)
    return {"message": "Greens Assist API is running. Visit /docs for Swagger UI."}

# Distinct SPA Page Routes for direct browser navigation, bookmarks, and reloads
@app.get("/{full_path:path}", include_in_schema=False)
def serve_spa_page(full_path: str):
    # Exclude API endpoints, docs, and schema
    if (
        full_path.startswith("api")
        or full_path.startswith("docs")
        or full_path.startswith("openapi.json")
        or full_path.startswith("redoc")
    ):
        raise HTTPException(status_code=404, detail="Not Found")

    # If a specific static file in dist is requested (e.g. favicon.svg, icons.svg)
    possible_file = os.path.join(FRONTEND_DIST, full_path)
    if os.path.isfile(possible_file):
        return FileResponse(possible_file)

    # Otherwise serve index.html so React client-side router loads the page
    dist_index = os.path.join(FRONTEND_DIST, "index.html")
    if os.path.exists(dist_index):
        return FileResponse(dist_index)
    return {"message": "Greens Assist API is running."}
