import sqlite3
from contextlib import contextmanager

DB_NAME = "database.db"

@contextmanager
def get_db_connection():
    """Контекстен мениджър за сигурна връзка с базата данни."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Позволява достъп до колоните по име
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Създава основните таблици в базата данни, ако не съществуват."""
    with get_db_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
    print("Базата данни е инициализирана успешно.")

if __name__ == "__main__":
    init_db()
