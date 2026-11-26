import React from 'react';
import { Sparkles, Moon, Sun } from 'lucide-react';

interface HeaderProps {
  theme: 'light' | 'dark';
  onToggleTheme: () => void;
}

export const Header: React.FC<HeaderProps> = ({ theme, onToggleTheme }) => {
  return (
    <header className="app-header">
      <div className="header-content">
        <div className="brand-wrapper">
          <div className="brand-logo">G</div>
          <div className="brand-info">
            <h1>Greens Assist</h1>
            <p>AI-Powered Student Support (MSc Project CMP060L050H)</p>
          </div>
        </div>
        <div className="header-actions">
          <span className="tech-badge">
            <Sparkles size={14} style={{ display: 'inline', marginRight: 4, verticalAlign: 'middle' }} />
            React + TypeScript + FastAPI + SQLite + Gemini AI
          </span>
          <button className="theme-btn" onClick={onToggleTheme} title="Toggle Dark/Light Mode">
            {theme === 'dark' ? <Sun size={16} /> : <Moon size={16} />}
            <span>{theme === 'dark' ? 'Light' : 'Dark'}</span>
          </button>
        </div>
      </div>
    </header>
  );
};
