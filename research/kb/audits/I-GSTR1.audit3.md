# Audit 3, package I-GSTR1: GSTR-1 data, sections, books mapping, filing and logs

Date: 2026-12-26. Static reading of the pinned source only; nothing was executed or imported, tests were not run, and the web was not used.

## Counts

| Sample | Total | Result |
| --- | --- | --- |
| Rules | 30 | faithful 29, inaccurate 1, incomplete 0, wrong-citation 0 |
| Dispositions | 0 | the input file holds no disposition sample |
| Functions | 4 | no uncaptured behaviour found |

Severity: high 0, medium 1, low 0, none 29.

## High-severity findings

None.

## The one non-faithful rule

I-GSTR1-246 (inaccurate, medium). In gstr_1.js:2477-2500 only an upload with status P returns early. A partial success (PE) opens the errors tab and then still re-enables the action buttons and raises the partial-success alert. The rule's "Upload PE ... Otherwise continue" wording excludes PE from those later steps.

## Patterns

- With one finding there is no error pattern to speak of; no rule field was found to be systematically misread.
- The one slip is in control flow: two consecutive branches of which only the first returns, described as if both did.
- Several rules are faithful only together with a neighbouring rule (for example 176 with 141, 214 with 213, 191 with 230, 115 with 116, 163 with 161). A porter should read them as sets.
- Function 1: the common query filters are captured by I-GSTR1-002, which was not in the list of citing ids given for that function.

## Limits

- The function check compares behaviour in each listed function body with the listed rules; callees were read where needed to judge them.
- I-GSTR1-300 rests on reading class-level dictionary mutation; it was not observed at run time.
- The sample is 30 of the package's 308 rules; this result says nothing direct about the rest.
