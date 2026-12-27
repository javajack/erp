---
title: "GST returns (part 7): bill of entry and input service distribution"
description: "Customs bill of entry with its posting and pending quantities, and ISD distribution and recipient invoices with apportionment and posting."
sidebar:
  order: 101
---

Everything on this part is [India]. A **bill of entry** records customs duty and import IGST on goods. **ISD** (input service distributor) passes credit on common services from one registration to branch registrations with the same PAN.

## Requirements: bill of entry

### GSTR-R-501 Record and rights

Submittable, change-tracked voucher BOE-.YYYY.- with bill number and date, items, taxes, posting date (default today) and customs expense and payable accounts; totals are read-only company currency (I-GSTR3B-ISD-190, I-GSTR3B-ISD-191). A line needs item and assessable value; rates and amounts and treatment are not copied (I-GSTR3B-ISD-192). Purchase User and Auditor read and print (auditor export); Accounts User all but delete; Accounts Manager also delete (I-GSTR3B-ISD-188). Accounting dimensions cover the vouchers and items; the audit trail covers the voucher headers (I-GSTR3B-ISD-189). Connections and default ordering (I-GSTR3B-ISD-376).

### GSTR-R-502 Creating from purchases

Fetching lines needs a draft, then a non-empty selection, write on bill of entry and type-level read on purchases (I-GSTR3B-ISD-025, I-GSTR3B-ISD-380). It keeps lines already linked, clears placeholders only when none are linked, appends missing lines and applies defaults; nothing is saved (I-GSTR3B-ISD-026, I-GSTR3B-ISD-380). Selected lines are those applicable with positive pending quantity; taxable value copies to assessable without prorating for a partial quantity (I-GSTR3B-ISD-027). Search shows submitted, applicable, Overseas or SEZ purchases with pending quantity, fixed conditions overriding caller filters (I-GSTR3B-ISD-028, I-GSTR3B-ISD-381). The mapper keeps only positive pending lines, sets quantity to pending and omits posting date (I-GSTR3B-ISD-029).

- The fetch itself does not test the selected purchases' submission or GST category (I-GSTR3B-ISD-027); the mapper refuses a source that is not a submitted Overseas or SEZ purchase (I-GSTR3B-ISD-029).

### GSTR-R-503 Defaults

Unnamed items get a 10-character name, duty numeric (I-GSTR3B-ISD-022); empty accounts default from company (I-GSTR3B-ISD-023); a missing input IGST charge row is added On Net Total with template rate or zero; with no Input account row at all this errors, and with a row but no input IGST account nothing is added (I-GSTR3B-ISD-024). An item tax template outside its applicability is replaced by the first candidate, checked before taxable value is recomputed (I-GSTR3B-ISD-005); candidates are enabled templates of the company effective on or before the bill date, within inclusive limits (a zero or missing maximum skips both limits), ranked by effective date descending, positive maximum first (I-GSTR3B-ISD-344).

### GSTR-R-504 Calculation order

1. Check templates, fill item rates (I-GSTR3B-ISD-003).
2. Row taxable value = assessable value + customs duty, not multiplied by quantity and not rounded; header totals are sums (I-GSTR3B-ISD-004).
3. Per-item rate maps: Actual rows keep manual allocations and zero rate (I-GSTR3B-ISD-006).
4. Charges: Actual keeps its amount; On Item Quantity = sum(rate x qty); otherwise sum(rate x taxable / 100). Only listed round-off accounts round to whole units, ties to even. Each row's base_total includes taxable base and taxes through it (I-GSTR3B-ISD-007). The round-off list includes company tax accounts only for India with rounding enabled and not for a foreign conversion rate (I-GSTR3B-ISD-345).
5. Payable = duties + total taxes (I-GSTR3B-ISD-003).

Item treatment: out of scope when flagged; without GST types keep Exempted or Non-GST else Nil-Rated; with GST prefer template, else Taxable, or Nil-Rated when the first ordinary GST row (not Actual or On Item Quantity) has zero rate (I-GSTR3B-ISD-348). Account types come from all configured accounts, later wins (I-GSTR3B-ISD-347). Accounts lookups need a matching Input row (I-GSTR3B-ISD-346).

### GSTR-R-505 Item tax allocation and check

Accumulate unrounded tax by component in item order; each item gets the rounded cumulative increment (item precision, else float precision, else 3); any residual goes to the last item with a non-zero increment (I-GSTR3B-ISD-349). Then recompute each ordinary GST amount from the stored rate; a difference above 1 (exactly 1 passes) blocks and lists all rows (I-GSTR3B-ISD-350).

