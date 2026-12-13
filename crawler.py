import json
import re
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

def crawl(seed_urls, max_pages=30):
    visited = set()
    queue = list(seed_urls)
    pages = {}          # url -> {title, text}
    inverted_index = {} # word -> {url: count}

    while queue and len(visited) < max_pages:
        url = queue.pop(0)
        if url in visited:
            continue

        try:
            response = requests.get(url, timeout=5, headers={"User-Agent": "MyCustomBot/1.0"})
            if "text/html" not in response.headers.get("Content-Type", ""):
                continue
        except Exception:
            continue

        visited.add(url)
        print(f"Crawling ({len(visited)}/{max_pages}): {url}")

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title and soup.title.string else url
        text = soup.get_text(separator=" ", strip=True)
        pages[url] = {"title": title, "snippet": text[:200] + "..."}

        # Tokenize words and update the Inverted Index
        words = re.findall(r'\b[a-z0-9]{2,}\b', text.lower())
        for word in words:
            if word not in inverted_index:
                inverted_index[word] = {}
            inverted_index[word][url] = inverted_index[word].get(url, 0) + 1

        # Find new links to crawl
        for link in soup.find_all("a", href=True):
            full_url = urljoin(url, link["href"]).split("#")[0]
            if urlparse(full_url).scheme in ("http", "https") and full_url not in visited:
                queue.append(full_url)

    with open("index.json", "w", encoding="utf-8") as f:
        json.dump({"pages": pages, "index": inverted_index}, f)
    print("Done! Saved index.json")

if __name__ == "__main__":
    seed_sites = [
        "https://wikipedia.org",
        "https://modrinth.com",
        "https://reddit.com",
        "https://roblox.com",
        "https://youtube.com",
        "https://ycombinator.com",
        "https://bbc.com"
    ]
    # Increase max_pages to 300 (takes about 1-2 minutes to crawl)
    crawl(seed_sites, max_pages=300)

