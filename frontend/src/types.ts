export interface SourceReference {
  id: number;
  document: string;
  section: string;
  page: number;
  snippet: string;
  score: number;
  source_type?: 'pdf' | 'website' | 'portal';
  url?: string;
}

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  sources?: SourceReference[];
  isRefusal?: boolean;
  timestamp: string;
  logId?: number;
  rating?: number; // 1 for up, -1 for down
}

export interface DocumentMeta {
  document_name: string;
  chunk_count: number;
  sections: string;
  pdf_filename?: string;
  download_url?: string;
}

export interface DocumentChunk {
  id: number;
  document_name: string;
  section_title: string;
  page_number: number;
  content: string;
}

export interface TestCaseResult {
  id: number;
  category: string;
  question: string;
  expected: string;
  retrieved: string | null;
  score: number;
  is_supported: boolean;
  status: 'PASS' | 'FAIL';
}

export interface EvaluationReport {
  timestamp: string;
  total_tests: number;
  in_scope_accuracy: number;
  refusal_accuracy: number;
  overall_score: number;
  execution_time_ms: number;
  test_results: TestCaseResult[];
}

export interface ChatAuditLog {
  id: number;
  timestamp: string;
  query: string;
  retrieved_sources: string;
  response: string;
  was_refusal: number;
  rating: number | null;
}

export type NavTab = 'home' | 'international' | 'services' | 'news' | 'calendar' | 'chat';
