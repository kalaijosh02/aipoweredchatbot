import React from 'react';
import {
  Calendar,
  BookOpen,
  Clock,
  FileText,
  ArrowRight,
  MessageSquare,
  Award,
  Globe,
  GraduationCap,
  Users,
  Building,
  ShieldCheck,
  CheckCircle2
} from 'lucide-react';
import { NavTab } from '../types';

interface HomeSectionProps {
  onSelectTab: (tab: NavTab) => void;
  onOpenChat: (initialPrompt?: string) => void;
}

export const HomeSection: React.FC<HomeSectionProps> = ({ onSelectTab, onOpenChat }) => {
  return (
    <div className="home-view">
      {/* Hero Banner with Authentic UK University Presentation */}
      <section className="hero-banner">
        <div className="hero-container">
          <div className="hero-left">
            <div className="hero-badge-row">
              <span className="hero-pill">Academic Year 2025/26 Enrolment</span>
              <span className="hero-rank-pill">TEF Gold Rated · Top 15 UK</span>
            </div>
            
            <h1 className="hero-title">
              Where Ambition Meets Discovery.
            </h1>
            <p className="hero-lead">
              Welcome to <strong>Greens University</strong>. From world-ranked degrees and pioneering research to comprehensive student support and 24/7 AI-guided assistance, your journey starts here.
            </p>

            <div className="hero-buttons">
              <button className="btn-primary-amber" onClick={() => onSelectTab('services')}>
                <span>Explore Student Services</span>
                <ArrowRight size={16} />
              </button>
              <button
                className="btn-outline-white"
                onClick={() => onOpenChat('When does the spring teaching period begin and end?')}
              >
                <MessageSquare size={16} />
                <span>Ask Greens AI</span>
              </button>
            </div>
          </div>

          {/* Key Dates Card */}
          <aside className="hero-dates-card">
            <div className="dates-header">
              <Calendar size={18} color="var(--amber)" />
              <div>
                <h3>Academic Dates (2025/26)</h3>
                <span className="dates-sub">Official Institutional Milestones</span>
              </div>
            </div>
            <dl className="dates-list">
              <div className="date-row">
                <dt>Spring Teaching Period</dt>
                <dd><strong>11 Jan – 26 Mar 2026</strong></dd>
              </div>
              <div className="date-row highlight-row">
                <dt>Fee Instalment 2 (30%)</dt>
                <dd><strong>15 Jan 2026</strong></dd>
              </div>
              <div className="date-row">
                <dt>Spring Vacation (Closure 29 Mar)</dt>
                <dd>29 Mar – 9 Apr 2026</dd>
              </div>
              <div className="date-row">
                <dt>Summer Teaching Period</dt>
                <dd><strong>12 Apr – 4 Jun 2026</strong></dd>
              </div>
              <div className="date-row">
                <dt>Main Assessment Period</dt>
                <dd><strong>7 Jun – 25 Jun 2026</strong></dd>
              </div>
              <div className="date-row">
                <dt>Provisional Results</dt>
                <dd><strong>16 Jul 2026</strong></dd>
              </div>
            </dl>
            <button
              className="dates-ask-btn"
              onClick={() => onSelectTab('calendar')}
            >
              <Calendar size={13} /> View Academic Calendar →
            </button>
          </aside>
        </div>
      </section>

      {/* Accolades & Rankings Bar */}
      <section className="rankings-bar">
        <div className="rankings-container">
          <div className="ranking-item">
            <Award size={28} className="ranking-icon" />
            <div>
              <strong>Top 15 UK</strong>
              <span>Guardian University Guide</span>
            </div>
          </div>
          <div className="ranking-item">
            <GraduationCap size={28} className="ranking-icon" />
            <div>
              <strong>94.8% Employability</strong>
              <span>HESA Graduate Outcomes</span>
            </div>
          </div>
          <div className="ranking-item">
            <Globe size={28} className="ranking-icon" />
            <div>
              <strong>120+ Nationalities</strong>
              <span>Global Student Community</span>
            </div>
          </div>
          <div className="ranking-item">
            <ShieldCheck size={28} className="ranking-icon" />
            <div>
              <strong>TEF Gold Rated</strong>
              <span>Teaching Excellence Framework</span>
            </div>
          </div>
        </div>
      </section>

      {/* Gateway by Study Level */}
      <section className="page-section study-gateways">
        <div className="section-header">
          <div>
            <span className="section-eyebrow">Explore Greens</span>
            <h2>Study at a World-Class University</h2>
            <p>Choose your pathway to an internationally recognised qualification.</p>
          </div>
        </div>

        <div className="gateway-grid">
          <div className="gateway-card">
            <div className="gateway-img ug-img">
              <span className="gateway-tag">Undergraduate</span>
            </div>
            <div className="gateway-content">
              <h3>Undergraduate Degrees</h3>
              <p>Explore 140+ bachelor programmes with integrated industry placements and study abroad opportunities.</p>
              <ul className="gateway-bullets">
                <li><CheckCircle2 size={13} /> 3-Year & 4-Year Sandwich Degrees</li>
                <li><CheckCircle2 size={13} /> Guaranteed 1st Year Accommodation</li>
              </ul>
              <button className="gateway-btn" onClick={() => onSelectTab('services')}>
                Explore Programmes <ArrowRight size={14} />
              </button>
            </div>
          </div>

          <div className="gateway-card">
            <div className="gateway-img pg-img">
              <span className="gateway-tag">Postgraduate</span>
            </div>
            <div className="gateway-content">
              <h3>Postgraduate & Masters</h3>
              <p>Advance your career with accredited MSc, MA, and doctoral programmes supported by research grants.</p>
              <ul className="gateway-bullets">
                <li><CheckCircle2 size={13} /> Flexible Full-time & Part-time Study</li>
                <li><CheckCircle2 size={13} /> £2,000 Alumni Fee Discount</li>
              </ul>
              <button className="gateway-btn" onClick={() => onSelectTab('services')}>
                Postgraduate Study <ArrowRight size={14} />
              </button>
            </div>
          </div>

          <div className="gateway-card">
            <div className="gateway-img int-img">
              <span className="gateway-tag">International</span>
            </div>
            <div className="gateway-content">
              <h3>International Students</h3>
              <p>Join students from over 120 nations with tailored visa support, pre-sessional English, and merit scholarships.</p>
              <ul className="gateway-bullets">
                <li><CheckCircle2 size={13} /> IELTS 6.5 / TOEFL 88 Guidance</li>
                <li><CheckCircle2 size={13} /> CAS & UK Student Visa Advice</li>
              </ul>
              <button className="gateway-btn" onClick={() => onSelectTab('international')}>
                International Hub <ArrowRight size={14} />
              </button>
            </div>
          </div>

          <div className="gateway-card">
            <div className="gateway-img life-img">
              <span className="gateway-tag">Campus Life</span>
            </div>
            <div className="gateway-content">
              <h3>Student Life & Union</h3>
              <p>Experience an vibrant campus with 140+ student societies, world-class sports facilities, and events.</p>
              <ul className="gateway-bullets">
                <li><CheckCircle2 size={13} /> State-of-the-Art Sports Complex</li>
                <li><CheckCircle2 size={13} /> Active Student Union & Societies</li>
              </ul>
              <button className="gateway-btn" onClick={() => onSelectTab('news')}>
                Discover Campus <ArrowRight size={14} />
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Official Guidelines & Student Services Direct Helpdesk */}
      <section className="page-section official-support">
        <div className="section-header">
          <div>
            <span className="section-eyebrow">Student Hub</span>
            <h2>Official University Guidelines & Support</h2>
            <p>Grounded knowledge base backed by our verified institutional documents.</p>
          </div>
          <button className="btn-link" onClick={() => onSelectTab('services')}>
            View all 8 service areas <ArrowRight size={14} />
          </button>
        </div>

        <div className="services-grid">
          <div className="service-card" onClick={() => onSelectTab('services')}>
            <div className="service-icon"><FileText size={22} color="var(--indigo)" /></div>
            <h3>Registration & Enrolment</h3>
            <p>Annual registration window (1–18 Sep 2025), late request window (19–30 Sep), and Student ID issuance.</p>
          </div>

          <div className="service-card" onClick={() => onSelectTab('services')}>
            <div className="service-icon"><Clock size={22} color="var(--teal)" /></div>
            <h3>Assessment Guidelines</h3>
            <p>VLE coursework submissions, 24-hour late submissions capped at 40%, extensions, and formal appeals.</p>
          </div>

          <div className="service-card" onClick={() => onSelectTab('calendar')}>
            <div className="service-icon"><Calendar size={22} color="var(--amber)" /></div>
            <h3>Academic Calendar</h3>
            <p>Spring term (11 Jan – 26 Mar), summer term (12 Apr – 4 Jun), and main assessment block (7–25 June 2026).</p>
          </div>

          <div className="service-card" onClick={() => onSelectTab('international')}>
            <div className="service-icon"><Globe size={22} color="var(--teal)" /></div>
            <h3>International & Visas</h3>
            <p>IELTS 6.5 requirements, CAS issuance, UK Student Visa rules, and campus BRP card collection within 10 days.</p>
          </div>

          <div className="service-card" onClick={() => onSelectTab('services')}>
            <div className="service-icon"><Award size={22} color="var(--indigo)" /></div>
            <h3>Tuition Fees & Instalments</h3>
            <p>UG fee £9,250, PG fee £10,800, and 3-stage instalments due 18 Sep 2025, 15 Jan 2026, and 16 Apr 2026.</p>
          </div>

          <div className="service-card" onClick={() => onSelectTab('services')}>
            <div className="service-icon"><BookOpen size={22} color="var(--teal)" /></div>
            <h3>Main Library & Study Spaces</h3>
            <p>Standard hours (Mon–Fri 08:00–20:00, Sat 10:00–16:00, Sun 12:00–16:00), UG 10 books / 21 days borrowing.</p>
          </div>
        </div>
      </section>

      {/* University News Preview */}
      <section className="page-section home-news-preview">
        <div className="section-header">
          <div>
            <span className="section-eyebrow">Campus Dispatch</span>
            <h2>University News & Announcements</h2>
            <p>Latest bulletins, research breakthroughs, and campus developments.</p>
          </div>
          <button className="btn-link" onClick={() => onSelectTab('news')}>
            Read all news <ArrowRight size={14} />
          </button>
        </div>

        <div className="news-cards-row">
          <article className="news-card-item">
            <div className="news-card-meta">
              <span className="news-tag campus">Academic Calendar</span>
              <span className="news-date">11 January 2026</span>
            </div>
            <h3>Spring Teaching Period Officially Commences</h3>
            <p>The sample spring teaching period runs from 11 January to 26 March 2026. Students should verify their VLE timetable.</p>
            <button className="news-inline-btn" onClick={() => onSelectTab('news')}>
              Read bulletin →
            </button>
          </article>

          <article className="news-card-item">
            <div className="news-card-meta">
              <span className="news-tag library">Library</span>
              <span className="news-date">8 January 2026</span>
            </div>
            <h3>Library Confirms Weekday & Weekend Opening Hours</h3>
            <p>Library hours run Mon–Fri 08:00–20:00, Sat 10:00–16:00, Sun 12:00–16:00 with quiet study and 10-book borrowing limits.</p>
            <button className="news-inline-btn" onClick={() => onSelectTab('news')}>
              View library update →
            </button>
          </article>

          <article className="news-card-item">
            <div className="news-card-meta">
              <span className="news-tag finance">Student Finance</span>
              <span className="news-date">5 January 2026</span>
            </div>
            <h3>Tuition Fee Second Instalment Due 15 January 2026</h3>
            <p>The second 30% instalment for self-funding students falls due on 15 January 2026 via the Student Portal payment route.</p>
            <button className="news-inline-btn" onClick={() => onSelectTab('news')}>
              Read full article →
            </button>
          </article>
        </div>
      </section>
    </div>
  );
};
