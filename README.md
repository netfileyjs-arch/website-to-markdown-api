# Website to Markdown API - Python, Node.js, cURL and n8n examples

Send a link, get the readable part of the page as Markdown: headings, lists, tables, code and links stay, menus, footers and ads go. The examples here save pages as `.md` files and turn a documentation site into chunks for a vector database.

API: [Website to Markdown - Clean Text for LLM & RAG](https://rapidapi.com/sugared-ship-tools-api/api/website-to-markdown-clean-text-for-llm-rag) on RapidAPI. The free plan has 300 requests a month and stops at the limit.

**Try it without a key:** [open the live demo](https://rapid.152-69-237-176.sslip.io/?utm_source=github&utm_campaign=markdown#markdown) and paste your own input.

## Quick start

1. Get a key: open the [pricing page](https://rapidapi.com/sugared-ship-tools-api/api/website-to-markdown-clean-text-for-llm-rag/pricing), pick **BASIC** (free) and copy your key from the playground.
2. Run an example:

```bash
git clone https://github.com/netfileyjs-arch/website-to-markdown-api
cd website-to-markdown-api
pip install requests        # only for the Python examples
export RAPIDAPI_KEY=your-key
```

```text
$ python python/site_to_chunks.py https://docs.python.org/3/tutorial/ 3
   373 words  https://docs.python.org/3/tutorial/
   764 words  https://docs.python.org/3/tutorial/appetite.html
  5733 words  https://docs.python.org/3/tutorial/controlflow.html
71 chunks written to chunks.jsonl
```

## Examples

| File | What it does | Run |
|---|---|---|
| [`python/page_to_markdown.py`](python/page_to_markdown.py) | Web pages to `.md` files | `python python/page_to_markdown.py https://en.wikipedia.org/wiki/Markdown` |
| [`python/site_to_chunks.py`](python/site_to_chunks.py) | A docs site to `chunks.jsonl` for RAG, each chunk with its headings | `python python/site_to_chunks.py https://docs.python.org/3/tutorial/ 3` |
| [`node/page-to-markdown.mjs`](node/page-to-markdown.mjs) | One page to standard output, no packages | `node node/page-to-markdown.mjs https://example.com` |

### cURL

```bash
curl "https://website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com/page?url=https%3A%2F%2Fwww.gov.uk%2Fincome-tax-rates" \
  -H "x-rapidapi-host: website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

Answer (shortened):

```json
{
  "url": "https://www.gov.uk/income-tax-rates",
  "title": "Income Tax rates and Personal Allowances",
  "description": "Personal Allowance, Income Tax rates, bands and thresholds.",
  "markdown": "# Income Tax rates and Personal Allowances\n\n[Skip contents](https://www.gov.uk/income-tax-rates#guide-contents)\n\n# Current rates and allowances\n\nHow m...",
  "wordCount": 473,
  "language": "en",
  "elapsedMs": 1652
}
```

## No code: n8n, Make, Zapier

**n8n:** import [`n8n/website-to-markdown-api.json`](n8n/website-to-markdown-api.json) (menu > *Import from File*) and put your key in the HTTP Request node. The workflow reads one address and returns the Markdown. Put your AI node or database after it.

In Make add **HTTP > Make a request**, in Zapier **Webhooks by Zapier > Custom Request**:

| Field | Value |
|---|---|
| URL | `https://website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com/page` |
| Method | GET |
| Header `x-rapidapi-host` | `website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com` |
| Header `x-rapidapi-key` | your key |
| Query string | `url` = `https://www.gov.uk/income-tax-rates` |

## Good to know

- It does not run JavaScript. A page that builds its text in the browser comes back short. Render it yourself and send the HTML to `POST /from-html`.
- It follows robots.txt and does not get around logins, paywalls or bot protection.
- PDF files are not converted.

## When you do not need this API

Converting HTML you already have, on your own machine, is a solved problem: use [turndown](https://github.com/mixmark-io/turndown) in JavaScript or [markdownify](https://github.com/matthewwithanm/python-markdownify) in Python. This API is for the other part: fetching the page, finding the main text and cutting it into chunks.

## Price

| Plan | Price / month | Requests / month |
|---|---|---|
| BASIC | Free | 300 |
| PRO | $5.99 | 10,000 |
| ULTRA | $24.99 | 60,000 |
| MEGA | $69.99 | 200,000 |

Prices are those of the [RapidAPI page](https://rapidapi.com/sugared-ship-tools-api/api/website-to-markdown-clean-text-for-llm-rag/pricing), which is always the current one.

## More tools

Same maker, same style: [PDF Merge and Split API](https://github.com/netfileyjs-arch/pdf-merge-split-api), [PDF Compress API](https://github.com/netfileyjs-arch/pdf-compress-api), [App Store Reviews API](https://github.com/netfileyjs-arch/app-store-reviews-api), [Disposable Email Check API](https://github.com/netfileyjs-arch/disposable-email-check-api). All of them: [sugared-ship-tools](https://github.com/netfileyjs-arch/sugared-ship-tools).

Found a bug or need another example? Open an issue.

The code in this repository is MIT licensed. It is maintained by Sugared Ship Tools, the maker of the API.
