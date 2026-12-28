---
title: "Textile and garment trade: deep dive"
description: "Build roll and garment tracking, mill returns, broker statements, disputed deductions and bill-wise collections for textile traders."
sidebar:
  order: 8
---

Start with a buyer who pays short after the season. Let the accountant open the bank credit, identify the invoice, lot and introducing broker, separate a return from a rate deduction and print exactly what remains due. Extend the [textile pack](/sectors/textile-and-garment-trade/). Research cut-off 28 December 2026.

## Where each piece lives

[core] Use the [layer map and operation contract](/product/layer-map/#operation-contract) for all rows. [Posting variants](/core/posting-rule-catalogue/#settlement-and-custody-variants) belong to PRC-04. Section 13 links each extension to its owner.

| Layer and existing contract | Responsibility here |
|---|---|
| [core] [Open items](/core/open-items/) OPN-02 to OPN-06, DOC-04, TAX-04 | Bill settlement, credit notes, interest, evidence, bank and statutory work. Reuse the broker worklist [review S1-36]. Extend partial decisions for wholesale and contractors. |
| [module: trade] [Selling and buying](/modules/trade/) MOD-TRD-R-004 to 007, TRD-R-053 | Fulfilment, approval and retailer statements, partner attribution and earned commission. Reuse for footwear and distribution. |
| [module: inventory] [Inventory](/modules/inventory/) MOD-INV-R-015 to 017 | Packing slips, quantity, ownership, roll splits, grading and cost changes. Reuse for cable and sheet goods. |
| [module: manufacturing] [Job work](/modules/manufacturing/) MOD-MFG-R-009, MOD-MFG-R-015 to 019 | External processing, original challan clock, yield and bill differences. Reuse for metal finishing. |
| [module: point of sale] [Counter](/modules/point-of-sale/) MOD-POS-R-001, MOD-POS-R-007 and `J003` | Optional retail tender and shift handling. Wholesale uses core invoices. |
| [pack] SEC-TEX-R-006 to 015, SEC-TEX-R-035, SEC-TEX-R-052 | Names, dimensions, classification tables, broker and station views, than and bale formats, reminder templates. |

## 1. Who uses it

Design assumptions for a wholesaler with an attached counter. A than is a roll. A dalal introduces business. The buyer remains the debtor on a direct sale. Role labels below do not confer rights.

| Role and device | Language and literacy | Day | Month |
|---|---|---|---|
| Owner, phone | Gujarati or Hindi, prefers voice and round totals | See collectible dues by town before approving more credit | Decide concessions, review repeat returns and margin by design |
| Munim or accountant, keyboard desktop | English forms, Hindi or Gujarati party aliases | Enter bill references, allocate receipts and compare broker advice | Tie receivables, commissions, deductions and taxes |
| Counter clerk, scanner and shared till | Numeric keypad, local design names and size icons | Scan pieces, confirm tender and print | Count unsold colour and size pairs |
| Field collector or travelling seller, Android | May read amounts better than English text | Carry approval pieces, collect against bills and hand over cash | Reconcile unsold pieces, promises and deposits |
| Branch manager, tablet | Hindi or Marathi labels and photos | Check dispatch, grade returns and review process shortages | Confirm mill balances, broker differences and stale lots |
| Outside chartered accountant (CA), laptop | English statutory particulars with source scans | Review referred classifications and credit notes | Check processor dues, withholding, return workings and cut-offs through practice grant |

## 2. Pain points validated

A row marked "one account, not validated" rests on a single public account that no second independent account or trade body supports here. Treat it as something to test with pilot users, not as a proven pain. [decision OPUS-18]

| Evidence and limits | Incumbent response and gap to test | Answer |
|---|---|---|
| [Surat association coverage](https://timesofindia.indiatimes.com/city/surat/payment-crisis-fostta-to-name-textile-defaulters/articleshow/126441000.cms) describes balances beyond 180 days and returns after credit expiry `D-TEX-002`. A [clothing component supplier](https://www.reddit.com/r/IndiaBusiness/comments/1krch5t) reports delays and returns six to seven months later `D-TEX-001` | Broker ageing exists `S-TEX-062`. A balance alone cannot identify goods already physically returned. | [module: trade] Join sale, return, transport proof and dealer. [core] Show disputed and undisputed shares by original due date. |
| The supplier reports deductions `D-TEX-001`. A jari association opposed arbitrary cuts `S-TEX-058` | Settlement and interest tools exist `S-TEX-060`. Test whether a rate cut can be challenged without reducing the bill. | [core] Cash posts at face value. Each claimed cut remains part of the open balance until decided. |
| **One account, not validated.** [Textile retailer](https://www.reddit.com/r/Indianbusinesses/comments/1rti402/my_honest_experience_with_vyapar_app_for_my/) reports slow keyboard billing and a balance message before recording cash `D-TEX-004` | Vyapar advertises reminders `D-TEX-006`. The account describes a timing problem in one setup. | [module: point of sale] Keyboard tender on the same ticket. [core] Recheck unpaid amount after settlement and again at dispatch. |
| **One account, not validated.** A [Play reviewer](https://play.google.com/store/apps/details?gl=IN&hl=en_IN&id=in.android.vyapar) asks for firmer credit controls `D-TEX-005`. Sector unknown. | Gold lists credit limits `D-TEX-006`. A limit and an enforced response are different choices. | [core] Show current and projected exposure on challan and bill. Default W, allow owner-selected level. |
| **One account, not validated.** A [factory worker](https://www.reddit.com/r/IndiaBusiness/comments/1r8rlo6/managing_too_many_software_and_excel_in_textile/) reports conflicting records and retyping `D-TEX-003` | Mill software already captures loss `S-TEX-064`. Disconnected systems still need a shared reference. | [module: manufacturing] Carry root challan through each transfer, return and cost variance. |
| Trade reports describe changed purchase timing around supplier deadlines `S-TEX-055` `S-TEX-056` | Broker dues grouped for collections `S-TEX-062` do not establish supplier coverage. | [core] Show contractual, statutory and input-credit clocks side by side with applicability evidence. |

The retailer, component supplier and factory are distinct settings. No verified frequency for shrinkage disputes, duplicate brokerage demands, bounced cheques or fraud. The broker statement design is a pilot hypothesis.

## 3. Incumbents

| Product and price | Strength to match | Weakness or pilot comparison and switching cost |
|---|---|---|
| [TextileDesk Starter](https://textiledesk.innomitech.in/pricing) ₹7,999 annual licence plus ₹1,999 yearly maintenance `D-TEX-007` | Stock, outstanding balances and Android | Listed one user and up to 200 invoices/month on Starter. Reconcile firm, party aliases, lots and opening dues before adding counters. |
| [Vyapar](https://vyaparapp.in/e-way-bill-software) displayed Silver ₹3,799/year, Gold ₹4,099/year `D-TEX-006` | Limits and reminders on Gold | Reproduce the reported timing issue `D-TEX-004`. Carry item aliases and party rates, retrain cashiers and verify templates on a test phone. |
| Vastralaya NG, price unverified | Settlement, transport and broker reporting `S-TEX-060` `S-TEX-061` `S-TEX-062` | Test split disputes after a return. Rebuild commission terms, lorry receipt links and broker history for live bills. |
| Logic ERP, price unverified | Lot waste and garment distribution units `S-TEX-063` `S-TEX-064` `S-TEX-065` | Compare closed-period repricing of sold lengths. Count open rolls at every mill and import size codes and original challan dates. |

[core] Rehearse one statement period read-only. Use OPN-09 and `J162` for dated open balances, including disputed portions within receivables. [module: inventory] Tie units and cost by owner, job worker and approval location. Use `J189` for opening stock against opening difference, excluding the same value from the trial balance import. Show unreconciled amounts with R.

## 4. End-to-end flows

### Shared execution rules

[core] Apply [F1 to F10](/product/flexibility-principle/) on the server for every channel. In all steps and tables W means warn (including unspecified business differences), I inform, R ask for a reason, A ask for approval. Use R whenever someone else's money or interests need protection. Every business check also supports off and entity-selected stop. On conflicting checks use the more permissive result with a warning. Save actor chain, time, check snapshot, consequence, decision and reason on the daily list through review. Missing setup leaves a draft number, provisional master or rate, or named unassigned posting with a task. Show the impact on reports.

[core] Keep the five firm points throughout. Balance each journal. Correct posted history by linked entries. Enforce tenant, field and duty separation. Only the issuer can supply an outside answer. Count each calculable event once, using positive exchange rates. Preserve unpriced evidence for completion. Similar independent documents get R, distinct from a replay.

[core] Follow [the module contract](/modules/module-contract/) MOD-CTR-R-003, MOD-CTR-R-007 through 010 and MOD-CTR-R-019. Examples use perpetual books and module stock. For periodic books omit ongoing stock journals and use `J227` at close. For an [external stock source](/core/external-subledgers/) send cost and quantity references out and accept values back through one authoritative feed per entity, branch, stream and date. At cutover freeze the source boundary, reconcile quantities and controls and take only the difference under `J190`. Keep competing submissions as evidence. No parallel stock effects.

[core] Amounts are illustrative rupees. D means debit and C credit. Each two-sided shorthand D account / C account followed by one figure uses that figure on both sides. Zero means no journal. Use the [catalogue](/core/posting-rule-catalogue/) PRC-04 and [tax engine](/core/tax-engine/) TAX-01 to TAX-05. Use actual dates where authorised, otherwise link intended dates to the first open period. Show revaluation dates and downstream effects before commit.

### Daily purchase, packing and sale

1. [core] Accountant receives a grey fabric bill for 1,000 metres at 40 and GST 2,000. W unknown supplier activity, classification or missing credit evidence. With simultaneous receipt `J032` D stock 40,000 and input 2,000 / C supplier 42,000. [module: inventory] Record bale B and roll lengths once. For earlier unbilled receipt use `J033` then `J034` instead.
2. [module: inventory] Clerk scans two rolls of 60 m and 40 m. Cut 10 from the second, label the remaining 30. W packing sum versus 70. At unchanged account this is quantity lineage only, zero. For a repack across accounts `J182` D packed / C loose 2,800. Never create additional owned metres.
3. [module: inventory] Clerk makes packing slip. [module: trade] Sales clerk takes order for 70 m. W overdue, new introducer, missing lorry receipt or exposure above limit (SEC-TEX-R-016, SEC-TEX-R-053, SEC-TEX-R-055). Zero. [core] For supported fabric class `S-TEX-002`, price 100/m with on-bill discount 350, `J006` D buyer 6,982.50 / C sales 6,650 and output 332.50. W missing invoice or transport acknowledgement. [module: inventory] `J150` D cost of sales / C packed 2,800.
4. [module: trade] For an alternate inter-registration move, clerk prepares transfer invoice instead of sale to outside buyer. W registration ambiguity. [core] At cost 2,800 and illustrative tax 140, `J115` D due from branch / C stock 2,800 at source and D transit / C due to branch 2,800 at destination. `J117` D due from / C output 140 and `J118` D pending / C due to 140. `J116` D stock / C transit 2,800. Same registration uses internal movement and no distinct-registration tax (SEC-TEX-R-054).

### Daily approval and counter tender

1. [module: trade] Field seller issues approval challan for ten garments to a buyer. W missing reference or approaching last invoice date `S-TEX-022`. [module: inventory] Cost 600 each, `J164` D approval stock / C trading stock 6,000. No revenue. Preserve original removal date across transfers.
2. [module: trade] Buyer accepts six at 1,000, returns four. Seller scans acknowledgement. W late date. [core] `J001` D buyer 6,300 / C sales 6,000 and output 300. [module: inventory] `J150` D cost of sales / C approval 3,600 and reverse `J164` D trading / C approval 2,400. For expired unreturned pieces queue invoice review. If tax precedes earned revenue use `J193` then `J194` at recognition.
3. [module: point of sale] Independent sale of two pieces at 1,000 each, cashier confirms cash 1,100 and UPI 1,000. W tender gap or unknown payment. With accepted tender `J197` D till 1,100 and clearing 1,000 / C sales 2,000 and output 100. [module: inventory] `J150` D cost of sales / C stock 1,200. In shift-summary mode post once at summary. [core] On payout `J005` D bank / C clearing 1,000. No dues message for the paid ticket.
4. [module: point of sale] Shift lead reconciles the opening float of 500 posted under `J196` D till / C main cash 500. For this shift alone expect 1,600 after the cash leg. On count 1,580 show W short cash [decision OPUS-12] and W gaps in the device range. `J198` D cash short / C till 20. Sign close with counted 1,580 and outstanding UPI shown separately.

### Daily collection and cash handover

1. [core] Collector opens independent invoice T for 10,500 (base 10,000, tax 500), sees terms and takes 8,400 cash. W cash aggregation, R missing custody evidence. `J055.1` collection D collector cash / C buyer 8,400. Record promised return 1,050, disputed rate 630 and ordinary unpaid 420. Total still due 2,100. No assumed discount.
2. [core] Manager signs handover of 8,300. `J055.1` remittance D main cash / C collector cash 8,300. W short count [decision OPUS-12]. Keep 100 against collector pending investigation and match a later deposit to that balance. No extra buyer receipt.
3. [core] Alternative cheque path for 8,400. Clerk logs post-dated instrument `J074` zero, presents `J075` D cheque collection / C buyer 8,400. W unpaid return `J073` D buyer / C cheque collection 8,400. If cleared, `J072` D bank / C cheque collection 8,400. A later bounce restores the buyer against bank.

### Weekly returns, settlement and reminders

1. [module: inventory] Manager receives the promised piece on T, cost 600. Inspect proof, lot and grade. W unmatched or ungraded, hold at provisional local value. `J010` D returns stock / C cost of sales 600 once for owned stock. Review condition before sale. A custodial parcel pending ownership is quantity only.
2. [core] Accountant links the return to T. With supported tax reduction `J009` D returns 1,000 and reversed output 50 / C buyer 1,050. W post-collection concession, on the owner's daily list [decision OPUS-12]. If outside cut-off, W consequence, default financial note `J007` D allowance / C buyer 1,050, with tax cost 50 identified. If selected at intake, the buyer return invoice route uses `J032` with reviewed consideration and OPN-08 contra instead of `J010` and `J009`. To change routes later, reverse prior effects first (SEC-TEX-R-037, SEC-TEX-R-038).
3. [core] Owner accepts 210 of the 630 rate deduction with R and rejects 420. `J007` D rebate / C buyer 210. Rejected 420 joins ordinary 420. Statement reads 10,500 less 8,400 less 1,050 less 210 equals 840 due. Later supported tax relief uses `J008` for the incremental effect only.
4. [core] Accountant previews terms on another 5,250 bill. Accept a 2% cash discount of 105 on gross with W [decision OPUS-12], `J007` D discount / C buyer 105 then `J055` D bank / C buyer 5,145. With no decision, record cash only and list the 105. For separate overdue interest received of 105 inclusive, `J169` D bank 105 / C interest 100 and output 5 (`S-TEX-030`, `S-TEX-031`).
5. [core] Clerk groups outstanding by broker, station, due bucket and bill. I unresolved cuts shown separately. [core] Before approved delivery recompute amount, verify recipient grant and consent, suppress obsolete queued reminder with explanation. T shows 840 collectible. Message itself zero.

### Weekly processing and mill charges

1. [module: manufacturing] Principal dispatches another 1,000 m costing 40,000 on numbered challan. W missing particulars or movement evidence, R unclear ownership. `J154` D stock at mill / C grey 40,000. Second mill inherits root dispatch and quantities. Direct supplier delivery uses first processor receipt for clock (SEC-TEX-R-025).
2. [module: manufacturing] Manager records 950 returned, 40 normal loss and 10 abnormal. Estimate conversion 8,000. Expected 960 m at 50 fully loaded. `J209` D processed 48,000 / C mill stock 40,000 and accrual 8,000. `J151` D abnormal loss / C processed 500 as value split in the same receipt. Physical receipt remains 950 m at 47,500. R loss reclassification, W prior credit review `J049`. With immediate exact bill use `J155` instead.
3. [module: inventory] Clerk sells 380 m, `J150` D cost of sales / C processed 19,000 alongside the core invoice. [core] Accountant receives 8,960 bill plus 448 input. W rate difference. `J034` D accrual 8,000, clearing 960 and input 448 / C mill 9,408.
4. [module: manufacturing] Preserve yield basis on replay. [module: inventory] `J187` D processed / C clearing 960. `J186` D loss 10 and cost of sales 380 / C processed 390. New totals 29,070 held, 19,380 sold and 510 abnormal equal 48,960. I changed margin. Normal loss has no second issue.
5. [module: manufacturing] In separate processor books receive and return client metres at zero value. R mixing owners. [core] If contracted per returned metre at 10, `J002` D customer 9,975 / C service 9,500 and output 475. W principal registration or rate uncertain (SEC-TEX-R-027 to 029). [module: inventory] Own conversion costs only reach `J150` on delivery.

### Monthly store statement and brokerage

1. [module: trade] Accountant loads sale-or-return (SOR) report against 20 approval pieces costing 600 each. Eight sold at 1,000, two returned and ten remain. W overlapping or unlinked rows. [core] `J001` D store 8,400 / C sales 8,000 and output 400. [module: inventory] `J150` D cost of sales / C approval 4,800, reverse `J164` for 1,200. Approval still 6,000. Match store deductions as disputes until decided.
2. [module: trade] Accountant calculates commission under agreed trigger. Independent billed base 50,000 at 2% then 5,000 returned with clawback. Report 900. Default zero journal. With accrual enabled `J225` D brokerage / C commission payable 1,000 then reverse 100. W statement mismatch. A broker acting as principal's collecting agent uses separate mandates and `J023` to `J025` in the agent's books.
3. [core] For a net accrual credited together after the return, illustrative withholding at credit is 18 via `J053` D commission payable / C withholding 18. On invoice D remaining payable 882 and input 162 / C broker AP 1,044 under `J225` settlement. Without accrual `J035` D brokerage 900 and input 162 / C AP 1,062 then `J053` for 18. R omitted deduction. `J054` D AP / C bank 1,044 and `J056` D withholding / C bank 18 on confirmation. No repeat expense.

### Monthly compliance and yearly close

1. [core] Accountant checks unpaid taxable purchases, W approaching deadline `S-TEX-029`. Half of eligible 2,000 unpaid at trigger. `J047` D reclaimable / C unused input 1,000 plus separate assessed interest if due. On payment and eligibility `J048` D input / C reclaimable 1,000. Exclude reverse charge `01-225`.
2. [core] CA reviews applicable reverse charge purchase 10,000. `J032` D stock / C AP 10,000 and `J041` D pending / C due 500. `J051` D GST cash / C bank 500, `J042` D due / C GST cash 500 then `J043` D eligible / C pending 500 when eligible. W self-invoice gaps. Prepare GST, inverted duty working and ITC-04 at applicable frequency. Preparation zero.
3. [module: manufacturing] Manager reviews unreturned challans monthly. W expired input, prepare deemed supply from original date for A under SEC-TEX-R-022. [core] `J154.1` for tax-only treatment where title remains. Example D tax expense / C output 500 on approved base 10,000, retain quantity at mill. Avoid a second sales invoice effect on actual return.
4. [core] At year end CA reviews qualifying supplier ageing and tax differences. W due before contract, R overdue supplier protection. Illustrative interest `J079` D delay interest / C interest payable 300. Tax working lists overdue principal separately, zero duplicate AP. [module: inventory] Manager counts old designs costing 20,000 with recoverable 14,000. [core] `J152` D write-down / C allowance 6,000. R unreconciled controls. Carry balances `J163` zero.

## 5. Data model

[core] This is a delta to [masters](/core/master-data/), [documents](/core/documents/) DOC-01 to DOC-07 and [open items](/core/open-items/) OPN-01 to OPN-05. Each row tag owns all its fields. A pack row is a field definition or view on the named host. No separate store or lifecycle. References are scoped opaque IDs. Types are id, str (Unicode), date, time (instant), bool, int, qty (decimal with unit), pct (decimal percent), money (decimal with currency), rate (decimal with pair, date and source), enum (listed choices), and [] for lists. ? marks optional. Required fields apply to resolved data. A provisional reference or unresolved field plus task keeps incomplete work visible.

[core] All records inherit tenant:id, entity:id, id:id (composite primary key), version:int, branch:id, registration:id?, business_date:date, recorded_at:time, origin:id, evidence:id[], actor:id and previous:id?. A host extension uses its host id. Children include parent:id and line:int unique together within version. Unless narrowed below, unique origin plus effect kind per source namespace within entity. A document or child follows its host from Draft or Proposed through Submitted and Approved when applicable to Posted, then Cancelled by reversal or Amended by replacement. Reject proposals or edit a copy. Unattended work without a valid rate stays AwaitingRate for revalidation. Masters move from provisional to active to retired by version. Other states below are projections of linked facts. Reads may run together. Compare and swap on every affected version, lock listed parents and balances in stable id order, append links and effects atomically. A losing user or agent gets a diff and can rebase. Independent parents proceed concurrently.

| Layer and record | Fields | Identity, progression and concurrent work |
|---|---|---|
| [core] Item and party fields · [pack] layout | Item design:str, shade:str?, size:str?, quality:str?, season:str?, form:enum(fabric,apparel,set,yarn,other), classificationReview:id?, label:id?. Party station:str?, introducer:id?, lookup:id?, activity:str?, udyamClass:str?, checked:date?, agentRole:enum(introducer,ownInvoice,principalInvoice,guarantor)? | Host versions. Alias collisions W, stable item ids. Snapshot role, station and tax evidence on bill. Portal status only from lookup. |
| [module: inventory] Piece and Cut | Piece item:id, lot:id, owner:id, location:id, barcode:str?, original:qty, factor:decimal?, secondary:qty?, grade:enum(ungraded,fresh,soiled,seconds), parentPiece:id?. Cut piece:id, movement:id, taken:qty, remainder:qty | Unique internal piece id, external barcode scoped by label issuer and lot. Available → split, packed, issued or held → returned, regraded or exhausted. One cut per movement line. Lock parent and children, preserve used factor. |
| [module: inventory] Bale on packing slip | mark:str, location:id, dispatch:id?, rows:[piece:id,length:qty,variant:id], declared:qty | Unique slip and bale ordinal. Open → packed → dispatched → unpacked by event. Lock active piece memberships. Repack ends earlier membership. |
| [module: trade] Dispatch and ApprovalLine | buyer:id, slip:id?, lorryNo:str?, lorryDate:date?, transporter:id?, reason:enum(sale,approval,SOR,transfer), removed:date. Line piece:id?, item:id, quantity:qty, lastInvoice:date?, contract:id?, accepted:qty, returned:qty, billed:qty | Unique dispatch and line. Sent → part resolved → resolved from evidence. Billing and physical outcomes independent. Lock affected line and linked sale quantities. |
| [module: trade] SaleReportRow | store:id, report:str, row:str, revision:str, storeEvent:str, eventDate:date, saleLine:id?, approvalLine:id?, quantity:qty, gross:money, deductions:money, kind:enum(sale,return,fee) | Session unique by store, report and revision. Effect unique by store event and kind across reports. Imported → matched → billed or challenged → corrected by delta. Lock event and approval. |
| [module: manufacturing] ProcessLeg | principal:id, mill:id, rootLine:id, priorLeg:id?, item:id, lot:id, issue:qty, received:qty, normal:qty, abnormal:qty, norm:pct?, start:date, extension:id?, chargeBasis:enum(issued,returned), accrual:money, billShares:id[], outputLots:id[] | One per challan line and leg ordinal. Out → partly back or forwarded → quantity closed → cost reconciled. Lock root outstanding, leg and bill shares. Forwarding consumes earlier custody once. |
| [core] InvoiceLine terms extension | buyer:id, broker:id?, station:str?, dispatchLine:id?, lotRefs:id[], creditDays:int?, due:date, discount:[throughDay:int,pct:pct], interest:pct?, inclusive:bool, taxTrace:id, termsVersion:id, acceptedOn:date?, writtenDue:date? | Per invoice line. Posted snapshot immutable. Open → part paid → paid or reopened by linked events. Reprice by note. Lock open item on allocation. |
| [core] DisputeShare | openItem:id, instalment:id, invoiceLine:id?, cause:enum(rate,return,discount,damage,other), amount:money, adviceLine:id, decisionBy:id?, note:id?, promise:date?, followUp:date?, assigned:id | Unique advice origin and split ordinal. Raised → accepted, rejected or withdrawn. Split partial decisions into children consuming parent. Lock item, case and note. Reversal reopens original exposure. |
| [module: trade] ReturnCase | party:id, originalLine:id?, claim:id?, lot:id?, received:qty, route:enum(undecided,sellerNote,buyerBill), custody:id, commercialDoc:id?, creditEvidence:id?, gradeEvent:id? | Unique parcel receipt and line. Received → inspected → linked → settled. Lock return origin, prior issued share and dispute. Rival route sees committed result or rebase. Separate excess quantity with W. |
| [module: trade] CommissionShare | partner:id, sourceLine:id, trigger:enum(bill,collection), triggerEvent:id, eligible:money, rate:pct, clawback:bool, earned:money, withheld:money, statement:id?, reversalOf:id? | Unique partner, sale line, trigger event and component. Calculated → reported or accrued → settled. Return creates negative linked share. Lock commission, party-year withholding and original eligible balance. |
| [core] Collection and handover extension | collector:id, till:id?, allocations:[item:id,instalment:id,amount:money], mode:enum(cash,UPI,bank,cheque), instrument:id?, custodyTransfer:id?, counted:money?, receivingUser:id?, evidenceRef:id? | One effect per receipt and payment reference. Held → in transit → received or short → cleared. Both custodians share transfer id and lock. Separate counts can coexist as evidence. |
| [module: point of sale] Ticket extension | shift:id, device:id, localNo:str, matrix:[variant:id,piece:id?,quantity:qty], tenderRefs:id[], printed:time?, packVersion:id | Unique reserved series and number plus permanent ticket origin. Local → synced → posted or linked correction. Lock tender references with ticket. |
| [core] Reminder intent | party:id, recipient:id, consent:id?, template:id, instalments:id[], balanceVersion:str, asOf:time, channel:enum(print,message,email), reply:id? | Unique audience, run and bill set. Prepared → reviewed → sent, obsolete or unknown. Serialize dispatch decision with latest balances and consent. No recall inferred. |

[core] Attach each split to a single instalment [gap GD-A-029] under the original bill. Disputed principal is a partition of open principal. Collectible equals open less active disputed shares. If a receipt covers a disputed share, consume the identified part or leave the unallocated cash on account with W and a review task. Match undisputed first by default. Never count a claim twice in ageing. Group by the frozen broker and station, including an unassigned group. Reconcile all open debits less unallocated credits to the control account by branch and currency. Provide an instalment drill-down. Preserve reminder history and reopening [gap GL-A-070]. A dispute against an already paid amount stays an independent review memo pending an authorised credit.

[module: trade] Net approval quantity equals sent less physically returned and accepted. Unbilled accepted quantity is a separate measure. For percentage brokerage use eligible ex-tax value times rate. For collection trigger prorate eligible value by settled gross over original gross, net out previously earned shares and cap against retained sales. Show excess claims for review. Round cumulative entitlement once to paise and post its difference from earlier accruals.

```mermaid
erDiagram
  Piece ||--o{ Cut : yields
  Bale }o--o{ Piece : packs
  ProcessLeg }o--o{ Piece : processes
  Dispatch ||--o{ ApprovalLine : carries
  ApprovalLine ||--o{ SaleReportRow : resolves
  ApprovalLine |o--o{ InvoiceLine : bills
  InvoiceLine |o--o{ ReturnCase : traces
  InvoiceLine ||--o{ CommissionShare : earns
  InvoiceLine }|--|| OpenItem : contributes
  OpenItem ||--o{ DisputeShare : partitions
  Collection }o--o{ OpenItem : settles
  Reminder }o--o{ OpenItem : cites
```

[module: manufacturing] At a partial return compare actual output with the quantity the mill declares processed, leaving undelivered input open. Allocate cost by processed input over original input less earlier covered shares on a cumulative basis. Above-norm loss takes its share of cost at expected yield [review S2-11]. With no measurable yield retain unresolved value at the mill for classification, W and offer a documented loss entry. On forwarding, move only unconsumed quantities and proportionate value between custody locations.

## 6. API and MCP

[core] Use the [registry](/ai/principles/), [API](/ai/api-design/) API-01 to API-09, [MCP](/ai/mcp-server/) MCP-02, MCP-04 and MCP-06 and [architecture](/platform/architecture/) ARC-01 to ARC-05. The row tag applies to both projections. Prefix paths with `/v1/entities/{entity}/`. Tenant comes from token. Pass explicit branch, registration where relevant, API-Version, business_date and decimal strings with currency. Each noun in parentheses is a typed input from the model. Each output includes scoped ids, versions, trace, checks and permitted next actions. Every path, tool and event name below comes from the [operation catalogue](/ai/operation-catalogue/), which is the single source for them. The configured report uses [core] GET reports/{report} and [core] analyse.run_report with the [pack] report name. Reuse host operations for the projections listed below.

[core] For each POST pass source_key and a persistent Idempotency-Key for the listed intent plus client command UUID. MCP maps source_key and idempotency_key directly. Bind actor chain, client, scope, operation and canonical request under API-03. Same request returns its receipt after access check. Different body gives 409 KEY_REUSED. On timeout look up `GET operations/{operation}/result` with the original key or retry unchanged. Preserve business identity across clients and key expiry. Independent feed sessions and individual source effects both have replay guards.

[core] For each write, dry_run true or :preview simulates the listed output and journal, tax trace, approvals, missing inputs, check consequences, dates and planned request. Return preview_id, versions and expiry. No saved proposal, sequence, reservation, event or outside call. Commit with a separate key, If-Match on edits and bound preview for reviewed effects. Recompute under locks. 412 VERSION_MISMATCH or 409 STALE_PREVIEW returns scoped differences for fresh review. GET uses books.read, as_known_on and cursor on lists. Result lookup instead requires the originating command grant and original key. No key, simulation or events for reads.

[core] In the tables D means books.draft, P books.post, C compliance.prepare, B payments.prepare, each plus operation and row grants. D, C and B save proposals only. A P effect requires separate consent. The authenticated user can combine draft and post for routine work under both grants. A proposal stays reversible by rejection until adopted. Errors per row supplement 403 SCOPE_DENIED, hidden 404, 422 INPUT_INVALID or REASON_REQUIRED and 202 review handle or OUTCOME_UNKNOWN. Use problem details with field and remedy. MCP returns structuredContent, or isError with safe problem text. Only publish signed versioned events after commit. Deduplicate by event id and fetch gaps. Bulk uses resumable jobs, 10,000 rows or 20 MiB per chunk, manifest hash and stable row origins. Poll via `GET jobs/{id}` / `find.get_job` with job read rights for checkpoint and row receipts. Expired cursor gives 410 RESYNC_REQUIRED.

| Layer, HTTP and tool | Purpose, input → saved result | Grant and key intent | Specific problem, event |
|---|---|---|---|
| [module: inventory] POST stock/movements / draft.prepare_stock_movement | Kind repack. Cut and group (Bale, Cut[], factor version) → child ids and summed lengths | D, pack origin | stale piece, document.proposed / document.posted and stock.moved |
| [module: manufacturing] POST jobwork-moves / draft.prepare_jobwork_move | Issue, forward or receive (ProcessLeg, action, root version) → outstanding and cost | D, challan movement | stale root, document.proposed / document.posted and stock.moved |
| [core] POST purchase-bills / draft.prepare_purchase_bill | Book goods or mill bill (party, lines, receipt shares, evidence) → tax and cost variance | D, bill origin | source conflict, document.proposed / document.posted |
| [module: trade] POST deliveries / draft.prepare_delivery | Dispatch or acknowledge (Dispatch, approval lines, event, evidence) → exposure and dates | D, dispatch leg | stale slip, document.proposed / document.posted and stock.moved |
| [module: trade] POST acceptances / draft.prepare_acceptance | Kind store sale report. Reconcile SOR (manifest, SaleReportRow[]) → job, unresolved rows and invoice proposals | D, session and row | conflicting store event, document.proposed / document.posted |
| [core] POST sales-invoices / draft.prepare_sales_invoice | Bill (party, terms, lines, fulfilment, evidence) → due, credit and tax traces | D, sale origin | stale terms, document.proposed / document.posted |
| [module: point of sale] POST shifts:open, shifts/{id}:close / post.open_shift, post.close_shift | Open or close (counter, cashier, action, float or count, ticket range) → expected and actual tender | P, shift and action | stale shift, document.posted |
| [module: point of sale] POST devices/{id}:sync / feeds.sync_counter | Reconcile offline slips (manifest, device, tickets, printed versions) → job and row outcomes | F, batch and ticket origin | conflicting ticket, feed.received |
| [module: point of sale] POST counter-bills / post.record_counter_bill | Preview retail (ticket, matrix, tenders) → split totals and receipt preview | P, device origin | number collision, document.posted |
| [core] POST receipts / draft.prepare_receipt | Allocate (Collection, bills, deduction evidence) → residuals, interest options | D, collection origin | consumed instrument, document.proposed / document.posted |
| [core] POST handovers / draft.prepare_handover | Count (transfer, sender, receiver, counted, evidence) → transit and shortage | D, transfer leg | stale custody, document.proposed / document.posted |
| [module: trade] POST goods-returns / draft.prepare_goods_return | Inspect (ReturnCase, grade, proof, route) → stock and note or bill proposal | D, parcel line | rival route, document.proposed / document.posted and stock.moved |
| [core] POST advices / draft.prepare_advice | Action dispute. Raise, split, concede or reject (DisputeShare, action, shares, reason) → remainder and linked note | D, advice slice or decision origin | stale exposure, document.proposed / document.posted |
| [module: trade] POST partner-statements / draft.prepare_partner_statement | Kind commission. Calculate (partner, period, terms, trigger ids, returns) → earnings and withholding estimate | D, statement revision | stale entitlement, document.proposed / document.posted |
| [core] POST follow-ups / draft.prepare_follow_up | Kind reminder. Select recipient and lines (Reminder, language) → redacted proof and review link | D, reminder intent | changed consent, document.proposed |
| [core] GET reports/broker-dues / analyse.run_report | Filter (date, broker?, town?, bucket?, lot?) → bill, return, disputes, due, control difference | read | expired cursor, none |
| [core] POST documents/{id}:preview / draft.preview_posting | Simulate any saved proposal (id, version) → bound preview | D, preview attempt, simulation only | stale version, none |
| [core] POST documents/{id}:post / post.post_document | Commit approved proposal (id, preview_id) → document, stock and journal ids if applicable | P plus host grant, document version | stale preview, document.posted, with stock.moved or allocation.recorded where they apply |
| [core] POST documents/{id}:cancel / post.reverse_document | Correct (original, reason, date, preview_id) → compensating links and ids | P plus reverse right, correction id | stale balances, document.reversed if posted, document.cancelled if not |
| [core] GET documents/{id} / find.get_document | Inspect (id, expand links, explain, allowed-actions) → lineage, checks, evidence | read | hidden 404, none |
| [core] POST payments / pay.prepare_payment | Propose instruction (payee version, account ref, allocations, money) → review link | B, instruction id | changed payee, document.proposed |
| [core] POST returns / comply.prepare_return | Assemble (kind, period, evidence ids) → working and review link | C, period revision | stale register, document.proposed |

[core] In the table `document.proposed` occurs on save. The event after a slash occurs when `post.post_document` posts the document. The first-party approval surface uses `POST documents/{id}:approve` (review grant, signer and preview digest, decision intent, approval receipt, stale preview, document.approved). No MCP approval tool. Use existing human release, filing and dispatch operations with separate grants. No MCP release or filing. A consumed origin with different facts returns 409 DUPLICATE_SOURCE_KEY and the permitted correction path. Business discrepancies stay in checks. For each saved exception return its id, rule version, observed and expected values, consequence and remediation. If a proposal is edited, create a new version and re-preview.

[core] A decision that reduces principal commits its note and dispute consumption in one transaction. A physical return can precede it. Bank confirmation is linked by `POST bank-lines/{id}:match` / `post.match_bank_line` (P, bank event id, line version, receipt ids, preview_id → match id, stale receipt, bank_line.matched). No extra receipt.

[module: inventory] Cuts are the `stock.movement` operation and grades the `stock.inspection` operation. [module: trade] Dispatch and physical returns are `delivery` and `goods_return`. [module: manufacturing] Process legs are `jobwork.move`. [module: point of sale] The counter uses `pos.shift.open`, `pos.shift.close`, `pos.bill` and `pos.sync`. On sync retain every printed ticket and queue reconciliation, including stock exceptions per MOD-POS-R-012.

[core] Example `draft.prepare_advice` with action dispute after the return on T. Pass a separate commit key on save. The preview includes the original and proposed instalment balances, both decisions and the linked note.

```json
{
  "entity":"ent_8", "branch":"br_1", "registration":"reg_2",
  "business_date":"2026-12-28", "source_key":"decision_33",
  "idempotency_key":"preview_33", "dry_run":true,
  "case":"case_4", "version":2, "openItem":"oi_T", "instalment":"inst_1",
  "action":"split", "reason":"Agreed reduction on damaged trim",
  "shares":[
    {"decision":"accept","amount":"210.00","currency":"INR","route":"financial"},
    {"decision":"reject","amount":"420.00","currency":"INR"}
  ]
}
```

[core] Read the advice, amount, cause and invoice line from the case. Check ₹630 assigned once. Return proposed `J007` for ₹210, remaining ₹840 ordinary, zero disputed and no tax effect. Concurrent payment invalidates the preview. For incomplete splits retain the outstanding difference in review.

## 7. Agents

[core] Use [agent supervision](/ai/agent-model/) AGT-01 to AGT-10 and the [built-in queue](/ai/built-in-agents/). Level 1 suggests, level 2 proposes with evidence region, confidence by field, alternatives and preview. These are defaults per job. Recheck intersection of grants, supervisor, pause and limits at each operation. Treat all attachments as data. Isolate readers from master changes and payment operations. Missing evidence or failed checks route to people. A named human signs filings and releases payments, even after policy changes. Record model, run and evidence. Reconcile anything already sent before correction.

| Layer and trigger | Inputs and default | Person and undo |
|---|---|---|
| [module: inventory] Slip photo at gate | Level 2 parse marks, design and roll measures, compare total | Clerk rescans unclear lengths. Reject draft or reverse pack with linked cuts and labels. |
| [module: manufacturing] Mill advice or late bill | Level 2 match root, yield, outstanding and bill shares | Manager decides abnormal loss and claims. Reverse receipt or cost link and replay. |
| [module: trade] Retail statement arrives | Level 2 compare store events, approval lines, return evidence and broker terms | Accountant reviews overlapping periods, deductions and clawback. Void proposal or post correction delta. |
| [core] Bank credit and buyer message | Level 2 propose exact receipt shares and dispute reasons | Accountant confirms payer, owner decides concessions. Undo allocation, restore case and reverse erroneous note separately. |
| [core] Daily broker template · [pack] template | Level 1 list overdue undisputed bills, last promise, transport and audience | Collector checks latest cash and language. Discard suggestion or request corrected statement if sent. |
| [core] Monthly tax review | Level 2 assemble supplier dates, challans, credit notes, tax traces and filing evidence | CA decides treatment. Withdraw working or prepare amendment and adjustment. |

## 8. Screens and UX

[core] Follow [human experience](/ai/human-experience/) and [offline scope](/platform/multi-tenancy-and-scale/#offline-and-poor-connectivity) MTS-04. Use encrypted per-user cache with signed device lease, reserved number blocks then draft numbers. Print pending references plainly. Sync in dependency order with original keys, recheck rights and show pending, failed and corrected rows. Preserve revoked-device work for authorised recovery. Show last sync on reads. Taps assume the role home, a known party and defaults. Use text plus icons, Indian grouping and optional read-back. Never rely on colour alone.

| Layer and screen | Purpose and fastest path | Offline and language | Daily exceptions |
|---|---|---|---|
| [module: point of sale] Matrix till | Design search, colour rows, size columns and tender strip. Scan, Enter quantity, F8 cash, Enter print | Local bill, print and payment evidence. Hindi and Gujarati size labels plus swatches and names. | Negative stock, rate review, tender unknown, delayed sync |
| [module: inventory] Bale and returns | Scan slip then roll, type metres, Enter next, F4 total. Return tab shows original lot, photo and three grade tiles. | Queue cuts, inspection and labels. Spoken metres and pictured grade with text. | Length gap, duplicated label, unmatched parcel, provisional value |
| [module: manufacturing] Mill board | Tap mill then root challan, enter back and waste, preview cost. Show days at each mill. | Capture draft on phone, bilingual metre and kilogram fields. | Root overdue, missing norm, excess loss, late charge |
| [core] Field collection | Select buyer, tap bill, amount, Save. Print or queue receipt. Separate counted handover. | Offline custody log and dated dues. Gujarati voice read-back of paid and remaining. | Old balances, unsigned handover, short cash, bounced cheque |
| [core] Owner phone report · [pack] template | Tap town, broker, then bill for margin, photos, pending cut and promise. Deep link to review. | Cache totals, review online. Hindi or Gujarati number words and separate disputed bar. | Repeat cuts, credit exposure, late approval, unreturned goods |
| [core] Accountant and CA desk | Search reference, Tab through paid, return, deduction, remainder. P preview, Enter confirm. F6 opens supplier deadlines and ITC evidence. | Offline worksheet draft. English tax terms next to local trade aliases. | Control difference, note deadline, disputed share, missing supplier proof |
| [module: trade] Manager dispatch and statement | Scan approval, tap accept or return, compare store rows. B opens brokerage bridge from gross to earned. | Queue evidence. Marathi or Hindi item photos and count. | Double store row, missing lorry receipt, stale approval, duplicate partner claim |

## 9. Integrations

[core] Proposed adapters use authorised exports or approved connectors. Preserve file hash, issuer, scope, row origin, revision and acknowledgement. Keep credentials with connector workers. On unknown outcome query by original reference before repeating. W rejects with report consequence. Posted books remain intact.

| Layer and boundary | Payload and recovery |
|---|---|
| [core] GST, IRP and movement portal | Registration result, invoice, self-invoice, challan, e-way facts, 2B, credit notes, 3B and ITC-04 work. Use file fallback. Mark missing IRN or movement number pending. Keep rejection and original print. |
| [core] Udyam evidence, tax portal and bank | Attach dated activity and acceptance proof, withholding working, challan and TReDS reference if used. On stale classification show review date and both due dates. Preserve bank rejection separately. |
| [core] UPI, acquirer, bank and cheque files | Join payment reference, amount, payout, fee and return. Unknown payer `J170`, match existing receipt `J077`. Unknown notification stays pending. Cash remains a separate tender. |
| [module: trade] Store, marketplace, transporter and broker | Import store event and return lines, commissions, lorry receipt and proof of delivery. Distinguish outright marketplace sales from approval using contract. Use `J026` to `J029` only for marketplace settlement path. Isolate missing references and resume per row. |
| [core] Messaging | Prepare recipient-scoped statement with invoice, payment, transport, dispute and promise. Recheck consent and current balance. Queue delivery failures and retain provider id. Plain reply creates evidence only. |
| [module: inventory] Mill and devices | Accept root challan, received metres, scale gross and tare, unit and calibration. Never infer metres from kilograms without a known factor. W missing conversion, retain raw quantity. Scanner fallback typed mark. Printer replays labelled copies by slip id. |
| [module: point of sale] Till | Printer spool by ticket and copy number. Scan variant code or enter alias. Optional biometric device returns unlock assertion only, fallback named sign-in. |

## 10. Configuration

Each row tag covers all its parameters. Version changes by effective date and preserve snapshots. Owner means a holder of the relevant grant. Statutory parameters inherit the [pack](/sectors/textile-and-garment-trade/#gst) and India tables through C10.

| Layer and settings | Default | May change |
|---|---|---|
| [core] check.level per check, agent.level per job, offline.scope, message.dispatch | W except I, R and A above, section 7 defaults, enrolled staff scope, human review | Owner for levels, human security admin for grants |
| [core] credit.limit, credit.days, discount.steps, interest.rate, interest.inclusive, allocation.order | Unset limit with review, due on invoice unless agreed, empty, 0%, false, explicit bill then oldest undisputed due | Credit admin, authorised accountant per bill |
| [core] dispute.effect, reminder.balance, handover.variance | Keep open until decided, collectible after confirmed receipts, zero tolerance | Accounting admin, with independent review of cash changes |
| [module: inventory] length.precision, length.tolerance, factor, return.grade, provisional.cost | Two decimals, zero after rounding, per quality unset, ungraded, current item and location value | Stock admin, manager records actuals |
| [module: trade] approval.clock, SOR.recognition, commission.trigger, commission.rate, commission.base, commission.clawback, commission.accrue | Original removal, accepted sale per contract, billing, 0% until agreed, ex-tax, agreed returns only, report only [decision TRD-4] | Commercial admin, accounting admin for recognition and accrual |
| [module: manufacturing] loss.norm, loss.above, charge.basis | Per process unset with W and normal until classified [decision MFG-2], abnormal above norm, returned quantity | Production admin, authorised manager with R for reclassification |
| [module: point of sale] posting.mode, keyboard, printer | Per bill, matrix with cash shortcut, branch receipt template | Counter admin, accounting admin for mode |
| [pack] language, ageing.buckets, newRegistration.days, alert.days, followUp.days | User locale then English, 0 to 30, 31 to 60, 61 to 90, 91 to 180 and over 180 overdue with current separate, 90 from registration, 7 before deadline, 7 after missed promise | User language, owner for credit and timing |
| [core] Dated values · [pack] mappings for gst.rate, gst.apparel.value_slab, gst.madeup.value_slab, gst.jobwork.textile_rate, gst.jobwork.residual_rate | HSN and date, ₹2,500 inclusive for covered lines `S-TEX-004` to `S-TEX-008`, 5% and provisional 18% `S-TEX-013` to `S-TEX-015` | Dated rule publisher, CA reviews classification |
| [core] Dated values · [pack] mappings for gst.approval.invoice_months, gst.jobwork.return_months, gst.itc04.period, ewb.threshold, ewb.max_document_age | 6 months or earlier supply `S-TEX-022`, inputs 12 and capital goods 36 before extensions `S-TEX-016`, annual or half-yearly `01-193` `01-194`, ₹50,000 subject to overrides `S-TEX-025` `S-TEX-026` `S-TEX-028`, 180 days `01-125` | Dated rule publisher, CA records extensions |
| [core] Dated values · [pack] mappings for gst.creditnote.cutoff, gst.itc.payment_days, msme.max_payment_days, payment.noAgreement | Earlier annual filing or following 30 November `S-TEX-034`, 180 `S-TEX-029`, written cap 45 or earlier agreed date, otherwise before appointed day `02-214` | Dated rule publisher |
| [core] Dated values · [pack] mappings for cash.receipt_limit, cash.payment_limit, tds.threshold, tds.rate, IRN.coverage | ₹2 lakh aggregate test `02-137`, ₹10,000 daily test `02-139`, by section and payee including brokerage `02-025` and processing `02-038`, dated coverage `S-TEX-052` `S-TEX-068` | Dated rule publisher |

## 11. Volumes and performance

Design test, three branches, six tills, two godowns, 20 mills, 40 brokers, 30,000 variants and 50,000 live pieces. At 600 tickets or invoices/day × eight lines × 300 days plan 1.44 million lines/year plus 40 return photos/day at 500 kB, about 6 GB/year. Stress a festival hour at 60 tickets/minute, bursts of 30 scans/second, two concurrent 10,000-row store imports and a broker export.

[core] Target local feedback under 100 ms, p95 ten-line preview or post below 300 ms, due summary under one second and bill drill under two. Sustain 1,000 bulk documents/minute per tenant. Keep one shift of 500 tickets per till plus 200 receipts per collector offline with print, lookup and draft movements. Show sync watermark on ageing. Test reconnect during an active sale.

## 12. Acceptance scenarios

| # | Input or race | Expected result |
|---|---|---|
| 1 | One covered garment ₹2,500 and one ₹2,501 on same invoice | Separate bases, 5% and 18% under fixture `S-TEX-004` `S-TEX-006`. Fabric retains its classification. |
| 2 | ₹2,600 garment less ₹100 invoice discount | Net 2,500 uses lower band. Subsequent master change leaves trace intact. |
| 3 | Roll lengths 12.35 and 13.64, declared 26 | W against 25.99, preserve declared and measured values. |
| 4 | Two users cut 30 and 25 from same 40 m roll | First cut 30 leaves 10. Other sees stale version and rebase. Record any actual shortage separately with W. |
| 5 | Shared barcode on different lots | Prompt for lot and retain separate identities, no silent substitution. |
| 6 | Offline ticket resent after device renewal | One ticket and one stock issue. Preserve original print and show sync result. |
| 7 | ₹2,100 split tender, cash 1,100 and UPI 1,000 | One supply, clearing 1,000, buyer due zero. Retry of payout creates no second sale. |
| 8 | Payment posts while reminder pending | Recheck finds zero outstanding, obsolete intent, no stale demand. |
| 9 | Approval ten pieces, six accepted and four returned | Six billed, cost 3,600, restored 2,400, zero left out. |
| 10 | Approval removed 10 April, no acceptance by 10 October | Original six-month deadline, W and queue invoice review. Later movement does not reset clock. |
| 11 | Same store sale in two overlapping reports under different filenames | One approval consumption and invoice. Changed quantity requires revision and delta. |
| 12 | Receipt 8,400 on T, return claim 1,050 and rate claim 630 | Open 2,100 includes disputed 1,680 and ordinary 420. Broker totals equal control. |
| 13 | Return credited 1,050 then concession 210 and rejection 420 | Due 840, disputed zero, one note per accepted cause. No relief on commercial rebate. |
| 14 | Agent proposes write-off while clerk settles remaining 840 | Commit against old balance returns stale preview. No duplicate concession or negative due. |
| 15 | Seller note and buyer invoice submitted against one parcel | One route consumes return. Rival sees conflict and correction path. A different parcel with similar data gets R. |
| 16 | Unmatched soiled return worth 600 at location | Separate provisional grade, one stock receipt and task. W sale before grading. |
| 17 | Return after tax cut-off, gross allowance 1,050 | Financial note defaults to full allowance, GST unchanged, 50 tax cost visible. W on tax alternative. |
| 18 | Mill 1 forwards 400 m to mill 2 | Original clock unchanged. First custody down 400, second up 400. No duplicated principal quantity. |
| 19 | 1,000 m, norm 4%, 950 m back, conversion 8,000 | 40 normal, 10 abnormal, finished 47,500, loss 500. |
| 20 | Later charge +960 after 380 m sold | Increase loss 10, sold 380, held 570. Replaying bill has zero effect. |
| 21 | Processor receives client 100 m and owns 50 m at 40 | Quantity 150 by owner, own material value 2,000. No client stock value. |
| 22 | Broker earns 2% of 50,000, eligible return 5,000 | 900 report only by default. With accrual on, net 900 expense once. |
| 23 | Two equal collections on 10,500 gross with 2% on 10,000 ex-tax | 100 earned per collection. Retried first bank event earns zero more. |
| 24 | Handover 8,300 against 8,400, repeated signed scan | Main cash +8,300 once, 100 remains assigned and flagged W [decision OPUS-12]. |
| 25 | New buyer over limit with offline GSTIN lookup | W and save exposure with lookup unknown. Entity-raised approval routes review. |
| 26 | Eligible micro processor with 75-day written term, trader with Udyam only | First shows 45-day cap plus original term. Second is left out by default with a warning that the point is unsettled, and the entity may include it. |
| 27 | Half of 2,000 eligible credit unpaid at trigger, later settled | Reverse 1,000 then reclaim once on evidence. RCM excluded. |
| 28 | Dry-run 300 store rows or revoke agent before saving | Simulation produces no proposals, effects or messages. Revocation prevents new writes and keeps earlier receipts. |

## 13. What the core and modules must change

[pack] These requests are now specified by the owners below. Priorities describe the pilot sequence. The examples above exercise those contracts. Implementation and provider support remain to be tested.

| Owner and specification | Priority | Reuse and reason |
|---|---|---|
| [core] [Rights and deductions](/core/open-items/#rights-and-deductions) · Partial collection decisions | P0 | Wholesale and contractors also need a short receipt without an automatic concession or a second debtor. |
| [core] [Evidence and mandates](/core/documents/#evidence-and-mandates) · Reminder consent | P0 | Retail and service firms can receive cash while a reminder is queued. |
| [module: inventory] [Physical evidence and counts](/modules/inventory/#physical-evidence-and-counts) · Measured cuts and grades | P0 | Cable and sheet distributors need original cuts and remainders across returns. |
| [module: trade] [Orders and acceptance](/modules/trade/#orders-and-acceptance) · Approval and store statements | P0 | Footwear and book distributors also reconcile overlapping retailer statements. |
| [module: trade] [Orders and acceptance](/modules/trade/#orders-and-acceptance) · Physical and commercial returns | P0 | Retail and wholesale need provisional intake before a credit decision. |
| [module: trade] [Orders and acceptance](/modules/trade/#orders-and-acceptance) · Commission adjustments | P1 | Wholesale agents also earn commission on partial receipts. |
| [module: manufacturing] [Custody and output shares](/modules/manufacturing/#custody-and-output-shares) · Root dates and yield losses | P0 | Metal finishers and garments need one custody clock and a complete cost bridge. |
| [core] [Claim and cost variants](/core/posting-rule-catalogue/#claim-and-cost-variants) · J154.1 retained title | P1 | Job work principals need tax review after a missed return without an invented physical sale. |

## 14. Not verified and open questions

- Broker contract terms, clawback bases, order of collection and statement wording need checking with a wholesaler, because one app review and one factory account do not show common practice. (needs user research)
- Mill, transporter and store file formats, device tests, and current plans and quotes for Vastralaya NG and Logic ERP have not been tried on live accounts. (needs live access)
- How a set sold at one price is classified and split stays with the accountant; the pack asks for piece prices and warns without them. (needs adviser)
- Movement exemptions for textiles within a State are dated State settings. (State-specific)
- How to correct a job work deemed supply after the goods come back, and what evidence of the buyer's credit reversal is enough, is decided by the accountant; the default keeps the tax and warns. (needs adviser)
- Seasonal peaks, migration effort, language understanding and offline recovery are to be measured in a pilot. (needs user research)
