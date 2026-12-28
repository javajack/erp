---
title: "Change playbooks"
description: "Worked replays of real regulatory changes through the pack mechanism, used as permanent regression tests."
sidebar:
  order: 3
---

[core] Rule infrastructure and jurisdiction content. [pack] Industry settings use published extension points.

Replay dated examples and synthetic failure cases under a controlled clock. Pin engine, adapters, bundle, facts and tenant settings. Run on both sides of each boundary and compare expected dates, clause IDs, balanced journals, forms, warnings, obligations and outbound intents. Dry runs send nothing. Record which changes passed by content alone. A pack release that breaks a past playbook does not ship as it stands. The publisher either fixes it or, where the law itself changed the expected result, a compliance expert updates the expectation with a recorded reason and the affected cases stay visible. This is the publisher's own release control, not a check on a user. Publisher authority and artifact integrity remain firm. [review S4-68]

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
| Advances | Route covered outward goods first to §12(2)(a) under the special notification, including rate changes. Otherwise test advance timing and §14 as applicable (`01-043` to `01-045`, `R-CMP-025`) [review S4-69] |
| Credit notes for old invoices | For tax credit notes, use the rate applicable to the original supply via the invoice link (`12-022`) |
| Excluded goods | Goods excluded from the general start stay on their old rows until their own notified date |
| Tax-inclusive prices | The notice lists items whose customer price or margin will change; the owner chooses to hold the price or the margin |
| Open quotes and orders | Flagged for re-pricing; not changed silently |

For the ordinary §14 cases above, also test supply before change with invoice before and receipt after. Use invoice date. For supply after change with invoice and receipt split use whichever is after. If both preceded supply and the change use the earlier. Use the earlier book or bank receipt date subject to the bank-credit proviso after four working days. Test days four and five with the local working calendar (`R-CMP-024`). Run the [dated goods and service fixtures](/compliance/gst/#dated-rate-tests) too. [review S4-69]

**Tests kept forever:** an invoice the day before and on the day; the two straddling cases; a credit note after the change for a sale before it; an excluded item; an advance applied across the date.

## Playbook 2: a threshold that steps down

*Based on the e-invoicing threshold, ₹500 crore to ₹5 crore in five reductions across six levels (`10-078` to `10-083`).*

| Element | Implementation |
|---|---|
| Threshold | Reference value `in.gst.einvoice_threshold` with six dated rows |
| Fact | `entity.pan_max_preceding_fy_turnover_from_2017_18` per PAN over preceding financial years. Exclude the current year from the statutory test (`R-CMP-034`, `R-CMP-035`) [review S4-70] |
| Rule | "Exceeds" comparison: exactly ₹5 crore does not trigger; one rupee more does |
| Early warning | When year-to-date turnover passes 80% of the threshold, the owner and accountant are told what will change and from when |
| Crossing | Applicability turns on from the date the law states for the following period; the capability enables; templates show pending until validated portal evidence supplies the reference and signed code; the connector is set up through a guided flow [review S4-70] |
| Related but separate rule | The 30-day reporting limit has its own threshold value and its own rule. It never shares a table with applicability |

**Tests kept forever:** turnover exactly at the threshold; one rupee above; one PAN crossing only when its registrations are combined and a different-PAN group remaining separate; an exempt class above the threshold; day 29, 30 and 31 counting the invoice day as day one at exactly ₹10 crore (`R-CMP-030`). Expect the age warning for exceeding the window on day 31. [review S4-70]

## Playbook 3: an Act is replaced

*Based on the Income-tax Act 2025 taking effect on 1 April 2026.*

| Element | Implementation |
|---|---|
| Concept codes | `wht.contract_payment` and the rest are unchanged |
| Legal reference map | Each code gains a row from 1 April 2026 pointing at the new section and table entry; the old row is closed the day before |
| Regime selection | A date-selection rule picks the Act by the withholding event: a March credit on an earlier-of row stays under the old Act even if paid in April. Salary follows payment (`R-CMP-005`) [review S4-71] |
| Forms | Return schemas for the new forms sit beside the old ones. Keep the original for replay. Test separately whether corrections require a new transport version under REG-06 [review S4-71] |
| Rates and thresholds | New rows where they changed; unchanged values are carried by reference, not copied |
| Certificates and reports | Print the reference in force on the event date |
| Terminology | "Tax year" replaces the older pair of terms in labels from the cut-over; historical documents keep theirs |
| Masters | Unchanged concepts retain master references. For a split, test each successor, ambiguous mappings and the review path [review S4-71] |

**Tests kept forever:** a March credit paid in April; a March salary paid in April; a proposed 2027 correction to a 2025-26 statement under both supported and unavailable routes; a certificate printed for each side of the boundary. [review S4-71]

## Playbook 4: a new workflow on an existing process

*Based on the introduction of accept, reject and keep-pending actions on supplier invoices, and the later locking of auto-populated liability.*

| Element | Implementation |
|---|---|
| New states | The pack adds acceptance states to the purchase-side statutory sub-state machine |
| Default behaviour | A setting controls suggestions. Apply the portal's dated no-action rule separately. Record a deemed result without inventing an acceptance response (`01-158`). Test one-period pending only for covered records (`R-CMP-038`) [review S4-72] |
| Agent | The supplier-compliance agent proposes an action per invoice from the match result; a person confirms in bulk |
| Ledger effect | Acceptance alone leaves the credit balance unchanged. Test an accepted but blocked invoice, a changed action requiring 2B recomputation and a partially claimed note. Expect only the eligible movement once [review S4-72] |
| Downstream lock | Because the return may no longer be edited freely once liability is auto-populated, the close checklist gains a task to correct outward supplies through the amendment route before the return. Filing with that task open is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7] |

