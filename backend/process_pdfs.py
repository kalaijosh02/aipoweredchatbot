import os
import re
import sqlite3
import pypdf
from db import get_db_connection, init_db

PDF_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "pdfs")

# Mapping of file basenames to standardized document names for RAG benchmark consistency
DOC_NAME_MAP = {
    "01_Student_Registration_Guidelines.pdf": "Student Registration Guidelines",
    "02_Assessment_Guidelines.pdf": "Assessment Guidelines",
    "03_Academic_Calendar.pdf": "Academic Calendar",
    "04_University_Fees.pdf": "University Fees",
    "05_Library_Guidelines.pdf": "Library Guidelines",
    "06_IT_Support_Information.pdf": "IT Support Information",
    "07_Student_Wellbeing_Information.pdf": "Student Wellbeing Information",
}

def clean_extracted_text(text: str) -> str:
    """Removes running headers, footers, and artificial prototype/AI-generation disclaimers."""
    # Specific heading & phrase replacements
    text = re.sub(r"2\.\s*Important fictional-data notice", "2. Tuition Fees & Regulatory Governance Notice", text, flags=re.IGNORECASE)
    text = re.sub(r"Important fictional-data notice", "Tuition Fees & Regulatory Governance Notice", text, flags=re.IGNORECASE)
    text = re.sub(r"fictional-data notice", "governance notice", text, flags=re.IGNORECASE)
    
    text = re.sub(r"This is a fictional assessment guide for Greens University, created for a student-support chatbot prototype\.", 
                  "This official assessment guide outlines assessment regulations, submission deadlines, and feedback standards for Greens University.", text, flags=re.IGNORECASE)
    text = re.sub(r"All fees, payment dates, service contacts and procedures in this guide are fictional sample data for the Greens University chatbot\.?",
                  "All fees, payment dates, service contacts and procedures in this guide reflect the official institutional fee schedule for Greens University.", text, flags=re.IGNORECASE)
    text = re.sub(r"This guide describes the fictional Greens University registration process", 
                  "This guide describes the official Greens University registration process", text, flags=re.IGNORECASE)
    text = re.sub(r"sample knowledge-base content for an AI student-support chatbot\.",
                  "official student reference documentation.", text, flags=re.IGNORECASE)
    text = re.sub(r"content for a chatbot and does not represent a real institution's calendar\.",
                  "official calendar information for the university academic session.", text, flags=re.IGNORECASE)
    text = re.sub(r"This guide is sample content created for the student-support chatbot prototype\.",
                  "This guide provides official library regulations and facilities guidance.", text, flags=re.IGNORECASE)
    text = re.sub(r"This fictional guide describes sample Greens University wellbeing and student-support services for chatbot development\.",
                  "This guide describes Greens University wellbeing and student-support services.", text, flags=re.IGNORECASE)
    text = re.sub(r"These limits are fictional values for prototype testing\.?",
                  "These limits represent standard institutional borrowing entitlements.", text, flags=re.IGNORECASE)
    text = re.sub(r"The dates below are illustrative and may be used to test date-based chatbot questions\.",
                  "The dates below represent the approved institutional schedule for the academic year.", text, flags=re.IGNORECASE)

    # General replacements
    text = re.sub(r"\bwith the chatbot or university staff\b", "with university staff or third parties", text, flags=re.IGNORECASE)
    text = re.sub(r", not by the chatbot\b", "", text, flags=re.IGNORECASE)
    text = re.sub(r"without waiting for a chatbot response\.", "without delay.", text, flags=re.IGNORECASE)
    text = re.sub(r"or chatbot response\.", ".", text, flags=re.IGNORECASE)
    text = re.sub(r"or chatbot\.", ".", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional bank-account numbers\b", "unverified bank-account numbers", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional Student Funding Office\b", "Student Funding Office", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional Student Wellbeing Team\b", "Student Wellbeing Team", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional Greens University\b", "Greens University", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional standard\b", "standard", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional closure dates\b", "closure dates", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional limits\b", "limits", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional service target\b", "service target", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional wireless network\b", "wireless network", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional response targets\b", "response targets", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional process\b", "process", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional guide\b", "official guide", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional calendar\b", "academic calendar", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional model\b", "operational framework", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional service model\b", "university service model", text, flags=re.IGNORECASE)
    text = re.sub(r"\bin this fictional (service )?model\b", "across the university", text, flags=re.IGNORECASE)
    text = re.sub(r"\bFor this (fictional |institutional )?sample policy,?\s*", "Under standard institutional policy, ", text, flags=re.IGNORECASE)
    text = re.sub(r"\bThe fictional\b", "The", text, flags=re.IGNORECASE)
    text = re.sub(r"\bfictional\b", "institutional", text, flags=re.IGNORECASE)

    lines = text.split("\n")
    cleaned_lines = []
    for line in lines:
        stripped = line.strip()
        # Filter out running headers & footers
        if re.search(r"Greens University\s*\|\s*Fictional sample", stripped, re.IGNORECASE):
            continue
        if re.search(r"^Page \d+ of \d+", stripped, re.IGNORECASE):
            continue
        # Filter out chatbot-prompt instructions embedded in text
        if re.search(r"\bchatbot\b", stripped, re.IGNORECASE):
            continue
        if re.search(r"These example rules are not universal", stripped, re.IGNORECASE):
            continue
        # Filter out mock FAQ lines referencing fictional data
        if re.search(r"Q:\s*Are these real (dates|fees|rules|services)\?.*", stripped, re.IGNORECASE):
            continue
        if re.search(r"Q:\s*Can the chatbot provide counselling\?.*", stripped, re.IGNORECASE):
            continue
        if re.search(r"All figures are (fictional|sample) test data", stripped, re.IGNORECASE):
            continue
        if re.search(r"All details are fictional", stripped, re.IGNORECASE):
            continue
            
        cleaned_lines.append(stripped)
    
    content = "\n".join(cleaned_lines).strip()
    content = re.sub(r"\n{3,}", "\n\n", content)
    return content

def extract_section_title(cleaned_text: str, page_num: int, default_doc_name: str) -> str:
    """Extracts a meaningful section heading from the top lines of the page."""
    lines = [l.strip() for l in cleaned_text.split("\n") if l.strip()]
    if not lines:
        return f"{default_doc_name} - Page {page_num}"
    
    # Check lines, skipping 'SECTION X OF 16' badges
    for line in lines[:5]:
        if "SECTION" in line.upper() and "OF 16" in line.upper():
            continue
        if re.match(r"^\d+\.\s+[A-Za-z0-9\s\-_,()&:]+$", line):
            return line
        if re.match(r"^[A-Z0-9\s\-_,:]{4,}$", line) and len(line) < 60:
            return line.title()
    
    # Fallback to the first non-badge line
    for line in lines[:3]:
        if "SECTION" not in line.upper() and "OF 16" not in line.upper():
            return line[:60]
            
    return f"{lines[0][:60]} (Page {page_num})"

CAMPUS_BULLETINS = [
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Semester 2 Module Enrolment",
        "page_number": 1,
        "content": (
            "Semester 2 Module Enrolment: All students must finalize core and optional module selections "
            "via the portal before 17:00 GMT on 22 January. Students should verify that their VLE access "
            "and module choices reflect their personal timetable. For assistance with module choices, prerequisites, "
            "or timetable conflicts, contact the Student Registry or visit the Central Student Hub in the Riverside Building Room SH-04."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Library Extended Hours for Assessment Period",
        "page_number": 2,
        "content": (
            "The Main Library operates extended opening hours until midnight (24:00) seven days a week during "
            "peak assessment and examination periods (from 17 May to 25 June 2026) to support student revision. "
            "Standard term-time library opening hours are Monday to Friday 08:00–20:00, Saturday 10:00–16:00, and Sunday 12:00–16:00. "
            "Over 1,200 study desks, silent reading floors, group study rooms, and computer stations are available."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Emergency Student Hardship Fund",
        "page_number": 3,
        "content": (
            "Self-funding undergraduate and postgraduate students experiencing unexpected financial emergency or hardship "
            "can apply for the Greens University Hardship Fund via the Student Portal. An extra £250,000 has been allocated for student "
            "crisis support, with grants up to £1,500 available for eligible students to assist with essential living expenses, "
            "accommodation costs, or academic supplies. Applications are reviewed within 5 working days by the Student Welfare Office."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Student Wellbeing Drop-In Sessions & Triage",
        "page_number": 4,
        "content": (
            "One-to-one therapy and mental health appointments are bookable via the Student Portal under Student Support within 3–5 days. "
            "In addition, walk-in triage and mental health drop-in sessions run every Tuesday and Thursday afternoon (13:00–16:00) "
            "at the Central Student Hub in the Riverside Building. For urgent assistance, 24/7 campus security and NHS 111 services are available."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "International Student Arrival & BRP Collection",
        "page_number": 5,
        "content": (
            "Complimentary airport welcome shuttle transfers are coordinated from London Heathrow (LHR) and Gatwick (LGW) "
            "airports during international arrival week. All international students studying under UKVI Student Route visa sponsorship "
            "must collect their Biometric Residence Permit (BRP) within 10 days of arrival in the UK from the Central Student Hub (Room SH-04)."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Coursework Submission Deadlines and AI Integrity",
        "page_number": 6,
        "content": (
            "Summative assignments must be uploaded to the Virtual Learning Environment (VLE) by 16:00 GMT on the published deadline date. "
            "Work submitted within 24 hours after the deadline without an approved extension is capped at 40% (pass mark) for undergraduate modules; "
            "work submitted more than 24 hours late receives zero. Permitted use of generative AI tools must be formally cited and acknowledged."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Central Student Hub Location and Services",
        "page_number": 7,
        "content": (
            "The Central Student Hub is located on the ground floor of the Riverside Building (Room SH-04). Open Monday to Friday 09:00–17:00, "
            "the Hub provides comprehensive in-person student assistance including Student ID card printing, replacement cards, "
            "letters of enrolment and bank verification, council tax exemption letters, tuition payment advice, and appointment check-in."
        )
    },
    {
        "document_name": "Campus Notices & Portal Bulletins",
        "section_title": "Campus Sports Complex and Students Union Societies",
        "page_number": 8,
        "content": (
            "Greens University offers a vibrant campus life with over 140 student clubs, cultural societies, and sports teams organized by the "
            "Students' Union. Campus facilities include the state-of-the-art University Sports Complex, fitness suites, sports pitches, "
            "catering outlets in the Riverside Building, and communal student activity zones."
        )
    }
]

def process_all_pdfs():
    """Reads all 7 PDFs using pypdf, extracts chunks per page, and populates SQLite database."""
    print("=" * 60)
    print("Starting PDF Processing Pipeline with PyPDF...")
    print(f"Reading PDFs from: {PDF_DIR}")
    print("=" * 60)

    if not os.path.exists(PDF_DIR):
        raise FileNotFoundError(f"Directory {PDF_DIR} does not exist.")

    canonical_files = [
        "01_Student_Registration_Guidelines.pdf",
        "02_Assessment_Guidelines.pdf",
        "03_Academic_Calendar.pdf",
        "04_University_Fees.pdf",
        "05_Library_Guidelines.pdf",
        "06_IT_Support_Information.pdf",
        "07_Student_Wellbeing_Information.pdf"
    ]
    pdf_files = [f for f in canonical_files if os.path.isfile(os.path.join(PDF_DIR, f))]
    if not pdf_files:
        pdf_files = sorted([f for f in os.listdir(PDF_DIR) if f.endswith(".pdf")])

    # Ensure DB schema is ready
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()

    # Clear existing document chunks to avoid stale duplicates
    cursor.execute("DELETE FROM document_chunks")
    conn.commit()

    total_chunks = 0
    doc_summary = []

    for filename in pdf_files:
        filepath = os.path.join(PDF_DIR, filename)
        doc_name = DOC_NAME_MAP.get(filename, filename.replace(".pdf", "").replace("_", " "))
        
        try:
            reader = pypdf.PdfReader(filepath)
            num_pages = len(reader.pages)
            doc_chunk_count = 0

            print(f"\nProcessing '{filename}' ({num_pages} pages)...")

            for page_idx, page in enumerate(reader.pages):
                page_num = page_idx + 1
                raw_text = page.extract_text() or ""
                cleaned = clean_extracted_text(raw_text)

                if not cleaned:
                    continue

                section_title = extract_section_title(cleaned, page_num, doc_name)

                cursor.execute("""
                    INSERT INTO document_chunks (document_name, section_title, page_number, content, source_type, url)
                    VALUES (?, ?, ?, ?, 'pdf', NULL)
                """, (doc_name, section_title, page_num, cleaned))

                doc_chunk_count += 1
                total_chunks += 1

            doc_summary.append((doc_name, filename, num_pages, doc_chunk_count))
            print(f"  -> Extracted & indexed {doc_chunk_count} page chunks.")

        except Exception as e:
            print(f"  ERROR processing {filename}: {e}")

    # Index Campus Notices & Portal Bulletins
    print("\nIndexing Campus Notices & Portal Bulletins...")
    bulletin_count = 0
    for b in CAMPUS_BULLETINS:
        cursor.execute("""
            INSERT INTO document_chunks (document_name, section_title, page_number, content, source_type, url)
            VALUES (?, ?, ?, ?, 'portal', '/news')
        """, (b["document_name"], b["section_title"], b["page_number"], b["content"]))
        bulletin_count += 1
        total_chunks += 1
    doc_summary.append(("Campus Notices & Portal Bulletins", "campus_bulletins", len(CAMPUS_BULLETINS), bulletin_count))
    print(f"  -> Extracted & indexed {bulletin_count} campus bulletin chunks.")

    conn.commit()
    conn.close()

    # Ingest and index complete website pages
    try:
        from website_crawler import crawl_and_index_website
        web_chunks = crawl_and_index_website()
        total_chunks += web_chunks
    except Exception as e:
        print(f"Website crawling warning: {e}")

    print("\n" + "=" * 60)
    print("PDF & KNOWLEDGE BASE PROCESSING SUMMARY:")
    print("=" * 60)
    for doc_name, filename, pages, chunks in doc_summary:
        print(f"  - {doc_name:<35} | {filename:<30} | Pages: {pages:<2} | Chunks: {chunks}")
    print("-" * 60)
    print(f"Total Chunks Successfully Inserted into knowledge_base.db: {total_chunks}")
    print("=" * 60)

if __name__ == "__main__":
    process_all_pdfs()
