import React, { useEffect, useState } from 'react';
import { BookOpen, FileText } from 'lucide-react';
import { DocumentMeta } from '../types';

export const Sidebar: React.FC = () => {
  const [docs, setDocs] = useState<DocumentMeta[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/documents')
      .then((res) => res.json())
      .then((data: DocumentMeta[]) => {
        setDocs(data);
        setLoading(false);
      })
      .catch((err) => {
        console.warn('Failed to fetch document metadata:', err);
        setLoading(false);
      });
  }, []);

  return (
    <aside className="kb-sidebar">
      <h2>
        <BookOpen size={20} color="var(--indigo)" />
        Knowledge Base
      </h2>
      <p className="kb-desc">
        {docs.length || 8} Synthetic university documents vectorized via TF-IDF & stored in SQLite:
      </p>

      {loading ? (
        <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>Loading documents...</div>
      ) : (
        <ul className="doc-list">
          {docs.length > 0 ? (
            docs.map((d, i) => (
              <li key={i} className="doc-card">
                <div className="doc-title">
                  <FileText size={16} color="var(--teal)" />
                  {d.document_name}
                </div>
                <div className="doc-meta">{d.sections.replace(/ \| /g, ' · ')}</div>
                <span className="chunk-badge">{d.chunk_count} chunks indexed</span>
              </li>
            ))
          ) : (
            <>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 1. Student Registration Guidelines</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 2. Assessment Guidelines</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 3. Academic Calendar</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 4. University Fees</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 5. Library Guidelines</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 6. IT Support Information</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 7. Student Wellbeing Information</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
              <li className="doc-card">
                <div className="doc-title"><FileText size={16} /> 8. International Student Guidelines</div>
                <span className="chunk-badge">2 chunks</span>
              </li>
            </>
          )}
        </ul>
      )}
    </aside>
  );
};
