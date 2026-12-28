---
title: "Manufacturing and job work: deep dive"
description: "Trace a challan from the gate through processing, returns, job cost, tax review and the closing stock reconciliation."
sidebar:
  order: 7
---

[pack] Start with a question the gate and the accountant can answer together. Of 100 kg sent out, how much is back, at another worker, converted, lost or still due? For the processor, how much belongs to each customer? Use the [sector pack](/sectors/manufacturing-and-job-work/) for classifications and forms. The same firm may play both roles on different orders.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer and existing contract | Responsibility and reuse |
|---|---|
| [core] [Documents](/core/documents/), [stock ledger](/modules/module-contract/), [open items](/core/open-items/) | Source identity, quantity and value entries, liability, tax, customer deductions and evidence. Reuse in wholesale and exports. |
| [module: inventory] [Custody and counts](/modules/inventory/) MOD-INV-R-005 | Owner, holder, lot, measured quantity and counts. Reuse for jewellery, warehouses and client steel on sites. |
| [module: manufacturing] [Orders and job work](/modules/manufacturing/) MOD-MFG-R-005, MOD-MFG-R-016 to MOD-MFG-R-020 | Work orders, job cards, outside processing, accrual and recovery, production.margin and jobwork.statement. Reuse for textiles, food and printing. |
| [module: trade] [Buying and selling](/modules/trade/) MOD-TRD-R-011 | Receipt match, shipment and bill lineage shared by distributors. |
| [module: payroll and HR] [Payroll](/modules/payroll-and-hr/) | Accepted pieces, time and actual wages for factory and site work. |
| [module: assets and projects] [Asset register](/modules/assets-and-projects/) MOD-AST-R-006 | Owned tools and custodian references, also for hired plant. |
| [pack] SEC-MFG-R-001 to SEC-MFG-R-052 | Printed challan, clock parameters, statutory mappings, account defaults, tolerances, cost sheet and lender format. No independent posting service. |

## 1. Who uses it

[pack] Pilot personas for a two-shift processor. Assume Hindi and Gujarati alongside English. Validate literacy and shift boundaries at installation.

| User and device | Daily work | Month-end work |
|---|---|---|
| Gate clerk and stores, shared scanner phone, reads labels and weights | Identify owner before unload, scan challan, weigh tubs, print acknowledgements | Count bins blind, photograph disputed lots |
| Line lead, rugged tablet, local terms for processes | Open job card, issue twice if needed, report good pieces, reject and scrap | Confirm unfinished operations and compare yields |
| Branch manager, tablet, bilingual | Assign workers, clear unidentified returns, confirm dispatches and late loads | Sign holder statements, review hours, capacity and loss |
| Accountant, keyboard desktop, ledger English | Match receipt to service bill, settle advice, review tax class | Tie WIP, payroll recovery, customer balances and stock statement |
| Owner, phone, prefers quantity and rupees | See goods away, urgent recalls and jobs losing margin | Reprice work from actual cost, review lender exclusions |
| Outside CA, scoped laptop, tax English | On exception inspect challan images and rule dates | Review outstanding quantities, ITC-04 working when due and disallowances |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

[pack] Evidence reviewed 28 December 2026. Forum accounts describe particular workflows. A manual establishes functionality. Neither establishes prevalence.

