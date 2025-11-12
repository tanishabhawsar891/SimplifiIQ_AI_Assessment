import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

URL_FILE = "urls.txt"
OUTPUT = "scrape_summary.csv"


def fetch_page(url, timeout=10):
    try:
        r = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        return r.text
    except Exception as e:
        print(f"FETCH ERROR for {url}: {e}")
        return None


def extract_meta(html):
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else ""
    desc_tag = soup.find("meta", {"name": "description"}) or soup.find(
        "meta", {"property": "og:description"}
    )
    description = desc_tag.get("content", "").strip() if desc_tag else ""
    paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]
    body_text = "\n".join(paragraphs)[:3000]
    return title, description, body_text


def summarize_simple(text):
    # Simple extractive fallback: first few sentences/lines
    if not text:
        return ""
    lines = [ln for ln in text.split("\n") if ln.strip()]
    return " ".join(lines[:5])[:800]


# 🔹 Paste this new function exactly like this (keep indentation same)
def summarize_with_llm(text):
    if not API_KEY:
        return summarize_simple(text)  # fallback
    if not text:
        return ""

    endpoint = "https://api.example-llm.com/v1/summarize"  # replace with real API endpoint
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"text": text, "max_length": 200}

    try:
        resp = requests.post(endpoint, json=payload, headers=headers, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        return data.get("summary", summarize_simple(text))
    except Exception as e:
        print("LLM call failed:", e)
        return summarize_simple(text)


def main():
    if not os.path.exists(URL_FILE):
        print(f"{URL_FILE} not found. Create it and add URLs.")
        return

    urls = [line.strip() for line in open(URL_FILE) if line.strip()]
    rows = []

    for url in urls:
        print("Fetching:", url)
        html = fetch_page(url)
        if not html:
            rows.append({"url": url, "title": "", "meta_description": "", "summary": "FETCH_ERROR"})
            continue

        title, meta_desc, body = extract_meta(html)
        # 🔹 Replace the old line:
        # summary = summarize_simple(body)
        # 🔹 With this new one:
        summary = summarize_with_llm(body)

        rows.append({
            "url": url,
            "title": title,
            "meta_description": meta_desc,
            "summary": summary
        })

        time.sleep(1)  # polite delay

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT, index=False)
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()