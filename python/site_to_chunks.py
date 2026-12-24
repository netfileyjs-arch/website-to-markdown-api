"""Turn a documentation site into chunks.jsonl, ready for an embedding model (RAG).

    export RAPIDAPI_KEY=...
    python site_to_chunks.py https://docs.python.org/3/tutorial/ 5

The start address sets the scope: a start page in /3/tutorial/ stays in /3/tutorial/.
One call reads up to 5 pages on the free plan (15 / 30 / 50 on the paid plans).
"""
import json
import os
import sys

import requests

HOST = "website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(start, pages):
    r = requests.get(f"https://{HOST}/site", headers=HEADERS, timeout=170,
                     params={"url": start, "maxPages": pages, "chunkSize": 1000, "chunkOverlap": 100})
    r.raise_for_status()
    n = 0
    with open("chunks.jsonl", "w", encoding="utf-8") as f:
        for page in r.json()["pages"]:
            if page.get("error"):
                print("skipped", page["url"], page["error"])
                continue
            for i, c in enumerate(page.get("chunks") or []):
                f.write(json.dumps({"id": f"{page['url']}#{i}", "url": page["url"], "title": page["title"],
                                    "headings": c["headings"], "text": c["text"]}, ensure_ascii=False) + "\n")
                n += 1
            print(f"{page['wordCount']:6} words  {page['url']}")
    print(f"{n} chunks written to chunks.jsonl")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5)
