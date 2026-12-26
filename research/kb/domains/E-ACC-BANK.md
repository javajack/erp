# Banking, statement import and bank reconciliation

## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. A Bank Transaction represents a statement line. An accounting voucher represents the corresponding event in the books. A payment child connects them and records how much of the line the voucher explains. Clearance dates answer a separate question about when money cleared the bank.

A newer banking web application is served for every path under `/banking`, and the older reconciliation tool form links to it (E-ACC-BANK-390). Keep three operations distinct. Classification suggests a rule. Reconciliation allocates money and can set a clearance date. Manual clearance changes a date without creating an allocation. For example, an allocated voucher can be protected from manual changes even while it has no clearance date. See E-ACC-BANK-127, E-ACC-BANK-152 and E-ACC-BANK-191.

## Entities

The rule ranges in the last column contain field definitions, required values, defaults, naming and role grants. A child row belongs to its parent. Only Bank Transaction and Bank Guarantee have independent submission stages.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Bank | Institution | Unique name and SWIFT, site, integration token | Accounts, guarantees and mapping rows | Renamable master with quick entry, E-ACC-BANK-001–003 |
| Bank Account | Company or counterparty account | Name, number, IBAN, branch, default, disabled, card and password flags | Bank, company ledger or dynamic party. Related-document lists cover payment requests and orders, guarantees, statement lines, payment and journal entries, and the parties that default to it | Renamable master, E-ACC-BANK-004–009, E-ACC-BANK-388 |
| Bank Account Balance | One statement closing figure | Day and amount | Company bank account | Unique daily record, E-ACC-BANK-010–012, E-ACC-BANK-109 |
| Bank Account Subtype | Finer account grouping | Unique subtype | Bank Account | Renamable master, E-ACC-BANK-013–015 |
| Bank Account Type | Account grouping | Unique type | Bank Account | Renamable master, E-ACC-BANK-016–018 |
| Bank Clearance | Manual date workspace | Ledger, dates, inclusion flags | Bank account and detail rows | Read-only singleton with actions, E-ACC-BANK-019–022. A grid template is registered for a table name the definition does not declare, E-ACC-BANK-389 |
| Bank Clearance Detail | One candidate for manual clearance | Amount text, posting, cheque and clearance dates | Dynamic voucher link | Child, E-ACC-BANK-023–025 |
| Bank Guarantee | Guarantee received or provided | Number, beneficiary, amount, validity, charges, margin | Orders, parties, bank, project and predecessor | Submittable with project editable after submission, E-ACC-BANK-026–032 |
| Bank Reconciliation Tool | Matching workspace | Company, account, statement and reference periods, balances | Statement lines and vouchers | Singleton, E-ACC-BANK-033–036 |
| Bank Statement Import | Template-driven import request | Attachment or sheet URL, options, warnings, status | Bank and company account, generic import logs | Creation-based name, E-ACC-BANK-037–042 |
| Bank Statement Import Log | Editable extraction and preview | File, formats, ranges, amounts, PDF tables | Bank account, column map and page images | Random name, Not Started to Completed, E-ACC-BANK-043–048 |
| Bank Statement Import Log Column Map | Grid column interpretation | Header, target, nonnegative index, variable | Import log | Child, E-ACC-BANK-049–050 |
| Bank Transaction | Statement movement | Day, currency, deposit, withdrawal, fees, reference, allocation and status | Account, party, rule, payment rows and predecessor | Series-named and submittable, E-ACC-BANK-051–057 |
| Bank Transaction Mapping | Institution’s template mapping | File field and target | Bank | Child, E-ACC-BANK-058–059 |
| Bank Transaction Payments | Allocation and its origin | Voucher type and name, amount, date, reconciliation type | Bank Transaction and dynamic target | Tracked child, E-ACC-BANK-060–061 |
| Bank Transaction Rule | Ordered classification | Company, priority, limits, direction, action | Description predicates, accounts and party | Named by rule name, E-ACC-BANK-062–066 |
| Bank Transaction Rule Accounts | Split classification line | Account, party, debit and credit expressions, remark | Transaction rule | Child, E-ACC-BANK-067–069 |
| Bank Transaction Rule Description Conditions | Text predicate | Comparison and value | Transaction rule | Child, E-ACC-BANK-070–071 |
| Cheque Print Template | Physical layout and generated format identity | Bank name, dimensions, message, format timestamp | Payment Entry print format | One attachment, protected identity, E-ACC-BANK-072–079 |
| Currency Exchange Settings | Provider configuration | Endpoint, service, protocol, access key and disabled flag | Parameter and result rows | Singleton, E-ACC-BANK-080–083 |
| Currency Exchange Settings Details | One request parameter | Key and value | Exchange settings | Tracked child, E-ACC-BANK-084–085 |
| Currency Exchange Settings Result | One step through response data | Key | Exchange settings | Tracked child, E-ACC-BANK-086–087 |

## Lifecycle and states

A bank account takes its display name and bank separated by a spaced hyphen. A company account must have its own same-company Bank leaf. Disabling it removes default status. Making it default clears prior defaults within the same party type, party, company ownership flag and company. The party’s preferred company account has priority over the company default. When permission checking is requested, a denied final choice yields no result. The default flag is reset on stored peers only when the saved account is disabled and still marked default (E-ACC-BANK-098). Deleting the account also deletes balances. Both bank masters remove links from shared contacts and addresses and delete solely linked ones (E-ACC-BANK-088–109).

