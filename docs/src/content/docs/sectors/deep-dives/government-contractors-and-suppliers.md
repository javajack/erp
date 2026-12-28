---
title: "Government contractors and suppliers: deep dive"
description: "Build the path from tender and acceptance to an explained bank receipt, matched withholding and release of each security."
sidebar:
  order: 9
---

Start with the [government pack](/sectors/government-contractors-and-suppliers/). Given one bank credit, show which bills it pays, which amounts still need evidence and what the owner can ask for today. Separate the buyer's payment clock, the tax clock and the release of security.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Existing foundation | Scope here |
|---|---|---|
| [core] | [Open items](/core/open-items/) OPN-01 to OPN-06, [tax](/core/tax-engine/) TAX-03 to TAX-05, J012 to J014, J055 and J166 | Match one receipt across bills and deductions. Track rights, deposits and tax evidence for construction and exporters too. |
| [module: trade] | [Orders and fulfilment](/modules/trade/) MOD-TRD-R-002, MOD-TRD-R-005 and MOD-TRD-R-013 | Bid, award revisions, delivery and acceptance for goods or services, also useful to wholesalers. |
| [module: assets and projects] | [Project billing](/modules/assets-and-projects/) MOD-AST-R-005 and MOD-AST-R-014, J019 to J022 | Measured work, cost and certification for works and private job contracts. |
| [module: inventory] | [Issues](/modules/inventory/) MOD-INV-R-002 | Optional stocked supplies and site consumption. |
| [module: payroll and HR] | [Payroll](/modules/payroll-and-hr/) J104 | Optional worker cost and remittance evidence by site. |
| [pack] | SEC-GVC-R-001, SEC-GVC-R-010, SEC-GVC-R-019 to SEC-GVC-R-035 and SEC-GVC-R-051 | Office fields, tender templates, running account (RA) format, advice labels and release calendar. |

Use the [module contract](/modules/module-contract/) MOD-CTR-R-002, MOD-CTR-R-003 and MOD-CTR-R-014 through MOD-CTR-R-023. Enable optional modules by entity. For each branch, business date and value stream choose one posting source. An outside system uses the [feed inbox](/core/external-subledgers/) EXT-01, EXT-06 and EXT-07. Other copies supply evidence only. Keep history readable when switching and reconcile opening controls by original item and date (OPN-09).

[Core posting rules](/core/posting-rule-catalogue/) are cited as J plus three digits with an optional variant suffix. All postings below run through [core], including events raised by a module. The left side of each equals sign in a journal is debit, the right credit. Amounts are rupees. Examples fix inputs for tests, including taxes, without prescribing rates.

Apply [F1 to F10](/product/flexibility-principle/) to every step and interface. **W** means warn, the default for any unmarked business check. **R** means ask for a reason, including any check protecting outsiders. **I** means inform. Show the consequence and let the user continue. Conflicts take the more permissive level with a warning. Record actor chain, time, versioned check, decision and reason with the effect until reviewed, then retain the disposition. Missing setup uses provisional terms, draft numbers or `unassigned_postings` with a task. A residual can stay open. Placing a journal difference outside bounded rounding in unassigned requires explicit choice and a reason.

Only balanced entries, immutable posted history, granted access including separation of duties, genuine outside answers and unique countable events are firm. Correct by linked reversal or adjustment. Keep evidence and request figures if arithmetic is undefined. A lookalike is a check, never proof of replay.

## 1. Who uses it

Pilot assumptions for a supplier with two offices and a small works division. A goods-only firm can omit projects.

| Role and device | Day | Month |
|---|---|---|
| Owner, phone, reads Marathi and amounts | Calls the office holding a certificate and checks guarantee exposure before bidding | Compares expected receipts with wages and tax, reviews security renewals |
| Tender clerk, shared laptop, Hindi and English, comfortable with spreadsheets | Records fee, earnest money deposit (EMD), award and buyer reference | Checks losing bids for refunds |
| Site supervisor, Android, limited English and intermittent signal | Speaks item reference, photographs measurement page and petty slip | Confirms cumulative quantities and site cash |
| Branch manager, tablet, bilingual | Verifies dispatch, consignee evidence and worker exceptions | Signs off disputed quantities and revised dates |
| Accountant, keyboard, English tax vocabulary | Issues invoice, splits advice, matches bank | Ties both taxes and all retained balances to statements |
| Outside CA, scoped desktop, English | Reviews flagged classifications when invited | Checks cut-off, contract estimates and filings with the authorised signatory |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

The [pain audit](/evidence/sector-pain-points/) suggested 13 problems here. These sources support narrower statements. Individual experiences and secondary accounts do not establish frequency. Gaps below are tests for the pilot.

