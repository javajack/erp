---
title: "Exporters of goods: deep dive"
description: "Build a shipment file that reconciles invoices, customs evidence, bank proceeds, refund claims and export benefits without duplicating cash."
sidebar:
  order: 3
---

Start with one month from a repeat shipper. The owner should be able to open a paid invoice, see which bank entry still needs action and download the evidence behind the amount. Keep the [export pack](/sectors/exporters-of-goods/) for legal sources and the [priority study](/evidence/sector-priorities/) for the pilot.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Reuse first | Delivery boundary |
|---|---|---|
| [core] | [Documents](/core/documents/) DOC-04, DOC-07, [open items](/core/open-items/) OPN-02 and OPN-03, [feeds](/core/external-subledgers/) EXT-03 and EXT-07 | Invoice, receipts and evidence, claim and bank work across shipments. SEC-EXP-R-009, SEC-EXP-R-048, SEC-EXP-R-051 and SEC-EXP-R-052 also work from files alone |
| [module: trade] | [Orders and deliveries](/modules/trade/) MOD-TRD-R-005, MOD-TRD-R-008, MOD-TRD-R-009 | Optional order, proforma and delivery links. Allocate outbound costs for analysis |
| [module: inventory] | [Stock](/modules/inventory/) MOD-INV-R-014 and MOD-INV-R-023 | Packs, lots, own overseas warehouse and physical returns. Accept a stock value feed when absent |
| [module: manufacturing] | [Production](/modules/manufacturing/) MOD-MFG-R-009 | Supply actual input use and finished cost for manufacturer exporters |
| [pack] | [Tax](/core/tax-engine/) TAX-03 and TAX-04 and [posting](/core/posting-engine/) POS-02 | SEC-EXP-R-001 to SEC-EXP-R-052 supply field labels, dated scheme rows, endorsements, file maps, checklists and registers |

[core] Apply [F1 to F10](/product/flexibility-principle/) to every row, screen and caller. W means warn and is the default for any unmarked business check. I means inform. R means ask for a reason, including F10 protection of outside interests. An entity can choose off, inform, warn, ask for a reason, ask for approval or stop per check. None ships at stop. Resolve conflicting checks permissively with warning. Show the consequence and alternatives. Save actor chain, time, rule snapshot, choice and reason with a reviewable exception until disposition.