- No allocation (item tax amounts and rates stay zeroed) for an opening bill, or for a bill without a company GSTIN of an unregistered or non-Indian company. (I-GSTR3B-ISD-349)

### GSTR-R-506 Validation refusals

| Check | Rule |
|---|---|
| Purchase of another company | I-GSTR3B-ISD-009 |
| Purchase of another registration | I-GSTR3B-ISD-010 |
| Purchase not submitted | I-GSTR3B-ISD-011 |
| Purchase not bill-of-entry applicable | I-GSTR3B-ISD-012 |
| Row without purchase line key | I-GSTR3B-ISD-013 |
| Line key not among named purchases (not paired to the row) | I-GSTR3B-ISD-014 |
| No input IGST account configured | I-GSTR3B-ISD-015 |
| Account of another company or a group | I-GSTR3B-ISD-016 |
| Non-zero GST account other than input IGST, cess, non-ad-valorem cess | I-GSTR3B-ISD-017 |
| Non-zero GST charge: quantity basis on a type other than non-ad-valorem cess, or a basis other than quantity or Actual on that cess | I-GSTR3B-ISD-018 |
| Manual GST without item rates | I-GSTR3B-ISD-019 |
| Manual tax vs item rates differs by more than 1 (equal passes, unrounded) | I-GSTR3B-ISD-020 |
| No IGST row | I-GSTR3B-ISD-021 |
| Account currency not INR (empty fails) | I-GSTR3B-ISD-032 |

At submit each row quantity must not exceed pending quantity; rows on one line are not added together and nothing is locked (I-GSTR3B-ISD-030). The new system must compare the summed quantity under a lock (Design decision: see Do not copy). Validation sets reconciliation Unreconciled and runs valuation and claim period after (I-GSTR3B-ISD-008).

### GSTR-R-507 Claim month

Out-of-scope clears it; missing defaults to posting month MMYYYY even if filed (I-GSTR3B-ISD-057). Required unless mandatory is bypassed, and Deferred or MMYYYY; a filed 3B month only warns (I-GSTR3B-ISD-058). After submit only a change is checked (I-GSTR3B-ISD-059). The draft field follows the posting date unless Deferred (I-GSTR3B-ISD-353). Offered months and badges are as in part 5, with read permission on return logs (I-GSTR3B-ISD-354).

### GSTR-R-508 Posting and cancellation

On submit (stock quantity unchanged):

| Entry | Debit | Credit | Rules |
|---|---|---|---|
| Duty per item (item dimensions) | Customs expense | | I-GSTR3B-ISD-036 |
| Each charge, header cost centre | Charge account | | I-GSTR3B-ISD-037 |
| Total payable | | Customs payable | I-GSTR3B-ISD-038 |
| Ineligible input tax (registered Indian company, not opening) | GST expense, and, for non-asset lines that are non-stock (all non-asset lines without perpetual inventory) with a purchase expense account, a second pair debiting that item expense account and crediting GST expense | Input tax accounts | I-GSTR3B-ISD-039 |

Post, then refresh pending quantities; cancel reverses first (I-GSTR3B-ISD-035). Missing default GST expense account stops posting of ineligible tax (I-GSTR3B-ISD-039). Rows use posting date fiscal year, no party, item dimensions for duty only, and must pass the rupee check; two fiscal years on the date stops (I-GSTR3B-ISD-379). Batches: budget check, dimension offsets, closed period and disabled accounts, cost centre distribution, merge (zero rows dropped), negative normalisation; at least two rows (I-GSTR3B-ISD-365, I-GSTR3B-ISD-366). Imbalance above 0.5 refuses, within it goes to round-off; freeze, period closing and dimension checks apply (I-GSTR3B-ISD-395).

Pending quantity = invoiced - sum of submitted bill quantities by line, not clamped (I-GSTR3B-ISD-031). Cancel reverses the voucher, recomputes pending and unlinks inward records with No Action (I-GSTR3B-ISD-040). Cancellation locks active ledger rows, checks periods, swaps debit and credit and remarks "On cancellation of"; immutable ledger posts today, else marks both cancelled on original dates (I-GSTR3B-ISD-367). Deleting removes ledger rows only if that switch is on (I-GSTR3B-ISD-041). The unpaid balance = max(0, round(round(payable) - (journal debits - credits) on payable for this bill)), shown only when submitted (I-GSTR3B-ISD-001, I-GSTR3B-ISD-002).

