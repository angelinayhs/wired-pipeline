from datetime import datetime

def clean_articles(articles):
    cleaned = []

    for article in articles:
        item = article.copy()

        raw_date = item.get("scraped_at", "")
        try:
            dt = datetime.fromisoformat(raw_date.replace("Z", ""))
            item["scraped_at"] = dt.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            item["scraped_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        item["title"] = (item.get("title") or "").strip()
        item["url"] = (item.get("url") or "").strip()
        item["description"] = (item.get("description") or "").strip()
        item["author"] = (item.get("author") or "ByUnknown").strip()
        item["source"] = (item.get("source") or "Wired.com").strip()

        cleaned.append(item)

    return cleaned