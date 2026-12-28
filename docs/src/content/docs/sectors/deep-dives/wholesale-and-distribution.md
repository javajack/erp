---
title: "Wholesale trade and distribution: deep dive"
description: "Build a distributor workday from a principal export and van load through bill-wise collections, returns, claim credits and agency exit."
sidebar:
  order: 1
---

At the next shop, show the collector which bills are still open, who holds yesterday’s cash and whether a return earned credit. At the office, explain the same balances from the route sheet and a principal export.

This implements the [sector pack](/sectors/wholesale-and-distribution/) against the [28 December priorities](/evidence/sector-priorities/). The people, amounts, settings and loads below are design fixtures. Public reports support the problem cases only.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Reuse first | Sector application |
|---|---|---|
| [core] | [Documents](/core/documents/) DOC-01, DOC-04 to DOC-07, [feeds](/core/external-subledgers/) EXT-01/03 and [open items](/core/open-items/) OPN-02 | Principal source identities, cash custody, instalment allocations and recognised claim balances |
| [core] | [Banking](/workflows/banking-and-cash/) BNK-01/02/05/06/08, [posting](/core/posting-engine/) POS-01 to POS-05, [tax](/core/tax-engine/) TAX-01/04/05 | Collector cash, cheque reversals, note tax and supplier eligibility |
| [module: trade] | [Selling and buying](/modules/trade/) MOD-TRD-R-002 to MOD-TRD-R-006, MOD-TRD-R-016, MOD-TRD-R-023 | Versioned price, order, bill capture, scheme, return and principal claim |
| [module: inventory] | [Inventory](/modules/inventory/) MOD-INV-R-001 to MOD-INV-R-003, MOD-INV-R-014, MOD-INV-R-017 | Vehicle locations, lots, counts and inspection |
| [pack] | [Sector extension points](/sectors/) and MOD-CTR-R-023 | Beat names, route sheet and principal column maps, scheme terms, slip and margin report |