[core] Missing setup uses a provisional value or `unassigned_postings` and a task. For unexplained differences beyond bounded rounding offer correction or explicit placement there at R. Keep balanced journals, corrections by new entries, access and separate duties, genuine outside answers and one count per computable event firm. Similar documents are a check, distinct identities survive. [Module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-017, MOD-CTR-R-019 and MOD-CTR-R-023 apply. Pick one owner per entity, branch, stream and date. Other feeds supply evidence. Mid-period changes or incomplete ties are R.

All `J` numbers refer to the [posting catalogue](/core/posting-rule-catalogue/). Examples are independent INR fixtures unless linked. Dr and Cr name the two sides. “None” means no journal. Pilots, personas, volumes and defaults below are design choices.

## 1. Who uses it

| Role | Device and reading needs | Working day | Monthly responsibility |
|---|---|---|---|
| Proprietor | Phone, Gujarati or Hindi, reads rupees first | Check unpaid buyer, available credit and stuck refund before quoting | Review margin and sign bank requests |
| Dispatch clerk | Shared Android scanner, limited financial vocabulary | Scan cartons and airway bill, photograph missing pages on return from port | Resolve partial loads and missing departure dates |
| Branch manager | Tablet, bilingual search | Confirm delivery and handover to broker | Reconcile port stock and unbilled deliveries |
| Accountant | Desktop keyboard, English forms and local notes | Link advice to buyer, fee and invoice, then assign declaration shares | Compare return rows, reconcile credits and restate balances |
| Outside CA | Scoped browser, technical English, masked bank account | Inspect flagged rate or correction through a secure link | Review claim formula, extensions, reversals and return evidence. Filing needs separate human authority |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

| Evidence and limit | Current handling and point of failure | Answer |
|---|---|---|
| **One account, not validated.** A historical CAclubindia filer corrected a date, saw different validation months and still awaited the scroll `D-EXP-001` | Tally captures shipping references `D-EXP-008`. A corrected invoice alone does not explain which response belongs to which filing | [core] Compare original, amended and acknowledged rows side by side. Age a missing scroll separately from bank credit |
| A paid exporter asks what remains at the bank `D-EXP-002`. FIEO participants describe different document lists and high relative charges `D-EXP-004` | A bank request and a DGFT record can reach different desks. Shipzora already tracks both portal streams `D-EXP-007`. A status alone leaves evidence assembly and fee allocation to test | [core] Show booked, applied, bank-confirmed and certified amounts independently. [pack] Print the bank-specific missing-document list and fee per shipment |
| **One account, not validated.** A poster reports assigning all inward remittance messages (IRMs) to one bill and difficulty cancelling `D-EXP-003` | DGFT lists grouping conditions `D-EXP-005`. Matching bank and currency still permits selecting the wrong bill locally | [core] Preview the allocation matrix with before and after units. Preserve submitted proof while a human seeks cancellation |

These voices support workflow risks. They establish neither incidence nor liability. Do not estimate consultant savings, penalty rates or losses from the [pain inventory](/evidence/sector-pain-points/). Cost leakage and pooled credits remain pilot tests.

## 3. Incumbents and switching

| Tool and public price | Match | Test for a gap and cost of moving |
|---|---|---|
| TallyPrime Silver, ₹750 plus GST for one month on one PC `D-EXP-009` | Shipping bill details `D-EXP-008` and keyboard speed. A general reviewer reports remote friction `D-EXP-010` | Test branch capture against remote handoffs. Map ledgers, currencies, bill references and custom layouts. Reconcile opening carrying values and original dates before changing source |
| Shipzora web, ₹23,000 per IEC per year plus GST `D-EXP-007` | Bill, manifest, incentive, refund and bank status views | Test partial attribution to booked cash and accepted journals. Preserve downloaded history, last check time, open cases and portal identifiers. Export rights and feature gaps need a demonstration |
| ICEGATE mobile dashboard, price unverified `D-EXP-011` | Clearance, document and duty reminders as described by CBIC | Keep access to official evidence. Test whether staff can reconcile an alert to a specific invoice version. An alert alone does not prove cash receipt |
| Bank files, spreadsheets and broker service | Keep existing sheet headings, formulas as evidence and bank-specific lists `D-EXP-004` | Price by actual invoice and staff time, unknown upfront. Version the map and compare one close in read-only mode |

[core] Start with comparison imports. Tie opening AR by currency, advances, tax heads and outstanding draws to the old trial balance. If migrating use `J162` with OPN-09, excluding prior postings from re-import. Record a dated stream handover. On rollback hand over reconciled balances and unresolved references at a new boundary.

## 4. End-to-end flows

### Daily order, procurement and finance

1. [module: trade] Clerk converts quotation to order and proforma. W on limit, expired ECGC cover or overdue exposure without advance or letter of credit per SEC-EXP-R-025. None.
2. [core] Accountant attaches inward advice. W on different dealers (`S-EXP-020`). `J012` Dr bank 16,800 Cr buyer advance 16,800 for USD 200 at 84. Hold the historical rate for goods. Unidentified money uses `J170` instead.
3. [core] Owner links a packing draw to the order. R on diversion from lender terms. `J078` Dr bank 40,000 Cr packing debt 40,000. Register letter of credit expiry and document requirements, none for the letter alone.
4. [module: inventory] Store receives goods against a direct stock bill. W on missing concessional proof. `J032` Dr stock 50,000 and eligible input 50 Cr supplier 50,050 in a qualifying fixture (`S-EXP-009`). For separate receipt use `J033` then `J034` instead. For own production use [module: manufacturing] `J204` then `J149` on actual batch costs.

### Daily dispatch and invoice

1. [module: trade] Dispatch builds packing list and delivery by order line. W on excess quantity. At sale `J150` Dr cost 50,000 Cr stock 50,000 once for the delivered lot. Goods still owned move to another location under [module: inventory] `J184` if accounts differ. Defer the issue until sold.
2. [core] Accountant checks IEC, dated LUT or paid route, eligible item and two rate sources (W, SEC-EXP-R-001 to SEC-EXP-R-007). For USD 1,000 under LUT, `J112` Dr AR 84,800 Cr sales 84,800 using 200 × 84 plus 800 × 85. `J014` Dr advance 16,800 Cr AR 16,800. Remaining USD 800 carries 68,000. A customs rate of 86 gives tax value 86,000 independently (`S-EXP-003`). No second `J001`. Early invoice W, offer `J193` then `J194`. Earned unbilled delivery uses `J192` and linked unwind on billing.
3. [core] Clerk prints endorsement, carton list and port address. [core] Record registration and movement requests separately. W on missing references, leave outside status pending. None.
4. [core] Broker file or dispatch scan links 60 and 40 units to bills A and B. Store export and manifest observations separately. W on mismatched number, date, port, quantity, taxable value or IGST. Preserve literal identifiers. None.

### Daily proceeds and bank follow-up

1. [core] Accountant imports bank value line and advice. W on payer, third party permission or fee inconsistency. Match by account, bank reference, currency and value date, then by explicit invoice instructions. Amount similarity suggests only. `J077` for an existing exact voucher.
2. [core] Allocate USD 800 at 86 across the outstanding shares. `J114` with the [included statement fee](/core/posting-rule-catalogue/#bank-statement-lines) Dr bank 68,600 and fees 200 Cr AR 68,000 and realised gain 800. A separately debited fee uses `J070` instead. If bank was posted via `J170` (`J114.1` for the combined FX and holding split), debit unidentified receipts for the recorded net instead of bank. Short payment leaves open units. An accepted commercial reduction uses `J007`, with `J008` only for later supported tax relief.
3. [core] Attribute the advance 200 to A, remaining 400 to A and 400 to B. W on unsupported split, cap applied shares and hold excess on account. No new money. [pack] List B as paid in books, bank unknown until advice. Generate a bank tagging request and a separate e-BRC worksheet. W on mixed currency, bank or account (`D-EXP-005`). Only the person sends. None.

### Weekly costs, coverage and exceptions

1. [core] Accountant captures a broker bill with freight, insurance, fee, tax and supported outlay references. R on similar supplier bill. `J035` Dr freight 5,000 and eligible tax 900 Cr AP 5,900. Tax pending uses `J045` instead. W on unsupported pass-through. For overseas commission evaluate SEC-EXP-R-043 and SEC-EXP-R-050, `J040`, `J041` then `J042` and `J043` or `J044`.
2. [module: trade] Allocate net freight by recorded weight 3:2 to A 3,000 and B 2,000. W on missing weights, leave unallocated. Analytical only. [pack] Report translated sales less cost, freight, charges and interest plus realised FX and recognised incentives. Show open FX separately. For A, 50,800 less 30,000, 3,000 and 100 plus 400 gives 18,100 before interest and incentives.
3. [core] Manager reviews clock list. W on missing export proof from day 60, approaching bank deadline, lapsed insurance or missing extension reference. For an agreed group set-off with permission (`S-EXP-018`), `J114.2`, Dr AP 8,450 and FX loss 50 Cr AR 8,500. For uninsured write-off `J063`, never infer bank relief. For admitted insurance at final settlement `J151.2`, Dr bank 7,000 and uncovered loss 1,500 Cr AR 8,500 assuming no allowance.
4. [core] Treasurer applies confirmed proceeds to principal. R on leaving linked lender funds unexplained. `J079` Dr interest 600 Cr payable 600. `J080` Dr debt 40,000 and payable 600 Cr bank 40,600. Verified relief 100, `J079.1`, Dr relief due 100 Cr interest 100. If netted by bank clear the same claim in the repayment split.

### Monthly return and refund

1. [core] Accountant compares posted line shares to shipping bills, manifest, Table 6A and 3B 3.1(b) under SEC-EXP-R-012 and SEC-EXP-R-013. W on a mismatched field. Draft amendment linked to original period. CA reviews, authorised filer records actual response. None. Keep deemed and SEZ rows in their respective pack groups under SEC-EXP-R-041 and SEC-EXP-R-042.
2. [core] On paid exports with no buyer tax, `J112.1` alongside the sale. Dr IGST refund due 15,300 Cr output IGST 15,300 on illustrative 85,000 at 18%. Discharge via `J050` or `J051` and `J052`. W on restricted items. Track bill as application with manifest and filing evidence (`S-EXP-005`, secondary). No second claim on submission. For a missed LUT export deadline without relief, W before proposed remittance under `S-EXP-002`. `J112.2` for late assessment. On assessed amounts Dr recoverable tax or cost 850 and interest 10 Cr output 850 and interest payable 10. Discharge each once against the evidenced payment.
3. [pack] For the alternative credit route supply Statement 3 invoice and FOB columns (`D-EXP-006`, historical) and a formula sheet. [core] Accountant snapshots eligible turnover 6,00,000 × net credit 90,000 ÷ adjusted turnover 9,00,000 = 60,000. Display exclusions, filing-date version, head balances and remaining ceiling. W on missing denominator, show unresolved amount and task. At evidenced debit, `J112.3`, Dr claim 60,000 Cr input IGST 20,000, CGST 20,000 and SGST 20,000 per `S-EXP-046` (secondary). No debit on draft.
4. [core] Accountant maps scroll to claims, then bank receipt. W on mismatch. `J112.4`, Dr bank 54,000 Cr claim 54,000. A rejection alone changes status only. On documented recredit Dr input CGST 3,000 and SGST 3,000 Cr claim 6,000. Retain deficiency and resubmission history. For pooled credits allocate only evidenced shares and keep unresolved cash under `J170`.
5. [core] CA reviews non-realisation after extensions and documented bank relief. W on repayment exposure under `S-EXP-004` and `S-EXP-045` (secondary). `J112.5`, Dr recoverable 6,000 or expense if unrecoverable, Dr interest 100 Cr bank 6,100. On supported reclaim Dr claim 6,000 Cr recoverable 6,000. Do not count the original refund again.

### Monthly incentives, obligations and treasury

1. [core] Manager reviews tariff, cap and certainty by bill line. RoDTEP and RoSCTL rows read the scheme by let export order date, and a bill not yet cleared accrues nothing `S-LGS-049`. W on unknown scheme, R for manual accrual. `J112.6`, Dr drawback due 900 and scrip due 600 Cr incentive income 1,500. On receipt Dr bank 900 Cr drawback due 900. Recompute only deltas against manual and prior accruals.
2. [core] Accountant registers actual scrip generation and utilisation (`S-EXP-025`, secondary). `J112.6`, Dr scrip 600 Cr scrip due 600, then Dr customs clearing 600 Cr scrip 600 against `J173` assessment. Missing use proof W. Returned exports use `J009` for supported credit and `J010` at recoverable cost, with a separate benefit reversal review.
3. [core] CA reviews duty saved, eligible exports, consumption and remaining obligation by licence. W on shortfall, expiry, missing proof of merchant supply or approaching merchanting limit. None. [core] Booked forward premium 3,600 over three equal months, `J114.3`, Dr premium due 1,200 Cr premium income 1,200 this month. On cancellation after clearing prior carrying amounts recognise only incremental result, e.g. Dr loss 300 Cr bank 300. Forecast hedge W for policy review, no automatic AS 11 entry (`S-EXP-040`, `S-EXP-041`).

### Year-end and rollover

1. [core] Accountant revalues monetary AR, AP, loans and bank at closing rates (`S-EXP-039`). W on stale source. USD 500 carried at 85 falls to 84. `J113` Dr FX loss 500 Cr AR adjustment 500, no change to units. Use `J180` on a rise. Carry or reverse by entity policy.
2. [core] CA ties open applications, tax heads, scrip units and debt to controls. R on unassigned balances. Continuous close `J163` none, or physical `J159` to `J161`. For income 90,000 and expense 70,000, Dr income 90,000 Cr result 90,000, Dr result 70,000 Cr expense 70,000, Dr result 20,000 Cr surplus 20,000.
3. [core] CA rolls forward open evidence and prepares LUT, IEC and insurance calendar. W on missing current reference, none. [core] Only record genuine renewed acknowledgements.

## 5. Data model

[core] Use [masters](/core/master-data/) and [document links](/core/documents/) by reference. The layer on each row covers its entity and all fields in that group, including diagram nodes. A [pack] row defines fields or mapping data on the named host. It owns no transactions.

[core] Common fields are tenant, entity, id (opaque IDs, composite primary key), branch?, registration? (IDs, explicit on scoped events), version (integer), recordedAt (UTC instant), actor (ID), businessDate (local date), origin (namespace + source key), evidence (ID list, initially empty). Foreign keys are inside scope. U gives additional uniqueness within scope. `?` means optional, other fields required for a resolved record. Unknown business facts can stay provisional at W. ID references are typed by field name. T is text, D date, Z instant, N exact decimal, M decimal plus currency, B boolean, K enumerated code, [] a list. Child lines inherit scope and carry a stable ID unique in their parent.

[core] State codes in the last column apply to each row. V means draft → active → superseded by dated version. Serialize activation by parent and effective interval. L means DOC-01 lifecycle, Draft or Proposed → Submitted → Approved → Posted, with policy shortcuts and linked cancellation or amendment. A means appended fact → superseded or compensated by a linked fact. Never overwrite evidence. Lock parent and all affected shares for A, including absent first keys. For V and L compare versions. Separate children may be proposed concurrently. Human and agent commits use the same [lock order](/platform/architecture/), recheck balances after waiting and return a diff to a stale writer. Derived statuses can reopen on correction.

| Layer and group | Fields | State, unique key and concurrency |
|---|---|---|
| [core] Entity export profile · [pack] layout | entity ID, IEC T?, confirmed D?, membership T?, MSME K?, ports[port T, AD code T, bank ID], LUTs[registration ID, year T, ref T?, proof ID?] | V per entity, U port + bank and registration + year + version |
| [core] Party / item · [pack] layout | party ID, country T?, currency T?, terms T?, group ID?, insurance limit M?, declarationDue D?, concession B?. Item ID, tariff T?, customsUnit ID?, drawback T?, norm T?, eligible B? | V per host ID, use core HSN and payment terms |
| [module: trade] Order and delivery extension | orderLine ID, consignment ID?, deliveryLine ID?, proforma ID?, term T?, mode K sea/air/post/courier, destination T?, port T?, letterRef T?, expires D?, merchantPair ID? | L, U orderLine + fulfilment origin. Open → part → delivered or returned |
| [module: trade] Consignment | dispatchOrigin T, shipTo ID?, departure D?, mode K, port T?, consignments grouped by orderLine ID[] and deliveryLine ID[] | L, U dispatchOrigin. Planned → packed → dispatched → returned by linked movement. With trade off use a [core] document link group from the file |
| [module: inventory] Packing line | movement ID, lot ID?, carton T, mark T?, quantity N, unit ID, grossKg N?, netKg N?, location ID | A, U movement line + carton + lot, lock movement |
| [module: manufacturing] Use link | inputMovement ID, outputLot ID, consumed N, unit ID, obligation ID? | A, U input line + outputLot + share ID |
| [core] Invoice line profile · [pack] layout | line ID, route K LUT/bond/paid/deemed/SEZ, endorsement T?, freight M?, insurance M?, port T?, destination T?, claimant ID?, supplierProofDue D?, registrationRequest ID? | L with invoice, U line. Default route from header |
| [core] Financial line references | document ID, line ID, currency T, openItem ID?, originalUnits M, baseValue M, journalLine ID?, bookedRate ID?, taxRate ID?, openUnits M derived, dimension ID[] | L posting and A allocations. U document + line + effect. Lock remaining amount under OPN-02 |
| [core] Rate snapshot | line ID, purpose K books/tax/closing/settlement, fromCurrency T, toCurrency T, rate N, source T, observed D, provisional B | A, U line + purpose + rate version. Preserve historical advance shares |
| [core] Evidence document and line | issuer ID, kind K, externalRef T?, issued D?, file ID, revision T, lines[ref T?, invoiceNo T?, date D?, quantity N?, unit ID?, amount M?, tax M?] | A, U issuer + source event + revision. Treat natural reference collisions as R for similar bills |
| [core] Declaration fields on evidence · [pack] layout | line ID, kind K shipping/courier/post, port T?, bill T?, date D?, letExportDate D?, exportDate D?, manifest T?, transportRef T?, FOB M?, scheme T[], warehouseSale D?, AD T? | A, group by IEC + port + kind + bill + date. Retain conflicting versions |
| [core] EvidenceShare | invoiceLine ID, declarationLine ID, deliveryLine ID?, qty N, unit ID, invoicePart M, taxPart M, adjustmentOf ID? | A, U source occurrence + line pair. Lock both endpoints. Unlinked → partial → covered, excess shown separately |
| [core] Observation | target ID, issuer ID, track K manifest/return/validation/scroll/bank/certificate/extension, effective Z, code T, reference T?, proof ID, due D?, value M?, replaces ID? | A, U issuer + track + source event + target. Unknown → observed → superseded. Select latest issuer sequence or effective time, tied conflict stays disputed |
| [core] Advice and application extension | bank ID, account ID, IRM T?, purpose T?, payer ID?, valueDate D, gross M, fee M?, net M, bankLine ID?, application ID?, invoiceUnits M?, rate ID?, carrying M? | L receipt, A application. U bank account + event and application origin. Unmatched → part → applied → released |
| [core] Attribution | application ID, share ID, invoiceUnits M, remitted M, fee M?, certificate ID?, permission ID? | A, U application + share + occurrence. Lock both residuals. Release by negative link |
| [core] ClaimRun and parts | registration ID, scheme K paid/credit/drawback/rebate/insurance/relief, period T, filingDate D?, ruleVersion ID, snapshot ID, bases[name T, value M?, excludedReason T?], parts[target ID, head K, amount M?, due D?, original ID?] | L, U scheme + registration + run origin. Draft → submitted → deficient or part/final/rejected. Lock source tax or benefit shares across runs |
| [core] Claim movement | part ID, kind K accrue/debit/pay/recredit/recover/reclaim/reverse, proof ID?, amount M, bankLine ID?, scrollLine ID?, journal ID? | A, U part + external event + kind + share. Lock claim, scroll and bank residuals |
| [core] Obligation and usage | instrument ID, kind K licence/scrip, number T?, issued D, expires D?, saved M?, target M?, targetQty N?, unit ID?, uses[kind K import/use/export/issue/release, documentLine ID, qty N?, amount M?, proof ID?] | V terms, A uses. U instrument + source line + kind + occurrence. Active → partial → exhausted or expired. Separate issuer discharge observation |
| [core] Scheme profile · [pack] layout | instrument ID, class K AA/EPCG/RoDTEP/RoSCTL, tariff T?, norm T?, blockDue D[], additionBase M? | V by instrument |
| [core] Finance schedule | kind K draw/cover/insurance, contract ID, order ID?, notional M, inception D, spot N?, contracted N?, maturity D, purpose K booked/forecast/firm/loan/policy, links[target ID, amount M, date D, proof ID?] | L terms, A links. U contract + draw or cover origin. Open → partly released → settled or cancelled. Lock remaining cover and IEC-year relief pool |
| [module: trade] Cost share | expenseLine ID, consignment ID, basis K weight/value/manual, weight N?, amount M, run ID | A, U run + expenseLine + consignment. Serialize run replacement per source |

[core] Invoice residual is original units less live applications and notes. Attribution never subtracts again. Cap across repeated rows, instalments and payment references per [allocation limits](/core/open-items/#allocation-limits). For mixed currencies require a positive evidenced or marked provisional conversion. Keep indeterminate amounts in draft. Round shares at target precision, give leftover minor units in descending fractional remainder then ID order. Claim due equals booked debit or accrual plus reinstatements less payments, supported recredits and reversals. Keep repayments on their own track. An absent row in a later file proves no closure.

~~~mermaid
erDiagram
  OrderLine ||--o{ DeliveryLine : fulfils
  DeliveryLine o|--o{ EvidenceShare : dispatches
  InvoiceLine ||--o{ EvidenceShare : apportions
  DeclarationLine ||--o{ EvidenceShare : covers
  Advice ||--o{ Application : funds
  InvoiceLine ||--o{ Application : settles
  Application ||--o{ Attribution : explains
  EvidenceShare ||--o{ Attribution : receives
  DeclarationLine ||--o{ Observation : tracks
  ClaimRun ||--o{ ClaimPart : contains
  EvidenceShare o|--o{ ClaimPart : supports
  ClaimPart ||--o{ ClaimMovement : clears
  BankLine o|--o{ ClaimMovement : proves
  Instrument ||--o{ Usage : consumes
  Consignment ||--o{ CostShare : bears
~~~

## 6. API and MCP

[core] Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. Register these projections once under [AI-01 to AI-07](/ai/principles/), MOD-CTR-R-021, [REST](/ai/api-design/) and [MCP](/ai/mcp-server/). Paths follow `/v1/entities/{entity}/`. Each row's tag covers endpoint and tool. POST unless marked GET. Input names refer to the typed groups above. Return IDs, version, actual and intended dates, money, checks, evidence links, allowed next action and trace in addition to the listed results. Permissions below are minimum scopes plus operation, branch, field and row grants. D = `books.draft`, P = `books.post`, B = `books.read`, C = `compliance.prepare`. Nested actions recheck grants. Approvals use a trusted link. No MCP release, filing or external send.

[core] Each write takes `source_key`, business date, scope, `API-Version`, expected version on transition and a fresh `Idempotency-Key` (`idempotency_key` in MCP) per intent. The key column gives its business anchor. Scope retry by tenant, entity, client, actor chain and operation. Replay identical input after access check, 409 KEY_REUSED on change. Retain permanent origin, occurrence, effect and feed-session uniqueness across keys. Changed source content needs a linked correction. On timeout retry the same key or GET `operations/{operation}/result`. A missing result proves nothing.

[core] For every write `dry_run:true` or `:preview` returns the row's projected result, allocations, journal, tax trace, checks, unknowns, approvals, expiry and bound `preview_id`. No saved business ID, number, reservation, event or dispatch. Commit with separate key and preview for reviewed effects. Recheck principal, delegation, input, versions, evidence, policy and balances atomically. GET is read only with no key, simulation or event, scoped cursor and `as_known_on`. Return problem details or MCP error with code, field, fix and retry hint. 403 SCOPE_DENIED, hidden 404, 412 VERSION_MISMATCH, 409 STALE_PREVIEW or identity conflict, 422 INPUT_INVALID or REASON_REQUIRED, 202 review or OUTCOME_UNKNOWN with status link. Business warnings succeed with checks.

[core] Commit receipt, links, balances, postings, exceptions, audit and outbox together. Each actual post also emits `document.posted`. Signed events carry unique ID and object version. Deduplicate and recover gaps by cursor. Bulk manifests use [job limits](/ai/api-design/#lists-search-and-bulk), resume by row receipt and commit each complete document once.

| Layer, relative path and MCP tool | Purpose, inputs → result | Grant and key anchor | Specific failure or check, committed event |
|---|---|---|---|
| [module: trade] `orders` / `draft.prepare_order` | Order lines, terms → order, proforma preview | D, buyer order occurrence | W credit, `document.proposed` |
| [module: trade] `deliveries` / `draft.prepare_delivery` | Order shares, lot and packing IDs → delivered, remaining, issue | D, delivery origin | W excess, `document.proposed` |
| [module: inventory] `stock/movements` / `draft.prepare_stock_movement` | Packing lines, locations, kind → stock effects | D, movement | W short lot, `document.proposed` |
| [module: manufacturing] `production-issues` / `draft.prepare_production_issue` | Batch, input shares, obligation ID → work cost and use links | D, input occurrence | W missing proof, `document.proposed` |
| [module: manufacturing] `production-receipts` / `draft.prepare_production_receipt` | Batch ID, output lot and quantity → receipt and cost | D, output occurrence | R excess loss, `document.proposed` |
| [core] `sales-invoices` / `draft.prepare_sales_invoice` | Buyer, lines, route, rates, advances → draft, taxable values | D, invoice intent | W stale LUT, `document.proposed` |
| [core] `purchase-bills` / `draft.prepare_purchase_bill` | Supplier, cost lines, proof → bill, tax split | D, supplier capture | R likeness, `document.proposed` |
| [core] `feeds/statements` / `feeds.submit_statement` | Kind issuer evidence. Map version, file ID, manifest, observations → row results and unmatched IDs | `feeds.evidence`, manifest + row origin | 422 unreadable schema, W unknown columns, `feed.received` |
| [core] `evidence-links` / `draft.link_evidence` | Share rows and evidence IDs → proposed coverage, differences | D, pair set intent | W overage, `document.proposed` |
| [core] `receipts` / `draft.prepare_receipt` | Advice and target IDs → receipt, fee and FX split | D, bank line | W unmatched IRM, `document.proposed` |
| [core] `settlements` / `post.settle_open_items` | Existing receipt, invoice units and attributions → applications, unapplied, FX delta | P, application intent | W over-allocation, `allocation.recorded` or `allocation.reversed` |
| [core] `evidence-links` / `draft.link_evidence` | Role declaration. Existing application, shares or release link → coverage only | D, attribution occurrence | 409 consumed event, `document.proposed` |
| [core] `returns` / `comply.prepare_return` | Kind refund claim. Scheme, period, filing date, proof IDs → working, exclusions, application draft | C, run intent | W unresolved divisor, `document.proposed` |
| [core] `claims/{id}:record` / `post.record_claim_event` | Debtor is the tax authority. Parts, scroll shares and bank evidence → clearing and remaining claim | P, movement origin | W unexplained net, `claim.updated` |
| [core] `securities` / `draft.prepare_security` | Kind obligation, licence or cover. Obligation or finance schedule and usage → proposal and remaining cover | D, contract occurrence | W expiry, R lender diversion, `document.proposed` |
| [module: trade] `landed-costs` / `draft.prepare_landed_cost` | Treatment analytical. Expense lines, targets, basis → analytical shares, remainder | D, expense run | W missing weight, `document.proposed` |
| [core] `payments` / `pay.prepare_payment` | Obligation, beneficiary version, amount, proof → proposed payment and review link | `payments.prepare`, payment intent | R lender mismatch, `document.proposed` |
| [core] `bank-lines/{id}:match` / `post.match_bank_line` | Voucher or holding references and shares → residual and links | P, match occurrence | W unexplained amount, `bank_line.matched` |
| [core] `documents/{id}:post` / `post.post_document` | Reviewed document or proposal, preview → effects, journal IDs if any | P plus underlying grant, document + action | 409 stale review, `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] `documents/{id}:cancel` / `post.reverse_document` | Original effect, reason, units → compensations, reopened links | P, correction occurrence | 409 duplicate reversal, `document.reversed` if posted, `document.cancelled` if not |
| [core] `returns` / `comply.prepare_return` | Registration, period, selected links → table totals, amendments | C, return version | W transmission gaps, `document.proposed` |
| [core] GET `reports/{template}` / `analyse.run_report` | Shipment, bank request, claim ageing, obligations or margin template, filters → rows, as-of position and proof | B, none | 410 expired cursor, none |

[core] No name on this page is local to the sector. Except for counter operations, a module row saves a document with a draft tool, and `post.post_document` posts it under `books.post` and the record's grant. Posting emits `document.posted`, and also `stock.moved` when stock entries are written. A person's draft emits `document.drafted` in place of `document.proposed`.

[core] Proposal resources use `documents/{id}:post` for human-confirmed business effects including non-financial links. Approval alone never marks a claim filed or a payment sent. A provider response arrives through evidence intake. Preserve the immutable file, schema, mappings and component ID even if a renamed file uses a new manifest.

[core] Commit a receipt with allocations together or allocate a previously unapplied receipt. Never repeat the bank leg. A separate attribution can amend evidence without changing AR. Example proposal, with common headers and actor supplied by caller:

~~~json
{"entity":"ent_1","branch":"br_1","registration":"reg_1","business_date":"2026-12-28","source_key":"adv_7:attribute:1","idempotency_key":"sim_7","dry_run":true,"application":"app_7","shares":[{"share":"sh_A","invoiceUnits":{"amount":"400.00","currency":"USD"},"remitted":{"amount":"400.00","currency":"USD"}}]}
~~~

## 7. Agents

[core] Use [built-in agents](/ai/built-in-agents/) BIA-07 and BIA-08 and the [agent model](/ai/agent-model/). Start in shadow mode. Levels below are proposed grants after replay tests. Intersect agent, delegator, supervisor and policy at each step. Log run, model, evidence, confidence by field and review. Treat file text as data. Missing evidence or failed checks go to a person within grant. Revocation pauses further work. Reject proposals without ledger effect. For accepted errors use a linked correction by an authorised person. Reconcile any prior dispatch against real evidence.

| Layer and trigger | Inputs and grant level | Person and recovery |
|---|---|---|
| [core] Intake on broker upload | PDF, invoice IDs, customs map, supplier history. L2 draft links and expense splits | Clerk checks digits and freight split. Supersede links, reverse wrong bill and regenerate cost shares |
| [core] Bank on advice | IRM, payer, currency, bank line, open units. L2 propose allocation, including explicit excess | Accountant approves units, charges and third party. Release affected shares, reverse linked FX only, preserve real bank credit |
| [core] Collections each morning | Due bills, bank observations, document checklist. L2 draft request with redacted attachments | Owner sends. Withdraw draft or log corrective follow-up, keep original correspondence |
| [core] Tax preparer before filing | Returns, claim snapshots, manifest, debits. L2 working and correction draft | CA reconciles exclusions. Human files or renews LUT. Supersede draft or prepare amendment |
| [core] Close on scroll or expiry | Scheme version, outstanding claims, prior manual amounts. L2 delta proposal | Accountant confirms realisation and certainty. Reverse delta and reopen task. Write-offs stay human |
| [core] Analyst on quote | Actual cost shares and sensitivity rates. L1 margin estimate | Owner chooses assumptions. Discard estimate, rerun at corrected snapshot |

## 8. Screens and UX

[core] Apply [HUX-06](/ai/human-experience/) throughout. Pilot English, Hindi and Gujarati with independent print language, cached fonts, icons plus words, optional spoken totals, local digits echoed in Indian grouping and original IDs unchanged. Test keyboard, screen reader and enlarged text at 360 px. Show last sync, pending count and recoverable conflicts. Encrypt local queues, scope cached views by unexpired grant and recheck on sync. Counts below start on the named screen with data available.

| Screen and purpose | Contents and fastest path | Offline and daily exceptions |
|---|---|---|
| [module: inventory] Dispatch phone, confirm cartons | Carton pictogram, order, weight, remaining. Scan, tap load, tap save | Queue scans with local sequence. Show duplicated scan, missing lot and unsent loads |
| [core] Field proof capture | Camera, literal bill number, port, date, voice note. Scan, confirm, attach | Store encrypted draft. Large photo retry, illegible digits and absent departure |
| [core] Owner phone, locate money · [pack] template | Rupee totals for buyer open, bank unconfirmed and refund due, separate denominators. Tap tile then bill then proof | Cached marked snapshot. Gujarati short labels and spoken dates. Oldest untagged receipt, overdue cover and missing scroll |
| [core] Accountant matching desk | Invoice × bill grid, units, both rates, fee, application residual and proof pane. Paste, Tab to split, Alt+P preview, review then confirm | Draft edits only. Highlight characters with text markers. Unassigned cash, rate gaps, conflicting statuses and overages |
| [core] CA claim report · [pack] template | Return period, original and amended columns, excluded rows, head debits and ageing. Filter, Enter to drill, export selected | Cached masked totals only. English identifiers plus translated reasons. Missing proof, duplicate claim share, approaching repayment |

## 9. Integrations

| Layer and boundary | Exchange | Failure handling |
|---|---|---|
| [core] GST, registration and e-way services | Invoice JSON, return rows, requests, acknowledgements and errors | Keep books and raw response. W before likely rejection. Query original ID after timeout. File export and human upload fallback |
| [pack] ICEGATE, broker and courier maps | Port, declaration kind, number, date, line, manifest, status, scroll ID and amount | [core] Import authorised files, preserve unknown codes, compare issuer totals and raise a task. No screen credentials |
| [pack] DGFT, AD bank and insurer maps | Certificate, IRM, account token, currency, charges, allocation advice, EDPMS observation, cover and discharge | [core] Track as-of per issuer. If absent show unknown with last proof. Request signed advice. Keep conflicting values for review |
| [core] Bank, payment intermediary and marketplace | Gross buyer currency, payout reference, deductions and actual bank credit | EXT-03 splits. Match account and transfer before cash. Keep conversion evidence and unresolved shares. Missing provider ID stays a candidate |
| [module: inventory] Scanner, scale and label printer | Barcode, unit, tare and gross, carton print ID | Local queue. W manual reading with photo. Reprint original identity. [core] No biometric data needed, optional device unlock stays local |

### Import contract for the first pilot

[pack] Map spreadsheet headings to these canonical columns. This is a staging format. Use one line per occurrence. Keep identifiers as text, including leading zeroes. Use ISO dates, decimal strings, an explicit currency beside each amount, and a unit beside each quantity. Blank means unknown. Keep the original cell and source row beside the parsed value.

| Profile | Fields beyond the common envelope | Match and output |
|---|---|---|
| [pack] Dispatch | invoiceNo, invoiceDate, invoiceLine, declarationKind, port, billNo, billDate, declarationLine, quantity, unit, FOB, invoiceValue, IGST, departure? | [core] Resolve scoped invoice plus line, then declaration plus line. Compare invoice basis with invoice basis. Show freight and insurance bridge from FOB for CIF terms |
| [pack] Return and manifest | period, filingVersion, declarationKey, invoiceNo, invoiceDate, taxableValue, IGST, manifestRef?, validationCode?, observedAt | [core] Compare declaration shares by original invoice and revision. W on disagreement. Keep filed and working values separately |
| [pack] Inward advice | bankAccountToken, bankEvent, IRM?, valueDate, currency, gross, charges?, net, purpose?, payerRef?, billHints[] | [core] First resolve bank transaction, then applications, then attribution. Missing hints leave an unapplied receipt or an applied receipt with allocation evidence outstanding |
| [pack] Issuer status | issuer, declarationKey, track, issuerEvent, observedAt, effectiveAt?, code, amount?, proofRef | [core] Match exact issuer and target. No inferred closure from missing rows, portal alerts or payment |
| [pack] Scroll | scheme, scrollRef, rowRef, declarationKey, sanctioned, withheld?, paid?, paymentRef? | [core] Compare net expected by payment reference to bank remainder. W if the source omits allocation detail. An exporter list is local evidence, never an issuer confirmation |

[core] Include registration, IEC, file ID, issuer, report period, schema and mapping version, row count and control totals by currency in the manifest. For declarationKey use kind, port, bill number and bill date within IEC. Resolve only exact identifiers after trimming surrounding spaces. Different punctuation or dates generate suggestions. An incomplete key keeps the row in the evidence queue. The same event arriving through a second file enriches the original, including when a bank line arrives before the scroll.

[pack] The daily bank request groups by bank account and currency. Include declaration, due date, applied IRMs and remaining invoice units. Show four independent columns for buyer debt, bank confirmation, certificate evidence and refund due. These overlap. Never add them into one cash figure. The claim workbook exports the formula inputs, excluded items with reasons, Statement 3 mapping, tax-head debit proof and acknowledgement list.

## 10. Configuration

[core] Apply [configuration precedence](/core/configuration-model/) and effective dates. These are all additional controls. Other invoice, currency, numbering, retention and period settings inherit the linked contracts. Administrators activate reviewed versions. Agents propose only.

| Layer and parameters | Default | Change authority |
|---|---|---|
| [core] check levels, stream owner, agent levels | W with I and R exceptions above, comparison until owner selected, agents off until granted | Entity administrator, supervised agent administrator for grants |
| [core] FX fallback, monetary revaluation, ambiguous cash | Last usable positive rate marked provisional or draft, carry adjusted basis, hold unmatched | Finance controller |
| [core] revenue timing, [module: trade] allocation basis | Invoice with warning on early billing, weight then explicit manual or value choice | Controller |
| [pack] language, forms, bank checklist, field maps | English with Hindi and Gujarati, invoice and carton templates, bank-neutral list, unmapped file preview | Branch lead for locale, controller for templates |
| [pack] route, match tolerances, scroll alert, due warning | LUT suggested with proof else unresolved, zero quantity and amount differences, 14 days since expected credit or validation, 30 days before due | Controller by registration or bank |
| [pack] calendar basis, recognition alerts and grouping | Local calendar months clamped to final day, explicit holiday adjustments only from dated pack. Use warehouse sale date where applicable. W for uncertain transition or account mismatches, no automatic bank closure | Compliance publisher for date logic, accountant records actual bank decisions |
| [core] Dated values · [pack] mappings for export proof and merchant clocks | Warn day 60, three months plus 15 days under SEC-EXP-R-011, 90 days under SEC-EXP-R-040 | Controller for early warning, compliance publisher for dated law |
| [core] Dated values · [pack] mappings for `fema.realisation.months`, `fema.declaration.limit`, overdue and merchanting | 9 or 12 for rupee cases from October per `S-EXP-013` and `S-EXP-014`, ₹10 lakh `S-EXP-016`, over one year and six months respectively `S-EXP-021`, `S-EXP-022` | Compliance publisher. Accountant records evidenced extensions separately |
| [core] Dated values · [pack] mappings for refund formula, debit order, limitation, recovery and `gst.refund.reclaim.months` | Filing and period versions per SEC-EXP-R-015 to SEC-EXP-R-021, two-year clock, 30 days and three months subject to exceptions | Compliance publisher, CA reviews interpretation |
| [core] Dated values · [pack] mappings for scheme rates, cap, advance licence, EPCG and relief | No guessed tariff. Use SEC-EXP-R-033 to SEC-EXP-R-039 and SEC-EXP-R-045. 15% and 18 months subject to exceptions, EPCG sixfold in six years with half due by the end of year four `S-EXP-051` `S-EXP-052`, 2.75% and ₹50 lakh yearly per pack | Compliance publisher, controller selects contract and records evidence |
| [core] Dated values · [pack] mappings for renewal, reporting groups and portal versions | IEC April to June, LUT each year, map special groups and effective dates by SEC-EXP-R-040 to SEC-EXP-R-043 and SEC-EXP-R-050 | Compliance publisher |

## 11. Volumes and performance

[pack] Size a pilot at 20 shipments per working day × 25 days × 12 = 6,000 yearly, five lines each, eight 300 kB files each, about 14.4 GB raw attachments plus indexes and history. Test a courier batch of 5,000 declarations, 2,000 advice rows and ten concurrent operators at month end. [core] Target first 100 exceptions in one second, cached scan feedback under 100 ms and an eight-hour capture queue of 500 scans per device. Capture, draft links and reprint offline. Final posting, review and portal exchange use current online grants.

[core] Measure p95 gateway through durable commit, excluding remote systems. Target under 300 ms for ten-line post and preview, under one second for projected trial balance and two for annual account drill. Sustain 1,000 documents/minute per tenant. Repeat the [architecture load test](/platform/architecture/#performance-targets) for 30 minutes with 100 same-entity writers and 100 neighbouring tenants. Report p50/95/99, error and duplicate counts, lock wait, projection age and queue drain. Compare neighbours with a no-import baseline, target at most 10% p95 regression.

## 12. Acceptance scenarios

| Test | Input | Expected |
|---|---|---|
| 1 | USD 1,000, 200 prepaid at 84, rest 85, customs 86 | AR 68,000 after application, revenue 84,800, tax basis 86,000, no advance FX |
| 2 | Rate zero and no positive source | Indeterminate draft and task, no conversion. Positive provisional 85 permits preview with W |
| 3 | Same invoice 100 units split 60 and 40, second invoice 20 joins B | A 60, B 60. Both invoices fully covered, one revenue per invoice |
| 4 | Link 110 against 100 | W, retain claimed 110, supported 100 and review excess 10 |
| 5 | August response error, September amendment validates, no scroll | Both responses visible, cash unchanged, scroll aged |
| 6 | USD 800 at 86 with 200 fee | Bank 68,600, fees 200, gain 800, AR zero. Bank status unknown |
| 7 | Bank file says B open after full application and certificate | B on paid but open queue, tagging request draft, no journal |
| 8 | Join two IRMs with different accounts | W, suggest separate worksheets, no fabricated certificate |
| 9 | Agent and user apply same 400 units from one receipt | One application. Replay returns receipt or stale diff, no duplicate gain |
| 10 | Bank line already in `J170`, then identified | Reclassify holding once. Bank movement count stays one |
| 11 | Buyer remits 950 of 1,000 with no reduction proof | Keep 50 open. No fee assumption or external closure |
| 12 | Credit run 600k × 90k / 900k, IGST balance 20k | 60k working. Debit only on evidence, 20k each head. Duplicate debit ignored |
| 13 | Adjusted turnover zero | Unknown ceiling, list inputs and allow draft. No division |
| 14 | Bank pays 1,550 against scroll rows 900 and 600 | Clear 1,500 once. Hold 50 unidentified with task. Replayed file changes nothing |
| 15 | Rejected 6,000 followed by documented recredit | Status first, restored heads only on evidence. Outstanding reduced once |
| 16 | Manual rebate 600 on expired row, later supported 650 | R manual, delta 50. Conversion to scrip produces no bank receipt |
| 17 | Deadline extended by evidenced one month | Keep original and extended dates. Recompute repayment task from extension |
| 18 | Late correction of locked March by ordinary clerk | First open date, March link, older filed row and journals untouched |
| 19 | Change fee after preview or revoke CA branch | 409 stale on changed input, 403 or hidden 404 after revocation, no effects |
| 20 | Two offline scans sync after crash under same origin | One attachment relationship. Preserve conflicting content for resolution |
| 21 | Year-end USD 500 falls from 85 to 84, later settles at 84 with carry | Loss 500 at close and zero additional settlement loss |
| 22 | Cost 5,000, weights 3 and 2, then revised bill +500 | Analytical shares 3,300 and 2,200. Only adjustment 500 enters expense |
| 23 | Claim of 90,000 first proposed without portal evidence, later actual debit received | Draft has no GL effect. Actual debit changes tax assets once even if bank confirmation is late |
| 24 | Two branches request annual relief from the same IEC with 100 remaining and 80 each | Serialize pool. Only 100 eligible in aggregate, remaining 60 shown for review, no duplicate benefit |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Evidence shares | P0 | Imports and job work also need many-to-many proof and late corrections. |
| [core] [Settlement matching](/core/external-subledgers/#settlement-matching) · Bank and scroll status | P0 | IT exporters and government suppliers receive pooled credits and need proof of closure. |
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Attribution in two currencies | P0 | Service exports and import bills need split attribution without settling the debt twice. |
| [core] [Refund and currency variants](/core/posting-rule-catalogue/#refund-and-currency-variants) · J112.1 to J112.5 and J114.1 | P0 | Other zero-rated suppliers and service exporters need traced tax and FX clearing. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Claim snapshots | P0 | SEZ suppliers and other refund applicants need reproducible exclusions. |
| [module: trade] [Loads and service costs](/modules/trade/#loads-and-service-costs) · Outbound cost splits | P1 | Importers and distributors also split loads and need actual margin. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Obligations and utilisation | P1 | Import licences, conditional grants and commodity hedges need traceable use and expiry. |
| [core] [Refund and currency variants](/core/posting-rule-catalogue/#refund-and-currency-variants) · Incentives, cover and FX | P1 | Importers and manufacturers need the same relief, insurance and treasury entries. |

## 14. Not verified and open questions

- The points left open on the [exporters pack](/sectors/exporters-of-goods/#not-verified-and-open-questions) also bind this build, chiefly the pre-October 2026 due dates, re-import relief and the entity's own hedge policy (needs adviser).
- The Statement 3 upload layout, proof of portal cancellation, each AD bank's file format and the right to fetch customs, DGFT or EDPMS status need a real account, and split currencies, old amendments and a negative scroll should be tested on redacted files (needs live access).
- Willingness to switch, how common pooled credits are, staff language and monthly load have no reliable public evidence (needs user research).
