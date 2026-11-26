import React from 'react';
import { Calendar, Clock, CheckCircle, Download } from 'lucide-react';

interface CalendarSectionProps {
  onOpenChat?: (prompt: string) => void;
}

export const CalendarSection: React.FC<CalendarSectionProps> = ({ onOpenChat }) => {
  const calendarBlocks = [
    {
      title: '1. Academic Year Structure & Induction Framework',
      tag: 'Term Period 1',
      prompt: 'When does induction week begin and what happens during welcome week?',
      desc: 'Welcome and Induction Week followed by twelve weeks of Autumn term lectures and laboratory training.',
      chips: ['Induction: 7–11 Sep 2025', 'Autumn Term: 14 Sep – 11 Dec 2025', 'Week 6 Feedback Review']
    },
    {
      title: '2. Winter Vacation & Institutional Closure Schedule',
      tag: 'Vacation & Closures',
      prompt: 'What are the university closure dates during the winter vacation?',
      desc: 'Four-week academic recess for independent study and coursework consolidation with 24/7 campus security.',
      chips: ['Vacation: 14 Dec 2025 – 8 Jan 2026', 'Closed: 25 Dec, 28 Dec, 1 Jan', 'Halls & Library Open']
    },
    {
      title: '3. Spring Teaching Period & Mid-Year Break',
      tag: 'Term Period 2',
      prompt: 'When does the spring teaching period begin and end?',
      desc: 'Eleven weeks of instructional lectures, seminar debates, studio projects, and the Spring break recess.',
      chips: ['Spring Term: 11 Jan – 26 Mar 2026', 'Module Lock: 22 Jan (17:00 GMT)', 'Spring Vacation: 29 Mar – 9 Apr']
    },
    {
      title: '4. Summer Term, Main Examination Block & Boards',
      tag: 'Term Period 3 & Exams',
      prompt: 'When is the main assessment period and when are provisional marks released?',
      desc: 'Concluding module syllabi, structured revision masterclasses, formal exam blocks, and faculty board classifications.',
      chips: ['Summer Term: 12 Apr – 4 Jun 2026', 'Exam Block: 7 Jun – 25 Jun 2026', 'Results Released: 16 Jul 2026']
    }
  ];

  return (
    <div className="section-container">
      {/* Banner */}
      <div className="page-title-banner">
        <div className="calendar-banner-split">
          <div>
            <span className="crumb">Home / Calendar</span>
            <h1>Academic Calendar 2025/26</h1>
            <p className="lead">
              Official semester dates, fee deadlines, examination blocks, and university vacation schedules.
            </p>
          </div>
          <a
            href="/api/download/03_Academic_Calendar.pdf"
            download="03_Academic_Calendar.pdf"
            className="btn-download-pdf calendar-banner-download"
            title="Download Official Academic Calendar 16-Page PDF"
          >
            <Download size={15} />
            <span>Download Calendar PDF</span>
          </a>
        </div>
      </div>

      {/* Clean, Sleek Calendar Blocks */}
      <div className="calendar-detailed-container">
        {calendarBlocks.map((b, idx) => (
          <div key={idx} className="calendar-block-card">
            <div className="calendar-block-header">
              <div className="calendar-block-title-box">
                <span className="calendar-tag-badge">{b.tag}</span>
                <h2>{b.title}</h2>
              </div>
              <a
                href="/api/download/03_Academic_Calendar.pdf"
                download="03_Academic_Calendar.pdf"
                className="btn-download-pdf"
                title="Download 03 Academic Calendar PDF"
              >
                <Download size={14} />
                <span>Download PDF</span>
              </a>
            </div>

            <p className="calendar-body-para" style={{ marginBottom: '10px' }}>{b.desc}</p>

            <div className="badge-chips-row">
              {b.chips.map((chip, cIdx) => (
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
