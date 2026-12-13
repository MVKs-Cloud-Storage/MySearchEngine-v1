import json
import re
from flask import Flask, render_template, request

app = Flask(__name__)

with open("index.json", "r", encoding="utf-8") as f:
    data = json.load(f)
    PAGES = data["pages"]
    INDEX = data["index"]

def search(query):
    words = re.findall(r'\b[a-z0-9]{2,}\b', query.lower())
    scores = {}

    for word in words:
        if word in INDEX:
            for url, count in INDEX[word].items():
                # Boost score if the word is also in the page title
                title_bonus = 5 if word in PAGES[url]["title"].lower() else 0
                scores[url] = scores.get(url, 0) + count + title_bonus

    ranked_urls = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    return [{"url": url, "score": score, **PAGES[url]} for url, score in ranked_urls]

@app.route("/")
def home():
    query = request.args.get("q", "")
    results = search(query) if query else []
    return render_template("index.html", query=query, results=results)

if __name__ == "__main__":
    app.run(debug=True)
