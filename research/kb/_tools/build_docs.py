#!/usr/bin/env python3
"""Render the knowledge base into pages for the documentation site.

Run:  python3 -I research/kb/_tools/build_docs.py
Reads research/kb/{packages.json,sources.lock.json,rules,domains,verification,audits,reference}.
Writes docs/src/content/docs/kb/<group>/<package>.md (chapter), docs/src/content/docs/kb/rules/<package>-<n>.md
(rule catalogue, 120 rules a page), docs/src/content/docs/kb/status.md and the two reference pages.
Everything it writes is generated; edit the sources, not the pages.
"""
import json, os, re, shutil, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KB = os.path.join(ROOT, "research", "kb"); OUT = os.path.join(ROOT, "docs", "src", "content", "docs", "kb")
PER_PAGE = 120
GROUPS = [("accounting", "Accounting", r"^E-ACC-|^E-CTL-ACC$"), ("trade", "Selling and buying", r"^E-CTL-TRADE$|^E-CTL-MISC$|^E-SELL-|^E-BUY$"),
          ("inventory", "Inventory", r"^E-STK-|^E-CTL-STOCK$|^E-SUBCON$"), ("manufacturing", "Manufacturing", r"^E-MFG-"),
          ("india-gst", "India GST and compliance", r"^I-"), ("payroll", "Payroll", r"^H-PAY-"), ("hr", "Human resources", r"^H-"),
          ("assets-projects", "Assets and projects", r"^E-ASSETS$|^E-PROJECTS$"), ("setup-crm", "Setup, CRM and support", r"^E-SETUP$|^E-CRM$|^E-SUPPORT-ETC$|^E-MISC$"),
          ("lending", "Lending", r"^L-"), ("payments", "Payment gateways", r"^P-"), ("framework", "Framework behaviour", r"^F-")]

def jl(p): return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
def jload(p, d=None): return json.load(open(p)) if os.path.exists(p) else d
def group_of(pid): return next((g for g in GROUPS if re.search(g[2], pid)), GROUPS[-1])
def esc(s):
    parts = str(s).split("`")
    for i in range(0, len(parts), 2): parts[i] = parts[i].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("{", "&#123;").replace("}", "&#125;")
    return "`".join(parts)
def cell(s): return esc(s).replace("|", "\\|").replace("\n", " ")
def fm(title, desc, order=None, hidden=False, toc=True):
    out = ["---", "title: " + json.dumps(title), "description: " + json.dumps(desc)]
    if order is not None or hidden:
        out.append("sidebar:")
        if order is not None: out.append("  order: %d" % order)
        if hidden: out.append("  hidden: true")
    if not toc: out.append("tableOfContents: false")
    out.append("pagefind: true"); out.append("---"); return "\n".join(out) + "\n\n"

