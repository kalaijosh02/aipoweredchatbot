# Greens Assist: AI-Powered Student Support Chatbot & RAG Architecture

## 1. System Overview

**Greens Assist** is a full-stack Retrieval-Augmented Generation (RAG) conversational agent engineered for Greens University. The system delivers accurate, policy-grounded student guidance from verified institutional publications and live website pages with deterministic zero-hallucination refusal safeguards.

---

## 2. System Architecture

The application implements a decoupled, high-performance client-server architecture:

```
[ Student / User Interface ]
           │
           ▼
[ React 19 + TypeScript + Vite SPA ]
           │  (REST API / JSON)
           ▼
[ FastAPI High-Performance Backend (port 8888) ]
           │
     ┌─────┴────────────────────────────────┐
     ▼                                      ▼
[ Custom TF-IDF Vector Engine ]    [ SQLite Database ]
     │ (Morphological Stemming,      (137 Chunks,
     │  Cosine Similarity Scoring)    Attribution Lineage)
     │
     ▼ (Top-K Grounding Context)
[ Google Gemini Flash API ]
     │ (Cascade: 2.5-flash ➔ 2.0-flash ➔ 1.5-flash)
     │ (Zero-Downtime Local Fallback)
     ▼
[ Grounded, Attributed Natural Language Answer ]
```

---

## 3. Project Directory Structure

```
kalai/
├── backend/                        # Backend Application Source
│   ├── db.py                       # SQLite connection and schema initialization
│   ├── gemini.py                   # Multi-tier Gemini API client & local fallback
│   ├── generate_pdfs.py            # Authoritative 16-page A4 PDF generator
│   ├── main.py                     # FastAPI application endpoints & routing
│   ├── process_pdfs.py             # PyPDF text extraction & chunk indexing
│   ├── retrieval.py                # Custom TF-IDF & Cosine Similarity vector engine
│   └── website_crawler.py          # Live website crawler and content ingestion
├── data/
│   └── pdfs/                       # 7 Official 16-page university policy PDFs
├── frontend/                       # Modern React + TypeScript Web Application
│   ├── dist/                       # Compiled production web assets
│   ├── src/
│   │   ├── components/             # Modular UI views (Home, International, Services, etc.)
│   │   ├── App.tsx                 # Root application component & routing
│   │   ├── App.css                 # Comprehensive university design system
│   │   └── types.ts                # TypeScript interfaces and contracts
│   ├── package.json                # Frontend package dependencies
│   └── vite.config.ts              # Vite build configuration
├── evaluate.py                     # Independent CLI evaluation benchmark (10 test cases)
├── knowledge_base.db               # SQLite database with 137 indexed policy chunks
└── README.md                       # Academic project documentation
```

---

## 4. Knowledge Base & Document Catalog

The knowledge base is constructed from verified institutional publications and live campus resources:

| # | Document Title | Domain | Pages | Chunks |
| :-: | :--- | :--- | :-: | :-: |
| 1 | `01_Student_Registration_Guidelines.pdf` | Enrolment, Identity Verification & IDs | 16 | 16 |
| 2 | `02_Assessment_Guidelines.pdf` | Deadlines, 5% Daily Late Penalties & AI Ethics | 16 | 16 |
| 3 | `03_Academic_Calendar.pdf` | Semester Dates, Vacations & Exam Blocks | 16 | 16 |
| 4 | `04_University_Fees.pdf` | 3-Stage Instalments, Gateways & Hardship | 16 | 16 |
| 5 | `05_Library_Guidelines.pdf` | Midnight (24:00) Exam Access & 20-Book Loans | 16 | 16 |
| 6 | `06_IT_Support_Information.pdf` | Account SSPR, MFA & Greens-Secure Wi-Fi | 16 | 16 |
| 7 | `07_Student_Wellbeing_Information.pdf` | Drop-In Triage, Counselling & Disability RAPs | 16 | 16 |
| 8 | `Campus Notices & Portal Bulletins` | Live Announcements & Hardship Updates | — | 8 |
| 9 | `Live University Website Pages` | Services, News, Calendar, International, Home | — | 17 |
| **Total** | **Official Publications & Live Website** | **Comprehensive Institutional Coverage** | **112+** | **137** |

---

## 5. How to Run the System

### Prerequisites
* Python 3.10+ (tested on Python 3.11)
* Node.js 18+

### Installation
### Launching the Application

#### Terminal 1: Backend Server (FastAPI on Port 8888)
```bash
cd backend
pip install fastapi uvicorn reportlab pypdf httpx

uvicorn main:app --host 0.0.0.0 --port 8888 --reload
```


#### Terminal 2: Frontend Server (Vite on Port 1000)
```bash
cd frontend
npm install
npm run host
```
* **Frontend Web Application**: [http://localhost:1000](http://localhost:1000)
* **Mobile / LAN Wi-Fi Access**: `http://<host-ip>:1000`

---

## 6. Technology Stack

* **Language**: Python 3.11, TypeScript 5.8
* **Web Framework**: FastAPI (ASGI), Starlette, Uvicorn
* **Information Retrieval**: Custom TF-IDF Vectorizer, Cosine Similarity, Porter-style Stemming
* **Generative AI**: Google Gemini 2.5 Flash / 2.0 Flash / 1.5 Flash
* **Document Processing**: PyPDF 7.0, ReportLab 5.1
* **Database**: SQLite 3 (WAL mode)
* **Frontend**: React 19, Lucide React Icons, Vite 8.3
* **Styling**: Vanilla CSS3 Custom Properties (Greens Institutional Design System)
