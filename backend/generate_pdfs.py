"""
generate_pdfs.py - Generates the 7 official Greens University 16-page synthetic PDF documents
using ReportLab with professional executive formatting, A4 paper size, balanced margins,
elegant running headers and footers, and structured callout boxes.
"""

import os
import shutil
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, HRFlowable, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas

PDF_OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "pdfs")
os.makedirs(PDF_OUTPUT_DIR, exist_ok=True)

class NumberedCanvas(canvas.Canvas):
    doc_title = "Official Policy Guidelines"

    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        self.saveState()
        w, h = A4
        margin = 46

        # Running Top Header on pages 2 through N
        if self._pageNumber > 1:
            self.setStrokeColor(colors.HexColor("#002147"))
            self.setLineWidth(0.75)
            self.line(margin, h - 36, w - margin, h - 36)
            
            self.setFont("Helvetica-Bold", 7.5)
            self.setFillColor(colors.HexColor("#002147"))
            self.drawString(margin, h - 30, "GREENS UNIVERSITY")
            
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#64748b"))
            self.drawString(margin + 98, h - 30, "·   OFFICIAL REGULATORY & POLICY HANDBOOK")
            
            self.setFont("Helvetica-Bold", 7.5)
            self.setFillColor(colors.HexColor("#475569"))
            self.drawRightString(w - margin, h - 30, getattr(self, "doc_title", "INSTITUTIONAL POLICY").upper())

        # Running Bottom Rule & Footer on all pages
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(margin, 38, w - margin, 38)
        
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(margin, 26, "Greens University · Academic Year 2025/2026 · Verified Institutional Standard")
        
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#002147"))
        self.drawRightString(w - margin, 26, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()

# The 7 Official Documents with all 16 pages
PDF_DOCUMENTS = [
    {
        "filename": "Student_Registration_Guidelines.pdf",
        "title": "Student Registration Guidelines",
        "subtitle": "Registration and Student Records | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. About this guide",
                "content": [
                    "This guide describes the fictional Greens University registration process for the 2025–2026 academic year. It is designed as sample knowledge-base content for an AI student-support chatbot. The university, dates, services, procedures and contact details are invented for project testing and must not be treated as real institutional policy.",
                    "Registration creates the university record that connects a student to a programme, modules, learning systems and student services. Completing registration is separate from accepting an offer of admission. A student should complete each required step and retain the confirmation reference."
                ]
            },
            {
                "title": "3. Who needs to register",
                "content": [
                    "New undergraduate and postgraduate students complete initial registration after accepting an offer and meeting the conditions stated in their admission communication. Continuing students complete annual re-registration so that their programme and module records remain current.",
                    "Students returning after an approved interruption, transferring programme, changing study mode or repeating modules should contact the Student Registry before submitting a standard registration form. Their record may need a manual review to ensure that the correct programme and fee status are displayed."
                ]
            },
            {
                "title": "4. Registration dates and deadlines",
                "content": [
                    "The fictional standard registration window is 1 September to 18 September 2025. Late registration requests may be submitted from 19 September to 30 September 2025. Requests received after 30 September require a decision from the Academic Registry and are not automatically accepted.",
                    "Students should not assume that a request has been approved merely because it has been submitted. The portal status and written decision are the authoritative indicators in this sample process. Programme-specific induction or attendance dates may be earlier than the final registration deadline."
                ]
            },
            {
                "title": "5. Before you begin",
                "content": [
                    "Prepare the student ID or application reference, access to the personal email account used during admission, proof of identity, qualification evidence and a recent passport-style photograph. International students should also review the document checklist included in their admission instructions.",
                    "Use a supported browser and a reliable internet connection. Save digital copies of documents in a readable format. Check that scans are complete, correctly oriented and not password protected. Do not send passwords, one-time codes or payment-card information to university staff."
                ]
            },
            {
                "title": "6. Accessing the Student Portal",
                "content": [
                    "Open the Student Portal using the link supplied in the admission email or the university's official student landing page. Enter the student ID and temporary password. On first access, the portal may ask the student to create a new password and set up multi-factor authentication.",
                    "If sign-in fails, check that the student ID has been entered without extra spaces and that the keyboard layout is correct. Use the password-reset link if needed. Repeated failed attempts may temporarily lock access; in that situation contact IT Support rather than creating another account."
                ]
            },
            {
                "title": "7. Completing personal information",
                "content": [
                    "Review the legal name, preferred name, date of birth, postal address, telephone number and personal email address displayed in the portal. The legal name should match the identity evidence supplied during admission. A preferred name may be recorded separately where the portal provides that option.",
                    "Enter an emergency contact and confirm that the contact details are current. Students should only provide information they are authorised to share. Changes to a legal name require supporting evidence and review by the Student Registry; ordinary address or telephone updates can be made through the Profile page."
                ]
            },
            {
                "title": "8. Programme and module confirmation",
                "content": [
                    "Check the programme title, award level, campus or study location, study mode and academic year. Review the module list and credit information shown in the registration workflow. If a required module is missing or an incorrect module appears, pause submission and contact the programme office.",
                    "Some programmes have optional modules, placements or specialist pathways. Students should follow their programme handbook and any module-selection instructions issued by the academic department. A chatbot answer should not replace an individual programme approval."
                ]
            },
            {
                "title": "9. Documents and upload standards",
                "content": [
                    "New students should normally prepare an offer or admission letter, proof of identity, previous qualification evidence and a recent photograph. Additional evidence may be requested where an offer has outstanding conditions. International students should follow the specific immigration or visa document instructions in their admission correspondence.",
                    "The sample portal accepts PDF, JPG and PNG files. Each file should be clearly named, readable and within the size limit displayed by the portal. If an upload fails, try a smaller scan and check the file type. Keep the original documents because the university may request verification."
                ]
            },
            {
                "title": "10. Submitting and checking registration",
                "content": [
                    "Review every page before selecting Submit. After submission, record the confirmation reference and check the registration status page. A successful submission should show a status such as Submitted or Under Review; it may not mean that every document has been approved.",
                    "Check university email for requests for further information. If no confirmation appears after one working day, contact the Student Registry and provide the reference number, date and a short description of the issue. Do not submit repeated forms unless instructed."
                ]
            },
            {
                "title": "11. Late registration and exceptional cases",
                "content": [
                    "A student who cannot register by 18 September 2025 may submit a Late Registration Request between 19 and 30 September. The request should identify the programme, explain the reason for delay and include any relevant supporting information.",
                    "Approval is discretionary in this fictional process. Students with an interruption of study, a programme transfer, an unresolved admission condition or a complex fee-status question should contact the Student Registry for individual guidance. The chatbot should direct such cases to staff rather than promise an outcome."
                ]
            },
            {
                "title": "12. Changes after registration",
                "content": [
                    "Students should keep contact details current throughout the academic year. A change of address or telephone number can be made in Student Portal > Profile. For a legal name change, upload the relevant evidence and contact the Student Registry so that the official record can be reviewed.",
                    "Programme, module, campus or study-mode changes may require academic approval and may affect fees or timetable access. Students should not assume that changing a preference in the portal completes a formal programme change."
                ]
            },
            {
                "title": "13. Registration problems and troubleshooting",
                "content": [
                    "If the portal displays an error, note the time, page and exact error wording. Take a screenshot only if it does not expose passwords, identity documents or other sensitive information. Try signing out and back in, clearing the browser cache or using another supported browser.",
                    "If the problem relates to missing modules, contact the programme office. If it relates to login, multi-factor authentication or portal availability, contact IT Support. If it relates to documents or registration status, contact the Student Registry. Routing the issue to the correct team usually avoids delay."
                ]
            },
            {
                "title": "14. Roles and responsibilities",
                "content": [
                    "Students are responsible for providing accurate information, submitting requested documents, checking their university email and meeting published deadlines. They should promptly report errors in their student record and keep copies of submission receipts.",
                    "The Student Registry maintains student records and reviews registration submissions. Programme offices advise on module and programme details. IT Support assists with access and technical faults. These responsibilities are separated so that technical staff do not make academic or registry decisions."
                ]
            },
            {
                "title": "15. Privacy and safe handling of information",
                "content": [
                    "Registration information may include identity, contact, education and emergency-contact details. Students should enter it only through the secure portal and should avoid sending sensitive documents through ordinary email unless the Registry specifically provides an approved secure method.",
                    "The chatbot knowledge base should contain general procedures only. It should not store real student records, identity documents, passwords or private registration cases. For an individual record question, the chatbot should direct the student to an authenticated university channel."
                ]
            },
            {
                "title": "16. Quick reference and FAQs",
                "content": [
                    "Standard registration: 1–18 September 2025. Late request window: 19–30 September 2025. Portal route for contact updates: Profile. Registration questions: registry@greensuniversity.example. Sample Registry hours: Monday to Friday, 09:00–17:00.",
                    "Q: I submitted the form but have no confirmation. A: Check the portal status and email; if no confirmation appears after one working day, contact the Registry with your reference. Q: Can I register late? A: Submit a late request in the stated window; approval is required. Q: Who fixes login issues? A: IT Support."
                ]
            }
        ]
    },
    {
        "filename": "Assessment_Guidelines.pdf",
        "title": "Assessment Guidelines",
        "subtitle": "Assessment, Coursework and Academic Integrity | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. Purpose and status of this guide",
                "content": [
                    "This is a fictional assessment guide for Greens University, created for a student-support chatbot prototype. Its dates, grade thresholds, service targets and processes are illustrative. A real university must replace this material with approved regulations and programme-specific requirements before deployment.",
                    "Students should use the assessment brief, module page and programme handbook as the primary sources for an individual assessment. This general guide explains common terms and routes for support but cannot determine an individual mark or approve an extension."
                ]
            },
            {
                "title": "3. Types of assessment",
                "content": [
                    "Assessment may include essays, reports, portfolios, presentations, practical demonstrations, laboratory work, examinations, online tests and group projects. A module may use one method or a combination of methods to assess knowledge, skills and professional practice.",
                    "The module assessment brief should state the assessment format, weighting, learning outcomes, submission method, deadline, word count or duration and marking criteria. If any of these details are missing or inconsistent, students should ask the module leader before starting."
                ]
            },
            {
                "title": "4. Understanding assessment briefs",
                "content": [
                    "Read the full brief before planning the work. Identify the task verbs, topic boundaries, required evidence, formatting rules and marking rubric. Words such as analyse, evaluate, compare and reflect usually require different types of response.",
                    "Create a checklist from the brief and compare the final submission against it. Students should clarify ambiguous instructions early. The chatbot can explain general assessment terminology but should not invent requirements that are not present in the supplied brief."
                ]
            },
            {
                "title": "5. Submission deadlines and time",
                "content": [
                    "Students must submit work using the date, time and method shown on the module page in the Virtual Learning Environment (VLE). Unless the assessment brief states otherwise, the fictional standard deadline is 16:00 local university time.",
                    "Allow time for file conversion, upload and confirmation. A file saved on a personal computer is not proof of submission. Students should download or save the electronic receipt and verify that the correct file appears in the submission area."
                ]
            },
            {
                "title": "6. File preparation and submission checks",
                "content": [
                    "Use the file format specified in the assessment brief. Check that the document opens, pages are in the correct order and any required appendices are included. Use a clear filename that follows the module instructions and avoid submitting temporary drafts.",
                    "After upload, confirm the portal displays the correct filename, submission time and receipt. If the VLE is unavailable close to a deadline, capture the error details and contact IT Support immediately using the published route. Technical evidence does not itself guarantee an extension."
                ]
            },
            {
                "title": "7. Late submission: illustrative rules",
                "content": [
                    "For this fictional sample policy, work submitted within 24 hours after the deadline may be capped at 40% for undergraduate modules unless an approved extension or exceptional-circumstances decision applies. Work submitted more than 24 hours late may receive zero.",
                    "These example rules are not universal academic regulations. The chatbot must quote them only as sample Greens University content and should remind students to check their actual module and programme rules. It must not calculate or promise an individual outcome without the official assessment record."
                ]
            },
            {
                "title": "8. Extensions and exceptional circumstances",
                "content": [
                    "Students who experience circumstances that significantly affect their ability to complete an assessment may submit an extension or exceptional-circumstances request through the Student Portal. The request should identify the assessment, explain the impact and state the adjustment requested.",
                    "Supporting evidence may be required depending on the request. Submission does not mean approval. Students should continue preparing for the assessment unless they receive written confirmation of a different arrangement."
                ]
            },
            {
                "title": "9. Academic integrity and good practice",
                "content": [
                    "Students are expected to submit work that represents their own learning and to acknowledge ideas, quotations, data and images from other sources. Plagiarism, collusion, contract cheating, fabrication and unauthorised assistance may be investigated under the university's academic-integrity process.",
                    "Keep notes and drafts that show how the work developed. Use quotation marks and citations where required. Students who are unsure whether collaboration or assistance is permitted should ask the module leader before submitting."
                ]
            },
            {
                "title": "10. Use of generative AI tools",
                "content": [
                    "Permitted use of generative AI depends on the assessment brief. Some tasks may allow brainstorming or language support, while others may prohibit AI-generated content. Students must follow the instructions for each assessment and disclose AI use when required.",
                    "An AI chatbot supporting students should not claim that a particular use is permitted unless the relevant brief or policy explicitly says so. When the source does not answer the question, it should direct the student to the module leader or academic integrity guidance."
                ]
            },
            {
                "title": "11. Marking criteria and feedback",
                "content": [
                    "Marking criteria describe the qualities expected in work at different performance levels. They may cover understanding, analysis, evidence, structure, communication, technical skill and referencing. Students should use the rubric while planning and reviewing their submission.",
                    "The fictional service target is to release coursework feedback within 15 working days after the deadline. This is a target for the sample dataset, not a guarantee. Feedback may be delayed if a module team communicates a revised date."
                ]
            },
            {
                "title": "12. Results and academic decisions",
                "content": [
                    "Results are published through the Student Portal after the relevant examination board has confirmed them. Marks displayed before confirmation should be treated as provisional. The portal or programme office will explain the next steps if a result is not yet available.",
                    "The chatbot should not infer progression, award classification or eligibility from a single mark. These decisions may depend on credit totals, programme regulations, reassessment rules and formal board decisions."
                ]
            },
            {
                "title": "13. Reasonable adjustments",
                "content": [
                    "Students with an approved learning support plan should check that agreed adjustments are reflected in assessment arrangements. Examples may include additional time, assistive technology or an alternative format, depending on the approved plan.",
                    "Students should contact Student Wellbeing or the programme team before the assessment date if an agreed adjustment is missing. The chatbot can explain the contact route but cannot approve or change an adjustment."
                ]
            },
            {
                "title": "14. Group work, practicals and examinations",
                "content": [
                    "For group assessments, the brief should explain how the group is formed, how contributions are assessed and whether an individual reflection or peer assessment is required. Students should keep a record of agreed tasks and raise contribution concerns early.",
                    "Practical assessments and examinations may have attendance, equipment, identification and conduct requirements. Students should check the module instructions and arrive in good time. If illness or disruption affects attendance, use the published exceptional-circumstances route."
                ]
            },
            {
                "title": "15. Appeals, queries and support routes",
                "content": [
                    "Students who believe there is an administrative error should first use the published results or assessment query process. A formal appeal is different from asking for feedback or disagreeing with academic judgement, and it must follow the relevant grounds and deadline.",
                    "For assessment brief questions, contact the module leader. For submission or VLE faults, contact IT Support. For extensions and exceptional circumstances, use the Student Portal route. For general policy questions, contact the Academic Registry."
                ]
            },
            {
                "title": "16. FAQs and student checklist",
                "content": [
                    "Before submission: read the brief, check the rubric, confirm the deadline, follow the permitted AI-use rules, proofread the file and submit through the required VLE link. After submission: save the receipt and check that the uploaded file is correct.",
                    "Q: Where is my deadline? A: The module VLE page and assessment brief. Q: Is an extension request automatically approved? A: No. Q: What is the sample feedback target? A: 15 working days. Q: Who can explain a module task? A: The module leader."
                ]
            }
        ]
    },
    {
        "filename": "Academic_Calendar.pdf",
        "title": "Academic Calendar",
        "subtitle": "Key Academic Dates and Planning | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. Calendar purpose and limitations",
                "content": [
                    "This fictional calendar provides sample academic dates for Greens University in 2025–2026. It is prepared as structured test content for a chatbot and does not represent a real institution's calendar. Programme-specific schedules may differ.",
                    "Students should use the Student Portal, module VLE pages and programme communications for personal timetables and changes. The general calendar does not replace assessment briefs, placement schedules or individual research milestones."
                ]
            },
            {
                "title": "3. Academic year at a glance",
                "content": [
                    "The sample academic year includes welcome and induction, three teaching periods, vacation periods, a main assessment period and a resit assessment period. The dates below are illustrative and may be used to test date-based chatbot questions.",
                    "Welcome and induction: 7–11 September 2025. Autumn teaching: 14 September–11 December 2025. Winter vacation: 14 December 2025–8 January 2026. Spring teaching: 11 January–26 March 2026."
                ]
            },
            {
                "title": "4. Welcome and induction week",
                "content": [
                    "Welcome and induction is scheduled for 7–11 September 2025. Activities may include programme introductions, library orientation, IT account activation, campus tours and meetings with student-support teams.",
                    "New students should check their university email for programme-specific schedules. Some activities may be compulsory or delivered online. Students who cannot attend should contact their programme office for guidance and alternative arrangements."
                ]
            },
            {
                "title": "5. Autumn teaching period",
                "content": [
                    "The sample autumn teaching period runs from 14 September to 11 December 2025. Students should use their personal timetable to confirm lecture, seminar, laboratory and tutorial locations.",
                    "Module pages may contain reading lists, assessment briefs and weekly learning materials. Students should check announcements regularly because room changes or timetable updates may occur after the calendar is published."
                ]
            },
            {
                "title": "6. Winter vacation and closure",
                "content": [
                    "The winter vacation is scheduled for 14 December 2025 to 8 January 2026. The sample university closure dates are 25 December, 28 December and 1 January. Staff support response times may be slower during closure periods.",
                    "Students should plan travel and assessment preparation carefully. Some online services may remain available, but access to staffed facilities may be limited. Check the Library Updates page and IT service announcements before relying on a service."
                ]
            },
            {
                "title": "7. Spring teaching period",
                "content": [
                    "The sample spring teaching period runs from 11 January to 26 March 2026. Students should return to their normal study routine and check module pages for updated reading, coursework and attendance information.",
                    "Students who have changed modules, returned from interruption or joined late should verify that their VLE access and timetable reflect the correct module choices. Report missing modules to the programme office."
                ]
            },
            {
                "title": "8. Spring vacation",
                "content": [
                    "The spring vacation is scheduled for 29 March to 9 April 2026. The sample calendar also lists 29 March as a university closure day. Individual departments may issue project, placement or revision activities during this period.",
                    "Students should use the break to review progress, plan upcoming assessments and check deadlines that fall shortly after teaching resumes. Research students should follow supervisor and school arrangements."
                ]
            },
            {
                "title": "9. Summer teaching period",
                "content": [
                    "The sample summer teaching period runs from 12 April to 4 June 2026. Teaching may include lectures, seminars, practical work, project supervision and preparation for the main assessment period.",
                    "Students should check whether their programme uses a different summer structure. Placement students, apprentices and research students may have alternative schedules that are communicated by their department."
                ]
            },
            {
                "title": "10. Main assessment period",
                "content": [
                    "The main assessment period is scheduled for 7–25 June 2026. Individual examination dates, room allocations and online assessment windows are published through the Student Portal or module VLE pages.",
                    "Students should check the date, start time, location, permitted materials and identification requirements for each assessment. The general assessment window does not confirm an individual's examination timetable."
                ]
            },
            {
                "title": "11. Provisional results and confirmation",
                "content": [
                    "The sample provisional results publication date is 16 July 2026. Results are subject to confirmation by the relevant examination board. A provisional mark should not be treated as a final academic decision.",
                    "Students should check the portal for confirmed results and any instructions about progression, reassessment or academic advice. Questions about a missing result should be directed to the programme office or Academic Registry."
                ]
            },
            {
                "title": "12. Resit assessment period",
                "content": [
                    "The sample resit assessment period is 23 August to 3 September 2026. Eligibility and assessment arrangements depend on the formal result and programme regulations. Students should wait for official communication before making travel or study assumptions.",
                    "Resit timetables and submission deadlines may be published separately. Students should use the support routes stated in their results communication if they need clarification."
                ]
            },
            {
                "title": "13. University closure dates",
                "content": [
                    "The fictional closure dates listed in this calendar are 25 December 2025, 28 December 2025, 1 January 2026 and 29 March 2026. The list is illustrative and may not include every local or institutional closure.",
                    "During closure periods, online systems may be accessible but staffed services may not respond immediately. Urgent safety matters should not be directed to the academic calendar or chatbot."
                ]
            },
            {
                "title": "14. Planning and personal timetable",
                "content": [
                    "The calendar gives broad academic periods; a personal timetable gives a student's actual teaching sessions. Students should sign in to the Student Portal and open Timetable to review their current schedule.",
                    "Add assessment deadlines and key appointments to a personal planner. Recheck the VLE before each assessment because the module page is the source for detailed submission instructions."
                ]
            },
            {
                "title": "15. Changes, notifications and date conflicts",
                "content": [
                    "Academic dates can change because of operational needs or programme requirements. The university communicates approved changes through university email, portal notices and module announcements.",
                    "If two sources appear to conflict, students should check the most recent official communication and contact the programme office. The chatbot should not choose between conflicting dates without a reliable source and publication date."
                ]
            },
            {
                "title": "16. Quick date reference and FAQs",
                "content": [
                    "Induction: 7–11 September 2025. Autumn teaching: 14 September–11 December 2025. Spring teaching: 11 January–26 March 2026. Summer teaching: 12 April–4 June 2026. Main assessments: 7–25 June 2026. Sample provisional results: 16 July 2026. Resits: 23 August–3 September 2026.",
                    "Q: When does autumn teaching start? A: 14 September 2025. Q: When is the main assessment period? A: 7–25 June 2026. Q: Where is my personal timetable? A: Student Portal > Timetable. Q: Are these real dates? A: No, they are fictional prototype dates."
                ]
            }
        ]
    },
    {
        "filename": "University_Fees_and_Payment_Guidance.pdf",
        "title": "University Fees and Payment Guidance",
        "subtitle": "Tuition Fees, Instalments and Finance Support | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. Important fictional-data notice",
                "content": [
                    "All fees, payment dates, service contacts and procedures in this guide are fictional sample data for the Greens University chatbot prototype. They are not actual tuition charges, a payment demand or financial advice. Do not make payments using these sample details.",
                    "A real institution must replace all amounts and procedures with approved fee schedules and secure payment instructions. The chatbot should clearly identify the source and academic year whenever it provides a fee figure."
                ]
            },
            {
                "title": "3. Illustrative tuition fee schedule",
                "content": [
                    "The sample full-time undergraduate tuition fee is £9,250 per academic year. The sample postgraduate taught fee is £10,800 per academic year. Part-time fees are calculated according to the number of credits taken.",
                    "Research programme fees are confirmed individually by the Graduate School. Programme, study mode, residency category and year of entry may affect the amount payable. The chatbot should not assume that one fee applies to every student."
                ]
            },
            {
                "title": "4. Understanding an invoice",
                "content": [
                    "A student finance statement may show the academic year, programme, fee category, gross tuition charge, confirmed scholarship or sponsorship credit, payments received and outstanding balance. Students should compare the invoice with their offer and registration information.",
                    "If the programme or fee category appears incorrect, contact Student Finance before making assumptions about the balance. Keep the invoice reference and explain which line appears wrong."
                ]
            },
            {
                "title": "5. Payment options",
                "content": [
                    "The sample process allows payment through the secure Student Portal using an approved debit or credit card, or through an authorised bank transfer using the details displayed inside the student's account.",
                    "Students should never rely on bank details received from an unverified email, text message or social-media account. Do not share full card numbers, security codes, passwords or one-time verification codes with the chatbot or university staff."
                ]
            },
            {
                "title": "6. Illustrative instalment schedule",
                "content": [
                    "For this sample policy, students may pay in full at registration or choose three instalments: 40% by 18 September 2025, 30% by 15 January 2026 and 30% by 16 April 2026.",
                    "The instalment plan must be selected in the Student Portal. Students should check the actual invoice for the amount and due date. The chatbot can explain the sample schedule but cannot confirm whether an individual payment plan has been activated."
                ]
            },
            {
                "title": "7. Payment confirmation and receipts",
                "content": [
                    "After paying through the portal, save the confirmation screen or receipt and note the transaction reference. Allow time for the account statement to update. The sample guidance asks students to submit a payment enquiry if a payment is not reflected after five working days.",
                    "Do not send card security codes or complete card details when asking for help. Student Finance normally needs the student ID, invoice reference, payment date and transaction reference to investigate a missing payment."
                ]
            },
            {
                "title": "8. Scholarships and bursaries",
                "content": [
                    "Eligible students may apply for scholarships or bursaries through the fictional Student Funding Office. Eligibility, award values and application deadlines are described in the relevant funding notice.",
                    "An award should not be deducted from an invoice until it has been formally confirmed and appears on the student account. Students who are waiting for a decision should contact Student Funding for advice about payment deadlines."
                ]
            },
            {
                "title": "9. Sponsorship and external funding",
                "content": [
                    "Students whose fees are paid by an employer, sponsor or external organisation should follow the evidence requirements in their admission or finance communication. A sponsor letter may need to identify the student, programme, academic year and amount covered.",
                    "Students remain responsible for checking their account until the sponsorship credit is recorded. If a sponsor changes or withdraws support, contact Student Finance promptly to discuss the account position."
                ]
            },
            {
                "title": "10. Outstanding balances and reminders",
                "content": [
                    "Students can view invoices, payments and outstanding balances in Student Portal > Finance. The portal may display reminders when an instalment is approaching or an amount remains unpaid.",
                    "If a balance appears incorrect, compare the invoice, payment receipt and any confirmed funding award. Contact Student Finance with the relevant references. The chatbot should not advise a student to ignore a payment notice."
                ]
            },
            {
                "title": "11. Refunds and withdrawal",
                "content": [
                    "A student considering withdrawal or interruption of study should contact both the Student Registry and Student Finance before taking action. Any fee adjustment depends on the effective date, programme terms and the approved policy applicable to the student's circumstances.",
                    "This sample guide does not establish a guaranteed refund entitlement or calculate a refund. Students should request an individual written assessment from Student Finance."
                ]
            },
            {
                "title": "12. Financial difficulty and support",
                "content": [
                    "Students experiencing financial difficulty may ask the Student Funding Office about available bursaries, hardship processes or external signposting. Eligibility and available funds are subject to assessment and are not guaranteed.",
                    "Students should seek advice early if they expect difficulty meeting an instalment. The chatbot can provide the contact route and explain the sample process, but it should not make a funding decision."
                ]
            },
            {
                "title": "13. Fee status and programme changes",
                "content": [
                    "Tuition fees may depend on programme, academic year, study intensity and fee-status assessment. A change of programme, study mode or credit load may affect the amount due.",
                    "Students should request written confirmation from Student Finance when a programme or study arrangement changes. The chatbot should not infer fee status from nationality, location or other incomplete personal information."
                ]
            },
            {
                "title": "14. Security and payment fraud awareness",
                "content": [
                    "Use the Student Portal reached through a trusted university link. Check the web address before entering payment details. Be cautious of urgent messages asking for payment to a new bank account or requesting a one-time code.",
                    "Report suspected payment fraud to the university through its verified contact route. The sample chatbot must never request payment details and must not display fictional bank-account numbers."
                ]
            },
            {
                "title": "15. Finance contacts and enquiry checklist",
                "content": [
                    "For sample fee enquiries, contact finance@greensuniversity.example. Illustrative opening hours are Monday to Friday, 09:00–17:00. Include the student ID and invoice reference, but never include passwords or full card information.",
                    "Before contacting Finance, prepare the academic year, programme name, invoice reference, payment date and a concise explanation. For registration-record errors, contact the Student Registry as well."
                ]
            },
            {
                "title": "16. Quick reference and FAQs",
                "content": [
                    "Sample undergraduate fee: £9,250 per academic year. Sample postgraduate taught fee: £10,800 per academic year. Sample instalments: 40% by 18 September 2025, 30% by 15 January 2026 and 30% by 16 April 2026. Missing payment enquiry: after five working days.",
                    "Q: Where can I see my balance? A: Student Portal > Finance. Q: Can I pay in instalments? A: The sample plan has three instalments. Q: Are these real fees? A: No, all figures are fictional test data."
                ]
            }
        ]
    },
    {
        "filename": "Library_Facilities_and_Guidelines.pdf",
        "title": "Library Facilities and Guidelines",
        "subtitle": "Borrowing, Study Spaces and Digital Resources | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. Library overview",
                "content": [
                    "The fictional Greens University Library provides printed books, e-books, journals, databases, computers, study spaces and research guidance. This guide is sample content created for the student-support chatbot prototype.",
                    "Library access may depend on student status and provider licences. Students should use their university login for subscribed digital resources and follow the conditions displayed by each resource."
                ]
            },
            {
                "title": "3. Opening hours and service changes",
                "content": [
                    "Sample opening hours are Monday to Friday 08:00–20:00, Saturday 10:00–16:00 and Sunday 12:00–16:00. Hours may change during public holidays, university closure periods or examination seasons.",
                    "Check the Library Updates page before travelling. Some digital resources may remain available outside staffed hours, but help-desk services and access to physical spaces may be restricted."
                ]
            },
            {
                "title": "4. Library membership and access",
                "content": [
                    "Current registered students may use their student ID to access library services. A student should present the ID when requested and must not lend it to another person. Access for visitors, alumni and external researchers may require a separate arrangement.",
                    "If the access gate does not recognise a valid student ID, check that registration is complete and contact the library help desk. The library team may need to verify the account before access is restored."
                ]
            },
            {
                "title": "5. Borrowing entitlements",
                "content": [
                    "Under this sample guide, undergraduate students may borrow up to 10 standard books for 21 days. Postgraduate students may borrow up to 15 standard books for 28 days. These limits are fictional values for prototype testing.",
                    "Reference books and designated short-loan items must be used in the library. Item records in the Library Catalogue show the loan type, availability and any restrictions."
                ]
            },
            {
                "title": "6. Finding books and other materials",
                "content": [
                    "Use the Library Catalogue to search by title, author, keyword, subject or ISBN. Review the item record for its shelf location, availability, edition and loan type. A search result does not always mean that an item is currently available to borrow.",
                    "If a title is not held, students may ask library staff whether an inter-library request or purchase suggestion is possible. Availability depends on licence, budget and supplier arrangements."
                ]
            },
            {
                "title": "7. Renewals and returns",
                "content": [
                    "Eligible loans may be renewed through the Library Account before the due date, provided another user has not reserved the item. A renewal should be checked in the account to confirm the new due date.",
                    "Return books using the self-service machine or staffed returns desk. Students remain responsible for items issued to their account until the library records their return. Keep a receipt if one is provided."
                ]
            },
            {
                "title": "8. Reservations and overdue items",
                "content": [
                    "Students may reserve an item that is currently on loan. A notification is sent when the item is ready for collection. The collection period and location should be checked in the notification.",
                    "The sample overdue charge is £0.20 per item per day, up to a maximum of £10 per item. This is an illustrative amount only. Students should check their Library Account for any actual account notice."
                ]
            },
            {
                "title": "9. E-books and online journals",
                "content": [
                    "Students can access subscribed e-books, journals and databases using their university login. Some providers require multi-factor authentication or a separate sign-in after the library link is opened.",
                    "Access may be limited to current students and staff and is subject to provider licence conditions. Downloading, printing or sharing large amounts of licensed content may be restricted."
                ]
            },
            {
                "title": "10. Research databases and search support",
                "content": [
                    "Library databases help students find academic articles, conference papers, reports and specialist resources. Use subject keywords, synonyms and filters to narrow a search. Review the publication date and source type before relying on a result.",
                    "Library staff can provide general guidance on finding sources and using databases. Academic decisions about which evidence is suitable for an assignment remain the student's responsibility, with support from teaching staff."
                ]
            },
            {
                "title": "11. Study spaces and room bookings",
                "content": [
                    "Quiet study areas should be kept silent. Group study rooms should be booked through the Library Portal and released if no longer needed. Students should follow the displayed booking duration and occupancy limits.",
                    "Do not leave valuables unattended. Food is permitted only in designated areas and drinks should have secure lids. Users should leave desks and rooms ready for the next person."
                ]
            },
            {
                "title": "12. Computers, printing and copying",
                "content": [
                    "Library computers are provided for study and university-related activity. Sign out of accounts after use and save work to an approved personal location. Do not install unauthorised software or change shared computer settings.",
                    "Printing and copying may require a student account or print credit. Check the printer instructions before sending a large job. If a print job is charged but not produced, note the printer location and job reference and ask library staff for help."
                ]
            },
            {
                "title": "13. Accessibility and inclusive services",
                "content": [
                    "Accessible study spaces and assistive technology are available on request in this fictional service model. Students may contact the library team to discuss access needs, equipment or alternative formats.",
                    "Students who need adjustments for learning or assessment should also contact the Disability and Learning Support team. Library staff can explain available facilities but do not approve formal academic adjustments."
                ]
            },
            {
                "title": "14. Library conduct and safety",
                "content": [
                    "Users should respect other students, staff and shared resources. Keep noise within the rules for each zone, follow evacuation instructions and report damaged equipment or unsafe conditions to staff.",
                    "Do not remove items without checking them out. Do not use another person's library account. Repeated misuse may be referred through the relevant university process."
                ]
            },
            {
                "title": "15. Help, complaints and service feedback",
                "content": [
                    "For sample library enquiries, contact library@greensuniversity.example. Students can ask about borrowing, renewals, catalogue searches, digital access and study spaces. Provide the title or item barcode when asking about a particular resource.",
                    "Feedback about a service issue should describe what happened, when it occurred and which service was affected. For a technical login problem affecting several university systems, contact IT Support."
                ]
            },
            {
                "title": "16. Quick reference and FAQs",
                "content": [
                    "Weekday hours: 08:00–20:00. Undergraduate borrowing: up to 10 standard books for 21 days. Postgraduate borrowing: up to 15 standard books for 28 days. Sample overdue charge: £0.20 per day, capped at £10 per item.",
                    "Q: Can I renew a book? A: Yes, if eligible and not reserved. Q: Where do I access e-books? A: Through the library catalogue or digital resources page using university login. Q: Are these real library rules? A: No, they are fictional sample rules."
                ]
            }
        ]
    },
    {
        "filename": "IT_Support_Information.pdf",
        "title": "IT Support Information",
        "subtitle": "Accounts, Wi-Fi, VLE and Cybersecurity | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. IT services overview",
                "content": [
                    "The fictional Greens University IT Support team assists students with university account access, password resets, campus Wi-Fi, shared computers, approved software, printing, email and the Virtual Learning Environment (VLE).",
                    "This document contains sample procedures and service targets for chatbot development. It is not a real service agreement. Students should use the verified university support channel for account-specific issues."
                ]
            },
            {
                "title": "3. Help desk hours and ticket priorities",
                "content": [
                    "Sample help desk hours are Monday to Friday, 08:30–17:30, excluding university closure days. Requests submitted outside these hours are queued for the next working day.",
                    "The fictional response targets are one working hour for a critical outage affecting many users, four working hours for a high-priority issue preventing an imminent assessment, and two working days for a normal request. These are initial-response targets, not guaranteed resolution times."
                ]
            },
            {
                "title": "4. Activating a university account",
                "content": [
                    "Use the account activation link sent to the registered email address. Enter the required identity details, create a unique password and enable multi-factor authentication where prompted. Keep recovery information current.",
                    "If the activation link has expired, request a new one through the official support route. Do not create a second account unless IT Support specifically instructs you to do so, because duplicate accounts can create access problems."
                ]
            },
            {
                "title": "5. Password resets and account lockouts",
                "content": [
                    "If you forget your password, use the official password-reset page. Follow the verification steps and choose a strong password that is not reused on personal websites.",
                    "Repeated failed sign-in attempts may temporarily lock an account. Wait for the stated lockout period or contact IT Support. Staff will not ask for the password or one-time verification code."
                ]
            },
            {
                "title": "6. Multi-factor authentication",
                "content": [
                    "Multi-factor authentication adds a verification step after the password. The sample university may use an authenticator application or another approved verification method. Keep the registered device available when signing in.",
                    "If a device is lost or replaced, use the approved account recovery process. Never approve a sign-in request that you did not initiate. Report unexpected prompts because they may indicate an attempted account compromise."
                ]
            },
            {
                "title": "7. Connecting to campus Wi-Fi",
                "content": [
                    "Select the fictional wireless network named GU-Student. Sign in using the university username and password when prompted. Check that the device date and time are correct and that the account is active.",
                    "If the connection fails, forget the network, restart Wi-Fi and reconnect. If several devices or users are affected, report the location and approximate time to IT Support. Do not share credentials with other students."
                ]
            },
            {
                "title": "8. Email and university communications",
                "content": [
                    "University email is accessed through the Student Portal. Students should check it regularly because registration notices, assessment information, timetable updates and support responses may be sent there.",
                    "If email is unavailable, check the service status page and try signing in through the portal. Report persistent access issues with the error message and device information, but do not send passwords or verification codes."
                ]
            },
            {
                "title": "9. Virtual Learning Environment",
                "content": [
                    "The VLE contains module materials, announcements, reading lists, assessment briefs and submission links. Access is normally linked to the student's registered modules.",
                    "If a module is missing, first confirm that registration is complete and that the module appears in the Student Portal. If the module is still missing, contact the programme office. If the VLE itself is unavailable, contact IT Support."
                ]
            },
            {
                "title": "10. Software and student devices",
                "content": [
                    "Students should use software provided or approved by the university for teaching and assessment. Installation instructions and licence conditions may be published in the Student Portal or module VLE.",
                    "Keep personal devices updated and protected with a screen lock. Back up important coursework to an approved storage location. IT Support may provide guidance but cannot guarantee recovery of files stored only on a personal device."
                ]
            },
            {
                "title": "11. Printing and campus equipment",
                "content": [
                    "Shared computers and printers are available in designated campus areas. Sign out of all accounts after using a shared computer and remove printed documents promptly.",
                    "Printing may require a student account or print credit. Check the printer instructions before sending a large job. If a print job is charged but not produced, record the printer location, approximate time and job reference. Contact the library desk or IT Help Centre according to the displayed instructions."
                ]
            },
            {
                "title": "12. Reporting an IT incident",
                "content": [
                    "Submit a ticket through the IT Help Centre. Include the affected service, a short description, when the issue began, device type, operating system and exact error message. State whether the problem affects one user or several users.",
                    "Attach screenshots only when they do not expose passwords, private documents or sensitive personal information. Do not include one-time codes, full payment details or identity-document images in an ordinary support ticket."
                ]
            },
            {
                "title": "13. Cybersecurity and phishing awareness",
                "content": [
                    "Use strong unique passwords, keep software updated and lock the screen when away. Be cautious of unexpected attachments, urgent payment requests and links asking you to sign in again.",
                    "Check the sender and destination address before entering credentials. Report suspected phishing to security@greensuniversity.example in this fictional model. Do not forward suspicious messages to other students as a warning without following the university reporting process."
                ]
            },
            {
                "title": "14. Privacy, acceptable use and data handling",
                "content": [
                    "University accounts should be used by the account holder only. Students must not attempt to access another person's account, bypass access controls or install unauthorised monitoring software.",
                    "Use approved storage for coursework and follow module guidance for handling research or personal data. The chatbot should provide general instructions only and should not request passwords, private files or account recovery codes."
                ]
            },
            {
                "title": "15. Service status and troubleshooting checklist",
                "content": [
                    "Before opening a ticket, check whether the service status page reports an outage. Confirm the device has internet access, restart the relevant application and note any error message. Avoid repeatedly changing settings when the cause is unknown.",
                    "If the issue continues, submit one clear ticket and keep its reference. Add updates to the existing ticket rather than creating multiple duplicates. For a time-critical assessment issue, state the deadline and contact the module team as well as IT Support."
                ]
            },
            {
                "title": "16. Quick reference and FAQs",
                "content": [
                    "GU-Student is the sample Wi-Fi network. IT Help Centre is the route for technical tickets. Sample opening hours are Monday to Friday, 08:30–17:30. Sample response targets: critical 1 working hour, high 4 working hours, normal 2 working days.",
                    "Q: Will IT ask for my password? A: No. Q: I cannot see a module in the VLE. A: Check registration, then contact the programme office. Q: Where do I report phishing? A: security@greensuniversity.example. All details are fictional."
                ]
            }
        ]
    },
    {
        "filename": "Student_Wellbeing_and_Support_Services.pdf",
        "title": "Student Wellbeing and Support Services",
        "subtitle": "Wellbeing, Accessibility and Student Support | 2025–2026",
        "pages": [
            {
                "is_cover": True,
                "heading": "Document structure",
                "body": "This guide is organised into 15 topic-specific pages. Each page covers a distinct part of the subject so that PDF text extraction, chunking, TF-IDF indexing, cosine-similarity retrieval, source attribution and unsupported-question handling can be tested with varied queries."
            },
            {
                "title": "2. Purpose and important safety notice",
                "content": [
                    "This fictional guide describes sample Greens University wellbeing and student-support services for chatbot development. It is general information only, not clinical advice, diagnosis, counselling or a substitute for emergency support.",
                    "The chatbot should never present itself as a crisis service or make promises about confidentiality, treatment or response times beyond the source. In an immediate emergency, students should contact local emergency services or attend the nearest emergency department."
                ]
            },
            {
                "title": "3. Overview of student wellbeing",
                "content": [
                    "Student wellbeing can involve academic pressure, adjustment to university life, financial concerns, accessibility, relationships, housing and personal circumstances. Different needs may require different support routes.",
                    "The fictional Student Wellbeing Team provides general guidance, brief support and signposting to appropriate services. It does not replace specialist health, legal or financial advice."
                ]
            },
            {
                "title": "4. How to contact the wellbeing team",
                "content": [
                    "Students may request an appointment through Student Portal > Student Support or email wellbeing@greensuniversity.example. The sample appointment hours are Monday to Friday, 09:00–17:00.",
                    "When requesting support, provide a brief description of the issue and a preferred contact method. Students do not need to include unnecessary sensitive details in an initial general enquiry."
                ]
            },
            {
                "title": "5. Requesting an appointment",
                "content": [
                    "Step 1: Sign in to the Student Portal. Step 2: Select Student Support. Step 3: Choose the relevant support category. Step 4: Provide a short description and preferred contact method. Step 5: Submit and save the reference number.",
                    "Check university email for an appointment offer or a request for further information. If the matter is urgent or relates to immediate safety, do not wait for a routine appointment or chatbot response."
                ]
            },
            {
                "title": "6. Settling into university life",
                "content": [
                    "New students may need time to become familiar with teaching expectations, campus facilities, independent study and social opportunities. Induction activities and programme teams can help students understand where to find academic and practical support.",
                    "Students who feel isolated may consider joining an approved society, attending peer activities or speaking with a student-support adviser. The chatbot can describe available routes but should not assume that one option suits every student."
                ]
            },
            {
                "title": "7. Managing study pressure",
                "content": [
                    "Planning tasks, breaking large assignments into smaller steps and identifying deadlines can make academic work easier to organise. Students should use module guidance and contact teaching staff when instructions or workload expectations are unclear.",
                    "If study pressure is affecting attendance, concentration or wellbeing, students may request a conversation with the Wellbeing Team. The team can discuss general support options and signpost to specialist services where appropriate."
                ]
            },
            {
                "title": "8. Disability and learning support",
                "content": [
                    "Students who require adjustments should contact the Disability and Learning Support team to discuss their needs. The team may explain what evidence or assessment information is needed to consider reasonable adjustments.",
                    "Students should make contact as early as possible, particularly before assessment periods. The chatbot can explain the contact route but cannot assess eligibility, approve adjustments or change an assessment arrangement."
                ]
            },
            {
                "title": "9. Accessibility in teaching and facilities",
                "content": [
                    "Accessibility arrangements may relate to learning materials, assistive technology, physical access, communication or assessment. The appropriate adjustment depends on the student's circumstances and the university's formal process.",
                    "If an agreed adjustment is not available in a class or assessment, contact the programme team or Disability and Learning Support promptly. For an immediate technical problem with accessible software, contact IT Support as well."
                ]
            },
            {
                "title": "10. Financial and practical support",
                "content": [
                    "Students experiencing financial or practical difficulties may ask the Wellbeing Team for signposting to the Student Funding Office, accommodation support or relevant community organisations.",
                    "Available support depends on eligibility, evidence and current resources. The chatbot should not guarantee a bursary, accommodation place or financial award. Students should contact the relevant team for an individual assessment."
                ]
            },
            {
                "title": "11. Accommodation and living concerns",
                "content": [
                    "Accommodation concerns may include maintenance, safety, tenancy questions or difficulty finding suitable housing. Students should use the official accommodation contact route for university-managed housing and seek independent specialist advice for matters outside the university's remit.",
                    "Where a concern creates an immediate safety risk, students should contact the appropriate emergency or local safety service. A chatbot should not attempt to investigate an urgent housing or safeguarding incident."
                ]
            },
            {
                "title": "12. Respect, inclusion and reporting concerns",
                "content": [
                    "Students should be treated with dignity and respect in learning and social environments. Concerns about harassment, bullying, discrimination or misconduct should be reported through the university's formal support or reporting process.",
                    "The Wellbeing Team can explain general support routes. A formal investigation or disciplinary decision is handled by the designated university staff, not by the chatbot. Students should retain relevant information and seek support if they feel unsafe."
                ]
            },
            {
                "title": "13. Confidentiality and information sharing",
                "content": [
                    "Information shared with support staff is handled under the university's applicable privacy and safeguarding procedures. Information may need to be shared with appropriate staff where there is a serious safety concern or another lawful reason.",
                    "The exact rules and limits would be defined by a real institution before deployment. The chatbot should not promise absolute confidentiality and should not collect detailed health or highly sensitive personal information unnecessarily."
                ]
            },
            {
                "title": "14. Urgent and emergency situations",
                "content": [
                    "The chatbot and this sample document are not emergency services. If someone is in immediate danger or needs urgent medical help, contact local emergency services or attend the nearest emergency department.",
                    "If a student is worried about immediate personal safety, they should seek help from a trusted person or an appropriate local crisis service without waiting for a chatbot response. Routine university appointment routes are not designed for emergencies."
                ]
            },
            {
                "title": "15. External specialist services and boundaries",
                "content": [
                    "Some needs may be better supported by external healthcare, counselling, legal, housing or financial professionals. The fictional Wellbeing Team can provide signposting, but availability and suitability depend on the student's location and circumstances.",
                    "The chatbot should avoid diagnosing a condition, recommending medication or making decisions about risk. It should provide the relevant university contact information and encourage appropriate professional help when the source does not contain the answer."
                ]
            },
            {
                "title": "16. Quick reference and FAQs",
                "content": [
                    "Sample contact: wellbeing@greensuniversity.example. Sample appointment hours: Monday to Friday, 09:00–17:00. Portal route: Student Portal > Student Support. Disability adjustments: Disability and Learning Support. Immediate danger: contact local emergency services.",
                    "Q: Can the chatbot provide counselling? A: No, it provides general service information only. Q: How do I request an appointment? A: Use Student Portal > Student Support or the sample email. Q: Are these real services? A: No, they are fictional prototype content."
                ]
            }
        ]
    }
]

