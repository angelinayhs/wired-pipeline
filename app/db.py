import sqlite3

DB_NAME = "wired.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS wired_articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        url TEXT UNIQUE,
        description TEXT,
        author TEXT,
        scraped_at TEXT,
        source TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_articles(articles):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for article in articles:
        cursor.execute("""
        INSERT OR IGNORE INTO wired_articles
        (title, url, description, author, scraped_at, source)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            article.get("title"),
            article.get("url"),
            article.get("description"),
            article.get("author"),
            article.get("scraped_at"),
            article.get("source")
        ))

    conn.commit()
    conn.close()