### GSTR-R-509 Payment and landed cost

The payment journal, for a submitted bill only (bank default else cash), debits payable and credits bank for the outstanding amount, is not posted, and is not checked for a positive balance (I-GSTR3B-ISD-042). Valuation: ineligible amount = sum of absolute item GST components; for perpetual-inventory stock or fixed assets the valuation rate is the whole amount (negated on return) (I-GSTR3B-ISD-034, I-GSTR3B-ISD-033). Landed cost: manual voucher of receipts or stock-updating purchases, one row per movement parent; no stock items means nothing to allocate (I-GSTR3B-ISD-043, I-GSTR3B-ISD-044, I-GSTR3B-ISD-046). When the invoice did not update stock and its first line has no receipt, duty on later receipts = line duty x receipt qty / invoice qty, unrounded, for every submitted receipt of the invoice (I-GSTR3B-ISD-045). Every stock and asset line of referenced documents is loaded; charge = summed duty on customs expense, warning when not exactly equal to total duty (I-GSTR3B-ISD-047); capitalised ineligible GST is added with an extra charge to GST expense (I-GSTR3B-ISD-048).

- Preparation fails when a loaded line is not in the duty map, such as a stock line the bill does not include (I-GSTR3B-ISD-047).

### GSTR-R-510 Screen behaviour

Browser recalculation and filters (I-GSTR3B-ISD-049, I-GSTR3B-ISD-050, I-GSTR3B-ISD-051, I-GSTR3B-ISD-052, I-GSTR3B-ISD-053, I-GSTR3B-ISD-054, I-GSTR3B-ISD-055, I-GSTR3B-ISD-056, I-GSTR3B-ISD-370, I-GSTR3B-ISD-371, I-GSTR3B-ISD-372, I-GSTR3B-ISD-355). Server values must win: the preview applies no precision rounding and removing a row leaves the duty total stale (I-GSTR3B-ISD-054, I-GSTR3B-ISD-370).

## Requirements: ISD invoices

### GSTR-R-541 Records

ISD Distribution Invoice (ISDD-.YYYY.-) and ISD Recipient Invoice (ISDR-.YYYY.-), submittable. Header: company, posting date, two addresses, source rows, credit, party and ineligibility flags, branch and total turnover (non-negative), ratio, tax, expense, grand and provisional amounts (I-GSTR3B-ISD-193, I-GSTR3B-ISD-377, I-GSTR3B-ISD-190). Source rows hold original and distributed five taxes and expense (I-GSTR3B-ISD-195); tax rows hold account, type, amount (I-GSTR3B-ISD-196). The receipt needs an external number only without a distribution reference (I-GSTR3B-ISD-194). Roles as for bill of entry (I-GSTR3B-ISD-188). Precision: tax rows use tax amount precision, sources use distributed IGST precision; grand total = tax + expense (I-GSTR3B-ISD-060). Only internal customers or suppliers, input accounts, non-group accounts and submitted references are offered (I-GSTR3B-ISD-174, I-GSTR3B-ISD-175).

- Distribution purchase picker: submitted company purchases marked ISD applicable and not restricted by place of supply (I-GSTR3B-ISD-174).
- Receipt reference picker: submitted distributions with the company and party GSTINs mirrored (I-GSTR3B-ISD-174).

### GSTR-R-542 Distributor validation order

Party fields and precision, invoice number warning, addresses, turnover, source purchase, agreement of total turnover, reversal link, source rows; then recompute amounts from turnover, check accounts, rebuild taxes and totals and enforce limits; the first refusal stops (I-GSTR3B-ISD-126).

### GSTR-R-543 Address and registration checks

| Check | Rule |
|---|---|
| Company address enabled and linked to company | I-GSTR3B-ISD-062 |
| Other address enabled and linked to party (or company) | I-GSTR3B-ISD-063 |
| Distributing address category is Input Service Distributor | I-GSTR3B-ISD-064 |
| Receiving category is not ISD | I-GSTR3B-ISD-065 |
| GSTIN status check when enabled | I-GSTR3B-ISD-066 |
| Company and party GSTINs differ | I-GSTR3B-ISD-067 |
| Same PAN (characters 3 to 12) | I-GSTR3B-ISD-068 |

