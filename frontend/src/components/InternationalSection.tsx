import React from 'react';
import { 
  Globe, Plane, Award, ShieldCheck, BookOpen, Download, CheckCircle
} from 'lucide-react';

interface InternationalSectionProps {
  onOpenChat: (prompt: string) => void;
}

export const InternationalSection: React.FC<InternationalSectionProps> = ({ onOpenChat }) => {
  const pillars = [
    {
      title: '1. English Language Requirements & Admissions',
      icon: <BookOpen size={22} color="var(--indigo)" />,
      pdf: '01_Student_Registration_Guidelines.pdf',
      desc: 'Academic English language proficiency standards for unconditional offers and CAS generation under UKVI sponsorship.',
      chips: [
        'IELTS 6.5 (min 6.0 in all bands)',
        'Pearson PTE 61 / TOEFL iBT 88',
        '6 & 10-Week Pre-sessional Tracks',
        'Valid for 2 Years'
      ]
    },
    {
      title: '2. Student Visa, CAS & BRP Card Collection',
      icon: <ShieldCheck size={22} color="var(--teal)" />,
      pdf: '01_Student_Registration_Guidelines.pdf',
      desc: 'Official UKVI Student Route visa sponsorship, CAS issuance criteria, maintenance funds, and campus BRP collection.',
      chips: [
        '£3,500 CAS Deposit Required',
        '£9,207 Maintenance (Held 28 Days)',
        'Collect BRP Within 10 Days (Room SH-04)',
        'Max 20 hrs/week Work During Term'
      ]
    },
    {
      title: '3. International Tuition Fees & Instalments',
      icon: <Award size={22} color="var(--amber)" />,
      pdf: '04_University_Fees.pdf',
      desc: 'Tuition rates, flexible 3-stage instalment schedules, and invoice management via the Student Portal.',
      chips: [
        'UG £9,250 · PG £10,800 Annual',
        'Instalments: 40% (Sep), 30% (Jan), 30% (Apr)',
        'Portal Invoice & Payment Support',
        'Finance Office: studentfees@greens.example'
      ]
    },
    {
      title: '4. Arrival, Induction & Orientation',
      icon: <Plane size={22} color="var(--indigo)" />,
      pdf: '03_Academic_Calendar.pdf',
      desc: 'Campus orientation, IT and library activation, welcome tours, and support from student-service teams.',
      chips: [
        'Welcome & Induction: 7–11 Sep 2025',
        'Autumn Teaching: 14 Sep – 11 Dec 2025',
        'Central Student Hub (Riverside)',
        'Library & IT Account Activation'
      ]
    }
  ];

  return (
    <div className="section-container">
      {/* Hero Banner */}
      <div className="page-title-banner intl-hero-banner">
        <span className="crumb">Home / International</span>
        <h1>International Student Hub</h1>
        <p className="lead">
          Essential guidelines, visa regulations, tuition schedules, and arrival support for our global student community.
        </p>
      </div>

      {/* Main 4 Sleek Pillars */}
      <div className="intl-vertical-stack">
        {pillars.map((p, idx) => (
          <div key={idx} className="info-block featured-intl-card intl-card-detailed">
            <div className="intl-card-header-row">
              <div className="card-top-icon">{p.icon}</div>
              <a
                href={`/api/download/${p.pdf}`}
                download={p.pdf}
                className="btn-download-pdf"
                title={`Download official PDF for ${p.title}`}
              >
                <Download size={14} />
                <span>Download PDF</span>
              </a>
            </div>
            <h3>{p.title}</h3>
            <p className="intl-body-para" style={{ marginBottom: '12px' }}>{p.desc}</p>
            
            <div className="badge-chips-row">
              {p.chips.map((chip, cIdx) => (
                <span key={cIdx} className="badge-chip">
                  <CheckCircle size={13} color="var(--primary)" />
                  {chip}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
