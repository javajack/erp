#!/usr/bin/env python3
"""Deterministic inventory of the pinned source repositories.

Reads source files as text and parses them (json, ast). It never imports or executes them.
Run:  python3 -I research/kb/_tools/extract_inventory.py
Output: research/kb/extracted/<source>/*.jsonl (ignored by git) and research/kb/inventory-summary.json (counts only).
"""
import ast, json, os, re, sys, hashlib
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb")
SRC = os.path.join(ROOT, "sources")
OUT = os.path.join(KB, "extracted")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".github", "dist", "locale", "translations"}
KEY_CALLS = ("throw", "msgprint", "make_gl_entries", "make_sl_entries", "get_gl_dict", "make_reverse_gl_entries",
             "enqueue", "sendmail", "db_set", "set_value", "sql", "get_doc", "new_doc", "publish_realtime")

def dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr); node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    elif isinstance(node, ast.Call):
        parts.append(dotted(node.func) + "()")
    else:
        parts.append("?")
    return ".".join(reversed(parts))

def text_of(node):
    """Best-effort literal text of a message argument."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value if isinstance(v, ast.Constant) else "{}" for v in node.values)
    if isinstance(node, ast.Call):
        f = dotted(node.func)
        if f in ("_", "__", "frappe._") and node.args:
            return text_of(node.args[0])
        if isinstance(node.func, ast.Attribute) and node.func.attr == "format":
            return text_of(node.func.value)
    if isinstance(node, ast.BinOp):
        l, r = text_of(node.left), text_of(node.right)
        return (l or "") + (r or "") if (l or r) else None
    return None

class Visitor(ast.NodeVisitor):
    def __init__(self, src, rel, source):
        self.src, self.rel, self.source = src, rel, source
        self.stack, self.ifs = [], []
        self.defs, self.throws, self.classes = [], [], []

    def qual(self):
        return ".".join(self.stack) or "<module>"

    def visit_ClassDef(self, node):
        self.classes.append({"class": ".".join(self.stack + [node.name]), "bases": [dotted(b) for b in node.bases],
                             "start": node.lineno, "end": node.end_lineno})
        self.stack.append(node.name); self.generic_visit(node); self.stack.pop()

    def _def(self, node):
        calls = Counter(); n_if = 0; n_stmt = 0
        for sub in ast.walk(node):
            if isinstance(sub, ast.Call):
                name = dotted(sub.func); last = name.split(".")[-1]
                if last in KEY_CALLS: calls[last] += 1
            elif isinstance(sub, (ast.If, ast.IfExp)): n_if += 1
            if isinstance(sub, ast.stmt): n_stmt += 1
        decos = [dotted(d.func) if isinstance(d, ast.Call) else dotted(d) for d in node.decorator_list]
        self.defs.append({"source": self.source, "path": self.rel, "qualname": ".".join(self.stack + [node.name]),
                          "start": node.lineno, "end": node.end_lineno, "lines": node.end_lineno - node.lineno + 1,
                          "stmts": n_stmt - 1, "branches": n_if, "decorators": decos,
                          "args": [a.arg for a in node.args.args], "calls": dict(calls),
                          "whitelisted": any(d.endswith("whitelist") for d in decos)})
        self.stack.append(node.name); self.generic_visit(node); self.stack.pop()

    visit_FunctionDef = _def
    visit_AsyncFunctionDef = _def

    def visit_If(self, node):
        cond = ast.get_source_segment(self.src, node.test) or ""
        self.ifs.append(" ".join(cond.split())[:400])
        for s in node.body: self.visit(s)
        self.ifs.pop()
        if node.orelse:
            self.ifs.append("else of: " + " ".join(cond.split())[:380])
            for s in node.orelse: self.visit(s)
            self.ifs.pop()

    def visit_Call(self, node):
        name = dotted(node.func); last = name.split(".")[-1]
        if last in ("throw", "msgprint"):
            msg = text_of(node.args[0]) if node.args else None
            exc = None
            for kw in node.keywords:
                if kw.arg in ("exc", "raise_exception"): exc = ast.get_source_segment(self.src, kw.value)
            if len(node.args) > 1 and last == "throw": exc = exc or ast.get_source_segment(self.src, node.args[1])
            self.throws.append({"source": self.source, "path": self.rel, "line": node.lineno, "kind": last,
                                "in": self.qual(), "message": msg, "exception": exc,
                                "conditions": list(self.ifs[-3:])})
        self.generic_visit(node)

    def visit_Raise(self, node):
        if node.exc is not None:
            target = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
            msg = text_of(node.exc.args[0]) if isinstance(node.exc, ast.Call) and node.exc.args else None
            self.throws.append({"source": self.source, "path": self.rel, "line": node.lineno, "kind": "raise",
                                "in": self.qual(), "message": msg, "exception": dotted(target),
                                "conditions": list(self.ifs[-3:])})
        self.generic_visit(node)

def classify(rel):
    p = rel.replace("\\", "/"); base = os.path.basename(p)
    if "/patches/" in p or p.startswith("patches/"): return "patch"
    if base.startswith("test_") or "/tests/" in p or "/test_" in p or base in ("conftest.py",): return "test"
    if "/demo/" in p or "/setup/setup_wizard/" in p or "/setup/demo" in p: return "setup"
    return "logic"

def run_source(spec):
    name = spec["name"]; base = os.path.join(SRC, name)
    out = os.path.join(OUT, name); os.makedirs(out, exist_ok=True)
    files, doctypes, defs, throws, classes, tests, reports, others = [], [], [], [], [], [], [], []
    hooks = {}; errors = []
    for dp, dn, fn in os.walk(base):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            full = os.path.join(dp, f); rel = os.path.relpath(full, base).replace("\\", "/")
            ext = os.path.splitext(f)[1].lower()
            if ext not in (".py", ".json", ".js", ".ts", ".vue", ".html", ".sql", ".md", ".txt", ".csv", ".toml", ".yml", ".yaml"): continue
            try:
                raw = open(full, "rb").read()
            except OSError as e:
                errors.append({"path": rel, "error": str(e)}); continue
            if len(raw) > 3_000_000: continue
            txt = raw.decode("utf-8", "replace"); nlines = txt.count("\n") + 1
            rec = {"source": name, "path": rel, "ext": ext, "lines": nlines, "bytes": len(raw),
                   "sha1": hashlib.sha1(raw).hexdigest(), "module": rel.split("/")[1] if rel.count("/") >= 2 else ""}
            if ext == ".py":
                rec["class"] = classify(rel)
                try:
                    tree = ast.parse(txt)
                except SyntaxError as e:
                    # Newer Python allows "except A, B:" without brackets; add them (same line count) and retry.
                    fixed = re.sub(r"(?m)^(\s*except\s+)([A-Za-z_][\w.]*(?:\s*,\s*[A-Za-z_][\w.]*)+)(\s*:)", r"\1(\2)\3", txt)
                    try:
                        tree = ast.parse(fixed); rec["parsed_with_fix"] = "bracketed except list"
                    except SyntaxError:
                        errors.append({"path": rel, "error": "syntax: " + str(e)}); files.append(rec); continue
                v = Visitor(txt, rel, name); v.visit(tree)
                rec["defs"] = len(v.defs); rec["throws"] = len(v.throws)
                if rec["class"] == "test":
                    tests.extend({"source": name, "path": rel, "qualname": d["qualname"], "start": d["start"], "end": d["end"]}
                                 for d in v.defs if d["qualname"].split(".")[-1].startswith("test"))
                else:
                    for d in v.defs: d["class"] = rec["class"]
                    defs.extend(v.defs); throws.extend(v.throws)
                    classes.extend(dict(c, source=name, path=rel) for c in v.classes)
                if f == "hooks.py":
                    for node in tree.body:
                        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                            key = node.targets[0].id
                            try: hooks[key] = ast.literal_eval(node.value)
                            except Exception: hooks[key] = {"_source": (ast.get_source_segment(txt, node.value) or "")[:6000]}
            elif ext == ".json":
                try: data = json.loads(txt)
                except Exception: data = None
                if isinstance(data, dict) and data.get("doctype") == "DocType":
                    fields = [{k: fd.get(k) for k in ("fieldname", "fieldtype", "label", "options", "reqd", "read_only", "hidden",
                                                     "depends_on", "mandatory_depends_on", "read_only_depends_on", "fetch_from",
                                                     "default", "unique", "allow_on_submit", "no_copy", "in_list_view",
                                                     "precision", "non_negative", "set_only_once", "is_virtual") if fd.get(k) not in (None, "", 0)}
                              for fd in data.get("fields", [])]
                    doctypes.append({"source": name, "path": rel, "name": data.get("name"), "module": data.get("module"),
                                     "istable": data.get("istable", 0), "issingle": data.get("issingle", 0),
                                     "is_submittable": data.get("is_submittable", 0), "is_tree": data.get("is_tree", 0),
                                     "is_virtual": data.get("is_virtual", 0), "autoname": data.get("autoname"),
                                     "naming_rule": data.get("naming_rule"), "title_field": data.get("title_field"),
                                     "track_changes": data.get("track_changes", 0), "editable_grid": data.get("editable_grid", 0),
                                     "n_fields": len(fields), "fields": fields,
                                     "links": data.get("links", []), "states": data.get("states", []),
                                     "permissions": [{k: p.get(k) for k in p if p.get(k) not in (None, "", 0)} for p in data.get("permissions", [])]})
                    rec["kind"] = "doctype"
                elif isinstance(data, dict) and data.get("doctype") in ("Report", "Workflow", "Print Format", "Workspace", "Number Card",
                                                                         "Dashboard Chart", "Notification", "Web Form", "Form Tour", "Module Onboarding", "Onboarding Step", "Page"):
                    rec["kind"] = data.get("doctype")
                    if data.get("doctype") == "Report":
                        reports.append({"source": name, "path": rel, "name": data.get("name"), "module": data.get("module"),
                                        "report_type": data.get("report_type"), "ref_doctype": data.get("ref_doctype"),
                                        "is_standard": data.get("is_standard"), "roles": [r.get("role") for r in data.get("roles", [])]})
                    else:
                        others.append({"source": name, "path": rel, "kind": data.get("doctype"), "name": data.get("name")})
            files.append(rec)
    def dump(fn, rows):
        with open(os.path.join(out, fn), "w") as fh:
            for r in rows: fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    dump("files.jsonl", files); dump("doctypes.jsonl", doctypes); dump("defs.jsonl", defs); dump("throws.jsonl", throws)
    dump("classes.jsonl", classes); dump("tests.jsonl", tests); dump("reports.jsonl", reports); dump("other_fixtures.jsonl", others)
    def strkeys(o):
        if isinstance(o, dict): return {str(k): strkeys(v) for k, v in o.items()}
        if isinstance(o, (list, tuple, set)): return [strkeys(v) for v in o]
        return o
    json.dump(strkeys(hooks), open(os.path.join(out, "hooks.json"), "w"), indent=1, default=str, sort_keys=True)
    py = [f for f in files if f["ext"] == ".py"]
    by_mod = defaultdict(lambda: Counter())
    for f in py:
        m = f["module"] or "(root)"; c = f.get("class", "logic")
        by_mod[m][c + "_files"] += 1; by_mod[m][c + "_lines"] += f["lines"]
    for d in defs: by_mod[d["path"].split("/")[1] if d["path"].count("/") >= 2 else "(root)"]["defs_" + d["class"]] += 1
    for t in throws: by_mod[t["path"].split("/")[1] if t["path"].count("/") >= 2 else "(root)"]["throws"] += 1
    for d in doctypes: by_mod[(d["path"].split("/")[1]) if d["path"].count("/") >= 2 else "(root)"]["doctypes"] += 1
    for f in files:
        if f["ext"] in (".js", ".ts", ".vue"): by_mod[f["module"] or "(root)"]["js_lines"] += f["lines"]
    return {"source": name, "commit": spec["commit"], "files": len(files), "python_files": len(py),
            "python_lines": sum(f["lines"] for f in py), "logic_lines": sum(f["lines"] for f in py if f.get("class") == "logic"),
            "test_lines": sum(f["lines"] for f in py if f.get("class") == "test"),
            "js_lines": sum(f["lines"] for f in files if f["ext"] in (".js", ".ts", ".vue")),
            "doctypes": len(doctypes), "child_tables": sum(1 for d in doctypes if d["istable"]),
            "submittable": sum(1 for d in doctypes if d["is_submittable"]), "singles": sum(1 for d in doctypes if d["issingle"]),
            "fields": sum(d["n_fields"] for d in doctypes),
            "defs_logic": sum(1 for d in defs if d["class"] == "logic"), "defs_patch": sum(1 for d in defs if d["class"] == "patch"),
            "defs_setup": sum(1 for d in defs if d["class"] == "setup"),
            "whitelisted": sum(1 for d in defs if d["whitelisted"]), "throw_sites": len(throws), "test_functions": len(tests),
            "reports": len(reports), "hooks_keys": sorted(hooks.keys()), "parse_errors": errors,
            "by_module": {m: dict(c) for m, c in sorted(by_mod.items())}}

def main():
    lock = json.load(open(os.path.join(KB, "sources.lock.json")))
    summary = [run_source(s) for s in lock if os.path.isdir(os.path.join(SRC, s["name"]))]
    json.dump(summary, open(os.path.join(KB, "inventory-summary.json"), "w"), indent=1, sort_keys=True)
    for s in summary:
        print(s["source"], {k: v for k, v in s.items() if k not in ("by_module", "hooks_keys", "parse_errors", "source")}, "errors:", len(s["parse_errors"]))

if __name__ == "__main__":
    main()