## Playbook 5: a retrospective change

| Step | Platform behaviour |
|---|---|
| Load | Insert an earlier effective interval. Preserve source publication and independently control recording time and tenant activation [review S4-73] |
| Impact | List of posted documents whose result differs under the new version, with amounts by period and party |
| Decide | An accountant reviews; the platform proposes adjustment documents in the current open period, linked to the originals |
| Preserve | Reproduce as posted from pinned inputs. Show the amended result as a proposal until a linked adjustment commits [review S4-73] |
| Returns | Amendments are prepared through the route the law allows; nothing already filed is altered |

## Playbook 6: a change is deferred or withdrawn

| Step | Platform behaviour |
|---|---|
| Record | Append a supersession of the planned rule with the deferral notice as its source [review S4-73] |
| Enforcement | The check is set to off, or to inform where a soft note helps [decision SWEEP-CMP-25] |
| Data | Fields already captured stay; nothing is deleted |
| Tenants | Show withdrawn scope, prior rule restored where applicable, work already sent and affected drafts. Cancel pending activation by expected revision. Replaying the notice leaves a single exception per affected item [review S4-73] |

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

## Compound release rehearsal

[review S4-74] Load one reviewed bundle and advance the clock across these independent boundaries. Use the [shared command contract](/compliance/pack-architecture/#commands-and-jobs) and compare UI, API and MCP results. The adapter advertises capabilities per environment.

| Boundary | Expected result |
|---|---|
| November 2026 | GSTR-6 omits tables 7 and 11. Old snapshots still show them (`R-CMP-022`) |
| December 2026 | New RFD-01 mapping. Simulated silence can create a deemed status without a portal reference (`R-CMP-022`, `R-CMP-042`) |
| January 2027 | Preview recipient reporting before commencement. From commencement select RCMDOM or RCMIMP only on a covered case. If the adapter lacks INV-01 version 1.2, keep the book entry and raise a handoff task (`R-CMP-021`) |
| Timeout during cut-over | Query the original intent across adapters. Replay a late response twice after rollback. Expect one stored result and one purchase, with no duplicate submission |

Run a mid-month payroll split from the [payroll pack](/compliance/payroll-statutory/) and a retroactive deadline extension with a pending reminder. Assert one return and one revised duty respectively. Record any need for new software as a capability gap.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PLB-01 | Time-travel test harness that replays pack history with a controlled clock | P0 |
| PLB-02 | Playbooks 1 to 3 as permanent regression suites | P0 |
| PLB-03 | Tenant impact notice generated from the pack diff and the tenant's own data | P1 |
| PLB-04 | Early-warning alerts on derived facts approaching thresholds | P1 |
| PLB-05 | Retrospective impact report and proposed adjustments | P1 |
| PLB-06 | Dual-version connector operation during portal cut-overs | P1 |
