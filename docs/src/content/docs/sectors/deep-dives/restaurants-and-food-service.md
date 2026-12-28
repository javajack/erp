---
title: "Restaurants and food service: deep dive"
description: "Build offline tickets and counter billing, ingredient controls, operator settlement, ad disputes, banquet advances and outlet close for Indian food businesses."
sidebar:
  order: 4
---

Pilot one outlet with two delivery platforms. Load a week of order lines, agreed campaigns, till sessions, statements and bank credits. The owner should be able to explain the difference between gross food sales and cash, down to the order or disputed campaign. Retain the existing till during comparison. See the [sector pack](/sectors/restaurants-and-food-service/) and [priority study](/evidence/sector-priorities/).

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Reuse first | Delivery boundary |
|---|---|---|
| [core] | [Feeds](/core/external-subledgers/) EXT-02, EXT-03 and EXT-07, [open items](/core/open-items/) OPN-02, [tax engine](/core/tax-engine/) TAX-02, TAX-04 and TAX-08 | Counter summary when external, statement matching, evidence and bank clearing. One tax decision per line, SEC-RST-R-019 to SEC-RST-R-029 |
| [module: point of sale] | [Till](/modules/point-of-sale/) MOD-POS-R-001, MOD-POS-R-002, MOD-POS-R-003, MOD-POS-R-007, MOD-POS-R-010 and MOD-POS-R-011 | Optional native shifts, station tickets, service, tenders, print and recovery. SEC-RST-R-008 to SEC-RST-R-018 and SEC-RST-R-065 and SEC-RST-R-066 |
| [module: inventory] | [Movements and counts](/modules/inventory/) MOD-INV-R-017 and MOD-INV-R-020 | Unit conversion, portion issues, counts, transfers and custody, SEC-RST-R-041 to SEC-RST-R-050 |
| [module: manufacturing] | [Production](/modules/manufacturing/) MOD-MFG-R-009 and MOD-MFG-R-019 | Batch yield, sub-recipes, central kitchen work orders |
| [module: trade] | [Order links](/modules/trade/) MOD-TRD-R-005 and MOD-TRD-R-016 | Event orders, head counts, prices and royalty statements |
| [module: payroll and HR] | [Advances](/modules/payroll-and-hr/) MOD-PAY-R-009 | Approved salary recoveries. Keep tips as a separate payable |
| [pack] | [Master data](/core/master-data/) and [posting engine](/core/posting-engine/) POS-02 | Premises, menu classes, channel and scheme rows, campaign tolerances, bill, food register, dispute and margin templates |

[core] Apply [F1 to F10](/product/flexibility-principle/) to every row, screen and caller. W means warn and is the default for any unmarked business check. I means inform. R means ask for a reason, including F10 protection of outside interests. An entity can choose off, inform, warn, ask for a reason, ask for approval or stop per check. None ships at stop. Resolve conflicting checks permissively with warning. Show the consequence and alternatives. Save actor chain, time, rule snapshot, choice and reason with a reviewable exception until disposition.

