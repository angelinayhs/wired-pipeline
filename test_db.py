from app.db import init_db, insert_articles
from app.transform import clean_articles
import json

# Buat tabel
init_db()

# Load JSON
with open("data/wired_articles.json", "r", encoding="utf-8") as f:
    articles = json.load(f)

# Transform
cleaned = clean_articles(articles)

# Insert ke DB
insert_articles(cleaned)

print("Data berhasil masuk ke database")