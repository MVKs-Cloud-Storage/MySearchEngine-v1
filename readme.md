# MySearchEngine

A custom search engine built from scratch in Python using a web crawler, inverted index, and Flask web interface.

## Features
- **Custom Web Crawler:** Scrapes web pages and follows links automatically.
- **Inverted Index:** Fast word-to-URL lookup stored in JSON.
- **Relevance Ranking:** Scores results based on word frequency and title matches.

## How to Run
1. Install dependencies:
   ```bash
   pip install requests beautifulsoup4 flask
   ```
2. Crawl pages to build the index:
   ```bash
   python crawler.py
   ```
3. Start the web server:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.
