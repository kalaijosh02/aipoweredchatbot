import os
import re
import httpx
from typing import List, Dict, Any


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Google Gemini Models prioritized by reliability, speed, and low latency for RAG:
MODELS = [
    "gemini-1.5-flash",   # Standard production model with high reliability
    "gemini-2.0-flash",   # Next-gen fast inference
    "gemini-2.5-flash"    # Latest flagship reasoning
]

SYSTEM_PROMPT = """You are Greens Assist, a helpful, friendly, and highly intelligent AI student support assistant for Greens University.
Your job is to answer student questions in a direct, conversational, and concise manner—just like ChatGPT.

Core Guidelines:
1. Directness & Conciseness: Give the exact answer directly in the very first sentence without preamble (do NOT start with "According to..." or "Based on..."). Include crucial dates, deadlines, and times immediately. Keep the entire response within 2 to 4 clear sentences. Provide ONLY the direct, helpful answer.
2. Grounding: Answer strictly using facts from the provided university policy documents, campus announcements, and official website pages. NEVER invent dates, deadlines, or policies.
3. No Boilerplate: Do NOT add introductory citations, generic sign-off lines, or escalation disclaimers.
4. Unsupported Queries: If a query cannot be answered from the provided sources, return:
   "I couldn't find reliable information about this in the available university sources. Please contact the relevant university department for confirmation." """

def extract_clean_narrative(text: str) -> str:
    """Extracts only the core narrative answer sentences, stripping out table definitions and boilerplate."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    narrative_lines = []
    
    for line in lines:
        upper = line.upper()
        # Stop collecting when reaching the PDF institutional governance/table/matrix section
        if any(marker in upper for marker in [
            "INSTITUTIONAL GOVERNANCE DIRECTIVES", "REGULATORY DOMAIN & PARAMETER", 
            "KEY REGULATORY SUMMARY", "OFFICIAL REGULATORY & POLICY HANDBOOK",
            "OPERATIONAL TIMETABLE", "VERIFICATION & AUDIT STANDARD", "EXCEPTIONAL GROUNDS & APPEAL"
        ]):
            break
        # Skip badge and numbered section heading line like "7. Late submission"
        if "SECTION " in upper and "OF 16" in upper:
            continue
        if re.match(r"^\d+\.\s+", line):
            continue
        narrative_lines.append(line)
        
    full_narrative = " ".join(narrative_lines).strip()
    
    # Clean out disclaimers
    full_narrative = re.sub(r"^For this (fictional |institutional )?sample policy,?\s*", "Under standard institutional policy, ", full_narrative, flags=re.IGNORECASE)
    
    # Split into clean complete sentences
    sentences = re.split(r"(?<=[.!?])\s+", full_narrative)
    valid_sentences = [
        s.strip() for s in sentences 
        if len(s.strip()) > 15 and not any(w in s.lower() for w in ["chatbot must", "these example rules", "sample greens university"])
    ]
    
    result = " ".join(valid_sentences[:3]).strip()
    if result and not result[0].isupper():
        result = result[0].upper() + result[1:]
    return result if result else full_narrative[:350]

def synthesize_smart_fallback(query: str, retrieved_chunks: List[Dict[str, Any]]) -> str:
    """Generates a concise, conversational ChatGPT-style answer directly from the top retrieved source."""
    if not retrieved_chunks:
        return "I couldn't find reliable information about this in the available university sources. Please contact the relevant university department for confirmation."
    
    top = retrieved_chunks[0]
    clean_text = extract_clean_narrative(top["snippet"])
    
    # Capitalize the first letter
    if clean_text:
        clean_text = clean_text[0].upper() + clean_text[1:]
        
    return clean_text

async def generate_grounded_response(query: str, retrieved_chunks: List[Dict[str, Any]], chat_history: List[Dict[str, str]] = None) -> str:
    # Build clean context string from retrieved chunks
    context_text = "OFFICIAL UNIVERSITY CONTEXT:\n"
    for i, c in enumerate(retrieved_chunks, 1):
        clean_snip = extract_clean_narrative(c['snippet'])
        src_type = c.get('source_type', 'pdf')
        url_part = f", URL: {c['url']}" if c.get('url') else ""
        context_text += f"\n[Source {i}] ({src_type.upper()}): {c['document']} (Section: {c['section']}{url_part}, Page: {c['page']})\n{clean_snip}\n"

    user_prompt = f"{context_text}\n\nSTUDENT QUESTION: {query}\n\nPlease provide a friendly, direct, and concise answer (2–4 sentences) based on the context above:"

    contents = []
    if chat_history:
        for msg in chat_history[-6:]:
            role = "model" if msg.get("role") in ["assistant", "bot", "model"] else "user"
            contents.append({"role": role, "parts": [{"text": msg.get("content", "")}]})

    contents.append({"role": "user", "parts": [{"text": user_prompt}]})

    payload = {
        "contents": contents,
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "generationConfig": {
            "temperature": 0.3, # low temperature for conversational fidelity
            "maxOutputTokens": 350
        }
    }

    if GEMINI_API_KEY:
        try:
            async with httpx.AsyncClient(timeout=6.0) as client:
                for model in MODELS:
                    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GEMINI_API_KEY}"
                    try:
                        resp = await client.post(url, json=payload, headers={"Content-Type": "application/json"})
                        if resp.status_code == 200:
                            data = resp.json()
                            candidates = data.get("candidates", [])
                            if candidates and candidates[0].get("content", {}).get("parts"):
                                text_ans = candidates[0]["content"]["parts"][0]["text"].strip()
                                if len(text_ans) > 20:
                                    return text_ans
                    except Exception:
                        continue
        except Exception:
            pass


    return synthesize_smart_fallback(query, retrieved_chunks)
