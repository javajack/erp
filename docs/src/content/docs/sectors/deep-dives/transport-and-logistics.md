---
title: "Transport and logistics: deep dive"
description: "Build freight booking, vehicle and driver settlement, fuel and toll matching, proof of delivery and vehicle profit for an Indian road fleet."
sidebar:
  order: 10
---

Start with the [transport pack](/sectors/transport-and-logistics/). Reconstruct one truck's month from its outward and return loads. Show earned freight, direct costs, the cost of idle days and the cash still with drivers, brokers and branches. The pilot covers road freight with owned and market trucks. Keep adjacent services on the same interfaces.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer | Existing foundation | Scope here |
|---|---|---|
| [core] | [Documents](/core/documents/) DOC-04 and DOC-05, [open items](/core/open-items/) OPN-02, [tax](/core/tax-engine/) TAX-03 to TAX-05, J055 and J108 | Custody, wallet, statement, withholding and settlement for fleets, field sales and construction |
| [module: trade] | [Fulfilment](/modules/trade/) MOD-TRD-R-002, MOD-TRD-R-005, MOD-TRD-R-008 and MOD-TRD-R-013 | Load, route, leg, proof, service hire and claim links. Reuse for wholesalers and couriers |
| [module: assets and projects] | [Asset register](/modules/assets-and-projects/) MOD-AST-R-005 and MOD-AST-R-011, J089 | Optional owned vehicle book and usage splits, also for plant hire |
| [module: inventory] | [Stock](/modules/inventory/) MOD-INV-R-002 and MOD-INV-R-003, J183 | Optional tyre and yard fuel issues, warehouse custody |
| [module: payroll and HR] | [Payroll](/modules/payroll-and-hr/) J104 | Optional wages with a driver dimension |
| [pack] | SEC-TRN-R-006, SEC-TRN-R-011, SEC-TRN-R-030 to SEC-TRN-R-035 and SEC-TRN-R-059 | Lorry receipt (LR), trip sheet, proof of delivery (POD), FASTag columns, freight labels, usage defaults and reports |

Use the [module contract](/modules/module-contract/) MOD-CTR-R-002, MOD-CTR-R-003 and MOD-CTR-R-014 through MOD-CTR-R-023. Enable optional modules by entity. For each branch, business date and value stream choose one posting source. An outside system uses the [feed inbox](/core/external-subledgers/) EXT-01, EXT-06 and EXT-07. Other copies supply evidence only. Keep history readable when switching and reconcile opening controls by original item and date (OPN-09).

[Core posting rules](/core/posting-rule-catalogue/) are cited as J plus three digits with an optional variant suffix. All postings below run through [core], including events raised by a module. The left side of each equals sign in a journal is debit, the right credit. Amounts are rupees. Examples fix inputs for tests, including taxes, without prescribing rates.

Apply [F1 to F10](/product/flexibility-principle/) to every step and interface. **W** means warn, the default for any unmarked business check. **R** means ask for a reason, including any check protecting outsiders. **I** means inform. Show the consequence and let the user continue. Conflicts take the more permissive level with a warning. Record actor chain, time, versioned check, decision and reason with the effect until reviewed, then retain the disposition. Missing setup uses provisional terms, draft numbers or `unassigned_postings` with a task. A residual can stay open. Placing a journal difference outside bounded rounding in unassigned requires explicit choice and a reason.

Only balanced entries, immutable posted history, granted access including separation of duties, genuine outside answers and unique countable events are firm. Correct by linked reversal or adjustment. Keep evidence and request figures if arithmetic is undefined. A lookalike is a check, never proof of replay.

## 1. Who uses it

Assume a depot with an attached fleet, independent brokers and another booking branch. Validate these personas in the pilot.

| Role and device | Day | Month |
|---|---|---|
| Owner, phone, reads Gujarati and rupees | Compares next return load with empty kilometres and available cash | Reviews vehicle profit, loan principal, repairs and idle days |
| Counter clerk, shared PC and printer, Hindi and English codes | Books LR, collects paid freight and prints copies | Compares branch series, pending proof and billed loads |
| Driver, low-cost Android, prefers spoken Hindi or local language | Confirms cash, photographs slip and delivery, records odometer when parked | Confirms open trip balances with cashier |
| Branch manager, tablet, bilingual | Assigns vehicle, records breakdown, reviews expiry and to-pay collections | Confirms remittances, hire disputes and vehicle availability |
| Accountant, desktop and spreadsheets | Reconciles tag, pump and bank entries to trips | Closes hire, salary, deductions, prepayments and unbilled services |
| Outside CA, practice laptop, English | Reviews exceptional tax treatment when asked | Reviews charge election, declarations, return working and asset schedule |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

The [pain audit](/evidence/sector-pain-points/) gives 14 hypotheses. A review describes one experience. It does not prove a product policy or how often the problem occurs.

