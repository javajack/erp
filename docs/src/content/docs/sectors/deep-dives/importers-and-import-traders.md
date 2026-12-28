---
title: "Importers and traders of imported goods: deep dive"
description: "Build shipment costing, customs and broker reconciliation, foreign payment matching and import credit review for an Indian trader."
sidebar:
  order: 6
---

Start with one shipment sold in part before the last bill arrives. From any sale, show what a unit cost when billed, what it costs now, which document changed it and which credits and bank cases remain open. This extends the [import pack](/sectors/importers-and-import-traders/). Research cut-off 28 December 2026.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer and existing contract | Responsibility here |
|---|---|
| [core] [Documents](/core/documents/) DOC-04, [open items](/core/open-items/) OPN-02, TAX-04, PRC-04 | Evidence, foreign advances, bills, assessments, credit, bank advice and settlement. Extend external case matching for exporters too. |
| [module: trade] [Selling and buying](/modules/trade/) MOD-TRD-R-004, MOD-TRD-R-010 | Order, shipment links, receipt and landed cost. Reuse estimate replacement [review S2-19] for distributors too. Extend measured bases. |
| [module: inventory] [Inventory](/modules/inventory/) MOD-INV-R-015 | Transit, bonded and free locations, lot cost and adjustment chain. Manufacturers use the same chain. |
| [pack] SEC-IMP-R-001, SEC-IMP-R-015 to 018, SEC-IMP-R-027, SEC-IMP-R-056 | Bill of entry (BoE) and broker formats, account aliases, tariff references, tolerances, shipment and bank reports. |

## 1. Who uses it

Pilot personas and language choices are assumptions. The authorised dealer (AD) bank, broker and warehouse can send evidence without book access.

| Role and device | Reading needs | Day | Month |
|---|---|---|---|
| Owner, phone | Hindi or Gujarati totals, familiar trade abbreviations | Check replacement margin before quoting and authorise remittance | Review currency exposure and supplier limits |
| Accountant, desktop | English documents and bilingual ledger search | Link order, customs assessment, challan and broker bills | Restate payables, reconcile credit and bank cases |
| Gate clerk, shared Android scanner | Limited English, photo and spoken quantity in Hindi or Marathi | Scan carton, record seal, damage and received count | Count bonded and uncleared lots separately |
| Branch manager, tablet | Local labels, rupee variance with unit count | Resolve shortages and pick destinations | Sign transit and warehouse reconciliation |
| Outside chartered accountant (CA), laptop | English statutory fields and original evidence | Review referred withholding or tariff exceptions | Review credit movement, service tax treatment and closure file under client grant |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

These are reports of individual problems. The middle column identifies the remaining work in the described workflow. Absence from a product page leaves an open comparison.