A draft statement line becomes Pending even on copy or amendment. Validation absorbs excluded fees before deriving totals. Submission allocates rows, sets status and optionally looks up the party. A positive remainder means Unreconciled. Zero and negative remainders mean Reconciled. Settled is a schema choice without a transition in this controller. Discard and cancellation persist Cancelled. Cancellation also disconnects children and ignores GL Entry links. The rows and amounts stay on the cancelled record. Disconnecting clears a voucher clearance date even when another line still allocates that voucher (E-ACC-BANK-145, E-ACC-BANK-157). A save after submission does not repeat the draft validation, so fees and currency are not checked again (E-ACC-BANK-143). The reference and party edit action relies on ordinary write permission only and triggers this same processing (E-ACC-BANK-399). A submitted edit checks repeated references, recalculates, disconnects missing children by child name, allocates and refreshes status (E-ACC-BANK-132–145).

The allocation origin matters on undo. The form’s remove-all action only disconnects entries. The whole-transaction undo endpoint snapshots created vouchers, removes all links and then cancels those created vouchers. Single-entry undo cancels a created voucher directly or removes an existing matched link. Accounting cancellation in the common controller removes references from every noncancelled parent, and the person cancelling must be able to save each affected statement line (E-ACC-BANK-162). Neither unreconcile endpoint has an explicit entry check. Permissions come from the save and the voucher cancellations they perform, and a single-entry undo reports success even when nothing matched (E-ACC-BANK-420, E-ACC-BANK-421). A copied Payment Entry loses the old clearance date (E-ACC-BANK-372). Sales invoice clearance removal through an allocation affects all its payment children (E-ACC-BANK-155–162, E-ACC-BANK-169).

A template import starts Pending. Blocking warnings send it back to Pending. Generic processing writes In Progress and derives Success, Partial Success, Error or Pending from attempted payloads and recorded outcomes. The independent statement log ends at Completed only after the insertion loop, optional balance write and rule evaluation request. Every save of a log, including the completing one, rechecks the user’s rights and the bank account (E-ACC-BANK-288, E-ACC-BANK-289). A second insertion returns silently, while edit endpoints reject completed logs (E-ACC-BANK-270–274, E-ACC-BANK-322–340).

## Main flows

### Bring in a statement

1. Choose the entry path. The direct upload API separates a CSV or XLSX header, maps bank-specific headers to one-based positions and submits rows individually with success and error counts. Preview creates nothing. Row dates are tried in the configured format and then other known formats. A row that inserts but fails to submit counts as an error and its draft is not removed (E-ACC-BANK-171–173, E-ACC-BANK-422, E-ACC-BANK-423).
2. For the template workflow save a company and bank account (the reconciliation tool can open a prefilled draft), then choose a file or sheet (E-ACC-BANK-413). Saving checks only a non-text attachment or its sheet URL (E-ACC-BANK-254). Preview overrides are not saved and a sheet URL wins over a file (E-ACC-BANK-404). Source changes reset the map from Bank. A text attachment goes through MT940 recognition, statement number repair and reference recovery before a private CSV replaces the attachment. A 16-character customer reference can consume overflow. The placeholder NONREF allows fallback to bank and statement references. The conversion checks content markers before the enabling switch and can read any accessible file the caller names (E-ACC-BANK-253–264, E-ACC-BANK-407).
3. Review and remap the preview. Require Bank Account in serialized column metadata, check access and submit the job. The worker updates the institution’s mapping and rewrites attached data before generic import. Download failed rows to correct individual records. Each successful payload commits independently. The account column is matched only by the exact header `Bank Account`. The form does not change its save state on the start reply (E-ACC-BANK-265–286, E-ACC-BANK-405, E-ACC-BANK-410). A retry normally processes every row again, including earlier successes (E-ACC-BANK-272).
4. For the banking importer create a statement log. The log reads the first file record matching the URL without a read check on the file (E-ACC-BANK-408). A typed PDF password is first saved on the Bank Account (E-ACC-BANK-291). A grid uses the earliest best-scoring header and the first unclaimed matching role for each label. PDFs keep tables separate. A header score below two triggers content guesses. Only tables with accepted transactions and a mapped description start selected. A user can include one without descriptions, change the header, reassign columns or redraw the extraction rectangle. Each edit saves the log and so needs write permission. A header removed from a PDF table or a grid keeps the earlier mapping (E-ACC-BANK-287–306, E-ACC-BANK-315–321, E-ACC-BANK-326–340, E-ACC-BANK-414–418).
5. Review the normalized flows and overlaps. Conflicts are submitted lines on the same account during the period. This list does not prevent insertion. Submission copies the date, amounts, description, reference and transaction type with the account’s currency and company. The payload omits mapped fees and party details. The closing figure is recorded provided there is an end day. A grid statement with no readable balance records zero, replacing any figure already stored for that day. There is no duplicate check, so the same statement in a second log creates the lines again. The banking screen runs this step on its own copy of the log (E-ACC-BANK-107, E-ACC-BANK-322–325, E-ACC-BANK-334, E-ACC-BANK-409).

### Identify and classify the movement

1. Preserve a complete party. Otherwise try account number or IBAN on party bank accounts and then employees. Optional fuzzy matching prioritizes customers on incoming amounts and suppliers otherwise. A single weak candidate can stop the search. Tied leaders above 80 stop without choosing a party (E-ACC-BANK-163–167).
2. Give a new rule the next company priority when absent. Evaluate eligible submitted Unreconciled lines by ascending priority. Check company, direction and inclusive nonzero bounds before testing description alternatives. One successful description suffices. Regex search times out after 0.1 seconds and a timeout counts as a miss (E-ACC-BANK-174–187).
3. Store the first matching rule or null and mark the line evaluated. This pass makes no voucher. Removing a rule attempts to clear its links and renumbers its company’s priorities, leaving evaluated flags in place. Use forced evaluation to reconsider processed open lines. With no rules at all nothing changes. The banking screen can request a run and can reorder priorities by dragging (E-ACC-BANK-183–191, E-ACC-BANK-424, E-ACC-BANK-425).

