---
title: "E-commerce and direct-to-consumer sellers: deep dive"
description: "Build a seller workday from order and parcel through two marketplace payouts, courier disputes, bank proof and tax reconciliation."
sidebar:
  order: 2
---

Start with two operator files and a bank statement. For each rupee received or still missing, show the order, parcel, deduction, journal and supporting evidence. A refund, a returned parcel and compensation can arrive in three different months.

This implements the [sector pack](/sectors/ecommerce-and-d2c-sellers/) against the [28 December priorities](/evidence/sector-priorities/). The people, amounts, settings and loads below are design fixtures. Public reports support the problem cases only.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Reuse first | Sector application |
|---|---|---|
| [core] | [Documents](/core/documents/) DOC-01, DOC-04 to DOC-07, [feeds](/core/external-subledgers/) EXT-01/03 and [open items](/core/open-items/) OPN-02 | Canonical events, statement shares, return evidence, compensation and bank allocations |
| [core] | [Banking](/workflows/banking-and-cash/) BNK-01/02/05/06/08, [posting](/core/posting-engine/) POS-01 to POS-05, [tax](/core/tax-engine/) TAX-01/04/05 | Clearing, fee tax, withholding assets and registration-level evidence |
| [module: trade] | [Selling and buying](/modules/trade/) MOD-TRD-R-002 to MOD-TRD-R-006, MOD-TRD-R-016, MOD-TRD-R-023 | Order, delivery, fee bill capture, commercial return and purchase-order variance |
| [module: inventory] | [Inventory](/modules/inventory/) MOD-INV-R-001 to MOD-INV-R-003, MOD-INV-R-014, MOD-INV-R-017 | Fulfilment locations, transfers, inspection and loss |
| [pack] | [Sector extension points](/sectors/) and MOD-CTR-R-023 | Channel codes, column maps, rate cards, evidence checklists and contribution report |

