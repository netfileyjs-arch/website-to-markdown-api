"""Save web pages as clean Markdown files.

    export RAPIDAPI_KEY=...
    python page_to_markdown.py https://en.wikipedia.org/wiki/Markdown https://www.gov.uk/income-tax-rates
"""
import os
import re
import sys
from pathlib import Path

import requests

HOST = "website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(urls):
    out = Path("markdown")
    out.mkdir(exist_ok=True)
    for url in urls:
        r = requests.get(f"https://{HOST}/page", headers=HEADERS, params={"url": url}, timeout=120)
        if r.status_code != 200:
            print(f"skipped {url}: HTTP {r.status_code} {r.text[:200]}")
            continue
        page = r.json()
        name = re.sub(r"\W+", "-", page["title"] or "page").strip("-").lower()[:80] + ".md"
        (out / name).write_text(f"---\ntitle: {page['title']}\nsource: {url}\n---\n\n{page['markdown']}\n", encoding="utf-8")
        print(f"{out / name}  {page['wordCount']} words")


if __name__ == "__main__":
    main(sys.argv[1:] or sys.exit(__doc__))