def main():
    pkgs = jload(os.path.join(KB, "packages.json")); lock = {s["name"]: s for s in jload(os.path.join(KB, "sources.lock.json"))}
    for d in glob.glob(os.path.join(OUT, "*")):
        if os.path.isdir(d) and os.path.basename(d) in [g[0] for g in GROUPS] + ["rules", "reference"]: shutil.rmtree(d)
    where = {}; data = {}
    for p in pkgs:
        rules = sorted(jl(os.path.join(KB, "rules", p["id"] + ".jsonl")), key=lambda r: str(r.get("id")))
        data[p["id"]] = rules
        for i, r in enumerate(rules): where[r["id"]] = "/kb/rules/%s-%d/#%s" % (p["id"].lower(), i // PER_PAGE + 1, r["id"].lower())
    idre = re.compile(r"(?<![A-Za-z0-9/#-])((?:" + "|".join(re.escape(p["id"]) for p in sorted(pkgs, key=lambda p: -len(p["id"]))) + r")-\d{3,6})(?![0-9])")
    def link_ids(text):
        parts = text.split("`")
        for i in range(0, len(parts), 2): parts[i] = idre.sub(lambda m: "[%s](%s)" % (m.group(1), where[m.group(1)]) if m.group(1) in where else m.group(1), parts[i])
        return "`".join(parts)
    def permalink(s):
        src = lock.get(s.get("source")); 
        if not src: return "%s:%s" % (s.get("path"), s.get("start"))
        return "[%s L%s–%s](https://github.com/%s/blob/%s/%s#L%s-L%s)" % (s["path"].split("/")[-1], s["start"], s["end"], src["repo"], src["commit"], s["path"], s["start"], s["end"])
    status_rows = []; tot = {"rules": 0, "a1n": 0, "a1f": 0, "a2n": 0, "a2f": 0}
    order = {}
    for p in pkgs:
        pid = p["id"]; g = group_of(pid); rules = data[pid]; order[g[0]] = order.get(g[0], 0) + 1
        ver = jload(os.path.join(KB, "verification", pid + ".json"), {})
        def audit(sfx):
            rows = jl(os.path.join(KB, "audits", "%s.%s.jsonl" % (pid, sfx))); rr = [r for r in rows if r.get("type") == "rule"]; ff = [r for r in rows if r.get("type") == "function"]
            return {"n": len(rr), "faithful": sum(1 for r in rr if r.get("verdict") == "faithful"), "high": sum(1 for r in rr if r.get("verdict") != "faithful" and r.get("severity") == "high"),
                    "found": sum(int(f.get("behaviours_found") or 0) for f in ff), "missing": sum(len(f.get("behaviours_missing") or []) for f in ff), "by": {r["id"]: r for r in rr if r.get("id")}}
        a1, a2 = audit("audit"), audit("audit2")
        reread = (jload(os.path.join(KB, "verification", "_reread.json"), {}) or {}).get(pid, "not recorded")
        corr = {c.get("ref"): c for c in jl(os.path.join(KB, "audits", pid + ".corrections.jsonl"))}
        ok = bool(ver) and not ver.get("errors") and not ver.get("defs_uncovered") and not ver.get("throws_uncovered")
        tot["rules"] += len(rules); tot["a1n"] += a1["n"]; tot["a1f"] += a1["faithful"]; tot["a2n"] += a2["n"]; tot["a2f"] += a2["faithful"]
        pct = lambda a: ("%d of %d" % (a["faithful"], a["n"])) if a["n"] else "not run"
        status_rows.append("| [%s](/kb/%s/%s/) | %s | %d | %d | %s | %s | %s | %s | %s |" % (pid, g[0], pid.lower(), cell(p["title"]), p["python_lines"], len(rules), "pass" if ok else ("not run" if not ver else "fail"), reread, pct(a1), pct(a2), ("%d of %d" % (a2["missing"], a2["found"])) if a2["found"] else (("%d of %d" % (a1["missing"], a1["found"])) + " (round 1)" if a1["found"] else "not run")))
        if not rules: continue
        # chapter
        chap = open(os.path.join(KB, "domains", pid + ".md")).read() if os.path.exists(os.path.join(KB, "domains", pid + ".md")) else "_Chapter not written._\n"
        chap = re.sub(r"\A\s*# [^\n]*\n", "", chap)
        chap = link_ids(esc(chap))
        src = lock[p["source"]]; npages = (len(rules) - 1) // PER_PAGE + 1
        head = fm(p["title"], "What the %s code does in this area: entities, flows, calculations, postings and settings, with links to every rule." % src["repo"], order=order[g[0]])
        box = [":::note[Where this comes from]", "Digested from `%s` at commit `%s` (%s lines of logic in %d files). **%d rules**, each citing the code it describes." % (src["repo"], src["commit"][:12], format(p["python_lines"], ","), p["python_files"], len(rules)),
               "", "Mechanical check: **%s**. Independent audit after corrections: **%s** sampled rules judged fully faithful%s. Line-by-line re-read after those audits: **%s**. Treat every rule as a claim to confirm against the linked code before relying on it." % ("pass" if ok else "not passed", pct(a2) if a2["n"] else "not yet run", (" (first audit, before corrections: %s)" % pct(a1)) if a1["n"] else "", reread), ":::", ""]
        cat = ["## Rule catalogue", "", "| Page | Rules |", "|---|---|"] + ["| [Part %d](/kb/rules/%s-%d/) | %s to %s |" % (i + 1, pid.lower(), i + 1, rules[i * PER_PAGE]["id"], rules[min(len(rules), (i + 1) * PER_PAGE) - 1]["id"]) for i in range(npages)]
        os.makedirs(os.path.join(OUT, g[0]), exist_ok=True)
        open(os.path.join(OUT, g[0], pid.lower() + ".md"), "w").write(head + "\n".join(box) + "\n" + chap.rstrip() + "\n\n" + "\n".join(cat) + "\n")
        # rule pages
        os.makedirs(os.path.join(OUT, "rules"), exist_ok=True)
        for i in range(npages):
            chunk = rules[i * PER_PAGE:(i + 1) * PER_PAGE]
            out = [fm("%s: rules %s to %s" % (pid, chunk[0]["id"].split("-")[-1], chunk[-1]["id"].split("-")[-1]), "Rule catalogue for %s, part %d of %d." % (p["title"], i + 1, npages), hidden=True, toc=False),
                   "Part %d of %d for [%s](/kb/%s/%s/). Source: `%s` at `%s`.\n" % (i + 1, npages, cell(p["title"]), g[0], pid.lower(), src["repo"], src["commit"][:12])]
            for r in chunk:
                rid = r["id"]; out.append("<a id=\"%s\"></a>\n" % rid.lower()); out.append("### %s · %s\n" % (rid, esc(r.get("title", ""))))
                meta = ["`%s`" % r.get("kind"), "trigger `%s`" % str(r.get("trigger", "")).replace("`", "")]
                if r.get("applies_to"): meta.append("applies to " + esc(", ".join(map(str, r["applies_to"]))))
                if r.get("india_specific"): meta.append("India-specific")
                meta.append("confidence " + str(r.get("confidence")))
                out.append(" · ".join(meta) + "\n"); out.append(link_ids(esc(r.get("statement", ""))) + "\n")
                for key, label, numbered in (("conditions", "Conditions", False), ("steps", "Steps", True), ("settings", "Settings", False), ("errors", "Refused when", False), ("edge_cases", "Edge cases", False), ("porting_notes", "Porting notes", False), ("open_questions", "Open questions", False)):
                    v = [x for x in (r.get(key) or []) if isinstance(x, str) and x.strip()]
                    if v: out.append("**%s**\n" % label); out.append("\n".join(("%d. " % (n + 1) if numbered else "- ") + link_ids(esc(x)).replace("\n", " ") for n, x in enumerate(v)) + "\n")
                if r.get("formula"): out.append("**Formula**\n"); out.append(link_ids(esc(r["formula"])) + "\n")
                le = [x for x in (r.get("ledger_effects") or []) if isinstance(x, dict)]
                if le: out.append("**Ledger effects**\n"); out.append("| Ledger | Debit | Credit | Amount | On reversal |\n|---|---|---|---|---|\n" + "\n".join("| %s | %s | %s | %s | %s |" % tuple(cell(x.get(k, "") or "") for k in ("ledger", "debit", "credit", "amount", "reversal")) for x in le) + "\n")
                ev = "; ".join("%s `%s`" % (permalink(s), s.get("symbol") or "module") for s in r.get("sources") or [])
                out.append("**Evidence** " + ev + "\n")
                ts = ["`%s`" % t.get("symbol") for t in (r.get("tests") or []) if t.get("symbol")]
                if ts: out.append("**Tests cited** " + ", ".join(ts[:6]) + "\n")
                au = a2["by"].get(rid) or a1["by"].get(rid)
                if au:
                    rnd = 2 if rid in a2["by"] else 1; c = corr.get(rid)
                    out.append("**Audit** round %d: %s%s\n" % (rnd, au.get("verdict"), (", then " + str(c.get("action"))) if (c and rnd == 1) else ""))
                out.append("---\n")
            open(os.path.join(OUT, "rules", "%s-%d.md" % (pid.lower(), i + 1)), "w").write("\n".join(out))
    # status page
    os.makedirs(OUT, exist_ok=True)
    st = [fm("Coverage and audit status", "Per-package results of the mechanical checks and the independent audits.", order=3),
          "Generated from the verification and audit files. Rules in total: **%s**. First audit: **%d of %d** sampled rules fully faithful. Second audit, after corrections, on rules not sampled before: **%d of %d**.\n" % (format(tot["rules"], ","), tot["a1f"], tot["a1n"], tot["a2f"], tot["a2n"]),
          "The audits sampled the first-pass rules. Packages marked **done** under line-by-line re-read were afterwards re-read in full against the code and revised, so their audit figures describe the rules before that revision; no audit has been run since. **single pass** means the rules were written once, chunk by chunk, with no separate re-read. **not planned** means first-pass rules with a refreshed chapter only.\n", "| Package | Area | Lines | Rules | Mechanical check | Line-by-line re-read | Audit 1 faithful | Audit 2 faithful | Behaviours missed in whole-function checks |", "|---|---|---:|---:|---|---|---|---|---|"] + status_rows
    open(os.path.join(OUT, "status.md"), "w").write("\n".join(st) + "\n")
    os.makedirs(os.path.join(OUT, "reference"), exist_ok=True)
    for name, title, desc in (("data-model", "Data model catalogue", "Every entity in the digested applications, by kind, with the most referenced ones."), ("event-wiring", "Event wiring", "Which handlers run on which document events and schedules.")):
        body = re.sub(r"\A\s*# [^\n]*\n", "", open(os.path.join(KB, "reference", name + ".md")).read())
        open(os.path.join(OUT, "reference", name + ".md"), "w").write(fm(title, desc) + esc(body))
    print("packages rendered", sum(1 for p in pkgs if data[p["id"]]), "rules", tot["rules"])

if __name__ == "__main__":
    main()
