---
title: "E-ACC-BANK: rules 121 to 240"
description: "Rule catalogue for Banking, statement import and bank reconciliation, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Banking, statement import and bank reconciliation](/kb/accounting/e-acc-bank/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-bank-121"></a>

### E-ACC-BANK-121 · Paid purchase clearance

`calculation` · trigger `called-by:BankClearance.get_entries_for_account` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Take submitted paid purchase invoices using this cash or bank ledger in the inclusive posting interval. Show the supplier, bill number, posting and clearance dates and ledger currency. Sort by posting day then descending name.

**Conditions**

- The paid flag is set and account, company, submission and dates qualify.
- Without `include_reconciled_entries` require a null or all-zero clearance date.

**Edge cases**

- A negative paid amount is returned as a negative credit, so the net of debit less credit is positive and the row is displayed on the debit side.

**Formula**

Debit = zero. Credit = base paid amount for company currency, otherwise paid amount.

**Evidence** [bank_clearance.py L374–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L374-L415) `get_payment_entries_for_bank_clearance`; [bank_clearance.py L55–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L55-L66) `BankClearance.get_payment_entries`

---

<a id="e-acc-bank-122"></a>

### E-ACC-BANK-122 · Sales payments and merge order

`calculation` · trigger `called-by:BankClearance.get_entries_for_account` · applies to Bank Clearance, Bank Clearance Detail · confidence high

When POS inclusion is on, take each matching payment row of submitted sales invoices in the inclusive posting interval, with customer, payment reference, posting day, payment clearance and ledger currency. Order by posting day then descending invoice name. Concatenate payments, journals, these sales rows and paid purchases in that order.

**Conditions**

- Sales rows require `include_pos_transactions` and a matching ledger, company join, submitted parent and date range.
- Without `include_reconciled_entries` require null or all-zero payment clearance.

**Edge cases**

- The query imposes no separate POS flag or nonzero test.

**Formula**

Credit = zero. Debit = payment base amount in company currency, otherwise payment amount.

**Evidence** [bank_clearance.py L417–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L417-L470) `get_payment_entries_for_bank_clearance`

**Tests cited** `TestBankClearance.test_update_clearance_date_on_si`

---

<a id="e-acc-bank-123"></a>

### E-ACC-BANK-123 · Screen clearance changes

`permission` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.update_clearance_date` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Require tool write access and rebuild eligible vouchers by type and name. Skip undated requests unless including reconciled entries. Reject ineligible keys, skip unchanged vouchers before voucher permission checks and normalize blank dates to null. Validate each change using the fetched cheque date and row index before writing any. Report an empty change set and return if none survives.

**Conditions**

- The user can write the tool.
- A date is supplied or `include_reconciled_entries` is set.
- Only eligible changed rows proceed.

**Refused when**

- Tool write permission failure denies changes.
- A missing candidate identifies the row as ineligible for the filters.

**Evidence** [bank_clearance.py L99–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L99-L138) `BankClearance.update_clearance_date`

**Tests cited** `TestBankReconciliationTool.test_unchanged_restricted_vouchers_do_not_block_clearance`

---

<a id="e-acc-bank-124"></a>

### E-ACC-BANK-124 · Detect effective clearance change

`calculation` · trigger `called-by:validate_clearance_date` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Normalize requested and stored dates to days or null. Compare the voucher date except for sales invoices, where every nonzero payment for the specified account, or all nonzero payments without an account filter, participates.

**Conditions**

- The sales branch applies only to Sales Invoice and nonzero amounts matching the optional ledger.

**Formula**

Changed = at least one participating date differs. An empty set gives false.

**Evidence** [bank_clearance.py L243–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L243-L254) `has_clearance_date_changed`

**Tests cited** `TestBankReconciliationTool.test_unchanged_restricted_vouchers_do_not_block_clearance`

---

<a id="e-acc-bank-125"></a>

### E-ACC-BANK-125 · Authorize manual clearance

`permission` · trigger `called-by:validate_clearance_date (BankClearance.update_clearance_date, update_clearance_date, clear_clearing_date of the reconciliation tool)` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Every manual clearance change passes a shared validator that first requires read and write rights on the voucher and a submitted voucher (`docstatus` 1), and only then returns early when the date is unchanged. The reconciliation tool therefore applies these two checks even to an unchanged date, while the Bank Clearance screen never calls the validator for an unchanged row, so a restricted voucher that is left alone does not block the batch. The refusal names the row number when one is given, otherwise the voucher type and name.

**Conditions**

- The validator is invoked for a manual change or by a reconciliation tool setter.

**Refused when**

- A missing read grant denies access.
- A missing write grant denies modification.
- An unsubmitted voucher is rejected as ineligible for clearance.

**Evidence** [bank_clearance.py L185–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L185-L196) `validate_clearance_date`; [bank_clearance.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L119-L121) `BankClearance.update_clearance_date`; [bank_reconciliation_tool.py L501–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L501-L502) `update_clearance_date`; [bank_reconciliation_tool.py L527–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L527-L528) `clear_clearing_date`

**Tests cited** `TestBankReconciliationTool.test_unchanged_restricted_vouchers_do_not_block_clearance`

---

<a id="e-acc-bank-126"></a>

### E-ACC-BANK-126 · Earliest clearance

`validation` · trigger `called-by:validate_clearance_date (Bank Clearance screen and reconciliation tool date setter)` · applies to Bank Clearance, Bank Clearance Detail · confidence high

For a changed, nonblank clearance date the system refuses a day earlier than the voucher posting date, and a day earlier than the first available value among the cheque date passed by the caller, the voucher `cheque_date` and its `reference_date`. Equality passes, and clearing a date skips both comparisons. The Bank Clearance screen passes the cheque date of the freshly fetched candidate row; the reconciliation tool passes none, so only the voucher fields are used there.

**Conditions**

- The date differs and is nonempty.
- The second comparison requires a cheque or reference day.

**Refused when**

- A day before posting causes a posting chronology error.
- A day before the cheque or fallback reference causes a cheque chronology error.

**Edge cases**

- A voucher with neither a cheque date nor a reference date is checked against its posting date only.

**Evidence** [bank_clearance.py L195–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L195-L210) `validate_clearance_date`; [bank_clearance.py L126–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L126-L132) `BankClearance.update_clearance_date`; [bank_reconciliation_tool.py L501–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L501-L502) `update_clearance_date`

**Tests cited** `TestBankReconciliationTool.test_update_clearance_date_validates_dates_and_reconciliation`

---

<a id="e-acc-bank-127"></a>

### E-ACC-BANK-127 · Protect allocated vouchers

`validation` · trigger `called-by:validate_clearance_date (Bank Clearance screen and both reconciliation tool setters)` · applies to Bank Clearance, Bank Clearance Detail · confidence high

A changed clearance date, including its removal, is refused while any submitted bank transaction holds a nonzero allocation to this voucher type and name. For a sales invoice checked against a ledger, only transactions whose bank account is mapped to that ledger count. The tool action that clears a date passes no ledger, so every allocation of the invoice blocks it. The user must undo the reconciliation first.

**Conditions**

- The date changes and a qualifying allocation exists.
- Ledger restriction applies only to sales invoices with a supplied account.

**Refused when**

- The user must break reconciliation before changing the date.

**Edge cases**

- When the requested date equals the stored date the allocation check is not reached.

**Evidence** [bank_clearance.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L195-L196) `validate_clearance_date`; [bank_clearance.py L212–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L212-L240) `validate_clearance_date`; [bank_reconciliation_tool.py L527–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L527-L528) `clear_clearing_date`

**Tests cited** `TestBankReconciliationTool.test_update_clearance_date_validates_dates_and_reconciliation`, `TestBankReconciliationTool.test_clear_clearing_date_preserves_reconciliation`, `TestBankReconciliationTool.test_clear_clearing_date_on_pos_payments`

---

<a id="e-acc-bank-128"></a>

### E-ACC-BANK-128 · Write invoice clearances

`state` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.update_clearance_date` · applies to Bank Clearance, Bank Clearance Detail · confidence high

For an approved sales invoice change read one old date from matching nonzero payment rows. If the new or sampled old date is set, write the requested date to all such rows and add a comment on the parent identifying both dates and the tool. Otherwise skip the write.

**Conditions**

- The voucher is a sales invoice and payment account matches and amount is nonzero.
- At least one of old and new date is set.

**Porting notes**

- Sampling one old date can miss a mixture of blank and dated payments.

**Evidence** [bank_clearance.py L140–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L140-L164) `BankClearance.update_clearance_date`

**Tests cited** `TestBankClearance.test_update_clearance_date_on_si`

---

<a id="e-acc-bank-129"></a>

### E-ACC-BANK-129 · Write ordinary clearances

`state` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.update_clearance_date` · applies to Bank Clearance, Bank Clearance Detail · confidence high

For other validated vouchers with an old or new date, persist the date through the notification-aware setter and comment with both values and the tool. After processing the batch, fetch entries again and confirm completion.

**Conditions**

- The batch has changes.
- Ordinary voucher updates require a truthy old or new date.

**Evidence** [bank_clearance.py L166–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L166-L182) `BankClearance.update_clearance_date`

**Tests cited** `TestBankReconciliationTool.test_unchanged_restricted_vouchers_do_not_block_clearance`

---

<a id="e-acc-bank-130"></a>

### E-ACC-BANK-130 · Clearance defaults

`defaulting` · trigger `client` · applies to Bank Clearance, Bank Clearance Detail · confidence high

On load use the user’s default company bank ledger or blank without a company and set the interval to the current month. Fetch ledger currency and restrict ledger choices to Bank or Cash leaves and bank accounts to company accounts.

**Conditions**

- The default ledger requires a default company.

**Evidence** [bank_clearance.js L4–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.js#L4-L34) `<module>`

---

<a id="e-acc-bank-131"></a>

### E-ACC-BANK-131 · Use clearance actions

`state` · trigger `client` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Refresh disables normal saving and manual row addition. Fetch is always available and primary until entries exist, when update becomes available and primary. Both actions refresh the form on return.

**Conditions**

- Updating from the form requires existing rows.

**Evidence** [bank_clearance.js L36–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.js#L36-L68) `<module>`

---

<a id="e-acc-bank-132"></a>

### E-ACC-BANK-132 · Transaction validation order

`automation` · trigger `validate` · applies to Bank Transaction · confidence high

A bank transaction absorbs excluded charges and refreshes the amounts before validation. The validator uses the refreshed figures to set the status before checking fees, duplicate references and currency.

**Steps**

1. Before validation absorb excluded charges and refresh allocated and remaining amounts.
2. During validation set status, check included charges, check for repeated references and finally check currency.

**Evidence** [bank_transaction.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L52-L54) `BankTransaction.before_validate`; [bank_transaction.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L59-L63) `BankTransaction.validate`

---

<a id="e-acc-bank-133"></a>

### E-ACC-BANK-133 · Excluded charge safeguards

`validation` · trigger `before_validate` · applies to Bank Transaction · confidence high

Ignore a nonpositive numeric excluded fee. For a positive fee check a positive deposit for underflow first, then reject simultaneous positive cash flows. Equality with the deposit is allowed.

**Conditions**

- The excluded fee is positive.

**Refused when**

- A fee exceeding a positive deposit would reverse direction and is refused.
- Two positive sides prompt for a single transaction direction.

**Evidence** [bank_transaction.py L345–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L345-L359) `BankTransaction.handle_excluded_fee`

**Tests cited** `TestBankTransactionFees.test_excluded_fee_noop_when_zero`, `TestBankTransactionFees.test_excluded_fee_throws_when_exceeds_deposit`, `TestBankTransactionFees.test_excluded_fee_throws_when_both_deposit_and_withdrawal_are_set`, `TestBankTransactionFees.test_excluded_fee_can_reduce_an_incoming_payment_to_zero`

---

<a id="e-acc-bank-134"></a>

### E-ACC-BANK-134 · Absorb separate charges

`calculation` · trigger `before_validate` · applies to Bank Transaction · confidence high

After the fee checks, deduct a positive excluded fee from a positive deposit or otherwise increase a nonnegative withdrawal. Always add the fee to included charges and reset the excluded field. With both flows zero this creates a withdrawal.

**Conditions**

- The excluded fee is positive and has passed validation.

**Edge cases**

- A negative withdrawal with no positive deposit leaves both flows unchanged.

**Formula**

New deposit = positive deposit − fee, otherwise unchanged. Without a positive deposit, new nonnegative withdrawal = withdrawal + fee. New included fee = old included fee + fee.

**Evidence** [bank_transaction.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L345-L349) `BankTransaction.handle_excluded_fee`; [bank_transaction.py L361–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L361-L367) `BankTransaction.handle_excluded_fee`

**Tests cited** `TestBankTransactionFees.test_excluded_fee_deducts_from_deposit`, `TestBankTransactionFees.test_excluded_fee_can_reduce_an_incoming_payment_to_zero`, `TestBankTransactionFees.test_excluded_fee_increases_outgoing_payment`, `TestBankTransactionFees.test_excluded_fee_turns_zero_amount_into_withdrawal`

---

<a id="e-acc-bank-135"></a>

### E-ACC-BANK-135 · Included charge limit

`validation` · trigger `validate` · applies to Bank Transaction · confidence high

The bank transaction validator rejects an included fee greater than the withdrawal only when both amounts are nonzero. Equality is allowed. With no withdrawal, even a deposit smaller than the fee does not trigger this check.

**Conditions**

- Both withdrawal and included fee are truthy.

**Refused when**

- An included fee above the withdrawal causes an excessive fee error.

**Evidence** [bank_transaction.py L335–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L335-L343) `BankTransaction.validate_included_fee`

**Tests cited** `TestBankTransactionFees.test_included_fee_throws`, `TestBankTransactionFees.test_included_fee_allows_equal`, `TestBankTransactionFees.test_included_fee_allows_for_deposit`

---

<a id="e-acc-bank-136"></a>

### E-ACC-BANK-136 · Transaction denomination

`validation` · trigger `validate` · applies to Bank Transaction · confidence high

When currency and bank account are supplied and the bank links a ledger, compare the transaction currency with the cached ledger currency. Missing inputs or a missing ledger skip comparison.

**Conditions**

- Both input fields and the linked ledger are present.

**Refused when**

- A mismatch identifies the bank account and both currencies.

**Evidence** [bank_transaction.py L65–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L65-L82) `BankTransaction.validate_currency`

---

<a id="e-acc-bank-137"></a>

### E-ACC-BANK-137 · Transaction status

`state` · trigger `validate, before_submit, before_update_after_submit, on_cancel` · applies to Bank Transaction · confidence high

Drafts receive Pending in memory, including copies and amendments. Cancelled documents persist Cancelled. Otherwise persist Unreconciled for a strictly positive unallocated amount and Reconciled for zero or less.

**Conditions**

- Draft status takes precedence, then cancellation, then the sign of the remainder.

**Evidence** [bank_transaction.py L84–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L84-L92) `BankTransaction.set_status`; [bank_transaction.py L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L134-L134) `BankTransaction.before_submit`; [bank_transaction.py L144–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L144-L144) `BankTransaction.before_update_after_submit`; [bank_transaction.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L152-L152) `BankTransaction.on_cancel`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_cancelled_status_cleared_on_amend`, `TestBankTransaction.test_status_reset_on_duplicate`

