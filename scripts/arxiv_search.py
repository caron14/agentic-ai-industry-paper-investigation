#!/usr/bin/env python3
"""Collect candidate papers using the arXiv API.

- Dependencies are standard library only (urllib / xml.etree). Parses the
  arXiv API Atom feed.
- To respect rate limits, waits a default of 3 seconds between requests
  (fetching is serial; screening and writing are parallel).
- Output is JSON. Papers whose arxiv_id is already in papers/index.yaml
  are marked existing=true.
- Search targets are title, abstract, authors, and categories. Decide
  whether to adopt a paper only after checking the results.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "papers" / "index.yaml"
API_URL = "https://export.arxiv.org/api/query"

ATOM = {"atom": "http://www.w3.org/2005/Atom"}

# arXiv API queries for each domain (domain x search angle)
# This repository is focused on industrial use, so every query includes an industrial-context constraint.
DOMAIN_QUERIES: dict[tuple[str, str], str] = {
    ("01-foundations", "A"): 'all:"agentic AI" AND (all:industry OR all:industrial OR all:enterprise)',
    ("01-foundations", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:"case study" OR all:"field study" OR all:deployment) AND (all:industry OR all:enterprise OR all:business)',
    ("02-software-and-it-operations", "A"): '(all:"coding agent" OR all:"software agent") AND (all:enterprise OR all:production OR all:industry)',
    ("02-software-and-it-operations", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:"IT operations" OR all:DevOps OR all:incident) AND (all:enterprise OR all:industrial OR all:production)',
    ("03-enterprise-knowledge-work", "A"): '(all:"AI agent" OR all:"LLM agent") AND (all:"enterprise search" OR all:"document processing" OR all:"knowledge work")',
    ("03-enterprise-knowledge-work", "B"): '(all:"RAG agent" OR all:"research agent") AND (all:enterprise OR all:business OR all:workplace OR all:office)',
    ("04-customer-and-commerce", "A"): '(all:"AI agent" OR all:"LLM agent") AND (all:"customer support" OR all:"contact center" OR all:"customer service")',
    ("04-customer-and-commerce", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:sales OR all:marketing OR all:ecommerce OR all:retail) AND (all:enterprise OR all:business OR all:industry)',
    ("05-manufacturing-supply-chain-logistics", "A"): '(all:"AI agent" OR all:"LLM agent" OR all:"agentic AI") AND (all:manufacturing OR all:industrial OR all:factory)',
    ("05-manufacturing-supply-chain-logistics", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:"supply chain" OR all:logistics OR all:maintenance OR all:inspection) AND (all:industry OR all:industrial OR all:enterprise)',
    ("06-energy-infrastructure-mobility", "A"): '(all:"AI agent" OR all:"LLM agent" OR all:"agentic AI") AND (all:energy OR all:"power grid" OR all:telecom OR all:transport)',
    ("06-energy-infrastructure-mobility", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:construction OR all:agriculture OR all:utility OR all:infrastructure) AND (all:industry OR all:industrial OR all:enterprise)',
    ("07-healthcare-and-life-sciences", "A"): '(all:"AI agent" OR all:"LLM agent" OR all:"agentic AI") AND (all:healthcare OR all:medical OR all:clinical OR all:hospital)',
    ("07-healthcare-and-life-sciences", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:"drug discovery" OR all:pharmaceutical OR all:"life sciences") AND (all:industry OR all:enterprise OR all:production)',
    ("08-finance-insurance-legal-public", "A"): '(all:"AI agent" OR all:"LLM agent" OR all:"agentic AI") AND (all:finance OR all:financial OR all:insurance OR all:banking)',
    ("08-finance-insurance-legal-public", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:legal OR all:compliance OR all:"public sector" OR all:government) AND (all:enterprise OR all:industry OR all:workplace)',
    ("09-deployment-evaluation-governance", "A"): '(all:"AI agent" OR all:"LLM agent") AND (all:deployment OR all:production) AND (all:enterprise OR all:industrial OR all:industry)',
    ("09-deployment-evaluation-governance", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:"human-in-the-loop" OR all:governance OR all:security OR all:reliability OR all:evaluation) AND (all:enterprise OR all:industrial OR all:workplace)',
    ("10-retail", "A"): '(all:"AI agent" OR all:"LLM agent" OR all:"agentic AI") AND (all:retail OR all:"retail store" OR all:store operations)',
    ("10-retail", "B"): '(all:"AI agent" OR all:"LLM agent") AND (all:merchandising OR all:inventory OR all:pricing OR all:"shelf" OR all:ecommerce) AND (all:retail OR all:store OR all:shop)',
}

ID_RE = re.compile(r"(\d{4}\.\d{4,5})(?:v(\d+))?$")


def existing_ids() -> set[str]:
    if not INDEX_PATH.exists():
        return set()
    return set(re.findall(r'arxiv_id:\s*"?(\d{4}\.\d{4,5})"?', INDEX_PATH.read_text(encoding="utf-8")))


def parse_feed(xml_text: bytes) -> list[dict]:
    root = ET.fromstring(xml_text)
    papers: list[dict] = []
    for entry in root.findall("atom:entry", ATOM):
        abs_url = entry.findtext("atom:id", default="", namespaces=ATOM).strip()
        m = ID_RE.search(abs_url.rstrip("/"))
        if not m:
            continue
        arxiv_id, version = m.group(1), (f"v{m.group(2)}" if m.group(2) else "v1")
        title = " ".join(entry.findtext("atom:title", default="", namespaces=ATOM).split())
        authors = [a.findtext("atom:name", default="", namespaces=ATOM).strip()
                   for a in entry.findall("atom:author", ATOM)]
        published = entry.findtext("atom:published", default="", namespaces=ATOM)
        summary = " ".join(entry.findtext("atom:summary", default="", namespaces=ATOM).split())
        categories = [c.get("term", "") for c in entry.findall("atom:category", ATOM)]
        pdf_url = ""
        for link in entry.findall("atom:link", ATOM):
            if link.get("rel") == "pdf":
                pdf_url = link.get("href", "")
        papers.append({
            "arxiv_id": arxiv_id,
            "arxiv_version": version,
            "title": title,
            "authors": authors,
            "year": int(published[:4]) if published[:4].isdigit() else None,
            "categories": categories,
            "summary": summary,
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "pdf_url": pdf_url or f"https://arxiv.org/pdf/{arxiv_id}",
        })
    return papers


def fetch(query: str, max_results: int) -> list[dict]:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    url = f"{API_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "agentic-ai-industry-paper-investigation/arxiv_search (scripts/arxiv_search.py)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse_feed(resp.read())


def fetch_with_retries(query: str, max_results: int, delay: float, retries: int = 3) -> list[dict]:
    """Retry on 429/503 and connection errors with exponential backoff (to respect API rate limits)."""
    for attempt in range(retries + 1):
        try:
            return fetch(query, max_results)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == retries:
                raise
        except urllib.error.URLError:
            if attempt == retries:
                raise
        time.sleep(max(delay, 1.0) * (2 ** attempt))
    raise RuntimeError("unreachable")  # pragma: no cover


def main() -> int:
    ap = argparse.ArgumentParser(description="Collect candidate papers on industrial Agentic AI via the arXiv API")
    ap.add_argument("--query", action="append", default=[], help="arXiv API search query (repeatable)")
    ap.add_argument("--domain", help="Domain directory in docs/taxonomy.md (use together with --angle)")
    ap.add_argument("--angle", choices=["A", "B"], help="A=direct terms / B=method terms")
    ap.add_argument("--all-presets", action="store_true", help="Run all 20 domain x angle queries")
    ap.add_argument("--max-results", type=int, default=20, help="Maximum results per query (default 20)")
    ap.add_argument("--delay", type=float, default=3.0, help="Interval between requests in seconds (default 3.0)")
    ap.add_argument("--out", default="working/arxiv-search/results.json", help="Output JSON path")
    args = ap.parse_args()

    queries: list[tuple[str, str]] = [(q, q) for q in args.query]
    if args.all_presets:
        queries += [(f"{d}:{a}", q) for (d, a), q in DOMAIN_QUERIES.items()]
    elif args.domain and args.angle:
        key = (args.domain, args.angle)
        if key not in DOMAIN_QUERIES:
            ap.error(f"Unknown combination: {key} (available: {sorted(DOMAIN_QUERIES)})")
        queries.append((f"{key[0]}:{key[1]}", DOMAIN_QUERIES[key]))
    if not queries:
        ap.error("Specify one of --query / --domain+--angle / --all-presets")

    known = existing_ids()
    seen: dict[str, dict] = {}
    errors: list[str] = []
    for i, (label, query) in enumerate(queries):
        if i > 0:
            time.sleep(args.delay)
        try:
            results = fetch_with_retries(query, args.max_results, args.delay)
        except Exception as e:  # noqa: BLE001 - record the per-query failure and continue
            errors.append(f"{label}: {e}")
            continue
        for paper in results:
            paper["existing"] = paper["arxiv_id"] in known
            paper["query"] = label
            seen.setdefault(paper["arxiv_id"], paper)

    papers = sorted(seen.values(), key=lambda p: (-(p["year"] or 0), p["arxiv_id"]))
    out_path = ROOT / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "queries": [{"label": label, "query": q} for label, q in queries],
        "errors": errors,
        "count": len(papers),
        "new_count": sum(1 for p in papers if not p["existing"]),
        "existing_count": sum(1 for p in papers if p["existing"]),
        "papers": papers,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(papers)} papers to {out_path} (new {payload['new_count']} / existing {payload['existing_count']} / errors {len(errors)})")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
