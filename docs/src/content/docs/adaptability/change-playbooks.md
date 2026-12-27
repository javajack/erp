---
title: "Change playbooks"
description: "Worked replays of real regulatory changes through the pack mechanism, used as permanent regression tests."
sidebar:
  order: 3
---

Each playbook replays a real change. They double as **time-travel tests**: the pack test suite sets the clock before the change, loads the pack as it was, applies the update and checks behaviour on both sides of the boundary. A pack release that breaks a past playbook does not ship.

## Playbook 1: a rate change on a date

*Based on the September 2025 GST rate restructuring.*

~~~mermaid
sequenceDiagram
  participant Gov as Official sources
  participant W as Watcher agent
  participant X as Compliance expert
  participant P as Pack pipeline
  participant T as Tenant
  Gov->>W: Council decision and FAQ published
  W->>X: Draft: status "recommended", affected classes, open questions
  Gov->>W: Rate notification published
  W->>X: Draft pack diff: rate rows with valid_from, exclusions, tests
  X->>P: Approve after review
  P->>T: Notice, 212 items change rate on the date, 9 recurring invoices, 3 tax-inclusive price lists
  Note over T: Nothing to do for rates. Review tax-inclusive prices.
  P->>T: Rows take effect by themselves on the effective date
~~~

| Step | Platform behaviour |
|---|---|
| Before the date | New rows exist with a future `valid_from`. Posted rates and draft previews use the applicable time of supply, even for earlier invoices (`01-045`) |
| Straddling transactions | The date-selection rule applies the time-of-supply tests. Where supply is before the change and both invoice and payment are after, the earlier of invoice and payment decides; where supply and payment are before and the invoice after, the payment date decides. The trace shows which test fired |
| Advances | Apply the supply-specific advance rule and §14. Earlier payment alone cannot fix the old rate if supply and invoice follow the change (`01-043` to `01-045`) |
| Credit notes for old invoices | For tax credit notes, use the rate applicable to the original supply via the invoice link (`12-022`) |
| Excluded goods | Goods excluded from the general start stay on their old rows until their own notified date |
| Tax-inclusive prices | The notice lists items whose customer price or margin will change; the owner chooses to hold the price or the margin |
| Open quotes and orders | Flagged for re-pricing; not changed silently |

**Tests kept forever:** an invoice the day before and on the day; the two straddling cases; a credit note after the change for a sale before it; an excluded item; an advance applied across the date.

## Playbook 2: a threshold that steps down

*Based on the e-invoicing threshold, ₹500 crore to ₹5 crore in five reductions across six levels (`10-078` to `10-083`).*

| Element | Implementation |
|---|---|
| Threshold | Reference value `in.gst.einvoice_threshold` with six dated rows |
| Fact | `entity.aggregate_turnover_max_since_start` maintained per PAN across all registrations, by financial year |
| Rule | "Exceeds" comparison: exactly ₹5 crore does not trigger; one rupee more does |
| Early warning | When year-to-date turnover passes 80% of the threshold, the owner and accountant are told what will change and from when |
| Crossing | Applicability turns on from the date the law states for the following period; the capability enables; document templates gain the reference number and code; the connector is set up through a guided flow |
| Related but separate rule | The 30-day reporting limit has its own threshold value and its own rule. It never shares a table with applicability |

**Tests kept forever:** turnover exactly at the threshold; one rupee above; a group whose combined registrations cross but no single one does; an exempt class above the threshold; day 29, 30 and 31 for the reporting limit.

## Playbook 3: an Act is replaced

*Based on the Income-tax Act 2025 taking effect on 1 April 2026.*

