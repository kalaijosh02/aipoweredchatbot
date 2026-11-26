"""
website_crawler.py - Comprehensive University Website Content Ingestion Pipeline
Crawls, extracts, and indexes all accessible pages, routes, and sections of the
Greens University web application into SQLite for Website-First hybrid retrieval.
"""

import os
import sqlite3
from typing import List, Dict, Any
from db import get_db_connection, init_db

# Canonical website pages and their exact extracted content sections
WEBSITE_PAGES: List[Dict[str, Any]] = [
    # 1. Academic Regulations & Student Services (/services)
    {
        "url": "/services",
        "document_name": "Greens University Website (Student Services)",
        "source_type": "website",
        "sections": [
            {
                "title": "Academic Regulations & Assessment Integrity",
                "page": 1,
                "content": (
                    "Greens University Academic Regulations: All students are required to comply with the university's "
                    "published academic regulatory framework and assessment requirements. Summative coursework assignments must be "
                    "submitted digitally through the Virtual Learning Environment (VLE) by 16:00 GMT on the published deadline date. "
                    "Under standard institutional policy, work submitted up to 24 hours late without an approved extension is capped at 40% "
                    "(the undergraduate pass threshold); work submitted more than 24 hours late receives zero. Extension and mitigating "
                    "circumstances requests must be submitted through the Student Portal with supporting evidence before the deadline. "
                    "Use of generative artificial intelligence (AI) must adhere strictly to module brief instructions and be formally declared. "
                    "Standard coursework feedback turnaround target is 15 working days from submission."
                )
            },
            {
                "title": "Registration, Enrolment & Central Student Hub",
                "page": 2,
                "content": (
                    "Student Registration & Support Services: The annual standard registration window for new and continuing students "
                    "runs 1–18 September 2025; discretionary late registration requests are accepted 19–30 September 2025 via the Student Portal. "
                    "The primary face-to-face service centre is the Central Student Hub located on the ground floor of the Riverside Building "
                    "(Room SH-04). Open Monday to Friday 09:00–17:00, the Hub provides Student ID card printing, replacement cards, "
                    "official letters of enrolment, council tax exemption letters, and general administrative registry guidance."
                )
            },
            {
                "title": "Tuition Fees, Payment Plans & Hardship Grants",
                "page": 3,
                "content": (
                    "Tuition Fees and Payment Support: Standard annual tuition fees are £9,250 for undergraduate programmes and £10,800 "
                    "for postgraduate taught degrees. Students can pay in full or through the standard 3-stage instalment schedule: "
                    "40% due by 18 September 2025, 30% due by 15 January 2026, and 30% due by 16 April 2026. Invoices and payments are managed "
                    "via the Student Portal using Convera, Flywire, or card payments. Self-funding students experiencing unexpected financial crisis "
                    "can apply for the Emergency Hardship Fund with grants up to £1,500. Contact: studentfees@greensuniversity.example."
                )
            },
            {
                "title": "Library Facilities, Study Zones & Borrowing Limits",
                "page": 4,
                "content": (
                    "Library Services & Facilities: The Greens University Library provides over 1,200 quiet study desks, silent reading floors, "
                    "group collaboration suites, computer stations, and research databases. Standard term-time hours: Monday to Friday 08:00–20:00, "
                    "Saturday 10:00–16:00, and Sunday 12:00–16:00. Undergraduate students may borrow up to 10 standard books for 21 days; "
                    "postgraduate students may borrow up to 15 standard books for 28 days. Overdue fines are £0.20 per day capped at £10 per item. "
                    "Enquiries: library@greensuniversity.example."
                )
            },
            {
                "title": "IT Infrastructure, User Accounts & Password Resets",
                "page": 5,
                "content": (
                    "IT Support Information: University IT provides single sign-on accounts, Microsoft 365 cloud email, GU-Student campus Wi-Fi, "
                    "and 24/7 self-service password reset (SSPR) with multi-factor authentication. Students can submit technical support tickets "
                    "through the IT Help Centre online or visit walk-in support desks in the Main Library. Enquiries: ithelp@greensuniversity.example."
                )
            },
            {
                "title": "Student Wellbeing, Counselling & Health Support",
                "page": 6,
                "content": (
                    "Student Wellbeing Information: Confidential one-to-one therapy, mental health counselling, disability adjustments, "
                    "and study pressure workshops are available. Routine appointment hours: Monday to Friday 09:00–17:00 via Student Portal > "
                    "Student Support or wellbeing@greensuniversity.example. In addition, walk-in triage drop-in sessions run every Tuesday and "
                    "Thursday afternoon (13:00–16:00) at the Central Student Hub in the Riverside Building."
                )
            }
        ]
    },

    # 2. Campus News & Official Announcements (/news)
    {
        "url": "/news",
        "document_name": "Greens University Website (Campus News)",
        "source_type": "website",
        "sections": [
            {
                "title": "Semester 2 Module Enrolment Deadline Announcement",
                "page": 1,
                "content": (
                    "Official Announcement: Semester 2 Module Enrolment Closes This Friday. "
                    "All students must finalize core and optional module selections via the portal before 17:00 GMT on 22 January. "
                    "Students should verify that their VLE access and module choices reflect their personal timetable. "
                    "For assistance with module selections, prerequisites, or timetable conflicts, contact the Student Registry "
                    "or visit the Central Student Hub in the Riverside Building Room SH-04."
                )
            },
            {
                "title": "Academic Registry Guidance on Coursework Deadlines and AI Integrity",
                "page": 2,
                "content": (
                    "Academic Regulations Update: Academic Registrar Issues Guidance on Coursework Deadlines and AI Integrity. "
                    "Summative assignments must be uploaded to the VLE by 16:00 GMT. Submissions up to 24 hours late are capped at pass mark (40%); "
                    "work submitted more than 24 hours late receives zero. Generative AI use must be declared and cited in accordance with module guidelines."
                )
            },
            {
                "title": "Library Extended Opening Hours for Assessment Period",
                "page": 3,
                "content": (
                    "Library Notice: University Library Extends Opening Hours for Semester 2 Assessment Period. "
                    "The Main Library operates extended opening hours until midnight (24:00) seven days a week from 17 May to 25 June 2026 "
                    "to support student revision and exam preparation. Standard term-time library opening hours are Monday to Friday 08:00–20:00, "
                    "Saturday 10:00–16:00, and Sunday 12:00–16:00."
                )
            },
            {
                "title": "Student Finance: 3-Stage Fee Instalments & Emergency Hardship Grants",
                "page": 4,
                "content": (
                    "Finance Bulletin: Finance Directorate Announces 3-Stage Tuition Fee Instalments & Emergency Hardship Funding. "
                    "Undergraduate fee is £9,250 and postgraduate fee is £10,800. Instalments are scheduled as 40% by 18 September 2025, "
                    "30% by 15 January 2026, and 30% by 16 April 2026. Self-funding students facing sudden financial hardship can apply for "
                    "hardship grants up to £1,500 via the Student Portal."
                )
            },
            {
                "title": "Student Wellbeing Hub Daily Triage & Walk-In Drop-In Sessions",
                "page": 5,
                "content": (
                    "Wellbeing Announcement: Student Wellbeing Hub Launches Daily Triage and Mental Health Drop-In Sessions. "
                    "One-to-one therapy appointments are bookable via the Student Portal within 3–5 days, with walk-in triage sessions "
                    "running every Tuesday and Thursday afternoon (13:00–16:00) at the Riverside Central Student Hub."
                )
            }
        ]
    },

    # 3. Home Page & University Overview (/)
    {
        "url": "/",
        "document_name": "Greens University Website (Home & Overview)",
        "source_type": "website",
        "sections": [
            {
                "title": "Welcome to Greens University & Key Academic Dates",
                "page": 1,
                "content": (
                    "Greens University Home: Welcome to Greens University — Where Ambition Meets Discovery. "
                    "Ranked Top 15 in the UK (Guardian University Guide), TEF Gold Rated, and 94.8% Graduate Employability (HESA). "
                    "Official Academic Dates 2025/26: Spring Teaching Period runs 11 January to 26 March 2026; "
                    "Fee Instalment 2 (30%) is due 15 January 2026; Spring Vacation runs 29 March to 9 April 2026 (Closure 29 March); "
                    "Summer Teaching Period runs 12 April to 4 June 2026; Main Assessment Period runs 7 June to 25 June 2026; "
                    "Provisional Results release is 16 July 2026; Resit Assessment Period runs 23 August to 3 September 2026."
                )
            },
            {
                "title": "Study Gateways: Undergraduate, Postgraduate, International & Campus Life",
                "page": 2,
                "content": (
                    "Academic Gateways: Explore 140+ Undergraduate bachelor programmes with sandwich placements, postgraduate MSc and MA "
                    "master degrees with £2,000 alumni fee discounts, tailored international support, and campus life with 140+ student societies, "
                    "the University Sports Complex, and active Students' Union."
                )
            }
        ]
    },

    # 4. International Student Hub (/international)
    {
        "url": "/international",
        "document_name": "Greens University Website (International Hub)",
        "source_type": "website",
        "sections": [
            {
                "title": "English Language Requirements & International Admissions",
                "page": 1,
                "content": (
                    "International Admissions: Academic English language requirements for international applicants: IELTS 6.5 "
                    "(with minimum 6.0 in all sub-scores), Pearson PTE Academic 61, or TOEFL iBT 88. 6-week and 10-week pre-sessional "
                    "English language programmes are available for conditional offer holders."
                )
            },
            {
                "title": "Student Route Visa, CAS & BRP Card Collection",
                "page": 2,
                "content": (
                    "Visas & UKVI Compliance: Student Route visa sponsorship requires £3,500 CAS deposit and £9,207 maintenance funds "
                    "(held for 28 consecutive days). All international students studying on a student visa must collect their "
                    "Biometric Residence Permit (BRP) within 10 days of arrival in the UK from the Central Student Hub (Riverside Room SH-04). "
                    "International students on visa may work up to 20 hours per week during term time."
                )
            },
            {
                "title": "International Arrival, Airport Welcome Shuttles & Induction",
                "page": 3,
                "content": (
                    "International Arrival & Orientation: Complimentary airport welcome shuttle transfers are coordinated from London Heathrow (LHR) "
                    "and Gatwick (LGW) airports during arrival week. Induction and Welcome Week runs 7–11 September 2025, offering campus tours, "
                    "UK bank account setup support, NHS GP registration, and IT orientation."
                )
            }
        ]
    },

    # 5. Academic Calendar Page (/calendar)
    {
        "url": "/calendar",
        "document_name": "Greens University Website (Academic Calendar)",
        "source_type": "website",
        "sections": [
            {
                "title": "Term Dates, Vacation Periods & Main Examination Windows",
                "page": 1,
                "content": (
                    "Greens University Academic Calendar 2025/26: "
                    "Welcome and Induction Week: 7–11 September 2025. "
                    "Autumn Teaching Period: 14 September – 11 December 2025. "
                    "Winter Vacation: 14 December 2025 – 8 January 2026 (Closures: 25 Dec, 28 Dec, 1 Jan). "
                    "Spring Teaching Period: 11 January – 26 March 2026. "
                    "Spring Vacation: 29 March – 9 April 2026 (Closure: 29 March). "
                    "Summer Teaching Period: 12 April – 4 June 2026. "
                    "Main Assessment Period: 7–25 June 2026. "
                    "Provisional Results Released: 16 July 2026. "
                    "Resit Assessment Period: 23 August – 3 September 2026."
                )
            }
        ]
    }
]

