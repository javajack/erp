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
    status_rows = []; tot = {"rules": 0, "a1n": 0, "a1f": 0, "a2n": 0, "a2f": 0, "a3n": 0, "a3f": 0, "a3hi": 0, "a3miss": 0, "a3found": 0, "a3pk": 0}
    order = {}
    for p in pkgs:
        pid = p["id"]; g = group_of(pid); rules = data[pid]; order[g[0]] = order.get(g[0], 0) + 1
        ver = jload(os.path.join(KB, "verification", pid + ".json"), {})
        def audit(sfx):
            rows = jl(os.path.join(KB, "audits", "%s.%s.jsonl" % (pid, sfx))); rr = [r for r in rows if r.get("type") == "rule"]; ff = [r for r in rows if r.get("type") == "function"]
            return {"n": len(rr), "faithful": sum(1 for r in rr if r.get("verdict") == "faithful"), "high": sum(1 for r in rr if r.get("verdict") != "faithful" and r.get("severity") == "high"),
                    "found": sum(int(f.get("behaviours_found") or 0) for f in ff), "missing": sum(len(f.get("behaviours_missing") or []) for f in ff), "by": {r["id"]: r for r in rr if r.get("id")}}
        a1, a2, a3 = audit("audit"), audit("audit2"), audit("audit3")
        corr3 = {c.get("ref"): c for c in jl(os.path.join(KB, "audits", pid + ".corrections3.jsonl"))}
        reread = (jload(os.path.join(KB, "verification", "_reread.json"), {}) or {}).get(pid, "not recorded")
        corr = {c.get("ref"): c for c in jl(os.path.join(KB, "audits", pid + ".corrections.jsonl"))}
        ok = bool(ver) and not ver.get("errors") and not ver.get("defs_uncovered") and not ver.get("throws_uncovered")
        tot["rules"] += len(rules); tot["a1n"] += a1["n"]; tot["a1f"] += a1["faithful"]; tot["a2n"] += a2["n"]; tot["a2f"] += a2["faithful"]; tot["a3n"] += a3["n"]; tot["a3f"] += a3["faithful"]; tot["a3hi"] += a3["high"]; tot["a3miss"] += a3["missing"]; tot["a3found"] += a3["found"]; tot["a3pk"] += 1 if a3["n"] else 0
        pct = lambda a: ("%d of %d" % (a["faithful"], a["n"])) if a["n"] else "not run"
        miss = ("%d of %d (after re-read)" % (a3["missing"], a3["found"])) if a3["found"] else (("%d of %d" % (a2["missing"], a2["found"])) if a2["found"] else (("%d of %d" % (a1["missing"], a1["found"])) + " (round 1)" if a1["found"] else "not run"))
        ncorr = sum(1 for c in corr3.values() if c.get("action") in ("corrected", "added"))
        a3c = ("%d of %d%s" % (a3["faithful"], a3["n"], (", %d rules then corrected" % ncorr) if corr3 else "")) if a3["n"] else "not run"
        status_rows.append("| [%s](/kb/%s/%s/) | %s | %d | %d | %s | %s | %s | %s | %s | %s |" % (pid, g[0], pid.lower(), cell(p["title"]), p["python_lines"], len(rules), "pass" if ok else ("not run" if not ver else "fail"), reread, pct(a1), pct(a2), a3c, miss))
        if not rules: continue
        # chapter
        chap = open(os.path.join(KB, "domains", pid + ".md")).read() if os.path.exists(os.path.join(KB, "domains", pid + ".md")) else "_Chapter not written._\n"
        chap = re.sub(r"\A\s*# [^\n]*\n", "", chap)
        chap = link_ids(esc(chap))
        src = lock[p["source"]]; npages = (len(rules) - 1) // PER_PAGE + 1
        head = fm(p["title"], "What the %s code does in this area: entities, flows, calculations, postings and settings, with links to every rule." % src["repo"], order=order[g[0]])
        if a3["n"]: audit_text = "Independent audit after the re-read: **%d of %d** sampled rules judged fully faithful, %d high-severity finding%s%s." % (a3["faithful"], a3["n"], a3["high"], "" if a3["high"] == 1 else "s", "; the findings were then corrected" if corr3 else "")
        elif a2["n"]: audit_text = "Independent audit of the first-pass rules after corrections: **%s** judged fully faithful (first audit: %s); not audited again since." % (pct(a2), pct(a1))
        elif a1["n"]: audit_text = "Independent audit of the first-pass rules: **%s** judged fully faithful; not audited again since." % pct(a1)
        else: audit_text = "Independent audit: **not run** for this package."
        box = [":::note[Where this comes from]", "Digested from `%s` at commit `%s` (%s lines of logic in %d files). **%d rules**, each citing the code it describes." % (src["repo"], src["commit"][:12], format(p["python_lines"], ","), p["python_files"], len(rules)),
               "", "Mechanical check: **%s**. Line-by-line re-read: **%s**. %s Treat every rule as a claim to confirm against the linked code before relying on it." % ("pass" if ok else "not passed", reread, audit_text), ":::", ""]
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
                au = a3["by"].get(rid) or a2["by"].get(rid) or a1["by"].get(rid)
                if au:
                    rnd = 3 if rid in a3["by"] else (2 if rid in a2["by"] else 1); c = corr3.get(rid) if rnd == 3 else corr.get(rid)
                    out.append("**Audit** round %d (%s the re-read): %s%s\n" % (rnd, "after" if rnd == 3 else "before", au.get("verdict"), (", then " + str(c.get("action"))) if (c and rnd != 2) else ""))
                out.append("---\n")
            open(os.path.join(OUT, "rules", "%s-%d.md" % (pid.lower(), i + 1)), "w").write("\n".join(out))
    # domain specifications written from the rules (research/kb/synthesis/*.md)
    SYN = os.path.join(KB, "synthesis"); SOUT = os.path.join(os.path.dirname(OUT), "domain-specs")
    def esc_md(text):
        out = []; fenced = False
        for line in text.split("\n"):
            if line.lstrip().startswith("~~~") or line.lstrip().startswith(chr(96) * 3): fenced = not fenced; out.append(line); continue
            if fenced: out.append(line); continue
            parts = line.split(chr(96))
            for k in range(0, len(parts), 2): parts[k] = parts[k].replace("<", "&lt;")
            out.append(link_ids(chr(96).join(parts)))
        return "\n".join(out)
    nsyn = 0
    if os.path.isdir(SYN):
        os.makedirs(SOUT, exist_ok=True)
        for f in sorted(glob.glob(os.path.join(SYN, "*.md"))):
            if f.endswith(".notes.md"): continue
            text = open(f).read(); parts = text.split("---", 2)
            if len(parts) != 3 or parts[0].strip(): print("skipped (no front matter):", os.path.basename(f)); continue
            open(os.path.join(SOUT, os.path.basename(f)), "w").write("---" + parts[1] + "---" + esc_md(parts[2])); nsyn += 1
    print("domain specification pages rendered", nsyn)
    # status page
    os.makedirs(OUT, exist_ok=True)
    st = [fm("Coverage and audit status", "Per-package results of the mechanical checks and the independent audits.", order=3),
          "Generated from the verification and audit files. Rules in total: **%s**. Audit after the line-by-line re-read (%d core packages, a fresh random sample of 30 rules each): **%d of %d** sampled rules fully faithful, %d high-severity findings; in whole-function checks **%d of %d** behaviours had no rule. Earlier audits of the first-pass rules: **%d of %d** fully faithful, then **%d of %d** after corrections on rules not sampled before.\n" % (format(tot["rules"], ","), tot["a3pk"], tot["a3f"], tot["a3n"], tot["a3hi"], tot["a3miss"], tot["a3found"], tot["a1f"], tot["a1n"], tot["a2f"], tot["a2n"]),
          "Packages marked **done** under line-by-line re-read were re-read in full against the code and revised after audits 1 and 2, so those two columns describe their rules before that revision. Audit 3 describes them after it; its findings were then checked against the code and corrected, and the count of rules changed is shown. **single pass** means the rules were written once, chunk by chunk, with no separate re-read. **not planned** means first-pass rules with a refreshed chapter only. The audits used different auditing models (see the method page), so compare the columns with care.\n", "| Package | Area | Lines | Rules | Mechanical check | Line-by-line re-read | Audit 1 faithful | Audit 2 faithful | Audit 3 faithful (after re-read) | Behaviours missed in whole-function checks |", "|---|---|---:|---:|---|---|---|---|---|---|"] + status_rows
    open(os.path.join(OUT, "status.md"), "w").write("\n".join(st) + "\n")
    os.makedirs(os.path.join(OUT, "reference"), exist_ok=True)
    for name, title, desc in (("data-model", "Data model catalogue", "Every entity in the digested applications, by kind, with the most referenced ones."), ("event-wiring", "Event wiring", "Which handlers run on which document events and schedules.")):
        body = re.sub(r"\A\s*# [^\n]*\n", "", open(os.path.join(KB, "reference", name + ".md")).read())
        open(os.path.join(OUT, "reference", name + ".md"), "w").write(fm(title, desc) + esc(body))
    oqb = []; noq = 0; npk = 0
    for p in pkgs:
        rows = [(r, q) for r in data[p["id"]] for q in (r.get("open_questions") or []) if str(q).strip()]
        if not rows: continue
        npk += 1; noq += len(rows)
        oqb += ["## %s" % esc(p["title"]), "", "| Rule | Subject | Open question |", "|---|---|---|"] + ["| [%s](%s) | %s | %s |" % (r["id"], where[r["id"]], cell(r.get("title") or ""), cell(q)) for r, q in rows] + [""]
    open(os.path.join(OUT, "reference", "open-questions.md"), "w").write(fm("Open questions in the rules", "Every question a rule author left open, by package, with a link to the rule.", order=9) + "Each rule can carry open questions: points its author could not settle from the code alone, or behaviour of the source that looks unintended. They are listed here so that a decision is taken on each before it is built. There are **%d questions in %d packages**.\n\n" % (noq, npk) + "\n".join(oqb))
    print("packages rendered", sum(1 for p in pkgs if data[p["id"]]), "rules", tot["rules"])

if __name__ == "__main__":
    main()
