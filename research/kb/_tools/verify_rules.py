#!/usr/bin/env python3
"""Mechanical checks on one package of the knowledge base.

Run:  python3 -I research/kb/_tools/verify_rules.py <PACKAGE-ID>
Checks that every rule cites real code at the pinned commit (file, symbol, line range, anchor tokens),
that rule text is not copied from the source, and that every function and every refusal site on the
package checklist is accounted for by a rule or an explicit disposition.
It also checks that every number, code-like constant and snake_case identifier used in a rule's text appears in
the lines the rule cites, that each refusal site inside a rule's cited lines is listed among its errors, and that
heavily branched functions are described by more than one rule.
It cannot check that a rule describes the code correctly; that is what the audits are for.
Writes research/kb/verification/<PACKAGE-ID>.json. Exit code 0 only if there are no errors and coverage is complete.
"""
import ast, json, os, re, sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb"); EX = os.path.join(KB, "extracted"); SRC = os.path.join(ROOT, "sources")
KINDS = {"validation", "calculation", "posting", "state", "defaulting", "permission", "automation", "integration", "report", "data-model", "naming"}
DISPOSITIONS = {"ui-formatting", "query-helper", "trivial-accessor", "framework-plumbing", "deprecated", "test-support",
                "data-migration", "external-io-wrapper", "covered-by-rule", "report-layout"}
REQUIRED = ["id", "package", "title", "kind", "applies_to", "trigger", "statement", "sources", "confidence", "india_specific"]
TEXT_FIELDS = ["title", "statement", "conditions", "steps", "formula", "settings", "errors", "edge_cases", "porting_notes", "open_questions"]
MAX_SPAN = 150
LITERAL_FIELDS = ["statement", "conditions", "steps", "formula", "settings", "errors", "edge_cases"]
ID_RE = re.compile(r"[A-Z]+(?:-[A-Z0-9]+)*-\d{3,6}")
NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])\d+(?:\.\d+)?(?![A-Za-z0-9_])")
SNAKE_RE = re.compile(r"(?<![A-Za-z0-9_])[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+(?![A-Za-z0-9_])")
CODE_RE = re.compile(r"(?<![A-Za-z0-9_])[A-Z]{2,}[0-9]{2,}[A-Z0-9]*(?![A-Za-z0-9_])")

def literal_gaps(rule, cited):
    """Numbers, code-like constants and snake_case identifiers used in the rule text that are absent from the cited lines."""
    parts = []
    for f in LITERAL_FIELDS:
        v = rule.get(f)
        if isinstance(v, str): parts.append(v)
        elif isinstance(v, list): parts.extend(x for x in v if isinstance(x, str))
    for le in rule.get("ledger_effects") or []:
        if isinstance(le, dict): parts.extend(str(x) for x in le.values())
    text = ID_RE.sub(" ", "\n".join(parts)); text = re.sub(r"(?<=\d),(?=\d)", "", text)
    code = re.sub(r"(?<=\d)_(?=\d)", "", cited)
    missing = []
    for m in set(NUM_RE.findall(text)):
        if "." not in m and int(m) < 10: continue
        if not re.search(r"(?<![0-9.])" + re.escape(m) + r"(?![0-9])", code): missing.append(m)
    for m in set(SNAKE_RE.findall(text)) | set(CODE_RE.findall(text)):
        if len(m) >= 5 and m not in cited: missing.append(m)
    return sorted(missing)

def tsv(path):
    if not os.path.exists(path): return []
    rows = [l.rstrip("\n").split("\t") for l in open(path)]
    head = rows[0]; return [dict(zip(head, r)) for r in rows[1:]]

_cache = {}
def load(source, path):
    key = (source, path)
    if key not in _cache:
        full = os.path.join(SRC, source, path)
        if os.path.isabs(path) or ".." in path.split("/") or not os.path.isfile(full) or os.path.realpath(full).find(os.path.realpath(os.path.join(SRC, source))) != 0:
            _cache[key] = None
        else:
            txt = open(full, encoding="utf-8", errors="replace").read(); lines = txt.split("\n"); syms = {}
            if path.endswith(".py"):
                try:
                    try:
                        tree = ast.parse(txt)
                    except SyntaxError:
                        # newer Python allows "except A, B:" without brackets; add them (same line count) and retry
                        tree = ast.parse(re.sub(r"(?m)^(\s*except\s+)([A-Za-z_][\w.]*(?:\s*,\s*[A-Za-z_][\w.]*)+)(\s*:)", r"\1(\2)\3", txt))
                    def walk(node, stack):
                        for ch in ast.iter_child_nodes(node):
                            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                                q = ".".join(stack + [ch.name]); syms.setdefault(q, []).append((ch.lineno, ch.end_lineno)); walk(ch, stack + [ch.name])
                            else: walk(ch, stack)
                    walk(tree, [])
                except SyntaxError: pass
            _cache[key] = (lines, syms)
    return _cache[key]