Locations and address text are overwritten from the addresses (I-GSTR3B-ISD-069). Interstate = SEZ or Overseas receiver, or unequal places (even if one missing) (I-GSTR3B-ISD-101). Status check: a queued remote refresh for a missing, unknown or stale record when API refresh is available, otherwise check the stored record (I-GSTR3B-ISD-351); accept from registration date inclusive, cancelled only before cancellation; other statuses and a record without registration date refused, while a missing record or transaction date passes the date checks (I-GSTR3B-ISD-352).

### GSTR-R-544 Turnover and share

Total turnover > 0 (I-GSTR3B-ISD-070); branch > 0 and at most total (I-GSTR3B-ISD-071). Displayed percentage = 100 x branch / total rounded to the field precision (unsigned); allocation uses the unrounded fraction, negative for a credit note, zero for a zero total (I-GSTR3B-ISD-072). Once a purchase has a submitted distribution its total turnover (rounded) is frozen across all later ones, including credit notes and the other eligibility class (I-GSTR3B-ISD-137).

### GSTR-R-545 Source purchase

Named, submitted, ISD-applicable, not restricted by place of supply (I-GSTR3B-ISD-106, I-GSTR3B-ISD-107, I-GSTR3B-ISD-108, I-GSTR3B-ISD-109). Posting date on or after the purchase date (I-GSTR3B-ISD-132); a later month warns (rule 54 timing) (I-GSTR3B-ISD-133). Same company and company GSTIN (I-GSTR3B-ISD-134, I-GSTR3B-ISD-135). A purchase return needs a credit note (I-GSTR3B-ISD-136). Sources are read with read permission, copying line amounts, expense account and dimensions, filtered by eligibility (I-GSTR3B-ISD-104, I-GSTR3B-ISD-105).

### GSTR-R-546 Source row integrity

Every row references a line of the selected purchase with the chosen eligibility (lines of other items are not loaded) (I-GSTR3B-ISD-142); each line once, and no loaded line omitted (I-GSTR3B-ISD-143); original taxes and expense must equal the purchase at source precision (I-GSTR3B-ISD-144). Each check reports all its offending rows together, in this order: bad references, repeats, omissions, amount differences (I-GSTR3B-ISD-142, I-GSTR3B-ISD-143, I-GSTR3B-ISD-144, I-GSTR3B-ISD-099, I-GSTR3B-ISD-100).

### GSTR-R-547 Allocation

Per row and component: round(abs(source) x signed fraction) at distributed IGST precision. Interstate: the three rounded GST shares add into integrated and local heads are cleared; local keeps all three; cess stays separate (I-GSTR3B-ISD-102). Expense = round(abs(expense) x fraction) if expense distribution is on, else zero (I-GSTR3B-ISD-103). Header totals: tax = rounded sum of five components; expense unrounded sum (I-GSTR3B-ISD-083). Ledger head balances stay by source head even when rows merge into IGST (I-GSTR3B-ISD-078).

### GSTR-R-548 Accounts and tax rows

A missing cost centre takes the company default (I-GSTR3B-ISD-073); accounts must be company leaves (I-GSTR3B-ISD-074); a party account must be a balance sheet account of matching type (Customer receivable, Supplier payable) (I-GSTR3B-ISD-075, I-GSTR3B-ISD-076); expense heads checked only with expense distribution (I-GSTR3B-ISD-077). Existing tax accounts must be company input accounts, and a company with no Input account row is refused (I-GSTR3B-ISD-079). A recipient without GSTIN (or an Unregistered address) has no tax table and the inter-state head check is not reached (I-GSTR3B-ISD-080). Each non-zero component needs a configured account (I-GSTR3B-ISD-081); configured heads overwrite the account on the last row of the type, duplicates remain and then each receives the full amount (I-GSTR3B-ISD-082, I-GSTR3B-ISD-388). Calculated amounts replace entered ones; zero rows drop; a non-zero amount on a zero component is refused (I-GSTR3B-ISD-084). An interstate receipt cannot hold CGST or SGST (I-GSTR3B-ISD-085). Provisional = round(tax + expense) on the provisional account (a supplied one, else the party account against a party, else company default) (I-GSTR3B-ISD-086, I-GSTR3B-ISD-061). Numbering warnings only (I-GSTR3B-ISD-127). A missing default GST expense account refuses the posting that needs it (I-GSTR3B-ISD-091).

### GSTR-R-549 Over-distribution limit

