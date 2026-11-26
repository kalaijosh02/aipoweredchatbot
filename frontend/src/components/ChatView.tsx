import React, { useRef, useEffect } from 'react';
import { Send, Bot, Loader2 } from 'lucide-react';
import { Sidebar } from './Sidebar';
import { MessageItem } from './MessageItem';
import { QuickPrompts } from './QuickPrompts';
import { Message } from '../types';

interface ChatViewProps {
  messages: Message[];
  loading: boolean;
  input: string;
  onInputChange: (val: string) => void;
  onSendMessage: (textToSend?: string) => void;
  onFeedback?: (logId: number, rating: number) => void;
  onDownloadTranscript?: () => void;
}

export const ChatView: React.FC<ChatViewProps> = ({
  messages,
  loading,
  input,
  onInputChange,
  onSendMessage,
  onFeedback,
  onDownloadTranscript
}) => {
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  return (
    <div className="chat-layout">
      <Sidebar />

      <main className="chat-section">
        <div className="chat-banner">
          <div>
            <h3>
              <Bot size={18} style={{ display: 'inline', marginRight: 6, verticalAlign: 'middle', color: 'var(--indigo)' }} />
              Student Support Chat
            </h3>
            <p>RAG pipeline: TF-IDF retrieval + Google Gemini Flash + Refusal safeguard</p>
          </div>
          <div className="status-live">
            <span className="status-dot"></span>
            FastAPI & Gemini Connected
          </div>
        </div>

        <div className="messages-thread">
          {messages.map((msg) => (
            <MessageItem key={msg.id} message={msg} />
          ))}
          {loading && (
            <div className="message-row assistant">
              <div className="bubble typing-indicator">
                <Loader2 size={16} className="animate-spin" />
                <span>Searching documents and generating response...</span>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <QuickPrompts onSelectPrompt={onSendMessage} disabled={loading} />

        <form
          className="chat-composer"
          onSubmit={(e) => {
            e.preventDefault();
            onSendMessage();
          }}
        >
          <input
            type="text"
            className="composer-input"
            value={input}
            onChange={(e) => onInputChange(e.target.value)}
            placeholder="Ask an enquiry (e.g. tuition fees, exam hours, late penalties)..."
            disabled={loading}
          />
          <button type="submit" className="send-button" disabled={loading || !input.trim()}>
            <span>Send</span>
            <Send size={16} />
          </button>
        </form>
      </main>
    </div>
  );
};