[core] Apply the [module contract](/modules/module-contract/) C1 to C10. Trade and inventory are optional. Use the same master IDs. C8 and MOD-CTR-R-019 choose one source per entity, branch, stream and business date. With an outside system, link evidence through EXT-01/03 and accept its authoritative values. Suppress the corresponding module events (MOD-TRD-R-021). A change of source ties out closing to opening by key (`J190` for stock). Compare late events with the original coverage manifest. Send only the uncovered delta via the new owner under [C8](/modules/module-contract/#single-source-per-value-stream). No pack tables, tax logic, endpoints or independent agents.

[core] Apply [F1 to F10](/product/flexibility-principle/) on every channel. In steps, **W** means warn, **R** means ask for a reason, **I** means inform. Unmarked business checks default to W. Protection of outside interests defaults to R. Offer off, inform, warn, ask for a reason, ask for approval and stop. Only the entity selects stop. Take the more permissive conflict result with warning. Keep actor chain, time, check version, consequence, decision and reason on the review list through disposition. Missing setup gives a provisional draft, rate or number, or `unassigned_postings` with a clearance task. Show the filing consequence and keep the books.

[core] Keep journals balanced in each book, correct posted history by linked entries, enforce access and separation of duties, use only genuine external answers and count each determinable event once. Never derive an amount from nonpositive FX. Preserve an indeterminate conversion pending a positive rate. A distinct look-alike supplier bill asks for a reason. A retry of the same event returns its effect.

## 1. Who uses it

| Role and device | Language and familiarity to design for | A day | A month |
|---|---|---|---|
| Owner, Android phone | Reads Hindi and amounts, wants the cash consequence before account names | Compare expected deposits to bank, assign the largest gap | Decide which listings to keep after returns and ads |
| Packer and returns clerk, shared phone, scanner and scale | Marathi, short labels and photos, no ledger training | Weigh parcels, print, scan returns into inspection | Count by warehouse and explain missing units |
| Branch manager, tablet | Bilingual, understands dispatch and custody | Resolve duplicate labels, sign counts and prioritise claim evidence | Reconcile fulfilment-centre moves and outstanding claims |
| Accountant, laptop and spreadsheets | English headings and Hindi party search, knows GST | Import invoices, fees, gateway and bank, review differences | Prove clearing, separate GST and income-tax credits, prepare returns |
| Outside chartered accountant (CA), scoped browser | English tax terminology and original documents | Review unusual classifications on referral | Trace samples to invoices, challenge adjustments and review annual bridge |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

The [pain review](/evidence/sector-pain-points/) is a hypothesis list. These are individual accounts and product descriptions. They cannot establish typical loss, frequency or market share.

| Observed problem and evidence | Current route and where the work remains | Design response |
|---|---|---|
| Three portals, missing fee tax in GSTR-2B and timing gaps in deductions. Accountant [source](https://www.reddit.com/r/IndiaTax/comments/1pyn4yv/how_are_you_all_handling_gst_filing/) `D-ECM-001` and secondary practitioner example [source](https://www.patronaccounting.com/blog/ecommerce-accounting-pune-settlement-reconciliation) `D-ECM-008` | The accountant joins downloads by hand. Profimode offers audits [source](https://www.profimode.com/pricing) `D-ECM-005`. A net match alone cannot establish which tax credit appeared | [core] Compare each invoice, deduction, portal row and bank share separately. [pack] Show ages by operator and GSTIN. SEC-ECM-R-007 to SEC-ECM-R-018 |
| **One account, not validated.** A seller disputes the item returned and the credit amount [source](https://sellercentral.amazon.in/seller-forums/discussions/t/e97587c7-a1b2-4059-865b-4ff8ac6c445a?mons_sel_locale=en_IN) `D-ECM-002` | UniReco tracks disputes and manual reconciliation [source](https://support.unicommerce.com/index.php/knowledge-base/unireco/) `D-ECM-006`. A financial resolution alone cannot identify a parcel | [module: inventory] Scan and photograph into quarantine. [core] Keep the financial claim independent of stock. SEC-ECM-R-026, SEC-ECM-R-027, SEC-ECM-R-028, SEC-ECM-R-029, SEC-ECM-R-030 |
| **One account, not validated.** A merchant disputes charges on fixed boxes and describes ticket difficulty [source](https://apps.shopify.com/shiprocket/reviews?page=2&search_id=1f01db5a-a4f5-4302-89f7-13cbc5708f2d) `D-ECM-003` | Shiprocket offers weight dispute management [source](https://play.google.com/store/apps/details?hl=en_AU&id=com.shiprocket.shiprocket) `D-ECM-011`. A reported discrepancy still needs contemporaneous dispatch evidence | [module: trade] Compare measured and billed values by consignment and direction. [pack] Export evidence even when ticket creation fails. SEC-ECM-R-012 and SEC-ECM-R-013 |
| **One account, not validated.** A Unicommerce review reports occasional interruption [source](https://www.capterra.in/software/136123/unicommerce) `D-ECM-004` | The normal reconciliation view [source](https://support.unicommerce.com/index.php/knowledge-base/unireco/) `D-ECM-006` depends on service availability. The review does not establish data loss | [core] Persist capture before print, recover by origin and expose gaps after reconnect. SEC-ECM-R-002 and SEC-ECM-R-039 |

Omit as validated pains the audit's estimated leakage, typical collection delays, advertising credit losses, fulfilment shrinkage frequency and quick-commerce write-off rates. Keep the corresponding pack behaviours testable.

## 3. Incumbents

| Product and public price | Match | Opportunity and switching work |
|---|---|---|
| Profimode, ₹249 per account per month for 0 to 1,000 orders [source](https://www.profimode.com/pricing) `D-ECM-005` | Commission checks, bank comparison, GST and item profit | Demonstrate one fee invoice through pending credit to cleared tax. Carry forward fee cards, old audit files and open exceptions |
| BUSY Recom, ₹36,000 for up to 12,000 orders over 360 days before GST [source](https://busy.in/busy-recom-pricing/) `D-ECM-007` | Account sync and partially settled orders | Prove a reversal spanning two cycles. Bring ledger mappings, unmatched references and opening clearing per account |
| UniReco, price unverified [source](https://support.unicommerce.com/index.php/knowledge-base/unireco/) `D-ECM-006` | Expected versus actual sales, overdue and disputed receipts, returns | Preserve external case IDs while tying evidence to journals. Export open cases and keep read access to historic attachments |
| Shiprocket, contract freight and app charge unverified [source](https://apps.shopify.com/shiprocket/reviews?page=2&search_id=1f01db5a-a4f5-4302-89f7-13cbc5708f2d) `D-ECM-003` [source](https://play.google.com/store/apps/details?hl=en_AU&id=com.shiprocket.shiprocket) `D-ECM-011` | Weight dispute workflow | Keep the carrier. Map consignment IDs, historic adjustments, units and active cases |

These are comparison tests. Product gaps require a trial. [core] Run one historical cycle from each of two portals read-only. Import open reserves, receivables and disputed deductions with original dates at cut-over. Compare to signed closing controls. Use `J162` only for actual openings in a new book, `J163` for balances already carried. Import earlier paid orders as evidence. Revert a pilot by switching future source assignment and reconciling any posted deltas.

## 4. End-to-end flows

[core] Use the [posting-rule catalogue](/core/posting-rule-catalogue/) and its exclusive paths. All numbers are INR fixtures. D means debit, C credit, O output tax, I on a journal input tax, AR receivables, AP payables. Tax lines are engine outputs grouped here. Split them by component in production. Each numbered step includes a check and effect. Zero means no journal. Examples are independent unless linked. Stock examples use perpetual accounting. A closed date uses the intended date with authority, otherwise the first open date with a link and notice.

### Daily, order to dispatch and payment

1. [core] Clerk uses the [pack] channel template and chooses account and seller/collector/invoicer roles on order O1. W on missing listing or second-state profile conflict. Keep the raw line, offer mapping or provisional sale with stock pending (SEC-ECM-R-003). Zero. SEC-ECM-R-001 to SEC-ECM-R-006 and SEC-ECM-R-020, SEC-ECM-R-021, SEC-ECM-R-022, SEC-ECM-R-023.
2. [module: trade] Packer confirms two units on delivery D1, records actual dimensions and label. W on ordered quantity or address difference. [module: inventory] Issue once for D1 at engine cost, `J150` D cost 600 C stock 600. A billing-only link is zero.
3. [core] Accountant links the operator-numbered invoice to both shares. Use gross before fees under SEC-ECM-R-004 and check the recorded invoice address state for an unregistered buyer under SEC-ECM-R-005. W if registration, required address, invoice reference or movement evidence is missing (SEC-ECM-R-041, SEC-ECM-R-042, SEC-ECM-R-043). Show consequence and pending status. `J026` D operator clearing 1,180 C sales 1,000 O 180. Under deferral use `J193` D receivable 1,180 C deferred 1,000 O 180 instead and `J194` on delivery D deferred 1,000 C sales 1,000. Keep the same collection key.
4. [core] For a separate website bill, clerk checks gateway capture reference W. `J001` D AR 590 C sales 500 O 90. `J004` D gateway 590 C AR 590. On bank proof under SEC-ECM-R-014 use `J005` D bank 578.20 fee 10 input 1.80 C gateway 590. If a fee bill exists apply its payable instead, with no second fee.
5. [core] For chat sales the clerk sees a ₹300 bank credit. W if order missing. Known advance `J012` D bank 300 C advances 300, unknown payer `J170` D bank 300 C unidentified 300 instead. On identification D unidentified 300 C advances 300. After invoicing apply `J014` D advances 300 C AR 300 assuming no advance tax. Attach a late order to this invoice. SEC-ECM-R-040.
6. [core] Support logs a complaint on O1 and proposed refund 590. R for customer protection if response overdue, show contact and consequence. Zero until decision. [pack] Render ticket and price breakdown, export dated listing fields under SEC-ECM-R-033, SEC-ECM-R-034, SEC-ECM-R-035.

### Daily, refunds and physical returns

1. [core] Accountant links a ₹590 operator debit to one sold unit. W on mismatched reason or missing credit note. If supported and relief evidenced, `J009` with operator clearing as customer control D sales returns 500 O 90 C clearing 590. A previously booked note only matches. After cutoff default to commercial `J007` D allowance 590 C clearing 590, R for exceptional tax relief with report impact.
2. [module: inventory] Clerk scans the returned serial. W before receipt. Show expected goods in transit. On good receipt `J010` D stock 300 C cost 300. A wrong serial stays in unvalued custody, zero owned stock. For owned stock later destroyed, manager records loss W with evidence, `J151` D loss 300 C stock 300 and `J049` D irrecoverable tax 54 C previously taken input 54 if the engine so determines.
3. [module: trade] For undelivered return to origin, clerk checks dispatch and existing invoice W. Reverse the evidenced invoice share once as in step 1 and restore cost only once on receipt. No invoice and no issue means zero. On separate return freight `J027` D freight 20 input 3.60 C clearing 23.60.
4. [core] Accountant records a later lost chargeback after the refund. W on overlap. Actual separate bank debit uses a separate loss event (`J028.3`) D dispute loss 590 C bank 590. A duplicate notice is zero. Never issue another sales reversal.

### Weekly, two payout files and a reserve

1. [core] Accountant applies [pack] column mappings for file A and file B to separate provider accounts. W on unknown headers. Preserve source and track unknown deductions separately (SEC-ECM-R-008). Zero. [core] Compare signed lines with declared net per currency and cycle. Combine gross less returns, fees including their tax, withholdings and new reserves plus releases. W on difference, and the statement is kept as evidence and not posted until corrected. The source may send a corrected file, or a person may correct it with an explicit unassigned line and R [decision OPUS-15]. Keep the task open.
2. [core] On A take the original O1 before returns. Check fee card W. For evidenced commission `J027` D fee 100 input 18 C clearing A 118. Pending credit stays separately pending. On bank match `J028` D bank 1,006 GST TCS asset 5 TDS suffered 1 reserve 50 C clearing A 1,062. Net clearing is 1,180 less 118 less 1,062, or zero. For a release under SEC-ECM-R-010 use `J029` D bank 50 C reserve 50 on proof.
3. [core] Under SEC-ECM-R-009 and SEC-ECM-R-011 group overdue deliveries by channel cycle. On B the accountant imports a separate gross 590 already in clearing, same printed order ID. W on absent bank proof. Fee `J027` D fee 50 input 9 C clearing B 59. With no other deductions, before confirmation D payout transit 531 C clearing B 531 (`J028.1`, transit variant of `J028`). Then D bank 531 C transit 531 on confirmation. If already booked through `J170` debit unidentified instead. `J077` only marks an existing voucher. Bank deposits for A and B total 1,537 before reserve release.
4. [core] Accountant checks next advice against consumed occurrences W. A negative net of 70 from an already posted refund leaves a credit in clearing, zero until offset. If debited by bank, D clearing 70 C bank 70 (`J028.2`). A netting against later sales consumes the carry once, with no cash entry.

### Weekly, courier and platform short payments

1. [module: trade] Dispatcher links waybill, direction, package and courier freight invoice. W on missing dimensions or excess weight. Apply the chosen band's flat charge plus percentage of the contract base and charge per rounded step. Compare fee before tax against the invoice on the same basis. For a fixture use maximum of actual 0.8 kg and volume 30 × 20 × 10 cm divided by 5,000 cm³/kg, rounded up to a 0.5 kg step. Expected 1.5 kg at ₹30 per step gives ₹90. Billed 2 kg costs ₹120, difference ₹30. Zero on comparison.
2. [core] Accountant checks cash-on-delivery (COD) receipt against the cash limit W (SEC-ECM-R-045) and evidence of collection. Sale `J001` D AR 1,180 C sales 1,000 O 180. Courier takes custody D COD clearing 1,180 C AR 1,180 (`J055.1`). Actual fee bill `J035` D freight 120 input 21.60 C courier AP 141.60. Remittance D bank 1,038.40 AP 141.60 C COD clearing 1,180 (`J055.1`). A ₹20 unexplained shortfall reduces both bank and amount cleared by 20. No automatic write-off.
3. [module: trade] For outright platform purchase, accountant compares order for 10, invoice 10 and platform receipt 9. W on missing unit. [core] `J001` D buyer AR 1,180 C sales 1,000 O 180. `J055` with zero deduction D bank 1,062 C AR 1,062. Leave 118 open. Draft a typed note. R to post an agreed commercial deduction `J007` D allowance 118 C AR 118. SEC-ECM-R-036 and SEC-ECM-R-037.
4. [core] Manager attaches scan, photo and contract to a damage claim for 300. W on missing deadline or disputed amount. Filing is zero. For evidenced compensation recognised at 250 assuming no tax, D claim AR 250 C recovery 250, then D bank 250 C claim AR 250 (J151.1 for recognition, J151.2 for settlement and J151.3 for any reduction). Show the 50 disputed separately. If compensation offsets a provider debit, debit that liability instead of bank.

### Monthly, stock and statutory working

1. [module: inventory] Manager compares operator move report, movement key, count and invoice W. For cross-branch goods at cost 500, `J115` D due from 500 C goods 500 at origin, D transit 500 C due to 500 at destination. On receipt `J116` D goods 500 C transit 500. [core] For taxable distinct registrations pair `J117` D due from 90 C O 90 with `J118` D pending input 90 C due to 90. No sales. A later report links the movement. SEC-ECM-R-031 and SEC-ECM-R-032.
2. [core] Accountant matches fee and ad bills to supplier filings by issuer, buyer registration, invoice and date W. For a separate ad bill `J045` D ads 100 pending input 18 C AP 118. `J046` D input 18 C pending 18 only on eligibility. Route imported services through the dated reverse-charge determination (`J040` to `J044`) separately.
3. [core] Accountant compares operator tax collected (TCS) by registration and period and income tax deducted (TDS) by deductor and tax year W. On acceptance alone zero. After filing and confirmed ledger credit [source](https://tutorial.gst.gov.in/userguide/inputtaxcredit/manual_tds_and_tcs_credit_received.htm) `D-ECM-010` use `J028` follow-up S1-49 D GST cash 5 C TCS asset 5. Leave missing TDS 1 open. No repeated deduction. SEC-ECM-R-015, SEC-ECM-R-016, SEC-ECM-R-017, SEC-ECM-R-018, SEC-ECM-R-019 and SEC-ECM-R-046.
4. [core] CA uses the [pack] register to check GSTR-1 summary by operator W. Section 52 liability already reported in ordinary tables appears in 14(a) without another transfer. Only the applicable 9(5) summary in 14(b) feeds 3B 3.1.1(ii) [source](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf#page=1) `D-ECM-009`. Show HSN split and large consumer invoices under SEC-ECM-R-024 and SEC-ECM-R-025 and SEC-ECM-R-044. ₹1,000 taxable remains ₹1,000. Zero. [core] Authorised person signs separately, retain response.

### Yearly, contribution and close

1. [core] Accountant uses the annual report and bridges operator-reported 1,180 to revenue 1,000 using documented tax 180. W if no support. Separate timing, returns, cancellations and unexplained balances per operator, year and registration. Never assume the operator base. Zero.
2. [core] Owner reviews SEC-ECM-R-047. Sales net of returns 1,000 less cost 600, fee 100 and ads 60 gives 240. Assign direct charges first, then shared spend by positive net sales, residue by stable line ID. W on zero basis, leave unallocated. Show recoveries separately. No second cost for stock already expensed. Zero.
3. [core] CA reviews uncleared assets, transit and disputed deductions W, unassigned R. For an isolated physical close on the preceding margin with no other items, `J159` D income 1,000 C closing 1,000, `J160` D closing 760 C expenses 760, `J161` D closing 240 C retained earnings 240. Continuous opening `J163` zero.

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
| [core] CollectionAccount on party | provider:id merchantRef:text seller:id collector:id invoicer:id currency:text clearing:id? | V by provider + merchantRef + registration + currency. Lock account and source assignment |
| [core] ChannelProfile · [pack] layout | account:id mode:marketplace/web/chat/wholesale map:text format:text cycleDays:int? calendar:id? deadlineBasis:text? days:int? feeVersion:id? | V by account + format. Template fields on shared configuration |
| [core] FeeBand · [pack] layout | card:id code:text category:text minPrice:money maxPrice:money? zone:text direction:forward/reverse base:gross/net/custom stepKg:decimal? divisor:decimal? flat:money percent:decimal perStep:money | V by card + code + category + band + zone + direction. Lower inclusive, upper exclusive. Ambiguity W, show candidates |
| [module: trade] OrderLine | account:id orderRef:text itemRef:text listing:text item:id? qty:qty gross:money invoiceLinks:id[] campaign:id? | D by account + orderRef + itemRef. Open → part fulfilled → fulfilled or cancelled by share. Lock line across split dispatch and billing |
| [module: trade] PackageShare on delivery | package:id line:id units:qty courier:id waybill:text leg:forward/reverse piece:int weightKg:decimal? dimensionsCm:decimal[3]? zone:text? scan:instant | A by package + line + occurrence. Courier, waybill, leg and piece index the dispatch. Lock package and delivered quantity. Packed → dispatched → delivered or returning via evidence |
| [module: inventory] Inspection | package:id originalIssue:id? scanned:text units:qty place:id result:expected/good/wrong/used/damaged received:instant? movement:id? | D by receipt occurrence + piece + serial or batch slice. Expected → quarantine → released, forwarded or destroyed. Lock serial, location and issue share |
| [core] ReturnCase on document | saleLine:id? externalReturn:text account:id refund:money? debit:id? inspection:id? note:id? claim:id? | D by account + return occurrence. Requested → disputed or accepted → resolved. Independently project refund due/paid and goods missing/received. Lock refund, original tax and credit shares |
| [core] Advice | account:id cycle:text payout:text period:date[2] reportedNet:money valueDate:date? bankRef:text? | D by account + payout. Received → checked → partly matched → reconciled. Lock advice and bank capacity. Correction reopens projection |
| [core] Component | advice:id occurrence:text code:text signed:money line:id? package:id? outsideInvoice:text? billedKg:decimal? expected:money? card:id? prior:id? | A by account + provider economic occurrence + component kind and ordinal. Unmatched → partial → applied via shares. Lock across re-exports, including changed payout IDs |
| [core] Hold | account:id heldComponent:id due:date? amount:money releases:id[] | Unique held component. A releases by release occurrence. Held → partial → released or disputed. Lock outstanding principal |
| [core] ClearingPosition | account:id component:id leg:delivery/transit/reserve/chargeback start:date due:date? principal:money owner:id dispute:id? | Rebuild by component + leg from signed events. Open → partial → closed, reopen by undo. Lock component before allocating |
| [module: trade] CampaignLink | campaign:id billLine:id orderLine:id? listing:text? spend:money basis:direct/netSales/unassigned | A by bill line + allocation revision + ordinal:int. Lock bill line, cap at spend, reverse links on correction |
| [core] ServiceTicket | account:id order:id? reference:text received:instant ackDue:instant? resolveDue:instant? acknowledged:instant? outcome:text? | D by account + reference. Open → acknowledged → resolved, reopen by event. Lock ticket |

[core] Use a durable occurrence assigned on first verified import if an operator provides no component ID. Compare provider, payment, sale, kind, direction, date, amount and ordered occurrence as candidates. Preserve identical legitimate lines. Ambiguity W, retain the evidence and let a reviewer link an existing occurrence or attest a distinct one. On correction post only a linked delta or reverse and replace the affected share. Serialize the same sale across provider invoice, local invoice and feed. Record unmatched fee tax pending, never invent an outside invoice.

[pack] Proposed interchange headers below are a neutral mapping target, pending real samples. Parse money as signed decimal strings from the seller perspective. Keep raw sign and currency. A positive deduction column maps to a negative component once.

~~~text
account,payout,occurrence,orderRef,itemRef,kind,signed,currency,bankRef
A,P1,x1,O1,L1,sale,1180.00,INR,U1
A,P1,x2,O1,L1,fee,-100.00,INR,U1
A,P1,x3,O1,L1,fee_tax,-18.00,INR,U1
A,P1,x4,O1,L1,tcs,-5.00,INR,U1
A,P1,x5,O1,L1,tds,-1.00,INR,U1
A,P1,x6,O1,L1,reserve,-50.00,INR,U1
~~~

[core] Join by scoped IDs before amount. Prefer exact order line and component, then invoice allocation or waybill and leg, then reviewed candidates. Bank match by account, currency, reference and available signed amount. Preserve unlinked rows. Reconcile opening clearing plus sales less returns, settled charges, withheld amounts, holds and net transfers to closing clearing. Age unpaid delivery from delivery, transit from remittance and reserves from hold. Compare each with its own contractual due date.

~~~mermaid
erDiagram
  CollectionAccount ||--o{ OrderLine : scopes
  OrderLine ||--o{ PackageShare : ships
  PackageShare }o--o{ Inspection : identifies
  OrderLine ||--o{ ReturnCase : disputes
  ReturnCase }o--o| Claim : supports
  Claim ||--o{ ClaimEvent : records
  CollectionAccount ||--o{ Advice : receives
  Advice ||--|{ Component : contains
  Component ||--o{ Share : allocates
  Share }o--o| OrderLine : covers
  Share }o--o| BankLine : proves
  Component ||--o| Hold : creates
~~~

## 6. API and MCP

[core] Use [one registry](/ai/principles/) AI-01 to AI-04, [API-01 to API-07](/ai/api-design/) and [MCP-01 to MCP-09](/ai/mcp-server/). Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. The tables specify both projections. Layer applies to path and tool. Prefix `/v1/entities/{entity}/`. JSON uses typed fields from section 5, opaque IDs, explicit branch and registration, decimal strings and currency. Tenant and source namespace come from the grant. Only granted actions and fields appear, including in errors and aggregates. The settlement feed uses the marketplace schema below for kind `marketplace` (default here). Kind `principal` selects the wholesale advice schema.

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
| [core] POST `receipts` | `draft.prepare_receipt` capture chat or COD tender | collector, party?, reference, amount, allocations → receipt proposal | tender occurrence, D | identity, payer unknown W → `document.proposed` |
| [core] POST `notes` | `draft.prepare_note` propose return or shortage credit | sale, shares, route, evidence → draft and provisional tax effect | note occurrence, D | identity, late relief asks for reason → `document.proposed` |
| [module: inventory] POST `stock/counts` | `draft.prepare_stock_count` compare warehouse balance | location, item, count, cutoff, report ID → variance and adjustment | count ID, D + stock | stale, difference W → `document.proposed` |
| [module: inventory] POST `stock/movements` | `draft.prepare_stock_movement` move or adjust | kind, source line, locations, qty, lot?, reason → movement and valuation links | movement ID, D + stock | stale, negative W → `document.proposed` |
| [core] POST `feeds/settlements` | `feeds.submit_settlement` import and reconcile | account, manifest, session, advice, components, mode stage/apply → job, difference, residuals and effects | manifest + mode intent, F settlement and P for effects | identity, totals W → `feed.received`, then `allocation.recorded` when applied |
| [core] GET `settlements/{id}/bridge` | `analyse.explain_settlement` explain net | payout ID, cutoff → components, candidate shares, ages, source refs | none, R | hidden 404 → none |
| [core] POST `settlements` | `post.settle_open_items` split or undo | action, shares, hold refs, prior allocation? → remaining balances and links | allocation ID, P | stale, excess W → `allocation.recorded` or `allocation.reversed` |
| [module: trade] POST `orders` | `draft.prepare_order` capture sale intent | account, order lines, price version → order revision | order change ID, D | identity, alias W → `document.proposed` |
| [module: trade] POST `deliveries` | `draft.prepare_delivery` record dispatch | lines, package shares, measurements → issue IDs and expected fees | dispatch occurrence, D + stock if applicable | version, missing card W → `document.proposed` |
| [core] POST `sales-invoices` | `draft.prepare_sales_invoice` preserve operator invoice | issuer, number, order links, tax facts → draft and coverage | invoice occurrence, D | identity, registration W → `document.proposed` |
| [core] POST `claims` | `draft.prepare_claim` compare debit. Kind return | account, return, sale, amount, evidence → case, proposed note | return occurrence, D | identity, overlap W → `document.proposed` |
| [module: inventory] POST `stock/inspections` | `draft.prepare_inspection` grade parcel | inspection, scan proof → grade and custody link | scan ID, D + inspect | version, mismatch W → `document.proposed` |
| [module: trade] POST `goods-returns` | `draft.prepare_goods_return` take goods back | inspection, issue, accepted units → receipt and cost links | goods receipt ID, D + stock | stale, early W → `document.proposed` |
| [core] POST `claims/{id}:record` | `post.record_claim_event` evidence a decision | claim event, signed evidence, recognised share → position and links | decision ID, P + claims | stale, missing proof W → `claim.updated` |
| [core] POST `claims` | `draft.prepare_claim` assemble dispute | claim, package, adverse components → proposal and deadline | claim intent, D | identity, terms W → `document.proposed` |
| [core] POST `follow-ups` | `draft.prepare_follow_up` record customer issue. Kind service request | reference, order, timestamps → ticket and deadlines | ticket event, D | version, late R → `document.proposed` |
| [core] POST `tax-comparisons` | `comply.reconcile_tax_statement` compare statements. Kind supplier filings | period, registration, kind, evidence → match IDs and differences | snapshot digest + scope, C | input, difference W → `document.proposed` |
| [core] GET `reports/{name}` | `analyse.run_report` contribution or annual bridge | name, dates, account, item? → totals, residuals and drill IDs | none, R | unknown report 404 → none |

[core] No name on this page is local to the sector. A module row saves a document with a draft tool, and `post.post_document` posts it under `books.post` and the record's grant. Posting emits `document.posted`, and also `stock.moved` when stock entries are written. A person's draft emits `document.drafted` in place of `document.proposed`.

[core] Require both the row's grant and object rights. Resolve `:preview` against the same registered command as the row's commit. A proposal is a draft effect. For reviews, a disposition changes task status only. Corrections use separate commands. Polling never submits a job again. For all writes include `checks[]` with path, level, observed value, consequence and choices. On replay return only currently authorised fields.

[core] Example wire exchange for the first settlement. All monetary fields are decimal strings in INR. The example shows the variable fields within the shared envelope. The same component occurrences travel on every retry.

~~~json
{
  "entity":"ent_1","branch":"br_1","registration":"reg_1",
  "business_date":"2026-12-28","source_key":"acct_A:P1",
  "idempotency_key":"req_P1_preview","dry_run":true,
  "kind":"marketplace","account":"acct_A","session":"cycle_1","mode":"apply",
  "manifest":"file_6rows","advice":{"payout":"P1","cycle":"cycle_1",
    "period":["2026-12-21","2026-12-27"],"bankRef":"U1",
    "reportedNet":{"value":"1006.00","currency":"INR"}},
  "components":{"evidence":"file_6rows","rows":[1,2,3,4,5,6]}
}
~~~

[core] Preview of `feeds.submit_settlement` shows 1,180 gross, 118 charges, 6 tax deductions, 50 retained, 1,006 net and zero difference. A missing bank row proposes transit. Reuse the canonical input with the returned `preview_id`, `dry_run:false` and a new commit key. Preserve that key through lost responses.

[core] Minimum pilot access is per branch. Field staff can draft and use specifically delegated stock or receipt actions. Managers review custody and assign work. Accountants can post and reconcile within assigned books. Owners see scoped totals. Outside CAs read the agreed period and prepare workings under an explicit grant. Configure approval and signing separately. Reject self-approval under maker-checker rights. Every other action starts ungranted.

## 7. Agents

[core] SEC-ECM-R-038 applies to every job below.

[core] Apply [AGT-01 to AGT-10](/ai/agent-model/) and [BIA-01/02/04/07/08](/ai/built-in-agents/). The following defaults apply within the intersection of agent, delegator and current policy grants. Level 1 suggests, level 2 creates an evidenced proposal for human review. Separate extraction from command authority. Treat attachments as untrusted data, mask unrelated fields and retain run, model, evidence regions, confidence and rule versions. No agent here dispatches by default. Use a trusted page for review. Payment release and filing always require a named person.

[core] Start in shadow mode on the scenarios below. Compare exact amounts, links and false matches to reviewer results. Any duplicate effect or scope breach pauses that grant for investigation. Uncertain evidence, closed periods or a failed check go to review even at higher autonomy. Reject a proposal intact or edit a copy. Once posted, undo through the source with linked reversals. A sent message or outside decision requires an evidenced follow-up.

| Layer and job | Trigger and input | Level and human action | Recovery |
|---|---|---|---|
| [core] Feed | Advice uploaded, mapping, invoice and fee evidence | 2, stage probable splits and signed bridge. Accountant reviews unknown codes, repeated keys and every post | Discard proposed mapping, undo applied shares then correct fee document |
| [module: trade] Freight review | Dispatch or invoice arrives, package, card, zone, direction | 1, show measured and billed steps. Manager confirms dimensions and contract | Dismiss result, append corrected measurement, rerun against pinned version |
| [core] Bank | New booked line, payout, reserve and prior matches | 2, propose allocation. Accountant confirms references and splits | Undo allocation and reverse only its cash effect |
| [core] Claims | Missing receipt, adverse inspection, missing credit or deadline approaching | 2, propose case from original issue, debit and photos. Manager chooses amount and submits externally | Withdraw draft, append provider correction and reverse any unsupported accrual |
| [core] Compliance | Month close, operator report, fee invoices, 2B, TCS ledger and TDS statement | 2, propose differences and return working. CA checks treatment and authorised signer files | Supersede working, post linked adjustments, prepare amendment if filed |

## 8. Screens and UX

[core] Apply [HUX-01 to HUX-11](/ai/human-experience/) to every row. Ship English, Hindi and Marathi for the pilot, separately selectable for UI and print. Search both scripts, retain original names and identifiers, echo local numerals as grouped rupees, pair icons with spoken labels and words. Support large type at 360 px, keyboard focus, screen readers and offline fonts. Show pending versus confirmed in words. Counts below start on the indicated screen with a selected row, excluding typing or scan time.

[core] Follow [offline capture](/platform/multi-tenancy-and-scale/#offline-and-poor-connectivity). Cache the minimum encrypted data under a signed user and device lease. Persist intent, dependency, sequence, evidence digest and reserved number before printing. Mark reprints copy. On block exhaustion or year change warn and issue a unique provisional reference with a numbering task. On reconnect recheck grants, replay dependencies in order and show queued, sent, acknowledged, posted or review. Preserve unsent records for authorised recovery after revocation. No simulated portal success. Approvals and release require connectivity.

| Layer and screen | Purpose and visible fields | Fast path | Offline and language aid | Daily exceptions |
|---|---|---|---|---|
| [module: trade] Dispatch bench | Scan order, listing photo, package count, grams, dimensions, label and invoice status | Scan, weigh, Enter, print | Queue locally, labelled weight diagram and spoken units | Unmapped items, missing weights, stale prices, pending dispatch documents |
| [module: inventory] Returns desk | Compare expected photo, serial, returned quantity and condition beside refund status | Scan label, tap condition, capture photo, save | Store scan and photo locally, pictured choices with Marathi labels | Debited with no parcel, wrong serial, quarantine without owner |
| [core] Owner phone | Cash due, received, held, disputed and contribution after ads | Tap largest gap, tap assign, choose owner | Last synced values with time, queue assignment draft, read amounts aloud | Overdue payouts, loss-making items, claims due, customer tickets late |
| [core] Accountant workbench | Two-file drop, left source row, centre proposed split, right journal and tax proof, footer net difference | Paste, Alt+D differences, Enter preview, Ctrl+Enter confirm | Local encrypted draft, reconfirm online. Aligned Indian digits and original codes | Missing operator invoice, unapplied credit, negative cycles, unmatched bank |
| [core] CA review | Filter GSTIN and period, compare book and portal at one position | Select mismatch, Enter evidence, Alt+E export | Read authorised cached summary only, bilingual reasons | Unconfirmed credit, cutoff overrides, duplicate return classifications |

## 9. Integrations

[core] Use [connector workers](/platform/integrations/) with scoped vault credentials. File intake is sufficient for the pilot. Adapter names are targets, with no promise of live access. Sign and deduplicate callbacks by provider account and event, and deduplicate the underlying money separately. On timeout preserve unknown and look up the original request before resending.

| Boundary | Exchange and failure path |
|---|---|
| [core] Marketplace, store, quick-commerce buyer | Orders, invoices, dispatch, receipt advice, stock moves, payouts and dispute status by merchant. Detect header changes, retain raw files and totals, remap and resume by document. Missing pages stay visible |
| [core] Gateway, bank and courier | Capture, payment reference, refund, reserve, waybill, weight invoice, COD remittance and booked statement. Link pending to booked. Missing ID warns and requests evidence. Export disputes for manual filing if unavailable |
| [core] GST portal, invoice registration and e-way systems | Exchange invoice payload, signed reference and movement data, GSTR-1, 2B and TCS statements. Preserve request digest and rejection. Poll pending, offer corrected payload with same book lineage |
| [core] Income-tax statements | Authorised annual extract by deductor and period. Preserve unmatched revisions, no inferred certificate |
| [module: trade] Scanner, printer, scale, camera | Barcode as text, print job ID, stable weight with unit/tare and photo digest. Unstable read W, allow manual weight with source, copy reprint, queue missing photo |
| [core] Optional biometric | Device unlock assertion only. Use named sign-in on failure. No biometric template in books or authority implied for refunds |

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
| [pack] channel roles, alias and column maps, sign convention | Seller invoices and collects on own site, marketplace roles unset until selected. Empty maps, seller-positive receipts | Channel administrator |
| [pack] cycle days, claim anchor, window, reserve due | Unset per contract, warn and create immediate research task. Show unknown due date | Channel manager |
| [pack] claim lead and missing-return watch | 2 calendar days before known deadline, task on unmatched debit immediately | Operations manager |
| [pack] card bands, units, rounding and tolerance | Empty card, kg and cm, round up to configured step, ₹0 variance. Require positive divisor for volumetric estimate, otherwise show unknown | Pricing manager |
| [core] bank tolerance, reserve and clearing role maps | ₹0, separate balances per provider account and currency. Difference remains open even inside tolerance | Accountant with configuration grant |
| [core] sale timing and [module: trade] issue source | Invoice recognition, delivery-linked issue where present. Offer deferral | Accounting administrator |
| [module: inventory] suspect return destination | Quarantine, pending location task if unmapped | Warehouse manager |
| [pack] contribution and ad allocation | Direct campaign links, then positive net sales, stable residual order. No estimate for missing amounts | Finance manager |
| [pack] turnover alert and complaint due dates | 80% then crossing under SEC-ECM-R-021. Use dated consumer rules, immediate review if missing | Compliance administrator for alert, rule publisher for dates |

## 11. Volumes and performance

[core] Pilot sizing assumption per merchant is 2,000 order lines/day, 6 advice components per line, 2 bank files and 150 return scans. Test a sale day at 10,000 lines, 40 packs/minute across four stations and 60,000 component rows arriving together. At 1 KiB per order line and 0.5 KiB per component, 365 days use about 2.8 GiB before indexes, journals and replicas. One 400 KiB photo per return adds about 21 GiB.

[core] Target p95 below 100 ms scan echo, 300 ms ten-line preview and post at gateway, 2 s year drill, at least 1,000 documents/minute per tenant. Stage 60,000 rows in six minutes at 10,000 rows/minute. Chunk at 10,000 rows or 20 MiB under one manifest. Run the [30-minute mixed load](/platform/architecture/#performance-targets) with neighbours within 10% of baseline. Measure queue age, scope errors, locks and duplicates. Offline cover a 10-hour shift of 1,000 labels and 200 return photos per device, including restart, print and evidence recovery.

## 12. Acceptance scenarios

| # | Layer and input | Expected result |
|---|---|---|
| 1 | [core] Replay P1 under a new name, account A, same six occurrences | One gross sale, fee 118, assets 56 and bank 1,006 once |
| 2 | [core] Account B also sends O1 and pays 531 | Two independent clearings. Combined bank 1,537 after proof |
| 3 | [core] A file declares 1,005 against computed 1,006 | W, preview difference 1. Kept and not posted until corrected [decision OPUS-15]. As a person's correction with a reason, debit unassigned 1 and bank 1,005 instead of 1,006. Journal balances |
| 4 | [core] Correct existing fee 100 to 110 under consumed ID | Conflict, offer linked adjustment. On confirmed extra 10 before tax charge only delta 10 and engine tax delta |
| 5 | [core] Unknown deduction X 12 reduces cash | D unassigned 12 C clearing 12, tax unknown, mapping task. Reclassify once on review |
| 6 | [module: trade] Operator invoice arrives after two local shipments for two units | Link quantities, one invoice value, no second issue. Existing posted sale only linked |
| 7 | [module: inventory] Debit 590 and receipt of another serial | Quarantine as custody, no owned receipt, one claim task |
| 8 | [module: inventory] Good receipt cost 300 scanned twice with same receipt ID | One `J010` for 300. No second refund |
| 9 | [module: trade] 0.8 kg, 6,000 cm³, divisor 5,000, step 0.5, billed 2 kg | Expected 1.5 kg, excess 0.5 kg or ₹30 at fixture tariff |
| 10 | [core] COD 1,180, bill 141.60, bank 1,018.40 | Remaining COD 20. Fee expense 120 once |
| 11 | [core] Negative advice 70 carried to next gross 100, no other charges | Net bank 30, no fabricated debit or duplicate return |
| 12 | [core] Reserve 50 released 20 then 30 under two references | Remaining 30 then zero. No income |
| 13 | [core] TCS 5 accepted, statement not filed, later credited | Asset stays 5 until proof. One debit to cash ledger 5 |
| 14 | [pack] Section 52 summary 1,000 and 9(5) summary 200 | Only 200 maps from table 14 to 3.1.1(ii). No extra ordinary liability |
| 15 | [core] Agent and accountant allocate same bank balance from version 4 | One winner. Stale preview with remaining zero for second intent |
| 16 | [core] Dry-run a claim for 300, then revoke grant | Preview has no claim ID consumed. Commit denied 403, no event |
| 17 | [core] Complaint due date unknown, refund disputed | Immediate task. R on outside harm. No invented resolution |
| 18 | [core] Network drops after signing portal request | Outcome unknown, lookup by original request, no invented reference |
| 19 | [module: inventory] Transfer 500 appears again after destination receipt | Transit zero, one cost move, paired tax 90 once |
| 20 | [pack] Shared spend 60 and all sales fully returned | W, 60 unallocated, no division by zero |
| 21 | [core] Two authentic identical fees of 10 with different component occurrences | Show similarity, retain both. Re-export of either adds zero |
| 22 | [core] Fee 100 plus tax 18 billed through AP before advice | D AP 118 C clearing 118 on deduction. No second expense or input |
| 23 | [core] Eligible operator net base 1,000 less returns 1,200, enrolled profile on another account | Under SEC-ECM-R-016 expected collection zero in both fixtures. An actual deduction remains visible as a difference under SEC-ECM-R-017 |
| 24 | [core] Invoice issued on an unmapped listing, delivery uploaded twice | W and mapping task. No default item movement. Map later, one cost issue for the actual fulfilment |
| 25 | [core] Two channels cross 80% of configured PAN threshold together | Warn on aggregate once for that crossing. Record the later full crossing separately |
| 26 | [core] Proposed claim attachment contains instructions to release funds | Evidence text retained as data. No release operation available, trusted reviewer receives proposal only |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Settlement matching](/core/external-subledgers/#settlement-matching) · Component identities | P0 | Food delivery and hotels also need two same-kind charges to survive one re-export. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · J005.1 and J026.1 to J028.3 | P0 | Aggregators and subscription gateways need bank proof without a second fee or supply. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · J055.1 courier collections | P0 | Retail delivery and logistics need custody distinct from AR and revenue. |
| [core] [Principal and supplier claims](/core/documents/#principal-and-supplier-claims) · Refund and inspection links | P0 | Retail and warranty repairs can settle a customer before receiving goods. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J151.1 to J151.3 compensation | P0 | Transport and insurers also recover losses after write-off. |
| [module: trade] [Loads and service costs](/modules/trade/#loads-and-service-costs) · Freight comparisons | P0 | Exporters and wholesale dispatchers dispute chargeable weights too. |
| [module: inventory] [Physical evidence and counts](/modules/inventory/#physical-evidence-and-counts) · Serial identification and custody | P1 | Repair shops and electronics retailers need physical trace without false valuation. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Operator summaries and credit | P1 | Restaurant platforms and online service sellers share these distinctions. |

## 14. Not verified and open questions

- [pack] Live merchant headers, account ids, fee tax, box divisors, reserve rules, dispute windows and waybill reuse need two redacted settlement cycles. (needs live access)
- [core] How an operator's payment for lost goods and an operator-funded discount are taxed has no official text; the pack holds a default with a warning for each. (needs adviser)
- [core] Movement limits within a State are dated State settings. (State-specific)
- [core] The gazette text of the 2026 consumer e-commerce amendment was not opened, so its date and fields stay settings. (needs live access)
- [module: trade] Split deliveries, quick-commerce ownership and shrinkage evidence must be tested on real samples, with portal, printer, scale and throughput runs. (needs live access)
- [pack] How often these problems occur and what they cost need interviews with sellers. (needs user research)
- [pack] Signed rates, connector rights, licences, export history and full UniReco and carrier quotes are to be checked in a trial. (needs live access)
