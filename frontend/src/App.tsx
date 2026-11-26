import React, { useState, useEffect } from 'react';
import { Bot } from 'lucide-react';
import { Navbar } from './components/Navbar';
import { HomeSection } from './components/HomeSection';
import { InternationalSection } from './components/InternationalSection';
import { StudentServicesSection } from './components/StudentServicesSection';
import { NewsSection } from './components/NewsSection';
import { CalendarSection } from './components/CalendarSection';
import { KnowledgeBaseSection } from './components/KnowledgeBaseSection';
import { FloatingChatModal } from './components/FloatingChatModal';
import { Message, NavTab } from './types';
import './App.css';

const TAB_ROUTES: Record<NavTab, string> = {
  home: '/',
  international: '/international',
  services: '/services',
  news: '/news',
  calendar: '/calendar',
  chat: '/knowledge-base'
};

const ROUTE_TO_TAB: Record<string, NavTab> = {
  '': 'home',
  '/': 'home',
  '/home': 'home',
  '/international': 'international',
  '/services': 'services',
  '/news': 'news',
  '/calendar': 'calendar',
  '/knowledge-base': 'chat',
  '/knowledgebase': 'chat',
  '/chat': 'chat'
};

const PAGE_TITLES: Record<NavTab, string> = {
  home: 'Greens University | Excellence in Higher Education & Research',
  international: 'International Students & Visas | Greens University',
  services: 'Student Services & Academic Support | Greens University',
  news: 'University News & Research Bulletins | Greens University',
  calendar: 'Academic Calendar & Term Dates 2025/26 | Greens University',
  chat: 'Institutional Knowledge Base | Greens University'
};

