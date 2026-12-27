#!/usr/bin/env python3
"""Merge the line-by-line pass back into the package rule file.

Run:  python3 -I research/kb/_tools/merge_chunks.py <PACKAGE-ID>
For each chunk, research/kb/deepen/<PACKAGE-ID>/<k>.rules.jsonl replaces the rules that chunk owned.
A chunk whose output is missing, unparseable, has duplicate ids or has lost more than 30% of its rules
without listing them as dropped is rejected and its original rules are kept. New rules get the next free
sequential ids. Temporary ids are scoped to their chunk, so two chunks that happened to use the same
temporary id do not collide. References to temporary or dropped ids are rewritten, including in the chapter.
The rule file as it stood before the first merge is kept under research/kb/extracted/backup/ and is always
the starting point, so the merge can be repeated safely.
Before a NEW round of re-reading a package, copy its current rule file over that backup. If the backup is
stale or empty, every rule is treated as new and renumbered, and references between chunks go stale.
The pass that redirects dropped ids never changes a rule's own id.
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
def rewriter(mapping):
    if not mapping: return lambda v: v
    rx = re.compile(r"(?<![A-Za-z0-9-])(" + "|".join(sorted((re.escape(i) for i in mapping), key=len, reverse=True)) + r")(?![0-9])")
    def fix(v):
        if isinstance(v, str): return rx.sub(lambda m: mapping[m.group(1)], v)
        if isinstance(v, list): return [fix(x) for x in v]
        if isinstance(v, dict): return {a: fix(b) for a, b in v.items()}
        return v
    return fix

def main():
    pkg = sys.argv[1]; cdir = os.path.join(KB, "extracted", "packages", pkg, "chunks"); ddir = os.path.join(KB, "deepen", pkg)
    rpath = os.path.join(KB, "rules", pkg + ".jsonl"); bdir = os.path.join(KB, "extracted", "backup"); os.makedirs(bdir, exist_ok=True)
    backup = os.path.join(bdir, pkg + ".pre-deepen.jsonl")
    if not os.path.exists(backup):
        if os.path.exists(rpath): shutil.copy(rpath, backup)
        else: open(backup, "w").close()
    cur = jl(backup); cur_ids = {r["id"] for r in cur}
    nums = [int(i.rsplit("-", 1)[1]) for i in cur_ids if i.rsplit("-", 1)[1].isdigit()]; nxt = max(nums or [0]) + 1
    ks = sorted(int(os.path.basename(f).split(".")[0]) for f in glob.glob(os.path.join(cdir, "*.functions.tsv")))
    final = []; report = []; redirect = {}
    for k in ks:
        inp = jl(os.path.join(cdir, "%d.rules.jsonl" % k)); inp_ids = {r["id"] for r in inp}
        out = [r for r in jl(os.path.join(ddir, "%d.rules.jsonl" % k)) if isinstance(r, dict) and r.get("id") and r.get("statement") and r.get("sources")]
        dropped = {d.get("id"): d.get("merged_into") for d in jl(os.path.join(ddir, "%d.dropped.jsonl" % k)) if isinstance(d, dict)}
        out_ids = {r["id"] for r in out}; lost = [r["id"] for r in inp if r["id"] not in out_ids and r["id"] not in dropped]
        foreign = {r["id"] for r in out if r["id"] in cur_ids and r["id"] not in inp_ids}
        ok = bool(out) and len(lost) <= 0.3 * max(1, len(inp)) and len(out) == len(out_ids)
        if not ok:
            final += inp; report.append({"chunk": k, "accepted": False, "in": len(inp), "out": len(out), "lost": len(lost)}); continue
        keep = [r for r in out if r["id"] not in foreign] + [r for r in inp if r["id"] in lost]
        local = {}
        for r in keep:
            if r["id"] not in cur_ids: local[r["id"]] = "%s-%03d" % (pkg, nxt); nxt += 1
        fix = rewriter(local); keep = [fix(r) for r in keep]
        for i, m in dropped.items():
            if i in inp_ids and i not in out_ids and m: redirect[i] = local.get(m, m)
        final += keep
        report.append({"chunk": k, "accepted": True, "in": len(inp), "out": len(out), "new": len(local), "dropped": sum(1 for i in dropped if i in inp_ids and i not in out_ids), "restored": len(lost), "foreign_ignored": len(foreign)})
    fix = rewriter(redirect); seen = set(); out_rules = []
    for r in final:
        if r["id"] in seen: continue
        seen.add(r["id"]); rid = r["id"]; r = fix(r); r["id"] = rid; r["package"] = pkg; r.pop("stratum", None); out_rules.append(r)
    out_rules.sort(key=lambda r: int(r["id"].rsplit("-", 1)[1]))
    os.makedirs(os.path.join(KB, "rules"), exist_ok=True)
    with open(rpath, "w") as fh:
        for r in out_rules: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    chap = os.path.join(KB, "domains", pkg + ".md")
    if os.path.exists(chap) and redirect:
        t = open(chap).read(); open(chap, "w").write(fix(t))
    os.makedirs(ddir, exist_ok=True)
    json.dump({"package": pkg, "before": len(cur), "after": len(out_rules), "chunks": report}, open(os.path.join(ddir, "merge.json"), "w"), indent=1)
    print(json.dumps({"package": pkg, "before": len(cur), "after": len(out_rules), "accepted": sum(1 for c in report if c["accepted"]), "rejected": [c["chunk"] for c in report if not c["accepted"]]}))

if __name__ == "__main__":
    main()
