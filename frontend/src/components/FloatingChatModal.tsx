import React, { useRef, useEffect } from 'react';
import { Send, Bot, X, Loader2 } from 'lucide-react';
import { MessageItem } from './MessageItem';
import { QuickPrompts } from './QuickPrompts';
import { Message } from '../types';

interface FloatingChatModalProps {
  isOpen: boolean;
  onClose: () => void;
  messages: Message[];
  loading: boolean;
  input: string;
  onInputChange: (val: string) => void;
  onSendMessage: (textToSend?: string) => void;
  onFeedback?: (logId: number, rating: number) => void;
}

export const FloatingChatModal: React.FC<FloatingChatModalProps> = ({
  isOpen,
  onClose,
  messages,
  loading,
  input,
  onInputChange,
  onSendMessage,
  onFeedback
}) => {
  const modalEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (isOpen) {
      modalEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }
  }, [messages, loading, isOpen]);

  if (!isOpen) return null;

  return (
    <div className="floating-chat-window">
      <div className="floating-chat-header">
        <div className="floating-brand">
          <div className="floating-logo">G</div>
          <div>
            <h4>Greens Assist</h4>
            <span>Powered by Gemini Flash</span>
          </div>
        </div>
        <button className="floating-close-btn" onClick={onClose} title="Close Assistant">
          <X size={18} />
        </button>
      </div>

      <div className="floating-thread">
        {messages.map((msg) => (
          <MessageItem key={msg.id} message={msg} onFeedback={onFeedback} />
        ))}
        {loading && (
          <div className="message-row assistant">
            <div className="bubble typing-indicator">
              <Loader2 size={15} className="animate-spin" />
              <span>Searching documents...</span>
            </div>
          </div>
        )}
        <div ref={modalEndRef} />
      </div>

      <QuickPrompts onSelectPrompt={onSendMessage} disabled={loading} />

      <form
        className="floating-composer"
        onSubmit={(e) => {
          e.preventDefault();
          onSendMessage();
        }}
      >
        <input
          type="text"
          className="floating-input"
          value={input}
          onChange={(e) => onInputChange(e.target.value)}
          placeholder="Ask fees, deadlines, IT..."
          disabled={loading}
          autoFocus
        />
        <button type="submit" className="floating-send-btn" disabled={loading || !input.trim()}>
          <Send size={15} />
        </button>
      </form>
    </div>
  );
};