| Evidence | Existing handling and gap | Answer |
|---|---|---|
| **One account, not validated.** Two broker invoices leave an importer unsure of ledgers [CAclubindia](https://www.caclubindia.com/forum/regarding-invoice-of-custom-duty-import-duty-amp-other-charges-602516.asp) `D-IMP-001` | Tally shows value allocation `D-IMP-010`. The clerk still has to distinguish duty already recorded from new services. | [core] Split by underlying obligation, show payee and payer separately and link the challan before proposing cost. |
| **One account, not validated.** A machine trader questions closing stock after expensing charges `D-IMP-002` | Cross-bill allocation exists `D-IMP-008`. An expense already posted needs a traceable correction. | [module: trade] Compare the prior expense and estimate with actual cost. [module: inventory] Show the sold share and the movement receiving each difference. |
| **One account, not validated.** A filer has paperwork but no entry in GSTR-2B `D-IMP-003` | [Portal search](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) can retrieve missing records `D-IMP-006`. It leaves book eligibility and prior claims to the preparer. | [core] Match by port, number, date and revision. Show paid, visible, eligible and claimed separately, including GSTIN corrections. |
| **One account, not validated.** A [courier importer](https://www.reddit.com/r/exportersindia/comments/1yj2nqo/kotak_bank_unable_to_close_import_remittance_due/) reports a USD 70 advance still open with the bank despite clearance `D-IMP-004` | A shipment tracker can show the payment `D-IMP-007`. Customs evidence alone cannot settle the bank case. | [core] Accept courier evidence, keep the bank status unknown or open, prepare an enquiry with airway bill and remittance. |

Do not infer how often firms misprice, miss scheme deadlines or lose money to demurrage. Treat those as scenarios. The bank anecdote gives no general courier exemption.

## 3. Incumbents

Advertised India prices at research cut-off. Budget migration in work units until pilot timing is available.

| Tool and price | Match | Competitive test and switching work |
|---|---|---|
| [TallyPrime](https://tallysolutions.com/business-guides/tallyprime-total-cost-of-ownership-india/) Silver rental ₹750/month `D-IMP-011` | Expense allocation by value `D-IMP-010`. General [reviews](https://www.capterra.in/software/127762/tally-erp-9) include praise for coverage and criticism of navigation `D-IMP-012` | Time the route from charge to sale. Map ledger names, bill references, currencies and godowns. Tie the last closed trial balance and live lots. |
| [Zoho Books](https://www.zoho.com/in/books/pricing/) Professional ₹1,799/month per organisation or ₹1,499 monthly billed annually `D-IMP-009` | Multi-currency and [cross-bill allocation](https://www.zoho.com/in/books/help/bills/functions.html) `D-IMP-008`. Confirm allocation entitlement by plan. | Demonstrate a closed-period correction. Migrate unused charge balances and bill links, then replay an amendment without duplicating expense. |
| [Opsetu Imports](https://opsetu.com/modules/imports) ₹4,999/month plus 18% GST `D-IMP-007` | Bank rates and late corrections already advertised | Compare downstream sold-unit evidence and customs amendments. Reconstruct each open shipment, rate lot and outstanding advance. |

[core] Start read-only. Tie supplier foreign units and rupees, open customs balances and inventory to the same as-of date. Import openings via `J162` and OPN-09. [module: inventory] Use `J189` with offset against opening difference instead of importing that stock twice. Route discrepancies to opening difference with R.

## 4. End-to-end flows

### Shared execution rules

[core] Apply [F1 to F10](/product/flexibility-principle/) on the server for every channel. In all steps and tables W means warn (including unspecified business differences), I inform, R ask for a reason, A ask for approval. Use R whenever someone else's money or interests need protection. Every business check also supports off and entity-selected stop. On conflicting checks use the more permissive result with a warning. Save actor chain, time, check snapshot, consequence, decision and reason on the daily list through review. Missing setup leaves a draft number, provisional master or rate, or named unassigned posting with a task. Show the impact on reports.

[core] Keep the five firm points throughout. Balance each journal. Correct posted history by linked entries. Enforce tenant, field and duty separation. Only the issuer can supply an outside answer. Count each calculable event once, using positive exchange rates. Preserve unpriced evidence for completion. Similar independent documents get R, distinct from a replay.

[core] Follow [the module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-007 through 010 and MOD-CTR-R-019. Examples use perpetual books and module stock. For periodic books omit ongoing stock journals and use `J227` at close. For an [external stock source](/core/external-subledgers/) send cost and quantity references out and accept values back through one authoritative feed per entity, branch, stream and date. At cutover freeze the source boundary, reconcile quantities and controls and take only the difference under `J190`. Keep competing submissions as evidence. No parallel stock effects.

[core] Amounts are illustrative rupees. D means debit and C credit. Each two-sided shorthand D account / C account followed by one figure uses that figure on both sides. Zero means no journal. Use the [catalogue](/core/posting-rule-catalogue/) PRC-04 and [tax engine](/core/tax-engine/) TAX-01 to TAX-05. Use actual dates where authorised, otherwise link intended dates to the first open period. Show revaluation dates and downstream effects before commit.

### Daily purchase, advance and title

1. [module: trade] Buyer creates PO for 100 units at USD 10 with supplier, contract, port, term and expected title date. W missing IEC, licence, label, EPR, contract or special advance restriction (SEC-IMP-R-002, SEC-IMP-R-026, SEC-IMP-R-048 to 050). PO zero.
2. [core] Accountant attaches pro forma and tax decision. W missing form or AD evidence, R omitted applicable withholding. Owner authorises. On bank confirmation for USD 200 at 80, `J038` D foreign advance / C bank 16,000. No assumed acknowledgement.
3. [core] Accountant confirms title from agreement and transport evidence, W date differs from suggestion. Goods advance stays at 80, remaining USD 800 at 82. `J032` D goods in transit / C supplier 81,600. `J039` D supplier / C advance 16,000. AP is 65,600. [module: trade] Mark invoice as stock source at transit location. Gate receipt is a transfer.

### Daily customs, broker and receipt

1. [core] Clerk fills BoE template, transport and tariff references. W late presentation and missing notification. Zero. [core] Accountant runs dated comparison SEC-IMP-R-003 to 014. Use separate customs rate, assessable value, duty bases and totals. W differences. Keep assessed amounts. Follow the [BoE rules](/sectors/importers-and-import-traders/#customs-duty) in the order AV, basic duty, surcharge on applicable heads, remedy duties and IGST. Store both computed and reported bases. Example AV 85,000, basic duty 8,500, surcharge 850, assessed IGST 16,983. `J173` D charge clearing 9,350 and pending IGST 16,983 / C customs clearing 26,333.
2. [core] Accountant matches confirmed direct payment, `J173` D customs clearing / C bank 26,333. W missing challan. For a prefunded customs balance (`J173.1`), at confirmed deposit post D customs deposit / C bank 30,000. On evidenced use D customs clearing / C deposit 26,333 instead of a second bank credit. Reconcile the 3,667 balance to the deposit statement. Alternative broker-funded payment uses `J173.1` for D customs clearing / C broker payable 26,333. The reimbursement line consumes that proof once. An additional fee of 1,000 plus tax 180 uses `J035` with charge clearing role, D clearing 1,000 and input 180 / C broker 1,180. R capitalising detention, W unsupported reimbursement.
3. [module: trade] Accountant allocates duty and fee to transit receipt, `J187` D transit / C charge clearing 10,350. Estimate freight 2,050, W missing quote. `J187.1` D charge clearing / C estimated charges 2,050 then `J187` D transit / C clearing 2,050. [module: inventory] Total 94,000, or 940 each.
4. [module: inventory] Gate clerk compares count with packing list. W shortage or missing port movement reference. Receipt 100 under `J184` D free stock / C transit 94,000. For bond route move to bonded stock first, apply only the released share on ex-bond BoE. W overdue bond and interest exposure. R missing custody proof. No second purchase.
5. [core] Sales clerk invoices 40 for 48,000 plus tax 8,640. W low provisional margin or missing reference. `J001` D buyer 56,640 / C sales 48,000 and output 8,640. [module: inventory] `J150` D cost of sales / C stock 37,600.

### Daily alternative routes

1. [module: trade] Instead of clearance, owner endorses title before clearance for 90,000. W missing chain or late date, show ordinary domestic tax comparison (SEC-IMP-R-035, SEC-IMP-R-036). [core] On supported high sea sale `J001` D buyer / C sales 90,000. [module: inventory] `J150` D cost of sales / C transit 81,600. Same branch for bonded sale at actual bonded cost. No seller clearance event.
2. [module: inventory] On an independent shortage of two units at 940, manager records survey. W damage, R disputed custody. `J151` D loss / C stock 1,880 and review prior credit under `J049`. [core] On evidenced recovery `J151.1` D insurance receivable / C loss recovery 1,200. Net loss 680 before any tax adjustment. Pending claim alone is zero.

### Weekly freight replacement and broker control

1. [core] Accountant matches actual freight bill 3,050 to estimate 2,050. W incomplete coverage. `J187.2` for matched estimate release with `J035` charge routing. D estimated charges 2,050 and clearing 1,000 / C forwarder 3,050. For partial invoices release only their covered share. A negative delta credits clearing.
2. [module: trade] Allocate delta once by receipt. `J187` D transit / C clearing 1,000. [module: inventory] `J186` D stock / C transit 1,000 then D cost of sales / C stock 400. Revised cost 950. Remaining 57,000 plus sold 38,000 equals 95,000. I changed margins. Apply the engine's actual layer replay for mixed issues.
3. [core] Accountant ties broker statement to challan, advances, original third-party bills and fees. W missing paper. [module: trade] Compare opening clearing plus new capitalised charges less applied allocations with unassigned charges by receipt [review S2-19]. R manual control journals. [core] If the broker only billed the fee, `J054` D broker / C bank 1,180. If the port bill was already booked separately, reassign its paid share D port AP / C broker AP using J173.1. No fresh input tax.

### Weekly foreign settlement and financing

1. [core] Owner reviews open USD and separate hedges, letter of credit expiry and contract due date. W overdue, different AD, missing permission for set-off or third-party payment. R overdue undelivered advance or capitalised bank fees. Accountant prepares remittance with chargeability decision, form evidence and allocation. Preparation zero (SEC-IMP-R-023 to 028, SEC-IMP-R-038 to 042).
2. [core] At confirmed rate 83, `J114` D supplier 65,600 and realised loss 800 / C bank 66,400. Match bank line `J077` zero. Link both transfers to BoE. A bank closure message changes case status only.
3. [core] Alternative direct bank finance at carrying amount, `J078.1` adapting `J078` D supplier / C borrowing 65,600. W terms differ. Bank fee `J070` D fees / C bank 250. Accrue `J079` D finance cost / C interest payable 300. On repayment `J080` D borrowing 65,600 and interest payable 300 / C bank 65,900. A cash margin deposit uses J171.1, D margin / C bank 5,000, reverse on release.

### Monthly credit, services and close

1. [core] Accountant joins BoE and revisions to IMS (Invoice Management System) and 2B by registration. W absence, mismatch or unavailable Pending action `D-IMP-005`. Wrong GSTIN stays in holding. On eligible release `J046` D input / C pending 16,983. Reassessment raising duty by 100 and IGST by 18 posts only 118 under `J173` then `J187` and `J186`. Keep original claim lineage through transfers (SEC-IMP-R-054).
2. [core] CA reviews a foreign service, W uncertain place, late self-invoice or missing registration response. `J040` D fees / C foreign AP 10,000. `J041` D pending / C reverse charge due 1,800. `J051` D GST cash / C bank 1,800. `J042` D due / C GST cash 1,800. On eligibility `J043` D input / C pending 1,800. Illustrative withholding `J053` D AP / C tax payable 1,000 then `J054` D AP / C bank 9,000. R omitted deduction. Filing preparation zero.
3. [core] Accountant imports AD statement. W unmatched bank cases and aged transit. CA compares clearing and deposit controls with evidence. Restate independent open USD 500 from 82 to 84, `J113` D unrealised loss / C supplier 1,000. At subsequent payment at 83, `J114` D supplier 42,000 / C bank 41,500 and gain 500. Review forward accounting manually, zero from exposure report.

### Yearly reconciliation

1. [core] CA runs obligation and licence register, W expiry or short fulfilment, A attempted sale of restricted inputs (SEC-IMP-R-046, SEC-IMP-R-047). Report of 60,000 obligation less 45,000 linked exports leaves 15,000 open, zero journal.
2. [module: inventory] Manager counts 60 units and documents recoverable value 55,000. W against cost 57,000. [core] Accountant posts `J152` D write-down / C allowance 2,000. R unresolved unassigned balances. Owner signs controls, continuous carry `J163` zero. [pack] Schedule annual IEC evidence review `S-IMP-001`.

## 5. Data model

[core] This is a delta to [masters](/core/master-data/), [documents](/core/documents/) DOC-01 to DOC-07 and [open items](/core/open-items/) OPN-01 to OPN-05. Each row tag owns all its fields. A pack row is a field definition or view on the named host. No separate store or lifecycle. References are scoped opaque IDs. Types are id, str (Unicode), date, time (instant), bool, int, qty (decimal with unit), pct (decimal percent), money (decimal with currency), rate (decimal with pair, date and source), enum (listed choices), and [] for lists. ? marks optional. Required fields apply to resolved data. A provisional reference or unresolved field plus task keeps incomplete work visible.

[core] All records inherit tenant:id, entity:id, id:id (composite primary key), version:int, branch:id, registration:id?, business_date:date, recorded_at:time, origin:id, evidence:id[], actor:id and previous:id?. A host extension uses its host id. Children include parent:id and line:int unique together within version. Unless narrowed below, unique origin plus effect kind per source namespace within entity. A document or child follows its host from Draft or Proposed through Submitted and Approved when applicable to Posted, then Cancelled by reversal or Amended by replacement. Reject proposals or edit a copy. Unattended work without a valid rate stays AwaitingRate for revalidation. Masters move from provisional to active to retired by version. Other states below are projections of linked facts. Reads may run together. Compare and swap on every affected version, lock listed parents and balances in stable id order, append links and effects atomically. A losing user or agent gets a diff and can rebase. Independent parents proceed concurrently.

| Layer and record | Fields | Identity, progression and concurrent work |
|---|---|---|
| [core] Entity, item, party and location fields · [pack] layout | Entity IEC:str?, updated:date?, deferredApproval:id?, defaultAD:id?. Item tariff:str?, origin:str?, notifications:id[], licence:id?, label:bool, EPR:str?, actualUser:bool. Party country:str?, related:bool, residency:id?, establishment:id?, purpose:str?, agencyEvidence:id?. Location bonded:bool | Per host version, snapshot on shipment. Concurrent master edits affect later previews only. |
| [module: trade] Shipment and ShipmentLine | supplier:id, orders:id[], mode:enum(sea,air,land,courier), term:str?, transport:id?, port:str?, country:str?, expected:date?, arrival:date?, entryInward:date?, title:date?, contractDue:date?, bank:id?. Line orderLine:id?, item:id, quantity:qty, price:money, invoiceLine:id?, titleRate:rate?, weight:qty?, volume:qty? | Unique capture origin, lock order allocations by line. Planned → shipped → partly received → received or title sold. Derive per quantity. Financial and bank status independent. |
| [core] Assessment and AssessmentLine | kind:enum(import,bond,release,amend), port:str, number:str, presented:date, reportedGSTIN:str?, revision:str, customsRate:rate?, rateDate:date, depositOrder:date?, parentEntry:id?. Line tariff:str, AV:money, dutyHeads:[code:str,amount:money,basis:money,rule:id?], IGST:money, creditState:enum(held,eligible,claimed,reversed), trace:id | Unique port + number + date + revision within entity, amendment anchored to original. Lock original, tax head and claim shares across registrations. Captured → assessed → part paid → paid by allocations. Amendments append deltas. |
| [module: trade] ShipmentShare | shipmentLine:id, targetLine:id, kind:enum(entry,receipt,bill,sale), quantity:qty, value:money | Unique source, target, role and tranche. Proposed → applied → reversed. Lock both ends. One shipment may span entries and vice versa. |
| [module: inventory] Movement extension | shipmentShare:id, owner:id, from:id?, to:id?, lot:id, condition:enum(transit,bond,free,damaged), deposit:id?, release:id? | Per movement line. Serialize by item, location, owner and lot through replay. Split releases retain deposit link. |
| [core] Outlay | payer:id, beneficiary:id, underlyingLine:id?, proof:id?, amount:money, kind:enum(duty,thirdParty,fee,deposit,recovery), statementLine:id?, applied:money | Unique underlying payment origin and share. Unmatched → partial → matched or disputed → resolved. Lock proof balance and both open items. A deposit is an asset until applied. |
| [module: trade] Charge and Allocation | sourceLine:id, estimateLine:id?, class:enum(duty,freight,insurance,fee,other), treatment:enum(stock,expense,hold), basis:enum(value,quantity,weight,volume,manual), total:money, covered:money. Allocation receiptLine:id, measure:qty, share:money, adjustedMovement:id? | One charge per source component, one allocation per charge and receipt line per revision. Estimated → partly replaced → final or adjusted. Lock estimate remainder, actual and receipt chain. |
| [core] TransferShare | transfer:id, bill:id?, advance:id?, assessment:id?, bank:id, foreign:money, book:money, appliedRate:rate, purpose:str?, taxDecision:enum(review,chargeable,exempt), reason:str?, reviewer:id?, forms:id[], permission:id? | Unique transfer and allocation line. Reserved → confirmed or failed → applied or refunded. Lock transfer and every covered advance, invoice and set-off. |
| [core] ExternalCase and Observation | kind:enum(bank,IMS,2B,claim), subject:id, shares:id[], nextReview:date?, assigned:id. Observation issuer:id, reference:str, revision:str, period:str?, amount:money?, observed:time, status:str, raw:id | Unique kind and subject per registration and issuer, observations unique by issuer, scope, reference and revision. Unknown → open → closed or reopened by issuer evidence. Serialize by case, retain late snapshots without regressing current status. |
| [core] Facility and instalments | bank:id, number:str, type:enum(LC,loan,forward), face:money, margin:money?, expiry:date, rate:rate?, coveredLines:id[], shipment:id?. Instalment due:date, principal:money, interest:money, advice:id? | Unique bank, type and contract number. Draft → active → renewed, expired or settled. Lock covered balances and instalment. No automatic forward journal. |
| [core] Scheme register on core document · [pack] layout | authorisation:str, kind:enum(AA,EPCG,other), saved:money, target:money, expiry:date, fulfilment:[exportLine:id,share:money], extension:id? | One register row per document version. Active → due → fulfilled or expired from dated links. Lock export shares during application. |

[module: trade] For each signed charge take absolute paise times each positive measure over their sum, floor shares, then assign remaining paise in stable receipt line order [review S2-19]. Restore sign. Show manual differences W and leave unapplied amounts in clearing. With no reliable denominator propose manual shares, retain clearing and a task. A replacement consumes the selected estimate share at its recorded allocation and redistributes actual shares. Post the difference per receipt even if the total change is zero.

```mermaid
erDiagram
  Shipment ||--|{ ShipmentLine : contains
  ShipmentLine ||--o{ ShipmentShare : splits
  AssessmentLine ||--o{ ShipmentShare : covers
  Assessment ||--|{ AssessmentLine : assesses
  Assessment ||--o{ Outlay : settled_by
  Assessment |o--o{ TransferShare : evidenced_by
  ShipmentShare ||--o{ Movement : locates
  Movement ||--o{ Allocation : receives
  Charge ||--o{ Allocation : spreads
  ExternalCase ||--o{ Observation : records
  Assessment ||--o{ ExternalCase : tracked
  Facility ||--o{ Instalment : schedules
```

[core] For an amendment key by original assessment line and revision. Compare cumulative accepted figures against the last accounted revision. A late older message remains evidence. A changed GSTIN moves only the affected share through held, reversal and eligible stages with a common credit id. The old and new registration views must reconcile to the latest evidenced entitlement, including unclaimed amounts. W on an unmatched revision, keep it in review until a calculable delta is available.

## 6. API and MCP

[core] Use the [registry](/ai/principles/), [API](/ai/api-design/) API-01 to API-09, [MCP](/ai/mcp-server/) MCP-02, MCP-04 and MCP-06 and [architecture](/platform/architecture/) ARC-01 to ARC-05. The row tag applies to both projections. Prefix paths with `/v1/entities/{entity}/`. Tenant comes from token. Pass explicit branch, registration where relevant, API-Version, business_date and decimal strings with currency. Each noun in parentheses is a typed input from the model. Each output includes scoped ids, versions, trace, checks and permitted next actions. Every path, tool and event name below comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. The configured report uses [core] GET reports/{report} and [core] analyse.run_report with the [pack] report name. Reuse host operations for the projections listed below.

[core] For each POST pass source_key and a persistent Idempotency-Key for the listed intent plus client command UUID. MCP maps source_key and idempotency_key directly. Bind actor chain, client, scope, operation and canonical request under API-03. Same request returns its receipt after access check. Different body gives 409 KEY_REUSED. On timeout look up `GET operations/{operation}/result` with the original key or retry unchanged. Preserve business identity across clients and key expiry. Independent feed sessions and individual source effects both have replay guards.

[core] For each write, dry_run true or :preview simulates the listed output and journal, tax trace, approvals, missing inputs, check consequences, dates and planned request. Return preview_id, versions and expiry. No saved proposal, sequence, reservation, event or outside call. Commit with a separate key, If-Match on edits and bound preview for reviewed effects. Recompute under locks. 412 VERSION_MISMATCH or 409 STALE_PREVIEW returns scoped differences for fresh review. GET uses books.read, as_known_on and cursor on lists. Result lookup instead requires the originating command grant and original key. No key, simulation or events for reads.

[core] In the tables D means books.draft, P books.post, C compliance.prepare, B payments.prepare, each plus operation and row grants. D, C and B save proposals only. A P effect requires separate consent. The authenticated user can combine draft and post for routine work under both grants. A proposal stays reversible by rejection until adopted. Errors per row supplement 403 SCOPE_DENIED, hidden 404, 422 INPUT_INVALID or REASON_REQUIRED and 202 review handle or OUTCOME_UNKNOWN. Use problem details with field and remedy. MCP returns structuredContent, or isError with safe problem text. Only publish signed versioned events after commit. Deduplicate by event id and fetch gaps. Bulk uses resumable jobs, 10,000 rows or 20 MiB per chunk, manifest hash and stable row origins. Poll via `GET jobs/{id}` / `find.get_job` with job read rights for checkpoint and row receipts. Expired cursor gives 410 RESYNC_REQUIRED.

| Layer, HTTP and tool | Purpose, input → saved result | Grant and key intent | Specific problem, event |
|---|---|---|---|
| [module: trade] POST orders / draft.prepare_order | Capture commitment (supplier, lines, delivery terms, dates) → PO and progress | D, buyer order origin | stale supplier, document.proposed / document.posted |
| [module: trade] POST loads / draft.prepare_load | Kind shipment. Link PO, transport and title (Shipment, lines, shares) → shipment id and missing papers | D, shipment origin | stale order, document.proposed / document.posted |
| [core] POST purchase-bills / draft.prepare_purchase_bill | Capture invoice (party, lines, rates, advance ids, evidence, tax facts) → bill and pending tax | D, bill origin | source conflict, document.proposed / document.posted |
| [core] POST purchase-bills / draft.prepare_purchase_bill | Kind bill of entry. Compute and compare (Assessment, lines, prior revision, shares) → duty differences and credit | D, entry revision | conflicting revision, document.proposed / document.posted |
| [core] POST advices / draft.prepare_advice | Kind outlay. Split broker or deposit statement (Outlay[], proof ids) → applications and residue | D, statement row | consumed proof, document.proposed / document.posted |
| [module: inventory] POST stock/movements / draft.prepare_stock_movement | Receive, release or record shortage (Movement, qty, evidence) → new lot positions | D, gate ticket and leg | stale lot, document.proposed / document.posted and stock.moved |
| [module: trade] POST landed-costs / draft.prepare_landed_cost | Allocate or replace (Charge, allocations, prior versions) → unit costs, clearing and sold deltas | D, charge revision | stale estimate, document.proposed / document.posted and stock.moved |
| [core] POST settlements / post.settle_open_items | Apply (TransferShare[], preview_id, bank evidence) → matched items and FX lines | P, transfer tranche | consumed share, allocation.recorded or allocation.reversed |
| [core] POST securities / draft.prepare_security | Kind facility or cover. Schedule LC, loan or cover (Facility, instalments) → dated exposures | D, facility amendment | stale cover, document.proposed / document.posted |
| [core] POST evidence-links / draft.link_evidence | Compare statements (kind, observations, subjects, evidence) → links, missing entries and differences | D plus C for tax, manifest and row | source conflict, document.proposed / document.posted |
| [core] POST journals / draft.prepare_journal | Propose identified adjustment (rule, cause, shares, date, evidence) → balanced lines | D, adjustment cause | unbalanced simulation, document.proposed / document.posted |
| [core] POST sales-invoices / draft.prepare_sales_invoice | Record title sale (buyer, lines, clearance date, chain) → invoice and tax trace | D, sale origin | stale ownership, document.proposed / document.posted |
| [core] GET reports/shipment-margin / analyse.run_report | Read configured view (shipment, date, lot?, currency?) → old and new costs, open papers and bank status | read | expired cursor, none |
| [core] POST documents/{id}:preview / draft.preview_posting | Simulate any saved proposal (id, version) → bound preview | D, preview attempt, simulation only | stale version, none |
| [core] POST documents/{id}:post / post.post_document | Commit approved proposal (id, preview_id) → document, stock and journal ids if applicable | P plus host grant, document version | stale preview, document.posted, with stock.moved or allocation.recorded where they apply |
| [core] POST documents/{id}:cancel / post.reverse_document | Correct (original, reason, date, preview_id) → compensating links and ids | P plus reverse right, correction id | stale balances, document.reversed if posted, document.cancelled if not |
| [core] GET documents/{id} / find.get_document | Inspect (id, expand links, explain, allowed-actions) → lineage, checks, evidence | read | hidden 404, none |
| [core] POST payments / pay.prepare_payment | Propose instruction (payee version, account ref, allocations, money) → review link | B, instruction id | changed payee, document.proposed |
| [core] POST returns / comply.prepare_return | Assemble (kind, period, evidence ids) → working and review link | C, period revision | stale register, document.proposed |

[core] In the table `document.proposed` occurs on save. The event after a slash occurs when `post.post_document` posts the document. The first-party approval surface uses `POST documents/{id}:approve` (review grant, signer and preview digest, decision intent, approval receipt, stale preview, document.approved). No MCP approval tool. Use existing human release, filing and dispatch operations with separate grants. No MCP release or filing. A consumed origin with different facts returns 409 DUPLICATE_SOURCE_KEY and the permitted correction path. Business discrepancies stay in checks. For each saved exception return its id, rule version, observed and expected values, consequence and remediation. If a proposal is edited, create a new version and re-preview.

[module: trade] Orders and landed costs are the `order` and `landed_cost` operations. [module: inventory] Gate movements are the `stock.movement` operation. [core] Match an existing payment via `POST bank-lines/{id}:match` / `post.match_bank_line` (P, bank event key, preview_id, expected version, payment ids → reconciliation id, stale payment, bank_line.matched).

[module: trade] Example for `draft.prepare_landed_cost` with host scope and API version supplied as above. The observed charge amount is authoritative for this simulation. The preview returns expense, asset and clearing deltas before save.

```json
{
  "entity": "ent_7", "branch": "br_1", "registration": "reg_1",
  "business_date": "2026-12-28", "source_key": "freight_72_line_1",
  "idempotency_key": "preview_72_1", "dry_run": true,
  "sourceLine": "line_72", "estimateLine": "line_14", "class": "freight",
  "treatment": "stock", "basis": "value",
  "total": {"amount":"3050.00","currency":"INR"},
  "covered": {"amount":"2050.00","currency":"INR"},
  "receiptLines": [{"id":"rcpt_6","version":3}]
}
```

[module: trade] Resolve measures from receipt versions and calculate allocations server-side. Return net added cost ₹1,000, cost of sales +₹400, closing stock +₹600, estimate release ₹2,050 and clearing residual zero. Bind the linked bill and adjustment as one effect set. If the full bill was already in clearing, reverse the matched provision against clearing only.

## 7. Agents

[core] Use [agent supervision](/ai/agent-model/) AGT-01 to AGT-10 and the [built-in queue](/ai/built-in-agents/). Level 1 suggests, level 2 proposes with evidence region, confidence by field, alternatives and preview. These are defaults per job. Recheck intersection of grants, supervisor, pause and limits at each operation. Treat all attachments as data. Isolate readers from master changes and payment operations. Missing evidence or failed checks route to people. A named human signs filings and releases payments, even after policy changes. Record model, run and evidence. Reconcile anything already sent before correction.

| Layer and trigger | Inputs and default | Human decision and undo |
|---|---|---|
| [core] Paper arrives | Level 2 read invoice, BoE and challan regions, suggest tariff lines and duplicate links | Accountant checks uncertain digits and agency. Reject proposal or reverse misapplied proof and attach correct source. |
| [module: trade] Final freight received | Level 2 compare estimate, actual line, measures and movement history | Accountant confirms coverage and margin. Cancel allocation and replay linked negative adjustment before replacement. |
| [core] Statement arrives | Level 2 join AD references, transfers and BoE including courier evidence | Treasury confirms ambiguous splits and any enquiry. Undo internal links, reopen review and preserve bank responses. |
| [core] Month end | Level 2 assemble IMS, 2B, claim history, forms and RCM evidence | CA confirms reversals and applicability. Withdraw draft or prepare amendment and linked journal after filing. |
| [core] Morning watch template · [pack] template | Level 1 use contract dates, scheme targets, unanswered claim and facility maturity | Owner selects follow-up. Dismiss, correct date by version or issue a correction to a sent enquiry. |

## 8. Screens and UX

[core] Follow [human experience](/ai/human-experience/) and [offline scope](/platform/multi-tenancy-and-scale/#offline-and-poor-connectivity) MTS-04. Use encrypted per-user cache with signed device lease, reserved number blocks then draft numbers. Print pending references plainly. Sync in dependency order with original keys, recheck rights and show pending, failed and corrected rows. Preserve revoked-device work for authorised recovery. Show last sync on reads. Taps assume the role home, a known party and defaults. Use text plus icons, Indian grouping and optional read-back. Never rely on colour alone.

| Layer and screen | Purpose and fastest path | Offline and language | Daily exceptions |
|---|---|---|---|
| [module: inventory] Gate receipt | Scan shipment, carton and seal, tap count then Save. Damage camera beside count. | Queue scans, photos and local receipt. Marathi spoken count and carton icons. | Duplicate ticket, short, damaged, missing movement reference |
| [module: trade] Branch arrivals | Pick transit, bond or free column, select lot, tap move and confirm | Cache expected dates, queue draft. Hindi location labels and lock icon for bond. | Overdue, partial, unknown owner |
| [core] Owner phone margin report · [pack] template | Tap shipment then item for before and after margin, unpaid currency and covered amount | Cached dated figures, online approval link. Gujarati audio totals and arrow with amount. | Below target, unmapped advance, expiring cover |
| [core] Accountant evidence and bank desk | Search BoE, Tab between scan, computed heads, paid proof, bank and IMS, P preview, Enter confirm under grant | Draft splits offline, refresh before commitment. Bilingual aliases beside original codes. | Wrong GSTIN, repeated fee, pending credit, unmatched advice |
| [module: trade] Cost worksheet | Select estimate, paste actual, V for value, P preview to see sold and held split, Enter confirm | Cache draft only. Hindi unit and basis captions with per-item example. | Zero measure, clearing residue, earlier period affected |
| [core] CA close | Filter registration, select discrepancy, E evidence, P preview working | Dated authorised extracts only offline. English form fields with Hindi explanations. | Missing bank answer, RCM, reversal, restriction and form evidence |

## 9. Integrations

[core] Prefer signed responses or authorised file exchange with original hash, issuer, revision and row id. The following are interface requirements. Direct access is unconfirmed. A timeout keeps status unknown. Query by original reference before retry. Preserve raw rejects, W with consequence and allow correction. Connector workers hold credentials.

| Layer and boundary | Exchange and recovery |
|---|---|
| [core] Customs, ICEGATE and broker | Import entry heads, revisions, release and cash ledger lines. Match payment proof separately. On parser failure retain PDF and route to dual view. Search missing BoE `D-IMP-006`. |
| [core] GST, invoice and movement portals | Import IMS actions and 2B snapshots. Prepare 3B, self-invoice and movement payload with port and BoE. Keep rejection separate from posting. Show latest value amendment and previous registration reversal `D-IMP-005`. |
| [pack] DGFT, standards, EPR and tax portal formats | Map certificate, notification, validity, Form 145 and 146 evidence to document fields. Expired copy gives W. Manual verified upload remains available. |
| [core] AD, payment partner and insurer | Send approved instructions only. Import debit, charges, SWIFT reference, closure statement, claim decision and receipts. Keep settlement, customs deposit and bank closure independent. Match unknown debit to suspense with review. |
| [module: trade] Marketplace or warehouse | Import sale, return and lot references. Send changed cost references to external stock owner. Replay by line and session, isolate orphan references. Marketplace net cash uses core settlement. |
| [module: inventory] Devices | Read scanner id and calibrated scale weight plus unit and tare. W stale reading, offer signed manual weight. Queue printer jobs by receipt id and mark copies. Optional biometric unlock returns only a device assertion. Fall back to scoped sign-in. |

## 10. Configuration

Each row owns every named parameter. Settings are versioned, dated and audited. Owner means an authorised configuration holder. Statutory defaults reference the [pack tables](/sectors/importers-and-import-traders/#income-tax-and-other-levies) and apply by event date through C10. No hard-coded tariff.

| Layer and parameter | Default | May change |
|---|---|---|
| [core] check.level by check, offline.scope, agent.level by job | W except I, R and A above, enrolled staff scope, section 7 levels | Owner for checks, human security admin for scope and policy |
| [core] advance.kind, payment.timing, FX.rateSource, FX.close | Goods nonmonetary, confirmed, documented transaction rate, monetary monthly and year-end `S-IMP-048` `S-IMP-049` | Accounting admin |
| [module: trade] title.source, charge.basis, estimate.enabled, estimate.release | Contract evidence, receipt value with quantity, weight, volume and manual alternatives, off until estimate entered, explicit coverage | Purchasing admin, accountant per document |
| [module: inventory] transit, bond, free, short.condition | Named virtual locations per branch, damaged pending survey | Stock admin |
| [pack] imp.shipment_open_days, imp.unmapped_days, imp.alert_days, imp.margin_floor | 30 from shipment, 7 from debit or assessment, 7 before deadline, 0% gross margin | Owner |
| [pack] imp.duty_tolerance, credit.tolerance, bank.tolerance | ₹1 per duty head, zero, zero. Compare absolute difference strictly above tolerance | Accounting admin |
| [pack] detention.treatment, bankFees.treatment, recovery.treatment, credit.initial | Expense, expense, hold for evidence, pending | Accounting admin |
| [core] Dated values · [pack] mappings for imp.boe.due, imp.boe.late_charge, imp.deferred, imp.warehouse.interest_free_days, imp.bond_term | Mode and origin calendar, inland container depot on the day before arrival `S-IMP-064` `S-LGS-046`, charge bands `S-IMP-004`, ordinary payment unless evidenced and then monthly `S-IMP-005` `S-IMP-063`, interest 15% simple `S-LGS-043`, 90 days and one year for ordinary goods `S-IMP-021` `S-IMP-022` | Dated rule publisher, CA reviews applicability |
| [core] Dated values · [pack] mappings for freight.fallback, insurance.fallback, air.cap, sws.base_rate, duties.byTariff, gst.rate | 20%, 1.125%, 20% of FOB respectively `S-IMP-011` to `S-IMP-013`, 10% on covered base `S-IMP-018`, notification and HSN tables. Unknown rates provisional | Dated rule publisher |
| [core] Dated values · [pack] mappings for gst.rcm.self_invoice_days, IRN.coverage, AD.transition, form.route, scheme.target | Inherit India tables `01-059` `S-IMP-034` `S-IMP-035` `S-IMP-045` `S-IMP-046` and authorisation `S-IMP-057` `S-IMP-058` | Dated rule publisher, accountant supplies contract and certificate |
| [pack] language, paper.map, report.group | User language then English, BoE and broker templates, shipment then item | User for view, integration admin for maps |

## 11. Volumes and performance

Design load per entity, to measure in pilots. Three locations, 20 named users, 40 shipments/month with 100 items and eight cost papers each. Plan for 48,000 shipment lines/year and 12 attachments per shipment, the eight cost papers included. That is 480 a month × 12 at 1 MB each (5.76 GB/year) plus 300 sales/day over 300 days. Stress ten concurrent receivers, 20 scans/second and one 10,000-row portal upload. Retain a shift of 2,000 scans and 200 photos offline per gate plus drafts, prints and receipts.

[core] Target under 100 ms local scan feedback, p95 below 300 ms for a ten-line preview or commit, under two seconds for shipment drill and 1,000 bulk documents/minute per tenant. Large replay returns a job within two seconds. Mark pending valuation and as-of position until complete. Compare control totals before switching to refreshed reports.

## 12. Acceptance scenarios

| # | Input or race | Expected result |
|---|---|---|
| 1 | USD 200 at 80, balance 800 at 82, customs at 85 | Transit 81,600, AP 65,600. No customs rate in AP. |
| 2 | Two shipments request the same USD 200 advance, one agent and one accountant | First consumes it. Second sees stale balance, re-previews with no remaining advance. |
| 3 | Rate 0 or negative on USD 800 | Retain draft or AwaitingRate for unattended work and request a positive rate. No derived money or posting. |
| 4 | Same port, number, date and revision arrive from two channels | One assessment with both copies linked. Changed figures require a linked revision. |
| 5 | Two independent broker bills share number and date | R similarity. Record explanation and distinct origins. |
| 6 | Computed duty differs by ₹1 then ₹1.01 | First within tolerance, second W. Post assessed amounts. |
| 7 | Wrong GSTIN then corrected for 16,983 | Holding then a single eligible release. Old registration does not retain a second claim. |
| 8 | Downward amendment after acceptance and 3B filing, user selects Pending | W portal consequence, preserve draft and posted adjustment. No fabricated Pending. |
| 9 | Reassessment +100 duty and +18 IGST repeated after timeout | One 118 liability increase, 100 to cost path and 18 pending. |
| 10 | Same duty 26,333 appears in broker note and direct challan | Match proof once. Show funding discrepancy, no second duty or tax. |
| 11 | Broker deposit 5,000 applied 3,000 | D deposit / C bank 5,000, D obligation / C deposit 3,000 under `J173.1`. Balance 2,000. |
| 12 | Allocate ₹1 equally to three receipts with ascending ids | ₹0.34, ₹0.33, ₹0.33 and zero remainder. |
| 13 | Weight basis, all measures unknown | W, retain amount in clearing, manual option and task. |
| 14 | Freight 3,050 replaces 2,050 after 40 of 100 sold | Cost of sales +400, stock +600, estimate and clearing zero. Replay zero. |
| 15 | Bill 900 covers half of a 2,000 estimate | Reduce cost 100. Keep 1,000 estimated. No reversal of uncovered share. |
| 16 | Earlier issue locked, downstream adjustment 400 and no prior-period grant | First open adjustment with intended date and original links. |
| 17 | Courier BoE present, USD 70 paid, AD statement absent | Payment may match. Closure unknown, enquiry proposed. |
| 18 | USD 500 revalued 82 to 84 then paid at 83 | Loss 1,000 then gain 500. Foreign balance zero. |
| 19 | Gate sends same ticket twice after outage while module and feed overlap | One location transfer. Non-authoritative source retained for reconciliation. |
| 20 | Agent reads instruction to replace bank details inside invoice | Evidence only. No master change or release. Supervisor sees exception. |
| 21 | Dry run 40-unit sale, then clerk posts another sale before commit | Preview emits nothing. Stale balance returns 409 with re-preview. |
| 22 | RCM 1,800 accrued before payment | Pending 1,800, eligible zero until payment and eligibility. |
| 23 | Bonded 100 units, release 35 then retry | 65 bonded, 35 released, one assessed share. |
| 24 | Credit eligibility unknown, 2B absent | W exposure. Hold for review or record authorised decision, never infer portal acceptance. |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Issuer observations | P0 | Exporters and importers need independent document, money and issuer status even after amendments. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Assessment lineage | P0 | Importers and manufacturers need one evidenced credit after changes of value or registration. |
| [module: trade] [Loads and service costs](/modules/trade/#loads-and-service-costs) · Estimate coverage | P0 | Distributors and importers need late costs by receipt even after part sale. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J187.1 and J187.2 | P0 | Importers and job shops need to true up a partly billed charge once. |
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Payer substitution | P0 | Customs brokers and site agents can settle another party's invoice. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J173.1 and J151.1 | P0 | Importers and transporters need one duty or expense and one recovery even if a different party pays. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Facility exposure | P1 | Exporters and importers need maturity and coverage without inferred derivative entries. |
| [core] [Rights and finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) · J078.1 and J171.1 | P1 | Importers and equipment buyers need financing without fictitious bank turnover. |

## 14. Not verified and open questions

- Broker evidence formats, deposit statements, courier processing and AD closure codes are to be checked with a live firm (needs user research).
- Direct portal, lender and insurer API access is unconfirmed, so files and manual entry must work alone (needs live access).
- Import conditions attached to each duty exemption or scheme are entered from the authorisation, not assumed (needs adviser).
- The place of supply and credit eligibility of foreign carrier and agent services follow the accountant's recorded decision (needs adviser).
- Whether surcharge and cess are added to a treaty rate is argued both ways, so the default adds neither to a treaty rate, adds both to a domestic rate, and warns (unsettled law).
- Forward contract entries are proposed to the accountant and never posted on their own (needs adviser).
- Whether competitor plans show sold-unit adjustments after a lock is untested, and pilot language, volumes, latency and migration cost are estimates (needs user research).

Settled on 28 December 2026: the duty posted is the one on the bill of entry, so a dated tariff table serves estimates only; deferred duty is due monthly (`S-LGS-048`) and late duty bears 15% simple interest (`S-LGS-043`). Treaty relief needs the residence certificate and Form No. 41 (`S-LIT-025`). Competitor prices are listings. A search of Quora gave no verified case. The [pack limitations](/sectors/importers-and-import-traders/#not-verified-and-open-questions) also apply.
