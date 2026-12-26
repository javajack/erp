---
title: "E-ACC-BUDGET: rules 241 to 309"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-241"></a>

### E-ACC-BUDGET-241 · Isolate worker transactions

`automation` · trigger `called-by:process_all` · applies to Subscription · confidence high

For each supplied name load the subscription and process it at the supplied optional posting date. Commit each success outside tests. Roll back validation failures, log on the loaded subscription and continue. Other exceptions propagate and there is no fresh cancelled-status filter in this loop.

**Conditions**

- For each supplied name load the subscription and process it at the supplied optional posting date.

**Porting notes**

- A validation failure during loading could leave the log target unset or stale.

**Evidence** [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`

**Tests cited** `TestSubscription.test_process_all_logs_error_when_first_subscription_fails`

---

<a id="e-acc-budget-242"></a>

### E-ACC-BUDGET-242 · Refresh after receipts

`automation` · trigger `called-by:Subscription.set_subscription_status` · applies to Subscription · confidence high

Payment Entry submission and cancellation revisit distinct Sales Invoice then Purchase Invoice references with a subscription set. Load each invoice, refresh the linked subscription status without passing a date and save bypassing permissions. Log exceptions per invoice and continue. The separate invoice-update utility also refreshes a populated subscription link when called.

**Conditions**

- Payment Entry submission and cancellation revisit distinct Sales Invoice then Purchase Invoice references with a subscription set.

**Porting notes**

- The direct utility test does not establish a generic invoice event registration.

**Evidence** [subscription.py L253–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L259) `Subscription.set_subscription_status`; [utils.py L2948–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2948-L2956) `<module>`; [payment_entry.py L273–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L273-L276) `<module>`; [payment_entry.py L388–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L388-L390) `<module>`; [payment_entry.py L606–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L620) `<module>`; [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `<module>`; [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `<module>`

**Tests cited** `TestSubscription.test_status_updates_immediately_when_invoice_paid`, `TestSubscription.test_invoice_update_hook_refreshes_subscription_status`, `TestSubscription.test_payment_entry_triggers_subscription_status_update`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`

---

<a id="e-acc-budget-243"></a>

### E-ACC-BUDGET-243 · Control billing actions

`state` · trigger `client` · applies to Subscription · confidence high

Limit parties to Customer or Supplier types and restrict cost center and sales tax template by company. New forms have no actions. Saved noncancelled forms offer ordinary and forced processing and confirmed cancellation. Cancelled forms offer confirmed restart. Reload when the response's `exec` property is false. The list colors Trialing, Active and Completed green, Past Due Date orange, Unpaid red and Cancelled gray, leaving Grace Period without a mapping.

**Conditions**

- Limit parties to Customer or Supplier types and restrict cost center and sales tax template by company.

**Evidence** [subscription.js L4–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L4-L58) `<module>`; [subscription.js L61–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L61-L97) `<module>`; [subscription_list.js L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription_list.js#L1-L17) `<module>`

---

<a id="e-acc-budget-244"></a>

### E-ACC-BUDGET-244 · Fill empty parent dimensions

`defaulting` · trigger `client` · applies to Subscription · confidence high

On selecting a nonempty plan request dimensions with plan, company and party type. Ignore empty responses or a changed or removed row. Write only existing empty subscription fields so earlier selections and manual values survive.

**Conditions**

- On selecting a nonempty plan request dimensions with plan, company and party type.

**Evidence** [subscription.js L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L100-L125) `<module>`

---

<a id="e-acc-budget-245"></a>

### E-ACC-BUDGET-245 · Check statement account

`validation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Validate the optional account before checking cost centers and projects. Use cached account ownership. A missing selection skips this check and a matching company passes.

**Conditions**

- Validate the optional account before checking cost centers and projects.

**Refused when**

- A mismatch blocks saving and identifies the account and required company.

**Evidence** [process_statement_of_accounts.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L87-L90) `ProcessStatementOfAccounts.validate`; [process_statement_of_accounts.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L152-L162) `ProcessStatementOfAccounts.validate_account`

---

<a id="e-acc-budget-246"></a>

### E-ACC-BUDGET-246 · Check statement dimensions

`validation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

For Cost Center then Project, skip empty tables and derive the table field from the normalized type and the name column by adding the name suffix. Query distinct selected names for records owned by another company. Missing records are not independently rejected here.

**Conditions**

- For Cost Center then Project, skip empty tables and derive the table field from the normalized type and the name column by adding the name suffix.

**Refused when**

- Any mismatches reject the document and list the offending names for that company.

**Evidence** [process_statement_of_accounts.py L89–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L89-L90) `ProcessStatementOfAccounts.validate`; [process_statement_of_accounts.py L164–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L164-L187) `ProcessStatementOfAccounts.validate_company_for_table`

---

<a id="e-acc-budget-247"></a>

### E-ACC-BUDGET-247 · Supply correspondence templates

`defaulting` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Fill only missing subject, body and PDF name. Use a statement subject naming the customer and a greeting with attachment information and either ledger start and end or the receivables cutoff. Default filename to customer name. Compile subject, body then filename with restricted globals.

**Conditions**

- Fill only missing subject, body and PDF name.

**Refused when**

- A template syntax error stops validation and reports the location and parser details.

**Evidence** [process_statement_of_accounts.py L92–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L92-L105) `ProcessStatementOfAccounts.validate`; [jinja.py L96–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja.py#L96-L108) `<module>`

---

<a id="e-acc-budget-248"></a>

### E-ACC-BUDGET-248 · Require an audience

`validation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Statements require a nonempty customer table even when automatic mailing is disabled.

**Refused when**

- An empty selection blocks saving and prompts selection of customers.

**Evidence** [process_statement_of_accounts.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L107-L108) `ProcessStatementOfAccounts.validate`

---

<a id="e-acc-budget-249"></a>

### E-ACC-BUDGET-249 · Preserve schedule on report changes

`state` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Automatic email must be on with a start date and a change to start, enablement or report. Set the ledger end or receivables posting date to start. If only report changed among these fields, use the prior posting date when switching to ledger or prior end when switching to receivables. Otherwise leave the schedule unchanged outside this guard.

**Conditions**

- Automatic email must be on with a start date and a change to start, enablement or report.

**Evidence** [process_statement_of_accounts.py L110–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L110-L128) `ProcessStatementOfAccounts.validate`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_respects_start_date`, `TestProcessStatementOfAccounts.test_auto_email_recovers_missed_runs_and_preserves_schedule`

---

<a id="e-acc-budget-250"></a>

### E-ACC-BUDGET-250 · Refresh ledger window

`calculation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Every validation of an automatic General Ledger statement with an end date recomputes the start. Subtract the filter duration in calendar months even if schedule settings have not changed. Manual statements and receivables skip this write.

**Conditions**

- Every validation of an automatic General Ledger statement with an end date recomputes the start.

**Formula**

`from_date` = `to_date` minus `filter_duration` months.

**Evidence** [process_statement_of_accounts.py L130–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L130-L131) `ProcessStatementOfAccounts.validate`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_updates_filter_duration_without_resetting_schedule`

---

<a id="e-acc-budget-251"></a>

### E-ACC-BUDGET-251 · Check the selected print format

`validation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

If a print format is set, retrieve type, target, report and disabled flag. Require a real, enabled Jinja report format for this exact report. Without a selection use the normal template path.

**Conditions**

- If a print format is set, retrieve type, target, report and disabled flag.

**Refused when**

- A missing record is refused as an unknown format.
- A non-Jinja type prompts selection of Jinja.
- A disabled, non-report or mismatched format is refused and an enabled matching report format requested.

**Evidence** [process_statement_of_accounts.py L133–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L133-L150) `ProcessStatementOfAccounts.validate`

---

<a id="e-acc-budget-252"></a>

### E-ACC-BUDGET-252 · Find territorial and group customers

`report` · trigger `called-by:get_customers_based_on_territory_or_customer_group` · applies to Process Statement Of Accounts · confidence high

For Customer Group or Territory load the selected node and list accessible nodes contained inclusively by nested-set bounds, ascending left then descending right. List accessible enabled customers whose corresponding group or territory is among those names. Return name, customer display name and email without explicit customer ordering or limit.

**Conditions**

- For Customer Group or Territory load the selected node and list accessible nodes contained inclusively by nested-set bounds, ascending left then descending right.

**Evidence** [process_statement_of_accounts.py L372–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L372-L391) `get_customers_based_on_territory_or_customer_group`

---

<a id="e-acc-budget-253"></a>

### E-ACC-BUDGET-253 · Find sales team customers

`report` · trigger `called-by:get_customers_based_on_sales_person` · applies to Process Statement Of Accounts · confidence high

Read the chosen Sales Person bounds and select distinct Customer parents of Sales Team rows whose sales person is inside those bounds inclusively. Deduplicate names and list permitted customer identifiers, display names and emails. There is no disabled predicate or explicit ordering. Return an empty list without matches.

**Conditions**

- Read the chosen Sales Person bounds and select distinct Customer parents of Sales Team rows whose sales person is inside those bounds inclusively.

**Evidence** [process_statement_of_accounts.py L394–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L394-L416) `get_customers_based_on_sales_person`

---

<a id="e-acc-budget-254"></a>

### E-ACC-BUDGET-254 · Choose a customer source

`report` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.fetch_customers` · applies to Process Statement Of Accounts · confidence high

For Sales Person use the team lookup. For Sales Partner list permitted customer names, display names and emails matching the default partner, without a disabled filter. Other selections use the territory or group tree lookup. Only the team branch rejects an empty initial result.

**Conditions**

- For Sales Person use the team lookup. For Sales Partner list permitted customer names, display names and emails matching the default partner, without a disabled filter.

**Refused when**

- An empty Sales Person result reports no matching customers.

**Evidence** [process_statement_of_accounts.py L450–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L450-L470) `fetch_customers`

---

<a id="e-acc-budget-255"></a>

### E-ACC-BUDGET-255 · Assemble customer suggestions

`report` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.fetch_customers` · applies to Process Statement Of Accounts · confidence high

For each candidate use its email or empty text as primary and request billing-only lookup before filtering. Skip empty primary addresses only when the integer requirement is nonzero. Return name, display name and both email values in candidate order. A missing billing address alone does not exclude the row.

**Conditions**

- For each candidate use its email or empty text as primary and request billing-only lookup before filtering.

**Evidence** [process_statement_of_accounts.py L471–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L471-L487) `fetch_customers`

---

<a id="e-acc-budget-256"></a>

### E-ACC-BUDGET-256 · Resolve billing email

`permission` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.get_customer_emails` · applies to Process Statement Of Accounts · confidence high

Require read permission for the named Customer. Join Contact Email and Dynamic Link by parent to Contact, requiring Customer link type and exact name, billing contact flag and Contact match permissions. Order by descending contact creation and use the first email without a primary-email filter or tie breaker. Missing or null first result returns empty text only for billing-only requests.

**Conditions**

- Require read permission for the named Customer.

**Refused when**

- Absent customer read permission denies lookup.
- With both addresses requested, a missing or null first billing email blocks lookup and identifies the customer.

**Evidence** [process_statement_of_accounts.py L490–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L490-L527) `get_customer_emails`

---

<a id="e-acc-budget-257"></a>

### E-ACC-BUDGET-257 · Return customer addresses

`report` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.get_customer_emails` · applies to Process Statement Of Accounts · confidence high

In combined mode, the default, fetch the primary email from Customer. When mandatory converts to a nonzero integer only null fails, so an empty string passes. Return primary or blank then first billing email. Billing-only mode returns first billing email or empty text.

**Conditions**

- In combined mode, the default, fetch the primary email from Customer.

**Refused when**

- A null required primary address is refused and the customer identified.

**Evidence** [process_statement_of_accounts.py L491–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L491-L491) `get_customer_emails`; [process_statement_of_accounts.py L529–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L529-L535) `get_customer_emails`

---

<a id="e-acc-budget-258"></a>

### E-ACC-BUDGET-258 · Construct statement inputs

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

Visit customer rows in order, calculating optional ageing first, then loading customer tax ID and selecting presentation currency. Prefer document currency, then locally cached customer account currency by party and company, then company currency. Supply company, finance book or null, singleton account list or null, cost center names and remarks choice. Set `ignore_err` and `ignore_cr_dr_notes` only when their respective exclusions are selected.

**Conditions**

- Visit customer rows in order, calculating optional ageing first, then loading customer tax ID and selecting presentation currency.

**Open questions**

- How do all external account-selection overrides choose the customer account?

**Evidence** [process_statement_of_accounts.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L204-L225) `get_statement_dict`; [process_statement_of_accounts.py L270–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L270-L279) `get_common_filters`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_gl`, `TestProcessStatementOfAccounts.test_process_soa_for_ar`

---

<a id="e-acc-budget-259"></a>

### E-ACC-BUDGET-259 · Request ledger movements

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

For General Ledger add date bounds, Customer type, singleton party and optional name list, presentation and document currencies, categorization, projects, opening and net-value switches and tax ID or null. Disable default book inclusion. Execute the ledger report and skip results of exactly three rows. Replace missing account labels with empty text and remove apostrophes on the first and final two rows.

**Conditions**

- For General Ledger add date bounds, Customer type, singleton party and optional name list, presentation and document currencies, categorization, projects, opening and net-value switches and tax ID or null.

**Evidence** [process_statement_of_accounts.py L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L226-L232) `get_statement_dict`; [process_statement_of_accounts.py L282–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L282-L297) `get_gl_filters`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_gl`, `TestProcessStatementOfAccounts.test_process_soa_for_gl_normalizes_account_labels`, `TestProcessStatementOfAccounts.test_process_soa_for_gl_with_no_transactions`

---

<a id="e-acc-budget-260"></a>

### E-ACC-BUDGET-260 · Request receivables

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

For the other report request Accounts Receivable with posting day as report date, Customer type, singleton customer and optional display name, terms template, sales partner, sales person and territory, using null for absent optional inputs. Pass payment-term grouping, future-payment flag, ageing basis and thresholds 30, 60, 90 and 120. Take columns and rows from the first two results and skip empty data.

**Conditions**

- For the other report request Accounts Receivable with posting day as report date, Customer type, singleton customer and optional display name, terms template, sales partner, sales person and territory, using null for absent optional inputs.

**Evidence** [process_statement_of_accounts.py L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L233-L238) `get_statement_dict`; [process_statement_of_accounts.py L300–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L300-L318) `get_ar_filters`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_ar`, `TestProcessStatementOfAccounts.test_statement_for_ar_shows_draft_payments`

---

<a id="e-acc-budget-261"></a>

### E-ACC-BUDGET-261 · Request supplementary ageing

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

With ageing enabled, run receivables summary per customer with company, Customer type, singleton party, selected basis and day boundaries 30, 60, 90 and 120. Ledger uses its end date and ages as of that report date. Receivables uses its posting date but ages as of today. Attach the basis to the first returned row when present. Store by customer, replacing duplicates, as rendered HTML by default or as a pair of rows and full ageing result in data mode. Disabled ageing starts as empty text.

**Conditions**

- With ageing enabled, run receivables summary per customer with company, Customer type, singleton party, selected basis and day boundaries 30, 60, 90 and 120.

**Evidence** [process_statement_of_accounts.py L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L204-L210) `get_statement_dict`; [process_statement_of_accounts.py L240–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L240-L244) `get_statement_dict`; [process_statement_of_accounts.py L247–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L247-L267) `set_ageing`

**Tests cited** `TestProcessStatementOfAccounts.test_ageing_uses_the_statement_report_date`

---

<a id="e-acc-budget-262"></a>

### E-ACC-BUDGET-262 · Select statement layout

`report` · trigger `called-by:get_html` · applies to Process Statement Of Accounts · confidence high

Start with the bundled receivables template or ledger template for General Ledger. The final registered `process_soa_html` path for the chosen report takes priority. A selected Print Format overrides either with its CSS placed before its HTML.

**Conditions**

- Start with the bundled receivables template or ledger template for General Ledger.

**Evidence** [process_statement_of_accounts.py L321–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L321-L337) `get_html`

---

<a id="e-acc-budget-263"></a>

### E-ACC-BUDGET-263 · Render statement documents

`report` · trigger `called-by:get_html` · applies to Process Statement Of Accounts · confidence high

With a letterhead, fetch it and independently render nonempty header and footer against the statement document. Render the selected layout with filters, result data, report name and columns, first ageing row only when requested and available, optional letterhead and optional terms text fetched by name. Wrap that output in the print view with standard print styling and a title identifying the customer.

**Conditions**

- With a letterhead, fetch it and independently render nonempty header and footer against the statement document.

**Evidence** [process_statement_of_accounts.py L338–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L338-L369) `get_html`

---

<a id="e-acc-budget-264"></a>

### E-ACC-BUDGET-264 · Present running ledger balances

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

For ledger rows reset the running amount before each undated row, starting at zero. Add debit less credit with absent fields zero. Print date, voucher type and number, optional supplier bill, debit, credit, balance and optional remarks in presentation currency. Undated rows use account label and suppress debit and credit for blank accounts. Show customer identifier and distinct name, date span, optional five ageing totals and terms.

**Conditions**

- For ledger rows reset the running amount before each undated row, starting at zero.

**Evidence** [process_statement_of_accounts.py L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L226-L232) `get_statement_dict`; [process_statement_of_accounts.html L16–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.html#L16-L135) `<module>`; [general_ledger.py L647–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L647-L662) `<module>`; [general_ledger.py L677–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L677-L680) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_gl`, `TestProcessStatementOfAccounts.test_process_soa_for_gl_normalizes_account_labels`

---

<a id="e-acc-budget-265"></a>

### E-ACC-BUDGET-265 · Calculate statement receivables

`calculation` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

Use payment ledger entries through report day inclusive, defaulting report day to today. For each accumulated voucher compute and round outstanding independently in report and account units with configured currency precision or two. In normal statement mode require absolute report balance at least one precision unit and either account balance meeting that threshold or a revaluation journal. Eligible invoice balances can then split by payment terms.

**Conditions**

- Use payment ledger entries through report day inclusive, defaulting report day to today.

**Open questions**

- How do external report filters allocate exceptional advances and payment terms across voucher rows?

**Formula**

Outstanding = round(invoiced − paid − credit note, currency precision).

**Evidence** [process_statement_of_accounts.py L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L233-L238) `get_statement_dict`; [accounts_receivable.py L43–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L43-L97) `<module>`; [accounts_receivable.py L351–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L351-L383) `<module>`; [accounts_receivable.py L874–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L874-L899) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_ar`

---

<a id="e-acc-budget-266"></a>

### E-ACC-BUDGET-266 · Assign ageing buckets

`calculation` · trigger `called-by:set_ageing` · applies to Process Statement Of Accounts · confidence high

Age on today for the Today choice or absent choice, otherwise on report date. Use due date with posting fallback for Due Date or posting date for posting-based ageing. Initialize buckets to zero. For dated items use the first inclusive upper bound among 30, 60, 90 and 120 days or the overflow bucket. A future basis date moves the balance to the separate not-due field and zeros all due buckets. Sum the five due buckets for total due.

**Conditions**

- Age on today for the Today choice or absent choice, otherwise on report date. Use due date with posting fallback for Due Date or posting date for posting-based ageing.

**Formula**

Age = comparison day − basis day in days.

**Evidence** [process_statement_of_accounts.py L247–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L247-L267) `set_ageing`; [accounts_receivable.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L57-L67) `<module>`; [accounts_receivable.py L837–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L837-L872) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_ageing_uses_the_statement_report_date`

---

<a id="e-acc-budget-267"></a>

### E-ACC-BUDGET-267 · Allocate future receipts

`calculation` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

Only in future-payment mode consume payments by voucher and party, first future then draft against the remainder. Use base amounts unless in party currency. For each nonzero amount and nonzero remaining balance take the lesser for positive balances or greater for negative, decrement that payment and record reference and date. Join references with commas. The print summary uses the last data row for age, five buckets, outstanding, future, draft and required cheques, using labels starting at the first age column.

**Conditions**

- Only in future-payment mode consume payments by voucher and party, first future then draft against the remainder.

**Formula**

Remaining balance and required cheques = outstanding − future amount − draft amount.

**Evidence** [process_statement_of_accounts.py L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L233-L238) `get_statement_dict`; [accounts_receivable.py L785–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L785-L813) `<module>`; [process_statement_of_accounts_accounts_receivable.html L55–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts_accounts_receivable.html#L55-L157) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_statement_for_ar_shows_draft_payments`

---

<a id="e-acc-budget-268"></a>

### E-ACC-BUDGET-268 · Present receivable details

`report` · trigger `called-by:get_statement_dict` · applies to Process Statement Of Accounts · confidence high

Show date, age, voucher number, invoiced and outstanding amounts, optionally sales person. Rows without party render as totals. Standard mode includes voucher type, paid and credit note and optional remarks. Future mode replaces these with customer order, payment reference, future amount and remaining balance. Sum displayed money columns across all rows in the first row's currency. Optional ageing uses that currency for the first four buckets and presentation currency for the fifth. Append selected terms and print time.

**Conditions**

- Show date, age, voucher number, invoiced and outstanding amounts, optionally sales person. Rows without party render as totals.

**Evidence** [process_statement_of_accounts.py L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L233-L238) `get_statement_dict`; [process_statement_of_accounts_accounts_receivable.html L163–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts_accounts_receivable.html#L163-L204) `<module>`; [process_statement_of_accounts_accounts_receivable.html L227–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts_accounts_receivable.html#L227-L315) `<module>`; [process_statement_of_accounts_accounts_receivable.html L342–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts_accounts_receivable.html#L342-L397) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_process_soa_for_ar`, `TestProcessStatementOfAccounts.test_statement_for_ar_shows_draft_payments`

---

<a id="e-acc-budget-269"></a>

### E-ACC-BUDGET-269 · Generate statement PDFs

`integration` · trigger `called-by:get_report_pdf` · applies to Process Statement Of Accounts · confidence high

An empty customer result returns false. By default join HTML in mapping order, inserting page breaks only when requested, and convert once. Otherwise convert each HTML separately in place and return the customer mapping. Pass the selected orientation in either mode.

**Conditions**

- An empty customer result returns false.

**Evidence** [process_statement_of_accounts.py L190–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L190-L201) `get_report_pdf`

---

<a id="e-acc-budget-270"></a>

### E-ACC-BUDGET-270 · Download consolidated statements

`permission` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.download_statements` · applies to Process Statement Of Accounts · confidence high

Load the named configuration and check read permission. When consolidated conversion returns content set the download response to the document name with PDF suffix and the resulting bytes. Otherwise leave the response unset.

**Conditions**

- Load the named configuration and check read permission.

**Refused when**

- Missing read permission denies the download.

**Evidence** [process_statement_of_accounts.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L538-L546) `download_statements`

---

<a id="e-acc-budget-271"></a>

### E-ACC-BUDGET-271 · Limit email context

`defaulting` · trigger `called-by:get_context` · applies to Process Statement Of Accounts · confidence high

Deep-copy the statement, remove the entire customer table, format its start and end dates and expose the copy as `doc` with the separately loaded full Customer as `customer`. The posting date is not reformatted here.

**Evidence** [process_statement_of_accounts.py L439–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L439-L447) `get_context`

---

<a id="e-acc-budget-272"></a>

### E-ACC-BUDGET-272 · Collect recipients

`defaulting` · trigger `called-by:get_recipients_and_cc` · applies to Process Statement Of Accounts · confidence high

For every matching customer row split truthy billing addresses on commas and trim each part. Also include similarly split primary addresses only when mandatory and present. Preserve duplicates and empty split components. Unless the copy table equals empty text, fetch each linked User email. Any exception while constructing the copy list leaves it empty.

**Conditions**

- For every matching customer row split truthy billing addresses on commas and trim each part. Also include similarly split primary addresses only when mandatory and present.

**Evidence** [process_statement_of_accounts.py L419–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L419-L436) `get_recipients_and_cc`

---

<a id="e-acc-budget-273"></a>

### E-ACC-BUDGET-273 · Queue individual emails

`automation` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_emails` · applies to Process Statement Of Accounts · confidence high

The POST loads and permission-checks the configuration, then requests separate PDFs. No reports returns false. For each customer render a restricted filename and attach its PDF before collecting addresses. Skip customers without recipients. Render restricted subject and body, use the Email Account email if selected or session user otherwise and enqueue immediate sending on the short queue with copies, recipients exposed in headers and the configuration reference. Return true for a nonempty report mapping even if nobody received mail.

**Conditions**

- The POST loads and permission-checks the configuration, then requests separate PDFs. No reports returns false.

**Refused when**

- A failed document permission check prevents sending.

**Evidence** [process_statement_of_accounts.py L549–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L549-L586) `send_emails`; [process_statement_of_accounts.py L604–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L604-L606) `send_emails`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_recovers_missed_runs_and_preserves_schedule`

---

<a id="e-acc-budget-274"></a>

### E-ACC-BUDGET-274 · Advance a scheduled mailing

`state` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_emails` · applies to Process Statement Of Accounts · confidence high

Only a nonempty report result with automatic email and the scheduler flag advances the saved dates. Starting from ledger end or receivables posting day, repeatedly advance until strictly after supplied posting day or today. Daily, weekly and biweekly add one, seven and fourteen days. Monthly adds one calendar month and all other frequencies add three. Add a timestamped sent comment. Directly write new ledger end and start reduced by filter duration in months, or receivables posting date alone.

**Conditions**

- Only a nonempty report result with automatic email and the scheduler flag advances the saved dates.

**Porting notes**

- Enqueuing is not delivery confirmation. Manual calls with the scheduler flag can also advance dates.

**Evidence** [process_statement_of_accounts.py L553–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L553-L555) `send_emails`; [process_statement_of_accounts.py L588–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L588-L606) `send_emails`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_for_process_soa_ar`, `TestProcessStatementOfAccounts.test_auto_email_recovers_missed_runs_and_preserves_schedule`, `TestProcessStatementOfAccounts.test_auto_email_updates_filter_duration_without_resetting_schedule`

---

<a id="e-acc-budget-275"></a>

### E-ACC-BUDGET-275 · Dispatch due statements

`automation` · trigger `scheduler:daily_maintenance` · applies to Process Statement Of Accounts · confidence high

Daily maintenance and the exposed POST require permission on Process Statement Of Accounts. Visit General Ledger then Accounts Receivable. List accessible automatic configurations with end or posting date respectively no later than today and start unset or no later than today. No explicit order or limit is requested. Invoke sending once per name with scheduler flag and return true even for no matches.

**Conditions**

- Daily maintenance and the exposed POST require permission on Process Statement Of Accounts.

**Refused when**

- A failed document type permission check prevents dispatch.

**Evidence** [process_statement_of_accounts.py L609–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L609-L620) `send_auto_email`; [hooks.py L569–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L589) `<module>`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_respects_start_date`, `TestProcessStatementOfAccounts.test_auto_email_recovers_missed_runs_and_preserves_schedule`

---

<a id="e-acc-budget-276"></a>

### E-ACC-BUDGET-276 · Send or download saved configurations

`integration` · trigger `client` · applies to Process Statement Of Accounts · confidence high

The properties action opens customer customization. Refresh offers sending and downloading only for saved records. Send by name and display a queued or no-data indication based on the response. Probe the encoded download URL with GET, reporting empty results or navigating to it on success. On error show the first server message if available or retry guidance.

**Conditions**

- The properties action opens customer customization. Refresh offers sending and downloading only for saved records.

**Refused when**

- Unsaved edits block sending and prompt saving.
- Unsaved edits block download and prompt saving.

**Evidence** [process_statement_of_accounts.js L4–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L4-L57) `<module>`

---

<a id="e-acc-budget-277"></a>

### E-ACC-BUDGET-277 · Restrict statement choices

`defaulting` · trigger `client` · applies to Process Statement Of Accounts · confidence high

On load restrict currency to enabled choices and account, cost center and project to the selected company. Offer enabled Jinja report formats matching the chosen report. For local records set start to one month before today and end to today.

**Conditions**

- On load restrict currency to enabled choices and account, cost center and project to the selected company.

**Refused when**

- Account lookup without company asks for a company first.
- Cost center lookup without company asks for a company first.
- Project lookup without company asks for a company first.

**Evidence** [process_statement_of_accounts.js L58–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L58-L110) `<module>`

---

<a id="e-acc-budget-278"></a>

### E-ACC-BUDGET-278 · Respond to configuration changes

`defaulting` · trigger `client` · applies to Process Statement Of Accounts · confidence high

Company changes clear account, centers and projects and apply the company's default letterhead if field and value exist. Report changes reinstall matching enabled Jinja report format and company account filters, limiting accounts to Receivable for receivables. Collection changes clear its name and relabel the picker for nonblank types. Frequency changes set start to today unless empty, which clears it.

**Conditions**

- Company changes clear account, centers and projects and apply the company's default letterhead if field and value exist.

**Evidence** [process_statement_of_accounts.js L111–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L111-L151) `<module>`; [utils.js L583–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L583-L590) `<module>`

---

<a id="e-acc-budget-279"></a>

### E-ACC-BUDGET-279 · Replace the customer audience

`integration` · trigger `client` · applies to Process Statement Of Accounts · confidence high

Fetch requires a collection name and sends type, name and primary requirement. Only a successful nonempty result replaces the entire table. Append each customer identifier and primary and billing addresses then refresh.

**Conditions**

- Fetch requires a collection name and sends type, name and primary requirement.

**Refused when**

- A missing name prompts for the chosen collection.
- An empty result reports no matching customers without clearing the table.

**Evidence** [process_statement_of_accounts.js L153–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L153-L183) `<module>`

---

<a id="e-acc-budget-280"></a>

### E-ACC-BUDGET-280 · Populate a manually selected customer

`defaulting` · trigger `client` · applies to Process Statement Of Accounts · confidence high

A blank row selection does nothing. Otherwise request both emails with the parent primary requirement. When the response lacks a truthy `exe` flag and contains values, set the first as primary and second as billing.

**Conditions**

- A blank row selection does nothing.

**Porting notes**

- No check rejects a late response after changing the customer.

**Evidence** [process_statement_of_accounts.js L186–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L186-L211) `<module>`

---

<a id="e-acc-budget-281"></a>

### E-ACC-BUDGET-281 · Normalize row inputs

`defaulting` · trigger `before_validate` · applies to Financial Report Template · confidence high

Before validation clear balance type for every source except Account Data and remove formulas for Blank Line, Column Break and Section Break. Then trim both ends of every truthy reference and remaining formula. Whitespace-only values become empty.

**Conditions**

- Before validation clear balance type for every source except Account Data and remove formulas for Blank Line, Column Break and Section Break.

**Evidence** [financial_report_template.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L35-L43) `FinancialReportTemplate.before_validate`; [financial_report_template.py L45–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L45-L53) `FinancialReportTemplate.clear_hidden_fields`

**Tests cited** `TestLineReferenceNames.test_surrounding_spaces_are_normalised_before_validation`, `TestLineReferenceNames.test_validation_does_not_modify_the_row`

---

<a id="e-acc-budget-282"></a>

### E-ACC-BUDGET-282 · Run template checks

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Saving constructs structure, dependency and row validators for the same template. Collect reference issues before required-field issues, then dependency issues, then each row's formula issues in template order. Notify once after merging results.

**Conditions**

- Saving constructs structure, dependency and row validators for the same template.

**Evidence** [financial_report_template.py L55–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L55-L58) `FinancialReportTemplate.validate`; [financial_report_validation.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L148-L154) `TemplateValidator.__init__`; [financial_report_validation.py L156–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L156-L167) `TemplateValidator.validate`; [financial_report_validation.py L177–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L177-L183) `TemplateStructureValidator.validate`

---

<a id="e-acc-budget-283"></a>

### E-ACC-BUDGET-283 · Export standard templates

`integration` · trigger `on_update` · applies to Financial Report Template · confidence high

On update with an assigned module request standard document export then category export. Standard file creation requires developer mode outside imports. Write module JSON and an initializer using normalized document type and name directories. No module skips both calls.

**Conditions**

- On update with an assigned module request standard document export then category export.

**Settings**

- Site `developer_mode` controls file generation.

**Evidence** [financial_report_template.py L60–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L60-L61) `FinancialReportTemplate.on_update`; [financial_report_template.py L66–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L66-L73) `FinancialReportTemplate._export_template`; [utils.py L28–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/modules/utils.py#L28-L43) `<module>`

---

<a id="e-acc-budget-284"></a>

### E-ACC-BUDGET-284 · Delete template files

`integration` · trigger `on_trash` · applies to Financial Report Template · confidence high

On trash require a module and developer mode. Recursively remove the normalized document name directory under the module's financial report template directory, ignoring filesystem errors. Shared categories remain outside that directory.

**Conditions**

- On trash require a module and developer mode.

**Evidence** [financial_report_template.py L63–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L63-L64) `FinancialReportTemplate.on_trash`; [financial_report_template.py L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L75-L82) `FinancialReportTemplate._delete_template`

---

<a id="e-acc-budget-285"></a>

### E-ACC-BUDGET-285 · Identify portable categories

`integration` · trigger `on_update` · applies to Financial Report Template · confidence high

Require a module, developer mode and no import. From Account Data rows collect `account_category` values excluding like and not like. Skip export without names. Otherwise use the module's shared category JSON file.

**Conditions**

- Require a module, developer mode and no import.

**Evidence** [financial_report_template.py L84–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L84-L106) `FinancialReportTemplate._export_account_categories`

---

<a id="e-acc-budget-286"></a>

### E-ACC-BUDGET-286 · Merge category definitions

`integration` · trigger `on_update` · applies to Financial Report Template · confidence high

For an existing file index parsed records by category name, starting empty on malformed JSON or missing keys. Fetch names and descriptions matching the extracted names, replacing matching definitions while retaining unrelated ones. Sort by category name, ensure the directory exists and rewrite with two-space indentation.

**Conditions**

- For an existing file index parsed records by category name, starting empty on malformed JSON or missing keys.

**Porting notes**

- Parallel exports can lose updates because the read and rewrite have no file lock.

**Evidence** [financial_report_template.py L108–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L108-L137) `FinancialReportTemplate._export_account_categories`

---

<a id="e-acc-budget-287"></a>

### E-ACC-BUDGET-287 · Choose template providers

`automation` · trigger `called-by:sync_financial_report_templates` · applies to Financial Report Template · confidence high

Company update invokes synchronization before creating accounts when no account below cancelled status exists for the company and chart setup is not suppressed. The account-category migration also invokes it without arguments. An existing company argument skips synchronization. Otherwise read any selected chart and visit installed applications in order, skipping only ERPNext when that chart suppresses default templates.

**Conditions**

- Company update invokes synchronization before creating accounts when no account below cancelled status exists for the company and chart setup is not suppressed. The account-category migration also invokes it without arguments.

**Settings**

- Chart `disable_default_financial_report_template` defaults false and suppresses ERPNext imports.

**Evidence** [financial_report_template.py L140–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L140-L162) `sync_financial_report_templates`; [company.py L441–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L445) `<module>`; [update_account_categories_for_existing_accounts.py L14–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/update_account_categories_for_existing_accounts.py#L14-L20) `<module>`

---

<a id="e-acc-budget-288"></a>

### E-ACC-BUDGET-288 · Import categories first

`automation` · trigger `called-by:_sync_templates_for` · applies to Financial Report Template · confidence high

For each registered application module with a financial template directory, import its shared category file if present. Skip empty lists and missing or already known names. Construct Account Category records using the supplied category names and bulk insert new records, suppressing repeated names within the file. Collect template files whose JSON basename matches the containing subdirectory, without explicit sorting.

**Conditions**

- For each registered application module with a financial template directory, import its shared category file if present.

**Evidence** [financial_report_template.py L165–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L165-L181) `_sync_templates_for`; [account_category.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L10-L10) `<module>`; [account_category.py L59–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L59-L96) `<module>`

---

<a id="e-acc-budget-289"></a>

### E-ACC-BUDGET-289 · Install only missing templates

`automation` · trigger `called-by:_sync_templates_for` · applies to Financial Report Template · confidence high

Without collected files return before changing flags. Set the import flag, parse each file and check existence by template name. Only absent templates are inserted with mandatory checks, permissions and validation bypass flags. Reset the import flag to false after the loop.

**Conditions**

- Without collected files return before changing flags.

**Porting notes**

- An exception can leave the import flag set and a successful run does not restore a previous true value.

**Evidence** [financial_report_template.py L182–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L182-L202) `_sync_templates_for`

---

<a id="e-acc-budget-290"></a>

### E-ACC-BUDGET-290 · Present validation results

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Issues carry an optional row index and details defaulting to an empty mapping. Append warnings and errors independently when merging, preserving order. Only errors affect validity. Prefix truthy row numbers, escape rendered issue strings, separate messages by double breaks and show orange warnings first.

**Conditions**

- Issues carry an optional row index and details defaulting to an empty mapping.

**Refused when**

- A nonempty rendered error list blocks processing and displays all escaped errors.

**Evidence** [financial_report_validation.py L81–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L81-L91) `ValidationIssue.__post_init__`; [financial_report_validation.py L93–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L93-L96) `ValidationIssue.__str__`; [financial_report_validation.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L105-L106) `ValidationResult.is_valid`; [financial_report_validation.py L109–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L109-L110) `ValidationResult.has_warnings`; [financial_report_validation.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L113-L114) `ValidationResult.error_count`; [financial_report_validation.py L117–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L117-L118) `ValidationResult.warning_count`; [financial_report_validation.py L120–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L120-L123) `ValidationResult.merge`; [financial_report_validation.py L125–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L125-L127) `ValidationResult.add_error`; [financial_report_validation.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L129-L131) `ValidationResult.add_warning`; [financial_report_validation.py L133–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L133-L142) `ValidationResult.notify_user`

**Tests cited** `TestAccountFilter.test_error_message_labels_and_escapes_field`, `TestLineReferenceNames.test_invalid_reference_code_is_escaped`

---

<a id="e-acc-budget-291"></a>

### E-ACC-BUDGET-291 · Validate formula names

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Skip blank references. Require an ASCII letter first followed only by ASCII letters, digits or underscores. Reject language keywords and names of shared formula functions after syntax passes. Independently record each exact code, including invalid ones, for case-sensitive duplicate checking.

**Conditions**

- Skip blank references. Require an ASCII letter first followed only by ASCII letters, digits or underscores.

**Refused when**

- Invalid syntax reports the row and required identifier format.
- A reserved code is refused with the offending name.
- Every repeated code yields a duplicate error for its row.

**Evidence** [financial_report_validation.py L185–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L185-L225) `TemplateStructureValidator._validate_reference_codes`; [financial_report_validation.py L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L19-L29) `<module>`

**Tests cited** `TestLineReferenceNames.test_plain_codes_are_accepted`, `TestLineReferenceNames.test_hyphen_is_rejected`, `TestLineReferenceNames.test_python_keyword_is_rejected`, `TestLineReferenceNames.test_formula_function_name_is_rejected`, `TestLineReferenceNames.test_invalid_reference_code_is_escaped`

---

<a id="e-acc-budget-292"></a>

### E-ACC-BUDGET-292 · Require source-specific inputs

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Account Data requires a balance type. Account Data, Calculated Amount and Custom API all require a populated formula field. Use the source-specific label for account filter, formula or method path. Layout rows skip these requirements.

**Conditions**

- Account Data requires a balance type. Account Data, Calculated Amount and Custom API all require a populated formula field.

**Refused when**

- An account row without a balance type reports that missing selection.
- A missing required source expression identifies the row and required input.

**Evidence** [financial_report_validation.py L227–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L227-L254) `TemplateStructureValidator._validate_required_fields`; [financial_report_validation.py L72–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L72-L78) `get_formula_field_label`

---

<a id="e-acc-budget-293"></a>

### E-ACC-BUDGET-293 · Match formula references

`report` · trigger `validate` · applies to Financial Report Template · confidence high

For each available code in supplied order, search the formula for a literal case-sensitive match with word boundaries on both sides. Escape pattern metacharacters and return each matching candidate once. Do not infer missing codes from other tokens or match substrings.

**Conditions**

- For each available code in supplied order, search the formula for a literal case-sensitive match with word boundaries on both sides.

**Evidence** [financial_report_validation.py L573–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L573-L580) `extract_reference_codes_from_formula`

**Tests cited** `TestDependencyResolver.test_extract_from_complex_formulas`, `TestDependencyResolver.test_extract_references_with_math_functions`, `TestDependencyResolver.test_extract_accurate_reference_matching`, `TestDependencyResolver.test_prevent_partial_reference_matches`

---

<a id="e-acc-budget-294"></a>

### E-ACC-BUDGET-294 · Build the calculation graph

`state` · trigger `validate` · applies to Financial Report Template · confidence high

Gather all populated template codes, including other source types. For each coded Calculated Amount with a formula extract references to known codes excluding itself. Store only nonempty dependency lists by code. A separate check handles self-reference.

**Conditions**

- Gather all populated template codes, including other source types.

**Evidence** [financial_report_validation.py L258–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L258-L260) `DependencyValidator.__init__`; [financial_report_validation.py L262–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L262-L263) `DependencyValidator.validate`; [financial_report_validation.py L265–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L265-L282) `DependencyValidator._build_dependency_graph`

**Tests cited** `TestDependencyResolver.test_resolve_simple_dependency`, `TestDependencyResolver.test_resolve_cross_datasource_dependencies`, `TestDependencyResolver.test_handle_empty_reference_codes`, `TestDependencyResolver.test_handle_valid_missing_references`

---

<a id="e-acc-budget-295"></a>

### E-ACC-BUDGET-295 · Detect formula cycles

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Start each unvisited graph key with an empty traversal path. Mark nodes active on entry, append the code and traverse neighbors with independent path copies. Skip keys absent from the graph and finished nodes. Revisiting an active node records the path suffix beginning at its first appearance plus that node again. Mark each fully explored node finished.

**Conditions**

- Start each unvisited graph key with an empty traversal path.

**Refused when**

- A circular chain blocks validation and identifies the closed path.

**Evidence** [financial_report_validation.py L284–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L284-L328) `DependencyValidator._validate_circular_dependencies`; [financial_report_validation.py L298–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L298-L322) `DependencyValidator._validate_circular_dependencies.dfs`

**Tests cited** `TestDependencyResolver.test_detect_circular_dependency`

---

<a id="e-acc-budget-296"></a>

### E-ACC-BUDGET-296 · Dispatch formula checks

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Initialize the calculation validator with every nonempty template reference and create an account filter validator. Skip false expressions. Dispatch Calculated Amount, Account Data and Custom API to their respective checks and leave all other sources without formula issues.

**Conditions**

- Initialize the calculation validator with every nonempty template reference and create an account filter validator.

**Evidence** [financial_report_validation.py L511–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L511-L515) `FormulaValidator.__init__`; [financial_report_validation.py L517–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L517-L532) `FormulaValidator.validate`

---

<a id="e-acc-budget-297"></a>

### E-ACC-BUDGET-297 · Test formula structure

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Only calculated rows enter this check. Trim string formulas and substitute empty text for absent or nonstring input. Compare counts of opening and closing parentheses. If unequal report immediately and skip remaining checks. Otherwise record any reference to the row's own populated code without suppressing trial evaluation.

**Conditions**

- Only calculated rows enter this check. Trim string formulas and substitute empty text for absent or nonstring input.

**Refused when**

- Different counts report unbalanced parentheses.
- A formula using its own reference reports the recursive code.

**Evidence** [financial_report_validation.py L337–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L337-L366) `CalculationFormulaValidator.validate`; [financial_report_validation.py L379–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L379-L383) `CalculationFormulaValidator._preprocess_formula`; [financial_report_validation.py L386–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L386-L387) `CalculationFormulaValidator._are_parentheses_balanced`

**Tests cited** `TestCalculationFormula.test_broken_formulas_are_rejected`

---

<a id="e-acc-budget-298"></a>

### E-ACC-BUDGET-298 · Evaluate a sample formula

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

For a structurally eligible calculation assign every available code a floating one, then overlay `abs`, `round`, `min`, `max`, `sum`, `sqrt`, `pow`, `ceil` and `floor`. Normalize Unicode compatibility forms and evaluate a restricted expression without ordinary builtins, retaining guarded access and numeric globals including integer and floating conversions. Reject assignment expressions and lambdas. Require integer or floating result, including boolean as an integer subtype. Division by zero alone is acceptable in this trial.

**Conditions**

- For a structurally eligible calculation assign every available code a floating one, then overlay `abs`, `round`, `min`, `max`, `sum`, `sqrt`, `pow`, `ceil` and `floor`.

**Refused when**

- A nonnumeric result reports the returned type.
- Other evaluation failures, including blocked syntax, reject the formula with the reason.

**Evidence** [financial_report_validation.py L367–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L367-L377) `CalculationFormulaValidator.validate`; [financial_report_validation.py L389–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L389-L403) `CalculationFormulaValidator._test_formula_evaluation`; [financial_report_validation.py L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L19-L29) `<module>`; [safe_exec.py L139–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L139-L152) `<module>`; [safe_exec.py L186–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L186-L192) `<module>`; [safe_exec.py L1181–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L1181-L1192) `<module>`

**Tests cited** `TestFormulaEnvironment.test_validator_keeps_reference_codes_named_like_builtins`, `TestFormulaEnvironment.test_rounding_matches_math_module`, `TestCalculationFormula.test_division_by_zero_is_not_a_validation_error`, `TestCalculationFormula.test_broken_formulas_are_rejected`

---

<a id="e-acc-budget-299"></a>

### E-ACC-BUDGET-299 · Parse account filters

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Use supplied nonempty allowed columns or the Account metadata's valid columns. Ordinary row validation skips non-account sources. Direct filter validation always parses the expression as JSON and applies recursive structure checks, passing the advanced flag through. Record the first structure problem as a labeled row issue.

**Conditions**

- Use supplied nonempty allowed columns or the Account metadata's valid columns.

**Refused when**

- Malformed JSON reports the parser error under the account filter label.
- Invalid structure reports its first reason for the row.

**Evidence** [financial_report_validation.py L409–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L409-L411) `AccountFilterValidator.__init__`; [financial_report_validation.py L413–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L413-L418) `AccountFilterValidator.validate`; [financial_report_validation.py L420–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L420-L457) `AccountFilterValidator.validate_filter`

**Tests cited** `TestAccountFilter.test_validate_filter_enforces_allow_list_without_data_source`, `TestAccountFilter.test_validate_gate_still_opts_out_for_non_account_data`, `TestAccountFilter.test_error_message_labels_and_escapes_field`

---

<a id="e-acc-budget-300"></a>

### E-ACC-BUDGET-300 · Check simple filter triples

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

A list must contain exactly field, operator and value. Field and operator must be strings. Require an allowed field and a case-folded operator in the database map. This includes arithmetic, equality and inequality, ordered comparisons including reversed equality spellings, membership and negated membership, like, ilike, not like, regex, between, is and timespan. Only membership and negated membership explicitly require lists here.

**Conditions**

- A list must contain exactly field, operator and value. Field and operator must be strings.

**Refused when**

- Wrong length reports the required triple.
- Nontext field or operator is refused as the wrong type.
- Unknown fields are identified as invalid Account columns.
- Unknown operators are refused by name.
- A scalar membership argument requires a list.

**Evidence** [financial_report_validation.py L459–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L459-L484) `AccountFilterValidator._validate_filter_structure`; [operator_map.py L138–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L138-L161) `<module>`

**Tests cited** `TestFilterOperatorCase.test_uppercase_in_requires_a_list_value`, `TestFilterOperatorCase.test_uppercase_in_accepts_a_list_value`

---

<a id="e-acc-budget-301"></a>

### E-ACC-BUDGET-301 · Validate nested conditions

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

For a dictionary require a single key matching and or or after lowercasing. Its original key must hold a nonempty list. Recursively validate each child and return the first failure without relaxing checks for advanced mode. Only lists and dictionaries are legal.

**Conditions**

- For a dictionary require a single key matching and or or after lowercasing.

**Refused when**

- Multiple or absent keys require exactly one logical operator.
- Unknown keys require conjunction or disjunction.
- A missing, empty or non-list operand requires subconditions.
- Other shapes require a list or mapping.

**Evidence** [financial_report_validation.py L486–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L486-L507) `AccountFilterValidator._validate_filter_structure`

**Tests cited** `TestFilterExpressionParser.test_parse_malformed_logical_conditions`

---

<a id="e-acc-budget-302"></a>

### E-ACC-BUDGET-302 · Authorize custom report methods

`permission` · trigger `called-by:get_valid_api_method` · applies to Financial Report Template · confidence high

Before importing any custom method require a string exactly matching an installed application's current `financial_report_template_methods` registration. Resolve it, enforce framework whitelisting and require GET among allowed methods, treating missing method metadata as empty. Return the callable on success. Registration and verb errors escape the path and include a supplied nonzero row index.

**Conditions**

- Before importing any custom method require a string exactly matching an installed application's current `financial_report_template_methods` registration.

**Settings**

- The base `financial_report_template_methods` hook is empty.

**Refused when**

- Unregistered or nonstring paths are refused as unauthorized before import.
- A non-whitelisted method fails the framework permission check.
- A registered method lacking GET permission is refused as an unsupported method.

**Evidence** [financial_report_validation.py L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L32-L58) `get_valid_api_method`; [financial_report_validation.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L61-L62) `is_registered_api_method`; [financial_report_validation.py L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L65-L69) `throw_api_method_error`; [hooks.py L827–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L827-L827) `<module>`

**Tests cited** `TestCustomAPIValidation.test_get_valid_api_method`, `TestCustomAPIValidation.test_unregistered_get_method_is_rejected`, `TestCustomAPIValidation.test_registration_is_checked_before_import`, `TestCustomAPIValidation.test_registration_needs_exact_path`, `TestCustomAPIValidation.test_malformed_paths_are_rejected`, `TestCustomAPIValidation.test_request_cannot_register_method`

---

<a id="e-acc-budget-303"></a>

### E-ACC-BUDGET-303 · Validate saved API paths

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

When a Custom API expression lacks a dot, record a format issue and stop that check. Otherwise run authorization. Catch all failures as row errors and clear the last framework message for permission or validation exceptions to avoid duplicate feedback.

**Conditions**

- When a Custom API expression lacks a dot, record a format issue and stop that check.

**Refused when**

- A path without a dot prompts for a qualified method.
- Permission failures explain the registration, whitelist and GET requirements.
- Other failures report the validation reason.

**Evidence** [financial_report_validation.py L534–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L534-L570) `FormulaValidator._validate_custom_api`

**Tests cited** `TestCustomAPIValidation.test_save_rejects_invalid_api_methods`, `TestCustomAPIValidation.test_save_allows_registered_get_method`, `TestCustomAPIValidation.test_edit_cannot_add_unregistered_method`, `TestCustomAPIValidation.test_validation_keeps_message_log_clean`

---

<a id="e-acc-budget-304"></a>

### E-ACC-BUDGET-304 · Open coverage and reports

`integration` · trigger `client` · applies to Financial Report Template · confidence high

Only saved templates with rows receive coverage and report buttons. Use selected children for coverage or all rows when none selected. Open the query report named by report type with the document as template filter. An empty table after saving prompts for a row without blocking that save.

**Conditions**

- Only saved templates with rows receive coverage and report buttons.

**Evidence** [financial_report_template.js L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L4-L30) `<module>`

---

<a id="e-acc-budget-305"></a>

### E-ACC-BUDGET-305 · Adapt formula guidance

`defaulting` · trigger `client` · applies to Financial Report Template · confidence high

On source change or row render update the formula label, help and basic filter editor. Where fields exist, label the input as an account filter or API method path for those sources and as a calculation otherwise. With a source, explain account predicates, calculation references, registered read-only GET methods returning one number per period or spacing and break semantics according to the selection.

**Conditions**

- On source change or row render update the formula label, help and basic filter editor.

**Evidence** [financial_report_template.js L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L32-L58) `<module>`; [financial_report_template.js L288–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L288-L314) `<module>`; [financial_report_template.js L325–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L325-L440) `<module>`

---

<a id="e-acc-budget-306"></a>

### E-ACC-BUDGET-306 · Synchronize basic filters

`state` · trigger `client` · applies to Financial Report Template · confidence high

Only nonadvanced Account Data opens the visual editor on row display, source or advanced-mode changes. Clear its container. Parse JSON as one array condition or the contents of a lowercase conjunction. Alert in red on malformed input. Prefix saved conditions with Account for the editor. On change remove the document prefix and keep field, operator and value. Serialize multiple filters under conjunction, a single one directly or an undefined first value for none.

**Conditions**

- Only nonadvanced Account Data opens the visual editor on row display, source or advanced-mode changes.

**Evidence** [financial_report_template.js L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L32-L58) `<module>`; [financial_report_template.js L62–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L62-L114) `<module>`

---

<a id="e-acc-budget-307"></a>

### E-ACC-BUDGET-307 · Lock complex filters

`state` · trigger `client` · applies to Financial Report Template · confidence high

On row render or formula change, recognize advanced mode only for Account Data with a truthy lowercase disjunction or a lowercase conjunction containing a nonarray child. Invalid JSON logs a warning and counts as simple, as do plain arrays. Make the advanced flag read-only exactly for complex inputs and force it on with grid refresh if needed. A simple formula unlocks without clearing it.

**Conditions**

- On row render or formula change, recognize advanced mode only for Account Data with a truthy lowercase disjunction or a lowercase conjunction containing a nonarray child.

**Evidence** [financial_report_template.js L42–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L42-L56) `<module>`; [financial_report_template.js L116–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L116-L146) `<module>`

---

<a id="e-acc-budget-308"></a>

### E-ACC-BUDGET-308 · Initialize coverage view

`defaulting` · trigger `client` · applies to Financial Report Template · confidence high

Limit the selection to Account Data and alert and stop if none remain. Require company defaulted from user and a view defaulting to included accounts for explicit selection or missing accounts otherwise. Show selection guidance only without selection. Show the tree when company exists. Refresh immediately, on changed populated company and on view change, also changing the title for the chosen view.

**Conditions**

- Limit the selection to Account Data and alert and stop if none remain.

**Evidence** [financial_report_template.js L150–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L150-L219) `<module>`

---

<a id="e-acc-budget-309"></a>

### E-ACC-BUDGET-309 · Prune the account preview

`report` · trigger `client` · applies to Financial Report Template · confidence high

Each refresh clears the tree and queries filtered accounts with company and account rows. Load a read-only company-rooted account tree using returned names and the missing-mode flag. Remove empty child groups, then repeatedly remove references to removed groups and newly empty parents before rendering. No tree actions are offered.

**Conditions**

- Each refresh clears the tree and queries filtered accounts with company and account rows.

**Evidence** [financial_report_template.js L221–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L221-L285) `<module>`

---
