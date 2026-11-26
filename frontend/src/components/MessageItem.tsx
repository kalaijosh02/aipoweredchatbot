import React, { useState } from 'react';
import { AlertCircle, ChevronDown, ChevronUp, ThumbsUp, ThumbsDown, Check } from 'lucide-react';
import { Message, SourceReference } from '../types';

interface MessageItemProps {
  message: Message;
  onFeedback?: (logId: number, rating: number) => void;
}

export const MessageItem: React.FC<MessageItemProps> = ({ message, onFeedback }) => {
  const [expandedSourceId, setExpandedSourceId] = useState<number | null>(null);
  const [submittedRating, setSubmittedRating] = useState<number | null>(message.rating || null);

  const toggleSource = (id: number) => {
    setExpandedSourceId(expandedSourceId === id ? null : id);
  };

  const handleRating = (val: number) => {
    if (submittedRating !== null) return;
    setSubmittedRating(val);
    if (message.logId && onFeedback) {
      onFeedback(message.logId, val);
    }
  };

  const renderFormattedText = (text: string) => {
    const lines = text.split('\n');
    return lines.map((line, idx) => {
      let formatted = line.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
      // Format markdown links: [Title](url) -> <a href="url" class="chat-link" target="_blank">$Title</a>
      formatted = formatted.replace(
        /\[(.*?)\]\((.*?)\)/g,
        '<a href="$2" class="chat-markdown-link" target="_blank" rel="noopener noreferrer">$1 ↗</a>'
      );
      return (
        <span key={idx}>
          <span dangerouslySetInnerHTML={{ __html: formatted }} />
          {idx < lines.length - 1 && <br />}
        </span>
      );
    });
  };

  return (
    <div className={`message-row ${message.role} ${message.isRefusal ? 'refusal' : ''}`}>
      <div className="bubble">
        {message.isRefusal && (
          <div className="refusal-tag">
            <AlertCircle size={14} />
            <span>Refusal Safeguard Triggered (Out of Scope)</span>
          </div>
        )}

        <div>{renderFormattedText(message.content)}</div>

        {message.sources && message.sources.length > 0 && (
          <div className="sources-container">
            <div className="sources-header">
              <span>Supporting Verified Sources ({message.sources.length}):</span>
            </div>
            {message.sources.map((src: SourceReference) => {
              const isWeb = src.source_type === 'website' || !!src.url;
              return (
                <div key={src.id} className="source-item">
                  <div className="source-item-row">
                    <button
                      type="button"
                      className={`source-chip ${isWeb ? 'web-chip' : ''}`}
                      onClick={() => toggleSource(src.id)}
                      title="Click to view extracted source chunk"
                    >
                      {isWeb ? 'Website' : 'PDF'} — {src.document} — {src.section} {!isWeb && `(p.${src.page})`} · {Math.round(src.score * 100)}% Match
                      {expandedSourceId === src.id ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
                    </button>
                  </div>
                  {expandedSourceId === src.id && (
                    <div className="source-quote">
                      "{src.snippet}"
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}

        {/* Feedback thumbs for assistant responses (excluding initial welcome greeting) */}
        {message.role === 'assistant' && message.id !== 'welcome-1' && (
          <div className="feedback-bar">
            {submittedRating ? (
              <span className="feedback-thanks">
                <Check size={12} /> Feedback recorded
              </span>
            ) : (
              <>
                <span className="feedback-prompt">Was this helpful?</span>
                <button
                  type="button"
                  className="feedback-btn"
                  onClick={() => handleRating(1)}
                  title="Helpful response"
                >
                  <ThumbsUp size={13} />
                </button>
                <button
                  type="button"
                  className="feedback-btn"
                  onClick={() => handleRating(-1)}
                  title="Not helpful / inaccurate"
                >
                  <ThumbsDown size={13} />
                </button>
              </>
            )}
            <span className="timestamp-tag">{message.timestamp}</span>
          </div>
        )}
      </div>
    </div>
  );
};