### Find and allocate a voucher

1. List submitted positive-remainder lines by date. The form offers payment and journal matching initially. It sends selected type filters, exact amount choice and date mode. Manual search checks read rights and actual reconciliation checks write rights. Both user interfaces call the search. The permission filter is applied after ranking (E-ACC-BANK-193, E-ACC-BANK-228–237, E-ACC-BANK-243–250, E-ACC-BANK-397, E-ACC-BANK-402).
2. Query payments and journals in the selected date interval. Sales payments require a deposit, paid purchases a withdrawal. Invoice and opposite-line queries omit the date interval. Rank the raw results first, then reduce candidate amounts for prior allocations on the ledger without filtering again (E-ACC-BANK-234–242).
3. For existing vouchers stage zero allocations. For missing vouchers create a journal, payment or transfer, submit it and tag it as created. Full-page creation retains the pending transaction in browser memory across the first save and attempts matching on submission. The optional transfer mirror receives a matched link. The suggested mirror line is offered only when exactly one visible candidate exists, without comparing currency (E-ACC-BANK-202–222, E-ACC-BANK-251–252, E-ACC-BANK-403). The server ignores the amount the dialog submits (E-ACC-BANK-250).
4. Reject duplicate references, obtain ledger movements and prior allocations and process zero allocations in order. Ignore the caller’s proposed amount. A positive allocation consumes the smaller of available voucher capacity and remaining statement amount. A partial allocation leaves clearance pending. Save the reconciled line after recalculating totals and status (E-ACC-BANK-146–156, E-ACC-BANK-229).

### Clear dates manually

1. Default the ledger from the user’s company and the interval to the current month. Fetch candidates from registered providers. Display debit less credit in the row currency or default currency and label zero as a credit. Fetching writes nothing. The ERPNext provider ignores the chosen bank account and company. Lending adds its own rows (E-ACC-BANK-117–122, E-ACC-BANK-130, E-ACC-BANK-394).
2. On update refetch eligibility and skip unchanged rows before asking for voucher permissions. Check all requested changes before applying the batch. A changed clearance date cannot precede posting or the relevant cheque or reference date. Nonzero submitted allocations protect the voucher even when removing a date. An invoice with several payments on the ledger shares one key, so the last changed row decides the stored date (E-ACC-BANK-123–127, E-ACC-BANK-395).
3. Write nonzero invoice payment rows for the ledger or the voucher’s own date. The batch tool comments and reloads. The separate clear-only API clears every nonzero sales payment regardless of ledger. Neither manual route allocates a statement amount. The two tool setters leave no comment (E-ACC-BANK-128–131, E-ACC-BANK-200–201, E-ACC-BANK-401).

### Guarantees and cheques

1. Receiving selects a Sales Order and Providing selects a Purchase Order. The form fills truthy party, project and amount values from the order and computes an inclusive end date. Submission adds checks for number, beneficiary and institution. The order lookup ignores order status and company and converts no currency, and the server does not recompute the end date (E-ACC-BANK-110–116, E-ACC-BANK-396).
2. A System Manager can generate a saved cheque template’s Payment Entry format. An existing format must pass identity checks or legacy signature checks. Print the receipt side for Receive and the paid side otherwise. Legacy maintenance changes only recognized payee text and preserves ambiguous layouts for review (E-ACC-BANK-342–352).

## Calculations

| Figure | Method | Rules |
|---|---|---|
| Net movement | Deduct positive excluded fees from positive deposits, otherwise add to nonnegative withdrawals. Fold the fee into included fees and clear the excluded field. | E-ACC-BANK-133–135 |
| Guarantee end date | Start date plus validity, counting the start as day one, so zero validity ends the day before the start. | E-ACC-BANK-116 |
| Statement remainder | Absolute withdrawal minus deposit difference, less the unrounded sum of allocations. Round the sum and remainder separately at their respective field precision. | E-ACC-BANK-140–141 |
| Voucher capacity | Sum absolute credit minus debit differences per uncancelled bank GL row in ledger currency. Subtract submitted allocations for that voucher and ledger, then round to remainder precision. A negative result blocks allocation. A row that already carries a nonzero amount is accepted without any ledger check. | E-ACC-BANK-147–154 |
| Clearance day | Use the later of the current statement day and latest prior transaction day for this voucher on this ledger. Other bank ledgers must already match their allocations exactly. | E-ACC-BANK-149–154 |
| Match rank | Start at one. Payment and sales rows add reference, amount and party matches. Journals add reference and amount. Purchases add supplier and amount. Opposite lines add reference, opposite flow, party and remaining balance. Each matching criterion adds one. Exact matching compares the amount before prior allocations are subtracted. | E-ACC-BANK-234–242 |
| Foreign payment | Preserve bank amount. Multiply by bank-to-company rate and divide by party-to-company rate. Round the party side at its field precision. The base paid less base received residual uses deduction precision. | E-ACC-BANK-219–221 |
| Foreign journal | Convert full flows to base, round counterpart figures in counterpart currency and derive a replacement rate from the base sum divided by the rounded sum when a rounded side is nonzero. The flow conversion itself is not rounded and its rate is not checked for zero. | E-ACC-BANK-204–207 |
| Statement summary | Sum positive withdrawals as debits and positive deposits as credits independently. Choose the last balance at the latest date. A grid compares timestamps while a PDF compares normalized days. Negative separate-column values are excluded from totals, and no totals are rounded. | E-ACC-BANK-295, E-ACC-BANK-299, E-ACC-BANK-320 |
| Closing difference | User-provided closing amount less calculated cleared balance. The opening cutoff is the day before the interval. | E-ACC-BANK-194–197, E-ACC-BANK-245–246, E-ACC-BANK-367 |

