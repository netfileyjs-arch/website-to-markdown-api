// Print a web page as Markdown. Node.js 18 or newer, no packages.
//   RAPIDAPI_KEY=... node page-to-markdown.mjs https://en.wikipedia.org/wiki/Markdown > page.md
const HOST = "website-to-markdown-clean-text-for-llm-rag.p.rapidapi.com";
const url = process.argv[2];
if (!url) throw new Error("usage: node page-to-markdown.mjs <url>");

const r = await fetch(`https://${HOST}/page?${new URLSearchParams({ url })}`, {
  headers: { "x-rapidapi-host": HOST, "x-rapidapi-key": process.env.RAPIDAPI_KEY },
});
if (!r.ok) throw new Error(`HTTP ${r.status} ${await r.text()}`);
const page = await r.json();
console.error(`${page.title} (${page.wordCount} words)`);
console.log(page.markdown);