| Element | Implementation |
|---|---|
| Concept codes | `wht.contract_payment` and the rest are unchanged |
| Legal reference map | Each code gains a row from 1 April 2026 pointing at the new section and table entry; the old row is closed the day before |
| Regime selection | A date-selection rule picks the Act by the withholding event: an amount credited in March and paid in April stays under the old Act; salary follows payment |
| Forms | Return schemas for the new forms sit beside the old ones. Old-period statements and their corrections keep the old schema |
| Rates and thresholds | New rows where they changed; unchanged values are carried by reference, not copied |
| Certificates and reports | Print the reference in force on the event date |
| Terminology | "Tax year" replaces the older pair of terms in labels from the cut-over; historical documents keep theirs |
| Masters | Party tax categories need no migration because they point at concept codes |

**Tests kept forever:** a March credit paid in April; a March salary paid in April; a correction in 2027 to a statement for 2025-26; a certificate printed for each side of the boundary.

## Playbook 4: a new workflow on an existing process

*Based on the introduction of accept, reject and keep-pending actions on supplier invoices, and the later locking of auto-populated liability.*

| Element | Implementation |
|---|---|
| New states | The pack adds acceptance states to the purchase-side statutory sub-state machine |
| Default behaviour | A setting decides what happens to invoices nobody acts on, matching the portal's own default |
| Agent | The supplier-compliance agent proposes an action per invoice from the match result; a person confirms in bulk |
| Ledger effect | Credit moves from "pending" to "available" on the event the rule names; the posting rule already supports both accounts |
| Downstream lock | Because the return may no longer be edited freely once liability is auto-populated, the close checklist gains a task to correct outward supplies through the amendment route before the return. Filing with that task open is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7] |

## Playbook 5: a retrospective change

| Step | Platform behaviour |
|---|---|
| Load | New rule version with `valid_from` in the past and `published_at` today |
| Impact | List of posted documents whose result differs under the new version, with amounts by period and party |
| Decide | An accountant reviews; the platform proposes adjustment documents in the current open period, linked to the originals |
| Preserve | "As posted" always recomputes to the original result using knowledge time; "as corrected" shows the new result |
| Returns | Amendments are prepared through the route the law allows; nothing already filed is altered |

## Playbook 6: a change is deferred or withdrawn

| Step | Platform behaviour |
|---|---|
| Record | The planned rule row is marked superseded with the deferral notice as its source |
| Enforcement | The check is set to off, or to inform where a soft note helps [decision SWEEP-CMP-25] |
| Data | Fields already captured stay; nothing is deleted |
| Tenants | Told that the change is on hold and that no action is needed |

## Playbook 7: a portal changes its interface

| Step | Platform behaviour |
|---|---|
| Detect | Sandbox contract tests fail, or the portal publishes a release note |
| Build | New adapter version behind the same connector interface |
| Run both | Old and new versions selectable per environment until the portal's cut-over |
| Guard | No silent fallback to a deprecated handshake; failures surface as incidents with documents safely queued |
| Uncertain outcomes | After a timeout the connector asks the portal for status by the original reference before any retry |

## Playbook 8: state-level variation

*Based on professional tax and labour welfare fund, which differ by state and change on state schedules.*

| Element | Implementation |
|---|---|
| Scope | State content layer with its own versions and sources |
| Unverified cells | Where the current schedule for a state could not be confirmed from an official source, the rule is marked unverified and nothing is deducted automatically until a reviewer confirms. The pay run goes on and raises an exception, and a person may enter an amount by hand [decision SWEEP-CMP-11] |
| Abolition | A state ending a levy closes the rule with `valid_to`; historical balances and returns remain |

Every override of a check is recorded and shown on the exception list.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PLB-01 | Time-travel test harness that replays pack history with a controlled clock | P0 |
| PLB-02 | Playbooks 1 to 3 as permanent regression suites | P0 |
| PLB-03 | Tenant impact notice generated from the pack diff and the tenant's own data | P1 |
| PLB-04 | Early-warning alerts on derived facts approaching thresholds | P1 |
| PLB-05 | Retrospective impact report and proposed adjustments | P1 |
| PLB-06 | Dual-version connector operation during portal cut-overs | P1 |