1. Prior amounts: sum submitted distributions of the purchase except this one, by eligibility (I-GSTR3B-ISD-145).
2. Excess = sign x round(max(0, abs(prior + current) - abs(limit))) for tax and expense (expense only with expense distribution on). A linked credit note's limit is the original's header totals with no prior; otherwise the current rows' originals (I-GSTR3B-ISD-146).
3. Above 0.5 refuse; 0.5 or less is adjusted (I-GSTR3B-ISD-147).
4. Reduce credit then expense, rebuild tax rows, totals and provisional; a head clamped to zero that still holds an amount refuses (I-GSTR3B-ISD-148).
5. Cess share = round(excess x abs(cess sum) / abs(all tax sum)), ordinary then specific, remainder to GST (I-GSTR3B-ISD-149).
6. GST cut: interstate IGST, else CGST and SGST (source heads by whether original CGST is non-zero), split equally with separate rounding (I-GSTR3B-ISD-150).
7. Spread over non-zero rows in order proportionally; the last takes the remainder (I-GSTR3B-ISD-151).

### GSTR-R-550 Reversal (credit note) rules

One live (draft or submitted) credit note per original (I-GSTR3B-ISD-098); only credit notes link, not to themselves (I-GSTR3B-ISD-138); the original is a submitted non-credit note of the same type (I-GSTR3B-ISD-139), same purchase for distributions (I-GSTR3B-ISD-140) and same GSTIN pair (I-GSTR3B-ISD-141). Credit-note mapping copies source rows, leaves series and dates default, saves nothing; an unsubmitted or credit-note source is refused (I-GSTR3B-ISD-159).

### GSTR-R-551 Submit, cancel and purchase progress

Submit posts, updates the purchase distributed percentage and queues branch turnover (I-GSTR3B-ISD-128). Percentage = round(100 x net credit / original tax of all lines), 100 for a zero base; a rounded 100 that is not exactly complete is reduced by one unit of the last decimal place (field precision) (I-GSTR3B-ISD-131). Cancel reverses the voucher and recomputes without the invoice; turnover is not restored (I-GSTR3B-ISD-130, I-GSTR3B-ISD-087). Deletion refuses while cancelled repost entries refer (I-GSTR3B-ISD-391) and removes ledger rows only with the switch on (I-GSTR3B-ISD-088).

### GSTR-R-552 Posting

| Entry | Distributor | Recipient | Rules |
|---|---|---|---|
| Each tax account | Cr input, Dr provisional (one total of rounded rows) | Dr input, Cr provisional | I-GSTR3B-ISD-089, I-GSTR3B-ISD-093 |
| Distributed expense (if enabled) | Cr expense head, Dr provisional | Dr expense head, Cr provisional | I-GSTR3B-ISD-094 |
| Unregistered recipient | | Dr GST expense total tax, Cr provisional | I-GSTR3B-ISD-092 |

Rows are rounded to tax precision, zeros skipped, no merging, row dimensions preferred (I-GSTR3B-ISD-090, I-GSTR3B-ISD-163, I-GSTR3B-ISD-364). The GST expense default is demanded even when tax is zero (I-GSTR3B-ISD-092).

Ineligible credit (not for unregistered receipts): for an interstate distribution with original local tax, CGST = round(IGST / 2), SGST = round(IGST - CGST), IGST zero (I-GSTR3B-ISD-095). Then reverse input accounts (distributor debit, recipient credit), offset on provisional when expense sharing is off, else through GST expense (I-GSTR3B-ISD-096) to the row expense head with GST expense netting to zero (I-GSTR3B-ISD-097).

- A non-zero adjusted component with no tax row of its type makes posting fail (I-GSTR3B-ISD-095).

## Requirements: distribution workflow

### GSTR-R-553 Autofill and lookups

Company, party mode, type and party cascade downstream; against a party the default type is Customer (distributing) or Supplier; first enabled internal party by name; addresses primary then name; provisional account from company default or party (I-GSTR3B-ISD-112, I-GSTR3B-ISD-113, I-GSTR3B-ISD-114, I-GSTR3B-ISD-115, I-GSTR3B-ISD-393). With a company and party address, previous-year branch turnover by state is proposed for distributions, replacing typed values even with none (I-GSTR3B-ISD-116, I-GSTR3B-ISD-390). Permissions and reads (I-GSTR3B-ISD-104, I-GSTR3B-ISD-110, I-GSTR3B-ISD-111, I-GSTR3B-ISD-117, I-GSTR3B-ISD-118, I-GSTR3B-ISD-119, I-GSTR3B-ISD-152). Available = total - distributed (I-GSTR3B-ISD-119).