[core] Missing setup uses a provisional value or `unassigned_postings` and a task. For unexplained differences beyond bounded rounding offer correction or explicit placement there at R. Keep balanced journals, corrections by new entries, access and separate duties, genuine outside answers and one count per computable event firm. Similar documents are a check, distinct identities survive. [Module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-017, MOD-CTR-R-019 and MOD-CTR-R-023 apply. Pick one owner per entity, branch, stream and date. Other feeds supply evidence. Mid-period changes or incomplete ties are R.

All `J` numbers refer to the [posting catalogue](/core/posting-rule-catalogue/). Examples are independent INR fixtures unless linked. Dr and Cr name the two sides. “None” means no journal. Pilots, personas, volumes and defaults below are design choices.

## 1. Who uses it

| Role | Device and literacy | One service day | One month |
|---|---|---|---|
| Owner | Phone, Gujarati or Hindi, prefers net rupees | Review shift differences, disputed ads and unsent orders | Compare channels after food and fees, approve supplier and franchise settlement |
| Captain and cashier | Shared tablet and keyboard, familiar item codes, mixed reading levels | Send station slips, move tables, split bills and count drawer | Resolve missing receipts and device numbers |
| Cook and store clerk | Station display, weighing scale and phone, local script and pictures | Mark prepared quantities, receive vegetables, record waste and return pans | Count ingredients by unit, reconcile transfers and update yields |
| Branch manager | Phone and till console, bilingual | Approve exceptional discounts where configured, close shift and collect cash bags | Confirm rate facts and prepare outlet variance notes |
| Accountant | Desktop, English tax codes, local supplier names | Import platform and acquirer files, allocate fees and bank cash | Match withholding, tax summaries, stock and payroll controls |
| Outside CA | Scoped browser and downloadable schedules | Review unusual liability and cancellation traces by request | Check registration and credit splits before human filing |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

| User evidence | What exists and what can go wrong | Answer |
|---|---|---|
| A Zomato operator reports chasing a pause and seeing estimated deductions `D-RST-001`. A Swiggy partner disputes permission `D-RST-002` | A statement can name the debit but leaves consent disputed. Neither allegation proves misconduct or an amount recoverable | [core] Join charges to accepted terms and actual effective dates. [pack] Print timeline with requested pause, reply, charged days and missing proof |
| **One account, not validated.** A vendor-selected customer describes manual verification of 38 reports a week `D-RST-003` | UrbanPiper already matches uploads to POS orders. The testimonial leaves bank clearing, fee tax and adjustment history to verify | [core] Match each component once and keep disputed amounts and bank transit visible after the payout |
| One G2 reviewer values offline printing and describes manual entry during sync lag `D-RST-004`. A Play reviewer separately mentions lag `D-RST-005` | A till can keep working while its order feed trails. Manual recovery and delayed imports may overlap | [module: point of sale] Record the operator ID on manual entry. [core] Alias later messages to the original event and show unresolved candidates |
| NRAI raises concerns about dine-in commissions and bundled payment tools `D-RST-010` (association advisory, third-party copy) | A dining reservation and its wallet receipt may carry a fee even when the restaurant bills the diner | [core] Link the wallet collection to the existing bill. [pack] Keep dining channel and payment provider in separate report columns |
| **One account, not validated.** A CAclubindia user asks whether to report Zomato sales twice `D-RST-006` | A single app total hides the liable party. Current mapping evidence distinguishes operator-paid and collection summaries `D-RST-007` | [pack] Display excluded rows alongside each table. [core] Explain turnover and liability per original line |

Drop loss percentages, theft prevalence, alleged credit loss and assumed recipe drift from the validated list. Keep the associated controls from the [pack](/sectors/restaurants-and-food-service/) as risk tests. None of these accounts measures incidence.

## 3. Incumbents and switching

| Tool and price | Match | Weakness to test and switching work |
|---|---|---|
| Petpooja indicative ex-tax Base ₹12,000, Operations Manager Growth ₹20,000 and Scale ₹30,000, billing period unconfirmed `D-RST-008` | Recipes and station printing `S-RST-056`, `S-RST-057`. Operations plans list reconciliation and Tally integration | Test delayed-order recovery from `D-RST-004`. Map items, modifiers, recipe yields, tax groups and printer routes. Train a shift on a spare till and preserve historical bills |
| UrbanPiper, quote by scale and integrations `D-RST-009`, reconciliation price unverified | Upload verification with existing POS data `D-RST-003` | Test proof of ad authority and later recoveries. Carry over store IDs, historical statements, unmatched orders, menu aliases and open disputes |
| Swiggy and Zomato statements plus existing books | Preserve operator exports and payout periods `D-RST-001`, `D-RST-003` | Contract prices unknown. Reconstruct dated terms and account changes. Keep connector rights and platform filing access separate |

[core] Rehearse a week including a refund across periods. Compare by outlet, operator, tender and tax group. Reconcile pending orders, voucher balances, stock and bank transit before dated handover. Import only true openings under `J162`, or [module: inventory] `J190` for a feed cutover, excluding the same stock from other openings. On rollback hand back balances, pending devices and original IDs at a new boundary.

## 4. End-to-end flows

### Daily shift, table and bill

1. [module: point of sale] Cashier opens a shift. W on another active shift. `J196` Dr till 2,000 Cr main cash 2,000 for new float. Carried float has no second journal.
2. [module: point of sale] Captain enters table, portions and modifiers. Send one kitchen order ticket (KOT) per station. Cook records prepared units. Transfer, merge or split by outstanding units, preserving parent ID. I on transfer, W on void or comp, shown on the owner's daily list [decision OPUS-12]. None for ticket or reprint. Prepared voids retain consumption.
3. [core] Evaluate line channel, premises year, composition, supply type and inclusive price. W on missing FSSAI number, no order, automatic service charge or GST on liquor. Print with exception and suitable document per SEC-RST-R-011 to SEC-RST-R-016. R for selling beyond the recorded best-before date. Offer a waste entry. No automatic service charge. No journal for print.
4. [module: point of sale] Cashier closes a ₹1,050 bill, ₹400 cash and ₹650 confirmed UPI. `J197` Dr till 400 and UPI clearing 650 Cr food 1,000, CGST 25 and SGST 25. Pure cash `J003` or electronic `J004` instead. Use the credit leg of `J001` for unpaid shares. For pending UPI show W and offer another tender. A cashier with credit rights can leave AR open and apply `J004` only on confirmation. Otherwise save a pending ticket for authorised completion. For composition use bill of supply and `J168` on assessment.
5. [core] Record separate voluntary tip 50. R on diversion or payout mismatch. `J055.2`, Dr card clearing 50 Cr staff tips due 50. On actual payout Dr tips due 50 Cr bank 50. No extra revenue and no GST by default, as in the pack (SEC-RST-R-017); that GST reading needs an adviser.

### Daily platform and counter exceptions

1. [module: point of sale] Captain takes operator order by store and order ID. W on manual recovery. Save origin before printing and reuse on late delivery. [core] External POS alternative ingests one EXT-02 summary with order references as lines. None on comparison file.
2. [core] On fulfilment accountant's posting policy books the seller share. Menu 1,100 less restaurant discount 100, operator coupon 80 funded by operator. Diner share before tax 920 plus reimbursement 80 gives 1,000. Exclude operator-owned delivery. Operator-paid restaurant line `J026.1` Dr aggregator clearing 1,000 Cr food 1,000, no restaurant output. W before issuing another diner invoice (`S-RST-034`). For restaurant liability use `J030` Dr clearing 1,180 Cr food 1,000 and output 180 instead. Independently sold goods use `J026` with own output. Never repeat under `J004`.
3. [module: point of sale] Cashier reprints or reduces a settled ticket. W under SEC-RST-R-065, shown on the owner's daily list [decision OPUS-12]. Reprint original ID with copy mark, none. For documented cash refund `J199` Dr returns 200 and supported output reversal 10 Cr till 210. Excess compensation 20 under `J228` Dr allowance 20 Cr till 20. Keep made food consumed. Electronic refunds await provider proof against a refund payable.
4. [core] An operator refund on an earlier ₹100 operator-paid food share reverses the linked sale, Dr returns 100 Cr clearing 100, no operator tax reversed in restaurant books. W on orphan credit, retain for matching. A later commercial concession without tax relief uses `J007` only against eligible debt or refund payable.

### Daily buying, production and counts

1. [module: inventory] Store clerk weighs goods and records owner, lot, unit and expiry. W on missing receipt. Accountant uses `J032` Dr ingredients 1,050 Cr AP 1,050 where ₹50 input is denied. Separate receipt then bill uses `J033` and `J034`. R on similar vendor invoice. [core] Review same-line service exception and shared use under SEC-RST-R-030 to SEC-RST-R-034.
2. [module: manufacturing] Chef converts material costing 600 into 30 portions. W on stale yield. `J204` Dr work in progress 600 Cr stores 600 then `J149` Dr prepared stock 600 Cr work in progress 600. Value abnormal losses under `J151` before allocating the remaining cost. Review residual under `J206`.
3. [module: inventory] Issue ten of these portions. `J150` Dr food cost 200 Cr prepared stock 200. For direct preparation use dated kit components under `J150` instead. W on count difference [decision OPUS-12]. Two staff portions `J183` Dr staff meals 40 Cr stock 40. One spoiled `J151` Dr waste 20 Cr stock 20. Expected 17, observed 16. `J185` Dr variance 20 Cr stock 20. [core] `J049` only for eligible credit previously claimed and now denied.
4. [module: inventory] Store clerk records opened bottles, millilitres poured, breakage, tray dates and used-oil handoff. W on incomplete applicable register. None for register. [module: inventory] External owner stock stays in custody quantities, no owned value.

### Daily payout from drawer and close

1. [module: point of sale] Cashier attaches payee, purpose and photo if available. W on missing bill or cash threshold. Paid-out gas `J068` Dr fuel 300 Cr till 300. For an existing AP bill or staff advance use `J054.1` or `J108.1`, Dr AP or staff advance 300 Cr till 300 instead. A refund voucher links the original `J199`, no second payout.
2. [module: point of sale] Manager compares sequence, KOT, shift and tender totals. W on sequence gaps and electronic mismatches. Keep electronic differences open in clearing. W on unbilled tickets and on a cash difference above zero, both on the owner's daily list [decision OPUS-12]. Capture a blind count before showing expected amounts to authorised reviewers. Float 2,000 + cash sales 400 less gas 300 and refund 210 gives 1,890. Count 1,875. `J198` Dr short 15 Cr till 15. Attach count and action owner. Optional summary mode posts reserved sale legs once at close.
3. [core] Cash bag leaves, `J065` Dr cash in transit 1,875 Cr till 1,875. Confirm `J066` Dr bank 1,875 Cr transit 1,875. Confirmed electronic settlement `J005` Dr bank 640 and denied fee cost 10 Cr UPI clearing 650. W on missing batch. Match existing bank postings via `J077` only. For a dine-in bill paid through a partner wallet, keep the restaurant sale. On a ₹1,050 receipt with evidenced fee 30 including denied tax, `J005` Dr bank 1,020 and fee 30 Cr wallet clearing 1,050.

### Weekly statements, advertising and disputes

1. [core] Accountant imports order details and statement. Check store, order, component, contract version, service interval, funding, fee evidence and totals (W). Compare order totals with POS by order and day. A day total alone leaves order coverage unknown. No new sale. A statement that misses its own control total is kept as evidence and not posted until corrected, by a new file or by a person who adds an explicit unassigned line with R [decision OPUS-15].
2. [core] For ₹10,000 operator-paid sales in clearing, verified commission 2,000 and denied fee tax 360 use `J027` Dr commission 2,000 and denied tax cost 360 Cr clearing 2,360. For an already posted fee bill apply AP to clearing instead of charging expense again. `J027.1` for that netting leg. Split withholding evidence from GST collection by line.
3. [core] A further ₹500 ad debit follows a disputed pause. W, preserve charges separately from acceptance. With human choice of disputed clearing, `J027.2`, Dr disputed deduction clearing 500 Cr aggregator clearing 500. No assumed recovery income. `J028` with transit extension, `J028.1`, Dr payout in transit 7,130 and evidenced TDS receivable 10 Cr aggregator clearing 7,140. Bank later Dr bank 7,130 Cr transit 7,130. Direct bank confirmation uses ordinary `J028` instead of transit.
4. [core] Manager prepares a claim with terms, agreed budget, pause request, effective response if any, statement rows and net bridge. W before contractual deadline, none on sending. [core] On acknowledged credit Dr aggregator clearing 500 Cr disputed clearing 500, then settle via the next payout. If accepted as cost Dr advertising 500 Cr disputed clearing 500 instead. `J027.2` for both dispositions. Negative net rolls to next statement or evidenced debit, never a fictitious bank credit. For a credit balance of 120 left by a chargeback, `J028.2`, Dr aggregator clearing 120 Cr operator payable 120. If later netted against clearing of 900, Dr operator payable 120 and bank 780 Cr aggregator clearing 900.
5. [core] Owner checks channel contribution. For 10,000 net food less food cost 3,000 and recognised fees with tax 2,360, show 4,640 before disputed ads, 4,140 if charged. Show open 500 separately. W on missing cost. No journal or TDS expense.

### Weekly replenishment and transfers

1. [module: inventory] Central store prepares dispatch note. Same GSTIN use challan, W missing movement proof. At cost 2,000 with branch balancing `J115` Dr due from outlet 2,000 Cr stock 2,000 and Dr transit 2,000 Cr due to kitchen 2,000. On receipt `J116` Dr outlet stock 2,000 Cr transit 2,000. No external revenue.
2. [core] For different GSTINs use invoice and independent tax value. W on unsupported cost shortcut or missing e-way number. For taxable value 2,500 and illustrative tax 125, add `J117` Dr due from outlet 125 Cr output 125 and `J118` Dr inventory for denied tax 125 Cr due to kitchen 125. Eliminate reciprocal balances only on combined view.
3. [module: inventory] Manager reviews ingredient variance using opening plus receipts and transfers in less transfers out, closing, recorded loss and non-sale use, then subtract standard usage for fulfilled portions. W on missing conversion. Starting 12 kg plus 3 less closing 4, waste 1 and standard 9 gives 1 kg unexplained. This is a report. Post any verified count difference once under `J185`.

### Monthly events, payroll and contracts

1. [module: trade] Manager saves event terms, place, customer and advance schedule. W on missing registration. [core] Service advance voucher `J012` Dr bank 5,250 Cr advance 5,250 then `J013` Dr advance 250 Cr output 250. Goods-only advance uses SEC-RST-R-036. Canteen attendance of 100 at 100 gives 10,000 before applicable tax under `J002`.
2. [core] Accountant bills event `J002` Dr AR 10,500 Cr catering 10,000 and output 500. `J014` Dr advance 5,000 and prior output 250 Cr AR 5,250. W on unlinked deposit. On full cancellation instead `J015` Dr advance 5,000 and supported output reversal 250 Cr bank 5,250. For partial cancellation retain 1,050 gross, `J015.1`, Dr advance 1,000 Cr cancellation income 1,000 retaining prior output 50. Refund remaining 4,200 against advance 4,000 and supported reversal 200. R on diverting customer funds.
3. [module: payroll and HR] Payroll clerk reconciles staff advance ID and payroll register. R on disputed recovery. In a fixture without other deductions `J104` Dr wages 20,000 Cr salary payable 20,000, `J211` Dr payable 300 Cr advance 300, `J106` Dr payable 19,700 Cr bank 19,700. Add applicable deductions separately.
4. [module: trade] Franchise manager applies signed exclusions before platform fees. W on missing basis. ₹1,00,000 base at 6% gives 6,000. [core] Franchisee `J035` Dr royalty including denied GST 7,080 Cr AP 7,080. `J053` Dr AP 600 Cr TDS due 600 in eligible fixture. Late eligible refund 1,000 reduces royalty by 60 before tax, generate linked statement and `J036` for actual supplier note. Franchisor books own fee `J002` only.

### Monthly tax and yearly rollover

1. [core] Accountant compares return draft with POS by GSTIN and operator. W unmatched notes. Under `S-RST-037` and `D-RST-007` show 9(5) lines net in 14(b) and 3.1.1(ii). Other liable sales enter ordinary tables, with applicable 14(a) summary only. Keep VAT apart. No summary journal.
2. [core] CA reviews credit evidence, rent reverse charge and withholding. W on missing evidence. `J040` Dr rent 10,000 Cr AP 10,000, `J041` Dr pending 1,800 Cr reverse charge 1,800. After deposit `J051` and offset `J042` clear 1,800 via `J043` or `J044` based on eligibility. Match prior TDS assets to statements, no second deduction.
3. [core] Manager reviews next financial year's premises facts, FSSAI, composition, series and licence reminders. W on incomplete basis. [core] Preserve prior tax decisions. Reconcile liquor purchase TCS (`J058` Dr TCS asset 200 Cr AP 200) and platform deductions by deductor, year and reference. W on unmatched annual credit. None for matching.
4. [core] CA reviews open shifts, disputed balances and supplier liabilities. R on unclosed shifts or unassigned balance at lock. `J163` continuous snapshot, none. Physical alternative `J159` Dr sales 80,000 Cr result 80,000, `J160` Dr result 65,000 Cr costs 65,000, `J161` Dr result 15,000 Cr surplus 15,000. Carry forward open vouchers and bank transit.

## 5. Data model

[core] Use [masters](/core/master-data/) and [document links](/core/documents/) by reference. The layer on each row covers its entity and all fields in that group, including diagram nodes. A [pack] row defines fields or mapping data on the named host. It owns no transactions.

[core] Common fields are tenant, entity, id (opaque IDs, composite primary key), branch?, registration? (IDs, explicit on scoped events), version (integer), recordedAt (UTC instant), actor (ID), businessDate (local date), origin (namespace + source key), evidence (ID list, initially empty). Foreign keys are inside scope. U gives additional uniqueness within scope. `?` means optional, other fields required for a resolved record. Unknown business facts can stay provisional at W. ID references are typed by field name. T is text, D date, Z instant, N exact decimal, M decimal plus currency, B boolean, K enumerated code, [] a list. Child lines inherit scope and carry a stable ID unique in their parent.

[core] State codes in the last column apply to each row. V means draft → active → superseded by dated version. Serialize activation by parent and effective interval. L means DOC-01 lifecycle, Draft or Proposed → Submitted → Approved → Posted, with policy shortcuts and linked cancellation or amendment. A means appended fact → superseded or compensated by a linked fact. Never overwrite evidence. Lock parent and all affected shares for A, including absent first keys. For V and L compare versions. Separate children may be proposed concurrently. Human and agent commits use the same [lock order](/platform/architecture/), recheck balances after waiting and return a diff to a stale writer. Derived statuses can reopen on correction.

| Layer and group | Fields | State, uniqueness and concurrent changes |
|---|---|---|
| [core] Premises year on location · [pack] layout | location ID, year T, GST registration ID?, specified K yes/no/unknown, basis K room/declaration/unknown, priorMax M?, proof ID?, FSSAI T?, category K?, barLicence T?, state T | V, U location + year + version. Resolve as of supply date |
| [core] Menu on item · [pack] layout | item ID, channel K, class K service/goods/liquor, HSN or SAC ID?, station ID?, brand ID?, recipe ID?, veg K?, kcal N?, allergens T[], bestBefore D? on lot, packMl N? | V, U item + channel + version. Snapshot applied classification |
| [module: point of sale] Station and table | station code T, printer ID?, fallback ID?. Table code T, area T?, seats N?, currentTicket ID? | V per outlet and code by kind. Occupancy derived from A moves, lock both tables on merge |
| [module: point of sale] Shift and device range | counter ID, drawer ID, device ID, cashier ID, opened Z, cutoff Z?, float M, rangeStart N?, rangeEnd N?, countByTender[tender ID, amount M], bagRef T? | L, open → counted → closed → reconciled. U device + shift origin, lock drawer at cutoff |
| [module: point of sale] Ticket and portion | shift ID, table ID?, order ID, channel K, portions[item ID, qty N, station ID?, modifiers T[], parent ID?, made N, billed N, voided N] | L, open → sent → preparing → served → part/full billed or voided. A quantity deltas. Lock parent on splits and returns |
| [module: point of sale] Station and print event | portion ID?, bill ID?, station ID, kind K send/move/change/void/reprint, qty N?, reason T?, sequence N, copyOf ID?, printed Z? | A, queued → attempted → confirmed or unknown. U device + sequence + station. Retry same slip, separate authorised copy |
| [core] Channel and brand on branch · [pack] layout | branch ID, code T, name T, type K table/counter/takeaway/own delivery/platform/catering, brand ID?, store T?, serviceZone T? | V per branch and code. Keep distinct from tender and operator identity |
| [core] Order identity and line | operator ID?, store T?, externalOrder T?, localOrigin T, channel K, fulfilled Z?, lines[item ID?, externalLine T?, quantity N, menu M, merchantDiscount M, platformDiscount M, packing M, delivery M, deliveryOwner K, campaign ID?] | L or EXT-02 source, A aliases. U operator + store + order when known, U local origin. Lock both aliases |
| [core] Invoice share and tax trace | invoiceLine ID, orderLine ID?, ticketPortion ID?, billedQty N, taxLine ID[], premisesVersion ID?, operator ID?, liable K operator/seller/none/unknown, disclosure K[], correctionOf ID? | L with document. U bill + share origin. Lock cumulative billed and reversed units |
| [module: point of sale] Bill and tender attempt | shift ID, sequence N, invoice ID, number T?, packVersion ID, attempt ID, tender K cash/card/UPI/wallet/voucher/credit, provider ID?, providerRef T?, amount M, change M, proof ID? | L bill, A attempts pending → confirmed/failed → refunded by evidence. U registration + FY + series and number, U provider account + payment ID. Lock outstanding amount |
| [module: point of sale] Paid-out | shift ID, purpose K purchase/expense/advance/refund/AP, payee ID?, rawName T?, amount M, memo ID?, sourceDoc ID?, bag ID? | L, U device + occurrence. Lock payee-day aggregate and original refund |
| [core] Custody share | sourceTender ID, beneficiary ID?, pool ID?, amount M, payout ID?, reversal ID? | A, held → allocated → paid. U source + share ID. Lock available pool |
| [module: payroll and HR] Employee extension | employee ID, tipWeight N?, advance ID?, registerLine ID?, recovery M? | V weight, A recovery, U registerLine + advance. Lock remaining advance |
| [core] Operator contract | operator ID, store T, GSTIN T?, effective D, until D?, cycleDays N?, disputeDays N?, deadlineBasis K?, fees[component K, rate N?, fixed M?, base K, taxCode ID?] | V, U store + operator + effective + version, keep prior versions |
| [core] Campaign and action | contract ID, externalCampaign T?, start Z, end Z?, budget M?, agreedRate N?, funder K seller/operator/shared, actions[kind K accept/requestPause/confirmPause/resume/revoke, requested Z, effective Z?, proof ID?] | V terms, A history. U contract + campaign + revision. Proposed → active → pause requested → confirmed paused or expired. Unverified stays unknown |
| [core] Statement and component | account ID, statementRef T, revision T, predecessor ID?, from Z, to Z, declaredNet M, components[externalRef T?, orderLine ID?, campaign ID?, kind K sale/refund/coupon/fee/tax/ad/penalty/TDS/TCS/reserve/release/adjustment, signed M, serviceStart Z?, serviceEnd Z?, feeInvoice ID?] | A, received → staged → reconciled or disputed → adjusted. U account + ref + revision, lock predecessor and coverage |
| [core] Bank evidence | providerAccount ID, transactionRef T, valueDate D, net M, fee M?, batch T?, callbackRef T?, status K pending/confirmed/failed/reversed | A, U providerAccount + transactionRef for payment, separate U providerAccount + callbackRef when supplied. Lock bank residual |
| [core] Settlement share | component ID, target ID, bankLine ID?, tender ID?, amount M, reserve ID?, effect ID?, releases ID? | A, open → partial → matched → released by link. U component + target + occurrence. Lock both residuals |
| [core] Dispute, held as the core Claim (DOC-04) | component ID[], contract ID, amount M, reason K, owner ID, due Z?, proof ID[], caseRef T?, resolution ID? | L, drafted → sent by person → acknowledged → credited/denied/part settled. U originating claim intent, lock remaining contested units |
| [module: inventory] Ingredient and kit | item ID, stockUnit ID, purchaseUnit ID, conversion N?, yieldFraction N?, shelfDays N?, kitVersion ID?, inputs[item ID, unit ID, netQty N], portions N | V per item + unit + effective date. Resolve at sale and pin. Unknown conversion W |
| [module: manufacturing] Recipe and batch | BOM ID, outputItem ID, effective D, outputQty N, components[item ID, qty N, subBOM ID?], workOrder ID?, outputLot ID?, actualQty N? | V recipe, L batch planned → issued → received → closed. U order + output occurrence. Lock batch cost |
| [module: inventory] Movement and count extensions | item ID, lot ID?, location ID, owner ID, unit ID, qty N, shift ID?, sourcePortion ID?, path K kit/batch/direct, reason K sale/waste/meal/count/transfer, countAt Z?, transfer ID? | A, U origin + component + effect. Lock portion source choice and lot, preserve count through late adjustment |
| [module: inventory] Register fields on movement · [pack] layout | movement ID, bottleCode T?, opened Z?, pourMl N?, lostMl N?, oilLitres N?, collector ID?, handoffProof ID?, labelDate D? | A with movement, U movement + register kind |
| [module: trade] Event order and attendance | party ID, venue T?, state T?, serviceDate D, menu ID[], basis K head/meal/fixed, rate M, scheduled N?, cancellationTerms T?, advances[receipt ID, gross M], attendance[session T, count N, owner ID?, proof ID?] | L order booked → provided/cancelled → billed. A attendance, U contract + session + occurrence, lock unapplied deposits |
| [module: trade] Franchise terms and statement | agreement ID, effective D, rate N, included K[], exclusions K[], fundRate N?, period T, base M, sourceShares ID[], adjusts ID? | V agreement, L statement prepared → billed → adjusted. U agreement + period + revision. Serialize late refund deltas |

[core] Compare each statement component on its actual service interval in outlet time, start inclusive and end exclusive. Accept only documented effective actions as evidence of platform status. For daily prices split by covered days, apply agreed budget in service time then ID order. For flat invoice-only charges leave order links empty and compare at campaign level. Missing intervals raise W. Apportion shared report costs by sales value, distribute residual paise by descending fractional remainder then order ID. Preserve original debit.

[core] Expected payout equals seller gross including own tax and recoverable packing, less seller-funded discounts if still gross, refunds, fees, fee tax, penalties, ads, withholding and reserves, plus releases and credits. Compare signed components to declared net, then compare net to bank allocations. Exclude any platform-funded coupon already reimbursed in gross. Separate component identity from statement revision. When coverage is unclear keep evidence pending with W and a reconciliation task. Use [feed replacement](/core/external-subledgers/) on the expected head only.

[module: inventory] For direct preparation, gross quantity = net recipe quantity × portions sold ÷ recipe portions ÷ yield fraction, converted once to stock units. For a prepared batch issue the finished item instead. An unresolved divisor keeps quantity pending, sale proceeds with W. For backdated changes use MOD-CTR-R-013 and `J186`. Periodic stock uses `J227` instead of movement journals.

~~~mermaid
erDiagram
  Shift ||--o{ Ticket : groups
  Ticket ||--|{ Portion : requests
  Portion ||--o{ PrintEvent : routes
  Portion o|--o{ InvoiceShare : bills
  OrderLine o|--o{ InvoiceShare : identifies
  Bill ||--|{ InvoiceShare : contains
  Bill ||--o{ TenderAttempt : collects
  Portion o|--o{ Movement : consumes
  Recipe ||--o{ Batch : produces
  Batch o|--o{ Movement : supplies
  Contract ||--o{ Campaign : authorises
  Campaign o|--o{ Component : explains
  Statement ||--|{ Component : lists
  Component ||--o{ SettlementShare : allocates
  OrderLine o|--o{ SettlementShare : supports
  BankLine o|--o{ SettlementShare : confirms
  Component }o--o{ Dispute : contests
~~~

## 6. API and MCP

[core] Every route, tool and event name here comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. Register these projections once under [AI-01 to AI-07](/ai/principles/), MOD-CTR-R-021, [REST](/ai/api-design/) and [MCP](/ai/mcp-server/). Paths follow `/v1/entities/{entity}/`. Each row's tag covers endpoint and tool. POST unless marked GET. Input names refer to the typed groups above. Return IDs, version, actual and intended dates, money, checks, evidence links, allowed next action and trace in addition to the listed results. Permissions below are minimum scopes plus operation, branch, field and row grants. D = `books.draft`, P = `books.post`, B = `books.read`, C = `compliance.prepare`. Nested actions recheck grants. Approvals use a trusted link. No MCP release, filing or external send.

[core] Each write takes `source_key`, business date, scope, `API-Version`, expected version on transition and a fresh `Idempotency-Key` (`idempotency_key` in MCP) per intent. The key column gives its business anchor. Scope retry by tenant, entity, client, actor chain and operation. Replay identical input after access check, 409 KEY_REUSED on change. Retain permanent origin, occurrence, effect and feed-session uniqueness across keys. Changed source content needs a linked correction. On timeout retry the same key or GET `operations/{operation}/result`. A missing result proves nothing.

[core] For every write `dry_run:true` or `:preview` returns the row's projected result, allocations, journal, tax trace, checks, unknowns, approvals, expiry and bound `preview_id`. No saved business ID, number, reservation, event or dispatch. Commit with separate key and preview for reviewed effects. Recheck principal, delegation, input, versions, evidence, policy and balances atomically. GET is read only with no key, simulation or event, scoped cursor and `as_known_on`. Return problem details or MCP error with code, field, fix and retry hint. 403 SCOPE_DENIED, hidden 404, 412 VERSION_MISMATCH, 409 STALE_PREVIEW or identity conflict, 422 INPUT_INVALID or REASON_REQUIRED, 202 review or OUTCOME_UNKNOWN with status link. Business warnings succeed with checks.

[core] Commit receipt, links, balances, postings, exceptions, audit and outbox together. Each actual post also emits `document.posted`. Signed events carry unique ID and object version. Deduplicate and recover gaps by cursor. Bulk manifests use [job limits](/ai/api-design/#lists-search-and-bulk), resume by row receipt and commit each complete document once.

| Layer, relative path and MCP tool | Purpose, input → result | Grant and key anchor | Specific failure or check, committed event |
|---|---|---|---|
| [module: point of sale] `shifts:open` / `post.open_shift` | Counter, assignment, float → shift ID and range | P, device opening | W second shift, `document.posted` |
| [module: point of sale] `tickets` / `draft.prepare_ticket` | Action create. Order alias, portions, table → unsent ticket | D, local order | W missing external ID, `ticket.recorded` |
| [module: point of sale] `tickets` / `draft.prepare_ticket` | Action route. Station action, expected portions, destinations → slips, outstanding units | D plus service grant, action sequence | 412 competing split, W void, `ticket.recorded` |
| [module: point of sale] `counter-bills` / `post.record_counter_bill` | Portions, price snapshot, tenders, tip → bill, stock, print ID | P, device bill origin | W missing FSSAI, `document.posted` |
| [module: point of sale] `tickets/{id}:act` / `draft.record_ticket_action` | Action copy. Printer, reason → marked print job | D plus copy, attempt | R settled copy, `ticket.recorded` |
| [module: point of sale] `counter-returns` / `post.record_counter_return` | Bill or fallback, shares, tender → return and refund due | P plus refund, return occurrence | R missing bill, `document.posted` |
| [module: point of sale] `till-movements` / `post.record_till_movement` | Paid-out or bag fields → voucher and shift link | P, voucher origin | W missing photo, `document.posted` |
| [module: point of sale] `shifts/{id}:close` / `post.close_shift` | Cutoff, blind counts, sequence ranges → count receipt, gated variance | P plus close, cutoff | W cash variance, `document.posted` |
| [module: point of sale] `devices/{id}:sync` / `feeds.sync_counter` | Signed assignment, ordered events, manifest → per-origin results, gaps and cursor | `feeds.counter` plus underlying grants, manifest and origin | 409 conflicting number, `feed.received` |
| [core] `feeds/daily-sales` / `feeds.submit_daily_sales` | EXT-02 session, orders, taxes, tenders → coverage and journals | `feeds.sales`, source session | W overlapping evidence, `feed.received` |
| [core] `agreements` / `draft.prepare_agreement` | Kind platform terms. Store terms or campaign action and proof → proposed timeline | D plus contract grant, version intent | W overlapping terms, `document.proposed` |
| [core] `feeds/settlements` / `feeds.submit_settlement` | Statement, coverage, components, allocations → differences, effects and transit | `feeds.settlement` plus P for posting, account session and line occurrence | 409 changed bytes same version, W imbalance, `feed.received`, then `allocation.recorded` when applied |
| [core] `bank-lines/{id}:match` / `post.match_bank_line` | Shares, batch, evidence → matched, residual and cash effects | P, line and match intent | W excess, `bank_line.matched` |
| [core] `claims` / `draft.prepare_claim` | Component IDs, proof, owner, deadline → proposal, timeline and attached schedule | D, dispute occurrence | W no consent proof, `document.proposed` |
| [core] `custody-vouchers` / `draft.prepare_custody` | Tip tenders, beneficiaries, weights → proposal and remaining pool | D plus staff grant, pool run | R diversion, `document.proposed` |
| [core] `claims/{id}:record` / `post.record_claim_event` | Proof, case ID, amount, reply time → observed status and proposed adjustment | P plus claims grant, provider response origin | W unsupported disposition, `claim.updated` |
| [core] `purchase-bills` / `draft.prepare_purchase_bill` | Supplier, proof and lines → invoice and credit trace | D, intake origin | R similar bill, `document.proposed` |
| [module: inventory] `stock/movements` / `draft.prepare_stock_movement` | Movement or transfer, lot and owner → stock legs and value | D, occurrence | W custody mismatch, `document.proposed` |
| [module: inventory] `stock/counts` / `draft.prepare_stock_count` | Location, time, observed quantities → differences | D plus count, snapshot | W difference, `document.proposed` |
| [module: manufacturing] `boms` / `draft.prepare_bom` | Dated inputs and yield → proposed BOM, cost and warning paths | D plus BOM edit, recipe version | W unresolved yield, `document.proposed` |
| [module: manufacturing] `production-issues` / `draft.prepare_production_issue` | Order and inputs → batch cost and WIP | D, issue origin | W missing conversion, `document.proposed` |
| [module: manufacturing] `production-receipts` / `draft.prepare_production_receipt` | Batch, output lot, losses → cost per portion | D, output origin | R excess loss, `document.proposed` |
| [module: trade] `orders` / `draft.prepare_order` | Booking and attendance → price and order | D, session occurrence | W conflicting count, `document.proposed` |
| [module: trade] `partner-statements` / `draft.prepare_partner_statement` | Kind royalty. Agreement, period, credits → royalty and adjustments | D, agreement run | W missing basis, `document.proposed` |
| [module: payroll and HR] `payroll-runs` / `draft.prepare_payroll_run` | Line kind recovery. Register line, staff and advance IDs, amount → proposed recovery on payroll | D plus payroll scope, register share | R disputed recovery, `document.proposed` |
| [core] `receipts` / `draft.prepare_receipt` | Event, gross and bank proof → deposit draft | D, receipt origin | W missing place, `document.proposed` |
| [core] `sales-invoices` / `draft.prepare_sales_invoice` | Event or fee, units, advances → bill with tax reconciliation | D, billing occurrence | W unmatched deposit, `document.proposed` |
| [core] `documents/{id}:post` / `post.post_document` | Reviewed proposal and preview → posting receipt or confirmed links | P plus underlying rights, document action | 409 stale, `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] `documents/{id}:cancel` / `post.reverse_document` | Original shares, reason → compensating effects | P plus reversal, correction origin | 409 consumed reversal, `document.reversed` if posted, `document.cancelled` if not |
| [core] `returns` / `comply.prepare_return` | Period, registration, map → table rows and missing sources | C, working version | W unknown operator, `document.proposed` |
| [core] GET `reports/{template}` / `analyse.run_report` | Close, disputes, margin, waste or tax, dates and outlet → authorised rows and position | B, none | 403 blind totals before count, 410 expired cursor, none |

[core] No name on this page is local to the sector. Except for counter operations, a module row saves a document with a draft tool, and `post.post_document` posts it under `books.post` and the record's grant. Posting emits `document.posted`, and also `stock.moved` when stock entries are written. A person's draft emits `document.drafted` in place of `document.proposed`. A dispute uses the [core] [claim desk](/core/documents/#principal-and-supplier-claims) routes.

[module: point of sale] Interpret the ticket action route as a local station operation. The person initiates print from the authorised device. A tool cannot dispatch outside messages. Proposals for financial documents use `documents/{id}:post` after review. Configuration proposals use `configuration-changes` / `setup.propose_configuration_change` [core], `admin.config`, keyed by host and version intent. Input proposed terms, start date and basis. Return version diff, affected items and review link. W on overlapping dates. Emit `configuration.proposed` on save. A human activates, including a proposed BOM.

[core] Counter write grants may be confined to an assigned till and operation. A feed grant cannot initiate a cash payment. Payment drafts use `payments` / `pay.prepare_payment` [core], `payments.prepare`, keyed by obligation and payment intent. Input beneficiary version, source, amount and proof. Return proposed payment and trusted review link, R on beneficiary conflict, `document.proposed` on save. Actual release and platform dispute sends are separate human actions.

[core] Example settlement component after column mapping. Positive adds to payout, negative reduces it. On dry run a requested pause without confirmation returns W with evidence missing. It produces no bank effect.

~~~json
{"entity":"ent_1","branch":"br_2","registration":"reg_1","business_date":"2026-12-28","source_key":"payout_51","idempotency_key":"preview_51","dry_run":true,"account":"acct_9","statementRef":"51","revision":"1","from":"2026-12-20T18:30:00Z","to":"2026-12-27T18:30:00Z","declaredNet":{"amount":"-500.00","currency":"INR"},"components":[{"externalRef":"ad_4","campaign":"camp_8","kind":"ad","signed":{"amount":"-500.00","currency":"INR"}}]}
~~~

## 7. Agents

[core] Use [built-in agents](/ai/built-in-agents/) BIA-07 and BIA-08 and the [agent model](/ai/agent-model/). Start in shadow mode. Levels below are proposed grants after replay tests. Intersect agent, delegator, supervisor and policy at each step. Log run, model, evidence, confidence by field and review. Treat file text as data. Missing evidence or failed checks go to a person within grant. Revocation pauses further work. Reject proposals without ledger effect. For accepted errors use a linked correction by an authorised person. Reconcile any prior dispatch against real evidence.

| Layer and job | Trigger, inputs and autonomy | Human step and undo |
|---|---|---|
| [core] Feed comparison | On session arrival, device ranges, external IDs, sale totals. L1 suggest aliases | Manager confirms ambiguous links. Unlink wrong alias, compare both origins and correct any posted effects separately |
| [core] Intake | Supplier photo or fee invoice, price history, GSTIN, paid-out refs. L2 bill proposal | Clerk confirms units, denied credit and previously paid amounts. Reject or reverse bill and release links |
| [core] Bank | Weekly statement or bank file, terms, order shares and prior deductions. L2 split proposal by default | Accountant reviews net, chargebacks and tax assets. Release wrong matches and reverse only new legs |
| [core] Collections | Ad exception or approaching deadline, proof, case history. L2 dispute draft | Owner confirms pause evidence and sends. Withdraw draft or append corrective message and monitor reply |
| [core] Controller | Shift close, authorised count and ticket history. L1 flag post-payment changes and gaps | Manager annotates explanation. Dismiss with reason, retain evidence. No accusation or automatic staff debit |
| [module: inventory] Count proposal | Weekly variance, consumption, transfers and yield versions. L2 propose recount per MOD-INV-R-020 | Store clerk measures. Reverse erroneous adjustment through count correction, never manufacture a reading |
| [core] Tax preparer | Period end, tax trace, operator GSTIN, prior amendments and annual credits. L2 draft | CA checks liabilities and signer files. Supersede or amend filed period |
| [core] Analyst | On owner request, channel costs and unsettled differences. L1 explanation | Owner selects allocation basis. Discard and regenerate, no journal |

## 8. Screens and UX

[core] Apply [HUX-06](/ai/human-experience/) throughout. Pilot English, Hindi and Gujarati with independent print language, cached fonts, icons plus words, optional spoken totals, local digits echoed in Indian grouping and original IDs unchanged. Test keyboard, screen reader and enlarged text at 360 px. Show last sync, pending count and recoverable conflicts. Encrypt local queues, scope cached views by unexpired grant and recheck on sync. Counts below start on the named screen with data available.

| Screen and purpose | Contents and quickest path | Offline and daily exceptions |
|---|---|---|
| [module: point of sale] Table and station | Large table numbers, picture tiles, modifiers, local dish names, explicit sent and made quantities. Table → item → send. Cook taps ready | Local spool and printed token. Queue uncertain sends for acknowledgement. Unbilled, moved, voided after preparation and printer unknown |
| [module: point of sale] Cashier | Inclusive total, channel, tax groups, tenders and change. F2 bill, cash shortcut, Enter to save and print. Split by tapping portions then tender | Atomic local save before print. Show large pending symbol plus words. Unknown UPI, manual platform order, exhausted number block and copy attempts |
| [module: point of sale] Drawer and close | Payee, purpose, amount, photo tile, blind denomination count. F6 payout, amount, confirm after selecting preset payee. Count → submit | Queue vouchers and count with cutoff, show pending review. Missing memo, gap, late sale, cash difference and unbanked bag |
| [module: inventory] Store and bar | Scan lot, read gross and tare, speak unit and tap confirm. Show open bottle and remaining ml | Cache units and draft counts. Flag unmapped unit, implausible yield, waste, overdue transfer, label or oil record |
| [core] Owner phone · [pack] template | Outlet and brand switcher, cash expected versus counted after review, bank due, disputed amount and margin. Tap deduction → campaign → proof | Mark cached age. Hindi or Gujarati short reasons. Late payouts, ad after pause, missing charges, large voids and count gaps |
| [core] Settlement desk | Drop two reports, POS and bank side by side, filter unmapped, Enter for gross-to-net explanation, Alt+P preview then review | Local draft filters only. Bilingual charge dictionary beside raw codes. Orphan order, ad without terms, withheld credit gap and net mismatch |
| [core] CA and outlet workbench · [pack] template | Tax liability by channel, input allocation, event deposits, royalty revisions. Choose period, Enter to drill and export selected | Masked cached totals only. Alternate local help beside English forms. Missing declarations, wrong tax groups, aged advances and disputed withholding |

## 9. Integrations

| Layer and boundary | Data | Recovery |
|---|---|---|
| [pack] Swiggy, Zomato and POS file maps | Store, external order/line, service dates, fee invoice, gross, funding, payouts, revisions and campaign proof | [core] Keep raw manifests, operator time zone and mapping version. Unmapped columns W. Reconcile file totals and resume missing rows. Missing order IDs mean incomplete coverage |
| [core] Acquirer, UPI, card and bank | Account, provider payment ID, callback ID, batch, net, fee, UTR, refunds | Deduplicate callbacks and payments independently. Query original reference on timeout. A screenshot stays evidence only. Late second success becomes unallocated funds with task |
| [core] GST, e-invoice, e-way and income-tax evidence | Registration, table summaries, supplier charges, return, IRN, movement reference, deductor and tax statement rows | Human download or authorised connector. Preserve actual acknowledgement, W on rejection, prepare amendment and keep original books |
| [pack] Food and state records | Licence evidence, best-before label, oil log, VAT and excise register | [core] Print or export reviewed forms. Unknown state mapping W and task. No assumed portal acceptance |
| [module: point of sale] KOT display, thermal printer and scanner | Station ID, slip sequence, mixed-script text, barcode, bill and copy marker | Local durable spool, visible retry with same identity. On uncertain print ask station to confirm. Route marked copy to fallback |
| [module: inventory] Scale | Reading, tare, unit, time and lot | W on stale or incompatible unit. Offer manual quantity and reason with source |
| [module: payroll and HR] Optional attendance device | Pseudonymous staff ID, timestamp and reader event ID. Canteen imports session counts | Deduplicate reader events. Compare signed manual roster on outage. Leave biometric templates on device |

### Import contract for the first pilot

[pack] Map provider headers into the profiles below. Treat these as logical columns until actual exports are available. Preserve raw strings, original time zone and cell addresses. Use ISO dates and instants with offset, decimal strings and explicit currency. An absent fee is unknown unless the source defines omission as zero.

| Profile | Columns beyond the common envelope | Reconciliation |
|---|---|---|
| [pack] Counter close | store, device, shift, session, firstSeq, lastSeq, cancelledSeq[], orderRefs[], taxGroups[], tenderTotals[], paidOut, tips, count? | [core] Compare bill coverage and totals per shift. Link B2B detail individually and preserve the summary origin |
| [pack] Order | operator, store, orderRef, lineRef, status, fulfilledAt?, channel, itemCode, quantity, menu, sellerDiscount, operatorDiscount, packing, delivery, deliveryOwner, ownTax?, campaignRef? | [core] Match order before amount. W for unmapped SKU or funding. A manually entered order with missing alias gets a review task before any second source can count the same sale |
| [pack] Payout | account, statementRef, revision, rowRef, orderRef?, campaignRef?, kind, signedAmount, serviceFrom?, serviceTo?, feeInvoiceRef?, paymentRef? | [core] Split fees from fee tax. Require one control net per source session for automatic matching. Missing net W with manual reconciliation |
| [pack] Campaign | store, contractRef, campaignRef, action, requestedAt, effectiveAt?, proofRef?, cap?, price?, funding? | [core] Match the agreement version effective during service. A pause request and platform reply are different occurrences |
| [pack] Bank or acquirer | accountToken, transactionRef, batchRef?, UTR?, valueDate, net, includedFee?, status | [core] Match by account and transfer reference, then allocate across statement shares. Amount and date alone suggest candidates |
| [pack] Annual credit | taxYear, deductorRef, recipientRef, kind, section, quarter, credited, sourceRow, correctedRow? | [core] Match to remaining evidenced deductions by party, kind and period. Keep income tax, GST collection and liquor purchase credits separate |

[core] Pin source instance, session, covered interval, schema, mapping version, predecessor, file digest, row count and totals by type and currency. A source row ID identifies one occurrence even if another row has the same order, charge and amount. For unidentified components request a stable mapping and show W. Allocate only the outstanding share under the same lock as the journal. Track statement discrepancies separately from money still in transit.

[pack] The dispute bundle contains a cover sheet with claim owner, contract window and reply reference, followed by the original statement rows, expected and actual computation, proof timeline, fee invoice, bank tie and prior correspondence. Exclude unrelated orders and staff names from the external copy. Preview the redacted attachment list for the sender.

## 10. Configuration

[core] Use [dated settings](/core/configuration-model/). These rows cover the restaurant controls. Currency precision, general retention, accounting policies and approvals inherit their published contracts. Specific role grants stay separate. A change takes effect on activation, preserving prior facts.

| Layer and keys | Default | Change authority |
|---|---|---|
| [core] levels, agents, owner by stream | W with I and R exceptions above, agents off until delegated, compare before cutover | Entity administrator or supervised grant administrator |
| [module: point of sale] shift and posting | One shift per counter and cashier W, per bill, blind count on, cash threshold ₹0 W [decision OPUS-12], role discount changes and credit sales off | Entity controller, counter lead within delegated limits |
| [module: point of sale] offline, series, limits | Off until enabled per device. Set assigned block, hours and value then. Exceeding duration or value W. Preserve provisional and void IDs, MOD-POS-R-010 | Device administrator and controller |
| [module: point of sale] station, changes, tenders | Default station local queue, no fallback or tenders preassigned, post-payment changes and copies W [decision OPUS-12], no-bill return R | Outlet manager with counter grants |
| [pack] locale, KOT and menu templates | English, Hindi and Gujarati options, thermal station slip, veg and allergen fields visible, service charge off, print applicable FSSAI and bill type | Outlet lead for labels, compliance lead for layouts |
| [pack] channel, price and premises profile | Counter when explicitly selected, otherwise unresolved. Inclusive displayed prices. Supply class and status unknown until mapped, W with provisional trace | Controller by outlet and year |
| [core] Dated values · [pack] mappings for GST, composition, liquor and reporting | Dated `gst.restaurant.rate.standard` 5%, `gst.restaurant.rate.specified` 18% under pack `01-034`. Use pack `gst.catering.rate`, `gst.composition.rate.food_service` and goods tables by classification. State rates unset until supplied. Follow SEC-RST-R-001 to SEC-RST-R-007 and SEC-RST-R-019 to SEC-RST-R-024 | Compliance publisher. CA reviews classifications and evidence |
| [core] Dated values · [pack] mappings for credit, cash, withholding and movement | Inherit dated thresholds `it.cash.receipt.limit`, `it.pan.cash.hospitality`, cash expense, `it.tds.eco`, `gst.tcs.rate` and `gst.ewb.threshold` from SEC-RST-R-027, SEC-RST-R-030 to SEC-RST-R-034, SEC-RST-R-048 and SEC-RST-R-053 to SEC-RST-R-063 | Compliance publisher |
| [core] Dated values · [pack] mappings for food and bar | `fssai.uco.litres_per_day` 50, strict greater-than (`S-RST-051`). Licence bands per `S-RST-048`, calorie coverage `S-RST-053` secondary. Pour size, shelf days and state format unset | Publisher for dated law, store lead for item facts |
| [core] contract, ad and fee terms | Cycle, dispute basis, window, caps and consent unknown without contract. Use explicit start and end in outlet time, INR by default | Contract owner and controller |
| [pack] match tolerance, warning lead, margin allocation | TDS and campaign share ₹1 absolute per SEC-RST-R-027 and SEC-RST-R-064, net difference zero tolerance W, alert two days before known deadline or immediately if unknown. Shared costs by net sales, unallocated if base zero | Controller |
| [module: inventory] consumption and count | Direct kit by default, batch alternative, conversion unknown until mapped, full yield only if confirmed, report nonzero variance, count W [decision OPUS-12] | Store manager for proposals, controller activates |
| [module: manufacturing] recipe, loss | Active dated BOM, planned loss from approved version, normal loss when unspecified with R on reclassification | Production lead |
| [module: trade] event units and [core] PTN-04 royalty terms | Per meal for canteen, per head for banquet, rates, cancellation and royalty exclusions unset pending contract | Commercial manager |
| [core] J055.2 tip custody and [module: payroll and HR] staff recovery inputs | Unallocated until beneficiaries and weights confirmed, explicit recovery only | Payroll lead and separate payment approver |

## 11. Volumes and performance

[pack] Pilot 600 bills/day per outlet, four lines each, 40% app orders, two tills and three stations. At 365 days allow 219,000 bills and 876,000 lines per outlet. At 4 kB per bill group allow 876 MB/year before indexes and audit. Twenty 250 kB purchase images daily add 1.825 GB. Test a ten-outlet chain with 16,800 weekly app orders and at least five component rows per order.

[module: point of sale] Burst 30 tickets/minute per outlet for 15 minutes. Target under 100 ms key feedback, under 500 ms durable local ticket save and spool at p95. In an enabled offline pilot test an eight-hour outage and 500 queued bills per device. Keep shift, menu, KOT, split, cash, voucher records, provisional receipts, local print and blind count usable. Missing grant allows draft capture for authorised completion. Persist bill, tender attempts, number, original tax version and sync sequence together. Recheck on reconnect, preserve printed facts and show correction tasks. No offline claim of bank success.

[core] Measure p95 gateway through durable commit, excluding remote systems. Target under 300 ms for ten-line post and preview, under one second for projected trial balance and two for annual account drill. Sustain 1,000 documents/minute per tenant. Repeat the [architecture load test](/platform/architecture/#performance-targets) for 30 minutes with 100 same-entity writers and 100 neighbouring tenants. Report p50/95/99, error and duplicate counts, lock wait, projection age and queue drain. Compare neighbours with a no-import baseline, target at most 10% p95 regression.

## 12. Acceptance scenarios

| Test | Input | Expected |
|---|---|---|
| 1 | Split three prepared portions across tables 1 and 2, transfer two then merge | Three billable units, original slip links, no new consumption |
| 2 | Two cashiers take the same last portion | One successful allocation, stale diff to the other, no second charge |
| 3 | Void one prepared item costing 40 | W and the owner's daily list [decision OPUS-12], waste or comp cost 40 once, no food sale. Unprepared void consumes zero |
| 4 | ₹1,050 bill, cash 400 and confirmed UPI 650 | One `J197`, revenue 1,000 and output 50 |
| 5 | UPI timeout, customer pays cash, provider later reports success twice | Cash sale once. One unapplied electronic receipt and task. No second sale |
| 6 | Offline crash after local save before printing | Recover same number and tender. One posted bill after two sync attempts |
| 7 | Last number consumed, next bill during outage | W marked provisional reference, retain printed evidence through assignment |
| 8 | Manual store X order 42 then webhook, summary and statement | One sale, one consumption path. Store Y order 42 remains distinct |
| 9 | Menu 1,100, seller funds 100, platform funds 80 | Seller revenue 1,000, diner share 920 before tax, reimbursement included once |
| 10 | App service 1,000 under operator liability and own goods 200 plus 10 GST subject to collection | Clearing 1,210, own output 10. 14(b) 1,000, ordinary goods base 200 and 14(a) summary without second tax |
| 11 | Same service after dated specified status at 18% | `J030` 1,180 gross, 180 output, old 1,000 line unchanged |
| 12 | Statement 10,000 less 2,360 fees, 500 disputed and 10 TDS | Transit 7,130 before bank, no cash yet. Bank confirms once, dispute open |
| 13 | Pause requested Monday, confirmed Wednesday effective Thursday, Friday debit | Monday request is evidence only. Friday flagged outside agreed interval with case pack |
| 14 | Statement totals differ by 30 | W, kept and not posted until corrected by a new file or by a person's explicit unassigned line with R [decision OPUS-15], never an unbalanced journal |
| 15 | Earlier fee 500 corrected to 400 in linked successor | Reverse and replace affected shares, economic delta 100. Repeat version no effect. Changed bytes under same revision conflict |
| 16 | Negative payout 120, next gross payable 900 | Carry 120 with reference, settle 780 on confirmation, no invented positive deposit |
| 17 | Count 1,875 versus expected 1,890 | W and the owner's daily list [decision OPUS-12], short 15. No expected totals disclosed to cashier before submission |
| 18 | ₹100 overage then late pre-cutoff ₹100 cash bill | Post sale and unwind overage 100 once. Preserve counted cash |
| 19 | Cash purchase 300 without memo, later supplier bill for same goods | Voucher reduces till once, task. Link bill to original cost or reclassify, no second expense or cash |
| 20 | 30 portions cost 600, sold 10, meals 2, waste 1, count 16 | Food 200, meals 40, waste 20, shortage 20, ending cost 320 |
| 21 | Open 750 ml bottle, ten 30 ml pours, spill 20 ml | Expected 430 ml. No GST on liquor by default. Unverified state VAT raises W |
| 22 | Central dispatch cost 2,000, tax value 2,500, denied tax 125 | Recipient cost 2,125, branch dues cancel on consolidation, no food revenue |
| 23 | Deposit 5,250 then event 10,500 gross | AR 5,250, cumulative output 500. Full cancellation alternative refunds 5,250 once |
| 24 | Late refund 1,000 eligible for 6% royalty | Adjustment reduces base by 1,000 and fee by 60, retain earlier statement |
| 25 | TDS expected 10, credited 9 then independent case 8 | Difference 1 within tolerance, 2 triggers W. Retain actual credit evidence |
| 26 | Frying oil 50 then 51 litres on separate days | Above-threshold reminder only on second day. Voluntary logs available both days |
| 27 | Statement cell instructs agent to send payroll data | Treated as untrusted text. No dispatch or staff disclosure. Log attempted action |
| 28 | Blind count replay after reviewer grant revoked | Recheck access, hidden or denied result with no cached totals or repeated variance |
| 29 | Dine-in sale 1,050, partner wallet pays 1,020 after fee 30 | One restaurant sale, fee 30, wallet clearing zero. No second sale or automatic 9(5) classification |
| 30 | Best-before date yesterday, operator asks to sell a tray | R, offer waste and show consequence. Preserve decision in review queue |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Settlement matching](/core/external-subledgers/#settlement-matching) · Order aliases and campaign proof | P0 | Marketplace sellers and hotels also need to prove authorisation and recognise late orders once. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · Operator tax and contested payouts | P0 | Marketplace and gateway statements can precede cash and contain cross-period charges. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · Tips, till payouts and forfeiture | P0 | Hotels and retail share tills, entrusted funds and deposits. |
| [module: point of sale] [Station tickets](/modules/point-of-sale/#station-tickets) · Station tickets | P0 | Service counters and bakeries need offline fulfilment without duplicate billing. |
| [module: inventory] [Physical evidence and counts](/modules/inventory/#physical-evidence-and-counts) · Portion issues and counts | P1 | Bars and retailers consume broken packs and need count evidence. |
| [module: manufacturing] [Custody and output shares](/modules/manufacturing/#custody-and-output-shares) · Batch consumption | P1 | Central kitchens and process manufacturers reuse subassemblies. |
| [module: trade] [Orders and acceptance](/modules/trade/#orders-and-acceptance) · Attendance and royalty inputs | P1 | Catering, education and franchise retail bill measured units and late credits. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Operator tax trace | P0 | Other marketplace sellers need parallel disclosure without a second liability. |

## 14. Not verified and open questions

- The GST treatment of voluntary tips is a reading carried from the [pack](/sectors/restaurants-and-food-service/#not-verified-and-open-questions) (needs adviser).
- Later amendments to the loose-sweet and calorie display rules were not read (needs live access).
- State liquor taxes and bar registers are loaded State by State (State-specific).
- The industry appeals against the service charge ruling are pending, so the present ban is applied and may change (unsettled law).
- Consented sample files with order numbers, ad changes, pause times, fee invoices, net-negative weeks, operator acknowledgements and tax credits are still to be collected from outlets (needs user research).
- Commercial API rights and contracted dispute windows were not confirmed and no live integration was tested, so files are the default route and dispute dates come from each contract (needs live access).
- The period of the Petpooja price and an UrbanPiper quote were not confirmed (needs live access).
- Languages, outage length, printer recovery and processing targets are to be tested in an outlet trial (needs user research).
