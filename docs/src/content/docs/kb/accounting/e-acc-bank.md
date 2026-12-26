---
title: "Banking, statement import and bank reconciliation"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 8
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (6,498 lines of logic in 47 files). **387 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. A Bank Transaction represents a statement line. An accounting voucher represents the corresponding event in the books. A payment child connects them and records how much of the line the voucher explains. Clearance dates answer a separate question about when money cleared the bank.

Keep three operations distinct. Classification suggests a rule. Reconciliation allocates money and can set a clearance date. Manual clearance changes a date without creating an allocation. For example, an allocated voucher can be protected from manual changes even while it has no clearance date. See [E-ACC-BANK-127](/kb/rules/e-acc-bank-2/#e-acc-bank-127), [E-ACC-BANK-152](/kb/rules/e-acc-bank-2/#e-acc-bank-152) and [E-ACC-BANK-191](/kb/rules/e-acc-bank-2/#e-acc-bank-191).

## Entities

The rule ranges in the last column contain field definitions, required values, defaults, naming and role grants. A child row belongs to its parent. Only Bank Transaction and Bank Guarantee have independent submission stages.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Bank | Institution | Unique name and SWIFT, site, integration token | Accounts, guarantees and mapping rows | Renamable master, [E-ACC-BANK-001](/kb/rules/e-acc-bank-1/#e-acc-bank-001)–003 |
| Bank Account | Company or counterparty account | Name, number, IBAN, branch, default, disabled, card and password flags | Bank, company ledger or dynamic party | Renamable master, [E-ACC-BANK-004](/kb/rules/e-acc-bank-1/#e-acc-bank-004)–009 |
| Bank Account Balance | One statement closing figure | Day and amount | Company bank account | Unique daily record, [E-ACC-BANK-010](/kb/rules/e-acc-bank-1/#e-acc-bank-010)–012, [E-ACC-BANK-109](/kb/rules/e-acc-bank-1/#e-acc-bank-109) |
| Bank Account Subtype | Finer account grouping | Unique subtype | Bank Account | Renamable master, [E-ACC-BANK-013](/kb/rules/e-acc-bank-1/#e-acc-bank-013)–015 |
| Bank Account Type | Account grouping | Unique type | Bank Account | Renamable master, [E-ACC-BANK-016](/kb/rules/e-acc-bank-1/#e-acc-bank-016)–018 |
| Bank Clearance | Manual date workspace | Ledger, dates, inclusion flags | Bank account and detail rows | Read-only singleton with actions, [E-ACC-BANK-019](/kb/rules/e-acc-bank-1/#e-acc-bank-019)–022 |
| Bank Clearance Detail | One candidate for manual clearance | Amount text, posting, cheque and clearance dates | Dynamic voucher link | Child, [E-ACC-BANK-023](/kb/rules/e-acc-bank-1/#e-acc-bank-023)–025 |
| Bank Guarantee | Guarantee received or provided | Number, beneficiary, amount, validity, charges, margin | Orders, parties, bank, project and predecessor | Submittable with project editable after submission, [E-ACC-BANK-026](/kb/rules/e-acc-bank-1/#e-acc-bank-026)–032 |
| Bank Reconciliation Tool | Matching workspace | Company, account, statement and reference periods, balances | Statement lines and vouchers | Singleton, [E-ACC-BANK-033](/kb/rules/e-acc-bank-1/#e-acc-bank-033)–036 |
| Bank Statement Import | Template-driven import request | Attachment or sheet URL, options, warnings, status | Bank and company account, generic import logs | Creation-based name, [E-ACC-BANK-037](/kb/rules/e-acc-bank-1/#e-acc-bank-037)–042 |
| Bank Statement Import Log | Editable extraction and preview | File, formats, ranges, amounts, PDF tables | Bank account, column map and page images | Random name, Not Started to Completed, [E-ACC-BANK-043](/kb/rules/e-acc-bank-1/#e-acc-bank-043)–048 |
| Bank Statement Import Log Column Map | Grid column interpretation | Header, target, nonnegative index, variable | Import log | Child, [E-ACC-BANK-049](/kb/rules/e-acc-bank-1/#e-acc-bank-049)–050 |
| Bank Transaction | Statement movement | Day, currency, deposit, withdrawal, fees, reference, allocation and status | Account, party, rule, payment rows and predecessor | Series-named and submittable, [E-ACC-BANK-051](/kb/rules/e-acc-bank-1/#e-acc-bank-051)–057 |
| Bank Transaction Mapping | Institution’s template mapping | File field and target | Bank | Child, [E-ACC-BANK-058](/kb/rules/e-acc-bank-1/#e-acc-bank-058)–059 |
| Bank Transaction Payments | Allocation and its origin | Voucher type and name, amount, date, reconciliation type | Bank Transaction and dynamic target | Tracked child, [E-ACC-BANK-060](/kb/rules/e-acc-bank-1/#e-acc-bank-060)–061 |
| Bank Transaction Rule | Ordered classification | Company, priority, limits, direction, action | Description predicates, accounts and party | Named by rule name, [E-ACC-BANK-062](/kb/rules/e-acc-bank-1/#e-acc-bank-062)–066 |
| Bank Transaction Rule Accounts | Split classification line | Account, party, debit and credit expressions, remark | Transaction rule | Child, [E-ACC-BANK-067](/kb/rules/e-acc-bank-1/#e-acc-bank-067)–069 |
| Bank Transaction Rule Description Conditions | Text predicate | Comparison and value | Transaction rule | Child, [E-ACC-BANK-070](/kb/rules/e-acc-bank-1/#e-acc-bank-070)–071 |
| Cheque Print Template | Physical layout and generated format identity | Bank name, dimensions, message, format timestamp | Payment Entry print format | One attachment, protected identity, [E-ACC-BANK-072](/kb/rules/e-acc-bank-1/#e-acc-bank-072)–079 |
| Currency Exchange Settings | Provider configuration | Endpoint, service, protocol, access key and disabled flag | Parameter and result rows | Singleton, [E-ACC-BANK-080](/kb/rules/e-acc-bank-1/#e-acc-bank-080)–083 |
| Currency Exchange Settings Details | One request parameter | Key and value | Exchange settings | Tracked child, [E-ACC-BANK-084](/kb/rules/e-acc-bank-1/#e-acc-bank-084)–085 |
| Currency Exchange Settings Result | One step through response data | Key | Exchange settings | Tracked child, [E-ACC-BANK-086](/kb/rules/e-acc-bank-1/#e-acc-bank-086)–087 |

## Lifecycle and states

A bank account takes its display name and bank separated by a spaced hyphen. A company account must have its own same-company Bank leaf. Disabling it removes default status. Making it default clears prior defaults within the same party type, party, company ownership flag and company. The party’s preferred company account has priority over the company default. When permission checking is requested, a denied final choice yields no result. Deleting the account also deletes balances. Both bank masters remove links from shared contacts and addresses and delete solely linked ones ([E-ACC-BANK-088](/kb/rules/e-acc-bank-1/#e-acc-bank-088)–109).

A draft statement line becomes Pending even on copy or amendment. Validation absorbs excluded fees before deriving totals. Submission allocates rows, sets status and optionally looks up the party. A positive remainder means Unreconciled. Zero and negative remainders mean Reconciled. Settled is a schema choice without a transition in this controller. Discard and cancellation persist Cancelled. Cancellation also disconnects children and ignores GL Entry links. A submitted edit checks repeated references, recalculates, disconnects missing children by child name, allocates and refreshes status ([E-ACC-BANK-132](/kb/rules/e-acc-bank-2/#e-acc-bank-132)–145).

The allocation origin matters on undo. The form’s remove-all action only disconnects entries. The whole-transaction undo endpoint snapshots created vouchers, removes all links and then cancels those created vouchers. Single-entry undo cancels a created voucher directly or removes an existing matched link. Accounting cancellation in the common controller removes references from every noncancelled parent. A copied Payment Entry loses the old clearance date ([E-ACC-BANK-372](/kb/rules/e-acc-bank-4/#e-acc-bank-372)). Sales invoice clearance removal through an allocation affects all its payment children ([E-ACC-BANK-155](/kb/rules/e-acc-bank-2/#e-acc-bank-155)–162, [E-ACC-BANK-169](/kb/rules/e-acc-bank-2/#e-acc-bank-169)).

A template import starts Pending. Blocking warnings send it back to Pending. Generic processing writes In Progress and derives Success, Partial Success, Error or Pending from attempted payloads and recorded outcomes. The independent statement log ends at Completed only after the insertion loop, optional balance write and rule evaluation request. A second insertion returns silently, while edit endpoints reject completed logs ([E-ACC-BANK-270](/kb/rules/e-acc-bank-3/#e-acc-bank-270)–274, [E-ACC-BANK-322](/kb/rules/e-acc-bank-3/#e-acc-bank-322)–340).

## Main flows

### Bring in a statement

1. Choose the entry path. The direct upload API separates a CSV or XLSX header, maps bank-specific headers to one-based positions and submits rows individually with success and error counts ([E-ACC-BANK-171](/kb/rules/e-acc-bank-2/#e-acc-bank-171)–173).
2. For the template workflow save a company and bank account, then choose a file or sheet. Source changes reset the map from Bank. A text attachment goes through MT940 recognition, statement number repair and reference recovery before a private CSV replaces the attachment. A 16-character customer reference can consume overflow. The placeholder NONREF allows fallback to bank and statement references ([E-ACC-BANK-253](/kb/rules/e-acc-bank-3/#e-acc-bank-253)–264).
3. Review and remap the preview. Require Bank Account in serialized column metadata, check access and submit the job. The worker updates the institution’s mapping and rewrites attached data before generic import. Download failed rows to correct individual records. Each successful payload commits independently ([E-ACC-BANK-265](/kb/rules/e-acc-bank-3/#e-acc-bank-265)–286).
4. For the banking importer create a statement log. A grid uses the earliest best-scoring header and the first unclaimed matching role for each label. PDFs keep tables separate. A header score below two triggers content guesses. Only tables with accepted transactions and a mapped description start selected. A user can include one without descriptions, change the header, reassign columns or redraw the extraction rectangle ([E-ACC-BANK-287](/kb/rules/e-acc-bank-3/#e-acc-bank-287)–306, [E-ACC-BANK-315](/kb/rules/e-acc-bank-3/#e-acc-bank-315)–321, [E-ACC-BANK-326](/kb/rules/e-acc-bank-3/#e-acc-bank-326)–340).
5. Review the normalized flows and overlaps. Conflicts are submitted lines on the same account during the period. This list does not prevent insertion. Submission copies the date, amounts, description, reference and transaction type with the account’s currency and company. The payload omits mapped fees and party details. The closing figure is recorded even if zero, provided there is an end day ([E-ACC-BANK-322](/kb/rules/e-acc-bank-3/#e-acc-bank-322)–325, [E-ACC-BANK-334](/kb/rules/e-acc-bank-3/#e-acc-bank-334)).

### Identify and classify the movement

1. Preserve a complete party. Otherwise try account number or IBAN on party bank accounts and then employees. Optional fuzzy matching prioritizes customers on incoming amounts and suppliers otherwise. A single weak candidate can stop the search. Tied leaders above 80 stop without choosing a party ([E-ACC-BANK-163](/kb/rules/e-acc-bank-2/#e-acc-bank-163)–167).
2. Give a new rule the next company priority when absent. Evaluate eligible submitted Unreconciled lines by ascending priority. Check company, direction and inclusive nonzero bounds before testing description alternatives. One successful description suffices. Regex search times out after 0.1 seconds and a timeout counts as a miss ([E-ACC-BANK-174](/kb/rules/e-acc-bank-2/#e-acc-bank-174)–187).
3. Store the first matching rule or null and mark the line evaluated. This pass makes no voucher. Removing a rule attempts to clear its links and renumbers its company’s priorities, leaving evaluated flags in place. Use forced evaluation to reconsider processed open lines ([E-ACC-BANK-183](/kb/rules/e-acc-bank-2/#e-acc-bank-183)–191).

### Find and allocate a voucher

1. List submitted positive-remainder lines by date. The form offers payment and journal matching initially. It sends selected type filters, exact amount choice and date mode. Manual search checks read rights and actual reconciliation checks write rights ([E-ACC-BANK-193](/kb/rules/e-acc-bank-2/#e-acc-bank-193), [E-ACC-BANK-228](/kb/rules/e-acc-bank-2/#e-acc-bank-228)–237, [E-ACC-BANK-243](/kb/rules/e-acc-bank-3/#e-acc-bank-243)–250).
2. Query payments and journals in the selected date interval. Sales payments require a deposit, paid purchases a withdrawal. Invoice and opposite-line queries omit the date interval. Rank the raw results first, then reduce candidate amounts for prior allocations on the ledger without filtering again ([E-ACC-BANK-234](/kb/rules/e-acc-bank-2/#e-acc-bank-234)–242).
3. For existing vouchers stage zero allocations. For missing vouchers create a journal, payment or transfer, submit it and tag it as created. Full-page creation retains the pending transaction in browser memory across the first save and attempts matching on submission. The optional transfer mirror receives a matched link ([E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202)–222, [E-ACC-BANK-251](/kb/rules/e-acc-bank-3/#e-acc-bank-251)–252).
4. Reject duplicate references, obtain ledger movements and prior allocations and process zero allocations in order. Ignore the caller’s proposed amount. A positive allocation consumes the smaller of available voucher capacity and remaining statement amount. A partial allocation leaves clearance pending. Save the reconciled line after recalculating totals and status ([E-ACC-BANK-146](/kb/rules/e-acc-bank-2/#e-acc-bank-146)–156, [E-ACC-BANK-229](/kb/rules/e-acc-bank-2/#e-acc-bank-229)).

### Clear dates manually

1. Default the ledger from the user’s company and the interval to the current month. Fetch candidates from registered providers. Display debit less credit in the row currency or default currency and label zero as a credit ([E-ACC-BANK-117](/kb/rules/e-acc-bank-1/#e-acc-bank-117)–122, [E-ACC-BANK-130](/kb/rules/e-acc-bank-2/#e-acc-bank-130)).
2. On update refetch eligibility and skip unchanged rows before asking for voucher permissions. Check all requested changes before applying the batch. A changed clearance date cannot precede posting or the relevant cheque or reference date. Nonzero submitted allocations protect the voucher even when removing a date ([E-ACC-BANK-123](/kb/rules/e-acc-bank-2/#e-acc-bank-123)–127).
3. Write nonzero invoice payment rows for the ledger or the voucher’s own date. The batch tool comments and reloads. The separate clear-only API clears every nonzero sales payment regardless of ledger. Neither manual route allocates a statement amount ([E-ACC-BANK-128](/kb/rules/e-acc-bank-2/#e-acc-bank-128)–131, [E-ACC-BANK-200](/kb/rules/e-acc-bank-2/#e-acc-bank-200)–201).

### Guarantees and cheques

1. Receiving selects a Sales Order and Providing selects a Purchase Order. The form fills truthy party, project and amount values from the order and computes an inclusive end date. Submission adds checks for number, beneficiary and institution ([E-ACC-BANK-110](/kb/rules/e-acc-bank-1/#e-acc-bank-110)–116).
2. A System Manager can generate a saved cheque template’s Payment Entry format. An existing format must pass identity checks or legacy signature checks. Print the receipt side for Receive and the paid side otherwise. Legacy maintenance changes only recognized payee text and preserves ambiguous layouts for review ([E-ACC-BANK-342](/kb/rules/e-acc-bank-3/#e-acc-bank-342)–352).

## Calculations

| Figure | Method | Rules |
|---|---|---|
| Net movement | Deduct positive excluded fees from positive deposits, otherwise add to nonnegative withdrawals. Fold the fee into included fees and clear the excluded field. | [E-ACC-BANK-133](/kb/rules/e-acc-bank-2/#e-acc-bank-133)–135 |
| Statement remainder | Absolute withdrawal minus deposit difference, less the unrounded sum of allocations. Round the sum and remainder separately at their respective field precision. | [E-ACC-BANK-140](/kb/rules/e-acc-bank-2/#e-acc-bank-140)–141 |
| Voucher capacity | Sum absolute credit minus debit differences per uncancelled bank GL row in ledger currency. Subtract submitted allocations for that voucher and ledger, then round to remainder precision. A negative result blocks allocation. | [E-ACC-BANK-148](/kb/rules/e-acc-bank-2/#e-acc-bank-148)–154 |
| Clearance day | Use the later of the current statement day and latest prior transaction day for this voucher on this ledger. Other bank ledgers must already match their allocations exactly. | [E-ACC-BANK-149](/kb/rules/e-acc-bank-2/#e-acc-bank-149)–154 |
| Match rank | Start at one. Payment and sales rows add reference, amount and party matches. Journals add reference and amount. Purchases add supplier and amount. Opposite lines add reference, opposite flow, party and remaining balance. Each matching criterion adds one. | [E-ACC-BANK-235](/kb/rules/e-acc-bank-2/#e-acc-bank-235)–242 |
| Foreign payment | Preserve bank amount. Multiply by bank-to-company rate and divide by party-to-company rate. Round the party side at its field precision. The base paid less base received residual uses deduction precision. | [E-ACC-BANK-219](/kb/rules/e-acc-bank-2/#e-acc-bank-219)–221 |
| Foreign journal | Convert full flows to base, round counterpart figures in counterpart currency and derive a replacement rate from the base sum divided by the rounded sum when a rounded side is nonzero. | [E-ACC-BANK-204](/kb/rules/e-acc-bank-2/#e-acc-bank-204)–207 |
| Statement summary | Sum positive withdrawals as debits and positive deposits as credits independently. Choose the last balance at the latest date. A grid compares timestamps while a PDF compares normalized days. | [E-ACC-BANK-295](/kb/rules/e-acc-bank-3/#e-acc-bank-295), [E-ACC-BANK-299](/kb/rules/e-acc-bank-3/#e-acc-bank-299), [E-ACC-BANK-320](/kb/rules/e-acc-bank-3/#e-acc-bank-320) |
| Closing difference | User-provided closing amount less calculated cleared balance. The opening cutoff is the day before the interval. | [E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194)–197, [E-ACC-BANK-245](/kb/rules/e-acc-bank-3/#e-acc-bank-245)–246, [E-ACC-BANK-367](/kb/rules/e-acc-bank-4/#e-acc-bank-367) |

For statement direction, separate columns retain their signs. Otherwise choose a dominant format using one vote per row. An embedded marker overrides a signed-number winner even when sparse. In marker mode a marked value ignores its sign. Only a statement with debit markers alone treats an unmarked positive as a deposit. Negative unmarked values reverse the default. In direction-column modes blank or unrecognized indicators fall to withdrawal. See [E-ACC-BANK-307](/kb/rules/e-acc-bank-3/#e-acc-bank-307)–314 for token boundaries, tie order and sign rules.

## Ledger postings

A statement line, balance snapshot, guarantee, classification or clearance operation has no direct GL posting in these controllers. Creation endpoints prepare and submit accounting documents. The table gives the voucher instructions, with actual GL creation and cancellation delegated to the corresponding accounting controller.

| Submitted voucher | Debit | Credit | Amount basis | Undo and rule IDs |
|---|---|---|---|---|
| Journal for deposit | Bank | Second ledger | Full deposit, with base and account amounts | Created voucher cancellation, [E-ACC-BANK-204](/kb/rules/e-acc-bank-2/#e-acc-bank-204)–207 |
| Journal for withdrawal | Second ledger | Bank | Full withdrawal with the same conversion | Created voucher cancellation, [E-ACC-BANK-204](/kb/rules/e-acc-bank-2/#e-acc-bank-204)–207 |
| Bulk bank or card journal | Counter ledger for withdrawal, bank otherwise | Opposite ledger | Unallocated amount, no separate conversion here | Created voucher cancellation, [E-ACC-BANK-213](/kb/rules/e-acc-bank-2/#e-acc-bank-213)–216 |
| Supplied journal | Supplied debit accounts | Supplied credit accounts | Row values, with account amounts overridable | Created voucher cancellation, [E-ACC-BANK-215](/kb/rules/e-acc-bank-2/#e-acc-bank-215)–216 |
| Receive payment | Bank | Party ledger | Bank remainder or supplied received amount | Created voucher cancellation, [E-ACC-BANK-209](/kb/rules/e-acc-bank-2/#e-acc-bank-209), [E-ACC-BANK-217](/kb/rules/e-acc-bank-2/#e-acc-bank-217)–221 |
| Pay payment | Party ledger | Bank | Bank remainder or supplied paid amount | Created voucher cancellation, [E-ACC-BANK-209](/kb/rules/e-acc-bank-2/#e-acc-bank-209), [E-ACC-BANK-217](/kb/rules/e-acc-bank-2/#e-acc-bank-217)–221 |
| Internal transfer | Destination ledger | Source ledger | Same remainder on both sides and unit target rate | Primary link owns cancellation, [E-ACC-BANK-210](/kb/rules/e-acc-bank-2/#e-acc-bank-210)–212 |

Generated journals must pass the cheque checks in [E-ACC-BANK-373](/kb/rules/e-acc-bank-4/#e-acc-bank-373). Their first foreign row determines transaction currency in multi-currency mode ([E-ACC-BANK-379](/kb/rules/e-acc-bank-4/#e-acc-bank-379)). For payments the direction controls bank and party sides. An invoice return with a negative reference allocation can reverse the initial party side before sign normalization. The payment routine also handles taxes, deductions and the unallocated party amount ([E-ACC-BANK-374](/kb/rules/e-acc-bank-4/#e-acc-bank-374)–384). The matching query compares after-tax bank amounts, including only tax outside the principal ([E-ACC-BANK-377](/kb/rules/e-acc-bank-4/#e-acc-bank-377)).

The shared ledger processes cost center distribution, optional merging and sign normalization. Full cancellation reverses debit and credit across company, ledger and transaction currencies and requests payment-ledger cancellation. With immutable accounting, both sets of entries remain active and the reversal defaults to cancellation day. Otherwise both sets are marked cancelled. Frozen dates can block reversal. See [E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385)–387.

Existing vouchers survive unlinking. For vouchers created by reconciliation, use the cancellation-aware undo paths in [E-ACC-BANK-160](/kb/rules/e-acc-bank-2/#e-acc-bank-160)–162. The payment controller uses its exchange gain or loss deduction for a base difference and needs the company account and cost center to add a new row ([E-ACC-BANK-221](/kb/rules/e-acc-bank-2/#e-acc-bank-221)).

## Validations by document

| Document | Principal checks | Rule IDs |
|---|---|---|
| Bank and Bank Account | Unique master identifiers, company and leaf ownership, ledger exclusivity and active default | [E-ACC-BANK-002](/kb/rules/e-acc-bank-1/#e-acc-bank-002)–009, [E-ACC-BANK-095](/kb/rules/e-acc-bank-1/#e-acc-bank-095)–100 |
| Bank Account Balance | Account write permission for public changes, company account and one row per day | [E-ACC-BANK-106](/kb/rules/e-acc-bank-1/#e-acc-bank-106)–109 |
| Bank Guarantee | At least one party, submission identifiers and linked-company permission including stored links | [E-ACC-BANK-110](/kb/rules/e-acc-bank-1/#e-acc-bank-110)–113 |
| Bank Clearance | Both endpoints, readable ledger, eligible voucher, read and write, submitted, chronology and allocation protection. The accounting period hook explicitly exempts this type. | [E-ACC-BANK-118](/kb/rules/e-acc-bank-1/#e-acc-bank-118), [E-ACC-BANK-123](/kb/rules/e-acc-bank-2/#e-acc-bank-123)–127, [E-ACC-BANK-365](/kb/rules/e-acc-bank-4/#e-acc-bank-365) |
| Bank Transaction | Fee guards, currency equality where resolvable, unique voucher pair, positive remainder to add and positive bank movement for ordinary vouchers | [E-ACC-BANK-133](/kb/rules/e-acc-bank-2/#e-acc-bank-133)–139, [E-ACC-BANK-146](/kb/rules/e-acc-bank-2/#e-acc-bank-146)–153 |
| Bank Transaction Rule | Limits, account ownership, required party or split rows, blank final amounts, restricted numeric formula trial and compilable regex | [E-ACC-BANK-175](/kb/rules/e-acc-bank-2/#e-acc-bank-175)–182 |
| Bank Reconciliation Tool | Active date order, document rights, eligible types, party access, counter-account access, dimension names and required exchange rates | [E-ACC-BANK-200](/kb/rules/e-acc-bank-2/#e-acc-bank-200)–211, [E-ACC-BANK-228](/kb/rules/e-acc-bank-2/#e-acc-bank-228)–233 |
| Bank Statement Import | File or sheet eligibility, account column, scheduler and conversion preconditions | [E-ACC-BANK-254](/kb/rules/e-acc-bank-3/#e-acc-bank-254)–264 |
| Bank Statement Import Log | Transaction write, create and submit rights, enabled company account, supported input, PDF decryption, detected tables, completed-state guards | [E-ACC-BANK-288](/kb/rules/e-acc-bank-3/#e-acc-bank-288)–292, [E-ACC-BANK-322](/kb/rules/e-acc-bank-3/#e-acc-bank-322), [E-ACC-BANK-329](/kb/rules/e-acc-bank-3/#e-acc-bank-329)–340 |
| Cheque Print Template | Clean saved form, System Manager and proof that the named format belongs to this template | [E-ACC-BANK-342](/kb/rules/e-acc-bank-3/#e-acc-bank-342)–352 |
| Currency Exchange Settings | Provider key, sample request, traversable path and positive finite numeric result excluding booleans | [E-ACC-BANK-353](/kb/rules/e-acc-bank-3/#e-acc-bank-353)–358 |

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| `plaid_env` | Plaid Settings `plaid_env` selects the environment. | [E-ACC-BANK-093](/kb/rules/e-acc-bank-1/#e-acc-bank-093) |
| `currency_precision` | The integer `currency_precision` default controls display and falls back to 2 when falsy. | [E-ACC-BANK-117](/kb/rules/e-acc-bank-1/#e-acc-bank-117) |
| `rounding_method` | System Settings `rounding_method` defaults to legacy banker rounding when unset. | [E-ACC-BANK-141](/kb/rules/e-acc-bank-2/#e-acc-bank-141) |
| `enable_party_matching` | Accounts Settings `enable_party_matching` enables party assignment. | [E-ACC-BANK-142](/kb/rules/e-acc-bank-2/#e-acc-bank-142) |
| `enable_fuzzy_matching` | Accounts Settings `enable_fuzzy_matching` permits the second search. | [E-ACC-BANK-164](/kb/rules/e-acc-bank-2/#e-acc-bank-164) |
| `automatically_run_rules_on_unreconciled_transactions` | Accounts Settings `automatically_run_rules_on_unreconciled_transactions` controls the run. | [E-ACC-BANK-188](/kb/rules/e-acc-bank-2/#e-acc-bank-188) |
| `disabled` | Currency Exchange Settings `disabled` selects the missing-rate guidance. | [E-ACC-BANK-205](/kb/rules/e-acc-bank-2/#e-acc-bank-205) |
| `is_credit_card` | Bank Account `is_credit_card` selects the journal subtype. | [E-ACC-BANK-213](/kb/rules/e-acc-bank-2/#e-acc-bank-213) |
| `exchange_gain_loss_account`, `cost_center` | Company `exchange_gain_loss_account` and `cost_center` supply the new deduction. | [E-ACC-BANK-221](/kb/rules/e-acc-bank-2/#e-acc-bank-221) |
| `transfer_match_days` | Accounts Settings `transfer_match_days` defaults to 3 only when null. Zero requires the same day. | [E-ACC-BANK-222](/kb/rules/e-acc-bank-2/#e-acc-bank-222) |
| `custom_delimiters`, `delimiter_options`, `use_csv_sniffer` | The `custom_delimiters` switch gives supplied `delimiter_options` precedence over `use_csv_sniffer`. | [E-ACC-BANK-256](/kb/rules/e-acc-bank-3/#e-acc-bank-256) |
| `developer_mode` | The `developer_mode` configuration requests immediate execution. | [E-ACC-BANK-259](/kb/rules/e-acc-bank-3/#e-acc-bank-259) |
| `import_mt940_fromat` | The import flag `import_mt940_fromat` enables conversion. | [E-ACC-BANK-263](/kb/rules/e-acc-bank-3/#e-acc-bank-263) |
| `mute_emails` | The document’s `mute_emails` sets the runtime email flag. | [E-ACC-BANK-271](/kb/rules/e-acc-bank-3/#e-acc-bank-271) |
| `data_import_batch_size` | Site `data_import_batch_size` defaults to 1000 when falsy. | [E-ACC-BANK-272](/kb/rules/e-acc-bank-3/#e-acc-bank-272) |
| `submit_after_import` | The `submit_after_import` field controls submission. | [E-ACC-BANK-273](/kb/rules/e-acc-bank-3/#e-acc-bank-273) |
| `show_failed_logs` | The `show_failed_logs` switch suppresses successful entries. | [E-ACC-BANK-286](/kb/rules/e-acc-bank-3/#e-acc-bank-286) |
| `statement_password` | Bank Account `statement_password` supplies the PDF key. | [E-ACC-BANK-291](/kb/rules/e-acc-bank-3/#e-acc-bank-291) |
| `cheque_size`, `message_to_show` | Cheque Print Template `cheque_size` controls offset and `message_to_show` supplies marking text. | [E-ACC-BANK-343](/kb/rules/e-acc-bank-3/#e-acc-bank-343) |
| `access_key` | Currency Exchange Settings `access_key` supplies provider authorization. | [E-ACC-BANK-354](/kb/rules/e-acc-bank-3/#e-acc-bank-354) |
| `use_http` | The `use_http` argument selects unencrypted HTTP. | [E-ACC-BANK-356](/kb/rules/e-acc-bank-3/#e-acc-bank-356) |
| `currency_exchange_request_timeout` | Site `currency_exchange_request_timeout` uses 10 seconds when falsy. | [E-ACC-BANK-357](/kb/rules/e-acc-bank-3/#e-acc-bank-357) |
| `allow_stale`, `stale_days` | Accounts Settings `allow_stale` removes the lower date bound, otherwise `stale_days` determines it. | [E-ACC-BANK-361](/kb/rules/e-acc-bank-4/#e-acc-bank-361) |
| `disabled` | Currency Exchange Settings `disabled` stops further retrieval. | [E-ACC-BANK-361](/kb/rules/e-acc-bank-4/#e-acc-bank-361) |
| `allow_pegged_currencies_exchange_rates` | Accounts Settings `allow_pegged_currencies_exchange_rates` enables peg resolution. | [E-ACC-BANK-362](/kb/rules/e-acc-bank-4/#e-acc-bank-362) |
| `currency_exchange_request_timeout` | Site `currency_exchange_request_timeout` defaults to 10 seconds when falsy. | [E-ACC-BANK-363](/kb/rules/e-acc-bank-4/#e-acc-bank-363) |
| `allow_pegged_currencies_exchange_rates` | Accounts Settings `allow_pegged_currencies_exchange_rates` enables both adjustments. | [E-ACC-BANK-364](/kb/rules/e-acc-bank-4/#e-acc-bank-364) |
| `currency_precision`, `number_format` | A nonempty `currency_precision` default is taken as an integer, including zero. Otherwise precision follows `number_format` with a two-place fallback. | [E-ACC-BANK-367](/kb/rules/e-acc-bank-4/#e-acc-bank-367) |
| `merge_similar_account_heads`, `use_legacy_budget_controller` | Accounts Settings `merge_similar_account_heads` controls consolidation and `use_legacy_budget_controller` bypasses the new budget check. | [E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385) |
| `enable_immutable_ledger` | Accounts Settings `enable_immutable_ledger` changes cancellation flags and posting date. | [E-ACC-BANK-386](/kb/rules/e-acc-bank-4/#e-acc-bank-386) |
| `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Company `accounts_frozen_till_date` sets the inclusive limit and `role_allowed_for_frozen_entries` supplies the exception. | [E-ACC-BANK-387](/kb/rules/e-acc-bank-4/#e-acc-bank-387) |
| Bank Clearance inclusion controls | Include dated vouchers or add sales payment rows independently. | [E-ACC-BANK-119](/kb/rules/e-acc-bank-1/#e-acc-bank-119)–122 |
| Reference filtering | Select reference bounds and clear the inactive dates. | [E-ACC-BANK-233](/kb/rules/e-acc-bank-2/#e-acc-bank-233), [E-ACC-BANK-243](/kb/rules/e-acc-bank-3/#e-acc-bank-243) |
| Provider selection | Replace the preset endpoint, parameters and result path, retaining manual configuration for Custom. | [E-ACC-BANK-353](/kb/rules/e-acc-bank-3/#e-acc-bank-353)–356, [E-ACC-BANK-360](/kb/rules/e-acc-bank-3/#e-acc-bank-360) |
| Bank account default and disabled flags | Scope default selection and exclude disabled accounts from normal selection. | [E-ACC-BANK-098](/kb/rules/e-acc-bank-1/#e-acc-bank-098)–102 |

## Scheduled and background work

* The hourly maintenance hook calls `scheduler_run_rule_evaluation` only to evaluate when enabled. Manual POST enqueues a deduplicated job, with distinct identities for ordinary and forced runs. The log importer requests the ordinary job even when hourly evaluation is disabled ([E-ACC-BANK-188](/kb/rules/e-acc-bank-2/#e-acc-bank-188)–191, [E-ACC-BANK-325](/kb/rules/e-acc-bank-3/#e-acc-bank-325)).
* Template import uses a per-import job identifier, the default queue and a 6000-second timeout. Tests and developer mode request immediate work. Progress and refresh events update the form and list ([E-ACC-BANK-259](/kb/rules/e-acc-bank-3/#e-acc-bank-259), [E-ACC-BANK-270](/kb/rules/e-acc-bank-3/#e-acc-bank-270)–274, [E-ACC-BANK-282](/kb/rules/e-acc-bank-3/#e-acc-bank-282)).
* Automatic reconciliation runs inline through ten writable lines. Larger workloads use the long queue in groups of up to 1000. Dates restrict matching, while the initial statement list is account-wide. The worker requests payments, journals and sales payments, filters for write rights and counts complete and partial results per batch ([E-ACC-BANK-223](/kb/rules/e-acc-bank-2/#e-acc-bank-223)–227).
* The other incoming application hooks supply queries through `get_matching_queries` and manual clearance rows through `get_payment_entries_for_bank_clearance`. The `bank_reconciliation_doctypes` registry supplies four built-in types. Bank Transaction is added for matching. Linked-company hooks protect guarantees. Legacy cheque updates are registered as a patch ([E-ACC-BANK-113](/kb/rules/e-acc-bank-1/#e-acc-bank-113), [E-ACC-BANK-118](/kb/rules/e-acc-bank-1/#e-acc-bank-118), [E-ACC-BANK-159](/kb/rules/e-acc-bank-2/#e-acc-bank-159), [E-ACC-BANK-232](/kb/rules/e-acc-bank-2/#e-acc-bank-232), [E-ACC-BANK-236](/kb/rules/e-acc-bank-2/#e-acc-bank-236), [E-ACC-BANK-349](/kb/rules/e-acc-bank-3/#e-acc-bank-349)).

## Callable methods

Each entry is a whitelisted method. The module column is relative to `erpnext.accounts.doctype`. The rule records include the full trigger and related checks.

| Module | Method | Purpose | Rule IDs |
|---|---|---|---|
| `bank_account.bank_account` | `get_bank_account_details` | Read bank details. | [E-ACC-BANK-101](/kb/rules/e-acc-bank-1/#e-acc-bank-101) |
| `bank_account.bank_account` | `get_list` | List company accounts. | [E-ACC-BANK-102](/kb/rules/e-acc-bank-1/#e-acc-bank-102) |
| `bank_account.bank_account` | `get_closing_balance_as_per_statement` | Balance as of date. | [E-ACC-BANK-105](/kb/rules/e-acc-bank-1/#e-acc-bank-105) |
| `bank_account.bank_account` | `set_closing_balance_as_per_statement` | Authorize balance change. | [E-ACC-BANK-106](/kb/rules/e-acc-bank-1/#e-acc-bank-106) |
| `bank_clearance.bank_clearance` | `BankClearance.get_payment_entries` | Rebuild clearance rows. | [E-ACC-BANK-117](/kb/rules/e-acc-bank-1/#e-acc-bank-117) |
| `bank_clearance.bank_clearance` | `BankClearance.update_clearance_date` | Screen clearance changes. Write invoice clearances. Write ordinary clearances. | [E-ACC-BANK-123](/kb/rules/e-acc-bank-2/#e-acc-bank-123), [E-ACC-BANK-128](/kb/rules/e-acc-bank-2/#e-acc-bank-128), [E-ACC-BANK-129](/kb/rules/e-acc-bank-2/#e-acc-bank-129) |
| `bank_guarantee.bank_guarantee` | `get_voucher_details` | Order values for guarantees. | [E-ACC-BANK-112](/kb/rules/e-acc-bank-1/#e-acc-bank-112) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_bank_transactions` | List statement transactions. | [E-ACC-BANK-193](/kb/rules/e-acc-bank-2/#e-acc-bank-193), [E-ACC-BANK-223](/kb/rules/e-acc-bank-2/#e-acc-bank-223) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_account_balance` | Estimated cleared balance. Outstanding journals and payments. Outstanding invoice payments. Early clearance adjustment. | [E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194), [E-ACC-BANK-195](/kb/rules/e-acc-bank-2/#e-acc-bank-195), [E-ACC-BANK-196](/kb/rules/e-acc-bank-2/#e-acc-bank-196), [E-ACC-BANK-197](/kb/rules/e-acc-bank-2/#e-acc-bank-197), [E-ACC-BANK-367](/kb/rules/e-acc-bank-4/#e-acc-bank-367) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `update_bank_transaction` | Edit transaction reference. | [E-ACC-BANK-198](/kb/rules/e-acc-bank-2/#e-acc-bank-198) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_journal_entry_bts` | Journal counterpart. Journal currency basis. Require counter-currency rate. Rounded foreign journal counterpart. Journal creation and edit mode. | [E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-203](/kb/rules/e-acc-bank-2/#e-acc-bank-203), [E-ACC-BANK-204](/kb/rules/e-acc-bank-2/#e-acc-bank-204), [E-ACC-BANK-205](/kb/rules/e-acc-bank-2/#e-acc-bank-205), [E-ACC-BANK-206](/kb/rules/e-acc-bank-2/#e-acc-bank-206), [E-ACC-BANK-207](/kb/rules/e-acc-bank-2/#e-acc-bank-207), [E-ACC-BANK-373](/kb/rules/e-acc-bank-4/#e-acc-bank-373), [E-ACC-BANK-379](/kb/rules/e-acc-bank-4/#e-acc-bank-379) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_payment_entry_bts` | Resolve payment party ledger. Payment creation and edit mode. | [E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-208](/kb/rules/e-acc-bank-2/#e-acc-bank-208), [E-ACC-BANK-209](/kb/rules/e-acc-bank-2/#e-acc-bank-209), [E-ACC-BANK-368](/kb/rules/e-acc-bank-4/#e-acc-bank-368), [E-ACC-BANK-374](/kb/rules/e-acc-bank-4/#e-acc-bank-374), [E-ACC-BANK-375](/kb/rules/e-acc-bank-4/#e-acc-bank-375), [E-ACC-BANK-376](/kb/rules/e-acc-bank-4/#e-acc-bank-376), [E-ACC-BANK-378](/kb/rules/e-acc-bank-4/#e-acc-bank-378), [E-ACC-BANK-380](/kb/rules/e-acc-bank-4/#e-acc-bank-380), [E-ACC-BANK-381](/kb/rules/e-acc-bank-4/#e-acc-bank-381), [E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_older_unreconciled_transactions` | Older items. | [E-ACC-BANK-199](/kb/rules/e-acc-bank-2/#e-acc-bank-199) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `update_clearance_date` | Set one clearance date. | [E-ACC-BANK-200](/kb/rules/e-acc-bank-2/#e-acc-bank-200) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `clear_clearing_date` | Remove voucher clearance. | [E-ACC-BANK-201](/kb/rules/e-acc-bank-2/#e-acc-bank-201) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_internal_transfer` | Bulk internal transfers. | [E-ACC-BANK-210](/kb/rules/e-acc-bank-2/#e-acc-bank-210) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_internal_transfer` | Transfer authorization. Submit internal transfer. | [E-ACC-BANK-211](/kb/rules/e-acc-bank-2/#e-acc-bank-211), [E-ACC-BANK-212](/kb/rules/e-acc-bank-2/#e-acc-bank-212), [E-ACC-BANK-374](/kb/rules/e-acc-bank-4/#e-acc-bank-374), [E-ACC-BANK-375](/kb/rules/e-acc-bank-4/#e-acc-bank-375), [E-ACC-BANK-378](/kb/rules/e-acc-bank-4/#e-acc-bank-378), [E-ACC-BANK-380](/kb/rules/e-acc-bank-4/#e-acc-bank-380) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_bank_entry_and_reconcile` | Bulk journal defaults. Bulk journal sides. | [E-ACC-BANK-213](/kb/rules/e-acc-bank-2/#e-acc-bank-213), [E-ACC-BANK-214](/kb/rules/e-acc-bank-2/#e-acc-bank-214) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bank_entry_and_reconcile` | Compose user journal. Submit user journal. | [E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-215](/kb/rules/e-acc-bank-2/#e-acc-bank-215), [E-ACC-BANK-216](/kb/rules/e-acc-bank-2/#e-acc-bank-216), [E-ACC-BANK-373](/kb/rules/e-acc-bank-4/#e-acc-bank-373), [E-ACC-BANK-379](/kb/rules/e-acc-bank-4/#e-acc-bank-379), [E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_payment_entry_and_reconcile` | Bulk party payments. | [E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-217](/kb/rules/e-acc-bank-2/#e-acc-bank-217) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_payment_entry_and_reconcile` | Submit supplied payment. | [E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-218](/kb/rules/e-acc-bank-2/#e-acc-bank-218), [E-ACC-BANK-382](/kb/rules/e-acc-bank-4/#e-acc-bank-382), [E-ACC-BANK-384](/kb/rules/e-acc-bank-4/#e-acc-bank-384) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `search_for_transfer_transaction` | Unique transfer suggestion. | [E-ACC-BANK-222](/kb/rules/e-acc-bank-2/#e-acc-bank-222) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `auto_reconcile_vouchers` | Choose automatic workload. Dispatch automatic matches. | [E-ACC-BANK-223](/kb/rules/e-acc-bank-2/#e-acc-bank-223), [E-ACC-BANK-224](/kb/rules/e-acc-bank-2/#e-acc-bank-224) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `reconcile_vouchers` | Reconcile authorized vouchers. | [E-ACC-BANK-228](/kb/rules/e-acc-bank-2/#e-acc-bank-228) |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_linked_payments` | Visible candidate list. | [E-ACC-BANK-230](/kb/rules/e-acc-bank-2/#e-acc-bank-230) |
| `bank_statement_import.bank_statement_import` | `convert_mt940_to_csv` | Authorize and parse MT940. MT940 CSV output. | [E-ACC-BANK-263](/kb/rules/e-acc-bank-3/#e-acc-bank-263), [E-ACC-BANK-264](/kb/rules/e-acc-bank-3/#e-acc-bank-264) |
| `bank_statement_import.bank_statement_import` | `get_preview_from_template` | Import preview. | [E-ACC-BANK-256](/kb/rules/e-acc-bank-3/#e-acc-bank-256) |
| `bank_statement_import.bank_statement_import` | `form_start_import` | Start from form. | [E-ACC-BANK-257](/kb/rules/e-acc-bank-3/#e-acc-bank-257) |
| `bank_statement_import.bank_statement_import` | `download_errored_template` | Export failed rows. | [E-ACC-BANK-275](/kb/rules/e-acc-bank-3/#e-acc-bank-275) |
| `bank_statement_import.bank_statement_import` | `download_import_log` | Export import history. | [E-ACC-BANK-276](/kb/rules/e-acc-bank-3/#e-acc-bank-276) |
| `bank_statement_import.bank_statement_import` | `get_import_status` | Import counts. | [E-ACC-BANK-277](/kb/rules/e-acc-bank-3/#e-acc-bank-277) |
| `bank_statement_import.bank_statement_import` | `get_import_logs` | Import log rows. | [E-ACC-BANK-278](/kb/rules/e-acc-bank-3/#e-acc-bank-278) |
| `bank_statement_import.bank_statement_import` | `upload_bank_statement` | New import form. | [E-ACC-BANK-279](/kb/rules/e-acc-bank-3/#e-acc-bank-279) |
| `bank_statement_import_log.bank_statement_import_log` | `BankStatementImportLog.insert_transactions` | Guard final import. Insert statement transactions. Statement insertion progress. Finish statement import. | [E-ACC-BANK-322](/kb/rules/e-acc-bank-3/#e-acc-bank-322), [E-ACC-BANK-323](/kb/rules/e-acc-bank-3/#e-acc-bank-323), [E-ACC-BANK-324](/kb/rules/e-acc-bank-3/#e-acc-bank-324), [E-ACC-BANK-325](/kb/rules/e-acc-bank-3/#e-acc-bank-325) |
| `bank_statement_import_log.bank_statement_import_log` | `get_statement_details` | Statement details. | [E-ACC-BANK-333](/kb/rules/e-acc-bank-3/#e-acc-bank-333) |
| `bank_statement_import_log.bank_statement_import_log` | `update_pdf_tables` | Replace PDF tables. | [E-ACC-BANK-335](/kb/rules/e-acc-bank-3/#e-acc-bank-335) |
| `bank_statement_import_log.bank_statement_import_log` | `reextract_pdf_table` | Re-extract PDF selection. Remap after cropping. | [E-ACC-BANK-336](/kb/rules/e-acc-bank-3/#e-acc-bank-336), [E-ACC-BANK-337](/kb/rules/e-acc-bank-3/#e-acc-bank-337) |
| `bank_statement_import_log.bank_statement_import_log` | `set_pdf_table_header` | Change PDF header. | [E-ACC-BANK-338](/kb/rules/e-acc-bank-3/#e-acc-bank-338) |
| `bank_statement_import_log.bank_statement_import_log` | `update_column_mapping` | Edit grid mappings. | [E-ACC-BANK-339](/kb/rules/e-acc-bank-3/#e-acc-bank-339) |
| `bank_statement_import_log.bank_statement_import_log` | `set_header_index` | Edit grid header. | [E-ACC-BANK-340](/kb/rules/e-acc-bank-3/#e-acc-bank-340) |
| `bank_transaction.bank_transaction` | `BankTransaction.remove_payment_entries` | Remove all payments. | [E-ACC-BANK-158](/kb/rules/e-acc-bank-2/#e-acc-bank-158) |
| `bank_transaction.bank_transaction` | `get_doctypes_for_bank_reconciliation` | Registered voucher types. | [E-ACC-BANK-159](/kb/rules/e-acc-bank-2/#e-acc-bank-159) |
| `bank_transaction.bank_transaction` | `unreconcile_transaction` | Undo whole transaction. | [E-ACC-BANK-160](/kb/rules/e-acc-bank-2/#e-acc-bank-160), [E-ACC-BANK-386](/kb/rules/e-acc-bank-4/#e-acc-bank-386), [E-ACC-BANK-387](/kb/rules/e-acc-bank-4/#e-acc-bank-387) |
| `bank_transaction.bank_transaction` | `unreconcile_transaction_entry` | Undo one entry. | [E-ACC-BANK-161](/kb/rules/e-acc-bank-2/#e-acc-bank-161), [E-ACC-BANK-386](/kb/rules/e-acc-bank-4/#e-acc-bank-386) |
| `bank_transaction.bank_transaction_upload` | `upload_bank_statement` | Direct file preview. | [E-ACC-BANK-171](/kb/rules/e-acc-bank-2/#e-acc-bank-171) |
| `bank_transaction.bank_transaction_upload` | `create_bank_entries` | Direct row creation. | [E-ACC-BANK-173](/kb/rules/e-acc-bank-2/#e-acc-bank-173) |
| `bank_transaction_rule.bank_transaction_rule` | `run_rule_evaluation` | Queue rule evaluation. | [E-ACC-BANK-189](/kb/rules/e-acc-bank-2/#e-acc-bank-189) |
| `cheque_print_template.cheque_print_template` | `create_or_update_cheque_print_format` | Generate a cheque format. Physical cheque layout. Printed amount selection. Prove existing format ownership. Record generated identity. | [E-ACC-BANK-342](/kb/rules/e-acc-bank-3/#e-acc-bank-342), [E-ACC-BANK-343](/kb/rules/e-acc-bank-3/#e-acc-bank-343), [E-ACC-BANK-344](/kb/rules/e-acc-bank-3/#e-acc-bank-344), [E-ACC-BANK-345](/kb/rules/e-acc-bank-3/#e-acc-bank-345), [E-ACC-BANK-348](/kb/rules/e-acc-bank-3/#e-acc-bank-348) |
| `currency_exchange_settings.currency_exchange_settings` | `get_api_endpoint` | Provider endpoint registry. | [E-ACC-BANK-356](/kb/rules/e-acc-bank-3/#e-acc-bank-356) |

## India-specific behaviour

No package rule branches on India. USD to INR is the provider configuration probe. The sample statements and currency examples exercise generic parsing. The probe does not restrict runtime currency pairs ([E-ACC-BANK-357](/kb/rules/e-acc-bank-3/#e-acc-bank-357)–358, [E-ACC-BANK-361](/kb/rules/e-acc-bank-4/#e-acc-bank-361)–364).

## Reports

The package checklist defines no standalone report. Bank Clearance displays date, voucher, contra account, formatted signed direction, cheque and clearance details for the selected ledger, dates and inclusion flags ([E-ACC-BANK-117](/kb/rules/e-acc-bank-1/#e-acc-bank-117)–122). The reconciliation grid shows date, party type and party, description, deposit, withdrawal, remaining amount, reference and actions ([E-ACC-BANK-247](/kb/rules/e-acc-bank-3/#e-acc-bank-247)).

Matching falls back to the ledger company’s default currency when the ledger has no currency ([E-ACC-BANK-371](/kb/rules/e-acc-bank-4/#e-acc-bank-371)). The tool consumes the separate Bank Reconciliation Statement service. With company, ledger, cutoff and sales payments enabled, start from the book balance. Subtract outstanding debits and add outstanding credits for postings through cutoff that have not cleared by then. Add signed movements posted later but already cleared. The early adjustment covers journals, payments and paid purchases. Sales payments contribute only to outstanding rows in this provider. The cards compare the resulting amount to the entered statement close ([E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194)–197, [E-ACC-BANK-245](/kb/rules/e-acc-bank-3/#e-acc-bank-245)–246, [E-ACC-BANK-367](/kb/rules/e-acc-bank-4/#e-acc-bank-367)).

## Porting notes

* Preserve the distinction between direct database writes and document saves. The latter run controller hooks. The mirrored transaction removal flag prevents recursive processing. Allocation totals use partitioned queries across submitted parents and are read before mutation. Concurrent saves can compete for the same amount. The code does not show an allocation lock ([E-ACC-BANK-143](/kb/rules/e-acc-bank-2/#e-acc-bank-143)–156).
* Bank Transaction is exempt from the shared company validation for restricted masters. It can still inherit visibility restrictions through party links ([E-ACC-BANK-369](/kb/rules/e-acc-bank-4/#e-acc-bank-369)–370). List queries, cached lookups and unrestricted query-builder results have different access paths. In particular the manual candidate API filters for read, whereas worker matching filters for write. Bulk endpoints screen all identifiers before creating the first voucher ([E-ACC-BANK-202](/kb/rules/e-acc-bank-2/#e-acc-bank-202), [E-ACC-BANK-210](/kb/rules/e-acc-bank-2/#e-acc-bank-210)–218, [E-ACC-BANK-228](/kb/rules/e-acc-bank-2/#e-acc-bank-228)–232).
* Preserve the index conventions. Direct upload uses one-based column positions. Grid mapping and PDF table indices start at zero, PDF page numbers at one. A template attachment whose account header is first gets an extra appended account value. Attachment overwrites survive a database rollback ([E-ACC-BANK-172](/kb/rules/e-acc-bank-2/#e-acc-bank-172)–173, [E-ACC-BANK-267](/kb/rules/e-acc-bank-3/#e-acc-bank-267)–269, [E-ACC-BANK-330](/kb/rules/e-acc-bank-3/#e-acc-bank-330)–332).
* Parsing and rasterizing all detected pages, loading whole party-name sets and testing every rule against every eligible line can consume substantial memory or time. Maintain the regex timeout and per-page image reuse. An empty grid summary can acquire today’s date, whereas an empty PDF summary has null dates ([E-ACC-BANK-166](/kb/rules/e-acc-bank-2/#e-acc-bank-166)–167, [E-ACC-BANK-187](/kb/rules/e-acc-bank-2/#e-acc-bank-187)–191, [E-ACC-BANK-299](/kb/rules/e-acc-bank-3/#e-acc-bank-299), [E-ACC-BANK-316](/kb/rules/e-acc-bank-3/#e-acc-bank-316)–320).
* Provider lookup prefers stored rates and inverse rates, then allowed pegs and cache before external access. Only a system user may cause a provider fetch. Invalidate cached rates immediately and again after commit. Settings validation uses stricter type checks than runtime numeric conversion ([E-ACC-BANK-353](/kb/rules/e-acc-bank-3/#e-acc-bank-353)–364).
* Preserve observed differences between matching and posting. Ranking uses raw amounts before prior allocations. The full-flow journal and remainder-based payment can produce different amounts for a partially allocated line. Manual sales clearance is narrower than automatic propagation ([E-ACC-BANK-128](/kb/rules/e-acc-bank-2/#e-acc-bank-128), [E-ACC-BANK-155](/kb/rules/e-acc-bank-2/#e-acc-bank-155), [E-ACC-BANK-204](/kb/rules/e-acc-bank-2/#e-acc-bank-204)–209, [E-ACC-BANK-234](/kb/rules/e-acc-bank-2/#e-acc-bank-234)).

## Open questions

* How closely can a new scorer reproduce preprocessing and tie ordering of the external RapidFuzz dependency? ([E-ACC-BANK-167](/kb/rules/e-acc-bank-2/#e-acc-bank-167))
* Which additional adjustment hooks will be installed? ([E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194))
* How does the query builder handle absent endpoints in a between predicate? ([E-ACC-BANK-239](/kb/rules/e-acc-bank-2/#e-acc-bank-239))
* How does the external parser decode nonstandard transaction tags or encodings? ([E-ACC-BANK-263](/kb/rules/e-acc-bank-3/#e-acc-bank-263))
* Does the parent save restore any previously deleted mapping rows? ([E-ACC-BANK-266](/kb/rules/e-acc-bank-3/#e-acc-bank-266))
* Which additional providers or custom update policies are installed at the target site? ([E-ACC-BANK-273](/kb/rules/e-acc-bank-3/#e-acc-bank-273))
* Which regional, advance and payment ledger extensions apply to the submitted vouchers beyond the bank-side instructions? ([E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385))

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-bank-1/) | E-ACC-BANK-001 to E-ACC-BANK-120 |
| [Part 2](/kb/rules/e-acc-bank-2/) | E-ACC-BANK-121 to E-ACC-BANK-240 |
| [Part 3](/kb/rules/e-acc-bank-3/) | E-ACC-BANK-241 to E-ACC-BANK-360 |
| [Part 4](/kb/rules/e-acc-bank-4/) | E-ACC-BANK-361 to E-ACC-BANK-387 |