### GSTR-R-554 Bulk distribution

Needs create on distribution, read on purchase, create on turnover (I-GSTR3B-ISD-120); drop zero-turnover rows, total must be positive (I-GSTR3B-ISD-121). For each branch and each non-empty eligibility group create a draft, with credit-note mode for returns (I-GSTR3B-ISD-122). Savepoint per draft; failures logged and listed (I-GSTR3B-ISD-123). Turnover is queued after commit for every retained branch, even failed ones (I-GSTR3B-ISD-124) and upserted by company, state and overlapping period with its own refusals only logged (I-GSTR3B-ISD-125). Dialog behaviour (I-GSTR3B-ISD-183, I-GSTR3B-ISD-184, I-GSTR3B-ISD-185, I-GSTR3B-ISD-186, I-GSTR3B-ISD-373, I-GSTR3B-ISD-374, I-GSTR3B-ISD-394).

### GSTR-R-555 Recipient invoice

Auto-created and submitted on distribution submit (company mode, setting default on); any refusal rolls back the distribution (I-GSTR3B-ISD-129). Manual mapping needs read on the source and create (I-GSTR3B-ISD-156); one live receipt per distribution (I-GSTR3B-ISD-157); copy fields, empty taxes, swap addresses, carry date and reference (I-GSTR3B-ISD-155, I-GSTR3B-ISD-158). Intercompany: resolve represented company and reverse party, replace foreign defaults; a party without a represented company stops the receipt (I-GSTR3B-ISD-153, I-GSTR3B-ISD-154).

Receipt validation: party fields, addresses, signs, reversal, distribution reference, external identity, accounts, taxes, claim, reset match on drafts (I-GSTR3B-ISD-161). Each tax component and the expense nonpositive on a credit note, else nonnegative (I-GSTR3B-ISD-164). Without a reference the external number is required (I-GSTR3B-ISD-165) and unique by party GSTIN, number, credit flag and eligibility (I-GSTR3B-ISD-166). With one: unique submitted receipt (I-GSTR3B-ISD-167), source submitted (I-GSTR3B-ISD-168), inverted GSTINs (I-GSTR3B-ISD-169), same credit flag (I-GSTR3B-ISD-170), each head within 0.01 in binary floating point (I-GSTR3B-ISD-171). Cancel releases matches (I-GSTR3B-ISD-162). Filed flag shown (I-GSTR3B-ISD-160).

### GSTR-R-556 Screen behaviour

(I-GSTR3B-ISD-172, I-GSTR3B-ISD-173, I-GSTR3B-ISD-176, I-GSTR3B-ISD-177, I-GSTR3B-ISD-178, I-GSTR3B-ISD-179, I-GSTR3B-ISD-180, I-GSTR3B-ISD-181, I-GSTR3B-ISD-182, I-GSTR3B-ISD-187). The preview rounds interstate once after summing, unlike the server, so the server figure governs (I-GSTR3B-ISD-179, I-GSTR3B-ISD-102).

## Worked examples

**Bill of entry** (I-GSTR3B-ISD-004, I-GSTR3B-ISD-007). Assessable 100,000, duty 10,000: taxable 110,000; IGST 18 percent = 19,800; payable = 10,000 + 19,800 = 29,800. Posting: Dr customs expense 10,000, Dr input IGST 19,800, Cr customs payable 29,800 (I-GSTR3B-ISD-036, I-GSTR3B-ISD-037, I-GSTR3B-ISD-038).

**Ineligible interstate distribution** (I-GSTR3B-ISD-095, I-GSTR3B-ISD-361). Distributed IGST 100.01 that came from local source taxes, legacy rounding, 2 decimals: CGST = round(50.005) = 50.01, SGST = round(100.01 - 50.01) = 50.00, IGST zero.

**Apportionment** (I-GSTR3B-ISD-072, I-GSTR3B-ISD-102). Source CGST 900, SGST 900; branch 30 of 100. Local branch: 270 and 270. Interstate branch: IGST 540, local 0.

**Limit** (I-GSTR3B-ISD-146, I-GSTR3B-ISD-147). Limit 1,000, prior 700.00, current 300.40: excess 0.40, adjusted. Current 300.60: refused.

**Percentage** (I-GSTR3B-ISD-131). Distributed 999.999 of 1,000 rounds to 100.00 at 2 decimals but is not exact: stored 99.99.

**Receipt tolerance** (I-GSTR3B-ISD-171). Expected 100.00, received 100.01: rejected.
