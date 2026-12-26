#!/usr/bin/env python3
"""Split one package into chunks for the line-by-line pass.

Run:  python3 -I research/kb/_tools/build_chunks.py <PACKAGE-ID> [max_lines]
Chunk 0 holds the rules that describe document type definitions, module-level code and client scripts.
Chunks 1..n each hold about max_lines (default 1300) lines of functions, in file order, with the rules that
describe them and any audit findings on those rules or functions.
Writes research/kb/extracted/packages/<PACKAGE-ID>/chunks/<k>.{functions.tsv,rules.jsonl,audit.jsonl}.
"""
import json, os, sys, glob, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb")
def jl(p): return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []

def main():
    pkg = sys.argv[1]; max_lines = int(sys.argv[2]) if len(sys.argv) > 2 else 1300
    pdir = os.path.join(KB, "extracted", "packages", pkg); cdir = os.path.join(pdir, "chunks")
    if os.path.isdir(cdir): shutil.rmtree(cdir)
    os.makedirs(cdir)
    meta = {p["id"]: p for p in json.load(open(os.path.join(KB, "packages.json")))}[pkg]
    lines = [l.rstrip("\n") for l in open(os.path.join(pdir, "defs.tsv"))]; head = lines[0]
    defs = [dict(zip(head.split("\t"), l.split("\t"))) for l in lines[1:] if l]
    for d in defs: d["start"] = int(d["start"]); d["end"] = int(d["end"])
    defs.sort(key=lambda d: (d["path"], d["start"], -d["end"]))
    # outermost functions define the chunk boundaries; nested ones travel with their parent
    tops = []
    for d in defs:
        if tops and tops[-1]["path"] == d["path"] and d["start"] <= tops[-1]["end"]: tops[-1]["members"].append(d); continue
        tops.append({"path": d["path"], "start": d["start"], "end": d["end"], "members": [d]})
    groups = [[]]; size = 0
    for t in tops:
        n = t["end"] - t["start"] + 1
        if groups[-1] and size + n > max_lines: groups.append([]); size = 0
        groups[-1].append(t); size += n
    groups = [g for g in groups if g]
    def chunk_of(path, line):
        for k, g in enumerate(groups, 1):
            for t in g:
                if t["path"] == path and t["start"] <= line <= t["end"]: return k
        return 0
    rules = jl(os.path.join(KB, "rules", pkg + ".jsonl")); owned = {k: [] for k in range(len(groups) + 1)}
    for r in rules:
        k = 0
        for s in r.get("sources") or []:
            if s.get("source") == meta["source"]:
                try: k = chunk_of(s.get("path"), int(s.get("start")))
                except Exception: k = 0
                if k: break
        owned[k].append(r)
    audits = []
    for f in sorted(glob.glob(os.path.join(KB, "audits", pkg + ".audit*.jsonl"))): audits += [dict(a, audit_file=os.path.basename(f)) for a in jl(f)]
    summary = []
    for k in range(len(groups) + 1):
        g = groups[k - 1] if k else []
        with open(os.path.join(cdir, "%d.functions.tsv" % k), "w") as fh:
            fh.write(head + "\n")
            for t in g:
                for d in t["members"]: fh.write("\t".join(str(d[c]) for c in head.split("\t")) + "\n")
        with open(os.path.join(cdir, "%d.rules.jsonl" % k), "w") as fh:
            for r in owned[k]: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        ids = {r["id"] for r in owned[k]}; fns = {(d["path"], d["symbol"]) for t in g for d in t["members"]}
        mine = [a for a in audits if (a.get("type") == "rule" and a.get("id") in ids and a.get("verdict") != "faithful") or (a.get("type") == "function" and (a.get("path"), a.get("symbol")) in fns and a.get("behaviours_missing"))]
        with open(os.path.join(cdir, "%d.audit.jsonl" % k), "w") as fh:
            for a in mine: fh.write(json.dumps(a, ensure_ascii=False) + "\n")
        summary.append({"chunk": k, "functions": sum(len(t["members"]) for t in g), "lines": sum(t["end"] - t["start"] + 1 for t in g), "rules": len(owned[k]), "audit_findings": len(mine)})
    json.dump(summary, open(os.path.join(cdir, "chunks.json"), "w"), indent=1)
    print(json.dumps(summary))

if __name__ == "__main__":
    main()
