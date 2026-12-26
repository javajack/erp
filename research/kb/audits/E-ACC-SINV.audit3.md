# Audit 3: E-ACC-SINV (26 December 2026)

Sample: 30 rules, 0 dispositions (the input list is empty), 4 functions.

## Rule verdicts
| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 2 |
| inaccurate | 2 |
| wrong-citation | 0 |

Severity: high 0, medium 0, low 4, none 26.

## High-severity findings
None.

## The four non-faithful rules (all low)
- E-ACC-SINV-635 (incomplete, in-cited-lines, also in E-ACC-SINV-623): The cited pos_controller.js 981-993 shows that checkout saves a dirty form and opens payment only if the save succeeds (a clean form proceeds at once). The statement mentions only what follows a failed save and never states this gate. The rest matches: frm.save swallows the rejection (form.js 883-896), so the click handler does continue after a failure.
- E-ACC-SINV-395 (inaccurate): json 877-878 makes the section collapsible with collapsible_depends_on discount_amount. layout.js 511-522 evaluates it on every refresh and collapses the section when the result is FALSE; a truthy value keeps it open. Missing mandatory fields or a user expansion also keep it open. The rule says the condition is evaluated only when the amount is populated and is otherwise inactive, and never says what it does.
- E-ACC-SINV-745 (incomplete, in-cited-lines, also in E-ACC-SINV-341): The cited lines 3306-3334 and 3351-3366 fix which source address feeds which target field and which party each link must name. The statement gives only the generic mechanics and one shared-source remark, so the mapping cannot be built from it. E-ACC-SINV-340 (purchase) and 341 (sales) state it.
- E-ACC-SINV-518 (inaccurate): json 2308-2309: commission_section collapses when sales_partner is EMPTY and is expanded when populated (layout.js 511-522), with missing mandatory or user expansion keeping it open. The rule states no effect and wrongly says the condition is otherwise inactive.

## Function completeness
No missing behaviour found in the 4 listed functions.

## Patterns
- Section collapse rules read the Frappe setting backwards or leave its effect unstated: a truthy collapsible_depends_on keeps the section open, a falsy one collapses it. Both sampled rules of this kind (395, 518) fail. The package has 27 rules with this title pattern and 23 of them use the same sentence template; the unsampled ones were not audited individually, but should be rechecked.
- Two rules (635, 745) describe mechanics and drop the gate or field mapping in their own cited lines; other rules of the package hold it.

## Limits
Frappe internals the rules do not depend on for their claims (user-permission filtering in get_list, file and naming-series services) and the Italian XML template were not read.
