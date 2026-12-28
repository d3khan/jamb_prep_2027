"""Keyword search helper for fact verification.

Sends queries to DuckDuckGo HTML endpoint and prints titles/snippets/links.
Never crashes on network errors; moves to next query.

Usage: python scripts/search_helper.py "query one" "query two" ...
"""
import sys, urllib.request, urllib.parse, re, html, time

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

def search(q, timeout=15):
    url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        page = r.read().decode("utf-8", "ignore")
    results = []
    # result blocks
    for m in re.finditer(
        r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', page, re.S):
        href, title = m.group(1), re.sub(r"<[^>]+>", "", m.group(2))
        results.append((html.unescape(title).strip(), href))
    snips = [html.unescape(re.sub(r"<[^>]+>", " ", s)).strip()
             for s in re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', page, re.S)]
    out = []
    for i, (title, href) in enumerate(results[:6]):
        # unwrap ddg redirect
        mm = re.search(r"uddg=([^&]+)", href)
        if mm:
            href = urllib.parse.unquote(mm.group(1))
        snip = snips[i] if i < len(snips) else ""
        out.append(f"[{i+1}] {title}\n    {href}\n    {snip[:300]}")
    return out

def main():
    queries = sys.argv[1:]
    if not queries:
        print('usage: search_helper.py "query" ...'); sys.exit(1)
    for q in queries:
        print(f"\n===== QUERY: {q} =====")
        try:
            res = search(q)
            if not res:
                print("  (no results parsed)")
            for r in res:
                print("  " + r.replace("\n", "\n  "))
        except Exception as e:
            print(f"  [network/parse error: {e}] - skipping")
        time.sleep(1.0)

if __name__ == "__main__":
    main()