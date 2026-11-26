import React from 'react';
import { UserCheck, Clock, Calendar, CreditCard, BookOpen, Key, HeartPulse, CheckCircle, Download } from 'lucide-react';

interface StudentServicesSectionProps {
  onOpenChat?: (prompt: string) => void;
}

export const StudentServicesSection: React.FC<StudentServicesSectionProps> = () => {
  const services = [
    {
      title: 'Registration & Enrolment',
      icon: <UserCheck size={22} color="var(--indigo)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '01_Student_Registration_Guidelines.pdf',
      desc: 'Annual student registration, online module selections, biographical data verification, and student ID card issuance.',
      chips: ['Standard Window: 1–18 Sep 2025', 'Late Window: 19–30 Sep 2025', 'Student Registry Riverside']
    },
    {
      title: 'Assessment Guidelines & Integrity',
      icon: <Clock size={22} color="var(--teal)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '02_Assessment_Guidelines.pdf',
      desc: 'Digital coursework submission standards, standard late submission penalties, exceptional circumstances, and AI ethics.',
      chips: ['24-hr Late Capped at 40%', '>24-hr Late Receives Zero', '15 Working Days Feedback']
    },
    {
      title: 'Academic Calendar & Schedules',
      icon: <Calendar size={22} color="var(--amber)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '03_Academic_Calendar.pdf',
      desc: 'Official teaching term dates, vacation periods, revision weeks, main examination blocks, and board result releases.',
      chips: ['Spring: 11 Jan – 26 Mar 2026', 'Exams: 7 Jun – 25 Jun 2026', 'Results: 16 Jul 2026']
    },
    {
      title: 'Tuition Fees & Payment Plans',
      icon: <CreditCard size={22} color="var(--indigo)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '04_University_Fees.pdf',
      desc: 'Fee schedules, flexible 3-stage instalment options, global payment gateways, and emergency hardship support.',
      chips: ['Instalments: 40% (Sep), 30% (Jan), 30% (Apr)', 'UG £9,250 · PG £10,800', 'Portal Invoicing']
    },
    {
      title: 'Library & Learning Facilities',
      icon: <BookOpen size={22} color="var(--teal)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '05_Library_Guidelines.pdf',
      desc: 'Quiet study desks, silent reading floors, group collaboration suites, electronic databases, and research support.',
      chips: ['Mon–Fri 08:00–20:00', 'UG 10 Books / 21 Days', 'Overdue £0.20/day']
    },
    {
      title: 'IT Infrastructure & User Accounts',
      icon: <Key size={22} color="var(--amber)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '06_IT_Support_Information.pdf',
      desc: 'Single sign-on institutional accounts, Microsoft 365 cloud email, GU-Student Wi-Fi, and self-service password resets.',
      chips: ['Self-Service Password Reset', 'GU-Student Wi-Fi', 'IT Help Centre Tickets']
    },
    {
      title: 'Wellbeing, Counselling & Health',
      icon: <HeartPulse size={22} color="var(--warn)" />,
      badge: 'Official Guide · 16 Pages',
      pdf: '07_Student_Wellbeing_Information.pdf',
      desc: 'Confidential one-to-one therapy, disability adjustments, study pressure advice, and practical wellbeing guidance.',
      chips: ['Mon–Fri 09:00–17:00 Hours', 'Student Portal > Support', 'Central Student Hub Ground Floor']
    }
  ];

  return (
    <div className="section-container">
      {/* Banner */}
      <div className="page-title-banner">
        <span className="crumb">Home / Student Services</span>
        <h1>Student Support Services</h1>
        <p className="lead">
          Verified university guidelines, administrative helpdesks, and student wellbeing support across all campuses.
        </p>
      </div>

      {/* Services List - Sleek, Minimal Cards */}
      <div className="services-dense-list">
        {services.map((s, idx) => (
          <div key={idx} className="service-dense-card">
            <div className="service-dense-header">
              <div className="service-card-icon-box">{s.icon}</div>
              <div className="service-dense-header-text">
                <span className="service-guide-badge">{s.badge}</span>
                <h2>{s.title}</h2>
              </div>
              <a
                href={`/api/download/${s.pdf}`}
                download={s.pdf}
                className="btn-download-pdf service-header-download"
                title={`Download official 16-page PDF for ${s.title}`}
              >
                <Download size={14} />
                <span>Download PDF</span>
              </a>
            </div>

            <p className="service-body-para" style={{ marginBottom: '10px' }}>{s.desc}</p>

            <div className="badge-chips-row">
              {s.chips.map((chip, cIdx) => (
                <span key={cIdx} className="badge-chip">
                  <CheckCircle size={13} color="var(--primary)" />
                  {chip}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>

      {/* Central Contact Info */}
      <div className="services-hub-contact">
        <div className="hub-contact-card">
          <h3>Central Student Hub</h3>
          <p>
            Ground Floor, Riverside Building · Mon–Fri 08:30–17:00 GMT · 📞 +44 (0)1632 960100 · ✉️ studentservices@greens.example
          </p>
        </div>
      </div>
    </div>
  );
};