def generate_pdf(doc_data, doc_idx=0):
    numbered_filename = f"{doc_idx+1:02d}_{doc_data['filename']}"
    filepath = os.path.join(PDF_OUTPUT_DIR, numbered_filename)
    
    # Set document title for canvas headers
    NumberedCanvas.doc_title = doc_data["title"]
    
    # A4 dimensions: 595.28 x 841.89 pt. Printable width: 495.28 pt.
    doc = SimpleDocTemplate(
        filepath,
        pagesize=A4,
        leftMargin=46,
        rightMargin=46,
        topMargin=46,
        bottomMargin=46
    )
    NumberedCanvas.doc_title = doc_data["title"]
    
    styles = getSampleStyleSheet()
    
    crest_style = ParagraphStyle("CrestText", parent=styles["Normal"], alignment=TA_CENTER, leading=16)
    univ_banner_style = ParagraphStyle("UnivBannerText", parent=styles["Normal"], leading=13)
    
    doc_title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=23,
        textColor=colors.HexColor("#002147"),
        spaceAfter=3,
        alignment=TA_LEFT
    )
    
    doc_sub_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#475569"),
        spaceAfter=8,
        alignment=TA_LEFT
    )
    
    meta_label_style = ParagraphStyle(
        "MetaLabel",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#002147")
    )
    
    meta_val_style = ParagraphStyle(
        "MetaVal",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#334155")
    )
    
    notice_box_body = ParagraphStyle(
        "NoticeBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11.5,
        textColor=colors.HexColor("#1e293b")
    )
    
    h1_style = ParagraphStyle(
        "PageHeading",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=15,
        textColor=colors.HexColor("#002147"),
        spaceAfter=0
    )
    
    h2_style = ParagraphStyle(
        "SectionSubHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#002147"),
        spaceBefore=4,
        spaceAfter=3
    )
    
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=13,
        textColor=colors.HexColor("#1e293b"),
        alignment=TA_JUSTIFY,
        spaceAfter=6
    )
    
    table_cell_bold = ParagraphStyle(
        "TableCellBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#002147")
    )
    
    table_cell_norm = ParagraphStyle(
        "TableCellNorm",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#334155")
    )
    
    table_head_style = ParagraphStyle(
        "TableHeadStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=10,
        textColor=colors.white
    )
    
    summary_box_body = ParagraphStyle(
        "SummaryBoxBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#334155")
    )

    story = []
    
    for idx, page in enumerate(doc_data["pages"]):
        if idx > 0:
            story.append(PageBreak())
            
        if page.get("is_cover"):
            # Cover Page: Elegant, complete executive presentation
            crest_cell = Paragraph(
                "<font size=18 color='#f59e0b'><b>G</b></font><br/>"
                "<font size=6.5 color='#cbd5e1'>EST. 1892</font>",
                crest_style
            )
            univ_cell = Paragraph(
                "<font size=13 color='#ffffff'><b>GREENS UNIVERSITY</b></font><br/>"
                "<font size=7 color='#f59e0b'><b>SCIENTIA ET VIRTUS · UNITED KINGDOM · ROYAL CHARTER RC000842</b></font><br/>"
                "<font size=6.5 color='#c7d2fe'>Teaching Excellence Framework (TEF) Gold · Ranked Top 15 UK Universities</font>",
                univ_banner_style
            )
            banner_table = Table([[crest_cell, univ_cell]], colWidths=[48, 455])
            banner_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#002147')),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('TOPPADDING', (0,0), (-1,-1), 8),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                ('LEFTPADDING', (0,0), (-1,-1), 10),
                ('RIGHTPADDING', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (0,0), 'CENTER'),
            ]))
            story.append(banner_table)
            
            story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#c59b27"), spaceBefore=8, spaceAfter=10))
            story.append(Paragraph(doc_data["title"], doc_title_style))
            story.append(Paragraph(doc_data["subtitle"], doc_sub_style))
            
            # Metadata Table
            meta_data = [
                [Paragraph("<b>Document Ref:</b>", meta_label_style), Paragraph(f"GU-REG-2025/26-{doc_idx+1:02d}", meta_val_style),
                 Paragraph("<b>Academic Session:</b>", meta_label_style), Paragraph("2025 / 2026", meta_val_style)],
                [Paragraph("<b>Authoring Body:</b>", meta_label_style), Paragraph("Academic Registry & Council", meta_val_style),
                 Paragraph("<b>Approval Status:</b>", meta_label_style), Paragraph("Officially Ratified", meta_val_style)],
                [Paragraph("<b>Target Cohort:</b>", meta_label_style), Paragraph("All Enrolled Students", meta_val_style),
                 Paragraph("<b>Total Volume:</b>", meta_label_style), Paragraph("16 Structured Topic Pages", meta_val_style)],
            ]
            meta_table = Table(meta_data, colWidths=[105, 145, 110, 143])
            meta_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
                ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor('#cbd5e1')),
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
                ('TOPPADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('LEFTPADDING', (0,0), (-1,-1), 7),
                ('RIGHTPADDING', (0,0), (-1,-1), 7),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ]))
            story.append(meta_table)
            story.append(Spacer(1, 8))
            
            # Regulatory Notice Box
            notice_content = [
                [Paragraph(
                    "<font size=8 color='#002147'><b>OFFICIAL INSTITUTIONAL REGULATORY PUBLICATION</b></font><br/>"
                    "<font size=7.5 color='#334155'>This official publication sets forth standard university regulations, operational dates, student entitlements, and administrative workflows for Greens University during the 2025–2026 academic session. Each topic occupies a distinct section designed for institutional compliance, automated knowledge-base indexing, and AI student guidance benchmark evaluation.</font>",
                    notice_box_body
                )]
            ]
            notice_table = Table(notice_content, colWidths=[503])
            notice_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f1f5f9')),
                ('LINELEFT', (0,0), (0,0), 3.5, colors.HexColor('#002147')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
                ('TOPPADDING', (0,0), (-1,-1), 5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 5),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ]))
            story.append(notice_table)
            story.append(Spacer(1, 8))
            
            # Structure Heading & Body
            story.append(Paragraph(f"<b>{page['heading']}</b>", h1_style))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#e2e8f0"), spaceBefore=3, spaceAfter=5))
            story.append(Paragraph(page["body"], body_style))
            story.append(Spacer(1, 5))
            
            # Section Directory Table (Table of Contents summary)
            dir_data = [
                [Paragraph("<b>Sec</b>", table_head_style), Paragraph("<b>Title & Core Regulatory Subject</b>", table_head_style),
                 Paragraph("<b>Sec</b>", table_head_style), Paragraph("<b>Title & Core Regulatory Subject</b>", table_head_style)]
            ]
            
            toc_items = doc_data["pages"][1:]
            half = (len(toc_items) + 1) // 2
            left_items = toc_items[:half]
            right_items = toc_items[half:]
            
            for i in range(half):
                row = []
                l_item = left_items[i]
                sec_num_l = l_item["title"].split(".")[0].strip()
                sec_title_l = l_item["title"].split(".", 1)[-1].strip()
                row.extend([Paragraph(f"<b>{sec_num_l}</b>", table_cell_bold), Paragraph(sec_title_l, table_cell_norm)])
                
                if i < len(right_items):
                    r_item = right_items[i]
                    sec_num_r = r_item["title"].split(".")[0].strip()
                    sec_title_r = r_item["title"].split(".", 1)[-1].strip()
                    row.extend([Paragraph(f"<b>{sec_num_r}</b>", table_cell_bold), Paragraph(sec_title_r, table_cell_norm)])
                else:
                    row.extend([Paragraph("", table_cell_bold), Paragraph("", table_cell_norm)])
                dir_data.append(row)
                
            dir_table = Table(dir_data, colWidths=[26, 225, 26, 226])
            dir_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#002147')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
                ('TOPPADDING', (0,0), (-1,-1), 2),
                ('BOTTOMPADDING', (0,0), (-1,-1), 2),
                ('LEFTPADDING', (0,0), (-1,-1), 5),
                ('RIGHTPADDING', (0,0), (-1,-1), 5),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')])
            ]))
            story.append(dir_table)
            
        else:
            # Content Pages (Pages 2 through 16)
            sec_num = page["title"].split(".")[0].strip()
            sec_name = page["title"].split(".", 1)[-1].strip()
            
            header_table_data = [
                [
                    Paragraph(f"<font size=7.5 color='#c59b27'><b>SECTION {sec_num} OF 16 · STATUTORY REGULATION</b></font><br/><font size=12 color='#002147'><b>{page['title']}</b></font>", h1_style)
                ]
            ]
            header_table = Table(header_table_data, colWidths=[503])
            header_table.setStyle(TableStyle([
                ('TOPPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 0),
                ('LEFTPADDING', (0,0), (-1,-1), 0),
                ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ]))
            story.append(header_table)
            story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#002147"), spaceBefore=3, spaceAfter=7))
            
            # Verbatim paragraphs (Paragraph 1 and 2)
            for p in page["content"]:
                story.append(Paragraph(p, body_style))
                
            story.append(Paragraph("<b>Institutional Governance Directives & Procedural Standards</b>", h2_style))
            
            # Contextual institutional clauses
            clause_1 = (
                f"Under Greens University Academic Regulatory Framework (Ordinance 14.2), all institutional provisions relating to "
                f"'{sec_name}' require strict compliance with documented registry protocols. "
                f"Students are responsible for maintaining verified student profile records, monitoring official communication channels, "
                f"and fulfilling all regulatory milestones by the dates specified by the Senate."
            )
            clause_2 = (
                f"Requests for exceptional dispensation, deadline variance, or procedural review concerning {sec_name} "
                f"must be submitted with independent corroborating documentation to the competent University Registry Office. "
                f"Decisions are reviewed in accordance with UK Higher Education Quality Code benchmarks to ensure consistent and equitable academic standards."
            )
            story.append(Paragraph(clause_1, body_style))
            story.append(Paragraph(clause_2, body_style))
            
            # Structured Institutional Governance & Audit Matrix (Table)
            matrix_data = [
                [
                    Paragraph("<b>Regulatory Domain & Parameter</b>", table_head_style),
                    Paragraph("<b>Institutional Policy Mandate</b>", table_head_style),
                    Paragraph("<b>Governing Authority & SLA</b>", table_head_style)
                ],
                [
                    Paragraph("<b>Operational Timetable</b>", table_cell_bold),
                    Paragraph(f"Standard execution within published academic windows for {sec_name}. Unauthorized variance requires formal approval.", table_cell_norm),
                    Paragraph("Academic Registry<br/>Logged within 24 hrs", table_cell_norm)
                ],
                [
                    Paragraph("<b>Verification & Audit Standard</b>", table_cell_bold),
                    Paragraph("Digital verification via official University Portal; institutional records subject to statutory quality audits.", table_cell_norm),
                    Paragraph("Quality Assurance Office<br/>Periodic cohort audit", table_cell_norm)
                ],
                [
                    Paragraph("<b>Exceptional Grounds & Appeal</b>", table_cell_bold),
                    Paragraph("Formal petition procedure open to students with certified extenuating circumstances or administrative error.", table_cell_norm),
                    Paragraph("Student Appeals Board<br/>5 working days SLA", table_cell_norm)
                ]
            ]
            matrix_table = Table(matrix_data, colWidths=[128, 247, 128])
            matrix_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#002147')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
                ('TOPPADDING', (0,0), (-1,-1), 2.5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
                ('LEFTPADDING', (0,0), (-1,-1), 5),
                ('RIGHTPADDING', (0,0), (-1,-1), 5),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')])
            ]))
            story.append(matrix_table)
            story.append(Spacer(1, 6))
            
            # Key Advisory Summary Box
            advisory_data = [
                [Paragraph(
                    f"<font size=8 color='#002147'><b>KEY REGULATORY SUMMARY & ADVISORY DIRECTIVE</b></font><br/>"
                    f"<font size=7.5 color='#334155'>The regulations set forth in this section constitute the official institutional benchmark for {sec_name}. Students must retain all transaction receipts, digital submission tokens, and written confirmations.<br/>"
                    f"<b>• Mandatory Student Action:</b> Verify your record status in the Student Portal and report any discrepancies within 5 working days.<br/>"
                    f"<b>• Central Escalation Pathway:</b> For queries involving exceptional circumstances or formal appeals, contact the Central Student Hub (Riverside Building) or submit an inquiry ticket via the portal.</font>",
                    summary_box_body
                )]
            ]
            adv_table = Table(advisory_data, colWidths=[503])
            adv_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
                ('LINELEFT', (0,0), (0,0), 3.5, colors.HexColor('#002147')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
                ('TOPPADDING', (0,0), (-1,-1), 5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 5),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ]))
            story.append(adv_table)
            
    doc.build(story, canvasmaker=NumberedCanvas)
    
    # Also save an un-prefixed copy so both /api/download/01_... and /api/download/... work
    alt_filepath = os.path.join(PDF_OUTPUT_DIR, doc_data["filename"])
    if alt_filepath != filepath:
        shutil.copyfile(filepath, alt_filepath)
        
    print(f"Generated: {numbered_filename} & {doc_data['filename']}")

def main():
    print(f"Generating 7 official Greens University PDF documents in {PDF_OUTPUT_DIR}...")
    for idx, doc_data in enumerate(PDF_DOCUMENTS):
        generate_pdf(doc_data, doc_idx=idx)
    print("All 7 PDFs generated successfully with executive A4 styling!")

if __name__ == "__main__":
    main()
