import React from 'react';
import { CreditCard, Clock, BookOpen, Key, AlertTriangle, Calendar, UserCheck, Globe } from 'lucide-react';

interface QuickPromptsProps {
  onSelectPrompt: (promptText: string) => void;
  disabled: boolean;
}

export const QuickPrompts: React.FC<QuickPromptsProps> = ({ onSelectPrompt, disabled }) => {
  const prompts = [
    { label: 'Registration', text: 'What is the process for student registration and who needs to register?', icon: <UserCheck size={14} /> },
    { label: 'Late Penalty', text: 'What is the rule or penalty for submitting an assessment after the deadline?', icon: <Clock size={14} /> },
    { label: 'Spring Dates', text: 'When does the spring teaching period begin and end?', icon: <Calendar size={14} /> },
    { label: 'Fee Instalments', text: 'Can I pay my tuition fees in instalments?', icon: <CreditCard size={14} /> },
    { label: 'Library Hours', text: 'What are the library opening hours and borrowing entitlements?', icon: <BookOpen size={14} /> },
    { label: 'Password Reset', text: 'How can I reset my forgotten password and unlock my account?', icon: <Key size={14} /> },
    { label: 'Wellbeing Support', text: 'How do I contact the student wellbeing team or request an appointment?', icon: <Globe size={14} /> },
    { label: 'Refusal Test', text: 'Can I land a helicopter on the university campus roof?', icon: <AlertTriangle size={14} color="var(--warn)" />, isOutOfScope: true }
  ];

  return (
    <div className="quick-prompts-bar">
      {prompts.map((p, idx) => (
        <button
          key={idx}
          className={`prompt-pill ${p.isOutOfScope ? 'out-of-scope' : ''}`}
          onClick={() => onSelectPrompt(p.text)}
          disabled={disabled}
        >
          {p.icon}
          <span>{p.label}</span>
        </button>
      ))}
    </div>
  );
};
