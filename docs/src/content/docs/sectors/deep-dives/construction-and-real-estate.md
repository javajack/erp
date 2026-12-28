---
title: "Construction, contractors and real estate: deep dive"
description: "Build site expense capture, running bills, retention, job margin and separate buyer-fund controls for contractors and developers."
sidebar:
  order: 5
---

[pack] The owner needs three answers for each job. How much have we earned? What can we collect today? How much of the money at site is still with a supervisor? Keep development sales separate from client work even when the same company does both. Use the [sector pack](/sectors/construction-and-real-estate/) for terms, classifications and printed forms.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Owner and existing contract | Scope and reuse |
|---|---|
| [core] [Dimensions](/core/dimensions-and-books/), [documents](/core/documents/), [open items](/core/open-items/) | Project and site references, staff advances, receivables, controlled bank balances and tax. Also used by logistics and field sales. |
| [module: assets and projects] [Project cost and billing](/modules/assets-and-projects/) MOD-AST-R-005, MOD-AST-R-014 and MOD-AST-R-015 | Contract versions, work measurements, costing, certified shares, time and cumulative earnings. Reuse for installations, service milestones and government supply contracts. |
| [module: trade] [Orders and billing](/modules/trade/) MOD-TRD-R-022 | Commitments, subcontract orders, receipts, bills, customer schedules and differences shared with wholesale. |
| [module: inventory] [Custody](/modules/inventory/) MOD-INV-R-005 | Site stores, in-transit and client-owned material as in job work. |
| [module: payroll and HR] [Payroll](/modules/payroll-and-hr/) | Muster, time, advances and claims shared with factories. |
| [pack] SEC-CON-R-001 to SEC-CON-R-050 | Bill of quantities (BOQ) headings, running-account (RA) formats, measurement sheets, deduction names, scheme parameters and reports. Specialist property management can feed references and values. |

## 1. Who uses it

[pack] Design for a contractor with multiple sites and an optional developer desk. Pilot with English, Hindi and Marathi. Literacy and visit patterns are design assumptions.

| Role and device | A day | A month |
|---|---|---|
| Storekeeper and supervisor, shared Android phone, recognises supplier and item pictures | Take delivery, photograph cash vouchers, count labour and hand cash over | Count stores, hand back cash and explain missing proof |
| Site engineer, tablet, reads drawings and local units | Measure completed quantities, mark variation, attach signed sheet | Compare claim and certificate, explain rejected quantities |
| Branch manager, laptop and phone, bilingual | Review commitments, approve vouchers within grant, follow up missed measurements | Refresh remaining cost, sign off site exceptions and inspect guarantees |
| Accountant, desktop, English and local voucher text | Match advances, supplier bills, receipts and deductions | Run revenue, reconcile taxes, project account and retentions |
| Owner, phone, prefers site cards and actual rupees | Prioritise funding and chase overdue certificates | Review forecast margin and decide whether to rebid |
| Developer desk, desktop and phone, buyer language | Record unit demand, buyer receipt, handover or defect | Reconcile deposit tasks, certificates and disclosure schedule |
| Outside CA, scoped laptop | Review a disputed rate or deduction on request | Review books versus tax basis, restricted withdrawals and annual evidence |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

[pack] Evidence reviewed 28 December 2026. Individual accounts establish the task. They do not quantify leakage or prove that all versions of a product behave alike.

