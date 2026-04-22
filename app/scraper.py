import json
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def build_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver


def scrape_wired(min_articles=50):
    driver = build_driver()
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://www.wired.com")
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        articles = []
        seen = set()

        last_height = driver.execute_script("return document.body.scrollHeight")

        while len(articles) < min_articles:
            links = driver.find_elements(By.TAG_NAME, "a")

            for link in links:
                try:
                    href = link.get_attribute("href")
                    text = link.text.strip()

                    if not href or "wired.com/story/" not in href:
                        continue
                    if href in seen:
                        continue
                    if not text:
                        continue

                    seen.add(href)

                    articles.append({
                        "title": text.split("\n")[0].strip(),
                        "url": href,
                        "description": "",
                        "author": "ByUnknown",
                        "scraped_at": datetime.utcnow().isoformat(),
                        "source": "Wired.com"
                    })

                    if len(articles) >= min_articles:
                        break
                except Exception:
                    continue

            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        with open("data/wired_articles.json", "w", encoding="utf-8") as f:
            json.dump(articles, f, ensure_ascii=False, indent=2)

        print(f"Berhasil scrape {len(articles)} artikel")

    finally:
        driver.quit()


if __name__ == "__main__":
    scrape_wired(50)