def norm(s): return re.sub(r"\s+", " ", s).strip().lower()

def texts(rule):
    out = []
    for f in TEXT_FIELDS:
        v = rule.get(f)
        if isinstance(v, str): out.append(v)
        elif isinstance(v, list): out.extend(x for x in v if isinstance(x, str))
    for le in rule.get("ledger_effects") or []:
        if isinstance(le, dict): out.extend(str(x) for x in le.values())
    return out

def main():
    if len(sys.argv) < 2: sys.exit("usage: verify_rules.py <PACKAGE-ID> [--chunk K]")
    pkg = sys.argv[1]; chunk = sys.argv[sys.argv.index("--chunk") + 1] if "--chunk" in sys.argv else None
    meta = {p["id"]: p for p in json.load(open(os.path.join(KB, "packages.json")))}
    if pkg not in meta: sys.exit("unknown package " + pkg)
    source = meta[pkg]["source"]; pdir = os.path.join(EX, "packages", pkg)
    pfiles = {r["path"] for r in tsv(os.path.join(pdir, "files.tsv"))}
    defs = tsv(os.path.join(pdir, "defs.tsv")); throws = tsv(os.path.join(pdir, "throws.tsv")); doctypes = tsv(os.path.join(pdir, "doctypes.tsv"))
    lock = {s["name"] for s in json.load(open(os.path.join(KB, "sources.lock.json")))}
    cdir = os.path.join(pdir, "chunks")
    if chunk is not None:
        defs = tsv(os.path.join(cdir, chunk + ".functions.tsv")); doctypes = []
        spans = [(d["path"], int(d["start"]), int(d["end"])) for d in defs]
        throws = [t for t in throws if any(p == t["path"] and a <= int(t["line"]) <= b for p, a, b in spans)]
    errors, warnings = [], []
    def err(rid, msg): errors.append(f"{rid}: {msg}")
    rules = []
    rpath = os.path.join(KB, "rules", pkg + ".jsonl") if chunk is None else os.path.join(KB, "deepen", pkg, chunk + ".rules.jsonl")
    if os.path.exists(rpath):
        for i, line in enumerate(open(rpath), 1):
            if not line.strip(): continue
            try: rules.append(json.loads(line))
            except Exception as e: err(f"line {i}", f"not valid JSON: {e}")
    else: err(pkg, "rules file missing")
    disp = []
    dpath = os.path.join(KB, "dispositions", pkg + ".jsonl")
    if os.path.exists(dpath):
        for i, line in enumerate(open(dpath), 1):
            if not line.strip(): continue
            try: disp.append(json.loads(line))
            except Exception as e: err(f"disposition line {i}", f"not valid JSON: {e}")
    cited_syms = set(); cited_ranges = []; ids = set(); rule_ids = set(); sym_rules = {}
    for r in rules:
        rid = r.get("id", "?")
        for k in REQUIRED:
            if k not in r: err(rid, f"missing field {k}")
        if not re.fullmatch(re.escape(pkg) + r"-\d{3,6}", str(rid)): err(rid, "id must be <PACKAGE>-NNN")
        if rid in ids: err(rid, "duplicate id")
        ids.add(rid); rule_ids.add(rid)
        if r.get("kind") not in KINDS: err(rid, f"kind must be one of {sorted(KINDS)}")
        if r.get("confidence") not in ("high", "medium", "low"): err(rid, "confidence must be high, medium or low")
        if not isinstance(r.get("india_specific"), bool): err(rid, "india_specific must be true or false")
        if len(str(r.get("statement", ""))) < 60: err(rid, "statement too short to be self-contained")
        srcs = r.get("sources") or []
        if not srcs: err(rid, "no sources")
        in_pkg = False; cited_text = ""
        for s in srcs:
            sname, path, sym = s.get("source"), s.get("path"), s.get("symbol")
            try: a, b = int(s.get("start")), int(s.get("end"))
            except Exception: err(rid, f"bad line numbers in source {path}"); continue
            if sname not in lock: err(rid, f"unknown source {sname}"); continue
            loaded = load(sname, path or "")
            if loaded is None: err(rid, f"file not found at pinned commit: {sname}:{path}"); continue
            lines, syms = loaded
            if not (1 <= a <= b <= len(lines)): err(rid, f"line range {a}-{b} outside {path} ({len(lines)} lines)"); continue
            if b - a + 1 > MAX_SPAN: err(rid, f"range {a}-{b} in {path} is longer than {MAX_SPAN} lines; cite the exact part"); continue
            seg = "\n".join(lines[a - 1:b]); cited_text += "\n" + seg
            ok_sym = True
            if path.endswith(".py"):
                if sym in (None, "", "<module>"):
                    sym = "<module>"
                elif sym not in syms: err(rid, f"symbol {sym} not defined in {path}"); ok_sym = False
                elif not any(x <= b and a <= y for x, y in syms[sym]): err(rid, f"range {a}-{b} does not overlap {sym} in {path}"); ok_sym = False
            anchors = s.get("anchors") or []
            if not anchors or not all(isinstance(x, str) and 3 <= len(x) <= 80 for x in anchors): err(rid, f"source {path} {a}-{b} needs 1 to 4 anchors of 3 to 80 characters")
            else:
                for an in anchors:
                    if an not in seg: err(rid, f"anchor not found in {path} {a}-{b}: {an!r}")
                if not any(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]{3,}", an) for an in anchors): err(rid, f"source {path} {a}-{b} needs at least one identifier anchor")
            if sname == source and path in pfiles: in_pkg = True
            if ok_sym and sname == source:
                cited_syms.add((path, sym)); cited_ranges.append((path, a, b, rid))
                sym_rules.setdefault((path, sym), set()).add(rid)
        if srcs and not in_pkg: err(rid, "no source inside this package's files")
        if cited_text:
            gaps = literal_gaps(r, cited_text)
            if gaps: err(rid, "text uses values or identifiers that are not in the cited lines (add the citation that shows them, or remove them): " + ", ".join(gaps[:12]))
        ct = norm(cited_text)
        if ct:
            for t in texts(r):
                nt = norm(t)
                if len(nt) >= 90 and any(nt[i:i + 90] in ct for i in range(0, len(nt) - 89, 15)):
                    err(rid, "text copies source lines; describe the behaviour in your own words"); break
        for t in r.get("tests") or []:
            lt = load(t.get("source", source), t.get("path", ""))
            if lt is None: err(rid, f"test file not found: {t.get('path')}")
            elif t.get("symbol") and t["symbol"] not in lt[1]: err(rid, f"test {t['symbol']} not found in {t.get('path')}")
    disp_syms = set()
    for d in disp:
        key = (d.get("path"), d.get("symbol"))
        if d.get("category") not in DISPOSITIONS: err(f"disposition {key}", f"category must be one of {sorted(DISPOSITIONS)}")
        if len(str(d.get("reason", ""))) < 15: err(f"disposition {key}", "reason too short")
        if d.get("category") == "covered-by-rule" and d.get("rule") not in rule_ids: err(f"disposition {key}", "covered-by-rule needs an existing rule id in 'rule'")
        loaded = load(source, d.get("path") or "")
        if loaded is None or d.get("symbol") not in loaded[1]: err(f"disposition {key}", "symbol not found in file")
        disp_syms.add(key)
    must = [d for d in defs if d["must_cover"] == "1"]
    unc_defs = [d for d in must if (d["path"], d["symbol"]) not in cited_syms and (d["path"], d["symbol"]) not in disp_syms]
    by_rule = sum(1 for d in must if (d["path"], d["symbol"]) in cited_syms)
    unc_throws = []; refusals_owned = {}
    for t in throws:
        ln = int(t["line"])
        covering = [(b - a, rid) for p, a, b, rid in cited_ranges if p == t["path"] and a <= ln <= b]
        if covering:
            if t["kind"] != "msgprint": owner = min(covering)[1]; refusals_owned[owner] = refusals_owned.get(owner, 0) + 1
            continue
        if (t["path"], t["in_symbol"]) in disp_syms: continue
        unc_throws.append(t)
    by_id = {r.get("id"): r for r in rules}
    for rid, n in sorted(refusals_owned.items()):
        have = len(by_id.get(rid, {}).get("errors") or [])
        if have < n: err(rid, f"its cited lines contain {n} refusal sites but 'errors' lists {have}; list each refusal, or split the rule")
    for d in must:
        try: br = int(d.get("branches") or 0)
        except ValueError: br = 0
        need = 4 if br >= 45 else 3 if br >= 25 else 2 if br >= 12 else 1
        have = len(sym_rules.get((d["path"], d["symbol"]), ()))
        if have and have < need: err(pkg, f"{d['path']}::{d['symbol']} has {br} branch points but only {have} rule(s) cite it; one rule per distinct behaviour (at least {need})")
    narrative = ""
    npath = os.path.join(KB, "domains", pkg + ".md")
    if os.path.exists(npath): narrative = open(npath).read()
    elif chunk is None: err(pkg, "narrative file missing")
    if chunk is None and narrative:
        ghost = sorted({m for m in re.findall(re.escape(pkg) + r"-\d{3,6}", narrative) if m not in rule_ids})
        if ghost: err(pkg, "the chapter refers to rule ids that do not exist: " + ", ".join(ghost[:15]))
    if chunk is not None:
        had = [json.loads(l)["id"] for l in open(os.path.join(cdir, chunk + ".rules.jsonl")) if l.strip()]
        gone = set()
        dp = os.path.join(KB, "deepen", pkg, chunk + ".dropped.jsonl")
        if os.path.exists(dp):
            for l in open(dp):
                try: gone.add(json.loads(l).get("id"))
                except Exception: pass
        lost = [i for i in had if i not in rule_ids and i not in gone]
        if lost: err(pkg, "existing rules are missing from the output and not listed as dropped: " + ", ".join(lost[:20]))
    applies = {a for r in rules for a in (r.get("applies_to") or []) if isinstance(a, str)}
    unc_dt = [d["name"] for d in doctypes if d["name"] not in narrative and d["name"] not in applies]
    disp_share = round(100 * sum(1 for d in must if (d["path"], d["symbol"]) in disp_syms and (d["path"], d["symbol"]) not in cited_syms) / max(1, len(must)), 1)
    if disp_share > 35: warnings.append(f"{disp_share}% of must-cover functions are dispositions, not rules")
    report = {"package": pkg, "source": source, "rules": len(rules), "by_kind": dict(Counter(r.get("kind") for r in rules)),
              "india_specific": sum(1 for r in rules if r.get("india_specific") is True),
              "confidence": dict(Counter(r.get("confidence") for r in rules)), "dispositions": len(disp),
              "by_disposition": dict(Counter(d.get("category") for d in disp)),
              "must_cover_defs": len(must), "defs_cited_by_rules": by_rule, "defs_uncovered": len(unc_defs),
              "throw_sites": len(throws), "throws_uncovered": len(unc_throws),
              "doctypes": len(doctypes), "doctypes_unmentioned": unc_dt, "disposition_share_pct": disp_share,
              "citations": len(cited_ranges), "verifier_version": 2, "errors": len(errors), "warnings": warnings,
              "error_list": errors[:300], "uncovered_defs": [f"{d['path']}::{d['symbol']}:{d['start']}-{d['end']}" for d in unc_defs[:400]],
              "uncovered_throws": [f"{t['path']}:{t['line']} in {t['in_symbol']}" for t in unc_throws[:400]]}
    os.makedirs(os.path.join(KB, "verification"), exist_ok=True)
    json.dump(report, open(os.path.join(KB, "verification", pkg + ".json") if chunk is None else os.path.join(cdir, chunk + ".verify.json"), "w"), indent=1)
    ok = not errors and not unc_defs and not unc_throws and not unc_dt
    print(json.dumps({k: report[k] for k in ("package", "rules", "dispositions", "must_cover_defs", "defs_cited_by_rules", "defs_uncovered", "throw_sites", "throws_uncovered", "doctypes_unmentioned", "disposition_share_pct", "errors", "warnings")}))
    for e in errors[:40]: print("ERROR", e)
    for d in report["uncovered_defs"][:25]: print("UNCOVERED DEF", d)
    for t in report["uncovered_throws"][:25]: print("UNCOVERED REFUSAL", t)
    print("RESULT", "PASS" if ok else "FAIL", "(full detail in %s)" % ("research/kb/verification/%s.json" % pkg if chunk is None else "research/kb/extracted/packages/%s/chunks/%s.verify.json" % (pkg, chunk)))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