| Evidence | Incumbent workflow and limit | Answer |
|---|---|---|
| **One account, not validated.** [Vyapar contractor](https://play.google.com/store/apps/details?gl=IN&hl=en_IN&id=in.android.vyapar) `D-CON-001` likes the app but asks for profit and outstanding payments across sites without Excel exports | The reported workflow combines sales, purchases and expenses outside the app. This may depend on setup. | [module: assets and projects] Site margin beside certified, billed, collected and pending amounts, with drill to missing tags |
| [Powerplay reviews](https://play.google.com/store/apps/details?id=in.powerplay.android.fieldapp) `D-CON-002` `D-CON-003` include lengthy single-item entry and conflicting support reports. A [Capterra user](https://www.capterra.in/software/1036292/powerplay) `D-CON-004` values goods receipts for project cost. | Keep receipt detail. One reviewer faced high entry effort and another questioned paying without support. | [core] Photo and amount first, visible retry and exportable support receipt. [module: trade] Enrich at accounts without a second expense |
| [ERPNext thread](https://discuss.frappe.io/t/retention-money/127161) `D-CON-005` asks how to handle ₹100 held on ₹1,000. A [government work question](https://www.caclubindia.com/forum/gst-on-retention-money-deducted-by-govt-work-586166.asp) `D-CON-006` mixes retention and tax in a net example. | A residual debtor can mean a claim, a holdback or a default. Neither thread establishes tax law. | [core] Allocate evidenced deductions once, show conditional rights, due retention and disputed debt separately |
| [Builders Association of India](https://baionline.in/storage/announcement/BAI-85th-Annual-Report-Without-Auditors-Report-11-Sept-2026.pdf#page=97) `D-CON-007` reports delayed payment on completed Jal Jeevan Mission work | This is an association representation about specific work. A billing register such as [Onsite's](https://onsiteteams.com/help/getting-started/pricing-and-renewal-in-onsite/) `D-CON-008` cannot by itself establish cash timing. | [module: assets and projects] Age completed, claimed, certified and unpaid shares separately. Forecast cash from due dates and confirmed receipts |

[pack] Keep gang overpayment, cement losses and systematic missing vouchers as pilot questions. The review evidence does not establish their incidence. Developer controls below derive from pack requirements, not customer interviews.

## 3. Incumbents

| Tool and price evidence | Strength to match | Switching cost and test |
|---|---|---|
| [Vyapar Silver](https://vyaparapp.in/e-way-bill-software) `D-CON-009` advertised ₹3,799/year beside a multi-year offer | Purchase and stock tracking, ease reported in `D-CON-001` | Re-tag old bills by site and split common purchases. Compare each site and the entity after tagging |
| [Onsite Business](https://onsiteteams.com/help/getting-started/pricing-and-renewal-in-onsite/) `D-CON-008` ₹12,000/user/year plus GST, three-user minimum ₹36,000 | Site payments, labour, orders, inventory and RA billing | Map job codes, previous quantities, advances and partly billed items. Run one certificate in parallel. No verified gap in its accounting export |
| [Powerplay Pro](https://www.getpowerplay.in/resources/blogs/construction-management-software-for-small-businesses/) `D-CON-011` historical 2024 reference ₹71,999/year plus GST for up to 15 users | Field coordination, receipt costing `D-CON-004` | Retrain field users and preserve photos, permissions and purchase receipts. Test one-handed entry and support recovery. Request a current quote before comparison |
| [ERPNext](https://frappe.io/erpnext/pricing) `D-CON-010` self-hosted software free, New Frappe Cloud from ₹2,500/month | Time-based costing `08-203` | Preserve task links and reconcile each old debtor including held shares. Demonstrate how ₹100 eventually clears `D-CON-005` |

[core] Rehearse cutover with original invoice references under OPN-09. Reconcile cumulative earned, billed, held, bank, pending transfer, advances and consumption to opening controls. J162 covers the agreed opening balance once. Evidence imports annotate those shares. End the previous writer at an explicit watermark and make the new source effective from the next covered date. Reverse opening mistakes by document. Rehearse one prior certificate, one disputed short payment and one registration statement before cutover.

## 4. End-to-end flows

### Operating contract

[core] Apply the [flexibility principle](/product/flexibility-principle/) on the server across every channel. **W** means warn, **R** means ask for a reason, **I** means inform, **A** means ask for approval. Unmarked business checks default to W, outside-party protection to R. Each is configurable through off, inform, warn, ask for a reason, ask for approval and stop. Only an entity sets stop. Take the more permissive level on conflict with a warning. Save actor chain, time, version, observation, consequence, choice and reason in the daily review queue until disposed with reviewer and date. Missing setup uses provisional masters, rates or numbers and Unassigned postings with a clearing task. Show likely portal rejection and retain the books.

[core] Five invariants remain firm. Balance every journal. Correct posted history by linked entries. Enforce rights, tenant boundaries and separation of duties. Take outside answers only from the issuer. Count each identifiable event once from computable figures. Hold unattended missing FX in Awaiting rate. Distinct similar bills prompt R. A stale request can be rebased. An excess without an identifiable share stays visible for allocation.

[core] Follow [module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-014 to MOD-CTR-R-023. One dated writer per entity, branch and value stream. With a module off, [external subledgers](/core/external-subledgers/) supply keyed values and detail references. Other copies are evidence. On cutover compare opening controls, open lines and feed watermark, R on a gap, show differences separately. Keep history readable after switching.

[core] Examples use rupees, perpetual stock unless stated, illustrative taxes and amounts. D means debit, C credit. A step without a financial effect says so. Use the [posting catalogue](/core/posting-rule-catalogue/) PRC-01 to PRC-04 and [tax engine](/core/tax-engine/) TAX-01 to TAX-05. Read all statutory inputs from the dated pack, preserve version and calculation trace.

### Daily site float and delivery

1. [core] Cashier funds supervisor S for site North under SEC-CON-R-048. Check grant and payee, W on missing project. J108 D staff advance 20,000 C bank 20,000. Cash in the supervisor's pocket remains an advance.
2. [core] S photographs a ₹3,200 haulage slip and records ₹800 tools. W on a lookalike photo, shown to the reviewer and on the owner's daily list [decision OPUS-12], W on absent proof and daily payee threshold. Separate reviewer accepts. Apply [J109.1](/core/open-items/#cash-and-field-custody) with zero staff payable. D haulage 3,200 and tools 800 C staff advance 4,000. Balance 16,000, no staff payable. A later supplier invoice for the same event adds evidence or a linked tax adjustment.
3. [module: trade] Storekeeper accepts 100 bags at ₹400 under a 120-bag order. W on variance. J033 D stores 40,000 C unbilled 40,000. Bill with illustrative eligible input 7,200 posts J034 D unbilled 40,000 and input 7,200 C supplier 47,200. Commitment left 8,000, excluded from actuals. W on missing eligibility, R to override the computed credit per SEC-CON-R-017.
4. [module: inventory] Foreman issues 30 bags to current work. W on missing cost code or e-way evidence. J183 D job materials expense 12,000 C stores 12,000. If capitalised to contract WIP instead, `J183.1` for pack C6 and subsequent release. A separate 10 client bags at zero cost use custody only under SEC-CON-R-019. Same-account site transfer is quantity only, J184 for distinct stock accounts in one branch. Use J115 to J118 for applicable branch and registration legs.

### Weekly handover, labour and measurements

1. [core] Manager verifies S's count of 16,000, accepts bank hand-back of 6,000 and transfers responsibility for 10,000 to T against a signed handover. R on disputed handover. `J108.1` extending J108. D bank 6,000 and advance T 10,000 C advance S 16,000. S has zero. Keep differences open against the original custodian until allocated.
2. [module: payroll and HR] Supervisor approves muster for 10 shifts at 600. W on missing punches. J104 D site wages 6,000 C salary payable 6,000 in this deduction-free example. J106 D salary payable 6,000 C bank 6,000. The timesheet is a costing reference. MOD-AST-R-015 prevents a second wage.
3. [module: trade] Buyer advances a gang 8,000 against work order G, W above unbilled measured work. J038 D supplier advance 8,000 C bank 8,000. This fixture assumes no withholding fell due on the advance because the yearly threshold is first crossed at the bill. Otherwise withhold on the advance under J038 and only the balance at the bill. On bill 30,000 before deductions, no input tax in this fixture, J035 D subcontract expense 30,000 C supplier 30,000. R on missing labour proofs. Apply evidenced J053 D supplier 300 C withholding 300 and J039 D supplier 8,000 C advance 8,000. J054 D supplier 21,700 C bank 21,700. If retaining on an expense bill, `J179.1` to extend J179 beyond capital creditors.
4. [module: assets and projects] Engineer records 120 m² on priced line B at ₹500, previous certified 40, claims current 80, engineer certifies current 70. R on billing an unapproved measurement. W on unexplained reduction or BOQ overrun. Claim 40,000, certificate 35,000, cumulative certified 55,000, unresolved 5,000. No journal from measurement. Compare 120 × 0.25 bags with 30 issued, zero variance under SEC-CON-R-049.
5. [core] Manager prints weekly due list for deposits and bank guarantees. W on near expiry or approaching claim deadline. A ₹50,000 guarantee face is a memo. [core] A ₹5,000 refundable cash deposit paid uses a separate entry (`J171.1`) D deposit asset 5,000 C bank 5,000. Reverse on confirmed refund only.

### Monthly contractor earnings, running bill and collection

1. [module: assets and projects] Manager refreshes cost to complete on independent contract K worth 500,000. Eligible spent 80,000, remaining 320,000 inclusive of 30,000 open commitments. Accountant reviews cost progress 20%, W on stale forecast or non-progress costs. J019 D contract asset 100,000 C revenue 100,000 with no prior recognition. Margin earned 20,000 and forecast 100,000. No second deduction of commitments.
2. [core] Accounts has a prior mobilisation receipt of 11,800. W on missing terms. J012 D bank 11,800 C advance 11,800, J013 D advance 1,800 C output 1,800. Net recoverable advance 10,000.
3. [module: assets and projects] Engineer certifies K at 100,000. Accounts bills with 18,000 output and conditional retention of 5,000. W on certification or cap variance. J020 D trade receivable 113,000 C contract asset 95,000 and output 18,000. The 5,000 stays in contract assets. If already unconditional at billing debit retention 5,000 too and release the full 100,000. No new revenue.
4. [core] Accounts applies J014 D advance 10,000 and prior output 1,800 C debtor 11,800. Open trade amount 101,200. W on excess recovery. Keep any extra as a separate disputed deduction.
5. [core] Cashier matches advice once, W on shortfall. Combined J055 and J166 D bank 96,000, income-tax receivable 2,000, GST deduction receivable 2,000 and previously accrued cess liability 1,000 C debtor 101,000. `J055.3` for the cess leg. Leave 200 disputed. If J170 already posted use unidentified receipts for the bank leg. On confirmation J166 D GST cash 2,000 C GST deduction receivable 2,000. No invented credits.
6. [core] On a later release certificate, accounts reclassifies J021 D retention receivable 5,000 C contract asset 5,000. W without proof. Upon actual receipt J055 D bank 5,000 C retention receivable 5,000. Age from the contractual due event. Do not split it again on advice.

### Monthly corrections and less frequent settlements

1. [module: trade] Contract manager confirms escalation from index 100 to 105 on a 20,000 eligible base under a simple proportional clause. W on missing index, R on disputed retrospective rate. For newly earned 1,000 plus 180 tax J011 D debtor 1,180 C contract revenue 1,000 and output 180. Link original bill. For previously accrued earnings release via J020 instead.
2. [core] If the employer pays 4,000 of an outside gang's defaulted wages, check proof R. `J038.1` for a J038 recoverable variant, D contractor recoverable 4,000 C bank 4,000. On a 9,000 payable apply J039 D supplier 4,000 C recoverable 4,000. This leaves 5,000 due, with no second wage charge. SEC-CON-R-044.
3. [core] For separately assessed construction cost 100,000 and a fixture cess of 1%, accounts uses a levy variant (`J099.2`) of J099 D job cost 1,000 C cess liability 1,000. W on assessment differences. Clear against the client deduction in K or payment, once. If 600 was prepaid before accrual, extend J097 and J098 to levies (`J099.2`). J097 D prepaid levy 600 C bank 600 then J098 D job cost 600 C prepaid levy 600 when incurred and accrue just 400.
4. [module: assets and projects] A developer receives a rights invoice with reviewed gross 50,000 and withholding 5,000. W on missing area allocation. J032 D project inventory 50,000 C supplier 50,000, J053 D supplier 5,000 C withholding 5,000. Route any separate completion tax to the scheme schedule. For a builder’s own asset use the J084 capital path instead.

### Developer booking, daily receipts and monthly project account

1. [module: assets and projects] Sales opens booking U for a 6,000,000 unit and issues a milestone demand. R on missing applicable registration, conflicting booking or advance above configured limit without agreement. W on missing area or city. No journal on a memo demand. Use a separate posted invoice if billable.
2. [core] Accounts takes a 100,000 base advance plus illustrative 5,000 tax under pack C9 with no buyer deduction in this case. J012 D collection bank 105,000 C advance 105,000. J013 D advance 5,000 C output 5,000. W on mismatched statement. When a buyer deducts tax, recognise only supported shares and keep proof pending separately.
3. [core] Collection schedule proposes 70,000 on the example's 100,000 eligible base under SEC-CON-R-033. R on a short transfer. The task creates no bank journal. [core] On confirmation J069 D project bank 70,000 C collection bank 70,000. Reconcile actual transfers by collection share.
4. [core] Treasurer requests 30,000 with certified cumulative limit 40,000 and prior withdrawals 10,000 on this registration. R on missing engineer, architect or CA certificate or excess. Authorised human releases. On confirmed movement J069 D operating bank 30,000 C project bank 30,000. No expense from the transfer. Compare the resulting balance to the statement, W on difference.
5. [module: assets and projects] On cancellation before earning, accountant reviews refund and tax eligibility, R on buyer detriment. Independent untaxed 20,000 advance gives J015 D advance 20,000 C bank 20,000. Link any tax correction separately and recalculate transfer tasks without erasing history. Possession starts a dated defect list. W on missed repair date, no journal for the ticket.

### Quarter and year close

1. [core] Developer desk exports quarterly bookings, approvals and progress and yearly receipt, deposit, withdrawal and spend evidence per registration. R on incomplete buyer-money evidence, no journal. CA compares reported and ledger totals under SEC-CON-R-035 and SEC-CON-R-040.
2. [module: assets and projects] CA reviews independent loss job with total revenue 1,000,000, revised cost 1,050,000, recognised loss 20,000 and no prior provision. W on stale estimate. J022 D expected loss 30,000 C provision 30,000. A repeated unchanged run posts zero. Present tax-book differences separately under SEC-CON-R-027.
3. [module: assets and projects] Accountant tests developer recognition by selected framework. For the pack AS example with approvals complete, construction cost progress 30%, contracted area 40%, collections 15%, total cost progress including land 35% and eligible contract value 1,000,000, cumulative earned is 350,000. W on departure from tests `S-CON-028` `S-CON-029` `S-CON-030` `S-CON-031`. Prior recognised 300,000 and no billing gives J019 D contract asset 50,000 C revenue 50,000. Release deferrals first where applicable.
4. [core] CA reviews inward schedule. Assume eligible base 1,000,000, qualifying 750,000 and no cement overlap. At illustrative 80% and 18% the gap is 50,000. J041 D pending reverse charge 9,000 C tax due 9,000. J044 D project cost 9,000 C pending 9,000 for denied credit. J042 on confirmation D due 9,000 C GST cash 9,000. W on unclassified lines, separate monthly cement and completion rights calculations per SEC-CON-R-036 and SEC-CON-R-037.
5. [core] Accountant reviews cess assessment, ageing, unassigned cost, guarantee releases and book differences. W on unmatched liabilities. J163 carries live balances without new opening. Under a physical close, J159 D revenue 100,000 C closing result 100,000, J160 D closing result 80,000 C expenses 80,000, J161 D closing result 20,000 C retained earnings 20,000 for an isolated profitable job.

## 5. Data model

[core] Field shorthand applies to every row including inherited keys. ID is an opaque typed identifier, ref is a same-scope foreign ID, d a business date, t an instant, q a decimal quantity with unit, m a decimal currency amount, r a decimal ratio, n an integer, b a boolean, s text, e the enumerated alternatives shown, [] a list. Fields are required unless marked ?. An absent required business value carries a missing-field marker and W with provisional reference or unallocated balance. Preserve the raw draft when a figure cannot be calculated. Never infer a zero measurement.

[core] Each stored record has (tenant ID, entity ID, id ID) as key, branch ref, registration ref?, version n, effective d, recorded t, actor ref and origin ID. Unique keys below are within tenant and entity. Use [master data](/core/master-data/) by reference, [documents](/core/documents/) DOC-01, DOC-04 to DOC-07 and [open items](/core/open-items/) OPN-01 to OPN-05. Extensions share the parent key and version. A line adds line ID unique in its document revision. An attachment is a DOC-07 ref. Pack rows are declarative fields or views, sharing parent transitions and locks. Reports use authorised snapshots and have no independent write state.

[core] **Doc** means Draft, optionally Proposed by intake then accepted to Draft or Rejected, optionally Submitted then Approved or returned, then Posted. Cancellation, amendment and adjustment append linked events. **Rev** means draft to active to superseded, unique parent plus revision with one selected head per effective interval. **Link** means applied then offset by a linked inverse. Derived statuses recompute on correction. Compare expected versions on all parents and changed aggregates, lock in ID order, recompute shares, commit document, subledger, balanced journal, audit and outbox together under the [posting engine](/core/posting-engine/). Different roots proceed independently. Concurrent changes to one version give one winner and a diff for the other, including agent writes.

| Record and layer | Fields | Unique key, lifecycle and lock |
|---|---|---|
| [module: assets and projects] Site and contract | project ref, code s, stateCode s, store ref?, manager ref, customer ref, value m, framework ref, method e(cost/survey/physical), start d, completion d?, retention r?, cap m?, advance r?, recovery r?, liabilityDays n?, escalation ref? | Site unique project/code, active → handed over → archived. Contract Rev by contract number. Pin terms to measurement and billing |
| [module: assets and projects] Contract extension · [pack] layout | workClass ref, earthShare r?, clientSupplyIncluded b?, advice ref?, indexSeries ref?, baseIndex r?, securityTerms s?, clientKind ref? | Parent Rev. Missing client treatment remains unknown, provisional exclusion and W |
| [module: assets and projects] Priced scope and variation | contract ref, code s, description s, quantity q, rate m, costCode ref, norms [item ref, qtyPerUnit q]?, parentLine ref?, variationProof ref? | Unique contract revision/code. Rev, proposed change → accepted or withdrawn, compare prior line version and retain cumulative lineage |
| [module: assets and projects] Measurement and certificate | scopeLine ref, measured d, engineer ref, quantity q, evidence ref?, claimed q?, certified q?, certifiedAt d?, issuer ref?, reductionReason s?, previous ref? | Doc per measurement occurrence. Certificate Doc has allocations [measurement ref, quantity q]. Unique issuer event and line. Done → claimed → partly certified → certified, disputed balance in parallel. Lock scope totals and allocations |
| [module: trade] RA or supplier line | contract ref, site ref, scopeLine ref?, certificateShares [ref, q]?, party ref, previous q?, current q?, rate m, escalation m?, advanceApplied m?, taxLine ref[], due d, workOrder ref? | Doc. One consumption per allocated certificate share across imports and module. Partial billing allowed. Lock contract head, shares and advances |
| [core] Retained right and settlement split | openItem ref?, assetLine ref?, amount m, kind e(conditional/retention/advance/incomeTax/gstTax/cess/penalty/dispute), condition s?, releaseDue d?, releasedBy ref?, receipt ref?, evidence ref?, confirmation ref? | Link by source line and share ID. Conditional → unconditional → partly paid → paid. Dispute open → settled. Tax pending → confirmed or corrected. Lock open items and release event |
| [core] Supervisor float and voucher | site ref, custodian ref, fundLine ref, payee ref?, code ref?, gross m, proof ref?, originDevice ID, handoverTo ref?, count m?, witness ref?, relatedBill ref? | Funding and voucher Doc. Unique device origin and expense share. Open → part cleared → returned, transferred or cleared. Lock both custodians and source share. Payee/day aggregate spans sites |
| [module: inventory] Material line | site ref, owner ref, item ref, location ref, workLine ref?, lot ref?, kind e(receipt/issue/waste/return/transfer/count), qty q, weightTicket ref?, cost m | Doc by movement line. Transit → received or adjusted. Lock owner and location stock, count time and transfer key. Cost is engine output |
| [module: payroll and HR] Muster and proof | site ref, shift ref, worker ref, gang ref?, start t, end t?, units q?, payrollLine ref?, licenceTo d?, wageProof ref?, contributionProof ref? | Doc, unique source shift segment. Captured → verified → paid or corrected. Lock time share and payroll run |
| [module: assets and projects] Forecast and recognition | contract ref, through d, eligible m, excluded m, remaining m, openCommitments m, measuredProgress r?, evidence ref[], priorEarned m, cumulative m, provision m, layer ref, priorRun ref? | Forecast Rev by contract and cut-off. Run Doc by snapshot and layer, one delta per version. Lock prior posted run including adjustments. Whole inverse or component offset per SEC-CON-R-026 |
| [core] Security and deposit | contract ref, instrument e(earnest/security/guarantee/margin), issuer ref, reference s, amount m, margin m?, start d, expiry d?, claimUntil d?, refundDue d?, bankLine ref? | Unique issuer instrument identity and version. Open → extended, invoked, due or released → reconciled. Lock instrument and cash shares. Similar references W |
| [module: assets and projects] Saleable unit and booking | project ref, phase ref, unitCode s, area q, buyer ref?, consideration m, agreement ref?, agreementDate d?, handover d?, cancellation ref?, demandSchedule [milestone ref, due d, amount m] | Unique phase/unitCode. Booking Doc and demand Doc per booking/milestone occurrence. Available → reserved → contracted → handed over or cancelled. Lock unit head. Keep competing claims as flagged separate documents |
| [module: assets and projects] Registration and unit fields · [pack] layout | Phase fields projectReg s?, validTo d?, jurisdiction ref, approvals ref[], landArea q, unitCount n, estimatedLand m?, estimatedBuild m?, firstOccupation d?, completionCertificate ref?, registrationAccount ref?, approvalStatus e(pending/received/expired). Unit fields type ref, carpet q, cityClass ref, charges m, landShare r? | Project, phase and unit Rev. Snapshot test inputs when demanding payment. One source registration ID per issuer |
| [core] Restricted collection and draw | restriction ref, bankAccount ref, receiptLine ref?, eligibleBase m?, target m, transferShares [bankLine ref, amount m], draw m?, certificates [role ref, proof ref, limit m, asOf d]?, priorDrawn m?, externalIntent ID? | Doc and Link. Due → instructed → unknown or confirmed → reconciled. Lock mandate, certificate version, open instructions and remaining allowance. Unique bank leg and instruction origin |
| [core] Scheme and levy schedule · [pack] layout | project ref, year n, sourceLine ref, bucket e(registered/unregistered/excluded/cement/rights/cess), base m, preTaxed m?, bookedArea q?, unbookedArea q?, cap m?, assessmentDate d?, advance m?, interest m?, evidence ref? | Projection by scheme, source share and year. Draft working → reviewed → superseded. Lock underlying tax shares on posting |
| [module: assets and projects] Defect task | unit ref, possession d, reported d, category ref, proof ref?, due d, assigned ref, fixed d?, closure ref? | Unique complaint origin. Open → assigned → repaired → confirmed or reopened, compare task version |

[module: assets and projects] Use quantity deltas on cumulative certificates. At each cut-off compute measured less claimed, claimed less certified, certified less billed and billed less applied on consistent units. Show negative differences with W. No forced zero. Cost progress uses eligible actual divided by eligible actual plus remaining. Show commitments included in remaining and flag any portion outside it. With zero denominator retain evidence and propose survey review. Earned delta equals cumulative target minus prior net recognition including reversals.

[core] For holdbacks suggest the lesser of contractual share and unused cap, R on protected client money and W on other exceptions. For a draw show certified cumulative ceiling less confirmed and pending draws, and separately the confirmed available bank balance. Missing evidence gives unknown headroom, R with consequence. Approved deviations retain actual amounts. Cash transfers never create costs.

~~~mermaid
erDiagram
  PROJECT ||--o{ SITE : contains
  SITE ||--o{ FLOAT : funds
  FLOAT ||--o{ VOUCHER : clears
  PROJECT ||--o{ CONTRACT : governs
  CONTRACT ||--o{ SCOPE_LINE : prices
  SCOPE_LINE ||--o{ MEASUREMENT : measures
  MEASUREMENT ||--o{ CERT_SHARE : supports
  CERT_SHARE ||--o{ BILL_SHARE : allocates
  BILL ||--o{ BILL_SHARE : includes
  BILL ||--o{ SPLIT : settles
  CONTRACT ||--o{ FORECAST : revises
  CONTRACT ||--o{ SECURITY : secures
  PROJECT ||--o{ UNIT : offers
  UNIT ||--o{ BOOKING : records
  BOOKING ||--o{ DEMAND : schedules
  DEMAND ||--o{ COLLECTION_SHARE : applies
  RESTRICTION ||--o{ COLLECTION_SHARE : covers
  RESTRICTION ||--o{ DRAW : governs
  UNIT ||--o{ DEFECT : reports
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

| Layer, profile, route and MCP tool | Purpose, input → result and specific check | Intent tuple, event |
|---|---|---|
| [module: assets and projects] D `projects` / `draft.prepare_project` | Kind contract or variation. Site, contract and scope revision or variation → cost baseline, W unknown index | contract origin and revision, `document.proposed` |
| [core] D `purchase-bills` / `draft.prepare_purchase_bill` | Supplier, lines, project, receipt or voucher links and evidence → match, cost and tax, R similar invoice | supplier document origin, `document.proposed` |
| [core] D `custody-vouchers` / `draft.prepare_custody` | Kind staff advance. Funding, handover or return record and proof → custody preview, W count difference [decision OPUS-12], R disputed handover | transfer origin and action, `document.proposed` |
| [core] D `expense-claims` / `draft.prepare_expense_claim` | Voucher, image, site and advance shares → day total and balance, W similar slip or photo [decision OPUS-12] | voucher origin, `document.proposed` |
| [module: inventory] D `stock/movements` / `draft.prepare_stock_movement` | Material line and source order → owned and custody deltas, W unknown owner | movement origin and leg, `document.proposed` |
| [module: payroll and HR] D `attendance` / `draft.prepare_attendance` | Shift segments and proofs → hours and gaps, R missing wage proof on linked approval | roster origin and shift, `document.proposed` |
| [module: assets and projects] D `measurements` / `draft.prepare_measurement` | Measurement or certificate revision and splits → incremental claimable quantities, W excess | engineer sheet origin and line, `document.proposed` |
| [module: assets and projects] D `project-bills` / `draft.prepare_project_bill` | project.bill.propose with contract, shares and date → RA draft, cumulative and retention table, R unapproved measurement | bill intent and contract revision, `document.proposed` |
| [module: trade] D `bill-matches` / `draft.prepare_bill_match` | Kind work order. Supplier line, work order, advance and proof refs → net payable, W excess advance | bill origin and work order, `document.proposed` |
| [core] D `receipts` / `draft.prepare_receipt` | Advice, bank line and named settlement splits → residual and pending credits, W unexplained | receipt origin, `document.proposed` |
| [core] D `rights` / `draft.prepare_right` | Action release. Right, certificate and amount → releasable share, W missing certificate | release origin and right, `document.proposed` |
| [core] D `securities` / `draft.prepare_security` | Instrument, dates and deposit evidence → release schedule and cash effects, W expired | issuer event and action, `document.proposed` |
| [module: assets and projects] D `recognition-runs` / `draft.prepare_recognition_run` | project.recognise with forecast, through date and layer → earnings, loss and journal deltas, W stale estimate | contract, layer and snapshot, `document.proposed` |
| [module: assets and projects] D `projects` / `draft.prepare_project` | Kind unit event. Booking, demand, cancellation, possession or defect facts → schedule and tasks, R conflicting reservation | unit event origin, `document.proposed` |
| [core] D `rights` / `draft.prepare_right` | Kind restricted account draw. Receipt shares or draw, certificates and mandate → transfer task and shortfall, R excess | mandate and calculation origin, `document.proposed` |
| [core] D `payments` / `pay.prepare_payment` | payments.prepare, verified beneficiary version, amount, funding or draw ref → human approval link. Same dry run as D. 409 STALE_PREVIEW on changed account | payment intent, `document.proposed` |
| [core] T `returns` / `comply.prepare_return` | Period, registration, kind and scheme lines → GST, cess, quarterly or audit working, W missing class | scope, period, type and snapshot, `document.proposed` |
| [core] P `documents/{id}:post` / `post.post_document` | Accepted revision and preview → linked effects, W on provisional code | revision and post, `document.posted`, with `stock.moved` or `allocation.recorded` where they apply |
| [core] P `documents/{id}:cancel` / `post.reverse_document` | Revision, affected shares and reason → inverse and restored balances, R reported item | revision and cancel, `document.reversed` if posted, `document.cancelled` if not |
| [module: assets and projects] Q `project-costs` / `analyse.run_report` | project.cost by site, contract and cut-off → actual, commitment, forecast, margin and ageing, W stale | none, none |
| [core] Q `reports/{id}` / `analyse.run_report` | Filter site, holder, period and type for cash, certificates, retention, materials, buyer statement or controlled account → drillable totals, W incomplete proof | none, none |

[core] Example input for `draft.prepare_receipt` uses K invoice version 4, bank line B9 INR 96000.00 and evidenced tax, GST deduction and cess splits of 2000.00, 2000.00 and 1000.00. The response gives applied 101000.00, disputed 200.00 and next action review. The grant to prepare a voucher gives no power to approve its author's repayment.

[core] Shared transitions below reuse DOC-01 and DOC-06. A person accepts a proposal, as [documents](/core/documents/#lifecycle) require. D tools emit `document.proposed` for Proposed, or `document.drafted` for human Draft. On acceptance use the fresh draft version. P checks the underlying action grant in addition to books.post. State changes are separate from any payment release or external submission. Scope the retry slot to tenant, entity, client, actor chain, operation and key. Check the saved result before stale versions on a retry, subject to current grants. Include operation, object version, origin and evidence digest in the request fingerprint. Never expire unresolved work.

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

| Job and authority | Trigger and evidence | Human decision and undo |
|---|---|---|
| [core] Receipt intake L2 | Photo sync, vendor aliases, site, float and prior voucher origins → line tags | Supervisor confirms payee, independent reviewer verifies own claims. Reject duplicate or adjust source and restore advance share |
| [module: assets and projects] Measurement assistant L2 | Signed sheet upload, prior totals, variation and rate version → quantity delta and RA draft | Engineer confirms units and certification, accountant accepts billing. Offset wrong allocation then correct invoice |
| [module: trade] Subcontract analyst L2 | Supplier bill, roster, work order, prior recoveries and licences → deduction proposal | Manager checks proofs. Undo match, restore advance, reissue net advice |
| [core] Bank assistant L2 | Advice or credit arrives, bill shares and retention history → proposed split | SEC-CON-R-047 requires approval for posting. Accountant resolves residual, reverses wrong settlement and reapplies bank line once |
| [module: assets and projects] Forecast monitor L1 | Weekly snapshot, remaining estimate, commitments, measured work and actuals → stale or adverse explanation | Manager signs revised forecast. Dismiss suggestion or supersede estimate and rerun delta |
| [core] Registration review template L2 · [pack] template | Receipt, certificate revision or quarter close, bank statements and unit schedule → working and missing proof tasks | CA reviews totals and authorised person signs. Replace working, reconcile any confirmed transfer separately |
| [core] Due follow-up L2 | Daily due schedule, security, retained balance and party language → proposed reminder | Owner checks recipient and sends. Withdraw unsent draft or send a human-approved correction, retain sent history |

## 8. Screens and UX

[core] Apply [HUX-06, HUX-08 and HUX-11](/ai/human-experience/) to all rows. English, Hindi and the branch pilot language ship with offline fonts. Keep originals beside transliteration, read digits back in Indian grouping, label icons and states in words, give screen reader names and independent print language. Show last sync, pending count and retry by origin. Cache only authorised data under a device grant. Encrypt the queue and attachments, preserve through upgrade and power loss, recheck grants on upload and quarantine revoked work for authorised recovery. A local slip is marked pending. Counts below start on the named screen with defaults and exclude number entry.

| Screen and purpose | Contents and fast path | Offline, language and today's exceptions |
|---|---|---|
| [core] Site phone, spend from float | Sticky site and holder, amount, payee tiles, camera, balance after. Tap Expense, photo, Save (3 taps) | Queue photo and amount separately with one origin. Marathi read-back and receipt icon. List missing proof, old cash, failed uploads |
| [module: inventory] Stores phone, receive and issue | Owner badge, bags or kg, work line, last count. Scan, tap Issue, Save (2 taps) | Local tickets and pending print. Pictograms with local units. List count gaps, unmapped truck and transfer in transit |
| [module: assets and projects] Engineer tablet, certify a line | Prior, current, cumulative, claimed and rejected quantities, drawing and photo. Scan line, tap Measure, Save (2 taps) | Cache current BOQ, queue measurements. Hindi labels plus unit read-back. List stale revisions, reductions and omitted measurements |
| [core] Owner phone, decide where to send money · [pack] template | Job cards with margin, cash due, advance, unmeasured age, retention and risk. Tap site then drill (2 taps) | Cached cards with age, draft follow-up only. Speak rupees, words beside trend arrows. List loss jobs, old certificates and unfunded transfers |
| [core] Accountant keyboard, match advice | Bank and bill pane, editable splits, tax evidence, residual and proof. Ctrl+K, bill ID, Enter, F4 preview | Read cached working, queue notes. English accounts plus original voucher names. List unmatched credits, pending cess, unassigned cost and overrides |
| [module: assets and projects] Developer desk, buyer statement | Unit, milestones, paid, deducted, due, possession and defects. Search unit, Enter, F4 | Read-only cached statement with masked buyer. Bilingual print. List duplicate reservations, agreement gaps, overdue fixes |
| [core] CA workbench, check controlled funds | Eligible base, transferred, headroom, prior draws and three proofs. Search registration, Enter, F4 | Scoped dated download, online approval only. Local-language consequence and certificate icons. List missing proofs, pending bank outcomes and schedule differences |

## 9. Integrations

| Boundary | Data and failure handling |
|---|---|
| [core] GST, e-invoice, e-way and tax statements | Map contract, site state, service class, registration, challan, invoice, deductions and statement reference. On timeout query existing request. Keep rejected payload and correction task. Unmatched tax stays labelled pending |
| [pack] State RERA and cess templates | Registration, status, unit counts, certificate dates, assessment and payment evidence. Produce reviewed file and row manifest. Use manual upload and evidence import where no supported connector is verified |
| [core] Bank and payment provider | Account-scoped statement ID, transaction reference, payer, payment intent, beneficiary revision and confirmation. Deduplicate webhook and file. On unknown status poll without releasing twice. Match a separate counter-entry on reversal |
| [module: trade] Procurement marketplace, client portal and property feed | Import purchase order, goods receipt, signed measurement, advice, unit demand, cancellation and stable external keys. Use mapped file if unavailable. Flag source conflicts, retain original. A settlement statement is evidence for one bank credit |
| [module: inventory] Scanner and scale | Store barcode, vehicle, device/session/sequence, gross, tare and unit. W on unstable weight, offer witnessed manual entry and reconcile recovered feed by origin |
| [module: payroll and HR] Biometric attendance | Import mapped worker, site, punch ID and time without raw biometrics. Keep manual muster on outage. Show overlapping shifts for review |
| [core] Camera and printer | Compress legible voucher, retain checksum and original evidence reference. Retry upload independently. A4 RA schedule and thermal handover use same document ID on marked reprint |

## 10. Configuration

[core] This is the sector delta to [CFG-01 through CFG-10](/core/configuration-model/). Each name in a grouped row inherits that row's layer and editor. Use dated versions, nearest permitted scope, impact preview, audit and rollback by new version. Owner means a human with the relevant configuration grant. Tax lead means a delegated human with rule-pack rights. A CA needs that explicit delegation. Dated rates and calendars reference the linked pack tables and their successors. A missing mapping yields a provisional working and W.

| Layer and parameters | Default | Editor |
|---|---|---|
| [core] levels, reviewers, series, locale, agent authority | W unless specified, branch manager subject to separation, provisional unless reserved, English with Hindi and Marathi options, levels in section 7 | Owner, user for display |
| [core] source, staff float age, expense proof, cash test | Enabled module else dated feed, over 15 days, photo where available, aggregate daily by payee and apply dated limit `02-139` | Owner, tax lead for limit |
| [module: assets and projects] method, forecast age, cut-off, time allocation | Contract selection with cost method proposed, W after 30 days, month end, management allocation off | Project controller |
| [module: assets and projects] retention rate and cap, recovery, escalation, defects, security notice | Contract terms. Unset gives provisional zero deduction, unknown cap and dates with W. Alert 30 and 7 days before expiry and claim end | Contract manager |
| [module: trade] RA quantity, price, rounding, gang recovery | Approved current increment, latest effective agreed rate, paise per line then core total, oldest work-order advance first | Controller |
| [module: inventory] count period, ownership, variance base | Monthly, unresolved custody until evidence, measured quantity × work norm | Stores manager |
| [pack] main materials, norms, material alert | Cement, steel, aggregate, sand, bricks or blocks. Norms empty. Absolute variance above 5% of expected. Missing or zero base shows quantities and W without a ratio | Project manager |
| [core] Dated values · [pack] mappings for gst.works.earthwork_share, place, client goods, rate | Over 75% test `S-CON-001`, site State, inclusion unset and provisional exclusion, dated works class `S-CON-003` | Tax lead, contract manager for advice facts |
| [core] Dated values · [pack] mappings for tds.contract, deduction kinds, bocw.rate | Dated payee schedule `02-038`, kinds in SEC-CON-R-013 with residual open, 1% on configured eligible cost `S-CON-038` `S-CON-039` | Tax lead |
| [core] Dated values · [pack] mappings for recognition tests, reversal, stamp comparison | AS developer approvals plus 25% cost, 25% area, 10% collection by contract, whole run reversal, dated tolerance `S-CON-037` | Controller with tax lead for tax layer |
| [core] Dated values · [pack] mappings for rera.exempt_area, exempt_units, advance_limit, deposit_share, proof roles | State overlay on 500 m² or 8 units `S-CON-020`, 10% `S-CON-024`, 70% `S-CON-021` on reviewed base, engineer, architect, CA `S-CON-022` | Tax lead and authorised mandate owner |
| [core] Dated values · [pack] mappings for rera.rectify_days, defect period, disclosures, audit | 30 days, five years from possession `S-CON-025`, quarterly `S-CON-026`, annual audit within six months `S-CON-023` | Compliance manager |
| [core] Dated values · [pack] mappings for gst.re.land_share, affordable criteria, registered_min, shortfall and development rights | One third subject to review `S-CON-015` `S-CON-016`, city/area/amount table `S-CON-006` `S-CON-007`, 80% and 18% `S-CON-008` `S-CON-009`, cement separately `S-CON-010`, rights by completion and area `S-CON-012` `S-CON-013` `S-CON-014` | Tax lead |

[pack] The tax lead owns the dated [works and residential schedules](/sectors/construction-and-real-estate/#gst). For registration thresholds include all phases in the unit count. The protected base follows the reviewed mandate. If unset, show both gross and tax-exclusive results for review with R, flag the task provisional and retain the receipt. [core] Use the chart overlay and shared master defaults for site and cost coding. The controller may version the mapping. Missing coding uses the entity default cost centre where present and a task under SEC-CON-R-021.

## 11. Volumes and performance

[core] These are proposed pilot loads and service objectives, not measured traffic. Apply [ARC-01 through ARC-07](/platform/architecture/) at the gateway through durable commit, excluding uploads and external delivery. At p95 target under 100 ms local input, 300 ms preview or post for ten lines, 1 s summary, 2 s year drill. Show watermark and offer read-your-writes. Exercise 100 writers for 30 minutes with 1,000 imported documents/min and 100 neighbouring tenants at one post/s each. Report p50/95/99, queue age, lock waits and errors, target at most 10% neighbour p95 regression.

[module: assets and projects] Size a pilot for 12 sites × 40 vouchers or receipts and 20 measurement or labour rows per site per day. Over 300 days that is 216,000 source records. At 3 KB structured per record allow 648 MB/year plus 12 × 20 photos × 300 KB × 300 days or 21.6 GB/year before indexes and replicas. Stress 20 captures/s at handover, 25 concurrent RA sheets with 500 lines and 2,000 buyer accounts. Target p95 under 2 s for a 12-site margin drill. Return larger runs as jobs. Queue two days per site offline including muster, measurement, image, delivery, voucher, cash count and lookup. Replay alongside a live certificate revision.

## 12. Acceptance scenarios

Use fresh fixtures except where a flow is named. Check debit equals credit and one receipt per successful intent.

| Case | Input or race | Expected result |
|---|---|---|
| 01 [core] | Fund S 20,000, slips 3,200 and 800 | Expense 4,000, advance 16,000, no employee payable |
| 02 [core] | S returns 6,000 and transfers remaining 10,000 to T | S zero, T 10,000, no second expense. Replay gives same receipt |
| 03 [core] | Two sites pay same party 6,000 each in one day with test limit 10,000 | W on aggregate 12,000, preserve both items. Open unsupported float aged 16 days separately flagged |
| 04 [core] | Offline voucher photo uploads twice, supplier invoice follows for same source | Single expense, evidence attached. Distinct similar invoice instead prompts R |
| 05 [module: inventory] | Receive 100 owned and 10 client bags. Issue 30 owned | Physical 80, owned 70 costing 28,000. No value for client bags |
| 06 [pack] | Expected 100 bags, actual 105 then 106 | No threshold breach at 5%, W at 6%. No norm gives quantities and missing basis |
| 07 [module: assets and projects] | Prior 40, claimed cumulative 120, certified cumulative 110 at ₹500 | Bill 35,000, pending 5,000, certified cumulative 55,000 |
| 08 [module: assets and projects] | Clerk and agent claim same certificate version | One allocation, stale diff to loser. Revised quantity uses only unclaimed delta |
| 09 [module: assets and projects] | Unapproved 5 m² over scope | R for unapproved measurement, W on scope. Preserve decision and claim memo |
| 10 [module: trade] | G bill 30,000, advance 8,000, withholding 300 | Pay 21,700, advance zero. Missing wage evidence prompts R |
| 11 [module: assets and projects] | K costs 80,000 plus forecast 320,000 including commitments 30,000 | 20% progress, revenue 100,000, earned margin 20,000. Same snapshot rerun zero |
| 12 [core] | K gross 118,000 with conditional holdback 5,000 and prior advance 11,800 | Trade open 101,200, conditional asset 5,000. Prior output 1,800 cleared once |
| 13 [core] | Advice bank 96,000 and known deductions 5,000 | Apply 101,000, disputed 200 remains. No second holdback. Existing J170 clears instead of another bank debit |
| 14 [core] | Certificate releases 5,000 twice with same event ID | J021 once. Already unconditional at J020 gives no J021. Later collection clears retention |
| 15 [module: assets and projects] | Earned asset 70, bill 100 before tax and 30 still unearned | D debtor 100 C asset 70 and liability 30. No duplicate revenue |
| 16 [module: assets and projects] | Total expected loss 50,000 including 20,000 recognised | J022 only 30,000. Repeating leaves provision unchanged |
| 17 [pack] | No agreement, payment 610,000 on 6,000,000 unit | R over 10%, display buyer consequence, keep collection and exception |
| 18 [core] | Base 100,000, tax 5,000, transfer 70,000 with timeout | No transfer journal until confirmation, one J069 on duplicate bank callbacks |
| 19 [core] | Certified 40,000, prior 10,000, pending 5,000, request 30,000 | Headroom 25,000, R on excess. Missing certificate also R. Payment release remains separately authorised |
| 20 [pack] | Eligible million, registered 750,000, no cement | Gap 50,000, tax 9,000, denied credit adds 9,000 cost |
| 21 [core] | Supervisor approves own refund or agent tries payment release | Denied by separation or unavailable tool, no bank instruction |
| 22 [module: assets and projects] | Two buyers reserve same unit from offline devices | Preserve both intents, one current allocation, flag competing claim R and offer reassignment |
| 23 [core] | Close locked before delayed voucher from user without back-post right | First open date with intended date retained, W and linked source |
| 24 [pack] | Defect notified a year after possession and still open day 31 | Overdue repair on desk, no automatic cash or journal |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [module: assets and projects] [Measurement and resource allocation](/modules/assets-and-projects/#measurement-and-resource-allocation) · Measurement, certification and billing | P0 | Installers and government suppliers also need to distinguish work done from an unconditional receivable. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Field voucher and later proof | P0 | Transport trips and field sales also receive late proof without a second expense. |
| [core] [Rights and finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) · J108.1 and J109.1, J171.1 | P0 | Shared advances and security deposits occur in distribution and equipment hire. |
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · J020 and J021 conditional shares | P0 | Service retainers and government supply contracts need the same proof and ageing. |
| [core] [Rights and finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) · Levies, retention, cost release and contractor recovery | P0 | Project suppliers and installers also incur recoverable levies and staged work costs. |
| [module: trade] [Distributor records and commitments](/modules/trade/#distributor-records-and-commitments) · Remaining commitments | P1 | Service contracts and outside factory work need a forecast free of duplicate purchases. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Restricted bank mandates | P1 | Developers, charities and client-money accounts need the same withdrawal evidence. |
| [module: assets and projects] [Measurement and resource allocation](/modules/assets-and-projects/#measurement-and-resource-allocation) · Reservation and handover | P1 | Fit-out and equipment installation contracts also hand over components in stages. Keep specialist property workflows external. |

## 14. Not verified and open questions

- [pack] Project registration limits, the project-account deposit base and the certificate formula come from the State overlay; SEC-CON-R-033 gives the default and warning until a State is loaded. (State-specific)
- [pack] Whether actual land value may replace the one-third deduction is before the Supreme Court; the default stays one-third with a warning. (unsettled law)
- [pack] Building cess collection and exemptions differ by State; the client's deduction is accepted as shown and matched to the site liability. (State-specific)
- [pack] The book value of development rights and of flats owed to a landowner is set by the accountant; the tax side is in [C17 of the pack](/sectors/construction-and-real-estate/#c17-tax-on-the-landowners-flats-under-an-area-share-jda). (needs adviser)
- [pack] Current Powerplay prices, portal adapters, offline hardware and benchmark results have not been tried on a live account. (needs live access)
- [pack] Switching effort, site leakage rates, language needs and how far app reviews represent contractors need interviews on real sites. (needs user research)
