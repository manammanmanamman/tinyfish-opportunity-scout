"""End-to-end TinySearch → TinyFetch workflow for live opportunity discovery.

The command makes one Search request and fetches up to 10 result pages.
No Agent or scheduled Monitor is started automatically.
"""
from __future__ import annotations
import argparse
import json
from tinyfish_client import search_web, fetch_pages

def discover_and_read(query: str, *, limit: int = 5, include_domains: str | None = None,
                      api_key: str | None = None, search_fn=search_web,
                      fetch_fn=fetch_pages) -> dict:
    if not 1 <= limit <= 10:
        raise ValueError("limit must be between 1 and 10.")
    found = search_fn(
        query,
        api_key=api_key,
        purpose="Find public opportunities and read their official source pages for human verification.",
        include_domains=include_domains,
    )
    hits = found.get("results", [])
    selected = [h for h in hits if isinstance(h, dict) and h.get("url")][:limit]
    if not selected:
        return {"query": query, "search": found, "pages": {"results": [], "errors": []}}
    pages = fetch_fn(
        [h["url"] for h in selected],
        api_key=api_key,
        purpose="Extract the full public opportunity brief, eligibility, deliverables, and deadline.",
        format="markdown",
        ttl=0,
    )
    return {"query": query, "search": found, "pages": pages}

def main():
    parser = argparse.ArgumentParser(description="Discover and read live public opportunities with TinyFish Search + Fetch.")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--limit", type=int, default=5, help="Number of pages to fetch (1-10)")
    parser.add_argument("--domains", default=None, help="Comma-separated domain allowlist")
    args = parser.parse_args()
    print(json.dumps(discover_and_read(args.query, limit=args.limit, include_domains=args.domains),
                     ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
