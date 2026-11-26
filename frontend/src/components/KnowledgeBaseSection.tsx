import React, { useState, useEffect } from 'react';
import { Search, Download } from 'lucide-react';
import { DocumentChunk, DocumentMeta } from '../types';

interface KnowledgeBaseSectionProps {
  onOpenChat?: (initialPrompt?: string) => void;
}

export const KnowledgeBaseSection: React.FC<KnowledgeBaseSectionProps> = ({ onOpenChat }) => {
  const [docs, setDocs] = useState<DocumentMeta[]>([]);
  const [chunks, setChunks] = useState<DocumentChunk[]>([]);
  const [searchFilter, setSearchFilter] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      fetch('/api/documents').then((r) => r.json()),
      fetch('/api/chunks').then((r) => r.json())
    ])
      .then(([docsData, chunksData]) => {
        setDocs(docsData);
        setChunks(chunksData);
        setLoading(false);
      })
      .catch((err) => {
        console.error('Failed to load knowledge base:', err);
        setLoading(false);
      });
  }, []);

  const filteredDocs = docs.filter((d) => {
    const q = searchFilter.toLowerCase();
    const matchesDoc = d.document_name.toLowerCase().includes(q) || d.sections.toLowerCase().includes(q);
    const matchesChunk = chunks.some(
      (c) => c.document_name === d.document_name && c.content.toLowerCase().includes(q)
    );
    return matchesDoc || matchesChunk;
  });

  return (
    <div className="section-container">
      {/* Knowledge Base Header Banner */}
      <div className="page-title-banner kb-hero-banner">
        <span className="crumb">Home / Knowledge Base</span>
        <h1>Institutional Knowledge Base</h1>
        <p className="lead">
          Official 16-page university handbooks and policy documents indexed for grounded Greens AI student support.
        </p>
      </div>

      {/* Search & Filter Bar */}
      <div className="kb-search-container">
        <div className="kb-search-box">
          <Search size={18} className="kb-search-icon" />
          <input
            type="text"
            placeholder="Search guidelines, rules, sections, or policy text (e.g. late penalty, IELTS, fees, library)..."
            value={searchFilter}
            onChange={(e) => setSearchFilter(e.target.value)}
          />
          {searchFilter && (
            <button className="kb-clear-btn" onClick={() => setSearchFilter('')}>
              Clear
            </button>
          )}
        </div>
        <div className="kb-results-count">
          Showing <strong>{filteredDocs.length}</strong> of {docs.length || 7} official documents
        </div>
      </div>

      {/* Document Repository Cards */}
      {loading ? (
        <div className="kb-loading">Loading verified documents from database...</div>
      ) : (
        <div className="kb-docs-list">
          {filteredDocs.map((doc, idx) => {
            return (
              <div key={idx} className="kb-doc-card">
                <div className="kb-doc-header">
                  <div className="kb-doc-title-group">
                    <span className="kb-doc-badge">Doc #{idx + 1}</span>
                    <div className="kb-doc-info">
                      <h3>{doc.document_name}</h3>
                      <p className="kb-doc-sections">{doc.sections.replace(/ \| /g, ' · ')}</p>
                    </div>
                  </div>
                  <div className="kb-doc-actions">
                    <a
                      href={doc.download_url || `/api/download/${doc.document_name.replace(/ /g, '_')}.pdf`}
                      download={`${doc.document_name}.pdf`}
                      className="btn-download-pdf kb-download-btn"
                      title={`Download official 16-page PDF for ${doc.document_name}`}
                    >
                      <Download size={13} />
                      <span>Download PDF</span>
                    </a>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