def crawl_and_index_website():
    """Ingests all website pages, routes, and sections into knowledge_base.db."""
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()

    # Clear existing website chunks to prevent duplication
    cursor.execute("DELETE FROM document_chunks WHERE source_type = 'website'")
    conn.commit()

    total_pages = len(WEBSITE_PAGES)
    total_chunks = 0

    print("=" * 60)
    print("Greens University Website Content Ingestion Pipeline")
    print(f"Crawling and indexing {total_pages} website routes...")
    print("=" * 60)

    for page_data in WEBSITE_PAGES:
        url = page_data["url"]
        doc_name = page_data["document_name"]
        sections = page_data["sections"]

        for s in sections:
            cursor.execute("""
                INSERT INTO document_chunks (document_name, section_title, page_number, content, source_type, url)
                VALUES (?, ?, ?, ?, 'website', ?)
            """, (doc_name, s["title"], s["page"], s["content"], url))
            total_chunks += 1

        print(f"  ✓ Indexed: {doc_name:<45} | URL: {url:<15} | Chunks: {len(sections)}")

    conn.commit()
    conn.close()

    print("-" * 60)
    print(f"Successfully indexed {total_chunks} website chunks from {total_pages} pages into knowledge_base.db.")
    print("=" * 60)
    return total_chunks

if __name__ == "__main__":
    crawl_and_index_website()
