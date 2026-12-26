#!/usr/bin/env python3
"""Merge the line-by-line pass back into the package rule file.

Run:  python3 -I research/kb/_tools/merge_chunks.py <PACKAGE-ID>
For each chunk, research/kb/deepen/<PACKAGE-ID>/<k>.rules.jsonl replaces the rules that chunk owned.
A chunk whose output is missing, unparseable or has lost more than 30% of its rules without listing them
as dropped is rejected and its original rules are kept. New rules get the next free sequential ids, and
references to temporary or dropped ids are rewritten everywhere, including in the chapter.
The previous rule file is saved under research/kb/extracted/backup/.
"""
import json, os, re, sys, glob, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb")
def jl(p):
    out = []
    if os.path.exists(p):
        for l in open(p):
            if l.strip():
                try: out.append(json.loads(l))
                except Exception: pass
    return out

def main():
    pkg = sys.argv[1]; cdir = os.path.join(KB, "extracted", "packages", pkg, "chunks"); ddir = os.path.join(KB, "deepen", pkg)
    cur = jl(os.path.join(KB, "rules", pkg + ".jsonl")); cur_ids = {r["id"] for r in cur}
    ks = sorted(int(os.path.basename(f).split(".")[0]) for f in glob.glob(os.path.join(cdir, "*.functions.tsv")))
    final = []; report = []; redirect = {}
    for k in ks:
        inp = jl(os.path.join(cdir, "%d.rules.jsonl" % k)); out = [r for r in jl(os.path.join(ddir, "%d.rules.jsonl" % k)) if isinstance(r, dict) and r.get("id") and r.get("statement") and r.get("sources")]
        dropped = {d.get("id"): d.get("merged_into") for d in jl(os.path.join(ddir, "%d.dropped.jsonl" % k)) if isinstance(d, dict)}
        out_ids = {r["id"] for r in out}; lost = [r["id"] for r in inp if r["id"] not in out_ids and r["id"] not in dropped]
        foreign = [r["id"] for r in out if r["id"] in cur_ids and r["id"] not in {x["id"] for x in inp}]
        ok = bool(out) and len(lost) <= 0.3 * max(1, len(inp)) and len(out) == len(out_ids)
        if not ok:
            final += inp; report.append({"chunk": k, "accepted": False, "in": len(inp), "out": len(out), "lost": len(lost)}); continue
        keep = [r for r in out if r["id"] not in foreign] + [r for r in inp if r["id"] in lost]
        for i, m in dropped.items():
            if i not in out_ids and m: redirect[i] = m
        final += keep
        report.append({"chunk": k, "accepted": True, "in": len(inp), "out": len(out), "new": sum(1 for r in out if r["id"] not in cur_ids), "dropped": sum(1 for i in dropped if i not in out_ids), "restored": len(lost), "foreign_ignored": len(foreign)})
    nums = [int(i.rsplit("-", 1)[1]) for i in cur_ids if i.rsplit("-", 1)[1].isdigit()]; nxt = max(nums or [0]) + 1; seen = set(); uniq = []
    for r in final:
        if r["id"] in seen: continue
        seen.add(r["id"]); uniq.append(r)
    for r in uniq:
        if r["id"] not in cur_ids: redirect[r["id"]] = "%s-%03d" % (pkg, nxt); nxt += 1
    idre = re.compile(r"(?<![A-Za-z0-9-])(" + "|".join(sorted((re.escape(i) for i in redirect), key=len, reverse=True)) + r")(?![0-9])") if redirect else None
    def fix(v):
        if isinstance(v, str): return idre.sub(lambda m: redirect[m.group(1)], v) if idre else v
        if isinstance(v, list): return [fix(x) for x in v]
        if isinstance(v, dict): return {a: fix(b) for a, b in v.items()}
        return v
    out_rules = []
    for r in uniq:
        r = fix(r); r["package"] = pkg; r.pop("stratum", None); out_rules.append(r)
    out_rules.sort(key=lambda r: int(r["id"].rsplit("-", 1)[1]))
    bdir = os.path.join(KB, "extracted", "backup"); os.makedirs(bdir, exist_ok=True)
    shutil.copy(os.path.join(KB, "rules", pkg + ".jsonl"), os.path.join(bdir, pkg + ".pre-deepen.jsonl"))
    with open(os.path.join(KB, "rules", pkg + ".jsonl"), "w") as fh:
        for r in out_rules: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    chap = os.path.join(KB, "domains", pkg + ".md")
    if os.path.exists(chap) and idre:
        t = open(chap).read(); open(chap, "w").write(idre.sub(lambda m: redirect[m.group(1)], t))
    summary = {"package": pkg, "before": len(cur), "after": len(out_rules), "chunks": report}
    json.dump(summary, open(os.path.join(ddir, "merge.json"), "w"), indent=1) if os.path.isdir(ddir) else None
    print(json.dumps({"package": pkg, "before": len(cur), "after": len(out_rules), "accepted": sum(1 for c in report if c["accepted"]), "rejected": [c["chunk"] for c in report if not c["accepted"]]}))

if __name__ == "__main__":
    main()
