import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "knowledge_base.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS document_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            section_title TEXT NOT NULL,
            page_number INTEGER NOT NULL,
            content TEXT NOT NULL,
            source_type TEXT DEFAULT 'pdf',
            url TEXT DEFAULT NULL
        )
    """)
   
    try:
        cursor.execute("ALTER TABLE document_chunks ADD COLUMN source_type TEXT DEFAULT 'pdf'")
    except sqlite3.OperationalError:
        pass
    try:
        cursor.execute("ALTER TABLE document_chunks ADD COLUMN url TEXT DEFAULT NULL")
    except sqlite3.OperationalError:
        pass

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            query TEXT NOT NULL,
            retrieved_sources TEXT,
            response TEXT NOT NULL,
            was_refusal BOOLEAN NOT NULL,
            rating INTEGER DEFAULT NULL
        )
    """)
    # Ensure rating column exists if table was created previously
    try:
        cursor.execute("ALTER TABLE chat_logs ADD COLUMN rating INTEGER DEFAULT NULL")
    except sqlite3.OperationalError:
        pass
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DB_PATH)
