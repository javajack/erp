#!/usr/bin/env python3
"""Check a synthesis page: every rule id and claim id it cites must exist.

Run:  python3 -I research/kb/_tools/check_synthesis.py <file.md> [...]
"""
import json, os, re, sys, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb")

def main():
    pkgs = [p["id"] for p in json.load(open(os.path.join(KB, "packages.json")))]
    ids = set()
    for p in pkgs:
        fp = os.path.join(KB, "rules", p + ".jsonl")
        if os.path.exists(fp):
            for l in open(fp):
                if l.strip(): ids.add(json.loads(l)["id"])
    claims = set()
    for fp in glob.glob(os.path.join(ROOT, "research", "deep", "claims", "*.jsonl")):
        for l in open(fp):
            if l.strip():
                try: c = json.loads(l)
                except Exception: continue
                if c.get("id"): claims.add(str(c["id"]))
    idre = re.compile(r"(?<![A-Za-z0-9/#-])((?:" + "|".join(re.escape(p) for p in sorted(pkgs, key=lambda p: -len(p))) + r")-\d{3,6})(?![0-9])")
    clre = re.compile(r"claim (\d{2}-\d{3})")
    bad = 0
    for f in sys.argv[1:]:
        text = open(f).read()
        cited = idre.findall(text); cl = clre.findall(text)
        missing = sorted({i for i in cited if i not in ids}); mcl = sorted({c for c in cl if c not in claims})
        reqs = re.findall(r"\b[A-Z]{2,6}-R-\d{3}\b", text)
        dup = sorted({r for r in reqs if text.count("### " + r) > 1})
        fm = text.startswith("---\n") and "\ntitle:" in text.split("---")[1]
        print("%s: %d rule citations (%d distinct), %d claim citations, %d requirement ids, %d lines" % (os.path.basename(f), len(cited), len(set(cited)), len(cl), len(set(reqs)), text.count("\n")))
        if not fm: print("  front matter missing or malformed"); bad += 1
        if missing: print("  rule ids that do not exist:", ", ".join(missing[:40])); bad += 1
        if mcl: print("  claim ids that do not exist:", ", ".join(mcl[:40])); bad += 1
        if "<" in re.sub(r"~~~.*?~~~", "", text, flags=re.S).replace("<=", "").replace("< ", "") and re.search(r"</?(div|span|br|table|p)\b", text): print("  HTML found"); bad += 1
    print("OK" if not bad else "PROBLEMS: %d" % bad)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