[core] Apply the [module contract](/modules/module-contract/) C1 to C10. Trade and inventory are optional. Use the same master IDs. C8 and MOD-CTR-R-019 choose one source per entity, branch, stream and business date. With an outside system, link evidence through EXT-01/03 and accept its authoritative values. Suppress the corresponding module events (MOD-TRD-R-021). A change of source ties out closing to opening by key (`J190` for stock). Compare late events with the original coverage manifest. Send only the uncovered delta via the new owner under [C8](/modules/module-contract/#single-source-per-value-stream). No pack tables, tax logic, endpoints or independent agents.

[core] Apply [F1 to F10](/product/flexibility-principle/) on every channel. In steps, **W** means warn, **R** means ask for a reason, **I** means inform. Unmarked business checks default to W. Protection of outside interests defaults to R. Offer off, inform, warn, ask for a reason, ask for approval and stop. Only the entity selects stop. Take the more permissive conflict result with warning. Keep actor chain, time, check version, consequence, decision and reason on the review list through disposition. Missing setup gives a provisional draft, rate or number, or `unassigned_postings` with a clearance task. Show the filing consequence and keep the books.

[core] Keep journals balanced in each book, correct posted history by linked entries, enforce access and separation of duties, use only genuine external answers and count each determinable event once. Never derive an amount from nonpositive FX. Preserve an indeterminate conversion pending a positive rate. A distinct look-alike supplier bill asks for a reason. A retry of the same event returns its effect.

## 1. Who uses it

| Role and device | Language and familiarity to design for | A day | A month |
|---|---|---|---|
| Owner, Android phone | Reads Hindi, thinks in rupees and days of credit | Decide on the next supply, see cash with collectors | Review each agency's capital, discounts and unpaid claims |
| Field salesperson, shared low-cost phone and printer | Marathi, familiar pack names, limited typing | Load a beat, visit outlets, issue receipts and return custody | Confirm old promises, collect signed statements and return damaged batches |
| Godown and counter clerk, scanner and keyboard | Bilingual, recognises brand, pack and MRP | Receive cases, check free pieces, invoice and count the van | Count expiry stock and reconcile custody by principal |
| Branch manager, tablet | Reads English scheme sheets and local notes | Witness handovers, review credit overrides and shortages | Reconcile trip adjustments, dealer disputes and principal acknowledgements |
| Accountant, laptop | Spreadsheet fluent, English tax vocabulary | Import distributor management system (DMS) files, match bank and cheque evidence | Split credit notes, prove input tax and supplier ageing |
| Outside chartered accountant (CA), scoped browser | Needs original bill text, calculations and audit links | Review exceptional import, agency or note treatment on referral | Review filing evidence, unpaid supplier tests and year-end adjustments |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

The [pain review](/evidence/sector-pain-points/) includes estimates. Treat each public voice as an example to reproduce. The distributor's allegation about disputed credits is unadjudicated.

| Observed problem | Current method and remaining difficulty | Design response |
|---|---|---|
| **One account, not validated.** A confectionery wholesaler describes multiple payments and a new order before the prior debt clears [source](https://www.reddit.com/r/StartUpIndia/comments/1h2p53b) `D-WHL-001` | Collection tools and reminders [source](https://margcompusoft.com/eorder-salesman-order-app.html) `D-WHL-007` [source](https://www.distiqoai.com/pricing) `D-WHL-008` can prompt a visit. An aggregate balance hides which instalment the retailer contests | [core] Show bill, original due date, visit, promise and receipt shares before quoting. SEC-WHL-R-006 and SEC-WHL-R-015 |
| **One account, not validated.** A distributor describes unresolved claims after a billing intermediary changed and disputed credits across ledgers [source](https://www.reddit.com/r/IndiaBusiness/comments/1j1o5vp) `D-WHL-002` | Scheme and claim records exist in distribution software (`08-085`). An intermediary statement alone cannot prove a principal discharged the same claim | [module: trade] Track the legal debtor and source principal separately. [core] Consume the approved share once, keep ambiguous credits open. SEC-WHL-R-027 and SEC-WHL-R-028 and SEC-WHL-R-052 |
| Termination leaves stock takeover and dealer dues unsettled in one account [source](https://www.reddit.com/r/IndiaBusiness/comments/1wz11v4/lifetime_earning_of_5_cr_stuck_need_advice_from/) `D-WHL-003`. AICPDF recommends explicit exit and stock terms [source](https://aicpdf.com/wp-content/uploads/2025/05/AICPDF-Distributor-Terms-of-Engagement-Agreement.pdf#page=1) `D-WHL-004` | A stock register and collection list [source](https://www.distiqoai.com/pricing) `D-WHL-008` describe exposure. They do not constitute a takeover agreement | [pack] Separate principal exit schedule by title, quantity, dealer exposure and signed decisions. SEC-WHL-R-030 and SEC-WHL-R-053 |
| **One account each, not validated.** An eOrder user reports losing access to an offline order on send. Another questions rate conversion and sharing [source](https://play.google.com/store/apps/details?hl=en_IN&id=com.marg.newmargorder) `D-WHL-005` | Mobile order capture, batch detail and rates are advertised [source](https://margcompusoft.com/eorder-salesman-order-app.html) `D-WHL-007`. A field user still needs a recoverable local copy and an exact unit basis | [module: trade] Persist the priced unit and provide an outlet copy before sync. SEC-WHL-R-001 and SEC-WHL-R-002 and SEC-WHL-R-007 |
| **One account, not validated.** Marg reviewers describe both easy inventory and difficulty getting assistance [source](https://www.capterra.in/software/151832/erp-software-9) `D-WHL-006` | A support call may be needed to recover a stuck action. The account does not measure service quality | [core] Provide receipt lookup, replay state and a redacted diagnostic export. SEC-WHL-R-051 and SEC-WHL-R-052 |

No verified time estimate for DMS re-entry, loss rate for claims, typical dishonour frequency, cost of tied-up money or evidence that every principal uses a compulsory portal. These remain design hypotheses. The association proposes terms. Actual agreements supply the dates.

## 3. Incumbents

| Offer and price evidence | Strength to match | Comparison test and migration cost |
|---|---|---|
| Marg eOrder bundle including eBilling, eDelivery and eRetail, ₹5,550 yearly plus GST for two salespeople [source](https://margcompusoft.com/eorder-salesman-order-app.html) `D-WHL-007` | Rate, batch, order and outstanding reminders | Recover a priced order after battery loss. Move outlet aliases, pack conversions, device identities and outstanding slips. Verify desktop licence separately |
| BUSY Standard ₹16,500 displayed [source](https://busy.in/pricing/) `D-WHL-009`, billing term unconfirmed | Billing, accounts, GST upload | Rebuild the split of a receipt after a bounced cheque. Import original due dates, unapplied receipts, instruments and return links |
| Distiqo Distribution OS Starter ₹999/month and Growth ₹2,100/month excluding GST at advertised launch terms [source](https://www.distiqoai.com/pricing) `D-WHL-008` | Schemes, van loading and collection, Growth routes | Test a short handover alongside a disputed principal note. Re-map routes, item keys, credit policies and claim openings. Verify availability first |
| Principal DMS and route sheet, contract cost unknown | Keep principal document numbers and evidence from existing workflow | Start beside it. Obtain example exports and resolve document aliases, units, revisions and missing identifiers before cut-over |

[core] Rehearse a complete route and statement read-only. Reconcile signed control totals by party, bill, principal, lot, custodian and cheque state. In new books use `J162` for opening balances and `J189` for opening stock with its control excluded from duplicate opening lines. Existing balances use `J163`. Keep pre-cutover receipts and credits as history. A rollback changes future source assignment, with linked corrections for posted differences.

## 4. End-to-end flows

[core] Use the [posting-rule catalogue](/core/posting-rule-catalogue/) and its exclusive paths. All numbers are INR fixtures. D means debit, C credit, O output tax, I on a journal input tax, AR receivables, AP payables. Tax lines are engine outputs grouped here. Split them by component in production. Each numbered step includes a check and effect. Zero means no journal. Examples are independent unless linked. Stock examples use perpetual accounting. A closed date uses the intended date with authority, otherwise the first open date with a link and notice.

### Daily, principal export to stocked goods

1. [module: trade] Accountant chooses the [pack] principal column map and file role. W if units or headings changed. Stage order, invoice, credit and claim rows by occurrence, zero. [module: trade] Compare purchase order for 10 cases of 12 with 120 pieces on the bill. Highlight only differences including batches, expiry, free units, price and tax. R for similar supplier bill, link actual replay. SEC-WHL-R-001, SEC-WHL-R-002, SEC-WHL-R-003, SEC-WHL-R-004, SEC-WHL-R-005 and SEC-WHL-R-052.
2. [module: trade] Clerk receives 120 at 50 into godown. W for short shelf life or quantity. `J033` D inventory 6,000 C unbilled accrual 6,000. [core] Accountant posts matched bill `J034` D accrual 6,000 input 300 C principal AP 6,300. A combined receipt bill uses `J032` D inventory 6,000 input 300 C AP 6,300 instead.
3. [core] Accountant checks cumulative seller purchases, advance deductions and earlier payment W. On a separate fixture with engine deduction 10, `J053` D AP 10 C withholding payable 10. On authorised remittance `J054` D AP 6,290 C bank 6,290. Advance withholding already taken applies once. A refund after return carries a pending adjustment to the next qualifying purchase, replacement does not. SEC-WHL-R-031 and SEC-WHL-R-032.

### Daily, beat to invoice

1. [module: trade] Salesperson opens outlet, checks ₹5,000 due plus ₹2,100 proposed against ₹6,000 limit W. Show overdue bills, order commitments and pending cheques before credit decision. Record promise, override and priced order, zero. Replace converted order exposure by billed exposure. SEC-WHL-R-006 and SEC-WHL-R-007 and MOD-TRD-R-018.
2. [module: inventory] Clerk loads 24 units at cost 50 into a vehicle location on a challan. W for missing movement details. When stock accounts differ `J184` D vehicle stock 1,200 C godown 1,200. Same account quantity transfer zero GL. [core] Check each consignment and state W before dispatch (SEC-WHL-R-011). Consolidate only issued movement references (SEC-WHL-R-012). Keep invoice registration pending offline (SEC-WHL-R-010). SEC-WHL-R-008 to SEC-WHL-R-013 and SEC-WHL-R-050.
3. [module: trade] Clerk sells 20 pieces plus 2 under a funded offer. Check eligibility and unit conversion W. Assume list 2,200, invoice discount 200 and engine tax 100 for the bundle. [core] `J006` D retailer AR 2,100 C sales 2,000 O 100. [module: inventory] `J150` D cost 1,100 C van stock 1,100 for all 22. Keep free quantity linked to the scheme, no second sale.
4. [module: trade] For a separate approval consignment, manager checks agreed date and statutory clock W. `J164` D approval stock 500 C goods 500. On return reverse 500. On acceptance instead issue `J150` D cost 500 C approval stock 500 and `J001` D AR 840 C sales 800 O 40. SEC-WHL-R-014.

### Daily, receipt to deposit and trip close

1. [core] Collector records ₹1,000 cash for retailer R on the prior ₹5,000, split bill A 600 and bill B 4,400. W on cash limit, collector limit or over-allocation. Against A apply 600 and B 400. D collector cash 1,000 C AR 1,000 (`J055.1` under BNK-06, S3-30). B stays 4,000 on its original due date. Print bill shares and remaining due including the new invoice, 6,100. SEC-WHL-R-015 and SEC-WHL-R-020 and SEC-WHL-R-021.
2. [core] Collector and cashier sign for ₹970. W on closing short, shown on the owner's daily list [decision OPUS-12]. D till 970 C collector cash 970 (`J065.1` for S3-30). Keep 30 with collector pending evidence. If counted short, `J198` D shortage 30 C collector cash 30. On evidenced personal recovery decision R, D staff receivable 30 C shortage 30 (`J198.1`). Never book both an advance and a loss for the same gap.
3. [core] Cashier deposits 970 and confirms statement W on unmatched slip. `J065` D transit 970 C till 970. `J066` D bank 970 C transit 970 on bank proof. `J077` links later repeat, zero.
4. [module: inventory] Branch manager closes load 24 less 22 sold less 1 returned to godown equals 1 expected on van. `J184` D godown 50 C vehicle 50. Actual zero, W and the owner's daily list [decision OPUS-12]. On confirmed count `J185` D adjustment 50 C vehicle 50. Separately attribute evidenced recovery as in step 2 against adjustment. [module: trade] Attach an unresolved difference to close, W before next trip. Append a linked adjustment when evidence arrives after close. SEC-WHL-R-009.
5. [core] For a separate UPI receipt clerk checks reference W. No party, `J170` D bank 400 C unidentified 400. When confirmed D unidentified 400 C AR 400. Provider capture pending settlement uses `J004` D clearing 400 C AR 400 then `J005` D bank 400 C clearing 400 in a zero-fee case. A payer handle alone suggests only. Excess known payment goes to advance `J012` and is applied once by `J014`.

### Weekly, cheques and promises

1. [core] Accountant logs a ₹1,500 post-dated cheque for B, `J074` memo, zero. W on early presentation, show original ageing. At accepted presentation `J075` D cheque collection 1,500 C AR 1,500. An ordinary cheque uses `J071` instead.
2. [core] Accountant matches result W. If cleared `J072` D bank 1,500 C cheque collection 1,500. If unpaid before clearance `J073` D AR 1,500 C cheque collection 1,500 and undo only the instrument's shares. If returned after clearance D AR 1,500 C bank 1,500 (`J073.1`, S33 variant). Charge `J070` D bank charges 50 C bank 50 assuming no tax. No automatic legal dispatch. SEC-WHL-R-016, SEC-WHL-R-017, SEC-WHL-R-018.
3. [core] Manager reviews broken promises and notice dates W. Propose contractual late fee, zero. In the receipt-based fixture `J169` D bank 105 C late fee 100 O 5 on collection. SEC-WHL-R-019.

### Weekly, returns and supplier claims

1. [module: trade] Clerk records one actual return against a retailer bill. W on unlinked batch or excess. [core] If supported, `J009` D returns 100 O 5 C AR 105. [module: inventory] `J010` D quarantine stock 50 C cost 50 on owned receipt. Mark expiry, preserve condition. No automatic supplier credit.
2. [module: trade] Accountant chooses supplier-note route W. Ship after billing `J191` D return clearing 50 C stock 50. On supplier confirmation `J036` D AP 52.50 C return clearing 50 input reversal 2.50. Alternative fresh supply at approved value uses `J001` and `J150` like a sale. Destruction instead uses `J151` D loss 50 C stock 50 and `J049` D tax cost 2.50 C prior input 2.50 if applicable. SEC-WHL-R-030. The same routes apply to goods other than medicines (`S-LGS-071`).
3. [module: trade] Manager freezes stock at a new price notice. For 40 eligible pieces and a ₹5 fall propose claim A 200. Add scheme claim B 120 from separate eligible lines. Check funding and deadline W, overlapping claim R. Tracking zero. Under evidenced accrual for unsold stock D claims 320 C charge clearing 320 (`J037.1` for S2-20), `J187` D charge clearing 320 C stock 320. Revalue sold shares through `J186`. SEC-WHL-R-027 and SEC-WHL-R-028.
4. [core] Accountant allocates a financial note 300. Principal identifies only A 180 and B 100. W on unallocated 20. Assuming the entire note reduces AP, D AP 300 C claims 280 unapplied principal credits 20 (`J037.2`). Show claims outstanding A 20 and B 20. Under J037.3 identify the 20 as B, D unapplied 20 C claims 20. No second AP reduction. If A finally fails, R to reverse its remaining accrual by J037.4 D charge clearing 20 C claims 20 and `J187` D stock 20 C charge clearing 20 for goods still held. With tracking only, recognise confirmed discounts directly using `J037` and `J187`, no phantom receivable.
5. [core] For a defined promotion service accountant checks classification W. `J002` D principal AR 1,050 C service 1,000 O 50. Keep separate from supplier rebate. SEC-WHL-R-029.

### Monthly, notes and return working

1. [core] Accountant checks discount date, route and cutoff W. Commercial concession `J007` D rebates 4,200 C AR 4,200. If the same gross concession qualifies later, `J008` D O 200 C rebates 200. Rejection after relief reverses only 200 while concession stands. Acceptance in IMS clears the provisional state under SEC-WHL-R-023. It does not show how much the buyer reversed [source](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf#page=4) `D-WHL-010`, so keep any evidence of credit actually availed. See practitioner discussion of financial notes [source](https://cajournal.icai.org/article-details/legal-framework-for-post-supply-adjustments-under-the-gst-regime) `D-WHL-011`, secondary. SEC-WHL-R-022, SEC-WHL-R-023, SEC-WHL-R-024, SEC-WHL-R-025, SEC-WHL-R-026.
2. [core] Accountant compares purchase register, supplier statement and Invoice Management System (IMS) records by supplier, recipient, note, year and component. W on mismatch. On qualifying supplier reduction of unsold stock `J037` D AP 105 C charge clearing 100 input 5, then `J187` D charge clearing 100 C stock 100. Record actual reversal separately from full face tax, check previously reversed shares. Match without reposting.
3. [core] CA reviews payment age and filing failures W. For unpaid bill fixture `J047` D reclaimable 50 interest 3 C unused input 50 interest payable 3. On payment and eligibility `J048` D input 50 C reclaimable 50. For separate supplier default `J174` D reclaimable 30 C GST payable 30. Exclude the same 50. Test utilisation cap and benefit, scrap and withholding classifications W via the India pack. Authorised person signs, zero for preparing. SEC-WHL-R-035 and SEC-WHL-R-036 and SEC-WHL-R-041 and SEC-WHL-R-047, SEC-WHL-R-048, SEC-WHL-R-049.
4. [core] Accountant reviews an eligible scrap invoice with a separately determined collection of 20. W on missing declaration evidence. `J057` D AR 20 C collection payable 20 in addition to the goods invoice. For a dealer benefit, W before release without required deduction. If an evidenced cash benefit of 1,000 has withholding 100, D promotion 1,000 C bank 900 withholding payable 100 (`J053.1` for the direct benefit). Keep goods-in-kind and gross-up decisions in the tax trace.

### Monthly or on shipment, agency and imports

1. [module: trade] Manager checks agency title, invoicer, commission and del credere terms R where client money affected. Record 10 principal units in third-party custody, zero owned value. [core] Agent accountant records principal statement `J023` D bank 10,000 C principal payable 10,000. Earned fee `J024` D principal payable 590 C commission 500 O 90. Authorised human remits `J025` D principal payable 9,410 C bank 9,410. SEC-WHL-R-042, SEC-WHL-R-043, SEC-WHL-R-044, SEC-WHL-R-045, SEC-WHL-R-046.
2. [core] Import accountant matches supplier contract, bill of entry, duty components, due date and bank reference W. `J032` D goods 8,000 C foreign AP 8,000. `J173` D charge clearing 800 eligible input 1,584 C customs clearing 2,384. Pay D customs clearing 2,384 C bank 2,384. On remittance `J114` D AP 8,000 FX loss 100 C bank 8,100. Store customs, invoice and settlement rates independently.
3. [module: trade] Accountant allocates 800 duty by value `J187` D inventory 800 C charge clearing 800. Later freight `J035` D charge clearing 200 C AP 200 assuming no tax. W if allocation basis missing. `J187` D inventory 200 C charge clearing 200 and `J186` D cost 100 C inventory 100 if half sold. SEC-WHL-R-037, SEC-WHL-R-038, SEC-WHL-R-039, SEC-WHL-R-040 and MOD-TRD-R-010.

### Yearly and at agency exit

1. [module: trade] Owner freezes a principal statement at a recorded position. Verify stock title, pending takeover, unpaid dealers, recognised claims and principal payable W. Owned stock 6,000 plus dealer dues 4,000 plus recognised claims 200 less AP 3,500 gives 6,700 locked. Show unrecognised expectations outside this total. Margin 670 divided by 6,700 gives 10% for this period, not annualised. Zero. SEC-WHL-R-053.
2. [core] Accountant checks takeover proof R for goods held for others. A signed handover of consigned goods changes custody only, zero. Owned returns follow `J191` and `J036`. Agency termination alone leaves all dealer AR and unresolved claims unchanged.
3. [core] CA checks supplier activity, classification evidence, acceptance and objection dates, terms and unpaid amount W. Show the engine's disallowance working for a fixture with covered overdue principal 10,000 and interest 150 separately. Tax working is zero GL. For an evidenced statutory interest accrual (`J099.1`, compare `J099`), D interest 150 C accrual 150. SEC-WHL-R-033 and SEC-WHL-R-034.
4. [core] Accountant ties stock, open items, cash, instruments and claims to controls. R on unassigned balances. In a separate physical close example `J159` D revenue 2,000 C closing 2,000, `J160` D closing 1,100 C cost 1,100 and `J161` D closing 900 C retained earnings 900. `J163` continuous opening zero.

## 5. Data model

[core] Extend [masters](/core/master-data/) and DOC-01/04/07 by ID. The tables are the field delta. The layer on a row owns every listed field. Every record has `tenant:id entity:id id:id version:int origin:text business_date:date recorded_at:instant actor:id evidence:id[]`. Primary key is tenant, entity, id. Unique keys below include tenant and entity. Foreign IDs stay in scope. Branch and registration IDs are required on scoped facts, provisional when unresolved. All fields are required unless suffixed `?`. A list can be empty. `id` is an opaque identifier, `decimal` an exact number, `money` an exact decimal plus currency, `qty` exact decimal with unit, `date` a local day and `instant` an offset timestamp. Slash choices are enums. Unknown business facts remain in capture with raw evidence until resolved. Keep original strings, including leading zeroes.

[core] **D** uses Draft or immutable Proposed, then Submitted, Approved, Posted under DOC-01 with its rejection, cancellation, adjustment and amendment paths. Operational labels are additional projections. **V** adds `revision:int validFrom:date validTo:date?` to a dated mapping with draft → active → superseded, unique natural key plus revision, with effective interval and recorded time. Lock the natural key on activation and save the selected revision on each use. **A** means immutable appended occurrence, corrected by a linked event. The initial origin identifies a business event independently of a retry key. A version cannot create another original. Use `reverses:id?` and undo only the remaining applied share.

[core] Different documents may progress in parallel. People, imports and agents use identical expected versions. Under the [posting transaction](/platform/architecture/#posting-transaction), lock intent, permanent origin/effect, then all named resources and balances in global scope, kind and ID order, including first-use guards. Recompute after waiting. Commit allocations, document, immediate stock and money entries, exceptions, audit, receipt and outbox atomically. A changed version returns a scoped diff. Refresh and review the changed result. No last writer wins.

| Layer and record | Fields added | Unique within scope, lifecycle and additional locks |
|---|---|---|
| [core] Capture | sourceAccount:id session:text occurrence:text kind:text fileHash:text row:text mapVersion:id? rawEvidence:id canonical:id? correctionOf:id? | Source account + stream kind + session + occurrence. Received → mapped or review → linked. Lock canonical origin across file, API and device. Hash and row locate evidence only |
| [core] Claim (DOC-04, S1-78) | debtor:id owner:id cause:text terms:id? due:date? requested:money recognised:money sourceLinks:id[] | D, unique cause occurrence + debtor. Raised → acknowledged → approved or disputed/rejected → partly settled → closed. Lapse records a deadline event, later evidence may reopen. Lock claim and related source shares |
| [core] ClaimEvent | claim:id type:text amount:money externalRef:text? decisionDate:date document:id? | A by claim + decision occurrence. Sum signed approvals, accruals, settlements and write-offs separately. Lock claim. Tracking creates no receivable |
| [core] Share (OPN-02, EXT-03) | fromKind:text fromId:id toKind:text toId:id purpose:text amount:money effective:date fromVersion:int toVersion:int | A by allocation origin + ordinal:int. Lock both ends and instalments, cap each monetary purpose at remaining capacity. Evidence links consume no funds. Excess warns and stays open |
| [core] EvidenceMatch | side:text registration:id period:text bookLine:id? outsideRow:id? observed:money? expected:money? status:missing/different/confirmed supersedes:id? | A by source occurrence + comparison revision. Lock comparison pair. A correction supersedes the comparison. Correct journals separately |
| [core] Party extension | principal:id? supplierActivity:maker/service/trader/mixed/unknown udyam:text? class:text? verifiedOn:date? payerAliases:text[] | V by party. Alias can refer to several parties. Lock party for reclassification |
| [core] PrincipalProfile · [pack] layout | principal:id sourceAccount:text format:text mapping:text unitAliases:text[] termsRef:id? windowDays:int? deadlineAnchor:text? | V by principal + account + format. Dated configuration only |
| [module: trade] AgencyTerms | agreementRef:text principal:id invoicer:id debtor:id controlsGoods:bool titleOwner:id remitsTo:id feeBasis:text? delCredere:bool | V by principal + agreementRef. Lock contract and store version on transactions |
| [module: trade] PriceLine and Scheme extension | item:id customerClass:text packUnit:id baseNumerator:int baseDenominator:int list:money funder:id? scheme:id? paid:qty free:qty discount:money priceRevision:id | V for offer, A snapshot per order line + revision. Use exact positive ratios, unresolved conversion stays provisional. Lock scheme consumption and line |
| [module: trade] Notice | principal:id noticeRef:text item:id asAt:instant prior:money revised:money snapshot:text eligibleLots:id[] | D by principal + noticeRef + item. Captured → calculated → linked or disputed. Lock eligible quantity shares at recognition. Late stock facts produce deltas |
| [module: trade] Claim extension | claim:id principal:id agreement:id? scheme:id? basis:scheme/damage/expiry/price eligibleLines:id[] notice:id? eligibleQty:qty? | One extension per claim. D, lock claim, scheme, paid/free quantities and debtor. Follow ClaimEvent above |
| [core] AdviceLine | payer:id principal:id statement:text occurrence:text type:credit/debit/claim note:id? amount:money externalRef:text | A by payer + statement occurrence across exports. Unapplied → partial → matched via Share. Lock note, AP and all recognised targets |
| [module: trade] RouteSession | branch:id run:int beat:text collector:id device:id vehicleLocation:id? sheetRef:text opened:instant closed:instant? | D by branch + sheetRef + business date + run. Planned → out → counted → closed. Adjustment references original session. Lock vehicle, shift and sheet |
| [module: trade] Visit | route:id stop:int outlet:id arrived:instant order:id? promise:money? promisedFor:date? proof:id? | A by route + stop + visit occurrence. Promise open → kept, broken or revised from receipts. Lock outlet exposure at order confirmation |
| [module: inventory] LoadSlice on transfer or count | route:id location:id item:id lot:id? expiry:date? owner:id quantity:qty role:load/sold/inbound/unloaded/damaged/count transfer:id? | A by stock movement line + route role. Lock lot, owner and location. In transit → received → counted. Non-owned custody has zero owned value |
| [core] Collection on receipt | session:id? visit:id? party:id? collector:id deviceEpoch:id sequence:int tender:cash/UPI/cheque amount:money reference:text? collected:instant | D by device incarnation + sequence. Captured → posted → handed over or deposited. Lock receipt, collector and open items. Payment reference only authoritative with provider account and event |
| [core] HandIn | session:id from:id to:id submitted:money counted:money? senderProof:id receiverProof:id? deposit:id? | D by custody event. Offered → counted → signed or disputed → deposited. Lock both custodians and prior receipt shares. Distinct signatures under role grants |
| [core] Instrument | payer:id ordinal:int bankRef:text maskedNumber:text face:money instrumentDate:date presentedOn:date? originalShares:id[] outcomeRef:text? returnedOn:date? | D by receipt + instrument ordinal:int. Logged → presented → cleared or bounced, cleared → returned on new evidence. Lock original shares and bank outcome |
| [core] SupplierBill extension | agreement:id? acceptance:date? objection:date? resolution:date? supplierClassVersion:id? statutoryDue:date? commercialDue:date dutyRefs:id[] foreignDue:date? remittanceRef:text? | D by original bill identity. Lock bill and cumulative withholding bucket. Due and reversal statuses derive from events |
| [core] Note extension | route:financial/tax supply:id? priorInput:money? reversal:money? ims:unknown/pending/accepted/rejected remark:text? evidenceMatch:id? | D by issuer + note origin. Project relief proposed → evidenced → taken → restored by share. Lock tax share across statement updates |
| [module: trade] ExitSchedule · [pack] layout | agreement:id position:text cutoff:date layoutRevision:id | Saved report version by agreement + position. Derive from scoped balances. A new snapshot preserves earlier output |

[core] The supplier invoice number is a lookup field. Use source account, issuer, document type, financial year, series and stable source document ID plus line occurrence. Crosswalk the signed invoice or confirmed original across DMS, photo and manual entry. For unknown identity keep reviewable evidence. Duplicate-looking numbers ask for a reason, corrections carry the predecessor. A principal is a reporting dimension. Only the actual debtor or authorised offset can settle its liability.

[pack] Neutral pilot mapping, including two visits and a single principal note. Use exact unit aliases and keep the full original row alongside normalized values. On shared documents repeat the ID and assign a stable line number.

~~~text
route,visit,outlet,receipt,tender,amount,currency,apply
R1,V1,K1,R01,cash,1000.00,INR,A=600+B=400
R2,V2,K1,R02,cash,1000.00,INR,B=1000
principal,sourceAccount,kind,sourceId,line,amount,currency,apply
P1,X,financial_note,N7,1,300.00,INR,C1=180+C2=100
~~~

[core] For receipts propose explicit instructions first. Otherwise choose earliest due, invoice date, item ID, then instalment sequence. Show disputed and assigned balances separately. Undo each share with its original ageing. For notes compare claimant, debtor, agreement, currency and references before similarity. No evidence of offset means a pending proposal and exception, never a second settlement. Reconcile cash as opening plus receipts and paid-in less refunds, approved expenses and handovers. Reconcile physical units per owner and lot as opening plus loads and customer returns less issues, unloads and units removed for damage. A damaged unit still aboard is counted in its own bin exactly once.

~~~mermaid
erDiagram
  AgencyTerms ||--o{ Claim : governs
  Claim ||--o{ ClaimEvent : records
  AdviceLine ||--o{ Share : finances
  Claim ||--o{ Share : receives
  RouteSession ||--o{ Visit : groups
  RouteSession ||--o{ LoadSlice : reconciles
  RouteSession ||--o{ HandIn : closes
  Visit |o--o{ Collection : captures
  Collection ||--o{ Instrument : includes
  Collection ||--o{ ReceiptShare : applies
  OpenItem ||--o{ ReceiptShare : receives
~~~

[core] In the diagram ReceiptShare is Share with receipt purpose. Walk-in collections omit Visit. An outside DMS can supply the RouteSession facts as references. The session groups existing orders, movements and receipts. Routing, driver navigation and carrier scheduling remain outside inventory under [decision INV-6].

## 6. API and MCP

[core] Use [one registry](/ai/principles/) AI-01 to AI-04, [API-01 to API-07](/ai/api-design/) and [MCP-01 to MCP-09](/ai/mcp-server/). Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. The tables specify both projections. Layer applies to path and tool. Prefix `/v1/entities/{entity}/`. JSON uses typed fields from section 5, opaque IDs, explicit branch and registration, decimal strings and currency. Tenant and source namespace come from the grant. Only granted actions and fields appear, including in errors and aggregates.

[core] **GET** is read only with `as_known_on`, cursor and snapshot position. No key, simulation or event. **POST** takes `source_key`, `business_date`, fresh persistent `Idempotency-Key` per intent in the key column (`idempotency_key` in MCP), `dry_run` and affected versions via `If-Match` or bound preview. For each POST, `dry_run:true` or `:preview` returns the row's projected result, checks, missing fields, dates, tax, journal, stock, external intent, approvals, versions, expiry and `preview_id`. No number, business write, dispatch, key consumption or event. Commit with separate key and bound preview. Draft tools save proposals only. Return IDs, version, status, checks, position, trace and next action. Event names below identify committed effects, delivered after commit with ID and version. Deduplicate and recover version gaps.

[core] Recheck access before replay. Same actor chain, operation, client, scope, key and canonical request recover the first result before version checks. Different payload gives 409 `KEY_REUSED`. Same permanent occurrence across keys resolves once, conflicting content gives 409 `DUPLICATE_SOURCE_KEY` with correction path. After timeout poll `GET operations/{operation}/result` with original key or retry unchanged. 202 `OUTCOME_UNKNOWN` means reconcile before retry. Bulk work returns 202 job ID, status URL, checkpoint and per-document receipts. Resume unfinished documents under the original manifest. Never split a document across commits.

[core] In the permission column R means `books.read`, D `books.draft`, P `books.post`, C `compliance.prepare`, F the named feed grant. Apply object, action and field rights as well. In errors **stale** means 409 `STALE_PREVIEW` with changed inputs and fresh approval, **version** 412 `VERSION_MISMATCH`, **input** 422 `INPUT_INVALID` for malformed fields, **identity** conflicting origin. Business warnings return success with checks. Follow [shared errors](/ai/api-design/#errors) for reasons, approval, stop, scope, rate and retry. MCP returns structured content or `isError` with code, field, fix hints and trace. No release, signature, filing or secrets in MCP.

| Layer, method and path | MCP tool and purpose | Input → output | Intent key basis, permission | Errors or checks → event |
|---|---|---|---|---|
| [core] GET `documents/{id}` | `find.get_document` inspect lineage | id, expand → links, allowed actions, evidence refs | none, R | hidden 404 → none |
| [core] POST `documents/{id}:post` | `post.post_document` commit reviewed draft | revision, preview, decision → journal IDs and open items | document + post intent, P | stale, version → `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] POST `documents/{id}:cancel` | `post.reverse_document` undo source | revision, reason, intended date → reversals, dependent links | cancellation ID, P + reverse | stale, registered R → `document.reversed` if posted, `document.cancelled` if not |
| [core] POST `bank-lines/{id}:match` | `post.match_bank_line` prove bank cash | shares, balance versions → matched and open amounts | match ID, P | stale, ambiguous W → `bank_line.matched` |
| [core] POST `returns` | `comply.prepare_return` assemble working | period, form, comparison IDs → proposal and differences | working revision, C | input, gaps W → `document.proposed` |
| [core] POST `purchase-bills` | `draft.prepare_purchase_bill`, with [module: trade] order and receipt references when trade is on | capture, evidence, order and receipt refs → bill draft, line differences | capture intent, D | identity, similarity asks for reason → `document.proposed` |
| [module: inventory] GET `stock/balances` | `find.get_stock_balance` inspect availability | item, locations, lot?, date → qty, value, position | none, R + stock | expired snapshot 410 → none |
| [core] GET `jobs/{id}` | `find.get_job` inspect results | job ID, cursor? → checkpoint, failures, receipts | none, job read plus original grant | expired cursor 410 → none |
| [core] POST `evidence` | `draft.attach_evidence` bind proof | restricted file handle, digest, parent ID, region? → evidence ID and provenance | attachment intent, D + evidence | version, input → `evidence.attached` |
| [core] POST `feeds/statements` | `feeds.submit_statement` stage booked and pending lines. Kind bank | account, manifest, row ID, reference, value date, signed money, status → job and overlaps | manifest intent, F bank | identity, gap W → `feed.received` |
| [core] POST `documents/{id}:amend` | `draft.prepare_amendment` stage a correction | original, line shares, cause, evidence IDs, proposed delta → replacement or delta draft | correction intent, D | stale, input → `document.proposed` |
| [core] GET `exceptions` | `find.list_tasks` review daily gaps | date, owner?, status?, kind? → rows with age, amount, cause and actions | none, R | expired cursor 410 → none |
| [core] POST `exceptions/{id}:review` | `draft.review_task` assign or dispose | owner, disposition, evidence, reason? → task version, unresolved amount | review ID, D + review | version, separation 403 → `exception.reviewed` |
| [core] POST `claims` | `draft.prepare_claim` calculate eligibility. Kind price protection | notice, snapshot, terms → per-lot base and proposed claim | notice revision, D + stock read | stale, evidence W → `document.proposed` |
| [module: trade] POST `route-sessions` | `draft.prepare_route_session` add a visit or promise. Action visit | visit, due snapshot, evidence → visit ID and reminder draft | visit change ID, D + route | version, debtor mismatch W → `document.proposed` |
| [core] GET `open-items` | `find.list_open_items` show original ageing | outlet, cutoff, beat? → instalments, promises and versions | none, R | hidden 404 → none |
| [module: inventory] POST `stock/movements` | `draft.prepare_stock_movement` move or adjust | kind, source line, locations, qty, lot?, reason → movement and valuation links | movement ID, D + stock | stale, negative W → `document.proposed` |
| [core] POST `feeds/settlements` | `feeds.submit_settlement` stage advice under EXT-03 | kind `principal`, payer, principal, session, manifest, advice lines → job, mapped and outstanding rows | manifest intent, F principal | identity, totals W → `feed.received`, then `allocation.recorded` when applied |
| [module: trade] POST `route-sessions` | `draft.prepare_route_session` ingest sheet. Action open | session, visits, load refs → session ID, stops, unknowns | run ID, D + route | identity, prior short W → `document.proposed` |
| [module: trade] GET `credit-exposure` | `find.get_credit_exposure` check next supply | outlet, proposed lines, date → limit, used, open, reasons | none, R + credit | hidden 404 → none |
| [module: trade] GET `price-quotes` | `find.get_price_quote` explain offer | outlet, unit, item, qty, date → price, scheme and version | none, R + pricing | input, alias W → none |
| [module: trade] POST `orders` | `draft.prepare_order` save field order | visit, price lines, promise, versions → order and policy checks | visit order intent, D + order | stale, limit W → `document.proposed` |
| [module: trade] POST `goods-receipts` | `draft.prepare_goods_receipt` record owned goods | PO lines, paid/free, lot, quantity → receipt, accrual | receiving ID, D + stock | stale, shelf life W → `document.proposed` |
| [module: trade] POST `deliveries` | `draft.prepare_delivery` issue goods | order links, vehicle, lots, quantities → movement and billable lines | issue ID, D + stock | version, overdraw W → `document.proposed` |
| [core] POST `sales-invoices` | `draft.prepare_sales_invoice` bill goods | delivery or stock source, price, tax facts → draft | bill origin, D | identity, missing registration W → `document.proposed` |
| [core] POST `receipts` | `draft.prepare_receipt` capture collector tender | collection, instrument?, shares → draft, proposed balances and slip | device epoch + sequence, D | identity, cash limit W → `document.proposed` |
| [core] POST `settlements` | `post.settle_open_items` apply or undo | action, source, shares, previous IDs? → open amounts and undo links | allocation ID, P | stale, cap W → `allocation.recorded` or `allocation.reversed` |
| [core] POST `handovers/{id}:record` | `post.record_handover` record custody | hand-in, action, receipt shares, prior version → signed portion and gap | custody step ID, P + custody | version, self-approval 403, short W → `handover.recorded` |
| [module: inventory] POST `stock/counts` | `draft.prepare_stock_count` reconcile lots | load slices, count date, cause → variance and links | count ID, D + stock | stale, difference W → `document.proposed` |
| [module: trade] POST `route-sessions` | `draft.prepare_route_session` settle run. Action close | movement IDs, hand-ins, count position, reason? → exceptions and close revision | close intent, D + route | stale, mismatch W → `document.proposed` |
| [core] POST `bank-lines/{id}:match` | `post.match_bank_line` apply bank result. Outcome cleared or returned | action, bank evidence, dates, allocation versions → restored bills or clearance | bank outcome ID, P + banking | identity, early W → `bank_line.matched` |
| [module: trade] POST `goods-returns` | `draft.prepare_goods_return` send or receive goods | direction, original lines, lots, quantities → receipt or clearing link | movement origin, D + stock | stale, wrong lot W → `document.proposed` |
| [core] POST `claims` | `draft.prepare_claim` track or accrue. Kind principal scheme | action, claim extension, event, eligible shares → case, recognised position and due | claim step ID, D + claims | stale, overlap R → `document.proposed` |
| [core] POST `notes` | `draft.prepare_note` split principal credit | advice ID, route, shares, tax evidence → draft, residual and tax trace | note intent, D | identity, unresolved debtor W → `document.proposed` |
| [core] POST `tax-comparisons` | `comply.reconcile_tax_statement` compare 2B and IMS. Kind supplier filings | period, registration, statement, note IDs → matches, remaining credit | comparison revision, C | input, mismatch W → `document.proposed` |
| [module: trade] POST `landed-costs` | `draft.prepare_landed_cost` allocate charges | receipt IDs, assessment, amount, basis → inventory and cost deltas | assessment line intent, D + stock | stale, no basis W → `document.proposed` |
| [core] GET `reports/{name}` | `analyse.run_report` cash, ageing, capital or exit | name, dates, principal, beat? → totals, links and coverage | none, R | cursor expired 410 → none |

[core] The posting action consumes a drafted receipt or note and its initial allocations together. Later allocation commands take only the remaining balance. Offline posting uses a dependent commit intent derived from the receipt origin. If cash is certain but target balances changed, keep the receipt and offer on-account credit on refresh. The field collector cannot attest as receiving cashier. A separate human signs in the trusted client. The handover operation references that proof.

[core] No name on this page is local to the sector. A module row saves a document with a draft tool, and `post.post_document` posts it under `books.post` and the record's grant. Posting emits `document.posted`, and also `stock.moved` when stock entries are written. A person's draft emits `document.drafted` in place of `document.proposed`.

[core] Require both the row's grant and object rights. Resolve `:preview` against the same registered command as the row's commit. A proposal is a draft effect. For reviews, a disposition changes task status only. Corrections use separate commands. Polling never submits a job again. For all writes include `checks[]` with path, level, observed value, consequence and choices. On replay return only currently authorised fields.

[core] Example wire exchange for the second visit. All monetary fields are decimal strings in INR. The example shows the variable fields within the shared envelope. Use the receipt origin again when a connection drops.

~~~json
{
  "entity":"ent_1","branch":"br_1","registration":"reg_1",
  "business_date":"2026-12-28","source_key":"epoch_4:28",
  "idempotency_key":"req_visit2_preview","dry_run":true,
  "collection":{"session":"run_2","visit":"visit_2","party":"outlet_1",
    "collector":"staff_4","deviceEpoch":"epoch_4","sequence":28,
    "tender":"cash","amount":{"value":"1000.00","currency":"INR"},
    "collected":"2026-12-28T10:00:00+05:30"},
  "allocations":[{"item":"bill_B","instalment":1,"version":5,
    "amount":{"value":"1000.00","currency":"INR"}}]
}
~~~

[core] Preview of `draft.prepare_receipt` shows proposed B balance 3,000 from 4,000, new receipt 1,000 and no durable allocation. Commit the proposal with a new key, then preview and post the receipt once. Reuse the canonical input with the returned `preview_id`, `dry_run:false` and a new commit key. Preserve that key through lost responses.

[core] Minimum pilot access is per branch. Field staff can draft and use specifically delegated stock or receipt actions. Managers review custody and assign work. Accountants can post and reconcile within assigned books. Owners see scoped totals. Outside CAs read the agreed period and prepare workings under an explicit grant. Configure approval and signing separately. Reject self-approval under maker-checker rights. Every other action starts ungranted.

## 7. Agents

[core] Apply [AGT-01 to AGT-10](/ai/agent-model/) and [BIA-01/02/04/07/08](/ai/built-in-agents/). The following defaults apply within the intersection of agent, delegator and current policy grants. Level 1 suggests, level 2 creates an evidenced proposal for human review. Separate extraction from command authority. Treat attachments as untrusted data, mask unrelated fields and retain run, model, evidence regions, confidence and rule versions. No agent here dispatches by default. Use a trusted page for review. Payment release and filing always require a named person.

[core] Start in shadow mode on the scenarios below. Compare exact amounts, links and false matches to reviewer results. Any duplicate effect or scope breach pauses that grant for investigation. Uncertain evidence, closed periods or a failed check go to review even at higher autonomy. Reject a proposal intact or edit a copy. Once posted, undo through the source with linked reversals. A sent message or outside decision requires an evidenced follow-up.

| Layer and job | Trigger and input | Level and human action | Recovery |
|---|---|---|---|
| [module: trade] Intake | DMS export or supplier photo, order, receipt, aliases and rates | 2, propose bill differences including free packs. Clerk verifies unknown aliases and tax | Reject draft, correct mapping by consent, reverse and replace a posted bill |
| [core] Collections | Before visit, bill balances, promises, receipts and language preference | 1, suggest amounts and a reminder. Collector verifies payer and sends | Dismiss, correct promise by event, undo misapplied shares |
| [core] Bank | New statement, payment reference, slips and instruments | 2, propose match. Accountant verifies ambiguous payer and actual bank outcome | Unmatch, append reversal and restore exact instalments |
| [module: trade] Claim review | Price notice, expiry list or missed deadline, lots and contract | 2, suggest eligible quantities, draft claim and chase letter. Manager confirms entitlement and sends | Withdraw, issue correction and reverse unsupported accrual by share |
| [core] Note comparison | Principal note, intermediary statement and prior settlement links | 2, propose splits and residual. Accountant decides debtor, tax route and write-off | Undo applications, reverse affected credit and reapply verified shares |
| [core] Close | Run close or month end, hand-ins, counts, 2B, IMS, supplier evidence | 2, prepare differences and working. Independent cashier signs, CA reviews and human files | Supersede working, adjust closed run by linked entry and prepare amendment |

## 8. Screens and UX

[core] Apply [HUX-01 to HUX-11](/ai/human-experience/) to every row. Ship English, Hindi and Marathi for the pilot, separately selectable for UI and print. Search both scripts, retain original names and identifiers, echo local numerals as grouped rupees, pair icons with spoken labels and words. Support large type at 360 px, keyboard focus, screen readers and offline fonts. Show pending versus confirmed in words. Counts below start on the indicated screen with a selected row, excluding typing or scan time.

[core] Follow [offline capture](/platform/multi-tenancy-and-scale/#offline-and-poor-connectivity). Cache the minimum encrypted data under a signed user and device lease. Persist intent, dependency, sequence, evidence digest and reserved number before printing. Mark reprints copy. On block exhaustion or year change warn and issue a unique provisional reference with a numbering task. On reconnect recheck grants, replay dependencies in order and show queued, sent, acknowledged, posted or review. Preserve unsent records for authorised recovery after revocation. No simulated portal success. Approvals and release require connectivity.

| Layer and screen | Purpose and visible fields | Fast path | Offline and language aid | Daily exceptions |
|---|---|---|---|---|
| [module: trade] Beat phone | Visit card with last bill, due buckets, promise, price per piece and case, order and copy | Tap outlet, scan, enter cases, tap save and copy | Persist version and receipt before print. Product pictures, speak both units | Unsent visits, changed price, expired offer, credit override |
| [core] Collection phone | Tender keypad, bill ticks, before and after due, UPI or cheque status | Tap collect, enter cash, tap oldest, confirm and print | Local receipt, provisional balance, spoken amount and payer repeat-back | Duplicate-looking payment, missing slip, stale bill, cash over limit |
| [module: inventory] Load counter | Vehicle, challan, paid and free units, lot, expiry and return bins | Scan van, scan case, enter count, Enter | Cache count and label, icon plus local word for good and damaged | Lot mismatch, negative load, unresolved return |
| [core] Branch handover | Expected and declared cash, second count, evidence and deposit | Select run, type count, tap offer. Receiver independently confirms | Capture counts offline, online signature. Read variance in words | Short cash, unsigned deposit, stock shortage, next run exception |
| [core] Owner phone | Due by beat, broken promises, exposure and stock at exit | Tap principal, tap dealer, tap decision | Timestamped cached totals and local draft only. Bilingual rupees and days | Limit overrides, missed claims and unsupported staff recoveries |
| [module: trade] Accountant intake | 100-line invoice grid beside original and purchase order | Paste, Alt+D differences, Tab through mismatches, Enter preview | Local draft, sync before posting. Original and translated pack name | Repeated export, free goods, conversion, missing tax or date |
| [core] Accounting and CA desk | Receipt and note split grid, AP, IMS, tax reversal history, old and new ageing | Select credit, paste shares, Enter preview, Ctrl+Enter post with rights | Read cached working only. Local numerals with exact echo | Unallocated credit, bounced cheques, doubtful supplier class, unsupported relief |

## 9. Integrations

[core] Use [connector workers](/platform/integrations/) with vault credentials, signed callbacks, original request IDs and outcome lookup. Preserve source file, format revision and row results. Use controlled file exchange while live permissions are unknown.

| Boundary | Exchange and failure handling |
|---|---|
| [module: trade] Principal DMS or B2B marketplace | CSV, spreadsheet or authorised events for orders, bills, schemes, notes and claims. Stage unrecognised columns, keep unknown lines visible, resume independent documents. Bind overlapping API and file IDs to one original |
| [core] Bank, UPI provider and cheque statement | Booked lines, payer hint, reference, slip, return reason and value date. Compare running balances on overlap. A screenshot gives pending evidence. Query after timeout and retain unmatched cash |
| [core] GST, IRP and e-way systems | Invoice and transport payload, registration reference, signed response, e-way numbers, IMS, 2B and return working. Retain rejection and pending state, retry by original reference. No locally minted acknowledgement |
| [core] Income-tax, supplier classification and customs | Withholding statement, dated Udyam evidence, bill of entry and assessment. Use authorised downloads or manual evidence. Missing classifications warn and remain reviewable |
| [module: inventory] Scanner, scale and thermal printer | Text barcode, lot, stable weight, tare, unit, print job and device range. Warn on uncertain reading, allow manual entry. Paper failure reprints copy without new sequence |
| [core] Optional biometric and messages | Device signs local authentication assertion, fallback named login, no raw biometric storage. Approved reminder template and recipient consent, failed send queues review without repeating a receipt |

## 10. Configuration

[core] These are all local parameters. Inherit the [typed registry](/core/configuration-model/), [India tax pack](/compliance/gst/) and parent pack parameter references. Store scope, version, effective dates, editor and reason. Preview impact before activation, pin the result on each document and explain it on drill-down. Commercial dates and illustrative amounts never override statutory data.

| Layer and parameter | Default | Who changes it |
|---|---|---|
| [core] check level per rule | W, I or R as stated in the flows and F10. Unassigned balance at close R | Entity policy administrator |
| [core] source by branch, date and stream | Enabled module where selected, otherwise named feed, unresolved inputs in intake | Accounting administrator after tie-out |
| [core] statutory rates, limits, calendars, form routes | Applicable dated signed rule pack, missing gives provisional treatment and task | Authorised pack publisher, entity compliance administrator selects applicable release |
| [core] claim recognition, automatic matching | Track only, automatic settlement off | Accounting administrator |
| [core] agent levels, dispatch and samples | Section 7, dispatch off, review all proposals | Owner with delegation rights |
| [core] UI, print, offline access | English, follow UI for print, no offline grant until enrolled, proposed 12-hour lease | User, print manager and access administrator respectively |
| [pack] DMS account, column maps, pack aliases, route and slip template | Empty maps, explicit case ratios, pilot sheet above, bilingual receipt with bill split | Principal administrator and print manager |
| [core] outlet credit limits, [module: trade] order and delivery exposure | Unset per party, W on missing policy. One credit check at order, delivery and invoice | Credit manager |
| [module: trade] price list, scheme funding, payable and free units | Effective outlet class list, no scheme assumed. Missing price provisional with task | Pricing manager |
| [module: inventory] location, issue and count | Vehicle per run, base unit per item, scan lot, segregate owner and condition, quarantine returns | Warehouse manager |
| [core] receipt ordering, early cheque, cash limits | Explicit then oldest due, presentation at maturity, collector limit unset with task, statutory test from pack | Finance manager for commercial terms, statutory publisher for limits |
| [core] handover, variance and staff recovery | Separate receiver, close mismatch W with the owner's daily list [decision OPUS-12], carry unsettled custody. Confirm loss separately, no assumed personal recovery | Access administrator for duties, finance manager for treatment |
| [pack] principal deadline, reminder lead and expiry view | Deadline unknown until contract anchor and days supplied, immediate task on unknown, remind 3 days before known deadline, show next 30 days of expiries | Principal manager |
| [pack] claim and note matching tolerance | ₹0, no automatic write-off or cross-debtor netting | Finance manager |
| [core] tax relief and financial note route | Provisional until IMS acceptance or other evidence, financial after cutoff, no assumed input reversal | Tax administrator within dated pack options |
| [module: trade] landed cost and agency defaults | Allocate by value, use manual shares if zero. Title and invoicer unset pending evidence | Purchase manager and contract administrator |
| [pack] exit and return on capital | Period-end balances, recognised claims only, direct expenses only, no assumed finance rate. Optional dated funding cost on actual days/365 and route cost by visits, separate from GL | Owner with reporting rights |

## 11. Volumes and performance

[core] Size a pilot at two godowns, 12 routes × 35 visits = 420 visits/day, 300 bills with 12 lines, 450 receipts and six 100-line supplier bills. Stress 12 returning vans in 15 minutes, a 10,000-row export and 60 receipt syncs/minute. Assume 300 operating days. At 1 KiB per sales or purchase line and 2 KiB per receipt, 5,100 KiB/day gives about 1.46 GiB/year before indexes, journals and replicas. Sixty 300 KiB proofs/day add about 5.15 GiB/year.

[core] Target p95 under 100 ms key echo, 300 ms ten-line preview or post, 2 s annual drill and 1 s projected totals. Import 1,000 documents/minute per tenant. Use 10,000-row or 20 MiB chunks. Run [mixed-load targets](/platform/architecture/#performance-targets) for 30 minutes measuring p50, p95, p99, locks, sync backlog and neighbour regression within 10%. Offline test a 10-hour route with 60 stops, 120 receipts, bills, returns, photos, printing and two restarts. Recover all queued events after reconnection.

## 12. Acceptance scenarios

| # | Layer and input | Expected result |
|---|---|---|
| 1 | [module: trade] DMS bill 120 pieces also photographed as 10 cases of 12 | One confirmed origin and 120 pieces. Both evidence links retained |
| 2 | [core] Same printed bill number from another principal, different origin | Distinct bill, no collapse. Similar supplier signature asks for a reason |
| 3 | [module: trade] 20 paid and 2 free, each cost 50, price after discount 2,000 | 22 issued, cost 1,100, AR 2,100 on fixture tax, free quantity linked |
| 4 | [module: trade] Limit 6,000, open 5,000, order 2,100 | Exposure 7,100, W. Proceed and log override. On invoicing exposure still 7,100 |
| 5 | [core] A 600 and B 4,400, receive 1,000 twice on distinct visits | First leaves B 4,000 then 3,000, A zero. Subsequent retransmission changes nothing |
| 6 | [core] Allocate 800 against sole remaining 600 | W, settle 600 and hold 200 unallocated |
| 7 | [core] Human and agent both allocate B version 5 | One wins, other gets stale diff. Second independent cash receipt stays recoverable |
| 8 | [core] Receipt printed, battery removed before send | Local intent survives, same number on copy, sync once |
| 9 | [core] Submit 1,000 and second count 970 | Till 970, collector 30 until investigated. Close W, on the owner's daily list [decision OPUS-12]. Self-sign denied |
| 10 | [module: inventory] Load 24, sell 22, unload 1, count 0 | One missing, W at close [decision OPUS-12], confirmed adjustment 50 once |
| 11 | [core] PDC 1,500 allocated over two bills on presentation, bounces before clearance | Memo initially leaves debt. Restore exactly original splits and due dates, no bank principal debit |
| 12 | [core] Cheque clears then separately returned with ₹50 fee | Restore AR against bank, expense 50 once, cheque control zero |
| 13 | [core] UPI ₹400, two parties share payer alias | Unidentified 400 until evidence. Allocation reduces AR once, no repeat bank |
| 14 | [module: trade] Price cut 5 on 40 eligible units, notice replayed | One proposal 200. Zero GL on tracking |
| 15 | [core] Note 300 maps 180 to A and 100 to B | AP down 300 once. Unapplied 20. Later apply 20 to B, A remains 20 |
| 16 | [core] Same claim credit shown in intermediary and principal statements | Link second evidence to existing discharge. No second AP or income effect |
| 17 | [core] IMS accepted, actual original input nil | Record nil with evidence and no assumed reversal. Acceptance clears the provisional state. Supplier relief posts once, by the reviewed `J008` |
| 18 | [core] Rejection after ₹200 tax relief, commercial discount retained | Restore 200 only. Repeated rejection zero |
| 19 | [module: trade] Return clearing 50, supplier note 52.50 | Clear 50, reverse prior input 2.50, no second stock issue |
| 20 | [core] Same ₹50 credit flagged unpaid and supplier default | One reversal of 50. Preserve both reasons, reclaim only after eligibility |
| 21 | [module: trade] Agency exits holding 10 principal units with dealer debt 4,000 | Custody schedule 10, owned value zero for those units, debt remains 4,000 |
| 22 | [module: trade] Late freight 200 with half sold | Net inventory +100 and cost +100, charge clearing zero |
| 23 | [core] Offline invoice sync after year change, range exhausted | Provisional reference and task, intended date retained, posting under period rights, no invented IRN |
| 24 | [core] Dry-run hand-in 970 then revoke collector | No custody change in preview. Commit denied, recover original capture with authorised attribution |
| 25 | [core] ₹10,000 unpaid supplier, class mixed | Treat as covered by default when any manufacturing or service activity is registered, warn, and show the classification review with acceptance and due evidence |
| 26 | [pack] Capital 6,700 and margin 670, then zero capital in another agency | First period return 10%. Second shows undefined with amounts, no divide by zero |
| 27 | [core] Dealer benefit fixture has ₹100 withholding on ₹1,000 | Net bank ₹900 and payable ₹100. Release still requires a person |
| 28 | [core] Cash short 30 already reported in a shift feed arrives in a late route adjustment | Link to the original adjustment. No second loss or automatic staff charge |
| 29 | [module: trade] 100-line imported supplier bill with one unknown unit and a separate clean bill | Show one difference. Keep the first document intact for resolution or provisional handling. The clean bill can post independently |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Capture aliases | P0 | Agri-input and pharmaceutical distributors also receive duplicate representations and pack units. |
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Route sessions | P0 | Dairy and mobile retail need one run to reconcile dispersed orders, collections and goods. |
| [module: inventory] [Physical evidence and counts](/modules/inventory/#physical-evidence-and-counts) · Vehicle counts | P0 | Mobile sellers and consignment businesses need to separate goods still aboard from losses. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · J055.1, J065.1, J198.1 and J073.1 | P0 | Schools and field service teams also collect cash and cheques outside the office. |
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Price protection | P0 | Electronics and agri-input dealers need to prove eligibility across pricing changes. |
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Unused credit | P0 | Insurers and aggregators also send consolidated advice before detailed allocations. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J037.1 to J037.4 and J198.1 | P0 | Rebates in retail and manufacturing must reach stock or sold cost once. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Supplier credits | P1 | Retail chains and manufacturers also reconcile partial supplier credits. |
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Agency exit | P1 | Agency, consignment and franchise transitions need proof without writing off dealer debt. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J099.1 and J053.1 | P1 | Factories and franchisors also owe statutory interest or pay a benefit without a supplier invoice. |

## 14. Not verified and open questions

- [pack] Two real distributor system files, a credit note spanning principals, route slips and signed exit terms are still needed to test number reuse, shelf-life bands, takeover rights and claim clocks. (needs live access)
- [core] Whether a supplier registered only as a trader is outside the late payment rules is not decided; the default leaves it out with a warning, and a supplier with any manufacturing or service activity is treated as covered. (unsettled law)
- [core] How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the note date and warns. (needs adviser)
- [core] Movement limits within a State and mandi fees are dated State settings. (State-specific)
- [core] Whether a shortage may be recovered from an employee's wages depends on the wage law and the evidence, so recovery asks for a reason and nothing is deducted by itself. (needs adviser)
- [pack] How common these problems are, and measured times and losses, need field interviews with distributors. (needs user research)
- [pack] Current licence quotes, BUSY subscription length, Marg desktop needs, regional printouts and launch availability are to be checked in a purchasing trial. (needs live access)
- [module: trade] Whether an operator needs navigation or carrier dispatch is to be asked in interviews; the session described here only reconciles existing work. (needs user research)