---

<a id="e-acc-bank-138"></a>

### E-ACC-BANK-138 · Discard a transaction

`state` · trigger `on_discard` · applies to Bank Transaction · confidence high

Discarding a bank transaction directly persists Cancelled as its business status.

**Evidence** [bank_transaction.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L56-L57) `BankTransaction.on_discard`

---

<a id="e-acc-bank-139"></a>

### E-ACC-BANK-139 · Unique references

`validation` · trigger `validate, before_update_after_submit` · applies to Bank Transaction · confidence high

Compare each child voucher by type and name within this bank transaction. Empty lists pass and identical names of different types remain distinct.

**Conditions**

- A reference pair has appeared earlier in the same list.

**Refused when**

- The repeated voucher is identified as allocated twice.

**Evidence** [bank_transaction.py L94–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L94-L108) `BankTransaction.validate_duplicate_references`; [bank_transaction.py L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L140-L140) `BankTransaction.before_update_after_submit`

---

<a id="e-acc-bank-140"></a>

### E-ACC-BANK-140 · Transaction remainder

`calculation` · trigger `called-by:BankTransaction.before_validate, called-by:BankTransaction.before_update_after_submit, called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

Sum child allocations before rounding, using zero for no rows. Deduct that sum from the absolute difference between numeric withdrawal and deposit. Round each result independently to its own field precision without clamping a negative remainder.

**Formula**

Allocated = round(sum of child amounts, allocated precision). Remaining = round(abs(withdrawal − deposit) − unrounded sum, remaining precision).

**Evidence** [bank_transaction.py L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L110-L117) `BankTransaction.update_allocated_amount`; [bank_transaction.py L141–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L141-L141) `BankTransaction.before_update_after_submit`; [bank_transaction.py L242–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L242-L242) `BankTransaction.allocate_payment_entries`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_cancel_voucher`

---

<a id="e-acc-bank-141"></a>

### E-ACC-BANK-141 · Financial number conversion

`calculation` · trigger `called-by:BankTransaction.update_allocated_amount, called-by:BankTransaction.allocate_payment_entries, called-by:get_clearance_details` · applies to Bank Transaction · confidence high

The numeric converter removes string commas and treats missing or unconvertible values as zero. Only an explicit precision invokes rounding. Legacy banker rounding scales by ten to that precision, rounds to 8 places, then rounds to integer with exact halves going to even at zero precision and toward positive infinity otherwise. Modern banker rounding scales the absolute magnitude, rounds to 12 places and treats a fraction within epsilon of half as a tie to even if epsilon is below half, otherwise rounding normally. Restore scale and sign. Commercial rounding offsets by one unit of binary spacing away from zero before rounding, except for finite values with spacing at least a quarter step, which use exact decimal half-up quantization of the binary value.

**Conditions**

- Precision is supplied for rounding.
- A directly supplied method takes precedence over system configuration.

**Settings**

- System Settings `rounding_method` defaults to legacy banker rounding when unset.

**Refused when**

- An unrecognized method propagates an invalid rounding error.

**Formula**

For nonzero scaled magnitude x, epsilon = 2 raised to (log base 2 of x − 52.0). Commercial step = 10 raised to negative precision.

**Evidence** [bank_transaction.py L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L110-L117) `BankTransaction.update_allocated_amount`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1337) `<module>`; [bank_transaction.py L230–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L230-L233) `BankTransaction.allocate_payment_entries`; [bank_transaction.py L471–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L471-L473) `get_clearance_details`

---

<a id="e-acc-bank-142"></a>

### E-ACC-BANK-142 · Submission sequence

`automation` · trigger `before_submit` · applies to Bank Transaction · confidence high

Allocate payment rows and then refresh status. Only when automatic party matching is enabled does submission attempt to fill the party afterwards.

**Conditions**

- The transaction is being submitted.
- The party step requires the matching switch.

**Settings**

- Accounts Settings `enable_party_matching` enables party assignment; its default is 0 (off).

**Evidence** [bank_transaction.py L132–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L132-L137) `BankTransaction.before_submit`; [accounts_settings.json L427–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L427-L433) `<module>`

**Tests cited** `TestAutoMatchParty.test_match_by_account_number`, `TestAutoMatchParty.test_match_by_iban`, `TestAutoMatchParty.test_match_by_party_name`, `TestAutoMatchParty.test_match_by_description`, `TestAutoMatchParty.test_skip_match_if_multiple_close_results`

---

<a id="e-acc-bank-143"></a>

### E-ACC-BANK-143 · Recompute after submission

`automation` · trigger `before_update_after_submit` · applies to Bank Transaction · confidence high

Saving a submitted bank transaction runs only the after-submission step: it checks for repeated voucher references, recomputes the allocated and unallocated amounts, disconnects removed payment rows, allocates rows with a zero allocation and derives the status, in that order. The framework does not run the pre-validation or validation steps for such a save, so the excluded fee is not absorbed and the included fee and currency checks are not repeated.

**Conditions**

- An already submitted record is being updated.

**Steps**

1. A submitted edit checks duplicate references before refreshing totals.
2. Disconnect removed links, allocate eligible payments and derive status again in that order.

**Porting notes**

- A change to fee or currency fields made on a submitted record is not rechecked by this document class.

**Evidence** [bank_transaction.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L139-L144) `BankTransaction.before_update_after_submit`; [document.py L1746–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1746-L1761) `Document.run_before_save_methods`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_cancel_voucher`

---

<a id="e-acc-bank-144"></a>

### E-ACC-BANK-144 · Identify removed rows

`state` · trigger `before_update_after_submit` · applies to Bank Transaction · confidence high

Compare the pre-save children against the current set of child names. Disconnect each old row whose name disappeared. A retained name is skipped even if its voucher changed.

**Conditions**

- The reciprocal update flag `updating_linked_bank_transaction` is false.

**Evidence** [bank_transaction.py L119–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L119-L130) `BankTransaction.delink_old_payment_entries`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankTransaction.test_cancel_voucher`

---

<a id="e-acc-bank-145"></a>

### E-ACC-BANK-145 · Cancel statement line

`state` · trigger `on_cancel` · applies to Bank Transaction · confidence high

Cancellation places GL Entry on the ignored linked types list, disconnects every payment and refreshes status. This handler does not explicitly remove the child rows or cancel their vouchers.

**Conditions**

- The bank transaction is being cancelled.

**Edge cases**