| Evidence | Present handling and limit | Build response |
|---|---|---|
| A defence supplier reported a long guarantee and uncertainty after delivery [Reddit](https://www.reddit.com/r/StartUpIndia/comments/1s5t4pt/delivered_65_cr_defence_order_on_time_payment/) `D-GVC-001`. Maharashtra associations described payment distress [Indian Express, secondary](https://indianexpress.com/article/mumbai/maharashtra-small-contractors-loan-waiver-gst-exemption-pending-dues-fm-rbi-10709306/) `D-GVC-002`. | A GeM acceptance certificate (CRAC) anchors payment under the applicable terms `S-GVC-014`. Delivery alone cannot tell the clerk which party has the next action. The defence account does not establish a GeM delay. | [pack] Separate delivered without acceptance, accepted awaiting bill, billed unpaid and security due, each with contact and last evidence. |
| **One account, not validated.** A [government works question](https://www.caclubindia.com/forum/gst-on-retention-money-deducted-by-govt-work-586166.asp) asks which turnover to report after retention `D-GVC-003`. | Nixun lists deductions `D-GVC-006`. A net figure alone hides whether a holdback was already recognised. | [core] Trace invoice value, earlier retention, fresh deduction and taxable value separately. |
| **One account, not validated.** A [Tally user](https://www.caclubindia.com/forum/is-it-necessary-to-match-portal-gst-tds-credit-with-tally-548852.asp) explicitly mentions government work and portal credit before receipt `D-GVC-004`. | Comparing bank entries with portal totals misses the sequence. [GST manual](https://tutorial.gst.gov.in/userguide/inputtaxcredit/manual_tds_and_tcs_credit_received.htm) `D-GVC-005` separates acceptance and filing. | [core] Import either side first. Keep unmatched evidence and link once. Never infer bank cash from a certificate. |
| **One account, not validated.** One [Powerplay reviewer](https://play.google.com/store/apps/details?id=in.powerplay.android.fieldapp&hl=en_IN) struggled to get help while another praised it `D-GVC-009`. | Depending on a support response can delay resolving a record. Adjacent construction evidence only. | [core] Show a local export of the failing row, masked trace and repair instructions. |

No verified incidence for missing advice, repeated cess or unclaimed escalation. They remain exception tests. The forum arithmetic and replies are not accounting guidance.

## 3. Incumbents

Prices are advertised snapshots on 28 December 2026. Switching work and comparative gaps are estimates.

| Tool and price | Match | Test and migration cost |
|---|---|---|
| [Nixun](https://nixun.app/contractors), Core ₹499 monthly, Projects listed at ₹499 per active project `D-GVC-006` | RA deductions by type | Replay a partial release across two bills. Map prior quantities, award revisions and original security dates. Verify bundle terms separately. |
| [TallyPrime Silver](https://tallysolutions.com/business-guides/tallyprime-total-cost-of-ownership-india/), ₹22,500 plus GST perpetual with first year of TSS `D-GVC-007` | Single-user continuity and bill references | Test portal-first credit. Import original open items, tax years and outstanding advances, retain voucher crosswalk for the CA. |
| [Powerplay](https://www.capterra.in/software/1036292/powerplay), paid price unverified | A reviewer values recurring client reports `D-GVC-008` | Preserve approved site formats and migrate signed attachments. Compare a corrected progress report with its invoice. |

Run two shadow closes per the [sector priorities](/evidence/sector-priorities/). Compare unexplained rupees, time to locate a release document and balances by office. Export variances before choosing a cutover date. Leave the old source authoritative until that date.

## 4. End-to-end flows

### Daily, tender to award

1. [module: trade] Clerk creates the bid from notice and office, checks tender identity and exemption evidence W, I when the bidder pays despite apparent exemption (SEC-GVC-R-002 to SEC-GVC-R-005). Bid and declaration have no journal.
2. [core] Accountant records tender fee bill J035, fee 1,000 = payable 1,000, then J054 payable 1,000 = bank 1,000. On confirmed EMD payment use `J171.1` for outward security, deposit 50,000 = bank 50,000. J171 is for money received.
3. [module: trade] Manager marks won or lost from award. Version accepted quantities and dates, warn W if a late guarantee threatens payment. Lost bids keep a refund task. No journal.
4. [core] Owner records bank guarantee face 2,50,000 as exposure only. On funded margin use `J171.1`, restricted deposit 25,000 = bank 25,000. J070 commission 1,000 = bank 1,000 assuming no separate eligible tax. R on release to a different beneficiary, subject to bank rights.

### Daily, supply or measured service

1. [module: trade] Dispatcher issues challan against order. Manager attaches delivery and later CRAC with accepted quantities. W on missing evidence and partial acceptance. No second stock issue at acceptance. For GeM goods show later of online bill and CRAC plus ten days unless terms differ `S-GVC-015`. Keep unknown dates pending.
2. [module: inventory] For stocked goods record one cost movement, W on provisional valuation. At recognised dispatch J150 cost of sales 6,000 = stock 6,000.
3. [core] Accountant issues distinct goods invoice when recognition and billing coincide. J001 AR 11,800 = sales 10,000 + output tax 1,800. R to issue without a required invoice reference, show the validity consequence and keep registration pending. R to claim exemption despite counterparty, works or goods-share mismatch (SEC-GVC-R-016 to SEC-GVC-R-018). For monthly services instead use service log and J002 for the same split. Check invoice timing separately from acceptance W `S-GVC-042`.
4. [module: assets and projects] For works, supervisor records measurement reference and cumulative 125 units after 100 at 400. RA claim 25 × 400 = 10,000, no posting. R above ordered quantity. If only 20 units certified, carry five in dispute. Manager checks worker proof R and registrations W under SEC-GVC-R-029 and SEC-GVC-R-030.
5. [core] Accountant chooses earned amount from performance evidence, here 8,000. J019 contract asset 8,000 = revenue 8,000. On separate linked tax invoice J020 AR 9,240 + unconditional retention 200 = contract asset 8,000 + output 1,440. W if invoice already covers measured shares. For a still conditional 200 leave it in contract asset, reduce both J020 retention and asset release by 200 and post J021 retention 200 = contract asset 200 only when unconditional.

### Daily, site funds and mobilisation

1. [core] Cashier records bank-funded site float from withdrawal slip, W on missing custodian. J067 petty cash 5,000 = bank 5,000. Supervisor submits slip J068 supplies 700 = petty cash 700. W if receipt absent, task for evidence. Count expected 4,300 (SEC-GVC-R-052).
2. [core] Accountant issues mobilisation voucher. J012 bank 11,800 = advance 11,800. For this taxable service J013 advance 1,800 = output 1,800. On later separately invoiced work apply half, J014 advance 5,000 + output 900 = AR 5,900. W if recovery exceeds outstanding. Put excess in recoverable and flag. Save tax share by original line. Advice repeats this application as evidence only.

### Weekly, receipt bridge and deductions

1. [core] Accountant imports advice and bank lines. Match office, payment reference and invoice shares first. Rank remaining candidates by exact gross, net and date proximity. W on tied scores, R for similar unreferenced advice. For unidentified credit J170 bank 8,720 = unidentified 8,720. If already booked, substitute that clearing debit for bank below. For known customer use J055 on account and allocate later.
2. [core] Render previous RA gross 9,440 less 200 already retained, leaving 9,240 due. Compare expected and actual deductions side by side. W on variance. Formula per bill is open balance before settlement less newly evidenced allocations less assigned cash. Keep positive residual due, excess cash on account. No journal.
3. [core] Accountant approves one settlement for that 9,240. Combined J055 and J166 plus `J055.3` for other recoveries, bank 8,720 + income tax receivable 160 + GST withholding receivable 160 + cess expense 80 + royalty deposit 120 = AR 9,240. If already paid, carry disputed cess as recoverable instead (SEC-GVC-R-050). R on abandoning a dispute. No write-off from prediction. If a retention first arises on advice, debit the new unconditional right and credit the corresponding AR share. Never apply it against a previously split amount. For damages accepted separately use J007.1, damages 300 = AR 300, W on any tax relief without supporting note.
4. [core] On royalty clearance, match refund reference W, `J171.1`, bank 120 = royalty deposit 120. For delayed interest agreed and received gross 118, J169 bank 118 = income 100 + tax 18, with tax due on the date of receipt `S-LGS-063`. An unagreed working stays a memo.
5. [core] Accountant checks a qualifying micro or small supply, W on missing acceptance or overdue payment. Show acceptance plus 45 days as the outer agreed limit, or the appointed day after the 15-day interval without agreement. Re-evaluate from resolution for a timely written objection. Exclude trading-only benefit assumptions `S-GVC-048` `S-GVC-052` `S-GVC-058`. For a works contract use the contract's interest term by default and print any statutory working with the warning that courts differ `S-GVC-062` `S-GVC-063`. Use the dated rate times three with monthly rests `S-GVC-049`. For a whole illustrative month at 18% annual, 10,000 × 0.18 / 12 = 150 memo, next opening 10,150. Attach reminders for owner review, no journal.
6. [core] Owner compares financing evidence R for lender exposure. On approved transfer of a separate 10,000 receivable without recourse, `J055.4`, bank 9,900 + charge 100 = AR 10,000. For borrowing instead J078 bank 10,000 = loan 10,000, AR stays open. Never collect the assigned share twice.

### Monthly, certification, tax and close

1. [module: assets and projects] Manager confirms the index source, eligibility and weights W. For a clause with 50% adjustable on 20,000 and index 100 to 110, propose 20,000 × 0.5 × (110/100 − 1) = 1,000. Zero base leaves an unresolved working. No journal until accepted.
2. [core] Accountant bills approved increase J011 AR 1,180 = variation 1,000 + output 180. Separate rate change. For a downward commercial adjustment use J007 then J008 only for supported incremental tax relief, W near cut-off, R to reduce tax after cut-off (SEC-GVC-R-049).
3. [core] Accountant matches portal evidence by registration, deductor, document, tax type and amount. W on orphan, mismatch or rejection. Accepted but unfiled stays open. On matched filing and cash credit J166 GST cash 160 = GST withholding receivable 160. Match income tax statement by deductor and tax year, no second debit.
4. [core] CA checks separate outgoing retention and advance balances. For own capital works only use J179 capital creditors 500 = subcontract retention payable 500 on J084. For operating subcontract bills `J179.1`, AP 500 = subcontract retention payable 500 after J035. On due payment retention payable 500 = bank 500. R if delaying because buyer has not paid.
5. [core] Manager reviews release calendar and forecast. Sum outstanding collectible AR, unconditional retention, paid deposits, blocked margin, recoverable royalty and pending withholding once by controlling open item. Show GST already paid as a memo against each bill, allocated by actual tax settlements. Show conditional assets, guarantee face, GST cash, supplier debts and projected outflows separately. W on missing dates. No journal.

### Yearly and on final completion

1. [module: assets and projects] Manager links completion certificate to final RA, computes defect period end and release milestones. W when guarantee expires earlier. CA compares cumulative earned 90,000 with 80,000 recognised. J019 contract asset 10,000 = revenue 10,000. J020 releases that asset on billing. R on omitted expected loss, J022 loss 3,000 = provision 3,000 in a separate loss case.
2. [core] Accountant matches security statements. `J171.1` for deposit closure. Example bank 48,000 + authorised forfeiture loss 2,000 = bid deposit 50,000. R on forfeiture. Use J055.3 bank 200 = retention control 200 for collection of the RA holdback using its original open item. Close guarantee exposure separately on issuer evidence.
3. [core] CA reconciles controls and open exceptions, R on unassigned at close. Owner signs the close report. Continuous carry J163 creates no movement. If physical sweep selected, J159 income 90,000 = result 90,000, J160 result 70,000 = costs 70,000 and J161 result 20,000 = surplus 20,000.

## 5. Data model

[core] Field notation applies to every row. `id` is an opaque typed reference, `s` text, `n` integer, `q` decimal quantity or rate (six places), `m` currency amount (exact decimal, INR to paise), `d` business date, `t` offset timestamp and `b` boolean. A suffix `?` means optional. All other fields are required for a resolved record. An incomplete capture keeps raw values, a provisional reference where needed and an exception. Lists use stable child ids, never row positions.

[core] All operational records carry tenant:id, entity:id, id:id (together the primary key), branch:id, registration:id?, version:n, recorded_at:t, business_date:d, actor:id, origin:s, evidence:id? and state:s. References share tenant and entity. U means additional uniqueness within that scope. The permanent origin includes granted namespace, event and effect kind, independent of document version. Rows with no extra U use that identity. Extension rows share the host id and lifecycle. [pack] columns below are typed master extensions or document template slots on that host.

[core] D means [document lifecycle](/core/documents/) DOC-01 through DOC-07, with Proposed accepted into Draft or rejected, Draft through Submitted and Approved to Posted per policy, then linked cancellation or adjustment. Internal series and number are unique in their configured scope. M means provisional to active to retired with dated versions. L means append a link, undo by a compensating link. Substates below describe progress alongside D. Independent children can append together. Compare parent versions for edits and lock listed keys in stable order for shared quantities, money or status changes. Recompute under lock for every principal. Return a rebase diff on conflict. Reports derive from links at a named cutoff.

| Entity and field owner | Additional fields | Key, transitions and contention |
|---|---|---|
| [core] Party, registration and business | name:s, taxId:s?, location:id | M, version by id |
| [core] Office and business columns · [pack] layout | class:s?, TAN:s?, payingOffice:id?, drawingOfficer:s?, deductionOnly:b?, TReDS:b?, Udyam:s?, enterpriseClass:s?, workerRegistrations:s?, invoiceProfile:id? | M host, mask contact and registration fields |
| [module: trade] Bid | office:id, notice:s, lot:s, submitted:d?, offer:m, feeDoc:id?, exemptionProof:id? | D, prepared → sent → won or lost, lock bid for award link, notice similarity R |
| [module: trade] Order and OrderLine | bid:id?, buyer:id, agreement:s, revision:n, start:d, due:d?, value:m, taxable:m. Line order:id, lineKey:s, item:id, unit:id, qty:q, rate:q, taxCode:id? | D, agreed → part → complete → closed. U order root + revision + lineKey on lines, serialise amendments on root |
| [module: trade] Award terms · [pack] layout | channel:s, workSite:id?, project:id?, clauseRef:s?, DLPmonths:n?, retentionPct:q?, cap:m?, securityPct:q?, securityUntil:d?, advanceTerms:s?, indexClause:s?, damagesBasis:s?, cessBasis:s?, royaltyBasis:s?, payDays:n?, taxChangeDate:d? | Order version, preserve signed clauses as evidence |
| [module: trade] Acceptance | line:id, kind:s, qty:q, delivery:id?, externalRef:s?, accepted:d?, objected:d?, resolved:d?, onlineBill:d?, serviceFrom:d?, serviceTo:d? | D, pending → partial, disputed or accepted → resolved. U issuer event + line, lock delivery shares |
| [module: assets and projects] Measurement and RA | project:id, orderLine:id, book:s, page:s, cumulative:q, previous:id?, certified:q?, RA:id?, invoiceLine:id?, disputed:q? | D per measurement and RA header (order:id, through:d, serial:s). Measured → claimed → certified or disputed → linked. Lock line chain and U measurement share + billing effect |
| [module: assets and projects] Variation | orderLine:id, period:d, base:q, current:q, weight:q, eligible:m, indexSource:id, approval:id? | D, proposed → disputed or agreed → billed, lock line + period + clause revision |
| [core] Security | party:id, bid:id?, order:id?, purpose:s, form:s, issuer:id?, number:s?, face:m, margin:m?, expires:d?, condition:s, supersedes:id? | D, lodged → extended or invoked or released, partial via links. Lock instrument root and affected balances. Similar issuer and number R |
| [core] Right | parent:id, item:id?, side:s, kind:s, original:m, condition:s?, instalment:n, due:d?, completion:d?, claimYear:n?, advanceTax:m?, annualRate:q?, recoveryBasis:s?, beneficiary:id? | D schedule, conditional → due → part → settled or disputed. U originating share + kind + instalment number (n). Lock original open item. Separate payable and receivable sides |
| [core] Advice and Share | payer:id, ref:s?, gross:m, net:m, paymentId:s?, bankLine:id?. Share advice:id, target:id?, type:s, actual:m, expected:m?, earlierLink:id?, allocation:id? | D header, L shares. Imported → explained → allocated → reconciled. U payer + authoritative payment id when present. Lock bank line, advice and all targets |
| [core] TaxEvidence | deductor:id, taxKind:s, year:n, ref:s, amount:m, statement:id, rowKey:s, revision:n, item:id?, certificate:id?, filedRef:s?, cashLine:id?, rejection:s? | L, orphan → matched → accepted or rejected → filed → credited for GST. Income tax ends at matched. U issuer + statement row + revision, lock deduction and statement share |
| [core] FollowUp | subject:id, owner:id, trigger:s, due:d?, lastContact:t?, outcome:s?, next:d? | M task, open → waiting → resolved or reopened. U subject + trigger + milestone version. Compare task version |
| [core] Advice and release report columns · [pack] layout | clause:s?, deductionLabel:s, officeRef:s?, releaseProof:id?, workPeriod:d?, formulaVersion:s? | On D host. Derived residual, age and totals have no separate write path |

[core] Reuse invoice, payment, receipt, bank line, open item, expense, journal and evidence unchanged. Use typed document links for office, order, project, site and originating line. For partial cash pool allocations, apply named bill amounts first. Leave unallocated cash on account. An earlier holdback link consumes zero new settlement capacity. Compare actual deductions with remaining capacity inside the same commit. If short, return the revised partial/on-account preview.

~~~mermaid
erDiagram
  Party ||--o{ Bid : receives
  Bid o|--o{ Order : wins
  Order ||--|{ OrderLine : contains
  OrderLine ||--o{ Measurement : measures
  RA o|--o{ Measurement : claims
  OrderLine ||--o{ Variation : reprices
  OrderLine ||--o{ Acceptance : accepts
  Order o|--o{ Security : backs
  Security o|--o{ Right : schedules
  Invoice o|--o{ Right : splits
  Advice ||--|{ Share : explains
  Right o|--o{ Share : settles
  Right o|--o{ TaxEvidence : proves
  Right o|--o{ FollowUp : prompts
~~~

A right has one originating subject, which may also be an advance or deposit. The two parent edges above are alternatives.

[core] TaxEvidence uses typed variants of the same evidence service. Declaration and election records follow effective dates. Statement rows follow issuer revisions and link to an existing tax item when matched. Only the relevant variant fields apply. All module posts carry source document, version, line, dated facts, effect kind, stream and origin key. A module can request a posting, but only the engine writes it.

## 6. API and MCP

Use [one registry](/ai/principles/) AI-01 to AI-07, [REST](/ai/api-design/) API-01 to API-09 and [MCP](/ai/mcp-server/) MCP-01 to MCP-09. Each row tags both projections. Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. The tagged owner registers each one. Paths follow `/v1/entities/{entity}/`. Supply entity, branch, registration where relevant, pinned API version and business date. Tenant comes from the token. Use the fields of the named model rows as typed bodies, decimal strings with currency and masked evidence references. Agent rights intersect the delegator's rights. Apply field and row grants before filtering totals.

- [core] G means GET with `books.read`, `as_known_on` and cursor. No key, simulation or event. Return version, coverage, watermark and next cursor. Hidden or missing id gives 404. Invalid filters give 422.
- [core] D means POST draft with `books.draft`, P reversible POST with `books.post`, C proposal with `compliance.prepare`, F inbox POST with the named feed grant. Separate consent by class. Supply `source_key` and `Idempotency-Key` (MCP `idempotency_key`) for every write. K below names the stable intent to persist locally with a unique attempt token. Retry unchanged under the same client, actor chain, operation and key, even after timeout. Look up `operations/{operation}/result` first if uncertain. Same request returns its receipt after rights checks. Changed body gives 409 `KEY_REUSED`. A revised command takes a new key. An identical business effect cannot recur across keys, file sessions or channels. Changed origin payload gives `DUPLICATE_SOURCE_KEY` with correction link.
- [core] Every write accepts `dry_run:true`. Return the proposed row result without durable ids, plus checks, journal, tax trace, missing data, intended and actual dates, projected request, unknowns, approvals, bound `preview_id` and expiry. No reservations, consumed keys, calls or events. Save drafts with id and version. Commit reviewed effects with separate key and preview bound to inputs, grants, evidence, party, policy, accounts and versions. Recheck under lock. Stale digest gives 409 `STALE_PREVIEW` and fresh review. Failed `If-Match` gives 412 `VERSION_MISMATCH`. A locked date without special rights moves to the first open period with the intended date linked.
- [core] Both interfaces return structured ids, currency, totals, checks, exceptions and next action or problem code, field, fix hints, retryability and trace. Rights denial gives 403, invalid shape or missing reason 422, approval 202 with trusted link or 409 `APPROVAL_REQUIRED`, entity stop 409 `CHECK_STOP` with draft path. Long jobs return 202 with job id and scoped status. Poll unknown outcomes. Dispatch uses [architecture](/platform/architecture/) ARC-01 to ARC-07. Emit listed events only on commit via signed outbox, carrying event id, entity, object and version. Deduplicate delivery by subscription and event id. Fetch gaps before advancing projections.

| Layer and REST path | MCP tool | Purpose and input → output | Class and K | Specific failure or check · event |
|---|---|---|---|---|
| [core] `documents/{id}` | `find.get_document` | Inspect document and links by id → fields, evidence and version | G | Hidden evidence omitted · none |
| [core] `documents/{id}/allowed-actions` | `context.list_allowed_actions` | Plan next step by id → granted actions | G | Changed scope refreshes choices · none |
| [core] `documents/{id}:preview` | `draft.preview_posting` | Simulate id and intended action → preview above | D, preview nonce only | Invalid action 422 · none |
| [core] `documents/{id}:post` | `post.post_document` | Apply preview to id → journals, links, actual date | P, document and original effect | Stale preview · `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] `documents/{id}:cancel` | `post.reverse_document` | Correct id with reason, date and preview → reversal ids, reopened shares | P, correction id | Dependent settlement W, show unwind order · `document.reversed` if posted, `document.cancelled` if not |
| [core] `jobs/{id}` | `find.get_job` | Resume by job id → progress, row failures and receipt | G | Unknown job 404 · none |
| [module: trade] `quotations` | `draft.prepare_quotation` | Kind bid. Capture Bid → bid, refund tasks proposed | D, notice capture | Missing exemption proof W · `document.proposed` |
| [module: trade] `orders` | `draft.prepare_order` | Record award or revision with lines, optional bid, prior version → order and changed dues | D, award revision | Revision conflict 412 · `document.proposed` |
| [module: trade] `acceptances` | `draft.prepare_acceptance` | Link delivery, objection or service evidence → accepted shares and pay dates | D, certificate event | Ambiguous order W · `document.proposed` |
| [module: assets and projects] `measurements` | `draft.prepare_measurement` | Append cumulative reading and prior id → delta, exceptions | D, reading id | Stale baseline 412 · `document.proposed` |
| [module: assets and projects] `project-bills` | `draft.prepare_project_bill` | Kind running account. RA plus measurement ids, certification or Variation → claim and proposed earning split | D, claim revision | Excess R, missing index W · `document.proposed` |
| [core] `securities` | `draft.prepare_security` | Open, extend or invoke instrument from Security and prior id → revision, face and funded shares | D, instrument action | Similar number R · `document.proposed` |
| [core] `rights` | `draft.prepare_right` | Schedule deposit, recovery, finance transfer or release with Right and proof → balances and dates | D, instalment action | Excess W, beneficiary risk R · `document.proposed` |
| [core] `sales-invoices` | `draft.prepare_sales_invoice` | Supply lines, RA or acceptance links, earned and advance shares → invoice, tax and release preview | D, billing intent | Missing certificate W · `document.proposed` |
| [core] `receipts` | `draft.prepare_receipt` | Bank line, party if known, on-account amount or advance → receipt and tax shares | D, bank effect | Unknown payer W · `document.proposed` |
| [core] `advices` | `draft.prepare_advice` | Advice and Share list → bridge and unresolved items | D, payment advice | Similar advice R · `document.proposed` |
| [core] `settlements` | `post.settle_open_items` | Approved advice, bank or existing receipt id, shares, preview → links, remaining balances, journals | P, allocation batch | Changed capacity 409 stale preview · `allocation.recorded` or `allocation.reversed` |
| [core] `tax-comparisons` | `comply.reconcile_tax_statement` | Kind withholding. TaxEvidence rows and portal file digest → matching proposal, job and exceptions | C, statement revision | Missing filing W · `document.proposed` |
| [core] `follow-ups` | `draft.prepare_follow_up` | FollowUp plus evidence ids → review task and letter draft | D, milestone | No address W · `document.proposed` |
| [core] `reports/locked-funds` | `analyse.run_report` | [pack] report id locked_funds, office, order, through date → release calendar and amount components | G | Invalid range 422 · none |

[core] For reconciliation, post the reviewed proposal through `post.post_document`. An unmatched row saves evidence only. For a receipt already posted, settlement debits its clearing balance or consumes its open credit. No duplicate bank debit. A proposed payment goes to `payments` via `pay.prepare_payment` with `payments.prepare`, payee version, bill, amount and payment intent K. Same draft simulation, beneficiary drift 409, returns review link and emits `document.proposed`.

[core] The same D envelope covers `purchase-bills` via `draft.prepare_purchase_bill` (supplier, site, order, charge lines → payable, K bill capture, similar bill R, `document.proposed`) and `expense-claims` via `draft.prepare_expense_claim` (custodian, slip, site, amount → float balance, K slip origin, missing evidence W, `document.proposed`). [module: trade] `deliveries` via `draft.prepare_delivery` uses D with order lines, quantity and site → challan and remaining units, K dispatch origin, excess W, `document.proposed`.

[core] Use the standard document actions for every D proposal. Human drafts can be edited with `PATCH documents/{id}` using changed fields, If-Match and K edit intent, returning the new version and `document.updated`. An agent proposes a replacement through the original draft tool. Submit through `POST documents/{id}:submit` with version, preview and K submission intent under `books.draft` for a review handle and `approval.requested`. Approval uses `POST documents/{id}:approve` on the trusted page under the assigned approver grant with preview digest and K review decision. Return signed review id and `document.approved`. No MCP approval tool. These writes inherit dry run, stale version and scope errors above. If policy needs no review, offer direct posting. For an accepted proposal, preserve the origin through the reviewed copy.

[core] For every feed or file, retain provider, account, schema version, period, session id, row ids, digest and control totals. A corrected export supersedes named rows by linked deltas. A changed filename cannot issue another event. Keep parse failures as evidence with a repair task. Read job progress separately from external status.

## 7. Agents

Use [built-in agents](/ai/built-in-agents/) BIA-01 through BIA-05 with [agent controls](/ai/agent-model/) AGT-01 to AGT-10. L1 suggests on screen. L2 saves Proposed only, with source spans, confidence by field, rule trace, alternatives and preview. Treat all uploads as data, mask restricted fields and isolate extraction from money and master tools. Reviewers accept, reject or edit a copy. Changes invalidate approval. A named supervisor reviews overrides daily and can pause or lower autonomy. Keep approvals, signatures, bank changes, filing and money release on trusted human pages. Undo committed mistakes by linked correction and reopen affected items. Reconcile a completed external act with its issuer separately.

| Layer and trigger | Inputs and autonomy | Human decision and undo |
|---|---|---|
| [module: trade] Award uploaded | L2 extract office, schedule, taxes, clause pages and accepted bid | Clerk confirms inclusive price and conflicting clauses. Reject or version order and recalculate future alerts |
| [module: assets and projects] New book photograph | L2 compare prior cumulative and certification, draft RA | Engineer confirms units and disputes. Drop suggestion or enter negative measurement delta and linked note |
| [core] Bank or advice arrival | L2 rank invoices and identify earlier shares by advice and right ids | Accountant resolves ties and posts. Reverse settlement links before replacing splits, retain original cash |
| [core] Statement loaded | L2 pair certificate and claim year, surface unmatched evidence | CA confirms eligibility and signatory files. Unlink incorrect pairing and reverse any internal reclassification |
| [core] Release approaching or late | L1 read clauses, acceptance, objections and last call. Suggest missing proof and next recipient | Owner dismisses or opens a letter for human dispatch. Correct sent information by follow-up |
| [core] Month close | L2 assemble contract, work evidence, tax trail, interest working and unreleased balances | CA selects claims and validates supporting dates. Withdraw draft or issue superseding export |

## 8. Screens and UX

Use the [human experience](/ai/human-experience/) HUX-01 to HUX-03. Counts start on the selected record after data entry. Show saved locally, queued, synced and needs review with text and symbols. Keep encrypted scoped drafts and attachments across restarts. Sync masters before dependants with original keys, recheck rights and show conflicts side by side. Only reserved [core] numbers can be final offline. Otherwise print a provisional copy. Online approval uses a fresh preview.

| Layer and purpose | Contents and quickest path | Offline, language and daily exceptions |
|---|---|---|
| [module: trade] Clerk award desk | Office, notice, bid, securities, delivery and CRAC. Scan, select line, save in three taps | Queue scans. Hindi labels beside English references. Missing certificate, lost bid deposit |
| [module: assets and projects] Site book | Item photo, prior reading, spoken current quantity, delta, petty slips. Camera, confirm unit, save in three taps | Cache assigned lines. Marathi audio reads quantity back. Stale baseline, unsupported spend |
| [core] Owner phone report · [pack] template | Collectible now, withheld, security next due, tax paid memo. Tap amount then office for call sheet | Timestamped read-only cache, Marathi spoken rupees, separate lock and calendar icons. Due release and expired guarantee |
| [core] Accountant workbench | Bank, advice, invoice and tax evidence in aligned columns. Paste, Tab to unmatched, Alt+P preview, Enter to open review | Draft paste offline. English and Hindi glossary for the two taxes. Residual, repeated deduction, orphan statement |
| [module: trade] Manager inbox | Changed dates, objections, acceptance scans. Tap comparison then confirm in two taps | Queue comments, review online. Hindi read-back of dates. Disputed goods and missing worker evidence |
| [core] CA close | Filter office, year and registration, inspect journal and proof. Ctrl+K then close report, Enter to drill | Masked downloaded report only. Dual labels and text status. Unassigned, loss estimate, rejected credit |

## 9. Integrations

| Layer and boundary | Data | Failure path |
|---|---|---|
| [module: trade] GeM and departmental procurement | User exports award, delivery, CRAC, online bill and amendment | Preserve file and row ids. Manual capture on missing fields. Never infer acceptance |
| [module: assets and projects] Measurement portal | Book page, site, signed cumulative and certified quantities | Version corrected pages, isolate illegible rows and reconcile previous baseline |
| [core] GST portal, invoice registration and income tax statements | Outbound invoice facts, inbound authentic response, credit statement, certificate, Form 168 and tax year | Show pending or rejection with original payload. Query status on timeout before retry. Human signs |
| [core] Bank, guarantee issuer and TReDS | Reference, amount, margin, lien, expiry, transfer, recourse and discharge evidence | Compare opening plus movements with closing. Keep partial transfers separate. Unknown status goes to enquiry |
| [module: payroll and HR] Optional attendance reader | Device punch id, worker token, timestamp, site | Deduplicate punch, use signed muster on outage. Keep biometric templates off the finance system |
| [module: inventory] Optional weighbridge | Ticket, unit, gross and tare linked to dispatch | W on missing calibration or negative net. Retain manual quantity and photo |
| [core] Scanner and printer | Attachment checksum, order barcode, numbered invoice, RA or challan | Resume attachment by id. Reprint same number marked copy after jam |

[pack] Map columns and buyer print layouts only. No assumed direct GeM, bank or departmental API. Use reviewed files until connector access is demonstrated.

## 10. Configuration

Only additional knobs are listed. Use [configuration](/core/configuration-model/) CFG-01 through CFG-06 with effective dates, explain, impact preview and versioned rollback. Contract and transaction facts are inputs. [core] Entity admin sets each check independently to off, inform, warn, ask for a reason, ask for approval or stop. Defaults W, I and R appear above. None ships at stop. [core] Admin selects manual evidence until a feed is authorised, branch source by date, INR display, no offline number block and the agent ceilings above after explicit enablement (otherwise off). Users choose language, default branch language then English. [core] Dated India pack maintainers publish statutory tables. A tax lead selects applicable facts, reviews updates and records departures with consequences. No local rate constants.

| Layer and keys | Defaults | Change owner |
|---|---|---|
| [pack] buyerProfile, dueAnchor, payDays, calendar | Custom, signed terms, unset, calendar days. GeM goods suggests later bill and CRAC plus 10, services acceptance plus 10 `S-GVC-015` | Contract manager versions terms and working-day calendar |
| [pack] worksProfile, retentionBase, rate, cap, defectMonths, guaranteePct, recoveryStart, recoveryEnd, interest | Custom, unset until award. Optional CPWD template from [pack terms](/sectors/government-contractors-and-suppliers/#licences-registers-and-regulators) `S-GVC-018` `S-GVC-019` `S-GVC-025` `S-GVC-026` `S-GVC-027` | Contract manager confirms each clause and exception |
| [pack] guaranteeLead, releaseLead, overdueDays, adviceTolerance | 30 days, 7 days, 1 day, one minor unit for comparison only | Owner |
| [pack] deductionMap, indexBasis, damages, royalty, cess, documentLayout | SEC-GVC-R-020 labels, signed formula only, separate expense, recoverable, check prior payments, bilingual RA and office advice | Accountant maps roles, manager selects signed terms |
| [module: assets and projects] recognition, estimateLoss, warrantyProvision | Reviewed cumulative performance, propose full loss, provision off | Finance lead with CA review |
| [module: trade] acceptanceBasis, orderSeries | Per delivery line, branch and year | Branch admin |
| [core] matchPriority, residual, recourse, claimInterest | Exact references first, leave open, unknown pending evidence, memo only | Finance lead |
| [core] Dated values · [pack] mappings for MSE clock, withholding and GST profiles | Dated rules in SEC-GVC-R-022, SEC-GVC-R-023 and SEC-GVC-R-037 to SEC-GVC-R-039. Show agreed and statutory clocks independently | India pack maintainer, entity tax lead reviews eligibility |

[pack] The owner can choose English, Hindi or Marathi prompts in the pilot. [core] An admin enables audio read-back per device, off by default on shared counters. [pack] Finance lead selects forecast horizon, default 30 days. Include a scheduled amount on its expected release date only once, split overdue items from future inflow and show unscheduled balances separately. Subtract scheduled payroll, supplier and tax outflows from opening free bank plus scheduled inflows. Show forecast and actual separately. [core] Use the same dated interest basis as OPN-06. Split at rate changes and part-payments, compound at monthly rests and retain each interval in the evidence file.

## 11. Volumes and performance

Pilot sizing assumptions for 30 live awards, five sites and two offices. At 60 measurement or delivery rows and 20 vouchers per working day over 300 days, expect 24,000 records a year before links. At 30 photos per day averaging 400 KB allow 3.6 GB a year before replicas. Test a 500-line RA revision, 2,000 statement rows at close and five devices replaying 100 offline captures each.

Target p95 below 100 ms for local edits, 300 ms for ten-line preview or commit, one second for a cached calendar and two seconds for year drill. Sustain 1,000 import documents per minute alongside interactive writers under ARC-07. Capture slips, measurements and delivery proof through a two-day outage. Display unconfirmed obligations until sync.

## 12. Acceptance scenarios

| # | Input | Expected |
|---|---|---|
| 1 | Lost tender, EMD 50,000, refund 48,000 | 2,000 still open until refund or authorised forfeiture |
| 2 | Guarantee face 2,50,000, margin 25,000 | Funded assets 25,000, exposure separate |
| 3 | Extension moves completion past expiry | W and renewal task, retain prior expiry |
| 4 | Goods CRAC 3 June, bill 5 June, default terms | 15 June pay date. No date if certificate missing |
| 5 | Previous 100, measured 125, approved 120 at 400 | Claim 10,000, certified delta 8,000, disputed 2,000 |
| 6 | Agent and supervisor both extend baseline 100 | One new baseline, stale version diff for other |
| 7 | Agreed quantity 120, claim 125 | R, five deviation units visible after override |
| 8 | Worker remittance missing at submission | R names worker exposure, authorised override remains reviewable |
| 9 | Earn 8,000 then bill 9,440 with 200 unconditional | Revenue once, AR 9,240, retention 200 |
| 10 | Advice repeats that same 200 | Earlier link, zero additional retention |
| 11 | Bank 8,720 first, then weekly advice | Single bank debit, clearing zero, four new deductions total 520 |
| 12 | Same advice through MCP and file | Single settlement. Changed payload for same origin offers correction |
| 13 | Different notice with similar unreferenced net | R, distinct event may proceed |
| 14 | GST row 160 arrives first | Orphan evidence. No cash, invoice or receivable invented |
| 15 | Matched 160 accepted, then filed with credit, replayed | Receivable until confirmation, cash ledger increases once by 160 |
| 16 | Advance gross 11,800 and half applied | Net liability 5,000, prior output remaining 900 |
| 17 | Cess 80 paid already and withheld again | One expense, disputed asset 80 |
| 18 | Security payable 500, buyer owes 200 | Separate dues. No netting |
| 19 | Index zero or absent | Working unresolved, retain evidence without division |
| 20 | Filing request times out and CA grant expires | Pending issuer status, denied read after revocation |
| 21 | Cut-off earned 90,000 against 80,000 accrued, run twice | One 10,000 accrual, next J020 releases billed portion |
| 22 | Tax lead edits terms after approval | 409 stale preview, show changed effects before review |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Advice and security tasks | P0 | An earlier holdback cannot consume cash twice. Also serves private contractors and exporters. |
| [core] [Rights and finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) · J171.1, J179.1 and J055.3 | P0 | J171 faces the other way and J179 assumes J084. Construction and equipment hire need the same controls. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Withholding evidence | P0 | Avoid duplicate withholding for suppliers and professional services. |
| [module: trade] [Orders and acceptance](/modules/trade/#orders-and-acceptance) · Bid and award versions | P0 | Wholesale and institutional supplies need partial acceptance independent of invoice timing. |
| [module: assets and projects] [Measurement and resource allocation](/modules/assets-and-projects/#measurement-and-resource-allocation) · Running measurements | P0 | Private works and maintenance contracts also bill incremental quantities. |
| [core] [Rights and finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) · J055.4 outright assignment | P1 | Exporters also need to distinguish sale from secured borrowing. |

## 14. Not verified and open questions

- How often these problems occur, what migration costs, paid Powerplay quotes and willingness to switch have no local interviews or usable first-hand accounts behind them, and the app reviews found concern construction generally (needs user research).
- Signed tender exceptions, State royalty, cess and release clauses, objection clocks and the accounting for conditional rights, assignment and damages need a chartered accountant's review before rollout, along with the [pack's open points](/sectors/government-contractors-and-suppliers/#not-verified-and-open-questions) (needs adviser).
- Anonymised GeM, measurement, guarantee, advice, TReDS and portal samples, direct API rights, stable issuer references, device drivers and load limits still have to be obtained and tested (needs live access).
