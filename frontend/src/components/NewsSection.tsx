import React from 'react';
import { Calendar } from 'lucide-react';

interface NewsSectionProps {
  onOpenChat?: (prompt: string) => void;
}

export const NewsSection: React.FC<NewsSectionProps> = ({ onOpenChat }) => {
  const newsArticles = [
    {
      title: 'University Library Confirms Term Hours & Borrowing Entitlements',
      date: '12 November 2025',
      author: 'University Library',
      tag: 'Facilities & Study',
      prompt: 'What are the library opening hours and borrowing entitlements?',
      desc: 'Under official Library Guidelines, weekday hours run 08:00–20:00, Saturday 10:00–16:00, and Sunday 12:00–16:00. Undergraduate students may borrow up to 10 standard books for 21 days.'
    },
    {
      title: 'Academic Registry Issues Assessment Submission & Late Policy Rules',
      date: '4 November 2025',
      author: 'Academic Registry',
      tag: 'Academic Regulations',
      prompt: 'What is the rule or penalty for submitting an assessment after the deadline?',
      desc: 'Summative coursework must be submitted via the VLE. Work submitted within 24 hours after the deadline may be capped at 40% for undergraduate modules; submissions over 24 hours late receive zero.'
    },
    {
      title: 'Finance Office Publishes 3-Stage Tuition Fee Instalment Schedule',
      date: '28 October 2025',
      author: 'Finance Office',
      tag: 'Student Finance',
      prompt: 'Can I pay my tuition fees in instalments?',
      desc: 'Sample tuition fee instalments are scheduled as 40% by 18 September 2025, 30% by 15 January 2026, and 30% by 16 April 2026. Payments are managed securely through the Student Portal.'
    },
    {
      title: 'Student Wellbeing Service Confirms Appointment Booking Procedures',
      date: '19 October 2025',
      author: 'Student Wellbeing',
      tag: 'Wellbeing & Health',
      prompt: 'How do I contact the student wellbeing team or request an appointment?',
      desc: 'Confidential appointment hours operate Monday to Friday 09:00–17:00. Students can request one-to-one wellbeing support through Student Portal > Student Support or visit the Central Student Hub.'
    }
  ];

  return (
    <div className="section-container">
      {/* Banner */}
      <div className="page-title-banner">
        <span className="crumb">Home / News</span>
        <h1>Campus News & Announcements</h1>
        <p className="lead">
          Official institutional news bulletins and regulatory announcements from Greens University.
        </p>
      </div>

      {/* Clean News Grid */}
      <div className="news-dense-feed">
        {newsArticles.map((article, idx) => (
          <article key={idx} className="news-dense-card">
            <div className="news-dense-header">
              <div className="news-dense-meta">
                <span className="news-tag-pill">{article.tag}</span>
                <span className="news-date-text">
                  <Calendar size={13} style={{ display: 'inline', marginRight: 4 }} />
                  {article.date}
                </span>
                <span className="news-author-text">· {article.author}</span>
              </div>
              <h2 className="news-dense-title">{article.title}</h2>
            </div>

            <p className="news-body-para">{article.desc}</p>
          </article>
        ))}
      </div>
    </div>
  );
};
