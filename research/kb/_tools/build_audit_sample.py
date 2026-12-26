#!/usr/bin/env python3
"""Draw a reproducible audit sample for one package.

Run:  python3 -I research/kb/_tools/build_audit_sample.py <PACKAGE-ID> [round]
Round 1 samples money-critical rules (posting, calculation) at 40% (at most 30) and the rest at 20%,
between 25 and 70 rules in all, plus up to 10 dispositions and 6 whole functions for a completeness check.
Round 2 (after corrections) samples 20 rules not seen in round 1 and 3 other functions.
Round 3 (after the line-by-line pass) samples 30 rules not seen in any earlier round and 4 other functions.
Sampling is seeded by package id and round, so anyone can redraw the same sample.
Writes research/kb/audits/<PACKAGE-ID>.audit-input.json (round 1) or .audit2-input.json (round 2).
"""
import json, os, random, sys, hashlib
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb")

def jl(p): return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []

def main():
    pkg = sys.argv[1]; rnd = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(int(hashlib.sha1(("kb-audit-%d:%s" % (rnd, pkg)).encode()).hexdigest()[:12], 16))
    rules = sorted(jl(os.path.join(KB, "rules", pkg + ".jsonl")), key=lambda r: str(r.get("id")))
    disp = jl(os.path.join(KB, "dispositions", pkg + ".jsonl"))
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(KB, "extracted", "packages", pkg, "defs.tsv"))][1:]
    big = sorted(r for r in rows if r[4] == "1" and int(r[3]) - int(r[2]) >= 25)
    seen_ids, seen_fn = set(), set()
    for prior in range(1, rnd):
        pp = os.path.join(KB, "audits", pkg + (".audit-input.json" if prior == 1 else ".audit%d-input.json" % prior))
        if not os.path.exists(pp): continue
        prev = json.load(open(pp))
        seen_ids |= {r["id"] for r in prev["rules"]}; seen_fn |= {(f["path"], f["symbol"]) for f in prev["functions"]}
    pool = [r for r in rules if r.get("id") not in seen_ids]
    if rnd == 1:
        money = [r for r in pool if r.get("kind") in ("posting", "calculation")]; rest = [r for r in pool if r.get("kind") not in ("posting", "calculation")]
        nm = min(len(money), 30, max(1, round(len(money) * 0.4))) if money else 0
        nr = min(len(rest), max(25 - nm, min(70 - nm, round(len(rest) * 0.2))))
        sample = [dict(r, stratum="money") for r in rng.sample(money, nm)] + [dict(r, stratum="other") for r in rng.sample(rest, nr)]
        dsample = rng.sample(disp, min(10, len(disp))) if disp else []; nf = 6
    else:
        want = 20 if rnd == 2 else 30
        sample = [dict(r, stratum="round%d" % rnd) for r in rng.sample(pool, min(want, len(pool)))]; dsample = []; nf = 3 if rnd == 2 else 4
    fpool = [r for r in big if (r[0], r[1]) not in seen_fn]
    fsample = rng.sample(fpool, min(nf, len(fpool)))
    out = {"package": pkg, "round": rnd, "population": {"rules": len(rules), "money_rules": sum(1 for r in rules if r.get("kind") in ("posting", "calculation")), "dispositions": len(disp)},
           "rules": sample, "dispositions": dsample,
           "functions": [{"path": r[0], "symbol": r[1], "start": int(r[2]), "end": int(r[3]),
                          "rule_ids": [x["id"] for x in rules if any(s.get("path") == r[0] and s.get("symbol") == r[1] for s in x.get("sources", []))]} for r in fsample]}
    os.makedirs(os.path.join(KB, "audits"), exist_ok=True)
    name = pkg + (".audit-input.json" if rnd == 1 else ".audit%d-input.json" % rnd)
    json.dump(out, open(os.path.join(KB, "audits", name), "w"), indent=1)
    print(pkg, "round", rnd, "rules sampled", len(sample), "of", len(rules), "| dispositions", len(dsample), "| functions", len(fsample))

if __name__ == "__main__":
    main()