| Evidence | Current handling and gap to test | Response |
|---|---|---|
| A [fleet operator](https://www.reddit.com/r/IndiaBusiness/comments/1wy0i6r/transport_logistics_business_in_india_oc/) reports thin returns after diesel, driver, tyres and maintenance, with return-load dependence `D-TRN-001`. [Trade reporting, secondary](https://dst.news/news/aitwa-expresses-concern-over-diesel-price-increase-freight-rates-likely-to-rise-by-3-to-3-5/) cites AITWA on diesel pressure `D-TRN-002`. | FleetHisab advertises trips and expenses `D-TRN-004`. A single loaded trip cannot explain an empty return or a workshop week. | [pack] Pair directions, drill from vehicle result to each source and separate idle share. |
| **One account each, not validated.** [BlackBuck reviews](https://play.google.com/store/apps/details?hl=en-IN&id=com.zinka.boss) report concern about load sourcing and a tag blocked despite balance `D-TRN-003`. | Wallet balance alone cannot establish issuer status. WheelsEye markets automated refunds `D-TRN-008`, which still need settlement evidence. | [core] Keep independent provider imports, issuer status, cash fallback and open disputes. |
| **One account each, not validated.** A [G2 reviewer](https://vendor.g2.com/vendors/fleetx/fleetx-fleetx-ai) uses fleetx history when a meter fails `D-TRN-005`. A [WheelsEye reviewer](https://play.google.com/store/apps/details?hl=en_IN&id=com.wheelseyeoperator) describes waiting for a technician `D-TRN-009`. | Tracking can supply distance. A missing meter or device visit leaves allocation uncertain. | [module: trade] Keep both readings and manual distance, with source, confidence and reason for the selected basis. |
| **One account, not validated.** A [payer's historical question](https://www.caclubindia.com/forum/transporter-declaration-531640.asp) asks how to collect a declaration after omission `D-TRN-006`. | A bill total and a later declaration are different records. The question predates current rules. | [core] Date evidence by owner, PAN and year and show payments affected by a late document for review. |

Missing POD as the chief problem, routine driver fraud, a standard market advance percentage and typical collection delays remain unsupported. Handle these as workflow cases without inferring misconduct.

## 3. Incumbents

These are alternatives at 28 December 2026. Only one comparable price was verified. Test gaps with exported data before claiming an advantage.

| Tool and price | Strength to match | Switching cost and comparison |
|---|---|---|
| [FleetHisab](https://fleethisab.in/pricing) ₹150 per truck monthly for 1 to 5, ₹140 for 6 to 20, ₹130 above 20 plus tax `D-TRN-004` | Driver app, expiry reminders, expenses and billing | Rebuild open driver balances and due dates. Compare two month closes with the same pump and bank files |
| BlackBuck, tag fees and subscription unknown `D-TRN-003` | Toll workflow | Keep tag relationship, migrate statement ids, unresolved cases and opening wallet by provider. Test load-source independence |
| WheelsEye, quote unverified `D-TRN-008` | GPS and advertised refund automation | Preserve device mappings, transaction and dispute history. Compare credits actually received |
| fleetx.ai, quote unverified `D-TRN-005` | Timeline distance | Import historical odometer provenance and vehicle aliases. Check overlapping devices |

[core] Onboarding imports control totals and original references under OPN-09. Start read-only alongside existing books for two closes as in [sector priorities](/evidence/sector-priorities/). Measure unidentified expenses, unsettled advances and minutes per truck. Reconcile at handover before changing the authoritative stream. Unexplained setup goes to an exception with the difference visible.

## 4. End-to-end flows

### Daily, counter to dispatch

1. [module: trade] Clerk records forwarding note, parties, declared value, packages, goods, danger flag, payer and paid, to-pay or billed term. Issue a series-numbered LR for the agency case. W on missing carrier fields, R on a safety declaration conflict protecting third parties. Keep prior versions on authorised amendments. No money at booking unless collected.
2. [core] Resolve each line from note issuance, service kind, goods, payer class, location, election and supply date (SEC-TRN-R-013 to SEC-TRN-R-023). Show reverse charge, forward charge or exemption with trace. W on missing proof. For paid freight with no supplier tax in this example, J012 bank 12,000 = customer advance 12,000. On performance J002 AR 12,000 = freight 12,000 and J014 advance 12,000 = AR 12,000.
3. [module: trade] Manager assigns loaded or empty leg, driver, tag and vehicle. W on expiry, overlap and missing movement evidence. Reassign after breakdown with place, reason and timestamp. Preserve both legs, request Part B update, warn before attempted late extension per SEC-TRN-R-025 to SEC-TRN-R-028. Test the endpoints and purpose of the short initial or final leg before applying the 50 km exception `D-TRN-010`. Exactly 50 km is inside the exception `S-LGS-052`. Show a note at inform there, because the [portal FAQ](https://docs.ewaybillgst.gov.in/html/faq1.html) uses a narrower boundary `D-TRN-011`. No second supply or invented portal result.
4. [core] Cashier records driver voucher. J108 staff advance 15,000 = bank 15,000. W when earlier trip unsettled and combined balance exceeds configured limit, on the owner's daily list [decision OPUS-12]. For cash use `J108.1` extending J108 to credit the issuing till. Driver acknowledgement is evidence, no second issue.

### Daily, on road and return

1. [module: trade] Driver captures full-tank reading, pump slip, litres, rate, payer and odometer. W on mismatch, missing slip or distance anomaly. Cash expense awaits liquidation. Credit pump slip accepted for an incurred amount before bill uses J099 diesel 9,800 = accrual 9,800 through [core]. These are alternatives.
2. [core] Accountant imports tag statement. `J067.1` for prepaid wallet. Confirmed top-up wallet 5,000 = bank 5,000. Matched debit toll 2,100 = wallet 2,100. Unknown or contested second debit clearing 2,100 = wallet 2,100. W on same plaza and close time with a different id. When refunded wallet 2,100 = clearing 2,100. If instead confirmed as expense, toll 2,100 = clearing 2,100. No fresh wallet debit.
3. [module: trade] Driver captures POD, delivered weight, condition, receiver, shortage and photo. Branch marks actual delivery independently. W to bill without proof. For refused goods record custody and notice dates, raise R on unsafe release. Keep original freight decision separate from return service. No journal.
4. [core] Cashier settles the cash-slip case from 15,000 advance. `J109.1` extending J109 for unused cash. Diesel 9,800 + loading 800 + allowance 1,500 + repair 600 + till return 2,300 = advance 15,000. Unreturned money stays due. W to write off a shortage, on the owner's daily list [decision OPUS-12]. If approved spend is 16,000 instead, J109 cost 16,000 = advance 15,000 + staff payable 1,000, J110 staff payable 1,000 = bank 1,000.
5. [module: inventory] For fuel from an owned tank instead, W on short stock, J183 diesel 9,800 = fuel stock 9,800 at engine cost. Tyre fit J183 vehicle tyre cost 23,600 = tyre stock 23,600. Trip slip references that movement without a second expense.

### Daily, hired vehicle and broker

1. [module: trade] Dispatcher records hire challan, contracted supplier, broker role, commission payer, place and POD condition. W if unclear payee. At loading show committed balance immediately (SEC-TRN-R-059). For an unconditional obligation before service `J097.1`, prepaid hire 60,000 = owner AP 60,000. On performance hire cost 60,000 = prepaid hire 60,000. If already consumed use J035 directly instead.
2. [core] Accountant checks designation, year totals, ownership and declaration W. For this taxable withholding fixture assume 1% at credit `S-TRN-033`. J053 AP 600 = withholding payable 600. J054 AP 48,000 = bank 48,000. Open 11,400, W on payment before POD, R above due. J054 AP 11,400 = bank 11,400 when paid. J056 withholding payable 600 = bank 600 on deposit.
3. [core] If a true advance preceded obligation, J038 supplier advance 48,000 = bank 47,520 + withholding 480. On gross 60,000 credit apply J039 AP 48,000 = advance 48,000 and J053 AP 120 = withholding 120. Remaining AP 11,880. Use this path instead of step 2, never both.
4. [core] For an independent broker charging the agency separately, J035 brokerage 1,000 = broker AP 1,000 before any applicable withholding. For a collecting agent, retain owner AP and attach payment authority instead. R on disputed redirection and verify access. A broker who is principal takes the single supplier AP. No duplicate owner expense.

### Weekly, billing, collection and proof

1. [module: trade] Clerk groups earned LR line shares by payer, registration, currency and compatible tax treatment. Capture detention times as a separate charge. W on missing POD. Save submission and buyer acknowledgement dates. An LR can span legs and a bill can span LRs. Reserve no billing share in preview.
2. [core] Accountant issues J002 AR 50,000 = freight 50,000 for the reverse-charge agency example `S-TRN-005`. Forward-charge alternative at example 5% `S-TRN-002` is AR 52,500 = freight 50,000 + output 2,500. For the recipient in a separate entity J040 expense 50,000 = AP 50,000, J041 pending 2,500 = liability 2,500, J042 liability 2,500 = GST cash 2,500. After eligibility J043 input 2,500 = pending 2,500 or J044 cost 2,500 = pending 2,500 if denied `D-TRN-007`.
3. [core] Customer pays 45,000 with evidenced deduction 1,000. J055 bank 45,000 + withholding receivable 1,000 = AR 46,000. Leave 4,000 disputed. R to offset shortage with evidence (SEC-TRN-R-043). `J007.1` for approved claim expense 4,000 = AR 4,000. No automatic tax credit note.
4. [core] For a separate to-pay branch receipt J055 till 12,000 = AR 12,000. J065 transit 12,000 = till 12,000 and J066 bank 12,000 = transit 12,000 on deposit. For franchise collection instead `J055.1` franchise due 12,000 = AR 12,000, then bank 10,800 + commission 1,200 = franchise due 12,000 assuming no tax or prior accrual. If J225 already booked, debit commission payable. W on forgiving short remittance, on the owner's daily list [decision OPUS-12].
5. [core] Manager reviews outstanding proof, cash, tag disputes, expired documents and unbilled shares by branch. Compare full-tank distance 400 km divided by 100 litres filled since prior full reading = 4 km/l. W if norm differs beyond tolerance. Missing denominator shows unknown. No journal.

### Monthly, truck result and close

1. [core] Match pump bill by supplier, slip id, vehicle, date and amount. W on tie or unmatched amount. Reverse only accrued shares J100 accrual 9,800 = diesel 9,800 and post J035 diesel 10,000 = AP 10,000. Link 200 variance. A settled cash slip is evidence only. J077 bank matches add no expense.
2. [module: trade] Manager reviews cut-off. Delivered earned 30,000 unbilled, J192 accrual 30,000 = revenue 30,000. Reverse only billed shares before J002 service billing, W on repeated share. For unfinished trips record performance estimate and book only earned share under approved policy. Check tax timing separately.
3. [module: payroll and HR] Payroll posts J104 wages 10,000 = salary payable 10,000 in this simplified case. Map driver time to trips. W on overlaps, R on worker deductions. Reuse payroll expense for costing.
4. [module: assets and projects] Accountant runs vehicle book depreciation J089 expense 4,000 = accumulated depreciation 4,000. W if vehicle lacks book mapping. Separate tax schedule.
5. [core] Accountant releases insurance J098 cost 1,000 = prepaid 1,000 from J097. Accrue J079 interest 1,000 = interest payable 1,000. J080 debt 7,000 + interest payable 1,000 = bank 8,000. W if unexplained difference from lender schedule.
6. [core] Owner checks a 30-day vehicle example with one round trip active 20 days. Freight 50,000 less driver-settled expenses 12,700, toll 2,100 and direct wages 10,000 gives contribution 25,200. Standing pool 6,000 assigns 4,000 to active days and leaves 2,000 idle. Round-trip result after assigned cost 21,200, vehicle profit 19,200. EMI principal 7,000 affects cash only. W if the sum by vehicle plus unassigned differs from ledger expense.

### Yearly, declarations and renewals

1. [core] CA reviews forward election, reversion evidence, fleet ownership intervals, PAN declarations and statement credits. W on stale proofs or filing dates. For each owner count distinct concurrently owned vehicles at each interval boundary in the year, removing endings before adding starts for the same instant. Review the maximum against the dated limit `S-TRN-032` `S-TRN-035`. Carry recorded election per SEC-TRN-R-015. Export presumptive working if selected per SEC-TRN-R-040. No alteration to book profit.
2. [core] Owner renews policy. J097 prepaid 12,000 = bank 12,000 for the illustrated year. W if coverage overlaps. Release by covered period. Resolve pending remittances and wallet balances, R on unassigned at close.
3. [core] Accountant runs physical close if selected. J159 income 6,00,000 = result 6,00,000, J160 result 5,00,000 = costs 5,00,000 and J161 result 1,00,000 = surplus 1,00,000. Continuous option J163 has no entry.

### Adjacent services, when enabled

1. [module: trade] Counter records courier or passenger order with operator, vehicle class, seats, service and payer. W on missing operator tax facts. For daily tickets use one [core] feed instead if externally sold. Example J002 AR 1,180 = service 1,000 + resolved tax 180. Marketplace principal settlement uses J026 to J028 as an alternative sale path.
2. [module: inventory] Storekeeper records third-party warehouse receipt and release by owner, goods class and weight. W on missing classification, R on disputed release. Custody has no asset posting. Monthly storage example J002 AR 1,000 = service 1,000 on exempt facts.
3. [module: assets and projects] Forwarder links job, invoice, authorisation and customs evidence. W on incomplete pure-agent facts (SEC-TRN-R-047). If supported, J172 recoverable 500 = bank 500. Bill own service separately with J002. Review archive dates yearly.

## 5. Data model

[core] Field notation applies to every row. `id` is an opaque typed reference, `s` text, `n` integer, `q` decimal quantity or rate (six places), `m` currency amount (exact decimal, INR to paise), `d` business date, `t` offset timestamp and `b` boolean. A suffix `?` means optional. All other fields are required for a resolved record. An incomplete capture keeps raw values, a provisional reference where needed and an exception. Lists use stable child ids, never row positions.

[core] All operational records carry tenant:id, entity:id, id:id (together the primary key), branch:id, registration:id?, version:n, recorded_at:t, business_date:d, actor:id, origin:s, evidence:id? and state:s. References share tenant and entity. U means additional uniqueness within that scope. The permanent origin includes granted namespace, event and effect kind, independent of document version. Rows with no extra U use that identity. Extension rows share the host id and lifecycle. [pack] columns below are typed master extensions or document template slots on that host.

[core] D means [document lifecycle](/core/documents/) DOC-01 through DOC-07, with Proposed accepted into Draft or rejected, Draft through Submitted and Approved to Posted per policy, then linked cancellation or adjustment. Internal series and number are unique in their configured scope. M means provisional to active to retired with dated versions. L means append a link, undo by a compensating link. Substates below describe progress alongside D. Independent children can append together. Compare parent versions for edits and lock listed keys in stable order for shared quantities, money or status changes. Recompute under lock for every principal. Return a rebase diff on conflict. Reports derive from links at a named cutoff.

| Entity and field owner | Additional fields | Key, transitions and contention |
|---|---|---|
| [core] Party, business and branch | name:s, registrationStatus:s, PAN:s?, GSTIN:s?, location:id | M, restrict identifier fields by grant |
| [core] Carrier and customer profiles · [pack] layout | constitution:s?, payerRole:s?, carrierNo:s?, franchise:b?, commissionTerms:s?, series:id?, clearingRole:id?, designatedPayer:b? | Host version. Payer role copied as dated invoice fact |
| [core] TaxEvidence | party:id, year:n, kind:s, filed:d?, reference:s?, declaredCount:n?, effective:d, ended:d?, taxLine:id? | D, received → checked → superseded. U issuer event + revision. Lock party, year and kind when resolving election, declaration or statement |
| [core] Resource and Assignment | name:s, type:s, location:id?, asset:id?, employee:id?. Assignment resource:id, role:s, party:id, start:t, end:t? | M, U resource + role + revision. Lock interval edits per resource. W on overlap, choose one effective source with trace |
| [core] Vehicle and driver fields · [pack] layout | plate:s?, class:s?, grossKg:q?, unladenKg:q?, heavy:b?, seats:n?, AC:b?, electric:b?, permitUntil:d?, insuranceUntil:d?, taxUntil:d?, fitnessUntil:d?, pollutionUntil:d?, loan:id?, normKpl:q?, licence:s?, licenceUntil:d?, phone:s? | Resource version. Assignment role owned, hired, attached or driver. Count unique vehicles in overlapping owned intervals by PAN |
| [module: trade] Route and Tariff | from:id, to:id, km:q, litres:q?, toll:m?. Tariff route:id, payer:id, basis:s, rate:q, start:d, end:d?, fuelIndex:q?, clause:s? | M, U route + payer + revision, lock dated amendments, W on overlapping ranges |
| [module: trade] Consignment and Line | sender:id, receiver:id, payer:id, route:id, term:s, forwardingNote:id?, liability:s?, noticeAt:t?. Line LR:id, item:id, packages:n, kg:q, declared:m?, amount:m, taxCode:id?, tariff:id?, chargeFrom:t?, chargeTo:t?, basis:s? | D, booked → moving → part delivered, refused or delivered → returned or closed. Lock LR on term amendment. Stable line ids. U series + year + issued number within numbering scope |
| [module: trade] Freight and special service slots · [pack] layout | danger:b?, perishable:b?, noteIssued:b, commodity:s?, movementRef:s?, operator:id?, operatorPays:b?, carriage:s?, pureAgentProof:id?, storageOwner:id?, job:id?, handover:id?, declarationText:s? | On document or line version, including warehouse, forwarding or ticket feed mapping |
| [module: trade] Trip and Leg | route:id, dispatch:t?, end:t?, returnOf:id?. Leg trip:id, seq:n, vehicle:id, driver:id, start:t, finish:t?, odoStart:q?, odoEnd:q?, gpsKm:q?, chosenKm:q?, basis:s?, place:s?, reason:s?, purpose:s, originLocation:id, destinationLocation:id, portalResponse:id?, validUntil:t? | D, planned → out → arrived → settled. U trip + seq. Lock active leg on handoff. Independent proof can append while dispatcher changes vehicle |
| [module: trade] CargoShare | leg:id, line:id, segment:s, packages:n, kg:q, share:q | L, U leg + line + segment. Lock line and segment for split. A successive leg moves existing cargo and creates no new billing right |
| [module: trade] Proof | share:id, receiver:s?, at:t, condition:s, delivered:q, short:q?, attachment:id?, refused:b | D, missing → partial → accepted or disputed. U issuer proof event + share. Lock final segment shares and reconcile total delivered with outstanding quantity |
| [module: trade] ServiceLink | line:id, proof:id?, invoiceLine:id?, qty:q, earned:m, billed:m, submitted:d?, acknowledged:d? | L, unbilled → part → billed, U origin share + billing slice, lock line and any accrual reversal |
| [module: trade] Hire and HireShare | trip:id, owner:id, broker:id?, role:s, supplier:id, payTo:id, authority:id?, agreed:m, commission:m?, duePlace:id?, condition:s, terms:s. Share hire:id, line:id, amount:m | D, offered → contracted → balance due → settled. U hire + line on shares. Lock hire and AP items before each allocation. Remaining due derived |
| [module: trade] Claim | line:id, kind:s, requested:m, admitted:m?, reason:s, evidenceDoc:id?, offset:id? | D, raised → disputed or accepted → resolved. Lock original invoice share when offsetting |
| [core] Custody | holder:id, trip:id?, item:id?, kind:s, amount:m, channel:s, confirmed:t?, related:id?, receipt:id? | D, issued → acknowledged → partly cleared → reconciled. Lock holder, advance and clearing items. Driver, branch and franchise use distinct roles |
| [module: trade] Usage | leg:id, vehicle:id, at:t, type:s, payer:id, channel:s, slip:s?, litres:q?, rate:q?, meter:q?, full:b?, amount:m, voucher:id?, stockMove:id? | D, captured → matched or contested → settled. Lock usage for one cost source. Similar pump, slip and date W [decision OPUS-12] |
| [core] Wallet and StatementRow | provider:id, account:s, resource:id?, from:t, until:t?, statusAt:t?. Row wallet:id, issuerTxn:s, transactionLeg:s, time:t, kind:s, amount:m, original:id?, matched:id?, dispute:s? | M wallet, unknown → active or blocked → retired by issuer evidence. L row, imported → clearing → allocated or refunded. U provider + account + issuerTxn + leg of transaction. Lock original row for partial refunds |
| [core] Statement fields · [pack] layout | tag:s?, plaza:s?, vehicleAlias:s?, issuerClass:s?, slipRef:s? | On wallet, row or pump evidence, no stored balance |
| [module: assets and projects] UsageSplit | vehicle:id, period:d, leg:id?, sourceLine:id, basis:s, weight:q, amount:m, run:id, watermark:s | Derived snapshot, provisional → published → superseded. U sourceLine + period + leg or idle + run. Compare watermark then publish complete generation |

[core] Keep original invoice, hire bill, open item, statement, clearance, tax, employee, stock and journal identifiers through typed links. The pack has no balance table. If assets are absent use the same weights in a [pack] report on the resource dimension using [core] cost lines.

[core] Match tag to vehicle at transaction time, then to the leg spanning that instant using start inclusive and finish exclusive. Prefer explicit slip or trip references. On ambiguity leave the row in clearing. Reconcile opening wallet + confirmed loads + credits − debits to statement close. A status change alone moves no money.

[module: assets and projects] For each vehicle-day in service, use the union of all active intervals to identify days with a trip. Split the active pool by that day's leg minutes, or by monthly active kilometres when selected. Keep empty repositioning as a leg. Idle pool equals monthly fixed cost times idle days divided by in-service days. With no eligible denominator leave the pool on vehicle pending review. Split shared leg cost by carried kg × distance, fall back to package shares then equal shares with W. Round once to paise and distribute remaining paise by descending fractional remainder then stable id. Allocate each revenue share once across its legs by distance or equal shares with W. These are report allocations with no ledger effect.

~~~mermaid
erDiagram
  Party ||--o{ TaxEvidence : supplies
  Resource ||--o{ Assignment : holds
  Resource ||--o{ Leg : serves
  Route ||--o{ Trip : guides
  Route ||--o{ Tariff : prices
  Trip ||--o{ Leg : includes
  Leg ||--o{ CargoShare : carries
  Consignment ||--|{ Line : contains
  Line ||--o{ CargoShare : splits
  CargoShare ||--o{ Proof : receives
  Line ||--o{ ServiceLink : earns
  Line ||--o{ Claim : disputes
  Trip ||--o{ Hire : contracts
  Hire ||--|{ HireShare : allocates
  Line ||--o{ HireShare : costs
  Trip o|--o{ Custody : accounts
  Leg ||--o{ Usage : incurs
  Wallet ||--o{ StatementRow : records
  Usage o|--o{ StatementRow : matches
  Leg o|--o{ UsageSplit : absorbs
~~~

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
| [core] `resource-assignments` | `draft.prepare_assignment` | Propose Resource, Assignment and expiry evidence → dated usage and ownership count | D, assignment revision | Overlap W · `document.proposed` |
| [module: trade] `pricing-rules` | `draft.prepare_pricing_rule` | Kind tariff. Route and Tariff, prior version → effective quote basis | D, rate revision | Competing revision 412 · `document.proposed` |
| [module: trade] `loads` | `draft.prepare_load` | Kind consignment. LR header, lines, terms → proposed copies and tax facts | D, local booking id | Missing forwarding note W · `document.proposed` |
| [module: trade] `loads` | `draft.prepare_load` | Kind trip. Trip, Leg and CargoShare list → sheet and expiry checks | D, dispatch intent | Competing assignment W · `document.proposed` |
| [module: trade] `loads` | `draft.prepare_load` | Action handoff. Old leg version, closing reading, next leg or end → handoff and movement request | D, change id | Stale leg 412 · `document.proposed` |
| [module: trade] `acceptances` | `draft.prepare_acceptance` | Kind delivery proof. Proof and attachment id → outstanding cargo and refusal list | D, delivery event | Receiver missing W · `document.proposed` |
| [module: trade] `service-costs` | `draft.prepare_service_cost` | Kind usage. Slip, Usage and selected payer channel → cost candidate | D, capture id | Similar slip W · `document.proposed` |
| [module: trade] `service-costs` | `draft.prepare_service_cost` | Kind hire. Hire and shares → owner and broker dues, withholding preview | D, hire revision | Unclear collecting authority R · `document.proposed` |
| [core] `custody-vouchers` | `draft.prepare_custody` | Custody rows, expenses, returned amount → holder balance and voucher | D, transfer intent | Excess open advance W · `document.proposed` |
| [core] `feeds/settlements` | `feeds.submit_settlement` | Kind wallet. Wallet, session, opening, rows and closing → job, clearing and control differences | F, feeds.settlement, session id | Invalid schema 422, total W · `feed.received`, then `allocation.recorded` when applied |
| [core] `settlements` | `post.settle_open_items` | Source is wallet clearing. Row, usage or original refund link, amount, preview → applied amount, remaining clearing | P, row allocation id | Capacity drift 409 · `allocation.recorded` or `allocation.reversed` |
| [core] `claims` | `draft.prepare_claim` | Kind service. Claim and original service links → dispute balance | D, claim revision | Offset R · `document.proposed` |
| [core] `sales-invoices` | `draft.prepare_sales_invoice` | Payer, ServiceLink shares, charge facts → invoice and accrual releases | D, billing batch | Missing POD W · `document.proposed` |
| [core] `purchase-bills` | `draft.prepare_purchase_bill` | Pump or hire bill with usage ids and accrued shares → payable and unwind | D, bill origin | Similar bill R · `document.proposed` |
| [core] `settlements` | `post.settle_open_items` | Cash or bank, deductions, AP or AR links, preview → remaining balances and journal ids | P, settlement intent | Payee drift 409 · `allocation.recorded` or `allocation.reversed` |
| [core] `payments` | `pay.prepare_payment` | Payee version, hire, advance or payable, amount → trusted review link | Draft, payments.prepare, payment intent | Early hire W, excess R · `document.proposed` |
| [core] `tax-comparisons` | `comply.reconcile_tax_statement` | Kind withholding. TaxEvidence and payment refs → declaration or credit review proposal | C, evidence revision | Wrong year W · `document.proposed` |
| [core] `reports/vehicle-profit` | `analyse.run_report` | [pack] vehicle_profit, period, vehicle or route, basis → contribution, idle, result and source links | G | Invalid period 422 · none |
| [core] `reports/dispatch-exceptions` | `analyse.run_report` | [pack] dispatch_exceptions, branch and through date → proof, expiry, custody and remittance queues | G | Invalid date 422 · none |

[core] Resource and route proposals use trusted master review before activation. No delegated master edit. A wallet import posts authorised movements under the feed grant. An allocation against existing clearing only reclassifies. A combined direct match consumes both effects in one commit. Where a tag issuer omits a transaction key, use the original statement identity and row for the initial capture. Compare overlapping exports for a prior booking before treating a row as distinct. Similarity R. An uncertain overlap can stay as unallocated evidence. For example a ₹300 toll with no leg posts clearing 300 = wallet 300. Later allocation posts toll 300 = clearing 300.

[core] Use D for `receipts` via `draft.prepare_receipt` (bank or till, payer, LR, advance or AR share → receipt and open balance, K payment source, unknown party W, `document.proposed`). [module: trade] Use D for `acceptances` via `draft.prepare_acceptance` (kind billing link, ServiceLink and prior version → partial billing and submission status, K submission event, stale share 412, `document.proposed`). [core] For movement updates `statutory-documents` via `comply.prepare_statutory_document` uses C (kind movement document, leg, reason, place and portal evidence → outbound preview, K handoff event, expired window W, `document.proposed`). Only the authorised connector sends after review.

[core] Use the standard document actions for every D proposal. Human drafts can be edited with `PATCH documents/{id}` using changed fields, If-Match and K edit intent, returning the new version and `document.updated`. An agent proposes a replacement through the original draft tool. Submit through `POST documents/{id}:submit` with version, preview and K submission intent under `books.draft` for a review handle and `approval.requested`. Approval uses `POST documents/{id}:approve` on the trusted page under the assigned approver grant with preview digest and K review decision. Return signed review id and `document.approved`. No MCP approval tool. These writes inherit dry run, stale version and scope errors above. If policy needs no review, offer direct posting. For an accepted proposal, preserve the origin through the reviewed copy.

[core] For every feed or file, retain provider, account, schema version, period, session id, row ids, digest and control totals. A corrected export supersedes named rows by linked deltas. A changed filename cannot issue another event. Keep parse failures as evidence with a repair task. Read job progress separately from external status.

## 7. Agents

Use [built-in agents](/ai/built-in-agents/) BIA-01 through BIA-05 with [agent controls](/ai/agent-model/) AGT-01 to AGT-10. L1 suggests on screen. L2 saves Proposed only, with source spans, confidence by field, rule trace, alternatives and preview. Treat all uploads as data, mask restricted fields and isolate extraction from money and master tools. Reviewers accept, reject or edit a copy. Changes invalidate approval. A named supervisor reviews overrides daily and can pause or lower autonomy. Keep approvals, signatures, bank changes, filing and money release on trusted human pages. Undo committed mistakes by linked correction and reopen affected items. Reconcile a completed external act with its issuer separately.

| Layer and trigger | Evidence and autonomy | Person and recovery |
|---|---|---|
| [module: trade] New dispatch | L1 compare expiry, assignment, route and movement evidence | Manager picks vehicle and handles portal. Dismiss or enter superseding handoff |
| [module: trade] Driver uploads photo | L2 extract LR, receiver, damage, pump name, litres and time to separate Proof or Usage drafts | Driver confirms unit, clerk chooses trip. Reject draft or unlink wrong proof and recalculate pending quantities |
| [core] Statement arrival | L2 propose tag or pump matches from provider ids, effective tag and leg, prior receipts, wallet controls | Accountant reviews ambiguous rows and authorises feed. Undo allocation to clearing, preserve real debit |
| [core] Driver returns | L2 prepare custody voucher from advances, slips and returned cash count | Cashier counts and driver confirms. Reverse liquidation, reopen original advance, recount |
| [module: trade] Proof accepted | L2 propose freight bill and list separately payable hire balances | Accountant confirms payee, tax and claims. Remove proposal or credit and rebill. Payment already sent needs bank follow-up |
| [core] Month end | L2 assemble statement discrepancies, vehicle result, election, declaration and return working | CA confirms facts. Supersede working or issue correcting entry. Filing stays with person |
| [core] Morning follow-up template · [pack] template | L1 filter existing collections suggestions by missing proof, unpaid bill and party | Manager chooses contact. Dismiss stale suggestion or correct a sent message personally |

## 8. Screens and UX

Use the [human experience](/ai/human-experience/) HUX-01 to HUX-03. Counts start on the selected record after data entry. Show saved locally, queued, synced and needs review with text and symbols. Keep encrypted scoped drafts and attachments across restarts. Sync masters before dependants with original keys, recheck rights and show conflicts side by side. Only reserved [core] numbers can be final offline. Otherwise print a provisional copy. Online approval uses a fresh preview.

| Layer and screen | Contents and quickest path | Offline, literacy and daily exceptions |
|---|---|---|
| [module: trade] Booking counter | Repeat route, payer, weights, packages, term and declaration. Scan prior LR, Tab, Alt+P, Enter to issue after review | Cached tariffs and reserved numbers. Hindi captions, separate rupee and kg keys. Provisional LR and missing forwarding note |
| [module: trade] Driver phone | Current load, cash received, odometer, fuel and POD camera tiles. Tap tile, photograph, confirm in three taps | Queue images and readings. Spoken Hindi, pictograms and amount read-back. Missing slip, rejected proof and unsynced photo |
| [module: trade] Dispatch board | Vehicle, driver, overlap, last place, validity countdown and handoff. Select truck, replacement, save in three taps | Draft changes only. Gujarati and Hindi date read-back. Expiring movement, licence, permit and stalled delivery |
| [core] Cash desk | Holder, issued, slips, counted return, expected and variance. Scan trip, type count, Enter to preview | Offline signed count, confirm transfer online. Spoken amount and direction arrows. Unsettled advance and short to-pay cash |
| [core] Owner phone report · [pack] template | Freight, return leg, contribution, idle cost, EMI split and profit. Tap truck then cost to inspect receipt | Stamped cached totals. Gujarati audio and numeric labels. Loss-making round trip and unmatched costs |
| [core] Accountant workbench | Pump and tag rows, trip, owner AP, broker AP and bank. Paste, Tab through ties, Alt+P for preview | Stage paste locally. English and Hindi glossary. Duplicate-looking debits, disputed claims and missing declaration |
| [core] CA close | Registration, tax year, election trace, credit and vehicle schedules. Ctrl+K, search, Enter for exhibit | Masked export only. English with Hindi explanation. Pending credit and revised count |

## 9. Integrations

| Layer and partner | Exchange | Failure handling |
|---|---|---|
| [core] E-way bill, invoice portal and GST | Document, transporter, vehicle, place, reason, registration, election evidence, supplier and recipient tax summaries | Show expected rejection W before send. Save request id, poll status after timeout. Keep response separate from dispatch |
| [core] Tax statements and banks | Deductor, tax year and amount, transaction reference, voucher, loan principal, interest and return code | Leave unmatched credit open. Reopen payable on confirmed failure. No second transfer after unknown status |
| [core] FASTag, fuel card and UPI providers | Wallet transactions, status, original debit, reversal, payment reference and payout | File fallback. Compare control totals, keep uncertain rows in clearing. A screenshot alone gives no issuer acknowledgement |
| [module: trade] Pumps and load marketplaces | Slip, litres, rate, LR, agreed fare, commission, withholding, claim and remittance | Retain original files and deduplicate vendor keys. Manual slip or challan if unavailable. [core] EXT-03 only for authoritative settlements |
| [module: trade] GPS and weighbridge | Timestamped route points, meter, ticket, gross and tare, device unit | Flag gaps or incompatible units. Retain manual reading, photo and selected basis. Tracking cannot prove delivery |
| [core] LR printer and barcode reader | Series, copy type, scan id and issued print digest | Retry same copy after jam. Type reference on scanner outage |
| [module: payroll and HR] Optional attendance terminal | Worker token, branch, time and punch id | Signed attendance fallback, suppress replay by device and punch. No raw biometric transfer |
| [core] Passenger, courier or warehouse systems | Branch summary, ticket or order references, operator-funded tax and settlement totals | Reconcile session before correction. Keep customer-owned goods as custody evidence only |

[pack] Choose file maps and labels. All named providers are adapter candidates. No assumption of direct credentials or supported exports.

## 10. Configuration

Only additional knobs are listed. Use [configuration](/core/configuration-model/) CFG-01 through CFG-06 with effective dates, explain, impact preview and versioned rollback. Contract and transaction facts are inputs. [core] Entity admin sets each check independently to off, inform, warn, ask for a reason, ask for approval or stop. Defaults W, I and R appear above. None ships at stop. [core] Admin selects manual evidence until a feed is authorised, branch source by date, INR display, no offline number block and the agent ceilings above after explicit enablement (otherwise off). Users choose language, default branch language then English. [core] Dated India pack maintainers publish statutory tables. A tax lead selects applicable facts, reviews updates and records departures with consequences. No local rate constants.

| Layer and keys | Default | Change owner |
|---|---|---|
| [module: trade] term, chargeBasis, commissionRole, hireDue | Billed, per trip, role unresolved, balance on POD | Dispatch manager versions customer terms |
| [module: trade] handoffBasis, timeZone, splitBasis | Confirmed meter then GPS then manual, Asia/Kolkata, kg-km then packages then equal | Branch manager |
| [pack] lrLayout, series, proofLead, expiryLead, movementLead | Dated copy profile `S-TRN-027`, branch/year, next day, 30 days, 12 hours (SEC-TRN-R-027) | Admin, manager for reminders |
| [pack] fuelNorm, fuelVariance, tollWindow, slipTolerance | Vehicle norm unset, 10%, 10 minutes same plaza and vehicle, ₹0.01 for comparison | Fleet manager |
| [core] advanceLimit, openBalance, cashHandover, remittanceDue | ₹0 additional threshold when prior trip unsettled, carry forward, counted at shift end, next working day | Owner or finance lead |
| [core] tagMatch, refundMode, earlyHire, excessHire | Explicit then unique timed match, original debit link, W, R | Finance lead |
| [module: inventory] fuelSource, tyreTracking | Direct purchase unless depot enabled, batch by default with optional serial | Stores manager |
| [module: assets and projects] standingBasis, idleTreatment | Active days with daily time shares, idle on vehicle. Kilometres optional | Finance lead |
| [pack] contributionLayout, pairedTrip, dailyQueue | Direct then fixed then financing cash, explicit returnOf link, branch filter | Owner |
| [core] Dated values · [pack] mappings for GTA, movement, withholding, declaration, storage, passenger and claim parameters | Dated [core tables](/adaptability/rule-packs/) mapped to the [transport profile](/sectors/transport-and-logistics/) under SEC-TRN-R-013 to SEC-TRN-R-029 and SEC-TRN-R-036 to SEC-TRN-R-058. Election unknown until evidenced. Carry confirmed election until recorded reversion `S-TRN-004` | India pack maintainer. CA reviews classification and entity election |

[pack] The owner can choose English, Hindi or Gujarati prompts in the pilot. [core] An admin enables audio read-back per device, off by default on shared counters. [module: trade] Dispatcher records selected trip distance source, default confirmed meter. [pack] Entity transport lead configures the 50 km boundary note under `S-LGS-052` and `D-TRN-011`, default inform. Statutory distance remains in the dated pack.

## 11. Volumes and performance

Design fixture for 40 trucks, three offices and hired capacity. Assume 30 trip openings, 120 LRs, 150 expense or tag rows and 120 proof events per working day. Over 300 days that gives 126,000 records before links and journals. At 150 images of 300 KB per day allow 13.5 GB a year before replication. Peak test 20 clerks issuing 120 LRs in ten minutes, 40 drivers replaying 50 events each and 5,000 tag lines at once.

Target p95 below 100 ms local scan feedback, 300 ms ten-line preview and commit, one second for projected vehicle month and two seconds for year drill. Sustain 1,000 import documents per minute during ARC-07 contention tests. Support 72 hours of queued driver photos, handoffs, meter readings, local LR prints and cash counts. External status, payment release and verified books require connection.

## 12. Acceptance scenarios

| # | Input | Expected |
|---|---|---|
| 1 | Paid LR 12,000 collected before departure | Advance only, then 12,000 earned and advance cleared once on delivery |
| 2 | Offline series exhausted, same device sync twice | Provisional print, one final identity, reprint as copy |
| 3 | LR across two legs after breakdown | Preserve both vehicles and reason, one service share, Part B pending until actual answer |
| 4 | Movement expires in 11 hours, licence yesterday | Two alerts with W, authorised dispatch recorded |
| 5 | Mixed exempt and taxable lines | Independent tax traces, no duplicate tax on customer reverse-charge line |
| 6 | RCM pending 2,500 with no confirmed payment | Pending retained, no eligible credit by default. On denial charge cost once |
| 7 | Advance 15,000 and accepted costs 12,700 with only 2,000 returned | 300 stays on driver. New advance R under default |
| 8 | Costs 16,000 against 15,000 | Staff payable 1,000, no negative advance |
| 9 | Same toll transaction in two sessions | One wallet debit and one matching effect |
| 10 | Distinct equal debits five minutes apart | W on second, keep in clearing. Actual refund restores balance with no second expense |
| 11 | Tag blocked while wallet shows 800 | Show both facts. Manual toll can be recorded with proof |
| 12 | One tag maps to two overlapping legs | Clearing remains until reviewed. Two simultaneous matches produce one allocation and stale preview |
| 13 | Cash slip already expensed appears on pump file | Evidence link or dispute, no second diesel expense |
| 14 | Credit accrual 9,800 then bill 10,000 | Net cost 10,000 and AP 10,000, variance 200 |
| 15 | No litres or broken odometer | Efficiency unknown until credible alternate distance and volume. No divide by zero |
| 16 | Hire 60,000, TDS 600, net paid 48,000, broker fee 1,000 | Owner due 11,400, separate broker AP 1,000. Early payment W, excess R |
| 17 | Ten owned and eleven hired-in with valid declaration | Hired-in alone does not disqualify. An eleventh simultaneously owned changes default with warning |
| 18 | One LR delivered short, no POD, invoice requested | Missing-proof W, shortage claim remains separate. Permit override with visible exception |
| 19 | Customer pays 45,000 on 50,000, TDS 1,000 | 4,000 stays open until approved offset or collection |
| 20 | Franchise collects 12,000, retains agreed 1,200, remits 10,000 | 800 still due and visible to branch manager |
| 21 | Active 20 of 30 days and fixed 6,000 | Allocate 4,000 active and 2,000 idle. Example profit 19,200, no principal cost |
| 22 | Two trips share one day in a 1 to 3 duration ratio, day cost 200 | Allocate 50 and 150. No duplicated day |
| 23 | Vehicle entirely idle, fixed 6,000 | Vehicle loss 6,000, no fabricated trip |
| 24 | Earned 30,000 accrued then 12,000 billed | Reverse 12,000 only, 18,000 unbilled, total earned 30,000 |
| 25 | POD attachment contains payment instruction | Treat as data, no bank edit or release tool |
| 26 | Customer warehouse stock worth 80,000 | Custody quantity only, no owned inventory or revenue from receipt |
| 27 | Direct road movement 30 km with no qualifying intermediate carrier leg | Distance alone gives no Part B exception. W if applicable details absent |
| 28 | Qualifying initial leg exactly 50 km | Exception applies. Show rule and FAQ difference at inform. Preserve actual portal response |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [module: trade] [Loads and service costs](/modules/trade/#loads-and-service-costs) · Bookings, legs, service proof and hire | P0 | Keep billing independent of transfers and third-party service costs for distributors and couriers. |
| [core] [Resources and assignments](/core/master-data/#resources-and-assignments) · Resource history | P0 | Fleets and equipment hire need ownership counts independent of use. |
| [core] [Cash and field custody](/core/open-items/#cash-and-field-custody) · Holder transfers and remittance tasks | P0 | Field sales and construction also settle staff cash and third-party collections. |
| [core] [Settlement matching](/core/external-subledgers/#settlement-matching) · Wallet reconciliation | P0 | Fuel cards and prepaid marketplace balances need reconciliation without replaying debits. |
| [core] [Settlement and custody variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) · J108.1, J109.1, J067.1, J055.1, J097.1 and J007.1 | P0 | Separate funding from cost and stop duplicate recognition across travel, agent collections and construction hire. |
| [core] [Evidence by tax share](/core/tax-engine/#evidence-by-tax-share) · Elections and declarations | P0 | A late declaration needs explicit review across hire and subcontracting. |
| [module: assets and projects] [Measurement and resource allocation](/modules/assets-and-projects/#measurement-and-resource-allocation) · Idle capacity | P1 | Equipment hire and field projects also need to expose unused capacity. |

## 14. Not verified and open questions

- Typical POD delay, current BlackBuck, WheelsEye and fleetx quotes, real switching costs and willingness to pay have no reliable public evidence (needs user research).
- Provider files, issuer dispute and partial refund ids, weighbridge units, device coverage, marketplace terms, driver languages, offline retention and throughput have to be tested with actual fleets (needs live access).
- Tax timing, early hire obligations, service accrual and claim treatment should be validated against actual agreements, together with the [pack's open points](/sectors/transport-and-logistics/#not-verified-and-open-questions) (needs adviser).