For statement direction, separate columns retain their signs. Otherwise choose a dominant format using one vote per row. An embedded marker overrides a signed-number winner even when sparse. In marker mode a marked value ignores its sign. Only a statement with debit markers alone treats an unmarked positive as a deposit. Negative unmarked values reverse the default. In direction-column modes blank or unrecognized indicators fall to withdrawal. See E-ACC-BANK-307–314 for token boundaries, tie order and sign rules.

Parsing hazards to reproduce or fix deliberately. A currency prefix ending in a period can change the value. Parentheses do not make a number negative. A `Dr` marker on a balance does not change its sign. One date format applies per statement, or per PDF table, and a date that does not match it stops the whole run. Without a header keyword a grid takes the first row as its header. Headerless PDF guessing never assigns withdrawal, deposit or balance columns, and a second slash-formatted date column can prevent any amount column from being chosen (E-ACC-BANK-293, E-ACC-BANK-299, E-ACC-BANK-302–304, E-ACC-BANK-307, E-ACC-BANK-314).

## Ledger postings

A statement line, balance snapshot, guarantee, classification or clearance operation has no direct GL posting in these controllers. Creation endpoints prepare and submit accounting documents. The table gives the voucher instructions, with actual GL creation and cancellation delegated to the corresponding accounting controller.

| Submitted voucher | Debit | Credit | Amount basis | Undo and rule IDs |
|---|---|---|---|---|
| Journal for deposit | Bank | Second ledger | Full deposit, with base and account amounts | Created voucher cancellation, E-ACC-BANK-204–207 |
| Journal for withdrawal | Second ledger | Bank | Full withdrawal with the same conversion | Created voucher cancellation, E-ACC-BANK-204–207 |
| Bulk bank or card journal | Counter ledger for withdrawal, bank otherwise | Opposite ledger | Unallocated amount, no conversion. Foreign-currency and party ledgers are refused | Created voucher cancellation, E-ACC-BANK-213–216 |
| Supplied journal | Supplied debit accounts | Supplied credit accounts | Row values, with account amounts overridable | Created voucher cancellation, E-ACC-BANK-215–216 |
| Receive payment | Bank | Party ledger | Bank remainder or supplied received amount | Created voucher cancellation, E-ACC-BANK-209, E-ACC-BANK-217–221 |
| Pay payment | Party ledger | Bank | Bank remainder or supplied paid amount | Created voucher cancellation, E-ACC-BANK-209, E-ACC-BANK-217–221 |
| Internal transfer | Destination ledger | Source ledger | Same remainder on both sides and unit target rate | Primary link owns cancellation, E-ACC-BANK-210–212 |

Generated journals must pass the cheque checks in E-ACC-BANK-373. Their first foreign row determines transaction currency in multi-currency mode (E-ACC-BANK-379). For payments the direction controls bank and party sides. An invoice return with a negative reference allocation can reverse the initial party side before sign normalization. The payment routine also handles taxes, deductions and the unallocated party amount (E-ACC-BANK-374–384). The matching query compares after-tax bank amounts, including only tax outside the principal (E-ACC-BANK-377).

The shared ledger processes cost center distribution, optional merging and sign normalization. Full cancellation reverses debit and credit across company, ledger and transaction currencies and requests payment-ledger cancellation. With immutable accounting, both sets of entries remain active and the reversal defaults to cancellation day. Otherwise both sets are marked cancelled. Frozen dates can block reversal. See E-ACC-BANK-385–387.

Existing vouchers survive unlinking. For vouchers created by reconciliation, use the cancellation-aware undo paths in E-ACC-BANK-160–162. The payment controller uses its exchange gain or loss deduction for a base difference and needs the company account and cost center to add a new row (E-ACC-BANK-221).

## Validations by document

