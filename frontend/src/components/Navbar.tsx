import React from 'react';
import { NavTab } from '../types';

interface NavbarProps {
  activeTab: NavTab;
  onSelectTab: (tab: NavTab) => void;
  theme?: 'light' | 'dark';
  onToggleTheme?: () => void;
  onOpenChat: (initialPrompt?: string) => void;
}

const NAV_LINKS: { tab: NavTab; label: string; path: string; isSpecial?: boolean }[] = [
  { tab: 'home', label: 'Home', path: '/' },
  { tab: 'international', label: 'International', path: '/international' },
  { tab: 'services', label: 'Services', path: '/services' },
  { tab: 'news', label: 'News', path: '/news' },
  { tab: 'calendar', label: 'Calendar', path: '/calendar' },
  { tab: 'chat', label: 'Knowledge Base', path: '/knowledge-base' },
];

export const Navbar: React.FC<NavbarProps> = ({
  activeTab,
  onSelectTab,
  onOpenChat
}) => {
  return (
    <header className="univ-header">
      {/* Main University Brand & Navigation Bar */}
      <div className="main-nav">
        <div className="nav-container">
          <a
            href="/"
            className="univ-logo"
            onClick={(e) => {
              e.preventDefault();
              onSelectTab('home');
            }}
          >
            {/* Heraldic Shield Crest */}
            <div className="univ-crest">
              <svg viewBox="0 0 100 120" className="crest-svg" aria-label="Greens University Crest">
                <path d="M50 5 L90 20 L90 70 C90 95 50 115 50 115 C50 115 10 95 10 70 L10 20 Z" fill="#002147" stroke="#c59b27" strokeWidth="4" />
                <path d="M50 12 L84 25 L84 68 C84 90 50 107 50 107 C50 107 16 90 16 68 L16 25 Z" fill="#0b1b3d" />
                <path d="M50 20 L50 95 M18 55 L82 55" stroke="#c59b27" strokeWidth="2.5" />
                {/* Book icon */}
                <path d="M30 40 Q40 37 50 42 Q60 37 70 40 L70 50 Q60 47 50 52 Q40 47 30 50 Z" fill="#ffffff" stroke="#c59b27" strokeWidth="1" />
                {/* Star / Sun in upper quadrant */}
                <circle cx="35" cy="30" r="4" fill="#c59b27" />
                <circle cx="65" cy="30" r="4" fill="#c59b27" />
                {/* Letter G */}
                <text x="50" y="86" textAnchor="middle" fill="#c59b27" fontSize="24" fontFamily="Georgia, serif" fontWeight="bold">G</text>
              </svg>
            </div>
            <div className="brand-titles">
              <span className="logo-name">GREENS</span>
              <span className="logo-sub">UNIVERSITY</span>
            </div>
          </a>

          {/* Navigation Links */}
          <nav className="nav-menu">
            {NAV_LINKS.map(({ tab, label, path, isSpecial }) => (
              <a
                key={tab}
                href={path}
                className={`nav-item ${isSpecial ? 'eval-tab' : ''} ${activeTab === tab ? 'active' : ''}`}
                onClick={(e) => {
                  e.preventDefault();
                  onSelectTab(tab);
                }}
              >
                {label}
              </a>
            ))}
          </nav>

          {/* Right Action: Live Blinking Prototype Button */}
          <div className="nav-actions">
            <button
              type="button"
              className="prototype-btn"
              onClick={() => onOpenChat()}
              title="Launch Live Greens Assist AI Prototype"
            >
              <span className="prototype-beacon">
                <span className="prototype-pulse-ring" />
                <span className="prototype-pulse-dot" />
              </span>
              <span className="prototype-label">Prototype</span>
            </button>
          </div>
        </div>
      </div>
    </header>
  );
};