| Evidence | Current handling and observed limit | Product answer |
|---|---|---|
| **One account, not validated.** Textile worker rekeys mismatched stock, production and billing [IndiaBusiness](https://www.reddit.com/r/IndiaBusiness/comments/1r8rlo6/managing_too_many_software_and_excel_in_textile/) `D-MFG-001` | Separate programs plus Excel leave the worker comparing totals. No specific vendor defect established. | [core] One source per stream. [module: manufacturing] Drill from order to movement, invoice and unexplained difference. |
| Gold worker fears inflating closing stock [CAclubindia](https://www.caclubindia.com/forum/method-of-accounting-in-tally-prime-606155.asp) `D-MFG-002`. A butter processor asks the same valuation question [Frappe forum](https://discuss.frappe.io/t/handling-incoming-subcontracting/124507) `D-MFG-003`. | Legacy Tally shows outstanding quantities [TallyHelp](https://help.tallysolutions.com/article/Tally.ERP9/Job_Work/JI_Orders.htm) `D-MFG-007`. [ERPNext](https://docs.frappe.io/erpnext/subcontracting-inward) `D-MFG-006` supports inward processing but documents a mixed-stock FIFO risk without batch valuation. | [module: inventory] Partition owner before valuation, print both physical and owned balances. [module: manufacturing] Trace the conversion and separately bill the service. |
| **One account, not validated.** Filer cannot reconcile sent, returned and wasted units [CAclubindia](https://www.caclubindia.com/forum/query-related-to-itc-04-qty-send-and-received-back-from-job-worker-572202.asp) `D-MFG-004` | The [GST manual](https://tutorial.gst.gov.in/userguide/inputtaxcredit/Manual_itc04.htm) `D-MFG-005` distinguishes tables 5A, 5B and 5C and allows missing original details where one-to-one matching is impossible. Form fields alone do not establish lineage. | [module: manufacturing] Capture actual output, input equivalent and loss separately. [pack] Map same worker, other worker and direct supply separately, show inferred matches for review. |

[pack] No prevalence or loss estimate is inferred for theft, missed recalls, underquoting, supplier delays or bank statement errors. Keep contractual controls for these cases. Test them with local data.

## 3. Incumbents

| Tool and price observed | Match this | Switching work and pilot test |
|---|---|---|
| [TallyPrime](https://tallysolutions.com/business-guides/gst-compliance-cost-small-business/) `D-MFG-008` Silver ₹8,100 or Gold ₹24,300 for 12 months plus GST | In/out vouchers `15-040`, `15-233` and legacy pending quantities `D-MFG-007` | Re-map godowns, owner aliases, original challans and bill references. Rebuild one pending statement with old numbers. Verify current edition separately. |
| [ERPNext](https://frappe.io/erpnext/pricing) `D-MFG-009` free self-hosted software, New Frappe Cloud from ₹2,500/month | Inward orders and customer warehouse `D-MFG-006`. A [reviewer](https://www.capterra.in/software/164441/erpnext) `D-MFG-010` values customisation after learning the interface. | Preserve bill-of-material versions, custom fields, batches, open cards and partially consumed orders. Test a mixed bin before moving users. |
| Spreadsheet alongside both, marginal price unknown | Quick row correction `D-MFG-001` | Collect aliases and conversions, compare totals by owner, archive the original rather than silently importing formula results. |

[core] Start read-only with the last closed month. Match quantity by owner, value by account and open bills by reference. Import opening differences via J162 and stock through the module opening bridge J189 only for a distinct share. On rollback switch future ownership at an agreed watermark, reverse erroneous opening documents and retain audit.

## 4. End-to-end flows

### Operating contract

[core] Apply the [flexibility principle](/product/flexibility-principle/) on the server across every channel. **W** means warn, **R** means ask for a reason, **I** means inform, **A** means ask for approval. Unmarked business checks default to W, outside-party protection to R. Each is configurable through off, inform, warn, ask for a reason, ask for approval and stop. Only an entity sets stop. Take the more permissive level on conflict with a warning. Save actor chain, time, version, observation, consequence, choice and reason in the daily review queue until disposed with reviewer and date. Missing setup uses provisional masters, rates or numbers and Unassigned postings with a clearing task. Show likely portal rejection and retain the books.

[core] Five invariants remain firm. Balance every journal. Correct posted history by linked entries. Enforce rights, tenant boundaries and separation of duties. Take outside answers only from the issuer. Count each identifiable event once from computable figures. Hold unattended missing FX in Awaiting rate. Distinct similar bills prompt R. A stale request can be rebased. An excess without an identifiable share stays visible for allocation.

[core] Follow [module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-014 to MOD-CTR-R-023. One dated writer per entity, branch and value stream. With a module off, [external subledgers](/core/external-subledgers/) supply keyed values and detail references. Other copies are evidence. On cutover compare opening controls, open lines and feed watermark, R on a gap, show differences separately. Keep history readable after switching.

[core] Examples use rupees, perpetual stock unless stated, illustrative taxes and amounts. D means debit, C credit. A step without a financial effect says so. Use the [posting catalogue](/core/posting-rule-catalogue/) PRC-01 to PRC-04 and [tax engine](/core/tax-engine/) TAX-01 to TAX-05. Read all statutory inputs from the dated pack, preserve version and calculation trace.

[module: manufacturing] Enable inventory and trade for native job work. With trade off, keep the core challan and import processor movements from the selected source. In-house production can continue. With inventory off use core documents and dated valuation feeds.

### Daily purchase and dispatch as principal

1. [module: trade] Buyer raises order for 100 kg at ₹100, W on unknown unit or missing supplier class. No journal. Stores accepts receipt GR1, W on weight versus slip. J033 D raw 10,000 C unbilled 10,000.
2. [core] Accounts matches invoice B1 and applicable input tax 1,800, R on a similar bill. J034 D unbilled 10,000 and input 1,800 C supplier 11,800. Show acceptance date and due working under SEC-MFG-R-041 to SEC-MFG-R-045, W on lateness.
3. [module: manufacturing] Planner opens outward order O1, no journal. Stores prints challan C1 to worker A for the 100 kg, W on missing fields or e-way evidence. On confirmed dispatch J154 D stock at worker 10,000 C raw 10,000. No sale. Use original dispatch or evidenced direct receipt clock under SEC-MFG-R-003 to SEC-MFG-R-007.
4. [module: inventory] Stores endorses 30 kg to B, W on unlinked parent. Move 3,000 between holders with no journal for the same account, J184 D destination 3,000 C source 3,000 if accounts differ. A has 70 and B 30. The root date survives.

### Daily production and customer work

1. [module: manufacturing] Planner freezes quote and BOM revision on order P1. Operator logs two consumptions of 60 and 40 kg at ₹50. W on variance. For staged inputs J146.1 D floor material WIP 5,000 C raw 5,000. On consumption D order WIP 5,000 C floor material WIP 5,000 under MOD-MFG-R-005 (J204 after J146.1). Direct consumption skips staging and credits raw instead.
2. [module: manufacturing] Lead accepts 80 pieces at ₹10 applied labour and 4 machine hours at ₹100, W on overlapping time and piece evidence. J147 D WIP 800 C labour recovery 800. J148 D WIP 400 C overhead recovery 400. The payroll journal is separate.
3. [module: manufacturing] Lead records 80 good pieces weighing 94 kg, 4 kg scrap worth 200 and 2 kg normal loss. W on mass difference, R on above-norm loss or reclassification under MOD-MFG-R-019. J149 D finished 6,000 and scrap 200 C WIP 6,200. Cost per good piece 75 against quote cost 72, adverse 240. Close shows zero residual, I.
4. [module: inventory] On separate inward order I1 the processor scans principal X's 50 kg, R on changing owner. Return 48 kg and record 2 kg agreed loss with evidence. Quantity only for X’s input, zero journal under MOD-MFG-R-018. For our own conversion cost, J147 D order WIP 300 C labour recovery 300, J149 D processed stock 300 C order WIP 300, then J150 D cost of sales 300 C processed stock 300 on delivery. Keep X's tools on the custody register.
5. [core] Clerk invoices the service against I1, W on price factors or unclassified service. J002 D debtor 1,180 C fees 1,000 and output 180. J055 on evidenced settlement D bank 1,160 and tax credit 20 C debtor 1,180. No goods sale.

### Weekly returns, sale and settlement

1. [module: manufacturing] Against C1, A returns processed goods consuming 60 kg equivalent with bill for 600 plus 108. W on missing split or variance. J155 D processed 6,600 and input 108 C at worker 6,000 and supplier 708. A still has 10.
2. [module: manufacturing] B returns 20 kg equivalent before billing. W on unpriced operation. MOD-MFG-R-017 uses J209 with its own accrual, D processed 2,200 C at worker 2,000 and unbilled 200. B still has 10. The statement shows 20 kg and ₹2,000 out.
3. [module: trade] Accounts later receives B's bill for 220 plus 39.60. W on difference. J034 D unbilled 200, charge clearing 20 and input 39.60 C supplier 259.60. J187 D processed 20 C clearing 20, J186 propagates to affected issues. J054 on payment D supplier 259.60 C bank 259.60.
4. [module: trade] Sales ships P1 on invoice S1. W on lot or portal mismatch. J001 D debtor 9,440 C sales 8,000 and output 1,440. J150 D cost of sales 6,000 C finished 6,000. Scrap ticket at 250 plus 45, assuming no other applicable levies, posts J001 D debtor 295 C sales 250 and output 45, J150 D cost 200 C scrap 200. W on missing weighment or levy class, route applicable withholding and collection through J053 and J057 on their respective sides.
5. [core] Cashier matches S1 advice, W on unknown debit. J055 D bank 9,340 C debtor 9,340. Age 100 disputed. On accepted commercial rebate J007 D rebate 100 C debtor 100, review tax separately. For subsequent tax relief preview J008 for the incremental tax share. SEC-MFG-R-052.

### Monthly count, recovery and statutory review

1. [module: payroll and HR] Payroll officer posts actual gross 900 with no deductions in this fixture. W on duplicate time spans. J104 D wages 900 C wages payable 900. P1 already recovered 800. The difference of 100 remains in expense.
2. [core] Accounts records power bill 500 with no recoverable tax. J035 D factory expense 500 C supplier 500. Compare P1 absorption 400, W on idle capacity. Do not recover the residual 100 again. Compare fixed overhead with normal capacity `S-MFG-014`.
3. [module: inventory] Manager counts another bin with book 12 and actual 10 at ₹50. W on difference, R on manual control override. J185 D count loss 100 C stock 100. J049 if review confirms denied prior input of 18, D tax cost 18 C input 18. Tie worker stock, staged WIP and order WIP separately.
4. [core] Accountant draws lender statement from eligible stock 8,000 and debt 4,000 after exclusions, illustrative margins 25% and 50%. Drawing power 6,000 + 2,000 = 8,000. R on submission differences. No journal. Prepare ITC-04 when due under SEC-MFG-R-014, W on missing evidence, no journal.
5. [core] CA reviews the daily lapse list at close. For a separate expired balance valued at 1,000 and a confirmed 18% rate, use `J154.1` for example J8. Set tax review to A under SEC-MFG-R-009. On authorised acceptance D expense 180 C output 180, or debit worker receivable if recoverable. W on unsupported original date or missing interest calculation. For 12 reviewed interest under `J154.1`, D interest expense 12 C interest payable 12, no quantity movement. Link late inward and original tax event under SEC-MFG-R-009 and SEC-MFG-R-010.

### Monthly alternatives and exception work

1. [module: manufacturing] With periodic stock, accounts checks the physical valuation against each stock account, R on a control difference at lock under MOD-INV-R-008. Preserve order costs and quantities, expense inputs and conversion once, omit internal stock and recovery journals. If physical stock rose 900, J227 D stock 900 C inventory change 900. For a separate 100 increase in unfinished order cost use [J227.1](/core/posting-rule-catalogue/#periodic-unfinished-orders) D order WIP 100 C inventory change 100. Exclude staged quantities from that delta.
2. [core] Buyer captures a notified reverse-charge scrap purchase at 1,000, W on missing classification or self-invoice. J032 D scrap 1,000 C supplier 1,000. J041 D pending 180 C due 180, J042 D due 180 C GST cash 180 on payment, J043 D input 180 C pending 180 if eligible. If denied use J044 instead. A 100 sample from another lot uses J165 D promotion 100 C stock 100, W and J049 review of prior input under SEC-MFG-R-034.
3. [core] Export desk bills under an undertaking for 2,000, W on missing annual proof. J001 D foreign debtor 2,000 C sales 2,000 and J150 D cost 1,400 C stock 1,400. On unchanged exchange rate J055 D bank 2,000 C debtor 2,000. Keep shipping, realisation and incentive decisions separate per SEC-MFG-R-046 and SEC-MFG-R-047.
4. [core] Accountant reviews a late supplier bill, W on overdue balance. Keep interest in a memo until accepted. For 60 accepted under SEC-MFG-R-043, `J099.1` extending J099, D interest expense 60 C accrued interest 60. The payment clears the accrued share once. Store non-deductible tag and dates for the disclosure.

### Yearly valuation and carry-forward

1. [module: manufacturing] Accountant signs count and order roll-forward, W on unassigned costs. For an independent order with 1,000 accumulated, loss above norm of 100 and finished cost 900, J151 D abnormal loss 100 C WIP 100. J149 D finished 900 C WIP 900. Review eligible year-end corrections per MFG-5, W on stale basis and R on abnormal classification.
2. [core] CA reviews net realisable value (NRV) 840 on that lot. W on unsupported price. J152 D write-down 60 C allowance 60. A later recovery to 880 gives J153 D allowance 40 C recovery 40. Check cost-record applicability and supplier disclosures, no journal for the schedules.
3. [module: assets and projects] Manager confirms third-party tools, no depreciation on custody by default, R on owner mismatch. For an owned mould with approved annual depreciation 500, J089 D depreciation 500 C accumulated depreciation 500. [core] Accountant carries balances via J163 with no duplicate opening, W on untied controls.

## 5. Data model

[core] Field shorthand applies to every row including inherited keys. ID is an opaque typed identifier, ref is a same-scope foreign ID, d a business date, t an instant, q a decimal quantity with unit, m a decimal currency amount, r a decimal ratio, n an integer, b a boolean, s text, e the enumerated alternatives shown, [] a list. Fields are required unless marked ?. An absent required business value carries a missing-field marker and W with provisional reference or unallocated balance. Preserve the raw draft when a figure cannot be calculated. Never infer a zero measurement.

[core] Each stored record has (tenant ID, entity ID, id ID) as key, branch ref, registration ref?, version n, effective d, recorded t, actor ref and origin ID. Unique keys below are within tenant and entity. Use [master data](/core/master-data/) by reference, [documents](/core/documents/) DOC-01, DOC-04 to DOC-07 and [open items](/core/open-items/) OPN-01 to OPN-05. Extensions share the parent key and version. A line adds line ID unique in its document revision. An attachment is a DOC-07 ref. Pack rows are declarative fields or views, sharing parent transitions and locks. Reports use authorised snapshots and have no independent write state.

[core] **Doc** means Draft, optionally Proposed by intake then accepted to Draft or Rejected, optionally Submitted then Approved or returned, then Posted. Cancellation, amendment and adjustment append linked events. **Rev** means draft to active to superseded, unique parent plus revision with one selected head per effective interval. **Link** means applied then offset by a linked inverse. Derived statuses recompute on correction. Compare expected versions on all parents and changed aggregates, lock in ID order, recompute shares, commit document, subledger, balanced journal, audit and outbox together under the [posting engine](/core/posting-engine/). Different roots proceed independently. Concurrent changes to one version give one winner and a diff for the other, including agent writes.

| Layer and record | Fields added or selected | Identity, transitions and concurrency beyond common rules |
|---|---|---|
| [core] Item and party extensions · [pack] layout | itemClass e(raw/component/packing/consumable/WIP/finished/byproduct/scrap/tool/capital), hsn s?, baseUnit ref, altFactor r?, weight q?, levyClass ref?, serviceClass ref?, life n?. Party role e(principal/worker/both), process ref?, declaredPremises ref[]?, toolTerms s?, MSMEClass ref?, validFrom d | Rev per master and date. GSTIN, registration, acceptance and terms use shared masters or invoice snapshots |
| [core] Entity and centre extensions · [pack] layout | factoryLicence s?, undertaking ref?, year n?, costClass ref?, normalCapacity q?, fixedShare r?, basis e(hours/meter/ratio), rate m? | Rev per entity or centre, freeze on application |
| [module: manufacturing] BOM and order | BOM output ref, inputs and outputs [item ref, qty q, share r?, scrapNRV m?], loss r?, routing ref?. Order kind e(make/in/out), party ref?, BOM ref?, quote ref?, target q, process ref, fee m?, centre ref, due d? | BOM Rev by product and variant. Order Doc, derived planned → running → partial → complete → closed, stop or reopen by version. Lock order cost when closing |
| [module: manufacturing] Card and output | order ref, operation ref, operator ref, start t, end t?, accepted q?, rejected q?, payBasis e(time/piece), rate m?, payrollShare ref?, consumption ref[], outputs [lot ref, qty q, value m, kind e(good/scrap/joint/loss)] | Doc by operation occurrence. Ready → running ↔ paused → done. Unique applied labour share per occurrence and basis decision. Lock order and card |
| [module: inventory] Holding, count and scale ticket | owner ref, holder ref, location ref, item ref, lot ref?, quantity q, value m, movement ref, countAt t?, ticket ref?. Ticket device ref, session ID, sequence n, gross q, tare q, stable b, image ref? | Derived from stock lines by owner, holder, location, item and lot. Ticket unique device/session/sequence, captured → linked or superseded. Count Doc locks bucket and count cut-off, revalue via MOD-CTR-R-013 |
| [module: manufacturing] Challan root | order ref, principal ref, worker ref, direction e(in/out), item ref, lot ref?, sent q, dispatch d, direct b, received d?, declared m?, original ref?, extensionOrder ref?, extendedTo d? | Doc, unique dispatch line. Derived open → part → accounted, lapse flag independent. Lock root across workers. Date evidence correction makes a new revision |
| [core] Challan print and tax fields · [pack] layout | printedNo s?, signer ref?, class e(input/capital/excluded), place ref?, movementRef ref?, rateVersion ref?, due d?, basis e(dispatch/receipt/pending), table e(4/5A/5B/5C)?, deemedDoc ref? | Extension per root or movement line. Rebuild deadline from evidence. One active deemed allocation per affected share, offset on correction |
| [module: manufacturing] Movement and split | order ref, from ref, to ref, kind e(send/transfer/return/delivery/supply/loss/scrap), observed q, outputItem ref?, ticket ref?, proof ref?, splits [root ref?, inputEquivalent q, factor r?, quality e(evidenced/inferred/unmatched), parentSplit ref?] | Movement Doc, split Link by movement line and split ID. Lock roots and holder buckets together. Unique active application per movement share, undo restores the prior holder |
| [module: trade] Conversion receipt and match | movement ref, accepted q, orderRate m?, accrued m, supplierBillLine ref?, allocations [receiptLine ref, billLine ref, share m, difference m] | Doc and Link. Unique receipt per accepted movement share. Unbilled → part → matched. Lock receipt, invoice and affected valuation layers |
| [module: assets and projects] Tool placement | tag s, owner ref, asset ref?, holding ref, shots n?, confirmed d?, proof ref? | Unique owner and tag, placements by dated Link. In store ↔ away → returned or disposed. Compare location version on scan |
| [core] Advice dispute | receipt ref, invoiceLine ref, type e(reject/short/rate/other), disputed m, evidence ref?, resolutionDoc ref? | OPN-02 allocation reference, open → partly resolved → settled or reopened on offset. Lock balance and advice share |
| [core] Statement snapshot · [pack] layout | kind e(holder/lender/cost/ITC04), period d[], watermark ID, sources ref[], margins r[]?, exclusions ref[]?, submitted m?, confirmation ref? | DOC-07 on report revision, prepared → reviewed → confirmed or superseded. Compare source watermark before sending |

[module: manufacturing] Opening at holder + sends + transfers in − transfers out − settled input equivalents = remaining. Count each component once. For 60 kg consumed into 56 kg output, 3 kg scrap and 1 kg loss at equal mass, retire 60 in total. Scrap still at a worker opens its own holding. If conversion is unknown, record observed units in unmatched custody and leave the source balance visible as unresolved. Compute cost per good unit only with a positive denominator, otherwise show WIP and W. Keep statutory table selection by movement, independently of allocation confidence.

~~~mermaid
erDiagram
  PARTY ||--o{ ORDER_LINE : commissions
  BOM ||--o{ CARD : guides
  ORDER_LINE ||--o{ CARD : schedules
  ORDER_LINE ||--o{ CHALLAN : originates
  CHALLAN o|--o{ SPLIT : retires
  MOVEMENT ||--o{ SPLIT : allocates
  MOVEMENT ||--o{ HOLDING_LINE : changes
  TICKET o|--o{ MOVEMENT : weighs
  MOVEMENT ||--o{ RECEIPT : accepts
  RECEIPT ||--o{ MATCH_LINE : clears
  BILL_LINE ||--o{ MATCH_LINE : covers
  BILL_LINE ||--o{ DISPUTE : explains
  HOLDING_LINE ||--o{ PLACEMENT : locates
~~~

## 6. API and MCP

[core] These are registry bindings for both transports under [API-01 to API-09](/ai/api-design/) and [MCP-01 to MCP-09](/ai/mcp-server/). Prefix routes with `/v1/entities/{entity}/`. Tenant comes from OAuth. Include entity, branch, registration where applicable, API version and business date. MCP carries the same scope explicitly. Inputs named for a record take its typed fields above, references take IDs and versions, money uses decimal strings and currency. Output includes typed result, currency, period, checks, evidence links, next action and trace. Apply field grants and intersection of user, agent and client rights. No implicit current company.

[core] Every row uses one profile below. The layer at left owns **both** route and tool. Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. They describe the contract to implement. GET reads use `as_known_on` and cursor, no key, dry run identical, no event. Other paths are POST. For each write send `Idempotency-Key` (MCP `idempotency_key`) from the intent tuple in the last column plus attempt ID, reused unchanged on retry. Pin source namespace, origin, line and effect independently forever, including feed session. Require If-Match on transitions. `dry_run=true` returns preview_id, lines, projected balances, checks, external request and unknowns without reservation or effect. Commit with a separate key, recheck the approved digest and rights under lock. Saving a proposal emits only `document.proposed`. Posting emits `document.posted`, with `stock.moved` or `allocation.recorded` where they apply, in one commit. Reversing a posted document emits `document.reversed`. Withdrawing an unposted one emits `document.cancelled`. Signed delivery may repeat, deduplicate by event ID and check version gaps.

| Profile [core] | Permission and result | Errors, in addition to common errors |
|---|---|---|
| [core] Q read | books.read, scoped rows and snapshot watermark | 410 RESYNC_REQUIRED on expired cursor |
| [core] D draft | books.draft, editable Draft or evidence-backed Proposed ID and preview | 422 INPUT_INVALID for malformed typed input, preserve capture |
| [core] T working | compliance.prepare, dated Proposed working and source manifest | 422 INPUT_INVALID for unreadable manifest |
| [core] P reversible | books.post, committed effect IDs, actual and intended dates, new versions | 409 DUPLICATE_SOURCE_KEY for conflicting origin, 202 pending for review |

[core] Common failures are 403 SCOPE_DENIED or hidden 404, 412 VERSION_MISMATCH, 409 STALE_PREVIEW or KEY_REUSED, 422 REASON_REQUIRED and entity-selected 409 CHECK_STOP with draft route. Return problem details and fix hints as MCP error results. On timeout poll `GET operations/{operation}/result` with original key or retry the identical intent. A 202 job gives status_url, checkpoint and failed row IDs. Keep approval, signature, bank release and filing on trusted human pages. No MCP tools for these.

| Layer, profile, route and MCP tool | Purpose, input → result, specific check | Intent tuple, event |
|---|---|---|
| [module: manufacturing] D `boms` / `draft.prepare_bom` | BOM revision and proposed effective date → component and cost diff, W missing norm | product and revision intent, `document.proposed` |
| [core] D `resource-assignments` / `draft.prepare_assignment` | Tag, holder and confirmation → proposed custody change, R on owner conflict | placement event and tag, `document.proposed` |
| [core] D `payments` / `pay.prepare_payment` | Use payments.prepare instead of books.draft. Supplier, due shares and beneficiary version → payment proposal and trusted link, W overdue | payment intent, `document.proposed` |
| [module: manufacturing] D `jobwork-orders` / `draft.prepare_jobwork_order` | Open inward or outward order from order record → order and planned materials, W missing process | order origin, `document.proposed` |
| [module: manufacturing] D `jobwork-moves` / `draft.prepare_jobwork_move` | jobwork.move with movement and root fields → challan and holder delta, W unresolved conversion | ticket or movement origin and leg, `document.proposed` |
| [module: manufacturing] D `jobwork-receipts` / `draft.prepare_jobwork_receipt` | jobwork.receipt with movement, splits and fee, optional bill → proposed stock and accrual, W excess | return origin and share, `document.proposed` |
| [module: manufacturing] D `production-orders` / `draft.prepare_production_order` | production.order with order, BOM version and action create/stop/reopen/close → plan or residual, W unfinished | order intent and action, `document.proposed` |
| [module: manufacturing] D `production-issues`, `job-card-logs`, `production-receipts` / `draft.prepare_production_issue`, `draft.prepare_job_card_log`, `draft.prepare_production_receipt` | Bind production.issue, production.card.log or production.receive by kind and card/outputs → quantity and WIP deltas, R loss override | operation occurrence and leg, `document.proposed` |
| [module: inventory] D `stock/counts` / `draft.prepare_stock_count` | Count bucket and ticket → difference and affected later entries, W on stale cut-off | count session and bucket, `document.proposed` |
| [module: trade] D `bill-matches` / `draft.prepare_bill_match` | Kind goods receipt. Receipt and bill line shares → accrual, clearing and variance preview, W rate drift | match origin and pair, `document.proposed` |
| [core] D `purchase-bills` / `draft.prepare_purchase_bill` | Supplier, number, date, lines, proofs → tax and payable, R lookalike | bill origin, `document.proposed` |
| [core] D `sales-invoices` / `draft.prepare_sales_invoice` | Customer, order, movements, class, lines → service, goods or adjustment draft, W missing charge | sale origin and kind, `document.proposed` |
| [core] D `receipts` / `draft.prepare_receipt` | Advice, bank line, bill splits and dispute → applied and open amounts, W residual | settlement origin, `document.proposed` |
| [core] T `returns` / `comply.prepare_return` | Kind ITC04 or lapse working, period and root IDs → table rows or tax proposal, W unknown link | registration, period, kind and source snapshot, `document.proposed` |
| [core] P `documents/{id}:post` / `post.post_document` | Approved revision and preview → posting receipt, W provisional mapping | revision and post, `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] P `documents/{id}:cancel` / `post.reverse_document` | Revision, reason and dependent plan → linked inverse, R reported item | revision and cancel, `document.reversed` if posted, `document.cancelled` if not |
| [module: manufacturing] Q `jobwork-statements` / `analyse.run_report` | Owner, holder, cut-off, optional root → holder totals, ageing and proof gaps, W unmatched | none, none |
| [module: manufacturing] Q `production-orders/margin` / `analyse.run_report` | Order or lot and date → quote, actual bridge and cost per unit, W zero output | none, none |
| [core] Q `reports/{id}` / `analyse.run_report` | Reconciliation, tools, open disputes or lender template, period and filters → totals, rows and drill IDs, W stale snapshot | none, none |

[core] For example `draft.prepare_jobwork_receipt` for root C1 version 2, movement M7, A, equivalent 60 kg and gross bill INR 708.00 previews J155 and A remaining 10 kg. Accept the proposal to a draft and preview that revision again before post. The receipt and supplied bill share one effect. An independently uploaded copy resolves to the linked bill.

[core] Shared transitions below reuse DOC-01 and DOC-06. D tools emit `document.proposed` for Proposed, or `document.drafted` for human Draft. On acceptance use the fresh draft version. P checks the underlying action grant in addition to books.post. State changes are separate from any payment release or external submission. Scope the retry slot to tenant, entity, client, actor chain, operation and key. Check the saved result before stale versions on a retry, subject to current grants. Include operation, object version, origin and evidence digest in the request fingerprint. Never expire unresolved work.

| Layer, profile, route and MCP tool | Purpose, input → result and check | Intent tuple, event |
|---|---|---|
| [core] Q `documents/{id}/allowed-actions` / `context.list_allowed_actions` | Document ID → visible next actions and grants, hidden 404 | none, none |
| [core] Q `documents/{id}/explain` / `analyse.explain_journal` | Document ID and revision → rule versions, links and journal lines, I if provisional | none, none |
| [core] D `documents/{id}:preview` / `draft.preview_posting` | Revision, intended action and overrides → simulation only, STALE_PREVIEW on drift | revision, action and simulation ID, no business event |
| [core] Human review `documents/{id}:accept`, no MCP | Proposed revision and reviewer edits → new Draft under the reviewer's own draft grant. An agent cannot accept a proposal. 412 on competing review | proposal and decision, `document.drafted` |
| [core] D `documents/{id}:reject` / `draft.reject_proposal` | Proposed revision and review note → Rejected, 412 on concurrent acceptance | proposal and decision, `document.rejected` |
| [core] D `documents/{id}:submit` / `draft.submit_for_review` | Draft revision and preview → review handle, 202 while awaiting human approval | revision and submission, `approval.requested` |
| [core] Human review `documents/{id}:approve`, no MCP | Dedicated approval grant, revision and preview digest → signed decision, dry run checks effects only, 403 for maker conflict | revision, policy step and reviewer, `document.approved` |
| [core] Q `operations/{operation}/result` / `find.get_operation_result` | Original key header and actor chain → receipt or status link, hidden 404 is inconclusive | lookup only, no new key or event |

[core] Apply MCP-04 output schemas to each row. Document responses carry `id`, `state`, `version`, `checks[]`, `effect_ids[]` and optional `preview_id`. Reports carry `rows[]`, `watermark`, `coverage` and optional `next_cursor`. Pending work adds `job_id` and `status_url`. The original caller can poll `GET jobs/{id}` / `find.get_job` under the original operation grant and job visibility. Read only, no key, dry run identical, no event, hidden job 404. Polling never repeats the command.

## 7. Agents

[core] Use [agent levels](/ai/agent-model/) and [built-in Intake, Bank and Close](/ai/built-in-agents/) with AGT-04. L1 suggests on screen. L2 writes Proposed only with evidence coordinates, per-field confidence, reasoning, unknowns and preview. These jobs ship at most L2. A reviewer can reject or edit a copy. Treat photos, notes and spreadsheet cells only as data. The extractor has no write tools. Recheck delegation at execution. Below, undo after acceptance uses the authorised document operation, preserving proposals and receipts. Outside actions need a separate follow-up with the issuer.

| Job and authority | Trigger and input | Person and undo |
|---|---|---|
| [module: manufacturing] Gate intake L2 | New photo or return scan, challan, owner, ticket and open roots → draft splits | Stores confirms identity, weight and conversion. Reject or inverse move and reallocate |
| [core] Supplier intake L2 | Bill upload, order fee, accrual and prior shares → J034 proposal | Accounts confirms classification and partial match. Undo match, adjust bill and propagate cost difference |
| [module: manufacturing] Recall L2 | Daily clock scan, extensions and holder balances → reminder or deemed working | SEC-MFG-R-049 keeps this agent from posting, filing or sending. Tax lead reviews original date. Withdraw draft or issue linked tax correction and corrected notice |
| [module: manufacturing] Cost analyst L1 | Order completion, quote, tickets, payroll shares and recovery → variance explanation | Lead chooses recount or recost. Dismiss and recompute after correcting source |
| [core] Collections L2 | Advice with a short credit and open bills → disputed allocation | Accountant accepts cause, owner authorises write-off within grants. Undo allocation, reopen debt and link correcting note |
| [core] Close template L2 · [pack] template | Period due, holder proofs, return tables and lender filters → separate restricted workings | CA reviews tax, owner verifies lender differences. Supersede working, preserve submitted copy and correct separately |

## 8. Screens and UX

[core] Apply [HUX-06, HUX-08 and HUX-11](/ai/human-experience/) to all rows. English, Hindi and the branch pilot language ship with offline fonts. Keep originals beside transliteration, read digits back in Indian grouping, label icons and states in words, give screen reader names and independent print language. Show last sync, pending count and retry by origin. Cache only authorised data under a device grant. Encrypt the queue and attachments, preserve through upgrade and power loss, recheck grants on upload and quarantine revoked work for authorised recovery. A local slip is marked pending. Counts below start on the named screen with defaults and exclude number entry.

| Screen and purpose | Contents and shortest path | Offline, language and daily exceptions |
|---|---|---|
| [module: inventory] Gate phone, hand over goods | Owner badge, from/to, unit, tare, net, remaining, photo. Scan, tap Return, confirm weight, Save (3 taps) | Queue and print locally. Speak kg in Gujarati, distinct hand and factory icons. List unknown owner, unstable scale and repeated tickets |
| [module: manufacturing] Operator tablet, finish a card | Order, previous issues, good, waste, scrap, elapsed. Scan, tap Finish, enter counts, Save (2 taps) | Queue counts, show cached BOM. Picture buttons with Hindi verbs. List paused cards, unallocated loss, overlap |
| [core] Owner phone, decide recalls · [pack] template | Rupees away, overdue kg, adverse cost and disputed bills. Tap worker then statement (2 taps) | Dated summary cached, draft callback only. Read amounts aloud on request. List oldest roots, margin drops, lender differences |
| [module: manufacturing] Manager desk, reconcile holder | Opening, transfers, returns, proof and counted balance side by side. Search C1, Enter, F4 preview | Offline marked count sheet only. Bilingual holder print. List unmatched splits and stale confirmations |
| [core] Accountant and CA workbench, close | Three control totals, order bridge, evidence pane, fee match and ITC-04 tabs. Ctrl+K, type root, Enter, F4 | Cache scoped working for reading, online posting. English headings with local source names. List unbilled fees, lapsed lots, duplicate bills, stale tax and overrides |

## 9. Integrations

| Boundary | Exchange and recovery |
|---|---|
| [core] GST, e-invoice and e-way connectors | Send reviewed identifiers, series, HSN, quantities, values and movement fields. Reconcile status by request ID after timeout. Preserve rejection and born-in-books document. ITC-04 file export with line manifest, import actual acknowledgement only |
| [core] Bank, payment provider, buyer portal or marketplace | Statement ID, UTR, gross advice, deduction codes, order and payout IDs. Store original file. J170 for unidentified cash. Reconcile one bank leg, use J028 for a genuine marketplace split only. File fallback on outage |
| [module: trade] Supplier, export and customs interfaces | Invoice JSON or photo, purchase references, shipping bill, port and realisation advice. Route export detail to [exporters](/sectors/exporters-of-goods/). Unknown references stay in the intake queue |
| [module: inventory] Scale and scanner | Device session, sequence, unit, stable reading, tare, barcode. Preserve raw frame, W on unstable or implausible weight. Offer labelled manual reading with evidence and deduplicate replays |
| [core] Printer and evidence capture | Versioned A4 challan and thermal slip with document ID. Reprint marked copy from same number. Offline block exhaustion gives provisional ID and sync task |
| [module: payroll and HR] Time clock | Import employee mapping, punch ID and time, no biometric templates. W on missing pair. Manual roster remains available. Unmapped pulses await review |

## 10. Configuration

[core] This is the sector delta to [CFG-01 through CFG-10](/core/configuration-model/). Each name in a grouped row inherits that row's layer and editor. Use dated versions, nearest permitted scope, impact preview, audit and rollback by new version. Owner means a human with the relevant configuration grant. Tax lead means a delegated human with rule-pack rights. A CA needs that explicit delegation. Dated rates and calendars reference the linked pack tables and their successors. A missing mapping yields a provisional working and W.

| Parameters and layer | Default | Editor |
|---|---|---|
| [core] levels, exception owner, offline series, locale | W with R and I exceptions shown here, branch manager, provisional unless block assigned, English with Hindi and Gujarati options | Owner, user for display language |
| [core] agent levels, document approval, value source | Levels in section 7, existing approval matrix, enabled module else dated feed | Owner |
| [module: inventory] count cadence, weight tolerance, owner fallback | Monthly, zero variance W, unallocated custody pending evidence | Stores manager |
| [module: manufacturing] allocation, over-return tolerance, unbilled fee | Oldest eligible first within owner and item, zero W, order rate | Production manager |
| [module: manufacturing] loss, standard variance, late operation, overhead | BOM norm else normal per MOD-MFG-R-019, zero W, variance per MFG-1, workstation rates with normal capacity comparison per MFG-4 | Cost accountant |
| [pack] overhead basis, scrap value, precision, yield alert | Machine hours until centre override, NRV `S-MFG-016`, six unit decimals and paise with final output residue, deviation from BOM W | Cost accountant |
| [core] Dated values · [pack] mappings for gst.jobwork.return_limit, extension, clock_start, recall_days | Input 1 year, capital 3, evidenced extra up to 1 and 2 respectively, excluded tools unlimited, dispatch or direct receipt, 60 and 15 days `S-MFG-001` `S-MFG-002` `S-MFG-003` | Tax lead, manager for alerts |
| [core] Dated values · [pack] mappings for gst.itc04.turnover_threshold, period, due, challan series | Previous year PAN ₹5 crore, above half-yearly else annual, 25th following period, 16 characters per pack `01-193` `01-194` `01-068` | Tax lead |
| [core] Dated values · [pack] mappings for gst.rate, scrap seller, levy class, tcs.base, tds.base_excludes_gst | Dated class with residual 18% W `S-MFG-009`, registered worker else principal `S-MFG-005`, unclassified W, collection base includes GST by default with W because the point is unsettled `S-LIT-007`, deduction base excludes GST shown separately by default `S-LIT-004` | Tax lead |
| [core] Dated values · [pack] mappings for msme.max_credit_days, default_days, interest_multiple, class_limits | 45 written cap, 15 otherwise, 3 times dated bank rate with monthly rests, dated party class `S-MFG-020` `S-MFG-021` `S-MFG-023` | Tax lead |
| [pack] lender exclusions, margins, tool confirmation, cost threshold alert, export incentive | Empty and zero provisional W until lender terms, annual, within 10%, dated scheme only SEC-MFG-R-047 to SEC-MFG-R-051 | Owner for lender and tools, tax lead for statutory mapping |

[pack] Use the [pack GST tables](/sectors/manufacturing-and-job-work/#gst) for scrap classes, credit restrictions and movement tests. Tax lead controls the dated mapping. [core] Default item, party, series and account references to the installed chart overlay and master defaults. The controller may version mappings. Keep a missing mapping visible as an exception.

## 11. Volumes and performance

[core] These are proposed pilot loads and service objectives, not measured traffic. Apply [ARC-01 through ARC-07](/platform/architecture/) at the gateway through durable commit, excluding uploads and external delivery. At p95 target under 100 ms local input, 300 ms preview or post for ten lines, 1 s summary, 2 s year drill. Show watermark and offer read-your-writes. Exercise 100 writers for 30 minutes with 1,000 imported documents/min and 100 neighbouring tenants at one post/s each. Report p50/95/99, queue age, lock waits and errors, target at most 10% neighbour p95 regression.

[module: manufacturing] Two shifts, 20 stations, 300 operating days. Size for 200 gate documents and 600 cards or stock documents/day, 8 lines each, 240,000 documents and 1.92 million lines/year. At 1 KB/line allow 1.92 GB raw plus 100 photos/day at 300 KB or 9 GB/year before replicas and indexes. Burst 12 scans/s after truck arrival. Replay one offline shift of 400 documents per plant while another clerk counts the same lots. Gate receipt, issue, count, card, photo, lookup and provisional print work offline. Benchmark a 30-day holder statement for 10,000 roots at p95 under 2 s.

## 12. Acceptance scenarios

Use independent fixtures unless a row names a flow. Assert journal equality, origin count and exception visibility on every applicable result.

| Case | Input or race | Expected result |
|---|---|---|
| 01 [module: inventory] | Own 20 kg at ₹100, X sends 50 kg to same bin | Physical 70, owned 20 worth 2,000, X 50 at zero, no inward journal |
| 02 [module: manufacturing] | C1 100, A forwards 30, A returns 60 and B 20 | A 10 and B 10 with same clock, J154 once and worker balance 2,000 |
| 03 [module: manufacturing] | Two agents return 8 each against same version with 10 left | First leaves 2, second gets diff. Rebase can allocate 2 and keep 6 unmatched with W |
| 04 [core] | Same ticket via feed and app with different HTTP keys | One effect. Conflicting payload links correction. Same key altered gives KEY_REUSED |
| 05 [module: trade] | B accrues 200, bill 220 and tax 39.60 | Payable 259.60, accrual and clearing zero, cost rises 20 once |
| 06 [core] | Distinct bill IDs share supplier, year and number | R, second can post with reason and review record |
| 07 [pack] | Direct dispatch 1 April, receipt 4 April, transfer 9 April | Age from 4 April. Missing receipt gives provisional date warning, no invented proof |
| 08 [pack] | Tool at B for five years, input beyond deadline alongside | Tool confirmation due, lapse proposal for outstanding input only |
| 09 [core] | Approved lapse at 1,000 × 18%, later return | Output 180 once, physical unchanged until fresh inward, no automatic tax reversal |
| 10 [module: manufacturing] | 56 good, 3 scrap, 1 loss against 60 kg | 60 retired, separate scrap custody if retained, yield 56/60, no double loss |
| 11 [pack] | Other worker return with pooled roots, no exact evidence | 5B working, mark inferred, offer blank original details per `D-MFG-005` |
| 12 [module: manufacturing] | P1 actual cost 6,200, scrap 200, 80 pieces | Unit 75, adverse 240, WIP zero. Zero pieces instead leaves cost visible without division |
| 13 [module: manufacturing] | Fixed 1,000 normal 100, actual 60 then separate run at 125 | Absorb 600 and 1,000 respectively, idle 400 and zero |
| 14 [module: inventory] | Count 10 from 12, then receipt of 1 dated before count | Linked adjustment preserves counted 10, rerun adds no duplicate |
| 15 [core] | Buyer pays 9,340 of 9,440 with rejection advice | Disputed 100 remains open, J007 only on acceptance |
| 16 [core] | Service invoice preview, rate version changes before commit | STALE_PREVIEW, diff and fresh review, no journal until accepted |
| 17 [module: inventory] | Scanner loses power after printing, reconnects twice | Same origin and slip number, one ticket and stock effect |
| 18 [core] | Lender working 8,000, submitted 8,500 | R, keep both and difference 500 until reviewed |
| 19 [core] | Outside CA lacks branch B, asks for all holder photos | B excluded from counts and results, hidden ID 404 |
| 20 [core] | E-way request times out after post | Books retained, status unknown and ID absent until external response |
| 21 [module: manufacturing] | X inputs worth zero, processor applies 300 labour and delivers | J150 moves only own 300 into cost, customer material adds zero |
| 22 [module: manufacturing] | Periodic close, stock rise 900 and unfinished order cost rise 100 | J227 and J227.1 total 1,000. No internal recovery posted twice |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [module: manufacturing] [Custody and output shares](/modules/manufacturing/#custody-and-output-shares) · Pooled job work | P0 | Textile processors and jewellers need pooled returns without invented source evidence. |
| [module: inventory] [Physical evidence and counts](/modules/inventory/#physical-evidence-and-counts) · Offline weights | P0 | Commodity dealers and construction stores also replay offline weighments. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J154.1, J209, J146.1 and J099.1 | P0 | Goods sent on approval and job work need tax without fictitious stock movement. Receipt timing must remain auditable. |
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Conversion bill clearing | P0 | Outsourced food production and imported landed costs also cross bill dates. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Submitted certificate differences | P1 | Lender and contractor certificates require comparison after late entries. |
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Reasoned disputes | P1 | Wholesale and job shops both reconcile buyer debit notes. |

## 14. Not verified and open questions

- [pack] Loss examples that mix units, and dates for direct sends with missing evidence, are to be rechecked with a practising return filer (needs user research).
- [pack] The period and amount on which interest runs for a deemed supply are proposed to the accountant and approved by a person (needs adviser).
- [pack] The scrap collection base is not settled, so it includes GST by default and warns (unsettled law).
- [pack] Protection of supplies made before a small supplier registered is before a larger bench, so it only warns (unsettled law).
- [pack] A successor to the export incentive after 31 December 2026 was not found, so nothing accrues for a later let export order until one is loaded (needs live access).
- [pack] The credit changes approved by Parliament on 28 December 2026 stay pending until the gazette is loaded (needs live access).
- [pack] How often these problems occur, current Tally parity, hosting cost, lender format, device protocol, real load and shop-floor language were not tested (needs user research).

Settled on 28 December 2026: tax on a processing bill that shows GST separately is deducted on the value without GST (`S-LIT-004`), and the let export order date decides the incentive (`S-LGS-049`). The [pack caveats](/sectors/manufacturing-and-job-work/#not-verified-and-open-questions) also apply. No reliable review on Quora India or an app store established these specific pains.

[pack] Pilot with one mixed-owner bin, one onward transfer and one late conversion bill.
