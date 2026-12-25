#!/usr/bin/env python3
"""Machine-check research claims: does each quoted passage really appear on its source page?

Usage: python3 verify_claims.py <cache_dir> <slug> [<slug> ...]
Reads   research/deep/claims/<slug>.jsonl
Writes  research/deep/validation/<slug>.json  and prints a one-line summary per slug.

Statuses: exact (normalised substring), near (>= 80% of the quote's word 4-grams on the page),
not_found (page fetched, quote absent), fetch_failed (could not get readable text), no_quote.
This checks that quotes are real. It does not check that a quote supports its claim.
"""
import sys, os, json, re, hashlib, subprocess, unicodedata, concurrent.futures as cf
import requests, urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "Accept-Language": "en-IN,en;q=0.9"}

def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("\u00ad", "").replace("\u200b", "").replace("\ufeff", "")
    s = re.sub(r"[\u2018\u2019\u201a\u2032]", "'", s)
    s = re.sub(r"[\u201c\u201d\u201e\u2033]", '"', s)
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", s)
    return re.sub(r"\s+", " ", s).strip().lower()

def fetch(url, cache):
    key = hashlib.sha1(url.encode()).hexdigest()
    tpath = os.path.join(cache, key + ".txt")
    mpath = os.path.join(cache, key + ".meta")
    if os.path.exists(tpath) and os.path.exists(mpath):
        return open(tpath, encoding="utf-8", errors="ignore").read(), json.load(open(mpath))
    meta = {"http": None, "tls_verified": True, "kind": None, "error": None}
    text = ""
    try:
        fetch_url = url
        if "reddit.com/" in url and "/comments/" in url:
            fetch_url = url.split("?")[0].rstrip("/") + "/.json?limit=500&raw_json=1"
        try:
            r = requests.get(fetch_url, headers=UA, timeout=30, allow_redirects=True)
        except requests.exceptions.SSLError:
            meta["tls_verified"] = False
            r = requests.get(fetch_url, headers=UA, timeout=30, allow_redirects=True, verify=False)
        meta["http"] = r.status_code
        ctype = r.headers.get("content-type", "").lower()
        body = r.content
        if "pdf" in ctype or body[:5] == b"%PDF-" or url.lower().split("?")[0].endswith(".pdf"):
            meta["kind"] = "pdf"
            raw = os.path.join(cache, key + ".pdf")
            open(raw, "wb").write(body)
            p = subprocess.run(["pdftotext", "-layout", raw, "-"], capture_output=True, timeout=120)
            text = p.stdout.decode("utf-8", errors="ignore")
        elif "html" in ctype or b"<html" in body[:2000].lower() or b"<!doctype" in body[:200].lower():
            meta["kind"] = "html"
            soup = BeautifulSoup(body, "lxml")
            for t in soup(["script", "style", "noscript"]):
                t.decompose()
            text = soup.get_text(" ")
        else:
            meta["kind"] = "text"
            text = body.decode("utf-8", errors="ignore")
    except Exception as e:  # noqa
        meta["error"] = type(e).__name__ + ": " + str(e)[:160]
    open(tpath, "w", encoding="utf-8").write(text)
    json.dump(meta, open(mpath, "w"))
    return text, meta

def grams(words, n=4):
    if len(words) < n:
        return {" ".join(words)} if words else set()
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}

def check(quote, page_norm):
    q = norm(quote).strip('"\' ')
    if not q:
        return "no_quote", 0.0
    if q in page_norm:
        return "exact", 1.0
    q2 = re.sub(r"[^a-z0-9% .]", "", q)
    p2 = re.sub(r"[^a-z0-9% .]", "", page_norm)
    q2 = re.sub(r"\s+", " ", q2).strip(); p2 = re.sub(r"\s+", " ", p2)
    if q2 and q2 in p2:
        return "exact", 0.99
    g = grams(q2.split())
    if not g:
        return "not_found", 0.0
    hit = sum(1 for x in g if x in p2) / len(g)
    return ("near" if hit >= 0.8 else "not_found"), round(hit, 2)

def run(slug, cache):
    src = os.path.join(ROOT, "claims", slug + ".jsonl")
    claims, bad_lines = [], 0
    for line in open(src, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            claims.append(json.loads(line))
        except Exception:
            bad_lines += 1
    urls = sorted({c.get("source_url") for c in claims if c.get("source_url")})
    pages = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for url, res in zip(urls, ex.map(lambda u: fetch(u, cache), urls)):
            pages[url] = (norm(res[0]), res[1])
    out, counts = [], {}
    for c in claims:
        url = c.get("source_url")
        page, meta = pages.get(url, ("", {"http": None, "error": "no url"}))
        if len(page) < 200 or (meta.get("http") or 0) >= 400 or meta.get("error"):
            status, score = "fetch_failed", 0.0
        else:
            status, score = check(c.get("quote", ""), page)
        counts[status] = counts.get(status, 0) + 1
        out.append({"id": c.get("id"), "status": status, "score": score, "http": meta.get("http"),
                    "tls_verified": meta.get("tls_verified"), "source_type": c.get("source_type"),
                    "confidence": c.get("confidence"), "url": url})
    os.makedirs(os.path.join(ROOT, "validation"), exist_ok=True)
    summary = {"slug": slug, "claims": len(claims), "unparseable_lines": bad_lines, "unique_urls": len(urls), "counts": counts}
    json.dump({"summary": summary, "results": out}, open(os.path.join(ROOT, "validation", slug + ".json"), "w"), indent=1)
    print(json.dumps(summary))

if __name__ == "__main__":
    cache = sys.argv[1]
    os.makedirs(cache, exist_ok=True)
    for slug in sys.argv[2:]:
        run(slug, cache)
