#!/usr/bin/env python3
"""Split the in-scope source files into work packages and write a checklist for each.

Run:  python3 -I research/kb/_tools/build_packages.py
Reads research/kb/packages.def.json and research/kb/extracted/<source>/*.jsonl.
Writes research/kb/extracted/packages/<ID>/* (ignored by git) and research/kb/packages.json (sizes only).
"""
import json, os, re
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb"); EX = os.path.join(KB, "extracted")
MAX_LINES = 11500

def rd(source, name):
    p = os.path.join(EX, source, name)
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []

def main():
    spec = json.load(open(os.path.join(KB, "packages.def.json")))
    out_root = os.path.join(EX, "packages"); os.makedirs(out_root, exist_ok=True)
    summary = []; unassigned = defaultdict(list)
    for source, sdef in spec["sources"].items():
        files = rd(source, "files.jsonl"); defs = rd(source, "defs.jsonl"); throws = rd(source, "throws.jsonl")
        doctypes = rd(source, "doctypes.jsonl"); tests = rd(source, "tests.jsonl"); reports = rd(source, "reports.jsonl")
        scope = re.compile(sdef["scope"]); exclude = re.compile(sdef["exclude"]) if sdef.get("exclude") else None
        pk_files = defaultdict(list); order = []
        pats = [(p["id"], p["title"], [re.compile(x) for x in p["include"]]) for p in sdef["packages"]]
        for pid, _, _ in pats: order.append(pid)
        for f in files:
            path = f["path"]
            if not scope.search(path) or (exclude and exclude.search(path)): continue
            if f["ext"] == ".py" and f.get("class") != "logic": continue
            if f["ext"] not in (".py", ".js", ".json", ".html", ".vue", ".ts"): continue
            if f["ext"] == ".json" and f.get("kind") != "doctype": continue
            if f["ext"] == ".html": continue
            hit = next((pid for pid, _, rx in pats if any(r.search(path) for r in rx)), None)
            if hit is None:
                if f["ext"] == ".py": unassigned[source].append((path, f["lines"]))
                continue
            pk_files[hit].append(f)
        titles = {pid: t for pid, t, _ in pats}
        final = []
        for pid in order:
            fl = pk_files.get(pid, [])
            py_lines = sum(f["lines"] for f in fl if f["ext"] == ".py")
            if py_lines <= MAX_LINES:
                final.append((pid, titles[pid], fl)); continue
            groups = defaultdict(list)
            for f in fl:
                parts = f["path"].split("/"); groups["/".join(parts[:4]) if len(parts) > 4 else "/".join(parts[:-1])].append(f)
            n_parts = -(-py_lines // 9500); target = py_lines / n_parts
            part, acc, idx = [], 0, 1
            for key in sorted(groups):
                g = groups[key]; gl = sum(f["lines"] for f in g if f["ext"] == ".py")
                if part and acc + gl > target * 1.15 and idx < n_parts:
                    final.append((f"{pid}-{idx}", f"{titles[pid]} (part {idx})", part)); part, acc, idx = [], 0, idx + 1
                part += g; acc += gl
            if part: final.append((f"{pid}-{idx}", f"{titles[pid]} (part {idx})", part))
        for pid, title, fl in final:
            d = os.path.join(out_root, pid); os.makedirs(d, exist_ok=True)
            paths = {f["path"] for f in fl}; py = sorted((f for f in fl if f["ext"] == ".py"), key=lambda f: f["path"])
            js = sorted((f for f in fl if f["ext"] in (".js", ".vue", ".ts")), key=lambda f: f["path"])
            dirs = {os.path.dirname(p) for p in paths}
            pdefs = sorted((x for x in defs if x["path"] in paths), key=lambda x: (x["path"], x["start"]))
            for x in pdefs:
                x["must"] = bool(x["stmts"] >= 3 or x["calls"].get("throw") or x["calls"].get("make_gl_entries") or x["calls"].get("make_sl_entries") or x["whitelisted"])
            pthrows = sorted((x for x in throws if x["path"] in paths), key=lambda x: (x["path"], x["line"]))
            pdts = sorted((x for x in doctypes if x["path"] in paths), key=lambda x: x["name"] or "")
            ptests = sorted((x for x in tests if os.path.dirname(x["path"]) in dirs), key=lambda x: (x["path"], x["start"]))
            preps = [x for x in reports if os.path.dirname(x["path"]) in dirs]
            with open(os.path.join(d, "files.tsv"), "w") as fh:
                fh.write("path\tlines\tkind\n")
                for f in py: fh.write(f"{f['path']}\t{f['lines']}\tpython\n")
                for f in js: fh.write(f"{f['path']}\t{f['lines']}\tclient\n")
            with open(os.path.join(d, "defs.tsv"), "w") as fh:
                fh.write("path\tsymbol\tstart\tend\tmust_cover\twhitelisted\tbranches\n")
                for x in pdefs: fh.write(f"{x['path']}\t{x['qualname']}\t{x['start']}\t{x['end']}\t{int(x['must'])}\t{int(x['whitelisted'])}\t{x['branches']}\n")
            with open(os.path.join(d, "throws.tsv"), "w") as fh:
                fh.write("path\tline\tin_symbol\tkind\n")
                for x in pthrows: fh.write(f"{x['path']}\t{x['line']}\t{x['in']}\t{x['kind']}\n")
            with open(os.path.join(d, "doctypes.tsv"), "w") as fh:
                fh.write("name\tpath\tchild_table\tsingle\tsubmittable\tfields\n")
                for x in pdts: fh.write(f"{x['name']}\t{x['path']}\t{x['istable']}\t{x['issingle']}\t{x['is_submittable']}\t{x['n_fields']}\n")
            with open(os.path.join(d, "tests.tsv"), "w") as fh:
                fh.write("path\tsymbol\tstart\tend\n")
                for x in ptests: fh.write(f"{x['path']}\t{x['qualname']}\t{x['start']}\t{x['end']}\n")
            with open(os.path.join(d, "reports.tsv"), "w") as fh:
                fh.write("name\tpath\ttype\n")
                for x in preps: fh.write(f"{x['name']}\t{x['path']}\t{x['report_type']}\n")
            summary.append({"id": pid, "title": title, "source": source, "python_files": len(py), "python_lines": sum(f["lines"] for f in py),
                            "client_lines": sum(f["lines"] for f in js), "defs": len(pdefs), "must_cover_defs": sum(1 for x in pdefs if x["must"]),
                            "throw_sites": len(pthrows), "doctypes": len(pdts), "tests": len(ptests), "reports": len(preps)})
    json.dump(summary, open(os.path.join(KB, "packages.json"), "w"), indent=1)
    for s in summary: print(f"{s['id']:22} {s['python_lines']:6} lines {s['must_cover_defs']:5} defs {s['throw_sites']:4} throws {s['doctypes']:4} doctypes  {s['title']}")
    print("TOTAL", sum(s["python_lines"] for s in summary), "lines", sum(s["must_cover_defs"] for s in summary), "must-cover defs", sum(s["throw_sites"] for s in summary), "throws", sum(s["doctypes"] for s in summary), "doctypes", len(summary), "packages")
    for source, lst in unassigned.items():
        print("UNASSIGNED", source, len(lst), "files", sum(l for _, l in lst), "lines", [p for p, _ in sorted(lst, key=lambda x: -x[1])[:8]])

if __name__ == "__main__":
    main()