| Document | Principal checks | Rule IDs |
|---|---|---|
| Bank and Bank Account | Unique master identifiers, company and leaf ownership, ledger exclusivity and active default | E-ACC-BANK-002–009, E-ACC-BANK-095–100 |
| Bank Account Balance | Account write permission for public changes, company account and one row per day | E-ACC-BANK-106–109 |
| Bank Guarantee | At least one party, submission identifiers and linked-company permission including stored links | E-ACC-BANK-110–113 |
| Bank Clearance | Both endpoints, readable ledger, eligible voucher, read and write, submitted, chronology and allocation protection. The tool applies the permission and submission checks even to an unchanged date. The accounting period hook explicitly exempts this type. | E-ACC-BANK-118, E-ACC-BANK-123–127, E-ACC-BANK-365 |
| Bank Transaction | Fee guards, currency equality where resolvable, unique voucher pair, positive remainder to add and positive bank movement for ordinary vouchers | E-ACC-BANK-133–139, E-ACC-BANK-146–153 |
| Bank Transaction Rule | Limits, account ownership, required party or split rows, blank final amounts, restricted numeric formula trial and compilable regex. The account company check follows `bank_entry_type`, not the classification, so a transfer rule without an account is refused | E-ACC-BANK-175–182 |
| Bank Reconciliation Tool | Active date order, document rights, eligible types, party access, counter-account access, dimension names and required exchange rates | E-ACC-BANK-200–211, E-ACC-BANK-228–233 |
| Bank Statement Import | File or sheet eligibility, account column, scheduler and conversion preconditions. Replacing the bank mapping needs write and row-delete rights on Bank | E-ACC-BANK-254–266 |
| Bank Statement Import Log | Transaction write, create and submit rights, enabled company account, supported input, PDF decryption, detected tables, completed-state guards | E-ACC-BANK-288–292, E-ACC-BANK-322, E-ACC-BANK-329–340, E-ACC-BANK-414–418 |
| Cheque Print Template | Clean saved form, System Manager and proof that the named format belongs to this template | E-ACC-BANK-342–352 |
| Currency Exchange Settings | Provider key, sample request, traversable path and positive finite numeric result excluding booleans. A stored provider outside the field options is refused. Status and JSON failures are not turned into readable refusals | E-ACC-BANK-353–358, E-ACC-BANK-426–429 |

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| `plaid_env` | Plaid Settings `plaid_env` selects the environment. | E-ACC-BANK-093 |
| `currency_precision` | The integer `currency_precision` default controls display and falls back to 2 when falsy. | E-ACC-BANK-117 |
| `rounding_method` | System Settings `rounding_method` defaults to legacy banker rounding when unset. | E-ACC-BANK-141 |
| `enable_party_matching` | Accounts Settings `enable_party_matching` enables party assignment. Default off. | E-ACC-BANK-142 |
| `enable_fuzzy_matching` | Accounts Settings `enable_fuzzy_matching` permits the second search. Default off, and shown only when party matching is on. | E-ACC-BANK-164 |
| `automatically_run_rules_on_unreconciled_transactions` | Accounts Settings `automatically_run_rules_on_unreconciled_transactions` controls the run. Default on. | E-ACC-BANK-188 |
| `disabled` | Currency Exchange Settings `disabled` selects the missing-rate guidance. | E-ACC-BANK-205 |
| `is_credit_card` | Bank Account `is_credit_card` selects the journal subtype. | E-ACC-BANK-213 |
| `exchange_gain_loss_account`, `cost_center` | Company `exchange_gain_loss_account` and `cost_center` supply the new deduction. | E-ACC-BANK-221 |
| `transfer_match_days` | Accounts Settings `transfer_match_days` defaults to 3 only when null. Zero requires the same day. | E-ACC-BANK-222 |
| `custom_delimiters`, `delimiter_options`, `use_csv_sniffer` | The `custom_delimiters` switch gives supplied `delimiter_options` precedence over `use_csv_sniffer`. | E-ACC-BANK-256 |
| `developer_mode` | The `developer_mode` configuration requests immediate execution. | E-ACC-BANK-259 |
| `import_mt940_fromat` | The import flag `import_mt940_fromat` enables conversion. | E-ACC-BANK-263 |
| `mute_emails` | The document’s `mute_emails` sets the runtime email flag. | E-ACC-BANK-271 |
| `data_import_batch_size` | Site `data_import_batch_size` defaults to 1000 when falsy. | E-ACC-BANK-272 |
| `submit_after_import` | The `submit_after_import` field controls submission. | E-ACC-BANK-273 |
| `show_failed_logs` | The `show_failed_logs` switch suppresses successful entries. | E-ACC-BANK-286 |
| `statement_password` | Bank Account `statement_password` supplies the PDF key. | E-ACC-BANK-291 |
| `cheque_size`, `message_to_show` | Cheque Print Template `cheque_size` controls offset and `message_to_show` supplies marking text. | E-ACC-BANK-343 |
| `access_key` | Currency Exchange Settings `access_key` supplies provider authorization. | E-ACC-BANK-354 |
| `use_http` | The `use_http` argument selects unencrypted HTTP. | E-ACC-BANK-356 |
| `currency_exchange_request_timeout` | Site `currency_exchange_request_timeout` uses 10 seconds when falsy. | E-ACC-BANK-357 |
| `allow_stale`, `stale_days` | Accounts Settings `allow_stale` removes the lower date bound, otherwise `stale_days` determines it. | E-ACC-BANK-361 |
| `disabled` | Currency Exchange Settings `disabled` stops further retrieval. | E-ACC-BANK-361 |
| `allow_pegged_currencies_exchange_rates` | Accounts Settings `allow_pegged_currencies_exchange_rates` enables peg resolution. | E-ACC-BANK-362 |
| `currency_exchange_request_timeout` | Site `currency_exchange_request_timeout` defaults to 10 seconds when falsy. | E-ACC-BANK-363 |
| `allow_pegged_currencies_exchange_rates` | Accounts Settings `allow_pegged_currencies_exchange_rates` enables both adjustments. | E-ACC-BANK-364 |
| `currency_precision`, `number_format` | A nonempty `currency_precision` default is taken as an integer, including zero. Otherwise precision follows `number_format` with a two-place fallback. | E-ACC-BANK-367 |
| `merge_similar_account_heads`, `use_legacy_budget_controller` | Accounts Settings `merge_similar_account_heads` controls consolidation and `use_legacy_budget_controller` bypasses the new budget check. | E-ACC-BANK-385 |
| `enable_immutable_ledger` | Accounts Settings `enable_immutable_ledger` changes cancellation flags and posting date. | E-ACC-BANK-386 |
| `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Company `accounts_frozen_till_date` sets the inclusive limit and `role_allowed_for_frozen_entries` supplies the exception. | E-ACC-BANK-387 |
| Bank Clearance inclusion controls | Include dated vouchers or add sales payment rows independently. | E-ACC-BANK-119–122 |
| `bank_reconciliation_doctypes` hook | Lists the voucher types that can be matched and cleared. Unlisted types get no clearance date. | E-ACC-BANK-159, E-ACC-BANK-419 |
| `use_http`, `service_provider` | The version two Frankfurter preset sends only the date. Manual providers are left untouched. | E-ACC-BANK-426, E-ACC-BANK-427 |
| Reference filtering | Select reference bounds and clear the inactive dates. | E-ACC-BANK-233, E-ACC-BANK-243 |
| Provider selection | Replace the preset endpoint, parameters and result path, retaining manual configuration for Custom. | E-ACC-BANK-353–356, E-ACC-BANK-360 |
| Bank account default and disabled flags | Scope default selection and exclude disabled accounts from normal selection. | E-ACC-BANK-098–102 |

## Scheduled and background work

* The hourly maintenance hook calls `scheduler_run_rule_evaluation` only to evaluate when enabled. Manual POST enqueues a deduplicated job, with distinct identities for ordinary and forced runs. The log importer and the banking rule list request it even when hourly evaluation is disabled (E-ACC-BANK-188–191, E-ACC-BANK-325, E-ACC-BANK-424).
* Template import uses a per-import job identifier, the default queue and a 6000-second timeout. Tests and developer mode request immediate work. Progress and refresh events update the form and list (E-ACC-BANK-259, E-ACC-BANK-270–274, E-ACC-BANK-282).
* Automatic reconciliation runs inline through ten writable lines. Larger workloads use the long queue in groups of up to 1000. Dates restrict matching, while the initial statement list is account-wide. The worker requests payments, journals and sales payments, filters for write rights and counts complete and partial results per batch (E-ACC-BANK-223–227).
* The other incoming application hooks supply queries through `get_matching_queries` and manual clearance rows through `get_payment_entries_for_bank_clearance`. The `bank_reconciliation_doctypes` registry supplies four built-in types. Bank Transaction is added for matching. Linked-company hooks protect guarantees. Data patches also rewrite the Frankfurter preset without a live check (E-ACC-BANK-427). Legacy cheque updates are registered as a patch (E-ACC-BANK-113, E-ACC-BANK-118, E-ACC-BANK-159, E-ACC-BANK-232, E-ACC-BANK-236, E-ACC-BANK-349).

## Callable methods

Each entry is a whitelisted method. The module column is relative to `erpnext.accounts.doctype`. The rule records include the full trigger and related checks.

| Module | Method | Purpose | Rule IDs |
|---|---|---|---|
| `bank_account.bank_account` | `get_bank_account_details` | Read bank details. | E-ACC-BANK-101, E-ACC-BANK-391 |
| `bank_account.bank_account` | `get_list` | List company accounts. | E-ACC-BANK-102, E-ACC-BANK-392 |
| `bank_account.bank_account` | `get_closing_balance_as_per_statement` | Balance as of date. Visible records only. | E-ACC-BANK-105, E-ACC-BANK-393 |
| `bank_account.bank_account` | `set_closing_balance_as_per_statement` | Authorize balance change. | E-ACC-BANK-106 |
| `bank_clearance.bank_clearance` | `BankClearance.get_payment_entries` | Rebuild clearance rows. | E-ACC-BANK-117, E-ACC-BANK-394 |
| `bank_clearance.bank_clearance` | `BankClearance.update_clearance_date` | Screen clearance changes. Write invoice clearances. Write ordinary clearances. | E-ACC-BANK-123, E-ACC-BANK-128, E-ACC-BANK-129, E-ACC-BANK-395 |
| `bank_guarantee.bank_guarantee` | `get_voucher_details` | Order values for guarantees. | E-ACC-BANK-112, E-ACC-BANK-396 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_bank_transactions` | List statement transactions. | E-ACC-BANK-193, E-ACC-BANK-223, E-ACC-BANK-397 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_account_balance` | Estimated cleared balance. Outstanding journals and payments. Outstanding invoice payments. Early clearance adjustment. | E-ACC-BANK-194, E-ACC-BANK-195, E-ACC-BANK-196, E-ACC-BANK-197, E-ACC-BANK-367, E-ACC-BANK-398 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `update_bank_transaction` | Edit transaction reference. | E-ACC-BANK-198, E-ACC-BANK-399 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_journal_entry_bts` | Journal counterpart. Journal currency basis. Require counter-currency rate. Rounded foreign journal counterpart. Journal creation and edit mode. | E-ACC-BANK-202, E-ACC-BANK-203, E-ACC-BANK-204, E-ACC-BANK-205, E-ACC-BANK-206, E-ACC-BANK-207, E-ACC-BANK-373, E-ACC-BANK-379 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_payment_entry_bts` | Resolve payment party ledger. Payment creation and edit mode. | E-ACC-BANK-202, E-ACC-BANK-208, E-ACC-BANK-209, E-ACC-BANK-368, E-ACC-BANK-374, E-ACC-BANK-375, E-ACC-BANK-376, E-ACC-BANK-378, E-ACC-BANK-380, E-ACC-BANK-381, E-ACC-BANK-385 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_older_unreconciled_transactions` | Older items. | E-ACC-BANK-199, E-ACC-BANK-400 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `update_clearance_date` | Set one clearance date. | E-ACC-BANK-200, E-ACC-BANK-401 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `clear_clearing_date` | Remove voucher clearance. | E-ACC-BANK-201, E-ACC-BANK-401 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_internal_transfer` | Bulk internal transfers. | E-ACC-BANK-210 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_internal_transfer` | Transfer authorization. Submit internal transfer. | E-ACC-BANK-211, E-ACC-BANK-212, E-ACC-BANK-374, E-ACC-BANK-375, E-ACC-BANK-378, E-ACC-BANK-380 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_bank_entry_and_reconcile` | Bulk journal defaults. Bulk journal sides. | E-ACC-BANK-213, E-ACC-BANK-214 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bank_entry_and_reconcile` | Compose user journal. Submit user journal. | E-ACC-BANK-202, E-ACC-BANK-215, E-ACC-BANK-216, E-ACC-BANK-373, E-ACC-BANK-379, E-ACC-BANK-385 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_bulk_payment_entry_and_reconcile` | Bulk party payments. | E-ACC-BANK-202, E-ACC-BANK-217 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `create_payment_entry_and_reconcile` | Submit supplied payment. | E-ACC-BANK-202, E-ACC-BANK-218, E-ACC-BANK-382, E-ACC-BANK-384 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `search_for_transfer_transaction` | Unique transfer suggestion. | E-ACC-BANK-222, E-ACC-BANK-403 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `auto_reconcile_vouchers` | Choose automatic workload. Dispatch automatic matches. | E-ACC-BANK-223, E-ACC-BANK-224 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `reconcile_vouchers` | Reconcile authorized vouchers. | E-ACC-BANK-228 |
| `bank_reconciliation_tool.bank_reconciliation_tool` | `get_linked_payments` | Visible candidate list. | E-ACC-BANK-230, E-ACC-BANK-402 |
| `bank_statement_import.bank_statement_import` | `convert_mt940_to_csv` | Authorize and parse MT940. MT940 CSV output. | E-ACC-BANK-263, E-ACC-BANK-264, E-ACC-BANK-407 |
| `bank_statement_import.bank_statement_import` | `get_preview_from_template` | Import preview. | E-ACC-BANK-256, E-ACC-BANK-404 |
| `bank_statement_import.bank_statement_import` | `form_start_import` | Start from form. | E-ACC-BANK-257, E-ACC-BANK-405 |
| `bank_statement_import.bank_statement_import` | `download_errored_template` | Export failed rows. Reads the current source. | E-ACC-BANK-275, E-ACC-BANK-406 |
| `bank_statement_import.bank_statement_import` | `download_import_log` | Export import history. Reads the current source. | E-ACC-BANK-276, E-ACC-BANK-406 |
| `bank_statement_import.bank_statement_import` | `get_import_status` | Import counts of log rows. | E-ACC-BANK-277, E-ACC-BANK-411 |
| `bank_statement_import.bank_statement_import` | `get_import_logs` | Import log rows, type permission only, at most 5000. | E-ACC-BANK-278, E-ACC-BANK-412 |
| `bank_statement_import.bank_statement_import` | `upload_bank_statement` | New import form. | E-ACC-BANK-279, E-ACC-BANK-413 |
| `bank_statement_import_log.bank_statement_import_log` | `BankStatementImportLog.insert_transactions` | Guard final import. Insert statement transactions. Statement insertion progress. Finish statement import. | E-ACC-BANK-322, E-ACC-BANK-323, E-ACC-BANK-324, E-ACC-BANK-325 |
| `bank_statement_import_log.bank_statement_import_log` | `get_statement_details` | Statement details. | E-ACC-BANK-333 |
| `bank_statement_import_log.bank_statement_import_log` | `update_pdf_tables` | Replace PDF tables. | E-ACC-BANK-335, E-ACC-BANK-414 |
| `bank_statement_import_log.bank_statement_import_log` | `reextract_pdf_table` | Re-extract PDF selection. Remap after cropping. | E-ACC-BANK-336, E-ACC-BANK-337, E-ACC-BANK-415 |
| `bank_statement_import_log.bank_statement_import_log` | `set_pdf_table_header` | Change PDF header. | E-ACC-BANK-338, E-ACC-BANK-416 |
| `bank_statement_import_log.bank_statement_import_log` | `update_column_mapping` | Edit grid mappings. | E-ACC-BANK-339, E-ACC-BANK-417 |
| `bank_statement_import_log.bank_statement_import_log` | `set_header_index` | Edit grid header. | E-ACC-BANK-340, E-ACC-BANK-418 |
| `bank_transaction.bank_transaction` | `BankTransaction.remove_payment_entries` | Remove all payments. | E-ACC-BANK-158 |
| `bank_transaction.bank_transaction` | `get_doctypes_for_bank_reconciliation` | Registered voucher types. | E-ACC-BANK-159 |
| `bank_transaction.bank_transaction` | `unreconcile_transaction` | Undo whole transaction. | E-ACC-BANK-160, E-ACC-BANK-386, E-ACC-BANK-387, E-ACC-BANK-420 |
| `bank_transaction.bank_transaction` | `unreconcile_transaction_entry` | Undo one entry. | E-ACC-BANK-161, E-ACC-BANK-386, E-ACC-BANK-421 |
| `bank_transaction.bank_transaction_upload` | `upload_bank_statement` | Direct file preview. | E-ACC-BANK-171, E-ACC-BANK-422 |
| `bank_transaction.bank_transaction_upload` | `create_bank_entries` | Direct row creation. | E-ACC-BANK-173, E-ACC-BANK-423 |
| `bank_transaction_rule.bank_transaction_rule` | `run_rule_evaluation` | Queue rule evaluation. | E-ACC-BANK-189, E-ACC-BANK-424 |
| `cheque_print_template.cheque_print_template` | `create_or_update_cheque_print_format` | Generate a cheque format. Physical cheque layout. Printed amount selection. Prove existing format ownership. Record generated identity. | E-ACC-BANK-342, E-ACC-BANK-343, E-ACC-BANK-344, E-ACC-BANK-345, E-ACC-BANK-348 |
| `currency_exchange_settings.currency_exchange_settings` | `get_api_endpoint` | Provider endpoint registry. Any signed-in user. | E-ACC-BANK-356, E-ACC-BANK-430 |

## India-specific behaviour

No package rule branches on India. USD to INR is the provider configuration probe. The sample statements and currency examples exercise generic parsing. The probe does not restrict runtime currency pairs (E-ACC-BANK-357–358, E-ACC-BANK-361–364).

## Reports

The package checklist defines no standalone report. Bank Clearance displays date, voucher, contra account, formatted signed direction, cheque and clearance details for the selected ledger, dates and inclusion flags (E-ACC-BANK-117–122). The reconciliation grid shows date, party type and party, description, deposit, withdrawal, remaining amount, reference and actions (E-ACC-BANK-247).

Matching falls back to the ledger company’s default currency when the ledger has no currency (E-ACC-BANK-371). The tool consumes the separate Bank Reconciliation Statement service. With company, ledger, cutoff and sales payments enabled, start from the book balance. Subtract outstanding debits and add outstanding credits for postings through cutoff that have not cleared by then. Add signed movements posted later but already cleared. The early adjustment covers journals, payments and paid purchases. Sales payments contribute only to outstanding rows in this provider. The cards compare the resulting amount to the entered statement close (E-ACC-BANK-194–197, E-ACC-BANK-245–246, E-ACC-BANK-367).

## Porting notes

* Decide these access gaps rather than copy them. The statement log reads any file by URL. The import method trusts the client copy of the log. The import log reader checks only the type permission. The older-item count ignores permissions and can leave the follow-up read empty. The balance estimate does not tie the caller’s company to the account (E-ACC-BANK-398, E-ACC-BANK-400, E-ACC-BANK-408, E-ACC-BANK-409, E-ACC-BANK-412).
* Several paths rely on request rollback. A journal or transfer is submitted before the line refuses it, and a line that is fully allocated is detected late (E-ACC-BANK-207, E-ACC-BANK-212, E-ACC-BANK-216). Bulk actions stop at the first failure (E-ACC-BANK-213, E-ACC-BANK-217).
* Secrets and outside calls. Settings validation calls the provider synchronously. The saved example address and error text can contain the access key. Templates are filled before mandatory checks (E-ACC-BANK-357, E-ACC-BANK-428, E-ACC-BANK-429).
* Browser and server disagree in places. Plaid renewal asks by GET for a POST-only method and its empty-token check never fires. The Bank Transaction form filters a field that does not exist. Dragging rules numbers all companies in one sequence and only the first 100. Cheque formats recognized by creation time lose hand edits on regeneration (E-ACC-BANK-093, E-ACC-BANK-168, E-ACC-BANK-345, E-ACC-BANK-425). The frankfurter.app preset exists although saving that value is refused (E-ACC-BANK-355).
* The server-path branch of the direct upload preview fails because no file name is set (E-ACC-BANK-171).
* The stale-copy check on the import method locks the stored log row, so a second concurrent import fails after the first commits. The banking screen reports a queued rule run as completed (E-ACC-BANK-409, E-ACC-BANK-424).

* Preserve the distinction between direct database writes and document saves. The latter run controller hooks. The mirrored transaction removal flag prevents recursive processing. Allocation totals use partitioned queries across submitted parents and are read before mutation. Concurrent saves can compete for the same amount. The code does not show an allocation lock (E-ACC-BANK-143–156).
* Bank Transaction is exempt from the shared company validation for restricted masters. It can still inherit visibility restrictions through party links (E-ACC-BANK-369–370). List queries, cached lookups and unrestricted query-builder results have different access paths. In particular the manual candidate API filters for read, whereas worker matching filters for write. Bulk endpoints screen all identifiers before creating the first voucher (E-ACC-BANK-202, E-ACC-BANK-210–218, E-ACC-BANK-228–232).
* Preserve the index conventions. Direct upload uses one-based column positions. Grid mapping and PDF table indices start at zero, PDF page numbers at one. A template attachment whose account header is first gets an extra appended account value. Attachment overwrites survive a database rollback (E-ACC-BANK-172–173, E-ACC-BANK-267–269, E-ACC-BANK-330–332).
* Parsing and rasterizing all detected pages, loading whole party-name sets and testing every rule against every eligible line can consume substantial memory or time. Maintain the regex timeout and per-page image reuse. An empty grid summary can acquire today’s date, whereas an empty PDF summary has null dates (E-ACC-BANK-166–167, E-ACC-BANK-187–191, E-ACC-BANK-299, E-ACC-BANK-316–320).
* Provider lookup prefers stored rates and inverse rates, then allowed pegs and cache before external access. Only a system user may cause a provider fetch. Invalidate cached rates immediately and again after commit. Settings validation uses stricter type checks than runtime numeric conversion (E-ACC-BANK-353–364).
* Preserve observed differences between matching and posting. Ranking uses raw amounts before prior allocations. The full-flow journal and remainder-based payment can produce different amounts for a partially allocated line. Manual sales clearance is narrower than automatic propagation (E-ACC-BANK-128, E-ACC-BANK-155, E-ACC-BANK-204–209, E-ACC-BANK-234).

## Open questions

* How closely can a new scorer reproduce preprocessing and tie ordering of the external RapidFuzz dependency? (E-ACC-BANK-167)
* Which additional adjustment hooks will be installed? (E-ACC-BANK-194)
* How does the query builder handle absent endpoints in a between predicate? (E-ACC-BANK-239)
* How does the external parser decode nonstandard transaction tags or encodings? (E-ACC-BANK-263)
* Which additional providers or custom update policies are installed at the target site? (E-ACC-BANK-273)
* Does the Plaid renewal request succeed at all, given the method mismatch? It was not run. (E-ACC-BANK-093)
* Can unset party fields be stored as empty text that the default reset would not match? (E-ACC-BANK-098)
* Does the framework restrict which file URL may be saved on a statement log before it is parsed? (E-ACC-BANK-408)
* How do the external XLS reader and the generic importer treat date cells and a rewritten `.xls` file? (E-ACC-BANK-268, E-ACC-BANK-292)
* Is a draft left by a failed direct-upload submit committed? (E-ACC-BANK-423)
* Does the stored example address really contain the access key, and how are text values of `use_http` converted? Neither was run. (E-ACC-BANK-429, E-ACC-BANK-430)
* Which regional, advance and payment ledger extensions apply to the submitted vouchers beyond the bank-side instructions? (E-ACC-BANK-385)