const getTabFromLocation = (): NavTab => {
  const hash = window.location.hash.replace(/^#\/?/, '/').toLowerCase();
  if (hash && ROUTE_TO_TAB[hash]) {
    return ROUTE_TO_TAB[hash];
  }
  const path = window.location.pathname.toLowerCase().replace(/\/$/, '') || '/';
  return ROUTE_TO_TAB[path] || 'home';
};

export const App: React.FC = () => {
  const [theme, setTheme] = useState<'light' | 'dark'>('light');
  const [activeTab, setActiveTab] = useState<NavTab>(() => getTabFromLocation());
  const [isChatModalOpen, setIsChatModalOpen] = useState(false);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome-1',
      role: 'assistant',
      content: 'Hello! I am Greens Assist, your AI student support assistant.',
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    }
  ]);

  const navigateToTab = (tab: NavTab, replace = false) => {
    setActiveTab(tab);
    const targetPath = TAB_ROUTES[tab] || '/';
    if (window.location.pathname !== targetPath) {
      if (replace) {
        window.history.replaceState({ tab }, '', targetPath);
      } else {
        window.history.pushState({ tab }, '', targetPath);
      }
    }
    document.title = PAGE_TITLES[tab] || 'Greens University';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  useEffect(() => {
    const currentTab = getTabFromLocation();
    document.title = PAGE_TITLES[currentTab] || 'Greens University';

    const handlePopState = () => {
      const tab = getTabFromLocation();
      setActiveTab(tab);
      document.title = PAGE_TITLES[tab] || 'Greens University';
      window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    window.addEventListener('popstate', handlePopState);
    window.addEventListener('hashchange', handlePopState);
    return () => {
      window.removeEventListener('popstate', handlePopState);
      window.removeEventListener('hashchange', handlePopState);
    };
  }, []);

  const toggleTheme = () => {
    setTheme((prev) => (prev === 'light' ? 'dark' : 'light'));
  };

  const openChatWithPrompt = (promptText?: string) => {
    setIsChatModalOpen(true);
    if (promptText) {
      handleSendMessage(promptText);
    }
  };

  const handleFeedback = async (logId: number, rating: number) => {
    try {
      await fetch('/api/feedback', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ log_id: logId, rating })
      });
      setMessages((prev) =>
        prev.map((m) => (m.logId === logId ? { ...m, rating } : m))
      );
    } catch (err) {
      console.error('Failed to submit feedback:', err);
    }
  };

  const handleDownloadTranscript = () => {
    const textLines = messages.map(
      (m) =>
        `[${m.timestamp}] ${m.role.toUpperCase()}:\n${m.content}\n` +
        (m.sources && m.sources.length
          ? `Sources:\n` +
            m.sources
              .map(
                (s) =>
                  ` - ${s.document} (${s.section}, p.${s.page}) [Match: ${Math.round(
                    s.score * 100
                  )}%]\n   "${s.snippet}"`
              )
              .join('\n') +
            '\n'
          : '') +
        (m.rating ? `Feedback Rating: ${m.rating > 0 ? '+1 (Helpful)' : '-1 (Unhelpful)'}\n` : '') +
        '------------------------------------------------------------\n'
    );

    const header = [
      '============================================================',
      'GREENS UNIVERSITY - STUDENT SUPPORT CHAT TRANSCRIPT',
      `Exported: ${new Date().toLocaleString()}`,
      `Total Messages: ${messages.length}`,
      '============================================================\n\n'
    ].join('\n');

    const blob = new Blob([header + textLines.join('\n')], {
      type: 'text/plain;charset=utf-8'
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `greens-transcript-${new Date().toISOString().slice(0, 10)}.txt`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleSendMessage = async (textToSend?: string) => {
    const query = (textToSend || input).trim();
    if (!query || loading) return;

    const userMessage: Message = {
      id: 'msg-' + Date.now(),
      role: 'user',
      content: query,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages((prev) => [...prev, userMessage]);
    if (!textToSend) setInput('');
    setLoading(true);

    try {
      const historyPayload = messages.slice(-4).map((m) => ({
        role: m.role,
        content: m.content
      }));

      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: query, history: historyPayload })
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || 'Server encountered an error');
      }

      const botMessage: Message = {
        id: 'bot-' + Date.now(),
        role: 'assistant',
        content: data.answer,
        sources: data.sources,
        isRefusal: data.is_refusal,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        logId: data.log_id
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (err: any) {
      const errorMessage: Message = {
        id: 'err-' + Date.now(),
        role: 'assistant',
        content: `⚠️ Error contacting university support server: ${err.message}. Please check that the FastAPI backend is running on port 8888.`,
        isRefusal: true,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <Navbar
        activeTab={activeTab}
        onSelectTab={(tab) => navigateToTab(tab)}
        theme={theme}
        onToggleTheme={toggleTheme}
        onOpenChat={openChatWithPrompt}
      />

      <div className="page-body">
        {activeTab === 'home' && (
          <HomeSection onSelectTab={(tab) => navigateToTab(tab)} onOpenChat={openChatWithPrompt} />
        )}
        {activeTab === 'international' && (
          <InternationalSection onOpenChat={openChatWithPrompt} />
        )}
        {activeTab === 'services' && (
          <StudentServicesSection onOpenChat={openChatWithPrompt} />
        )}
        {activeTab === 'news' && <NewsSection />}
        {activeTab === 'calendar' && (
          <CalendarSection onOpenChat={openChatWithPrompt} />
        )}
        {activeTab === 'chat' && (
          <KnowledgeBaseSection onOpenChat={openChatWithPrompt} />
        )}
      </div>

      {/* Floating Chat Trigger Button (Hidden when modal is open) */}
      {!isChatModalOpen && (
        <button
          className="floating-chat-trigger"
          onClick={() => setIsChatModalOpen(true)}
          title="Ask Greens AI Assistant"
        >
          <Bot size={22} />
          <span>Ask Greens</span>
        </button>
      )}

      {/* Floating Chat Modal */}
      <FloatingChatModal
        isOpen={isChatModalOpen}
        onClose={() => setIsChatModalOpen(false)}
        messages={messages}
        loading={loading}
        input={input}
        onInputChange={setInput}
        onSendMessage={handleSendMessage}
        onFeedback={handleFeedback}
      />

      {/* Authentic University Mega Footer */}
      <footer className="univ-footer">
        <div className="footer-top-grid">
          {/* Column 1: University Identity */}
          <div className="footer-col col-brand">
            <div className="footer-brand-title">
              <span className="footer-crest">G</span>
              <div>
                <strong>GREENS UNIVERSITY</strong>
                <span className="footer-motto">Scientia et Virtus · Est. 1892</span>
              </div>
            </div>
            <p className="footer-address">
              1 Riverside Walk, Greens Campus<br />
              Greens Campus, GR1 2UN, United Kingdom<br />
              General Enquiries: +44 (0)1632 960100
            </p>
            <div className="footer-accreditations">
              <span className="accred-pill">UKVI Highly Trusted Sponsor</span>
              <span className="accred-pill">TEF Gold Excellence</span>
            </div>
          </div>

          {/* Column 2: Study & Admissions */}
          <div className="footer-col">
            <h4>Study at Greens</h4>
            <ul>
              <li><button onClick={() => navigateToTab('home')}>Undergraduate Degrees</button></li>
              <li><button onClick={() => navigateToTab('home')}>Postgraduate & Masters</button></li>
              <li><button onClick={() => navigateToTab('international')}>International Admissions</button></li>
              <li><button onClick={() => openChatWithPrompt('What are the English language requirements for international applicants?')}>English Requirements (IELTS 6.5)</button></li>
              <li><button onClick={() => navigateToTab('calendar')}>Academic Calendar & Term Dates</button></li>
            </ul>
          </div>

          {/* Column 3: Student Services & Life */}
          <div className="footer-col">
            <h4>Student Support</h4>
            <ul>
              <li><button onClick={() => navigateToTab('services')}>Central Student Hub</button></li>
              <li><button onClick={() => openChatWithPrompt('When is the Semester 2 tuition fee due and can I pay in instalments?')}>Tuition Fees & Instalments</button></li>
              <li><button onClick={() => openChatWithPrompt('What time does the library close during exam weeks?')}>Main Library (Midnight Opening)</button></li>
              <li><button onClick={() => openChatWithPrompt('How do I reset my university password?')}>IT Helpdesk & Wi-Fi</button></li>
              <li><button onClick={() => openChatWithPrompt('When are the student wellbeing drop-in sessions?')}>Mental Health & Wellbeing</button></li>
            </ul>
          </div>

          {/* Column 4: Student Resources & AI */}
          <div className="footer-col">
            <h4>Academic Support</h4>
            <ul>
              <li><button onClick={() => navigateToTab('services')}>Academic Regulatory Framework</button></li>
              <li><button onClick={() => navigateToTab('chat')}>Greens AI Knowledge Base</button></li>
              <li><button onClick={() => navigateToTab('news')}>Campus News & Bulletins</button></li>
              <li><button onClick={() => openChatWithPrompt('What is the penalty for submitting coursework 3 days late?')}>Assessment Guidelines (Late Penalties)</button></li>
              <li><button onClick={() => openChatWithPrompt('How do I register for modules and when does enrolment close?')}>Module Enrolment Guidelines</button></li>
            </ul>
          </div>
        </div>

        {/* Bottom Legal Ribbon */}
        <div className="footer-bottom-bar">
          <div className="footer-legal-container">
            <p>© 2026 Greens University. Registered Higher Education Provider (PRN: 10048291). Royal Charter RC000842.</p>
            <div className="footer-legal-links">
              <span>Privacy & Cookies</span>
              <span>·</span>
              <span>Accessibility Statement</span>
              <span>·</span>
              <span>Freedom of Information</span>
              <span>·</span>
              <span>Terms of Use</span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