- The payment rows and the allocated and unallocated amounts stay on the cancelled record.
- Disconnecting clears the voucher clearance date even when another bank transaction still allocates the same voucher ([E-ACC-BANK-157](/kb/rules/e-acc-bank-2/#e-acc-bank-157)).

**Evidence** [bank_transaction.py L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L146-L152) `BankTransaction.on_cancel`

**Tests cited** `TestBankTransaction.test_reconcile`

---

<a id="e-acc-bank-146"></a>

### E-ACC-BANK-146 · Stage vouchers

`state` · trigger `called-by:_reconcile_vouchers` · applies to Bank Transaction · confidence high

Only a positive remainder permits adding vouchers. Append each requested type and name with zero allocation. Use Voucher Created when `is_new_voucher` is true and Matched otherwise, including the default case.

**Conditions**

- The unallocated amount is positive.

**Refused when**

- A nonpositive balance causes an already reconciled error.

**Evidence** [bank_transaction.py L154–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L154-L173) `BankTransaction.add_payment_entries`

**Tests cited** `TestBankTransaction.test_already_reconciled`

---

<a id="e-acc-bank-147"></a>

### E-ACC-BANK-147 · Allocation pass

`automation` · trigger `called-by:BankTransaction.before_submit, called-by:BankTransaction.before_update_after_submit` · applies to Bank Transaction · confidence high

Skip reciprocal updates and empty lists. Start with the stored remainder and batch-fetch submitted allocations, bank ledger movements and this account’s ledger. Walk a snapshot in row order and compute clearance details only for zero allocations, using empty maps for missing voucher results.

**Conditions**

- There are payment rows and `updating_linked_bank_transaction` is false.
- Nonzero allocations are left alone.

**Edge cases**

- A row supplied with a non-zero allocation is accepted as it is: it is not compared with the voucher, has no bank ledger check and sets no clearance date.
- The batch totals are read from submitted rows as stored before this save, so rows being removed in the same save are still counted.

**Porting notes**

- Aggregated reads precede writes without an explicit allocation lock.

**Evidence** [bank_transaction.py L175–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L175-L209) `BankTransaction.allocate_payment_entries`; [bank_transaction.py L142–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L142-L143) `BankTransaction.before_update_after_submit`; [bank_transaction.py L547–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L547-L549) `get_total_allocated_amount`

**Tests cited** `TestBankTransaction.test_reconcile`

---

<a id="e-acc-bank-148"></a>

### E-ACC-BANK-148 · Voucher bank movement

`calculation` · trigger `called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

For requested voucher type and name pairs, group uncancelled general ledger rows on Bank accounts by voucher and ledger. Return a nested lookup, empty for no input. Opposing entries contribute separately.

**Conditions**

- The voucher is requested, its ledger is Bank and its row is uncancelled.

**Formula**

Movement = sum over rows of absolute credit less debit taken in account currency, with the absolute value applied per row.

**Evidence** [bank_transaction.py L486–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L486-L520) `get_related_bank_gl_entries`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_over_allocated_voucher_error`

---

<a id="e-acc-bank-149"></a>

### E-ACC-BANK-149 · Prior allocation by ledger

`calculation` · trigger `called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

Join payment rows to submitted transactions and their bank accounts. For each requested voucher type, name and bank ledger return one record with the allocation sum and latest transaction day, including zero rows. Empty input yields an empty lookup.

**Conditions**

- The parent is submitted and the voucher pair was requested.

**Porting notes**

- The same function is imported by the bank reconciliation tool to reduce voucher amounts.

**Formula**

Total = sum of child allocations in the partition. Latest date = first date in descending date order.

**Evidence** [bank_transaction.py L523–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L523-L566) `get_total_allocated_amount`; [bank_reconciliation_tool.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L24-L25) `<module>`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_over_allocated_voucher_error`

---

<a id="e-acc-bank-150"></a>

### E-ACC-BANK-150 · Offset against a bank transaction

`calculation` · trigger `called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

For a Bank Transaction counterpart read its remaining amount and ledger through its bank account. Require equal ledgers, then return the absolute counterpart remainder with clearance permitted and the current transaction day.

**Conditions**

- The payment references another bank transaction.

**Refused when**

- Different ledger links trigger an account mismatch identifying the counterpart.

**Edge cases**

- The counterpart is not checked to be submitted, to run in the opposite direction or to differ from this transaction.
- A counterpart name that does not exist fails with an unhandled error.

**Formula**

Available = absolute value of the counterpart’s unallocated amount.

**Evidence** [bank_transaction.py L425–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L425-L452) `get_clearance_details`

---

<a id="e-acc-bank-151"></a>

### E-ACC-BANK-151 · Require bank movement

`validation` · trigger `called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

An ordinary voucher must have a bank movement on the requested ledger. Remove that ledger from the movement map and require a strictly positive amount, treating a missing value on a present key as zero.

**Conditions**

- The reference is an accounting voucher.

**Refused when**

- An absent key means the voucher does not affect the bank ledger.
- A nonpositive amount is reported as invalid with the voucher, ledger and figure.

**Evidence** [bank_transaction.py L454–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L454-L467) `get_clearance_details`

---

<a id="e-acc-bank-152"></a>

### E-ACC-BANK-152 · Voucher availability and date

`calculation` · trigger `called-by:BankTransaction.allocate_payment_entries` · applies to Bank Transaction · confidence high

Remove this ledger’s prior allocation from the allocation map and subtract its total from the movement. Permit clearance only when each remaining bank movement exactly equals its own allocated total. A missing allocation counts as zero. Use the later of the current transaction day and the latest allocation day for this ledger, or the current day alone if none.

**Conditions**

- The ordinary voucher has passed the movement checks.
- Every other bank ledger must be fully allocated for clearance.

**Formula**

Available = movement minus prior total, rounded to transaction `unallocated_amount` precision. Clearance day = maximum of current and prior latest day.

**Evidence** [bank_transaction.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L434-L435) `get_clearance_details`; [bank_transaction.py L469–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L469-L483) `get_clearance_details`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_over_allocated_voucher_error`

---

<a id="e-acc-bank-153"></a>

### E-ACC-BANK-153 · Exhausted allocation cases

`validation` · trigger `called-by:BankTransaction.before_submit, called-by:BankTransaction.before_update_after_submit` · applies to Bank Transaction · confidence high

Reject negative voucher availability before checking the transaction remainder. If that remainder is nonpositive remove the candidate. Otherwise, when availability is zero, clear only if permitted and then remove the candidate.

**Conditions**

- The candidate has a zero existing allocation and its availability was computed.

**Refused when**

- Negative availability reports the voucher and absolute excess formatted in transaction currency.

**Evidence** [bank_transaction.py L210–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L210-L226) `BankTransaction.allocate_payment_entries`; [bank_transaction.py L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L143-L143) `BankTransaction.before_update_after_submit`

**Tests cited** `TestBankTransaction.test_over_allocated_voucher_error`

---

<a id="e-acc-bank-154"></a>

### E-ACC-BANK-154 · Consume allocation capacity

`calculation` · trigger `called-by:BankTransaction.before_submit, called-by:BankTransaction.before_update_after_submit` · applies to Bank Transaction · confidence high

Assign the smaller positive amount and round the new running remainder to its field precision. Mirror an allocation to another bank transaction. For ordinary vouchers apply the computed clearance date only when permitted and the entire available amount fits. Refresh totals after processing the list.

**Conditions**

- Availability and remainder are positive.
- Ordinary clearance requires `should_clear` and availability no greater than the prior remainder.

**Edge cases**

- A partial use of a voucher sets no clearance date, because the whole available amount does not fit.

**Formula**

Allocation = minimum of availability and remainder. Next remainder = rounded previous remainder less allocation, rounding after subtraction.

**Evidence** [bank_transaction.py L228–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L228-L242) `BankTransaction.allocate_payment_entries`; [bank_transaction.py L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L143-L143) `BankTransaction.before_update_after_submit`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_clear_sales_invoice`

---

<a id="e-acc-bank-155"></a>

### E-ACC-BANK-155 · Propagate clearance

`state` · trigger `called-by:BankTransaction.allocate_payment_entries, called-by:BankTransaction.delink_payment_entry` · applies to Bank Transaction · confidence high

Ignore document types outside the reconciliation registry. For sales invoices write the date or null to every payment child with the matching parent type and name, without filtering by account or amount. For other supported types update the voucher directly.

**Conditions**

- The voucher type is recognized.

**Porting notes**

- The date is written straight to the database row, without running the voucher validations or a permission check on the voucher.

**Evidence** [bank_transaction.py L262–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L262-L279) `BankTransaction.clear_linked_payment_entry`; [bank_transaction.py L260–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L260-L260) `BankTransaction.delink_payment_entry`

**Tests cited** `TestBankTransaction.test_reconcile`, `TestBankTransaction.test_clear_sales_invoice`

---

<a id="e-acc-bank-156"></a>

### E-ACC-BANK-156 · Maintain reciprocal link

`state` · trigger `called-by:BankTransaction.allocate_payment_entries, called-by:BankTransaction.delink_payment_entry` · applies to Bank Transaction · confidence high

Allocating or removing a link between two bank transactions also edits the counterpart. A non-zero allocation appends a row to the counterpart that points back with that amount; no check for an existing row is made here. An empty allocation removes the first row that points back, flagged as a reciprocal update so that the counterpart neither disconnects nor allocates during its own save; if no such row exists nothing is saved. The counterpart is saved with the normal permission and validation rules.

**Conditions**

- The target is another bank transaction.
- Removal requires a reverse link of this type and name.

**Refused when**

- Saving the counterpart is refused if it would then list the same voucher twice ([E-ACC-BANK-139](/kb/rules/e-acc-bank-2/#e-acc-bank-139)) or the user lacks permission to save it.

**Evidence** [bank_transaction.py L281–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L281-L310) `BankTransaction.update_linked_bank_transaction`; [bank_transaction.py L120–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L120-L121) `BankTransaction.delink_old_payment_entries`; [bank_transaction.py L189–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L189-L190) `BankTransaction.allocate_payment_entries`; [bank_transaction.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L102-L107) `BankTransaction.validate_duplicate_references`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`; [bank_transaction.py L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L140-L140) `BankTransaction.before_update_after_submit`

---

<a id="e-acc-bank-157"></a>

### E-ACC-BANK-157 · Disconnect a reference

`state` · trigger `called-by:BankTransaction.remove_payment_entry, called-by:BankTransaction.on_cancel, called-by:BankTransaction.delink_old_payment_entries` · applies to Bank Transaction · confidence high

A bank transaction link is disconnected by sending an empty allocation to the counterpart. All other types receive a request to clear their clearance date.

**Conditions**

- The target type chooses the reciprocal or ordinary path.

**Edge cases**

- The clearance date is set to empty without looking at other bank transactions that still allocate the same voucher, or at whether this row ever set the date.

**Evidence** [bank_transaction.py L256–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L256-L260) `BankTransaction.delink_payment_entry`; [bank_transaction.py L149–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L149-L150) `BankTransaction.on_cancel`; [bank_transaction.py L130–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L130-L130) `BankTransaction.delink_old_payment_entries`

**Tests cited** `TestBankTransaction.test_reconcile`

---

<a id="e-acc-bank-158"></a>

### E-ACC-BANK-158 · Remove all payments

`state` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.BankTransaction.remove_payment_entries, called-by:unreconcile_transaction, client` · applies to Bank Transaction · confidence high

Removing all payments from a bank transaction disconnects each linked entry and saves the cleared list. The removal procedure is the same for newly created vouchers and previously existing vouchers.

**Steps**

1. Walk a copy of the payment list, disconnect each entry before removing it, then save the transaction.
2. This entry point does not branch on whether reconciliation created the voucher.

**Porting notes**

- The save that follows compares with the stored rows and disconnects each removed row a second time; clearing a date twice has no further effect and a missing reverse link is ignored.
- The method itself checks no permission; the save at the end requires write permission on the transaction.

**Evidence** [bank_transaction.py L244–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L244-L249) `BankTransaction.remove_payment_entries`; [bank_transaction.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L251-L254) `BankTransaction.remove_payment_entry`; [bank_transaction.js L38–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.js#L38-L44) `<module>`; [bank_transaction.py L126–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L126-L130) `BankTransaction.delink_old_payment_entries`; [bank_transaction.py L397–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L397-L397) `unreconcile_transaction`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`

---

<a id="e-acc-bank-159"></a>

### E-ACC-BANK-159 · Registered voucher types

`integration` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.get_doctypes_for_bank_reconciliation` · applies to Bank Transaction · confidence high

Return reconciliation types contributed by installed applications. ERPNext registers Payment Entry, Journal Entry, Purchase Invoice and Sales Invoice.

**Evidence** [bank_transaction.py L370–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L370-L373) `get_doctypes_for_bank_reconciliation`; [hooks.py L638–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L638-L643) `<module>`

---

<a id="e-acc-bank-160"></a>

### E-ACC-BANK-160 · Undo whole transaction

`state` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.unreconcile_transaction` · applies to Bank Transaction · confidence high

POST collects the type and name of every row tagged Voucher Created before removing all links. Only after removing the links does it cancel each collected voucher. Previously matched vouchers survive.

**Conditions**

- Only rows tagged Voucher Created cause voucher cancellation.

**Edge cases**

- The request handler itself contains no permission check before changing the transaction.

**Evidence** [bank_transaction.py L376–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L376-L402) `unreconcile_transaction`

---

<a id="e-acc-bank-161"></a>

### E-ACC-BANK-161 · Undo one entry

`state` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.unreconcile_transaction_entry` · applies to Bank Transaction · confidence high

POST searches by exact voucher type and identifier. Cancel a matching created voucher directly. For a matched existing voucher remove its row and save the transaction. Return success even if no entry matches.

**Conditions**

- Both type and identifier match.
- The reconciliation origin selects cancellation or removal.

**Edge cases**

- The request handler itself contains no permission check before cancelling or removing.
- Every matching row is processed. For a created voucher the handler does not remove the row itself and relies on the voucher cancellation.

**Evidence** [bank_transaction.py L405–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L405-L422) `unreconcile_transaction_entry`

---

<a id="e-acc-bank-162"></a>

### E-ACC-BANK-162 · Voucher cancellation cleanup

`state` · trigger `on_cancel` · applies to Bank Transaction · confidence high

When an accounting voucher that extends the common accounts controller is cancelled, the controller looks up every bank transaction with a payment row for that voucher type and name. Cancelled bank transactions are skipped; from each other one the matching rows are removed and the transaction is saved only if something changed. Saving a submitted transaction recomputes its amounts and status and disconnects the removed voucher, which clears its clearance date.

**Conditions**

- The voucher cancellation reaches the common controller.
- The parent is not cancelled and still contains the reference.

**Refused when**

- A user who cancels the voucher but may not save the affected bank transaction cannot complete the cancellation.

**Edge cases**

- A voucher split over several bank transactions is removed from all of them.

**Evidence** [bank_transaction.py L569–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L569-L574) `get_reconciled_bank_transactions`; [bank_transaction.py L577–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L577-L592) `remove_from_bank_transaction`; [accounts_controller.py L2410–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2420) `AccountsController.on_cancel`; [bank_transaction.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L139-L144) `BankTransaction.before_update_after_submit`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

**Tests cited** `TestBankTransaction.test_cancel_voucher`

---

<a id="e-acc-bank-163"></a>

### E-ACC-BANK-163 · Fill missing party

`defaulting` · trigger `before_submit` · applies to Bank Transaction · confidence high

Keep an existing complete party pair. Otherwise attempt a match using counterparty account, IBAN, name, description and deposit. Log exceptions without interrupting submission. Only a result replaces both party fields.

**Conditions**

- Automatic assignment was invoked and at least one party field is missing.

**Evidence** [bank_transaction.py L312–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L312-L333) `BankTransaction.auto_set_party`

**Tests cited** `TestAutoMatchParty.test_match_by_account_number`, `TestAutoMatchParty.test_match_by_iban`, `TestAutoMatchParty.test_match_by_party_name`, `TestAutoMatchParty.test_match_by_description`, `TestAutoMatchParty.test_skip_match_if_multiple_close_results`

---

<a id="e-acc-bank-164"></a>

### E-ACC-BANK-164 · Party matching precedence

`defaulting` · trigger `called-by:BankTransaction.auto_set_party` · applies to Bank Transaction · confidence high

Try account identifiers first. If that produces no match and fuzzy matching is enabled, try name and description. Return the resulting type and identifier or no match.

**Conditions**

- The fuzzy step requires no identifier match and the setting enabled.

**Settings**

- Accounts Settings `enable_fuzzy_matching` permits the second search; its default is 0 (off), and the settings form shows it only when party matching is enabled.

**Evidence** [auto_match_party.py L21–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L21-L35) `AutoMatchParty.match`; [accounts_settings.json L434–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L434-L441) `<module>`

**Tests cited** `TestAutoMatchParty.test_match_by_account_number`, `TestAutoMatchParty.test_match_by_iban`, `TestAutoMatchParty.test_match_by_party_name`, `TestAutoMatchParty.test_match_by_description`

---

<a id="e-acc-bank-165"></a>

### E-ACC-BANK-165 · Exact party lookup

`defaulting` · trigger `called-by:AutoMatchParty.match` · applies to Bank Transaction · confidence high

Without account number or IBAN return no result. Match any supplied identifier on Bank Account and take the first row with both party fields set. Only if absent search Employee and return the first matching employee. Use `bank_account_no` on bank accounts and `bank_ac_no` on employees, with `iban` common to both.

**Conditions**

- At least one identifier is present.
- Employee search requires no qualifying bank account.

**Porting notes**

- No explicit company, active status or tie order is applied.

**Evidence** [auto_match_party.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L45-L49) `AutoMatchbyAccountIBAN.match`; [auto_match_party.py L51–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L51-L76) `AutoMatchbyAccountIBAN.match_account_in_party`; [auto_match_party.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L78-L88) `AutoMatchbyAccountIBAN.get_or_filters`

**Tests cited** `TestAutoMatchParty.test_match_by_account_number`, `TestAutoMatchParty.test_match_by_iban`

---

<a id="e-acc-bank-166"></a>

### E-ACC-BANK-166 · Fuzzy candidate order

`defaulting` · trigger `called-by:AutoMatchParty.match` · applies to Bank Transaction · confidence high

With a positive deposit try Customer, Supplier then Employee. Otherwise try Supplier, Employee then Customer. Load enabled customers and suppliers and Active employees. For each category try nonempty bank party name before nonempty description. A result or stop signal ends both loops.

**Conditions**

- Name or description exists and fuzzy search was requested.
- Continue only without a result or stop signal.

**Porting notes**

- All names in a category are loaded together.

**Evidence** [auto_match_party.py L98–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L98-L103) `AutoMatchbyPartyNameDescription.match`; [auto_match_party.py L105–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L105-L128) `AutoMatchbyPartyNameDescription.match_party_name_desc_in_party`; [auto_match_party.py L170–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L170-L175) `get_parties_in_order`

**Tests cited** `TestAutoMatchParty.test_match_by_party_name`, `TestAutoMatchParty.test_match_by_description`, `TestAutoMatchParty.test_skip_match_if_multiple_close_results`

---

<a id="e-acc-bank-167"></a>

### E-ACC-BANK-167 · Disambiguate names

`calculation` · trigger `called-by:AutoMatchbyPartyNameDescription.match_party_name_desc_in_party` · applies to Bank Transaction · confidence medium

Use RapidFuzz default preprocessing and token set ratio on display names keyed by record name. No results allow continued search. A single result always stops, even below threshold. With several results, a top score above 80 stops search but a tie at the top returns no party. Otherwise continue.

**Conditions**

- A candidate field was supplied.
- A winning score must strictly exceed 80.

**Edge cases**

- When a party category offers only one candidate name, the search ends at that category even if the score is far below the threshold, so later categories are never tried.
- Only the first two scores are compared for a tie.

**Open questions**

- How closely can a new scorer reproduce preprocessing and tie ordering of the external RapidFuzz dependency?

**Formula**

Return the leading identifier only if its score exceeds 80 and it is the unique leader.

**Evidence** [auto_match_party.py L130–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L130-L140) `AutoMatchbyPartyNameDescription.fuzzy_search_and_return_result`; [auto_match_party.py L142–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/auto_match_party.py#L142-L167) `AutoMatchbyPartyNameDescription.process_fuzzy_result`; [pyproject.toml L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/pyproject.toml#L12-L15) `<module>`

**Tests cited** `TestAutoMatchParty.test_match_by_party_name`, `TestAutoMatchParty.test_match_by_description`, `TestAutoMatchParty.test_skip_match_if_multiple_close_results`

---

<a id="e-acc-bank-168"></a>

### E-ACC-BANK-168 · Transaction pickers

`defaulting` · trigger `client` · applies to Bank Transaction · confidence high

Offer party types from boot party account types, company bank accounts and payment types Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice and Bank Transaction. Exclude cancelled voucher names and scope the statement selector to the changed bank account.

**Conditions**

- Voucher selection excludes document status 2.

**Edge cases**

- The Bank Transaction form sets the `bank_statement` restriction, but the transaction definition has no field of that name, so it has no target.

**Evidence** [bank_transaction.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.js#L4-L36) `<module>`; [bank_transaction.js L46–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.js#L46-L64) `<module>`; [bank_transaction.js L56–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.js#L56-L64) `<module>`

---

<a id="e-acc-bank-169"></a>

### E-ACC-BANK-169 · Form unreconciliation

`state` · trigger `client` · applies to Bank Transaction · confidence high

A clean form with payment rows offers removal of all payment entries and refreshes on completion. Unsaved changes or no children hide this action.

**Conditions**

- The form is clean and has payment entries.

**Edge cases**

- This action only removes the payment rows. It does not cancel vouchers that reconciliation created, unlike the whole-transaction unreconcile request.

**Evidence** [bank_transaction.js L38–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.js#L38-L44) `<module>`; [bank_transaction.py L245–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L245-L249) `BankTransaction.remove_payment_entries`

---

<a id="e-acc-bank-170"></a>

### E-ACC-BANK-170 · List status precedence

`state` · trigger `client` · applies to Bank Transaction · confidence high

Show cancellation in red first. Otherwise use green for nonpositive remaining amounts and orange for positive remainders. The green filter selects exactly zero even though negative amounts also display green.

**Conditions**

- Document status 2 overrides the numeric comparison.

**Evidence** [bank_transaction_list.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_list.js#L4-L14) `<module>`

---

<a id="e-acc-bank-171"></a>

### E-ACC-BANK-171 · Direct file preview

`integration` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction_upload.upload_bank_statement` · applies to Bank Transaction · confidence high

Require transaction creation permission, then read uploaded bytes and use the lowercased filename suffix to choose CSV or XLSX parsing. Return the first row as columns and the remainder as data.

**Conditions**

- A supported upload and header row are needed.

**Refused when**

- Missing create permission blocks parsing.

**Edge cases**

- On the branch that reads a server-side upload path no file name is assigned before the suffix test, so that branch fails.
- A file name ending in neither supported suffix leaves no rows and fails.

**Porting notes**

- The file-path branch leaves the filename unassigned. Unsupported suffixes leave rows undefined and an empty file lacks the indexed header.

**Evidence** [bank_transaction_upload.py L12–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L12-L39) `upload_bank_statement`

---

<a id="e-acc-bank-172"></a>

### E-ACC-BANK-172 · Direct upload mapping

`defaulting` · trigger `called-by:create_bank_entries` · applies to Bank Transaction · confidence high

Resolve the cached bank of the given account. Index its mappings by file field and for each decoded column whose content matches exactly, index the target transaction field by its supplied column position. Later duplicate keys overwrite earlier ones.

**Conditions**

- Unmapped columns are ignored.

**Refused when**

- A bank account whose bank cannot be loaded, for example because none is set, fails before any row is processed.

**Edge cases**

- The column position is taken from the client as `colIndex`; several columns that map to one field leave the last one.

**Evidence** [bank_transaction_upload.py L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L75-L83) `get_header_mapping`; [bank_transaction_upload.py L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L86-L92) `get_bank_mapping`

---

<a id="e-acc-bank-173"></a>

### E-ACC-BANK-173 · Direct row creation

`integration` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction_upload.create_bank_entries` · applies to Bank Transaction · confidence high

POST requires transaction creation and named bank account access before mapping. Skip decoded rows containing only nulls. Apply one-based mapped indices, parse and normalize the date, force the selected bank account, then insert and submit each document. Count successes and log and count caught failures separately.

**Conditions**

- The caller passes both permissions and the row is not entirely null.

**Refused when**

- Missing creation rights block the batch.
- Denied bank account access blocks the batch.
- A document failure is logged and counted while processing continues.

**Porting notes**

- Indexing occurs outside the row exception handler. There is no per-row rollback here.

**Evidence** [bank_transaction_upload.py L42–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L42-L72) `create_bank_entries`

---

<a id="e-acc-bank-174"></a>

### E-ACC-BANK-174 · Append priority

`defaulting` · trigger `before_insert` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

When inserting a transaction rule without a nonzero priority, the system places the rule after the highest priority for its company. An explicit nonzero priority is left unchanged.

**Conditions**

- No truthy priority was supplied.

**Steps**

1. When priority is falsy, read the highest priority in the same company and assign the next integer.
2. Preserve a truthy supplied priority.

**Porting notes**

- Concurrent insertions can receive equal priorities.

**Formula**

Priority = (highest company priority or zero) + 1.

**Evidence** [bank_transaction_rule.py L89–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L89-L101) `BankTransactionRule.before_insert`

---

<a id="e-acc-bank-175"></a>

### E-ACC-BANK-175 · Rule limits

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

The transaction rule validator rejects a minimum greater than the maximum when both limits are present and nonzero. Equal limits pass. A missing or zero limit disables this comparison.

**Conditions**

- Both limits are truthy.

**Refused when**

- An inverted interval prompts for a minimum no greater than the maximum.

**Evidence** [bank_transaction_rule.py L103–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L103-L106) `BankTransactionRule.validate`

**Tests cited** `TestBankTransactionRule.test_validate_min_amount_greater_than_max`

---

<a id="e-acc-bank-176"></a>

### E-ACC-BANK-176 · Payment classification requirements

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

A Payment Entry classification needs the party type, party and party ledger in that order. Other classifications skip this block.

**Conditions**

- The classification is Payment Entry.

**Refused when**

- An absent type prompts for a party type.
- An absent party prompts for a party.
- An absent ledger prompts for the party account.

**Evidence** [bank_transaction_rule.py L108–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L108-L116) `BankTransactionRule.validate`

**Tests cited** `TestBankTransactionRule.test_validate_payment_entry_requires_party_type`, `TestBankTransactionRule.test_validate_payment_entry_requires_party`, `TestBankTransactionRule.test_validate_payment_entry_requires_account`

---

<a id="e-acc-bank-177"></a>

### E-ACC-BANK-177 · Bank classification accounts

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

A Bank Entry with missing mode or Single Account requires the main account. Multiple Accounts requires a populated account table.

**Conditions**

- The classification is Bank Entry and the mode is blank, single or multiple.

**Refused when**

- Missing single ledger prompts for an account.
- Missing multiple rows prompts for account configuration.

**Evidence** [bank_transaction_rule.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L118-L124) `BankTransactionRule.validate`

**Tests cited** `TestBankTransactionRule.test_validate_bank_entry_single_requires_account`, `TestBankTransactionRule.test_validate_bank_entry_multiple_requires_accounts`

---

<a id="e-acc-bank-178"></a>

### E-ACC-BANK-178 · Reserve balancing row

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

On a multiple-account bank rule validate each truthy debit and credit expression independently except on the last row, which must leave both amounts empty. Even a one-row list has this restriction.

**Conditions**

- The bank entry uses multiple accounts.

**Refused when**

- Any truthy debit or credit on the last row is refused because the balancing amounts must be empty.

**Evidence** [bank_transaction_rule.py L126–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L126-L137) `BankTransactionRule.validate`

**Tests cited** `TestBankTransactionRule.test_validate_bank_entry_multiple_last_row_must_not_have_debit_or_credit`, `TestBankTransactionRule.test_validate_bank_entry_multiple_valid_amount_formulas`, `TestBankTransactionRule.test_validate_bank_entry_multiple_invalid_amount_formulas`

---

<a id="e-acc-bank-179"></a>

### E-ACC-BANK-179 · Formula vocabulary

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Accept absent values and trimmed signed decimal numbers with optional leading minus and digits on both sides of any point. For other input reject double asterisks and double slashes, then scan every character as whitespace, `transaction_amount`, unsigned decimal, arithmetic operator including remainder and caret, or parentheses. Require equal counts of opening and closing parentheses.

**Conditions**

- The expression is present and is not a plain number.

**Refused when**

- Double asterisk or double slash causes a formula error.
- Unknown tokens or unequal parenthesis counts cause a formula error.

**Evidence** [bank_transaction_rule.py L31–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L31-L43) `validate_amount_formula`; [bank_transaction_rule.py L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L20-L28) `_is_expr_eval_formula`; [bank_transaction_rule.py L13–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L13-L16) `<module>`

**Tests cited** `TestBankTransactionRule.test_validate_bank_entry_multiple_valid_amount_formulas`, `TestBankTransactionRule.test_validate_bank_entry_multiple_invalid_amount_formulas`

---

<a id="e-acc-bank-180"></a>

### E-ACC-BANK-180 · Trial amount calculation

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

For a token-checked expression translate caret to exponentiation and evaluate in the restricted evaluator with `transaction_amount` equal to 1. Accept only integer or floating results. This trial does not determine an actual voucher amount.

**Conditions**

- The expression reached trial evaluation.

**Refused when**

- Evaluation failure identifies an invalid amount expression.
- A nonnumeric result also causes a formula error.

**Edge cases**

- A formula that divides by zero when the trial amount is 1 is rejected although it may be valid for other amounts.
- A formula whose parentheses are balanced in number but wrongly ordered fails here.

**Evidence** [bank_transaction_rule.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L45-L54) `validate_amount_formula`

**Tests cited** `TestBankTransactionRule.test_validate_bank_entry_multiple_valid_amount_formulas`, `TestBankTransactionRule.test_validate_bank_entry_multiple_invalid_amount_formulas`

---

<a id="e-acc-bank-181"></a>

### E-ACC-BANK-181 · Compile patterns

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

The rule validator attempts to compile each description condition that uses Regex matching. A compilation failure blocks the rule. Conditions using other comparisons skip this check.

**Conditions**

- The description check is Regex.

**Refused when**

- A pattern compilation error is reported as an invalid regular expression.

**Evidence** [bank_transaction_rule.py L139–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L139-L145) `BankTransactionRule.validate`

**Tests cited** `TestBankTransactionRule.test_validate_invalid_regex`

---

<a id="e-acc-bank-182"></a>

### E-ACC-BANK-182 · Rule account company

`validation` · trigger `validate` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence medium

When `bank_entry_type` is Single Account the company of the rule's `account` must equal the rule's company; when it is Multiple Accounts every row account must. The checks depend only on `bank_entry_type`, not on `classify_as`. The field has no declared default, but the framework fills an empty select field of a new document with its first option, Single Account, so Payment Entry and Transfer rules are checked too. A Transfer rule saved without an account therefore fails this check, although no other server check requires its account.

**Conditions**

- `bank_entry_type` is one of the two options.

**Refused when**

- A single account of another company, or an empty one, is refused as a company mismatch.
- Any row account of another company is refused as a company mismatch.

**Open questions**

- The exact refusal for an empty account depends on the framework lookup of a missing name and was not run.

**Evidence** [bank_transaction_rule.py L147–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L147-L156) `BankTransactionRule.validate`; [document.py L1369–1371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1369-L1371) `Document._set_defaults`; [create_new.py L117–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L117-L118) `get_static_default_value`; [bank_transaction_rule.json L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L125-L130) `<module>`; [RuleForm.tsx L311–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/BankReconciliation/Rules/RuleForm.tsx#L311-L319) `<module>`

---

<a id="e-acc-bank-183"></a>

### E-ACC-BANK-183 · Disconnect deleted rules

`state` · trigger `on_trash` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Attempt to null every transaction’s `matched_transaction_rule` pointing to the deleted rule. Suppress any exception and leave evaluation flags untouched.

**Conditions**

- Only matching links are targeted.

**Evidence** [bank_transaction_rule.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L158-L167) `BankTransactionRule.on_trash`

---

<a id="e-acc-bank-184"></a>

### E-ACC-BANK-184 · Compact rule priorities

`state` · trigger `after_delete` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

After deletion retrieve remaining rules in this company by increasing priority and rewrite consecutive priorities starting at one.

**Conditions**

- Only other names in the same company participate.

**Formula**

Priority = zero-based position + 1.

**Evidence** [bank_transaction_rule.py L169–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L169-L179) `BankTransactionRule.after_delete`

---

<a id="e-acc-bank-185"></a>

### E-ACC-BANK-185 · Classify direction and amount

`calculation` · trigger `called-by:_run_rule_evaluation` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Reject company mismatch. A Withdrawal rule excludes a zero withdrawal and a Deposit rule excludes a zero deposit. Compare the withdrawal when truthy, otherwise the deposit, with each truthy amount bound inclusively. Zero disables that bound.

**Conditions**

- Companies match, the selected side is nonzero when constrained and enabled limits are satisfied.

**Formula**

Minimum ≤ chosen amount ≤ maximum for active bounds.

**Evidence** [bank_transaction_rule.py L181–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L181-L204) `BankTransactionRule.evaluate_rule`

**Tests cited** `TestBankTransactionRule.test_evaluate_rule_company_mismatch`, `TestBankTransactionRule.test_evaluate_rule_withdrawal_type`, `TestBankTransactionRule.test_evaluate_rule_deposit_type`, `TestBankTransactionRule.test_evaluate_rule_min_max_amount`

---

<a id="e-acc-bank-186"></a>

### E-ACC-BANK-186 · Alternative description conditions

`calculation` · trigger `called-by:_run_rule_evaluation` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

After amount screening, test rows in order and accept on the first match. Contains, Starts With and Ends With compare lowercased text and lowercased values, substituting empty strings for missing data. Regex delegates the original pattern or empty string. Exhaustion including an empty list fails.

**Conditions**

- Company, direction and limits have passed.

**Formula**

Description result = logical OR of all matching predicates.

**Evidence** [bank_transaction_rule.py L206–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L206-L227) `BankTransactionRule.evaluate_rule`

**Tests cited** `TestBankTransactionRule.test_evaluate_rule_description_contains`, `TestBankTransactionRule.test_evaluate_rule_description_starts_with`, `TestBankTransactionRule.test_evaluate_rule_description_ends_with`, `TestBankTransactionRule.test_evaluate_rule_description_regex`, `TestBankTransactionRule.test_evaluate_rule_composite_fails_on_description`, `TestBankTransactionRule.test_evaluate_rule_empty_description_rules_returns_false`

---

<a id="e-acc-bank-187"></a>

### E-ACC-BANK-187 · Bounded pattern search

`validation` · trigger `called-by:BankTransactionRule.evaluate_rule` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Search anywhere in the description or empty text without case sensitivity. Limit the search to 0.1 seconds. A timeout logs the rule, pattern and transaction and returns a nonmatch without rejecting the transaction.

**Conditions**

- A regular expression search is requested.

**Evidence** [bank_transaction_rule.py L229–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L229-L246) `BankTransactionRule.matches_description_regex`; [bank_transaction_rule.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L17-L17) `<module>`

**Tests cited** `TestBankTransactionRule.test_evaluate_rule_description_regex`, `TestBankTransactionRule.test_evaluate_rule_description_regex_timeout_is_no_match`

---

<a id="e-acc-bank-188"></a>

### E-ACC-BANK-188 · Hourly evaluation

`automation` · trigger `scheduler:hourly_maintenance` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Hourly maintenance runs ordinary rule evaluation directly when enabled. Otherwise the job leaves transactions untouched.

**Conditions**

- The automatic rule switch is enabled.

**Settings**

- Accounts Settings `automatically_run_rules_on_unreconciled_transactions` controls the run; its default is 1 (on).

**Evidence** [bank_transaction_rule.py L249–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L249-L255) `scheduler_run_rule_evaluation`; [hooks.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L566) `<module>`; [accounts_settings.json L745–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L745-L751) `<module>`

---

<a id="e-acc-bank-189"></a>

### E-ACC-BANK-189 · Queue rule evaluation

`automation` · trigger `api:erpnext.accounts.doctype.bank_transaction_rule.bank_transaction_rule.run_rule_evaluation` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

POST requires Bank Transaction write rights. Enqueue an evaluation job deduplicated by `bank_transaction_rule_evaluation` with a separate forced suffix when `force_evaluate` is true. Ordinary evaluation is the default.

**Conditions**

- Transaction write access is required and the mode determines the job identity.

**Refused when**

- Missing write permission denies the request.

**Evidence** [bank_transaction_rule.py L258–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L258-L272) `run_rule_evaluation`

**Tests cited** `TestBankTransactionRule.test_run_rule_evaluation_is_deduplicated`

---

<a id="e-acc-bank-190"></a>

### E-ACC-BANK-190 · Evaluation population

`automation` · trigger `called-by:run_rule_evaluation, called-by:scheduler_run_rule_evaluation` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Load rule names across companies in ascending priority. With no rules stop. Select only submitted Unreconciled transactions, ordinarily requiring `is_rule_evaluated` to be zero. Forced mode drops just that requirement. If any qualify, load the rule documents once.

**Conditions**

- Rules exist and submitted unreconciled rows meet the evaluation flag or forced mode.

**Evidence** [bank_transaction_rule.py L275–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L275-L313) `_run_rule_evaluation`; [bank_transaction_rule.py L254–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L254-L255) `scheduler_run_rule_evaluation`

---

<a id="e-acc-bank-191"></a>

### E-ACC-BANK-191 · Record first classification

`state` · trigger `called-by:run_rule_evaluation, called-by:scheduler_run_rule_evaluation` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

Rule evaluation stores the first matching rule on each selected transaction and clears the link when no rule matches. It marks the transaction as evaluated in either case and does not create a voucher.

**Conditions**

- A selected transaction is being evaluated.

**Steps**

1. For each selected transaction stop at the first matching rule.
2. Directly persist its name or null if none matched and mark the transaction evaluated in either case.
3. This pass creates no voucher.

**Edge cases**

- A forced run clears an earlier rule link when no rule matches any more.
- With no rules at all nothing is changed, so earlier links and evaluation flags remain.

**Porting notes**

- Work can grow as the product of transaction and rule counts.

**Evidence** [bank_transaction_rule.py L315–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L315-L328) `_run_rule_evaluation`; [bank_transaction_rule.py L281–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L281-L284) `_run_rule_evaluation`; [bank_transaction_rule.py L255–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L255-L255) `scheduler_run_rule_evaluation`

---

<a id="e-acc-bank-192"></a>

### E-ACC-BANK-192 · Rule account picker

`defaulting` · trigger `client` · applies to Bank Transaction Rule, Bank Transaction Rule Accounts, Bank Transaction Rule Description Conditions · confidence high

On refresh scope the main ledger picker to the selected company and direct setup to the banking application.

**Evidence** [bank_transaction_rule.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.js#L4-L19) `<module>`

---

<a id="e-acc-bank-193"></a>

### E-ACC-BANK-193 · List statement transactions

`integration` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_bank_transactions` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Validate the date range then list submitted transactions on the given bank account by ascending date with each supplied bound inclusive. Require positive unallocated amount unless `all_transactions` is true. Include identity, day, cash flows, currency, description, type, account, company, allocated and remaining amounts, reference, party pair, status and matched rule.

**Conditions**

- The account and submitted status match.
- Each provided date bound applies and the positive balance restriction defaults on.

**Evidence** [bank_reconciliation_tool.py L60–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L60-L102) `get_bank_transactions`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_get_bank_transactions_excludes_dates_after_to_date`, `TestBankReconciliationTool.test_rejects_reversed_date_ranges`

---

<a id="e-acc-bank-194"></a>

### E-ACC-BANK-194 · Estimated cleared balance

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_account_balance` · applies to Bank Reconciliation Tool, Bank Transaction · confidence medium

Require read access to the bank account and resolve its ledger. Request reconciliation statement entries through the cutoff for the supplied company including sales payments. Sum numeric debits and credits separately and adjust the system ledger balance at the cutoff with those sums and the early-clearance adjustment.

**Conditions**

- The bank account is readable.

**Refused when**

- Lack of bank account read permission denies the balance.

**Open questions**

- Which additional adjustment hooks will be installed?

**Formula**

Estimate = system balance − total outstanding debits + total outstanding credits + amounts cleared before system posting.

**Evidence** [bank_reconciliation_tool.py L105–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L105-L131) `get_account_balance`

---

<a id="e-acc-bank-195"></a>

### E-ACC-BANK-195 · Outstanding journals and payments

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_account_balance` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The statement hook combines rows by posting day. For the selected company and ledger take submitted items posted through cutoff with null clearance or clearance after cutoff. Journals require opening flag null or No and blank or null finance book here. Use journal child amounts in ledger currency. For payments count after-tax receipts to the ledger as debit and after-tax payments from it as credit.

**Conditions**

- Company and account match and posting is on or before cutoff.
- Clearance is absent or later and journal opening and book filters hold.

**Formula**

Contribution to estimate = credit − debit for each outstanding row.

**Evidence** [bank_reconciliation_tool.py L109–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L109-L119) `get_account_balance`; [bank_reconciliation_statement.py L119–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L119-L209) `<module>`; [bank_reconciliation_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L355-L360) `get_finance_book_condition`

---

<a id="e-acc-bank-196"></a>

### E-ACC-BANK-196 · Outstanding invoice payments

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_account_balance` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Include submitted paid purchases and sales payment rows on the ledger and company posted by cutoff but cleared later or still undated. Use base amounts if the bank currency equals company currency and ordinary amounts otherwise. Sales payment amounts are debits, negative purchase amounts become absolute debits and positive purchases are credits.

**Conditions**

- The invoice is submitted, company and account match and date conditions hold.
- Purchases must be paid and sales payments are enabled.

**Formula**

Contribution = signed purchase amount minus sales payment amount.

**Evidence** [bank_reconciliation_tool.py L109–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L109-L119) `get_account_balance`; [bank_reconciliation_statement.py L212–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L212-L274) `<module>`; [bank_reconciliation_statement.py L363–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L363-L367) `get_amount_in_bank_currency`

---

<a id="e-acc-bank-197"></a>

### E-ACC-BANK-197 · Early clearance adjustment

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_account_balance` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The balance estimate adds an adjustment for items the bank has cleared by the cutoff although they are posted after it. All adjustment hook results are summed, an empty result counting as zero. The ERPNext hook takes submitted records of the company on the ledger with posting date later than the cutoff and clearance date on or before it: journal entries (opening flag null or No, no finance book), payment entries and paid purchase invoices. Sales invoice payments are not part of this adjustment, although they are part of the outstanding items. Purchase amounts use the base paid amount when the bank ledger is in company currency and the paid amount otherwise.

**Conditions**

- Posting is strictly later and clearance no later than cutoff.
- The ledger, company, submission and type-specific criteria hold.

**Edge cases**

- A point-of-sale payment cleared before its invoice posting date is not added by the ERPNext hook.

**Formula**

Adjustment = journal account-currency debits − journal credits + after-tax received amounts where the ledger receives − after-tax paid amounts where it pays − signed paid purchase amounts.

**Evidence** [bank_reconciliation_tool.py L109–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L109-L131) `get_account_balance`; [bank_reconciliation_statement.py L277–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L277-L367) `<module>`

---

<a id="e-acc-bank-198"></a>

### E-ACC-BANK-198 · Edit transaction reference

`state` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.update_bank_transaction` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST replaces the named transaction’s reference and party type and name, clearing omitted optional party values. Save and return the first matching database record with day, amounts, currency, description, name, account, company, remainder, reference and party fields.

**Evidence** [bank_reconciliation_tool.py L134–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L134-L164) `update_bank_transaction`

---

<a id="e-acc-bank-199"></a>

### E-ACC-BANK-199 · Older items

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_older_unreconciled_transactions` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

GET counts submitted transactions for the bank account strictly before the start day with positive remainder. If positive, separately fetch the earliest such date. Otherwise return zero and null.

**Conditions**

- The account matches, the transaction is submitted and earlier and its remainder is positive.

**Porting notes**

- A positive database count assumes the list query returns at least one visible row.

**Formula**

Count = number of qualifying records. Oldest day = minimum qualifying date.

**Evidence** [bank_reconciliation_tool.py L443–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L443-L473) `get_older_unreconciled_transactions`

---

<a id="e-acc-bank-200"></a>

### E-ACC-BANK-200 · Set one clearance date

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.update_clearance_date` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST normalizes blank to null and requires Bank Clearance write rights, a registered type, a nonempty writable voucher name and a readable ledger. Run shared clearance validation, then directly write the date to matching nonzero payment rows on the ledger for a sales invoice or to the voucher otherwise. This setter still writes after unchanged-date validation returns.

**Conditions**

- Permission and registration checks pass and manual date validation succeeds.
- Sales invoice children must match parent and ledger and have nonzero amount.

**Refused when**

- Missing tool write permission denies the operation.
- An unsupported type is rejected as ineligible for clearance.
- An empty or unauthorized voucher identifier causes permission denial.
- An unreadable account blocks the change.

**Evidence** [bank_reconciliation_tool.py L476–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L476-L513) `update_clearance_date`

**Tests cited** `TestBankReconciliationTool.test_update_clearance_date_validates_dates_and_reconciliation`, `TestBankReconciliationTool.test_update_clearance_date_refuses_voucher_outside_cost_center_fence`

---

<a id="e-acc-bank-201"></a>

### E-ACC-BANK-201 · Remove voucher clearance

`state` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.clear_clearing_date` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST requires tool write rights and a registered voucher type. Validate a null date without ledger restriction. Clear all nonzero payment rows for a sales invoice or directly reset the voucher date using its document setter.

**Conditions**

- The type is registered and shared clearance validation passes.
- Only nonzero invoice payments participate.

**Refused when**

- Missing tool write permission denies the operation.
- An unregistered type is rejected as invalid.

**Evidence** [bank_reconciliation_tool.py L516–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L516-L538) `clear_clearing_date`

**Tests cited** `TestBankReconciliationTool.test_clear_clearing_date_on_pos_payments`, `TestBankReconciliationTool.test_clear_clearing_date_preserves_reconciliation`

---

<a id="e-acc-bank-202"></a>

### E-ACC-BANK-202 · Authorize voucher creation

`permission` · trigger `called-by:require_party_permission` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Convert transaction identifiers to text and require a nonempty writable bank transaction for each. Convert supplied parties to text. A blank party skips the party gate. Otherwise require a registered Party Type and access to that party, using select for select-only users and read otherwise. For journals supplied as rows check each row and for bulk payments check the shared party after screening all names.

**Conditions**

- Each transaction must be writable.
- Party checks run for nonempty parties.

**Refused when**

- A missing or nonwritable transaction is denied.
- An unknown party type is denied.
- Lack of the applicable party permission causes a generic permission denial.

**Evidence** [bank_reconciliation_tool.py L167–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L167-L188) `create_journal_entry_bts`; [bank_reconciliation_tool.py L361–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L361-L383) `create_payment_entry_bts`; [bank_reconciliation_tool.py L808–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L808-L816) `create_bank_entry_and_reconcile`; [bank_reconciliation_tool.py L913–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L913-L922) `create_bulk_payment_entry_and_reconcile`; [bank_reconciliation_tool.py L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1013-L1020) `create_payment_entry_and_reconcile`; [__init__.py L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L204-L213) `require_party_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestBankReconciliationTool.test_create_journal_entry_bts_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_journal_entry_bts_refuses_party_outside_customer_fence`, `TestBankReconciliationTool.test_create_payment_entry_bts_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_payment_entry_bts_refuses_party_outside_customer_fence`, `TestBankReconciliationTool.test_create_bank_entry_and_reconcile_refuses_party_outside_customer_fence`, `TestBankReconciliationTool.test_create_bulk_payment_entry_and_reconcile_refuses_party_outside_customer_fence`

---

<a id="e-acc-bank-203"></a>

### E-ACC-BANK-203 · Journal counterpart

`validation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_journal_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The journal creation endpoint reads the transaction flows and bank ledger. It requires a second ledger and for Receivable or Payable also requires both party type and party. Other ledger types bypass that extra requirement.

**Conditions**

- The caller passed transaction and party authorization.
- Party completeness applies to Receivable or Payable.

**Refused when**

- An absent second account prompts for a ledger.
- An incomplete party pair prompts for both values on the selected ledger.

**Evidence** [bank_reconciliation_tool.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L190-L207) `create_journal_entry_bts`

**Tests cited** `TestBankReconciliationTool.test_create_journal_entry_bts_refuses_party_outside_customer_fence`

---

<a id="e-acc-bank-204"></a>

### E-ACC-BANK-204 · Journal currency basis

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_journal_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The journal takes the company of the bank ledger and puts that company’s default cost center on both rows. It is marked multi-currency if the currency of either ledger or of the statement line differs from the company currency. In that case each absolute flow is multiplied by the rate from the statement currency to the company currency for the posting date; the product is not rounded at this step, and this rate is not checked for being missing or zero. Otherwise the signed statement amounts are used unchanged. The full deposit and withdrawal are used even when the line is partly allocated.

**Conditions**

- Any currency difference triggers conversion.

**Edge cases**

- When the bank ledger is in a foreign currency its row keeps the statement figures as ledger amounts and takes the posting-date rate of the ledger currency, which is also not checked for being missing.
- A zero rate for the statement currency makes both converted flows zero.

**Formula**

Base inflow and outflow = respective absolute flows × rate in multi-currency mode, otherwise original flows.

**Evidence** [bank_reconciliation_tool.py L209–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L209-L250) `create_journal_entry_bts`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

**Tests cited** `TestBankReconciliationTool.test_journal_entry_bts_rounds_the_foreign_amount`

---

<a id="e-acc-bank-205"></a>

### E-ACC-BANK-205 · Require counter-currency rate

`validation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_journal_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

If the second ledger uses foreign currency obtain its posting-day rate to company currency. A falsy rate blocks the journal in either provider mode.

**Conditions**

- The second currency differs and the rate lookup returned no usable value.

**Settings**

- Currency Exchange Settings `disabled` selects the missing-rate guidance.

**Refused when**

- With live retrieval disabled the user must add a manual rate or enable retrieval.
- Otherwise validation stops after the exchange service’s failure notice.

**Evidence** [bank_reconciliation_tool.py L252–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L252-L267) `create_journal_entry_bts`

**Tests cited** `TestBankReconciliationTool.test_journal_entry_bts_needs_an_exchange_rate`

---

<a id="e-acc-bank-206"></a>

### E-ACC-BANK-206 · Rounded foreign journal counterpart

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_journal_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Divide base deposit and withdrawal by the foreign rate and round both to the counter-currency precision of Journal Entry Account `credit_in_account_currency`. When either rounded result is nonzero recompute the rate to recover the base total. Otherwise keep the lookup rate. A domestic counterpart takes base figures and unit rate.

**Conditions**

- A foreign counterpart has a usable rate or the ledger is domestic.

**Formula**

Foreign credit = round(base deposit ÷ rate). Foreign debit = round(base withdrawal ÷ rate). Revised rate = sum of base flows divided by sum of rounded flows.

**Evidence** [bank_reconciliation_tool.py L269–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L269-L296) `create_journal_entry_bts`

**Tests cited** `TestBankReconciliationTool.test_journal_entry_bts_rounds_the_foreign_amount`

---

<a id="e-acc-bank-207"></a>

### E-ACC-BANK-207 · Journal creation and edit mode

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_journal_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The generated journal has the counterpart row (with `party_type` and `party`) first and the bank ledger row second, and the bank row also carries the statement `bank_account`. A foreign-currency bank ledger keeps the statement amounts as ledger amounts with its posting-date rate, while a company-currency bank ledger uses the converted amounts with unit rate. The header takes `voucher_type` from `entry_type`, the company, posting date, cheque number and date from the reference number and date, and the mode of payment, and is flagged multi-currency when applicable. If `allow_edit` is truthy the unsaved journal is returned and nothing is written. Otherwise it is inserted, submitted and reconciled as a newly created voucher for the positive deposit, or else the withdrawal, not for the unallocated remainder.

**Conditions**

- Creation checks pass.
- Only non-edit mode posts and reconciles.

**Refused when**

- A fully reconciled transaction is refused when the new journal is being reconciled.

**Edge cases**

- No explicit check of the transaction status or remaining amount precedes the insert; for a fully reconciled line the later reconciliation step refuses, which relies on the request being rolled back to discard the submitted journal.
- On insert the journal recomputes each row’s company amount as ledger amount times row rate, rounded to the field precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Bank on deposit or counter ledger on withdrawal | Counter ledger on deposit or bank on withdrawal | Full flows with separate company and ledger amounts | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L223–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L223-L241) `create_journal_entry_bts`; [bank_reconciliation_tool.py L298–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L298-L358) `create_journal_entry_bts`; [bank_transaction.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L161-L162) `BankTransaction.add_payment_entries`; [journal_entry.py L1037–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1037-L1038) `JournalEntry.set_amounts_in_company_currency`

**Tests cited** `TestBankReconciliationTool.test_journal_entry_bts_rounds_the_foreign_amount`, `TestBankReconciliationTool.test_create_journal_entry_bts_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_journal_entry_bts_refuses_party_outside_customer_fence`

---

<a id="e-acc-bank-208"></a>

### E-ACC-BANK-208 · Resolve payment party ledger

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_payment_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Use the bank ledger company. Without a customer or supplier identifier use the corresponding company receivable or payable. Otherwise try the party’s company row, then for customers and suppliers their group and company default. An existing party ledger currency overrides a missing or different-currency account through the historical ledger lookup. Finally try the company default for the party account type. Require select for select-only users or read on a found account.

**Conditions**

- The bank ledger resolves to a company.
- Group fallback is limited to customers and suppliers.
- The advance option is not requested.

**Refused when**

- Missing party type prompts for a type.
- Missing company prompts for a company.
- An inaccessible ledger causes a permission error.

**Evidence** [bank_reconciliation_tool.py L385–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L385-L397) `create_payment_entry_bts`; [party.py L503–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L576) `<module>`; [party.py L596–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L596-L610) `get_party_account_from_settings`

**Tests cited** `TestBankReconciliationTool.test_create_payment_entry_bts_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_payment_entry_bts_refuses_party_outside_customer_fence`

---

<a id="e-acc-bank-209"></a>

### E-ACC-BANK-209 · Payment creation and edit mode

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_payment_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

A positive deposit produces a Receive payment from the party ledger to the bank ledger, otherwise a Pay from the bank ledger to the party ledger. The bank side amount is the unallocated remainder and the other side starts at zero; exchange rates and the party-side amount are then derived from the bank side ([E-ACC-BANK-219](/kb/rules/e-acc-bank-2/#e-acc-bank-219) and [E-ACC-BANK-220](/kb/rules/e-acc-bank-2/#e-acc-bank-220)). Company, party, reference number and date, posting date, mode of payment, project and cost center are copied, and `company_bank_account`, when supplied, becomes `bank_account`. The payment is validated in every mode. With `allow_edit` truthy the unsaved payment is returned; otherwise it is inserted, submitted and reconciled as newly created for the remainder.

**Conditions**

- Authorization and account resolution succeed.
- Only a falsy `allow_edit` posts and reconciles.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Bank for receipt or party for payment | Party for receipt or bank for payment | Unallocated bank amount and converted party amount | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L392–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L392-L437) `create_payment_entry_bts`; [bank_reconciliation_tool.py L1068–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1068-L1075) `set_multi_currency_amounts`

**Tests cited** `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`

---

<a id="e-acc-bank-210"></a>

### E-ACC-BANK-210 · Bulk internal transfers

`automation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bulk_internal_transfer` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The bulk transfer endpoint checks write access across the entire request before it starts creating transfers. It determines the source and destination for each transaction from the withdrawal amount and returns results in request order.

**Conditions**

- All identifiers are nonempty and writable.
- Positive withdrawal selects the outgoing path.

**Steps**

1. POST normalizes all names to text and checks write access before creating transfers in input order.
2. For a positive withdrawal pay from the transaction ledger to the supplied account, otherwise reverse them.
3. Use transaction date for both dates and the first 140 characters of reference, description or empty string in that priority.
4. Return the individual results.

**Refused when**

- Any empty or unauthorized name denies the batch before processing.

**Evidence** [bank_reconciliation_tool.py L541–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L541-L590) `create_bulk_internal_transfer`

**Tests cited** `TestBankReconciliationTool.test_create_bulk_internal_transfer_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-211"></a>

### E-ACC-BANK-211 · Transfer authorization

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_internal_transfer` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST requires a writable nonempty transaction identifier and the same for any requested mirror after text conversion. Accept only enabled accounting dimension keys plus cost center and project. Use the bank ledger’s company and require select access to the text counterpart, which is the target for positive withdrawals and source otherwise.

**Conditions**

- The primary and optional mirror are writable.
- Supplied dimension keys are authorized and the counterpart can be selected.

**Refused when**

- An invalid primary identifier denies access.
- A supplied invalid mirror denies access.
- A non-dimension key is refused.
- A missing or unselectable counterpart is refused.

**Evidence** [bank_reconciliation_tool.py L593–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L593-L640) `create_internal_transfer`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

**Tests cited** `TestBankReconciliationTool.test_create_bulk_internal_transfer_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_account_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_company_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_non_dimension_fields`

---

<a id="e-acc-bank-212"></a>

### E-ACC-BANK-212 · Submit internal transfer

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_internal_transfer` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The transfer action creates and submits an Internal Transfer payment for the unallocated remainder of the statement line, reconciles it as a voucher created on that line and, when a mirror line is supplied, as a matched voucher on the mirror, for the primary line’s amount. It does not itself check that the remainder is positive, nor that the mirror has the opposite direction, another bank account or an equal amount. The bulk action reaches it once per line with no mirror, no custom remarks and no dimensions.

**Conditions**

- Authorization passes and the direction follows withdrawal positivity.
- A mirror identifier enables the second reconciliation.
- A fully reconciled primary line gives zero amounts, which payment validation refuses ([E-ACC-BANK-375](/kb/rules/e-acc-bank-4/#e-acc-bank-375)).

**Steps**

1. Set both amounts to the remainder, target rate to unity and the company from the bank ledger.
2. Apply posting and reference details, custom remarks only when enabled and supplied dimensions.
3. Force the bank ledger as source on a positive withdrawal, otherwise as destination.
4. Insert and submit the transfer, reconcile as created on the primary and as matched on the optional mirror.
5. Return the primary result and payment.

**Refused when**

- A zero amount is reported as a missing mandatory value and a negative one as not positive.
- A fully reconciled mirror line is refused as already reconciled.
- A transfer from a Bank ledger without reference number and date is refused.

**Edge cases**

- A fully reconciled mirror line is refused when the voucher is added to it, which relies on the request being rolled back to discard the transfer.
- In the bulk action a line with neither reference number nor description gets an empty reference, which payment validation refuses when the source ledger of a transfer is of type Bank ([E-ACC-BANK-378](/kb/rules/e-acc-bank-4/#e-acc-bank-378)).

**Porting notes**

- No currency conversion is implemented here.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Destination ledger | Source ledger | Equal nominal amounts using the primary bank remainder | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L629–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L629-L635) `create_internal_transfer`; [bank_reconciliation_tool.py L642–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L642-L691) `create_internal_transfer`; [bank_reconciliation_tool.py L577–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L577-L586) `create_bulk_internal_transfer`; [bank_transaction.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L161-L162) `BankTransaction.add_payment_entries`; [payment_entry.py L1437–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1437-L1443) `PaymentEntry.validate_transaction_reference`; [payment_entry.py L783–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L783-L789) `PaymentEntry.validate_mandatory`

**Tests cited** `TestBankReconciliationTool.test_create_bulk_internal_transfer_refuses_transaction_outside_company_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_account_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_company_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_non_dimension_fields`

---

<a id="e-acc-bank-213"></a>

### E-ACC-BANK-213 · Bulk journal defaults

`automation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bulk_bank_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST converts and checks all transaction identifiers before processing in order. Use statement day for cheque and posting dates and the first 140 characters of reference, description or blank as cheque number. Send the description as remark and use Credit Card Entry for a card, Bank Entry otherwise. Return each creation result.

**Conditions**

- All transactions are writable and named.

**Settings**

- Bank Account `is_credit_card` selects the journal subtype.

**Refused when**

- Any missing or unauthorized identifier denies the entire request.
- A journal without a cheque number is refused on submission because the cheque date is always set.

**Edge cases**

- The journal of a line with neither reference number nor description has an empty cheque number, which a Bank Entry refuses on submission; a Credit Card Entry has no such requirement unless a cheque date is given without a number, and this path always gives the statement day as cheque date, so it is refused too.
- The lines are processed one by one without a per-line recovery, so one refusal stops the whole request.

**Evidence** [bank_reconciliation_tool.py L694–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L694-L739) `create_bulk_bank_entry_and_reconcile`; [bank_reconciliation_tool.py L779–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L779-L791) `create_bulk_bank_entry_and_reconcile`; [journal_entry.py L683–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L692) `JournalEntry.validate_cheque_info`

**Tests cited** `TestBankReconciliationTool.test_create_bulk_bank_entry_and_reconcile_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-214"></a>

### E-ACC-BANK-214 · Bulk journal sides

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bulk_bank_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For a positive withdrawal the bulk bank entry credits the bank ledger and debits the supplied account; otherwise it debits the bank ledger and credits the supplied account. The amount is the line’s `unallocated_amount`, not its full deposit or withdrawal. The bank row comes first with its `bank_account` link and equal account-currency and company-currency figures; the counter row carries only company-currency figures, which the single creation step copies into its account amounts. No exchange rate, party or multi-currency flag is set.

**Conditions**

- The bulk request passed its name checks.
- A positive withdrawal selects the bank credit branch.

**Refused when**

- A journal with a foreign-currency account is refused without the multi-currency option.
- A receivable or payable row without a party is refused.

**Edge cases**

- A foreign-currency ledger on either row is refused by the journal because the multi-currency option is not set.
- A receivable or payable counter account has no party here and is refused by journal party validation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Counter account on withdrawal or bank otherwise | Bank on withdrawal or counter account otherwise | Transaction remainder without local conversion | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L734–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L734-L785) `create_bulk_bank_entry_and_reconcile`; [journal_entry.py L1018–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1018-L1023) `JournalEntry.validate_multi_currency`; [journal_entry.py L644–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L644-L652) `JournalEntry.validate_party`

**Tests cited** `TestBankReconciliationTool.test_create_bulk_bank_entry_and_reconcile_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-215"></a>

### E-ACC-BANK-215 · Compose user journal

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bank_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Use bank ledger company, supplied dates, cheque, remark and voucher type defaulting to Bank Entry. For each row seed account currency values from debit and credit, include party type when a party exists, then overlay all supplied row fields. Finally retain the supplied cost center or default it for Profit and Loss accounts only. Separate `dimensions` input is initialized but never merged here.

**Conditions**

- Transaction and row party checks pass.
- Only missing cost centers on Profit and Loss accounts default.

**Evidence** [bank_reconciliation_tool.py L794–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L794-L807) `create_bank_entry_and_reconcile`; [bank_reconciliation_tool.py L818–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L818-L872) `create_bank_entry_and_reconcile`

**Tests cited** `TestBankReconciliationTool.test_create_bank_entry_and_reconcile_refuses_party_outside_customer_fence`, `TestBankReconciliationTool.test_create_bulk_bank_entry_and_reconcile_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-216"></a>

### E-ACC-BANK-216 · Submit user journal

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bank_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The user journal action inserts and submits the composed journal, then reconciles it as a newly created voucher with the positive deposit, or otherwise the withdrawal, as nominal amount, and returns both the transaction and the journal. The action does not itself check that the supplied rows include the statement’s bank ledger or match the line amount. Allocation later refuses a journal that does not affect that ledger or whose net on it is not positive.

**Conditions**

- The journal was composed and submission succeeds.

**Refused when**

- A journal that does not affect the bank ledger of the line is refused.
- A journal whose amount on the bank ledger is zero or negative is refused.
- A fully reconciled transaction is refused.

**Edge cases**

- A fully allocated line is refused only at the reconciliation step, which relies on the request being rolled back to discard the submitted journal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplied debit rows | Supplied credit rows | Caller amounts, with account amounts initially equal to base amounts unless overridden | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L857–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L857-L899) `create_bank_entry_and_reconcile`; [bank_transaction.py L454–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L454-L467) `get_clearance_details`; [bank_transaction.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L161-L162) `BankTransaction.add_payment_entries`

**Tests cited** `TestBankReconciliationTool.test_create_bank_entry_and_reconcile_refuses_party_outside_customer_fence`, `TestBankReconciliationTool.test_create_bulk_bank_entry_and_reconcile_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-217"></a>

### E-ACC-BANK-217 · Bulk party payments

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_bulk_payment_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The bulk payment endpoint uses the same party account for all authorized statement transactions. It creates an outgoing payment for each positive withdrawal and an incoming payment otherwise, then returns each transaction with its reconciled payment.

**Conditions**

- All names and the shared party passed authorization.
- Withdrawal must be positive for Pay.

**Steps**

1. After authorization process in order, paying from the bank ledger to the shared party account for positive withdrawals and receiving in reverse otherwise.
2. Copy company, bank, party and mode, initialize both amounts to the remainder, use statement day for both dates and truncate reference or description or blank to 140 characters.
3. Convert amounts, insert and submit, reconcile as created using the paid amount and return each transaction and payment pair.

**Refused when**

- A zero amount is refused as a missing mandatory value.
- A Bank ledger on the bank side without reference number and date is refused.

**Edge cases**

- The payment company is the company stored on the statement line, and nothing here checks that the line still has an unallocated amount; a zero remainder is refused by payment validation.
- A line without reference number and description gets an empty reference, which payment validation refuses when the bank side account is of type Bank.
- The lines are processed one by one without per-line recovery, so one refusal stops the whole request.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Destination account | Source account | Bank remainder and converted party amount | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L902–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L902-L912) `create_bulk_payment_entry_and_reconcile`; [bank_reconciliation_tool.py L924–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L924-L1005) `create_bulk_payment_entry_and_reconcile`; [payment_entry.py L783–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L783-L789) `PaymentEntry.validate_mandatory`; [payment_entry.py L1437–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1437-L1443) `PaymentEntry.validate_transaction_reference`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_bulk_pay_converts_and_balances`

---

<a id="e-acc-bank-218"></a>

### E-ACC-BANK-218 · Submit supplied payment

`posting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.create_payment_entry_and_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The action builds a Payment Entry from the supplied fields, forcing the document type to Payment Entry. It then replaces the two ledger currencies and exchange rates with system values and, for Receive or Pay, recomputes the party side amount from the bank side amount, so caller values for these are overwritten. It inserts and submits the payment, reconciles it to the authorized statement line as newly created with `paid_amount`, and returns both records. Accounts, amounts, dates and company are not compared with the statement line here.

**Conditions**

- The transaction and party are authorized.

**Steps**

1. Use the supplied payment fields but force Payment Entry as the document type.
2. Apply currency conversion, insert and submit, then reconcile as newly created with paid amount and return both the transaction and payment.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payment destination | Payment source | Caller bank amount with derived party amount for Pay or Receive | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L1008–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1008-L1012) `create_payment_entry_and_reconcile`; [bank_reconciliation_tool.py L1022–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1022-L1048) `create_payment_entry_and_reconcile`; [bank_reconciliation_tool.py L1054–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1054-L1075) `set_multi_currency_amounts`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_create_payment_entry_and_reconcile_refuses_party_outside_customer_fence`

---

<a id="e-acc-bank-219"></a>

### E-ACC-BANK-219 · Payment exchange rates

`defaulting` · trigger `called-by:create_payment_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Fetch company currency and both ledger currencies from cache. Set each side’s rate independently to unity for company currency or the rate from that side to company currency on posting day.

**Conditions**

- Only foreign sides require rate retrieval.

**Evidence** [bank_reconciliation_tool.py L1051–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1051-L1066) `set_multi_currency_amounts`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_bulk_pay_converts_and_balances`

---

<a id="e-acc-bank-220"></a>

### E-ACC-BANK-220 · Hold bank amount fixed

`calculation` · trigger `called-by:create_payment_entry_bts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For Receive with a truthy source rate recompute paid amount at its own precision. For Pay with a truthy target rate recompute received amount at its own precision. Other types and missing divisors leave the opposite amount untouched.

**Conditions**

- The payment is Receive with source rate or Pay with target rate.

**Formula**

Receive paid = round(received × target rate ÷ source rate). Pay received = round(paid × source rate ÷ target rate).

**Evidence** [bank_reconciliation_tool.py L1068–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1068-L1075) `set_multi_currency_amounts`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`

---

<a id="e-acc-bank-221"></a>

### E-ACC-BANK-221 · Payment conversion residual

`calculation` · trigger `called-by:PaymentEntry.set_amounts` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The payment amount routine keeps only the first exchange gain or loss deduction row and removes it too when the difference is zero. Otherwise it writes the difference into that row, creating a flagged row with the company exchange account and cost center when none exists. When either company default is missing, a draft gets a warning, no row is added and processing continues, while during submission the same condition raises an error.

**Conditions**

- The payment amount routine runs.
- A new deduction requires a nonzero residual and no existing flagged row.

**Settings**

- Company `exchange_gain_loss_account` and `cost_center` supply the new deduction.

**Refused when**

- A payment being submitted that needs a new deduction row is refused if the company lacks `exchange_gain_loss_account` or `cost_center`.

**Formula**

Residual = base paid minus base received rounded to deduction amount precision.

**Evidence** [bank_reconciliation_tool.py L1068–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1068-L1075) `set_multi_currency_amounts`; [payment_entry.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1183) `PaymentEntry.set_amounts`; [payment_entry.py L1330–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1376) `PaymentEntry.set_exchange_gain_loss`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`

---

<a id="e-acc-bank-222"></a>

### E-ACC-BANK-222 · Unique transfer suggestion

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.search_for_transfer_transaction` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

GET looks for a submitted Unreconciled transaction of the same company on another bank account, with exactly swapped deposit and withdrawal in an inclusive symmetric day window. Return identity, reference, description, currency, amounts, date, bank account and ledger only for exactly one candidate. Zero or multiple matches return null.

**Conditions**

- Company, status, submission, different account, opposite amounts and window all match.
- Exactly one result is required.

**Settings**

- Accounts Settings `transfer_match_days` defaults to 3 only when null. Zero requires the same day.

**Evidence** [bank_reconciliation_tool.py L1078–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1078-L1134) `search_for_transfer_transaction`

---

<a id="e-acc-bank-223"></a>

### E-ACC-BANK-223 · Choose automatic workload

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.auto_reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST requires a readable nonempty bank account and validates the chosen date range. List submitted positive-remainder transactions for the account without passing those date limits to the listing and keep only writable transactions. The supplied dates travel to matching instead.

**Conditions**

- The account is readable and transaction write access is checked individually.

**Refused when**

- An empty or unreadable bank account causes a permission denial.

**Evidence** [bank_reconciliation_tool.py L1137–1156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1137-L1156) `auto_reconcile_vouchers`; [bank_reconciliation_tool.py L68–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L68-L78) `get_bank_transactions`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_rejects_reversed_date_ranges`, `TestBankReconciliationTool.test_auto_reconcile_skips_voucher_outside_cost_center_fence`

---

<a id="e-acc-bank-224"></a>

### E-ACC-BANK-224 · Dispatch automatic matches

`automation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.auto_reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

More than 10 writable transactions start long-queue jobs in batches of 1000 and produce a background notice. Otherwise run synchronously. Both paths pass ordinary and reference bounds and the date selector.

**Conditions**

- The count after permission filtering determines the path.

**Evidence** [bank_reconciliation_tool.py L1157–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1157-L1178) `auto_reconcile_vouchers`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_auto_reconcile_skips_voucher_outside_cost_center_fence`

---

<a id="e-acc-bank-225"></a>

### E-ACC-BANK-225 · Automatic selection

`automation` · trigger `called-by:auto_reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Set the automatic reconciliation flag. For each transaction search payments, journals and sales invoices with the requested date filters. Map results to type, name and paid amount, retain writable vouchers and reconcile the entire surviving list. Skip transactions with no matches or no writable matches.

**Conditions**

- A batch is running and at least one writable match is required to reconcile.

**Evidence** [bank_reconciliation_tool.py L1181–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1181-L1218) `start_auto_reconcile`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_auto_reconcile_skips_voucher_outside_cost_center_fence`

---

<a id="e-acc-bank-226"></a>

### E-ACC-BANK-226 · Classify automatic results

`state` · trigger `called-by:auto_reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Track unique transaction names. A Reconciled result counts as complete, otherwise a numeric change in the remainder counts as partial. Unchanged open items count in neither group. Display the batch outcome and reset the automatic flag.

**Conditions**

- The result is fully reconciled or its remainder changed for partial inclusion.

**Porting notes**

- Flag reset is on normal completion without an exception cleanup block.

**Evidence** [bank_reconciliation_tool.py L1218–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1218-L1229) `start_auto_reconcile`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`

---

<a id="e-acc-bank-227"></a>

### E-ACC-BANK-227 · Summarize match outcomes

`calculation` · trigger `called-by:start_auto_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

When neither group contains names show a blue no-match notice. Otherwise use green, showing only nonempty counts with complete results first and a line break after them. Pluralize the partial label only above one.

**Conditions**

- At least one group must be nonempty for green.

**Formula**

Each count equals the length of the respective group.

**Evidence** [bank_reconciliation_tool.py L1232–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1232-L1250) `get_auto_reconcile_message`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile_message_for_no_matches`, `TestBankReconciliationTool.test_auto_reconcile_message_counts_and_pluralizes`

---

<a id="e-acc-bank-228"></a>

### E-ACC-BANK-228 · Reconcile authorized vouchers

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

POST converts the transaction name to text and requires a nonempty writable record. Decode the voucher list, permit registered types plus Bank Transaction and check each text name for write access before forwarding any. Pass through `is_new_voucher` which defaults false.

**Conditions**

- The transaction and all voucher names are nonempty and writable and all types are recognized.

**Refused when**

- A bad transaction identifier denies access.
- An unregistered voucher type is reported as ineligible.
- A blank or unwritable voucher causes permission denial. Unknown records can fail during lookup.

**Evidence** [bank_reconciliation_tool.py L1253–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1253-L1277) `reconcile_vouchers`; [bank_reconciliation_tool.py L1370–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1370-L1371) `get_reconcilable_doctypes`

**Tests cited** `TestBankReconciliationTool.test_reconcile_vouchers_refuses_voucher_outside_cost_center_fence`, `TestBankReconciliationTool.test_reconcile_vouchers_refuses_falsy_and_unknown_voucher_names`, `TestBankReconciliationTool.test_reconcile_vouchers_dict_name_changes_nothing_for_administrator`

---

<a id="e-acc-bank-229"></a>

### E-ACC-BANK-229 · Reconciliation save order

`state` · trigger `called-by:reconcile_vouchers` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The reconciliation routine decodes a text voucher list and loads the bank transaction. It refuses a transaction with no unallocated amount left, then appends each voucher with zero allocation, ignoring any requested amount, marked as Voucher Created for new vouchers and Matched otherwise. It checks duplicate references, allocates, recomputes totals, derives the status, saves and returns the transaction.

**Conditions**

- The list may already be decoded and the created flag defaults false.

**Steps**

1. Reject duplicate references.
2. Allocate the links and recompute totals.
3. Derive status before saving.

**Refused when**

- A transaction whose unallocated amount is zero or less is refused as already fully reconciled.
- The same voucher appearing twice on the transaction is refused.

**Porting notes**

- Saving a submitted transaction runs the after-submission processing again ([E-ACC-BANK-143](/kb/rules/e-acc-bank-2/#e-acc-bank-143)).

**Evidence** [bank_reconciliation_tool.py L1280–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1280-L1292) `_reconcile_vouchers`; [bank_transaction.py L164–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L164-L173) `BankTransaction.add_payment_entries`; [bank_transaction.py L161–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L161-L171) `BankTransaction.add_payment_entries`; [bank_transaction.py L99–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L99-L107) `BankTransaction.validate_duplicate_references`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_reconcile_vouchers_refuses_voucher_outside_cost_center_fence`, `TestBankTransaction.test_reconcile`

---

<a id="e-acc-bank-230"></a>

### E-ACC-BANK-230 · Visible candidate list

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_linked_payments` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Require a nonempty readable transaction name after text conversion. Pass the requested types and dates to matching and return only rows with a document type and readable named voucher. Blank or nonexistent names fail the visibility test silently while preserving prior messages.

**Conditions**

- The transaction is readable.
- Returned vouchers must supply type and pass read permission.

**Refused when**

- Missing or unauthorized transaction names cause permission denial.

**Evidence** [bank_reconciliation_tool.py L1295–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1295-L1324) `get_linked_payments`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`

**Tests cited** `TestBankReconciliationTool.test_get_linked_payments_hides_vouchers_outside_the_fence`, `TestBankReconciliationTool.test_get_linked_payments_drops_rows_without_a_doctype`, `TestBankReconciliationTool.test_get_linked_payments_without_document_types`, `TestBankReconciliationTool.test_get_linked_payments_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-231"></a>

### E-ACC-BANK-231 · Build candidate list

`integration` · trigger `called-by:get_linked_payments` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Validate the chosen date interval and load the transaction. Resolve ledger and company from its bank account, run the selected matching queries and subtract prior allocations on that ledger before returning results.

**Evidence** [bank_reconciliation_tool.py L1327–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1327-L1354) `_get_linked_payments`

**Tests cited** `TestBankReconciliationTool.test_rejects_reversed_date_ranges`, `TestBankReconciliationTool.test_deposit_matches_amount_received_in_bank_account`, `TestBankReconciliationTool.test_withdrawal_matches_amount_paid_from_bank_account`

---

<a id="e-acc-bank-232"></a>

### E-ACC-BANK-232 · Skip unauthorized automatic links

`permission` · trigger `called-by:start_auto_reconcile` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Keep a proposed voucher only when its type is registered or Bank Transaction and its name passes write permission. Skip missing names and nonexistent records without disturbing the message log.

**Conditions**

- The type is eligible and the name is writable.

**Evidence** [bank_reconciliation_tool.py L1357–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1357-L1367) `get_writable_linked_vouchers`; [bank_reconciliation_tool.py L1370–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1370-L1371) `get_reconcilable_doctypes`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile_skips_voucher_outside_cost_center_fence`

---

<a id="e-acc-bank-233"></a>

### E-ACC-BANK-233 · Date interval selection

`validation` · trigger `called-by:get_linked_payments` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

An integer-truthy reference switch replaces both ordinary bounds with the reference bounds for validation. Compare only when both chosen endpoints exist. Equal days pass.

**Conditions**

- Both selected bounds exist and the normalized start is later than the end.

**Refused when**

- A reversed interval reports the affected ordinary or reference pair in the date error.

**Evidence** [bank_reconciliation_tool.py L1374–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1374-L1388) `validate_date_range`

**Tests cited** `TestBankReconciliationTool.test_rejects_reversed_date_ranges`

---

<a id="e-acc-bank-234"></a>

### E-ACC-BANK-234 · Reduce candidate payments

`calculation` · trigger `called-by:_get_linked_payments` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Fetch allocations in one batch keyed by voucher type, name and ledger. For each result subtract its truthy prior total on this ledger from the displayed paid amount. Keep all results in the same order even if the revised figure is zero or negative.

**Conditions**

- A matching voucher and ledger total exists and is truthy, otherwise the amount stays unchanged.

**Edge cases**

- Allocation totals count only submitted bank transactions and are kept per bank ledger.
- A voucher returned in several rows, such as a sales invoice with several payments on the ledger, has the whole allocated total subtracted from each row.
- Exact matching compares the voucher amount before this subtraction with the line remainder.

**Formula**

Revised paid amount = original paid amount − applicable total, with absent total treated as zero.

**Evidence** [bank_reconciliation_tool.py L1391–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1391-L1403) `subtract_allocations`; [bank_reconciliation_tool.py L1406–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1406-L1413) `get_allocated_amount`; [bank_transaction.py L529–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L529-L549) `get_total_allocated_amount`; [bank_reconciliation_tool.py L1745–1747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1745-L1747) `get_si_matching_query`

---

<a id="e-acc-bank-235"></a>

### E-ACC-BANK-235 · Match inputs and ranking

`calculation` · trigger `called-by:_get_linked_payments` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Treat missing document types as empty and enable exact mode only if `exact_match` is present. Pass remainder, reference, party pair and ledger plus Receive for a positive deposit or Pay otherwise. Execute every returned query, concatenate rows and stably sort by descending rank. Empty results return an empty list.

**Conditions**

- The type collection controls exact mode and the deposit sign controls direction.

**Formula**

Final order = decreasing query rank, preserving input order for ties.

**Evidence** [bank_reconciliation_tool.py L1416–1459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1416-L1459) `check_matching`

**Tests cited** `TestBankReconciliationTool.test_get_linked_payments_without_document_types`, `TestBankReconciliationTool.test_deposit_matches_amount_received_in_bank_account`, `TestBankReconciliationTool.test_withdrawal_matches_amount_paid_from_bank_account`, `TestBankTransaction.test_linked_payments`, `TestBankTransaction.test_debit_credit_output`

---

<a id="e-acc-bank-236"></a>

### E-ACC-BANK-236 · Extend matching queries

`integration` · trigger `called-by:check_matching` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Choose `paid_to` for a positive deposit and `paid_from` otherwise. Call every matching hook with ledger, company, transaction, requested types, exact flag, selected side, ordinary dates, reference switch and dates and common filters. Extend in hook order and ignore empty returns.

**Conditions**

- The deposit sign selects the ledger side.

**Edge cases**

- Lending adds loan disbursement candidates for a withdrawal and loan repayment candidates for a deposit when `loan_disbursement` or `loan_repayment` is requested, and HRMS adds expense claim candidates for a withdrawal when `expense_claim` is requested.

**Evidence** [bank_reconciliation_tool.py L1462–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1462-L1499) `get_queries`; [hooks.py L704–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L704-L706) `<module>`; [utils.py L99–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L99-L103) `get_matching_queries`; [utils.py L912–917](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L912-L917) `get_matching_queries`

**Tests cited** `TestBankTransaction.test_matching_loan_repayment`

---

<a id="e-acc-bank-237"></a>

### E-ACC-BANK-237 · Built-in matching families

`integration` · trigger `called-by:get_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The built-in provider looks up the bank ledger currency and builds queries only for the requested type tokens, in this order: `payment_entry`, `journal_entry`, `sales_invoice`, `purchase_invoice` and `bank_transaction`. A sales invoice query is added only for a positive deposit and a purchase invoice query only for a positive withdrawal. Unrequested types contribute nothing.

**Conditions**

- The respective type token must be present.
- Invoice direction guards apply independently.

**Evidence** [bank_reconciliation_tool.py L1502–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1502-L1559) `get_matching_queries`

**Tests cited** `TestBankReconciliationTool.test_get_linked_payments_without_document_types`, `TestBankReconciliationTool.test_deposit_matches_amount_received_in_bank_account`, `TestBankReconciliationTool.test_withdrawal_matches_amount_paid_from_bank_account`

---

<a id="e-acc-bank-238"></a>

### E-ACC-BANK-238 · Opposite statement line

`calculation` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Consider other submitted transactions on this bank account whose status differs from Reconciled. Compare their deposit for a positive withdrawal or their withdrawal otherwise to this remainder. Require equality in exact mode or positivity otherwise. Return the counterpart remainder as paid amount, its day as both dates and its reference, party pair and currency without date filtering.

**Conditions**

- The name differs, account matches, status is eligible, submission is complete and the selected flow passes the mode test.

**Formula**

Rank = 1 plus one each for equal reference, equal selected flow to current remainder, equal remainders and equal party type and non-null party.

**Evidence** [bank_reconciliation_tool.py L1562–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1562-L1603) `get_bt_matching_query`

---

<a id="e-acc-bank-239"></a>

### E-ACC-BANK-239 · Payment candidates

`calculation` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence medium

For a positive deposit use Receive or Internal Transfer on the target ledger, target currency and after-tax received amount. Otherwise use Pay or Internal Transfer on the source ledger, source currency and after-tax paid amount. Require submitted status, null clearance and positive selected amount, replacing positivity with equality to the remainder in exact mode. Filter and order by posting day or by reference day if the integer switch is on, using inclusive bounds. Automatic mode additionally requires reference equality.

**Conditions**

- The side, type, ledger, submitted status, null clearance, active interval and amount test all match.
- The automatic flag must be exactly true to force reference equality.

**Open questions**

- How does the query builder handle absent endpoints in a between predicate?

**Formula**

Rank = 1 plus one for each matching reference, amount equal to remainder and matching non-null party with matching type.

**Evidence** [bank_reconciliation_tool.py L1606–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1606-L1667) `get_pe_matching_query`

**Tests cited** `TestBankReconciliationTool.test_auto_reconcile`, `TestBankReconciliationTool.test_deposit_matches_amount_received_in_bank_account`, `TestBankReconciliationTool.test_withdrawal_matches_amount_paid_from_bank_account`, `TestBankTransaction.test_linked_payments`, `TestBankTransaction.test_debit_credit_output`

---

<a id="e-acc-bank-240"></a>

### E-ACC-BANK-240 · Journal candidates

`calculation` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For submitted journals other than Opening Entry with null clearance, group selected bank ledger rows by journal. Sum account-currency credits on positive withdrawal or debits otherwise. Filter the inner query inclusively and order by posting date or cheque date under reference mode. Automatic mode requires cheque number equal to transaction reference. Return cheque details, payee, row party type, posting date and currency. Require positive total or exact remainder equality in exact mode.

**Conditions**

- The ledger, submission, non-opening status, null clearance, chosen date bounds and amount filter match.
- Only an exactly true automatic flag forces cheque equality.

**Porting notes**

- Ordering inside a subquery need not determine the outer tie order.

**Open questions**

- As for payment candidates, it is not established how the date range condition behaves when an endpoint is absent.

**Formula**

Rank = 1 + indicator of matching cheque number + indicator of total equal to remainder.

**Evidence** [bank_reconciliation_tool.py L1670–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1670-L1734) `get_je_matching_query`

---
