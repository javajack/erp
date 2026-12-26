---
title: "E-ACC-BUDGET: rules 241 to 360"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-241"></a>

### E-ACC-BUDGET-241 · Isolate worker transactions

`automation` · trigger `called-by:process_all` · applies to Subscription · confidence high

For each supplied name load the subscription and process it at the supplied optional posting date. Commit each success outside tests. Roll back validation failures, log on the loaded subscription and continue. Other exceptions propagate and there is no fresh cancelled-status filter in this loop.

**Conditions**

- For each supplied name load the subscription and process it at the supplied optional posting date.

**Edge cases**

- The error log call uses the subscription loaded in the loop, so a validation failure while loading would log against the previously loaded one, or fail if none was loaded.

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

The properties action opens customer customization. Refresh offers sending and downloading only for saved records. Send by name and display a queued or no-data indication based on the response. Probe the encoded download URL with GET, reporting empty results or navigating to it on success. On error show the first server message if available or retry guidance. If the form has unsaved changes, both Send and Download refuse to proceed and ask the user to save first.

**Conditions**

- The properties action opens customer customization. Refresh offers sending and downloading only for saved records.

**Refused when**

- Send is chosen while the form has unsaved changes: the user is told to save first.
- Download is chosen while the form has unsaved changes: the user is told to save first.

**Evidence** [process_statement_of_accounts.js L4–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L4-L57) `<module>`

---

<a id="e-acc-budget-277"></a>

### E-ACC-BUDGET-277 · Restrict statement choices

`defaulting` · trigger `client` · applies to Process Statement Of Accounts · confidence high

When the Process Statement Of Accounts form loads, the currency picker offers only enabled currencies, and the account, cost center and project pickers are limited to the selected company. Opening any of those three pickers without a company is refused. The print format picker offers enabled Jinja report formats for the chosen report. For a new local record the browser sets `from_date` to one month before today and `to_date` to today.

**Conditions**

- The form is loading in the browser.

**Refused when**

- The account picker is opened before a company is set.
- The cost center picker is opened before a company is set.
- The project picker is opened before a company is set.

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

The fetch button of Process Statement Of Accounts requires `collection_name`; without it the user is asked to enter the name for the chosen `customer_collection`. It sends the collection type, the name and `primary_mandatory` to the server method `fetch_customers`. A non-empty successful result replaces the whole `customers` table with each customer identifier, `primary_email` and `billing_email`. An empty successful result is reported as an error and leaves the table as it was.

**Conditions**

- The user presses the fetch button.

**Refused when**

- No collection name is chosen.
- The server returns no customers for the selected options.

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

Before a template is validated, the balance type (`balance_type`) is cleared on every row whose data source is not Account Data, and the formula is cleared on Blank Line, Column Break and Section Break rows. Then every non-empty reference code and every remaining formula is stripped of leading and trailing whitespace, so a whitespace-only value becomes empty.

**Conditions**

- The document is being saved and validation has not been bypassed.

**Evidence** [financial_report_template.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L35-L43) `FinancialReportTemplate.before_validate`; [financial_report_template.py L45–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L45-L53) `FinancialReportTemplate.clear_hidden_fields`

**Tests cited** `TestLineReferenceNames.test_surrounding_spaces_are_normalised_before_validation`, `TestLineReferenceNames.test_validation_does_not_modify_the_row`

---

<a id="e-acc-budget-282"></a>

### E-ACC-BUDGET-282 · Run template checks

`validation` · trigger `validate` · applies to Financial Report Template · confidence high

Saving a template runs, in this order, the line reference checks, the required field checks, the circular dependency check, and then the formula checks of each row in template order. All errors and warnings are merged and the user is told once, after every check has run.

**Conditions**

- The document is being saved; templates installed with validation bypassed are not checked.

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

`state` · trigger `validate, and called-by:DependencyResolver when a financial statement report runs from the template` · applies to Financial Report Template · confidence high

Gather all populated template codes, including other source types. For each coded Calculated Amount with a formula extract references to known codes excluding itself. Store only nonempty dependency lists by code. A separate check handles self-reference.

**Conditions**

- Gather all populated template codes, including other source types.

**Edge cases**

- When two calculated rows share a reference code, the dependency list of the later one replaces that of the earlier one.

**Evidence** [financial_report_validation.py L258–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L258-L260) `DependencyValidator.__init__`; [financial_report_validation.py L262–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L262-L263) `DependencyValidator.validate`; [financial_report_validation.py L265–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L265-L282) `DependencyValidator._build_dependency_graph`

**Tests cited** `TestDependencyResolver.test_resolve_simple_dependency`, `TestDependencyResolver.test_resolve_cross_datasource_dependencies`, `TestDependencyResolver.test_handle_empty_reference_codes`, `TestDependencyResolver.test_handle_valid_missing_references`

---

<a id="e-acc-budget-295"></a>

### E-ACC-BUDGET-295 · Detect formula cycles

`validation` · trigger `validate, and called-by:DependencyResolver when a financial statement report runs from the template` · applies to Financial Report Template · confidence high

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

`validation` · trigger `validate, and called-by:FormulaCalculator.evaluate_formula when a report runs` · applies to Financial Report Template · confidence high

Only calculated rows enter this check. Trim string formulas and substitute empty text for absent or nonstring input. Compare counts of opening and closing parentheses. If unequal report immediately and skip remaining checks. Otherwise record any reference to the row's own populated code without suppressing trial evaluation.

**Conditions**

- Only calculated rows enter this check. Trim string formulas and substitute empty text for absent or nonstring input.

**Refused when**

- Different counts report unbalanced parentheses.
- A formula using its own reference reports the recursive code.

**Edge cases**

- During a report run the known codes are only those of lines already computed, and issues are logged rather than shown.

**Evidence** [financial_report_validation.py L337–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L337-L366) `CalculationFormulaValidator.validate`; [financial_report_validation.py L379–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L379-L383) `CalculationFormulaValidator._preprocess_formula`; [financial_report_validation.py L386–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L386-L387) `CalculationFormulaValidator._are_parentheses_balanced`

**Tests cited** `TestCalculationFormula.test_broken_formulas_are_rejected`

---

<a id="e-acc-budget-298"></a>

### E-ACC-BUDGET-298 · Evaluate a sample formula

`validation` · trigger `validate, and called-by:FormulaCalculator.evaluate_formula when a report runs` · applies to Financial Report Template · confidence high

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

`validation` · trigger `validate, and called-by:FilterExpressionParser.build_condition when a report or account preview runs` · applies to Financial Report Template · confidence high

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

`permission` · trigger `called-by:FormulaValidator._validate_custom_api on save, and RowProcessor._validate_api_rows and RowProcessor._process_api_row when a report runs` · applies to Financial Report Template · confidence high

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

<a id="e-acc-budget-310"></a>

### E-ACC-BUDGET-310 · Form-level flags of the package documents

`data-model` · trigger `metadata` · applies to Bisect Accounting Statements, Bisect Nodes, Budget, Dunning, Budget Account, Process Statement Of Accounts Customer, Subscription Invoice, Subscription Plan Detail, Subscription Settings · confidence high

Several definitions set form-level flags. Bisect Accounting Statements and Bisect Nodes are marked `read_only` and open in the List view. Budget sets `allow_import`, so records can be data imported. Dunning sets `allow_events_in_timeline`. Budget Account, Process Statement Of Accounts Customer, Subscription Invoice, Subscription Plan Detail and Subscription Settings set `quick_entry`.

**Evidence** [bisect_accounting_statements.json L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L191-L191) `<module>`; [bisect_accounting_statements.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L5-L5) `<module>`; [bisect_nodes.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.json#L5-L5) `<module>`; [bisect_nodes.json L94–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.json#L94-L94) `<module>`; [budget.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L3-L3) `<module>`; [dunning.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L3-L3) `<module>`; [budget_account.json L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_account/budget_account.json#L38-L38) `<module>`; [process_statement_of_accounts_customer.json L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_customer/process_statement_of_accounts_customer.json#L50-L50) `<module>`; [subscription_invoice.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_invoice/subscription_invoice.json#L39-L39) `<module>`; [subscription_plan_detail.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan_detail/subscription_plan_detail.json#L36-L36) `<module>`; [subscription_settings.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L76-L76) `<module>`; [bisect_accounting_statements.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L1-L18) `<module>`

---

<a id="e-acc-budget-311"></a>

### E-ACC-BUDGET-311 · Connected documents shown for dunning types and subscriptions

`data-model` · trigger `metadata` · applies to Dunning Type, Subscription · confidence high

A Dunning Type lists as connected documents the Dunning records that name it in `dunning_type`. A Subscription lists as connected documents the Purchase Invoice and Sales Invoice records whose `subscription` field names it. These entries are navigation links only.

**Evidence** [dunning_type.json L106–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.json#L106-L111) `<module>`; [subscription.json L261–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L261-L273) `<module>`; [dunning_type.py L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L1-L8) `<module>`; [subscription.py L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L10) `<module>`

---

<a id="e-acc-budget-312"></a>

### E-ACC-BUDGET-312 · Segment identifier and default bullet constants of report output

`data-model` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

The report engine names each column segment by the prefix `seg_` followed by the segment index. The default bullet prefix for detail rows is a bullet character followed by a space (`DEFAULT_BULLET_PREFIX`), and it is attached to every row recognised as a detail row.

**Evidence** [financial_report_engine.py L43–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L43-L44) `<module>`; [financial_report_engine.py L146–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L146-L149) `<module>`; [financial_report_engine.py L1461–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1461-L1464) `<module>`

---

<a id="e-acc-budget-313"></a>

### E-ACC-BUDGET-313 · Tree rebuild runs before date validation

`state` · trigger `api:erpnext.accounts.doctype.bisect_accounting_statements.bisect_accounting_statements.BisectAccountingStatements.build_tree` · applies to Bisect Accounting Statements, Bisect Nodes · confidence medium

The rebuild request deletes every Bisect Nodes record and builds the new tree before the investigation is saved, so the date order check of the save happens only after the tree is built. The text format is guessed from `from_date` and used to parse both `from_date` and `to_date`. Only the `algorithm` values BFS and DFS build nodes. The current node is the first record found without a `root`, and the node tables are shared by all users of this single settings record.

**Edge cases**

- If `from_date` is after `to_date`, halving a negative day span can create a child with the same negative span again, so the build may never finish before validation is reached.

**Porting notes**

- Validate the date order before building, and keep the tree per investigation.

**Evidence** [bisect_accounting_statements.py L124–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L124-L146) `BisectAccountingStatements.build_tree`; [bisect_accounting_statements.py L59–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L59-L82) `BisectAccountingStatements.bfs`; [bisect_accounting_statements.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L40-L46) `BisectAccountingStatements.validate_dates`

---

<a id="e-acc-budget-314"></a>

### E-ACC-BUDGET-314 · Navigation is a saving POST request

`state` · trigger `api:erpnext.accounts.doctype.bisect_accounting_statements.bisect_accounting_statements.BisectAccountingStatements.bisect_left, bisect_right, move_up` · applies to Bisect Accounting Statements · confidence high

The three navigation requests `bisect_left`, `bisect_right` and `move_up` accept only POST. Each successful move saves the investigation, so the save validations of the document, including the date order check, apply to it again. A request that finds no destination shows a message and saves nothing.

**Evidence** [bisect_accounting_statements.py L187–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L187-L227) `BisectAccountingStatements.bisect_left`; [bisect_accounting_statements.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L201-L213) `BisectAccountingStatements.bisect_right`; [bisect_accounting_statements.py L215–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L215-L227) `BisectAccountingStatements.move_up`

---

<a id="e-acc-budget-315"></a>

### E-ACC-BUDGET-315 · Revising a budget: effects of the cancel and copy

`state` · trigger `api:erpnext.accounts.doctype.budget.budget.revise_budget` · applies to Budget · confidence high

The revision request `revise_budget` cancels a submitted budget first, then inserts a draft copy that names the old budget in `revision_of`. The copy is a new record with `revision_of` set, so the check that actual spending does not exceed the new amount is skipped on its insert. The overlap check still counts every other budget with document status below 2, so copying a budget that is still a draft collides with the original and is refused.

**Refused when**

- A draft budget is revised: the copy overlaps the original and the insert is refused as a duplicate.

**Porting notes**

- The cancel and the insert must be one transaction.

**Evidence** [budget.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L950-L962) `revise_budget`; [budget.py L219–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L219-L221) `Budget.validate_existing_expenses`; [budget.py L148–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L148-L163) `Budget.validate_duplicate`

---

<a id="e-acc-budget-316"></a>

### E-ACC-BUDGET-316 · Letter text refresh changes the open notice only

`integration` · trigger `api:erpnext.accounts.doctype.dunning.dunning.Dunning.get_dunning_letter_text` · applies to Dunning · confidence medium

The callable method `get_dunning_letter_text` fills `body_text`, `closing_text` and `language` on the notice object it is called on and does not save it. The templates receive the whole notice as their data. The method body makes no permission check of its own.

**Open questions**

- Which permission check the framework applies when a method is called on a document.

**Evidence** [dunning.py L466–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L466-L504) `Dunning.get_dunning_letter_text`

---

<a id="e-acc-budget-317"></a>

### E-ACC-BUDGET-317 · Balance type selects the period figure

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

A period figure of an account is chosen by the row balance type: Opening Balance gives `opening`, Closing Balance gives `closing`, Period Movement (Debits - Credits) gives `movement`, and any other value gives 0.0. When values are listed in period order, a period for which the account has no entry gives 0.0.

**Evidence** [financial_report_engine.py L60–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L60-L67) `PeriodValue.get_value`; [financial_report_engine.py L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L93-L97) `AccountData.get_ordered_values`

---

<a id="e-acc-budget-318"></a>

### E-ACC-BUDGET-318 · Sign reversal works on a copy

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

For an account row with `reverse_sign` set, the engine copies each account's data, including every period value, and negates `opening`, `closing` and `movement`; a zero stays 0.0. The original data is unchanged, so other rows using the same account are not affected.

**Evidence** [financial_report_engine.py L112–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L112-L125) `AccountData.copy`; [financial_report_engine.py L423–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L423-L431) `DataCollector.collect_all_data`; [financial_report_engine.py L121–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L121-L125) `AccountData.reverse_values`

---

<a id="e-acc-budget-319"></a>

### E-ACC-BUDGET-319 · Accumulated values filter rewrites period figures

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

When the report filter `accumulated_values` is absent, the fetched figures are left as they are. When it is true, the opening balance of each period is added to its `movement`. When it is present and false, the opening balance is subtracted from its `closing`.

**Formula**

accumulated: movement = movement + opening; otherwise: closing = closing - opening

**Evidence** [financial_report_engine.py L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L102-L109) `AccountData.accumulate_values`; [financial_report_engine.py L722–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L722-L732) `<module>`

---

<a id="e-acc-budget-320"></a>

### E-ACC-BUDGET-320 · Formatting properties may be fixed or computed

`data-model` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

A formatting rule carries either a fixed set of display properties or a function of the row. When its properties are read, a function is called with the row data and its result is used; otherwise the fixed set is returned.

**Evidence** [financial_report_engine.py L196–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L196-L203) `FormattingRule.get_properties`

---

<a id="e-acc-budget-321"></a>

### E-ACC-BUDGET-321 · Template report pipeline and result

`report` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

The Profit and Loss Statement, Balance Sheet, Cash Flow and Custom Financial Statement reports hand the whole request to the template engine when the `report_template` filter is set, and skip their built-in logic. The engine validates filters, builds the context, collects account data, computes rows, formats them, applies the view transformation and then builds the chart, in that order. It returns columns, formatted rows, no message and the chart, each defaulting to empty.

**Evidence** [financial_report_engine.py L212–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L212-L227) `FinancialReportEngine.execute`; [financial_report_engine.py L179–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L179-L186) `ReportContext.get_result`; [profit_and_loss_statement.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L33-L35) `execute`; [balance_sheet.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L33-L35) `execute`; [custom_financial_statement.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/custom_financial_statement/custom_financial_statement.py#L10-L12) `execute`; [cash_flow.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L36-L38) `execute`

---

<a id="e-acc-budget-322"></a>

### E-ACC-BUDGET-322 · Template report filter checks and unsupported options

`validation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

`report_template` and `filter_based_on` are required. A Date Range basis also requires `period_start_date` and `period_end_date`; a Fiscal Year basis requires `from_fiscal_year` and `to_fiscal_year`. A `presentation_currency`, a `selected_view` other than Report or Growth, or a `group_by_dimension` only raises an orange notice, and the report still runs without applying it.

**Refused when**

- A required filter is missing or empty: the user is told which filter is missing.

**Evidence** [financial_report_engine.py L229–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L229-L278) `FinancialReportEngine._validate_filters`

---

<a id="e-acc-budget-323"></a>

### E-ACC-BUDGET-323 · Template report context

`defaulting` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

The engine loads the template named by `report_template` and refuses a disabled one. It builds the period list from the fiscal year or date filters, `filter_based_on`, `periodicity` and company, without the accumulated option. Account detail lines are shown only when `show_account_details` equals Account Breakdown. The report currency is the company currency.

**Refused when**

- The template cannot be found: the user is told so.
- The template is disabled: the user is told so.

**Evidence** [financial_report_engine.py L280–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L280-L315) `FinancialReportEngine._initialize_context`

---

<a id="e-acc-budget-324"></a>

### E-ACC-BUDGET-324 · Report period buckets

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

For a Fiscal Year basis the range runs from the earliest start to the latest end of the fiscal years lying within the two chosen years; otherwise it runs from `period_start_date` to `period_end_date`. `periodicity` Yearly, Half-Yearly, Quarterly or Monthly steps by 12, 6, 3 or 1 months. Each bucket ends one day before the next step, capped at the range end, and the next starts the following day. A Monthly date range aligns the first bucket to the calendar month end. The bucket key is the abbreviated month and year of its end date in lower case, with the day appended if that key is already used.

**Refused when**

- The fiscal year bounds cannot be established: both years are reported as mandatory.
- The end of the range of years is before its start.

**Edge cases**

- The filter check does not require `periodicity`, and the step lookup has no default for a missing value.

**Evidence** [financial_statements.py L209–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L209-L283) `get_period_list`; [financial_statements.py L272–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L272-L278) `get_period_list`; [financial_statements.py L318–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L318-L334) `get_fiscal_year_data`; [financial_report_engine.py L290–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L290-L299) `FinancialReportEngine._initialize_context`

---

<a id="e-acc-budget-325"></a>

### E-ACC-BUDGET-325 · Account rows collect balances and reference totals

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence medium

Only rows with data source Account Data request balances. Each row's account filter selects enabled, non-group accounts, restricted to the company when one is given, ordered by account name; a row whose filter yields no condition gets no accounts. If no row yields an account, nothing is fetched. Totals per period, using the row balance type and sign, are kept only for rows that have a `reference_code`; accounts without fetched data are skipped.

**Edge cases**

- The same account named by two rows is fetched once and contributes to each row.

**Evidence** [financial_report_engine.py L317–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L317-L328) `FinancialReportEngine.collect_financial_data`; [financial_report_engine.py L369–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L369-L386) `DataCollector.__init__`; [financial_report_engine.py L388–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L388-L440) `DataCollector.collect_all_data`; [financial_report_engine.py L456–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L456-L474) `DataCollector._parse_account_filter`

---

<a id="e-acc-budget-326"></a>

### E-ACC-BUDGET-326 · Rows are computed in dependency order and shown in template order

`calculation` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

The engine computes rows in the order given by the dependency resolver, after first checking all Custom API rows so that a rejected method stops the report before any method runs. The computed rows are then sorted back by their table position `idx`, a missing position counting as 0.

**Evidence** [financial_report_engine.py L330–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L330-L334) `FinancialReportEngine.process_calculations`; [financial_report_engine.py L1147–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1147-L1165) `RowProcessor.process_all_rows`

---

<a id="e-acc-budget-327"></a>

### E-ACC-BUDGET-327 · Formatting, growth view and chart

`report` · trigger `report:financial statement` · applies to Financial Report Template · confidence high

Formatting turns the computed rows into display rows and columns. Only the `selected_view` value Growth then transforms the display values; any other value leaves them. The chart uses rows marked `include_in_charts` whose source is not Blank Line, Column Break or Section Break. With no such row the chart is empty; otherwise each row gives one value per period rounded to 2 places, 0.0 where it has none.

**Evidence** [financial_report_engine.py L336–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L336-L358) `FinancialReportEngine.format_report_data`; [financial_report_engine.py L1827–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1827-L1850) `ChartDataGenerator.generate`; [financial_report_engine.py L345–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L345-L352) `FinancialReportEngine.apply_view_transformation`; [financial_report_engine.py L354–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L354-L358) `FinancialReportEngine.generate_chart_data`

---

<a id="e-acc-budget-328"></a>

### E-ACC-BUDGET-328 · Skip collection when no accounts are requested

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

The data collector returns an empty account data map, an empty summary and an empty account detail map, without querying balances, in two cases: no Account Data row registered a request, or all registered requests together matched no account.

**Evidence** [financial_report_engine.py L388–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L388-L399) `DataCollector.collect_all_data`

---

<a id="e-acc-budget-329"></a>

### E-ACC-BUDGET-329 · Total account balances per template line

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

Balances are fetched once for the concatenation of the accounts of all requests. Then, for each request that has a reference code (`reference_code`), one total per period is built by adding, for every matched account present in the fetched data, the value of the row's balance type (`balance_type`) in that period. When the row has `reverse_sign`, a copy of the account's data is negated before it is added, so the shared data is not changed. The totals and the per-account copies are stored under the reference code. A request without a reference code is skipped, so it gets neither totals nor account details.

**Edge cases**

- A period key that an account has no entry for counts as 0.0 in the total.
- Two requests with the same reference code overwrite each other in the summary and the details; the later one wins.
- No rounding is applied to the totals.

**Formula**

line total(period) = sum over matched accounts of value(account, period, balance type), with each value negated when reverse_sign is set

**Evidence** [financial_report_engine.py L401–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L401-L442) `DataCollector.collect_all_data`; [financial_report_engine.py L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L93-L97) `AccountData.get_ordered_values`; [financial_report_engine.py L121–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L121-L125) `AccountData.reverse_values`

---

<a id="e-acc-budget-330"></a>

### E-ACC-BUDGET-330 · Select the accounts of one account line

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template, Account · confidence high

The accounts of an Account Data line are the accounts that are not disabled, are not group accounts, belong to the report company when a company is given, and satisfy the condition built from the line's account filter. The name, account name and account number are returned, ordered by account name ID (`name`). When no condition can be built from the filter, the line matches no account.

**Edge cases**

- The query applies no user permission conditions of its own.

**Evidence** [financial_report_engine.py L445–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L445-L474) `DataCollector._parse_account_filter`

---

<a id="e-acc-budget-331"></a>

### E-ACC-BUDGET-331 · Preview accounts matched by account lines

`report` · trigger `api:erpnext.accounts.doctype.financial_report_template.financial_report_engine.get_filtered_accounts` · applies to Financial Report Template, Account · confidence high

The preview of matched accounts returns the distinct names, ordered by name, of enabled non-group accounts of the company that match any one of the supplied rows' filters; the row conditions are combined with OR. When no row yields a condition, for example when the row list is empty or every formula is empty, every enabled non-group account of the company is returned. A row that fails filter validation refuses the whole request.

**Refused when**

- A row whose filter fails validation is refused with the validation messages under an invalid-filter title.

**Edge cases**

- A filter that passes validation but then fails while the condition is built is only logged, so it contributes nothing; if it was the only filter, all accounts are returned.

**Evidence** [financial_report_engine.py L477–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L477-L499) `DataCollector.get_filtered_accounts`; [financial_report_engine.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L808-L819) `FilterExpressionParser.build_conditions`; [financial_report_engine.py L847–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L847-L857) `FilterExpressionParser.build_condition`

**Tests cited** `TestAccountFilter.test_endpoint_empty_rows_returns_all_company_accounts`, `TestAccountFilter.test_endpoint_rejects_invalid_field`

---

<a id="e-acc-budget-332"></a>

### E-ACC-BUDGET-332 · Authorize and decode the account preview request

`permission` · trigger `api:erpnext.accounts.doctype.financial_report_template.financial_report_engine.get_filtered_accounts` · applies to Financial Report Template · confidence high

The externally callable method `get_filtered_accounts` requires a company, then read permission on the Financial Report Template type and permission on that Company record. Account rows passed as a JSON string are decoded into attribute-style objects before the account names are collected. The template editor's account tree dialog calls it with its Account Data rows.

**Refused when**

- A missing company is refused with a company-required message.
- A user without read permission on Financial Report Template is refused.
- A user without permission on the chosen Company is refused.

**Evidence** [financial_report_engine.py L1043–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1043-L1054) `get_filtered_accounts`; [financial_report_template.js L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.js#L229-L233) `<module>`

**Tests cited** `TestAccountFilter.test_endpoint_requires_company`

---

<a id="e-acc-budget-333"></a>

### E-ACC-BUDGET-333 · Choose the source of opening balances

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Opening balances of the first period come from the general ledger when the Accounts Settings switch `ignore_account_closing_balance` is on. Otherwise the system takes the submitted Period Closing Voucher of the company with the latest period end date that is strictly before the first period's start date. If one exists, its Account Closing Balance figures are used and carried forward to the start date, and later movement queries are told to leave out opening entries. If none exists, the general ledger is used. The opening-entry flag is reset to false at the start of every fetch.

**Settings**

- Accounts Settings `ignore_account_closing_balance`: when on, closing balance snapshots are not used.

**Evidence** [financial_report_engine.py L544–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L544-L573) `FinancialQueryBuilder._get_opening_balances`

**Tests cited** `TestFinancialQueryBuilder.test_opening_balance_from_previous_period_closing`

---

<a id="e-acc-budget-334"></a>

### E-ACC-BUDGET-334 · Read closing balances of the closing voucher

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Every requested account starts at 0.0. Account Closing Balance rows of the company that belong to the chosen Period Closing Voucher are summed per account as debit minus credit, after the standard ledger filters and the user's permission conditions. Accounts with a result replace their zero; a null sum becomes 0.0. Rows that differ only by dimension are therefore added together.

**Evidence** [financial_report_engine.py L575–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L575-L597) `FinancialQueryBuilder._get_closing_balances`

**Tests cited** `TestFinancialQueryBuilder.test_opening_balance_sums_acb_rows_across_dimensions`

---

<a id="e-acc-budget-335"></a>

### E-ACC-BUDGET-335 · Carry a closing balance forward to the report start

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

For each account, the opening balance of the first period is the closing balance plus any movement in the gap. A gap exists only when the number of days from the closing date to the first period's start date is greater than 1. The gap movement is debit minus credit of non-cancelled GL Entry rows of the company and those accounts with posting date strictly after the closing date and strictly before the start date, after the standard filters and permission conditions. The result is stored as a first-period record with that opening value and zero closing and movement, to be completed later.

**Edge cases**

- Opening entries inside the gap are included because this query does not test `is_opening`.

**Formula**

opening = closing balance + gap movement (0.0 when there is no gap or the account has no gap entries)

**Evidence** [financial_report_engine.py L599–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L599-L623) `FinancialQueryBuilder._rebase_closing_balances`; [financial_report_engine.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L634-L651) `FinancialQueryBuilder._get_gap_movements`; [financial_report_engine.py L669–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L669-L672) `FinancialQueryBuilder._get_gl_movements`

**Tests cited** `TestFinancialQueryBuilder.test_opening_balance_from_previous_period_closing`

---

<a id="e-acc-budget-336"></a>

### E-ACC-BUDGET-336 · Derive opening balances from the whole ledger

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Without a usable closing snapshot, each account is given a zero closing balance dated 1900-01-01 and carried forward. The opening balance is then the sum of debit minus credit of all eligible GL Entry rows posted after that date and before the first period's start date.

**Edge cases**

- An entry dated on or before 1900-01-01 is not counted.

**Porting notes**

- The cost grows with the whole ledger history of the selected accounts.

**Evidence** [financial_report_engine.py L625–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L625-L632) `FinancialQueryBuilder._get_opening_balances_from_gl`; [financial_report_engine.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L634-L651) `FinancialQueryBuilder._get_gap_movements`

**Tests cited** `TestFinancialQueryBuilder.test_account_with_gl_entries_but_no_prior_closing_balance`

---

<a id="e-acc-budget-337"></a>

### E-ACC-BUDGET-337 · Sum ledger movement per period

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

One query returns, for each requested account that has entries, one column per period holding the sum of debit minus credit of the entries whose posting date lies within that period, both ends included. Only non-cancelled GL Entry rows of the company dated on or after the first period's start date are read, with the standard filters and permission conditions. When a closing snapshot supplied the opening balances and the setting `ignore_is_opening_check_for_reporting` is off, only entries with `is_opening` equal to No are counted.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`: when on, opening entries are not excluded even if a closing snapshot was used.

**Edge cases**

- An account without entries is absent from the result and later counts as zero movement.
- Opening entries are also counted when the opening balances came from the ledger.

**Evidence** [financial_report_engine.py L653–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L653-L688) `FinancialQueryBuilder._get_gl_movements`

**Tests cited** `TestFinancialQueryBuilder.test_opening_entries_roll_into_opening_after_period_closing`

---

<a id="e-acc-budget-338"></a>

### E-ACC-BUDGET-338 · Roll balances across periods

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

The account names are de-duplicated and their names and numbers remembered before opening balances and movements are fetched. For every account found in either result, the current balance starts at the first period's opening balance, or 0.0 if there is none. For each period in order, movement is the queried amount or 0.0, closing is the current balance plus movement, and the period stores opening, closing and movement; the closing balance becomes the next period's opening. No rounding is applied.

**Formula**

closing(p) = opening(p) + movement(p); opening(p+1) = closing(p)

**Evidence** [financial_report_engine.py L530–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L530-L542) `FinancialQueryBuilder.fetch_account_balances`; [financial_report_engine.py L690–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L690-L714) `FinancialQueryBuilder._calculate_running_balances`; [financial_report_engine.py L505–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L505-L510) `FinancialQueryBuilder.__init__`

**Tests cited** `TestFinancialQueryBuilder.test_fetch_balances_with_journal_entries`

---

<a id="e-acc-budget-339"></a>

### E-ACC-BUDGET-339 · Switch between accumulated and period values

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

After the balances are rolled, the report filter `accumulated_values` rewrites each account. When the filter is absent, nothing changes. When it is truthy, each period's movement has that period's opening added, so the movement balance type shows the cumulative figure. When it is present and falsy, each period's closing has that period's opening subtracted, so the closing balance type shows only the period's movement. The opening value is never changed.

**Evidence** [financial_report_engine.py L716–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L716-L732) `FinancialQueryBuilder._handle_balance_accumulation`; [financial_report_engine.py L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L102-L110) `AccountData.accumulate_values`

---

<a id="e-acc-budget-340"></a>

### E-ACC-BUDGET-340 · Exclude period closing entries except on closing heads

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Ledger queries leave out entries produced by a Period Closing Voucher unless their account is the closing account head of some submitted Period Closing Voucher. For GL Entry such an entry is one whose voucher type is Period Closing Voucher; for Account Closing Balance it is one flagged `is_period_closing_voucher_entry`. Retained earnings therefore remain while profit and loss reversal entries are removed.

**Edge cases**

- The list of closing account heads is not limited to the report company.

**Evidence** [financial_report_engine.py L734–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L734-L746) `FinancialQueryBuilder._apply_standard_filters`

**Tests cited** `TestFinancialQueryBuilder.test_pl_pcv_exclusion_and_growth_view_year_over_year`

---

<a id="e-acc-budget-341"></a>

### E-ACC-BUDGET-341 · Filter balances by project and cost centre

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

A project filter given as one string is turned into a list and the ledger rows must have one of those projects. A cost center filter is expanded to the chosen cost centres and all their descendants in the tree, without duplicates, and the rows must have one of them; a comma-separated string is split and trimmed first. The expanded list replaces the filter value.

**Refused when**

- A selected cost centre that does not exist is refused with its name.

**Evidence** [financial_report_engine.py L748–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L748-L756) `FinancialQueryBuilder._apply_standard_filters`; [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

---

<a id="e-acc-budget-342"></a>

### E-ACC-BUDGET-342 · Filter balances by finance book

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Ledger rows with no finance book, or with an empty one, are always included together with rows of the chosen `finance_book`. When `include_default_book_entries` is on, rows of the company's `default_finance_book` are included as well. If in that case both a chosen book and a default book exist and they differ, the report is refused.

**Refused when**

- A finance book different from the company default is refused while the include-default-entries option is on; the user is told to untick the option.

**Evidence** [financial_report_engine.py L758–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L758-L774) `FinancialQueryBuilder._apply_standard_filters`

---

<a id="e-acc-budget-343"></a>

### E-ACC-BUDGET-343 · Filter balances by accounting dimensions

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

For every accounting dimension that is not disabled and has a value in the report filters, ledger rows must carry one of the selected values in the dimension's field. When the dimension's document type is a tree, the selection is first widened to each selected record and its descendants, and the widened list replaces the filter value.

**Evidence** [financial_report_engine.py L776–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L776-L786) `FinancialQueryBuilder._apply_standard_filters`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-budget-344"></a>

### E-ACC-BUDGET-344 · Apply user permission conditions to balance queries

`permission` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to GL Entry, Account Closing Balance, Account · confidence high

Before a closing balance, gap movement or period movement query runs, the framework's record-level match conditions of the running user for that document type are added to it when there are any. Balances therefore only contain records the user is allowed to see.

**Evidence** [financial_report_engine.py L788–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L788-L796) `FinancialQueryBuilder._execute_with_permissions`

---

<a id="e-acc-budget-345"></a>

### E-ACC-BUDGET-345 · Turn a stored account filter into a query condition

`report` · trigger `called-by:DataCollector._parse_account_filter, DataCollector.get_filtered_accounts` · applies to Financial Report Template · confidence high

An empty filter formula produces no condition. Otherwise the filter is first validated; on failure the condition is refused when the caller sets `raise_on_invalid`, and otherwise the errors are logged and no condition is produced. A valid formula is then read as a Python literal and converted: an object becomes a logical group and a list a simple comparison. Any error raised while reading or converting is logged and produces no condition, even when `raise_on_invalid` is set.

**Refused when**

- An invalid filter is refused with all validation messages when the caller asked for refusal.

**Edge cases**

- The validator reads the text as JSON but the builder reads it as a Python literal, so a filter containing the JSON words true, false or null passes validation yet matches nothing.

**Evidence** [financial_report_engine.py L847–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L847-L867) `FilterExpressionParser.build_condition`; [financial_report_engine.py L869–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L869-L876) `FilterExpressionParser._build_from_parsed`; [financial_report_engine.py L805–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L805-L806) `FilterExpressionParser.__init__`

**Tests cited** `TestFilterExpressionParser.test_parse_invalid_filter_expressions`, `TestAccountFilter.test_build_conditions_raises_on_invalid_field_when_opted_in`

---

<a id="e-acc-budget-346"></a>

### E-ACC-BUDGET-346 · Build a single account comparison

`calculation` · trigger `called-by:FilterExpressionParser.build_condition` · applies to Financial Report Template · confidence high

A simple condition is a field, an operator and a value. A null value drops the condition. The operator is matched without regard to letter case against the framework's operator table. For any operator containing the word like, a value without a percent sign is wrapped in percent signs on both sides, which turns it into a contains match.

**Edge cases**

- A non-text value with a like operator raises an error that the caller logs, so the line matches no account.

**Evidence** [financial_report_engine.py L878–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L878-L890) `FilterExpressionParser._build_simple_condition`

**Tests cited** `TestFilterExpressionParser.test_parse_simple_equality_condition`, `TestFilterExpressionParser.test_parse_valid_operators`

---

<a id="e-acc-budget-347"></a>

### E-ACC-BUDGET-347 · Define the operator meanings of account filters

`data-model` · trigger `called-by:FilterExpressionParser._build_simple_condition` · applies to Financial Report Template · confidence high

The operator table offers equality, inequality and ordering comparisons (including the spellings =&lt; and =&gt;), arithmetic signs, in, not in, like, ilike, not like, regex, between, is and timespan. For in and not in a text value is split at commas. For in, a list containing null or an empty string also matches fields that are null. The is operator accepts only set and not set, where not set means null or empty.

**Evidence** [operator_map.py L138–162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L138-L162) `<module>`; [operator_map.py L38–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L38-L55) `func_in`; [operator_map.py L111–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L111-L120) `func_is`; [operator_map.py L70–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L70-L81) `func_not_in`; [financial_report_engine.py L885–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L885-L885) `FilterExpressionParser._build_simple_condition`

---

<a id="e-acc-budget-348"></a>

### E-ACC-BUDGET-348 · Combine nested account conditions

`calculation` · trigger `called-by:FilterExpressionParser.build_condition` · applies to Financial Report Template · confidence high

A logical group is read from the first key of the object, lower-cased, and its sub-conditions are built recursively. Sub-conditions that yield nothing are dropped. With none left the group yields nothing, and a single one is used as it is. Several are joined with AND when the key is and, and with OR otherwise.

**Edge cases**

- The lower-cased key is also used to look up the sub-conditions, so a key written with capitals finds nothing, raises an error that is logged, and the line matches no account although validation accepted it.
- Dropping an empty sub-condition inside an AND group widens the match.

**Evidence** [financial_report_engine.py L892–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L892-L915) `FilterExpressionParser._build_logical_condition`

**Tests cited** `TestFilterExpressionParser.test_parse_logical_and_or_conditions`, `TestFilterExpressionParser.test_parse_deeply_nested_conditions`

---

<a id="e-acc-budget-349"></a>

### E-ACC-BUDGET-349 · Collect values of one field from filters

`calculation` · trigger `called-by:FinancialReportTemplate._export_account_categories` · applies to Financial Report Template · confidence high

For the given field name, the extractor gathers the text values used in the rows' filter formulas, as a set without duplicates. Rows without a formula, and formulas that cannot be parsed as a literal, are skipped. A three-part list counts when its field matches and its lower-cased operator is not in the excluded list; a text value or each text item of a list value is collected. Logical objects are searched recursively through every list they hold.

**Evidence** [financial_report_engine.py L921–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L921-L930) `FormulaFieldExtractor.__init__`; [financial_report_engine.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L932-L945) `FormulaFieldExtractor.extract_from_rows`; [financial_report_engine.py L947–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L947-L964) `FormulaFieldExtractor._extract_recursive`

---

<a id="e-acc-budget-350"></a>

### E-ACC-BUDGET-350 · Rewrite filter values after a category rename

`automation` · trigger `called-by:AccountCategory.after_rename` · applies to Account Category, Financial Report Row · confidence high

After an Account Category is renamed, the system reads every Financial Report Row whose formula contains the old name. In each parsable formula it replaces the old value with the new one in conditions on the field `account_category`, inside text values and list values and through nested groups, except under the like and not like operators. Only formulas that changed are re-serialized as JSON and bulk updated without touching the modification time. The user is told how many rows changed.

**Edge cases**

- Empty formulas and formulas that cannot be parsed are left unchanged.
- With no matching row nothing is done and no message is shown.
- Only exact whole values are replaced; a value that merely contains the old name is kept.

**Evidence** [account_category.py L27–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L27-L56) `AccountCategory.after_rename`; [financial_report_engine.py L970–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L970-L983) `FormulaFieldUpdater.__init__`; [financial_report_engine.py L985–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L985-L1006) `FormulaFieldUpdater.update_in_rows`; [financial_report_engine.py L1008–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1008-L1030) `FormulaFieldUpdater._update_recursive`; [financial_report_engine.py L1032–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1032-L1040) `FormulaFieldUpdater._update_value`

---

<a id="e-acc-budget-351"></a>

### E-ACC-BUDGET-351 · List children for the account preview tree

`report` · trigger `api:erpnext.accounts.doctype.financial_report_template.financial_report_engine.get_children_accounts` · applies to Account, Financial Report Template · confidence high

The method requires read permission on the given document type and fetches the direct children of the parent, or the company's root nodes. When there are no children it returns an empty list. A JSON string of filtered account names is decoded. With no filtered names, the missed view returns all children and the filtered view returns none. Otherwise every group node is kept, and a leaf is kept in the missed view when it is not in the filtered names and in the filtered view when it is.

**Evidence** [financial_report_engine.py L1057–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1057-L1127) `get_children_accounts`

---

<a id="e-acc-budget-352"></a>

### E-ACC-BUDGET-352 · Fetch tree nodes of accounts

`report` · trigger `called-by:get_children_accounts` · applies to Account · confidence high

Tree children are read with a permission-checked list query of records whose document status is below cancelled, excluding disabled ones unless `include_disabled` is set. Root nodes are records of the company with an empty parent; other nodes are selected by their parent only. Account nodes also carry root type, name, number, currency and freeze flag, and are sorted by the account sorting helper.

**Evidence** [utils.py L1478–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1478-L1517) `get_children`; [financial_report_engine.py L1102–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1102-L1104) `get_children_accounts`

---

<a id="e-acc-budget-353"></a>

### E-ACC-BUDGET-353 · Order the calculation of template lines

`calculation` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

Template lines are processed in this order: Custom API lines, then Account Data lines, then Calculated Amount lines in dependency order, then all other lines. Within a group the template order is kept. Creating the resolver first runs the circular-dependency check and notifies the user, which stops the report when there is a cycle.

**Refused when**

- A circular formula dependency stops the report with the validation message.

**Evidence** [financial_report_engine.py L1243–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1243-L1248) `DependencyResolver.__init__`; [financial_report_engine.py L1250–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1250-L1257) `DependencyResolver._validate_dependencies`; [financial_report_engine.py L1259–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1259-L1285) `DependencyResolver.get_processing_order`

**Tests cited** `TestDependencyResolver.test_resolve_basic_processing_order`, `TestDependencyResolver.test_resolve_mixed_data_sources`

---

<a id="e-acc-budget-354"></a>

### E-ACC-BUDGET-354 · Sort formula lines by their dependencies

`calculation` · trigger `called-by:DependencyResolver.get_processing_order` · applies to Financial Report Template · confidence high

Calculated lines that have a reference code are sorted so that each comes after the calculated lines it refers to; references to other kinds of line are ignored because those are computed earlier. Lines with no remaining dependency are taken first in, first out, starting in template order. Lines not placed by the sort, in particular lines without a reference code, are appended afterwards in template order.

**Edge cases**

- When two calculated lines share a reference code, the map keeps the later one and the earlier one is appended at the end.

**Evidence** [financial_report_engine.py L1287–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1287-L1321) `DependencyResolver._topological_sort`

**Tests cited** `TestDependencyResolver.test_resolve_chain_dependencies`, `TestDependencyResolver.test_resolve_diamond_dependency_pattern`

---

<a id="e-acc-budget-355"></a>

### E-ACC-BUDGET-355 · Process lines and restore template order

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

Before any line is processed, every Custom API line's method is authorized, so one rejected method stops the report before any custom method runs. Lines are then processed in dependency order, and finally sorted back by their row position (`idx`, a missing value counting as 0).

**Refused when**

- An unauthorized custom method refuses the whole report.

**Evidence** [financial_report_engine.py L1141–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1141-L1145) `RowProcessor.__init__`; [financial_report_engine.py L1147–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1147-L1164) `RowProcessor.process_all_rows`; [financial_report_engine.py L1192–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1192-L1195) `RowProcessor._validate_api_rows`

**Tests cited** `TestCustomAPIValidation.test_report_checks_all_api_rows_before_calling_any`

---

<a id="e-acc-budget-356"></a>

### E-ACC-BUDGET-356 · Produce values by data source

`report` · trigger `called-by:RowProcessor.process_all_rows` · applies to Financial Report Template · confidence high

Each line's values depend on its data source. Account Data, Custom API and Calculated Amount lines are computed by their own routines. A Blank Line gets an empty text per period. A Column Break or Section Break gets no values. Any other data source gets 0.0 per period.

**Evidence** [financial_report_engine.py L1166–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1166-L1180) `RowProcessor._process_single_row`; [financial_report_engine.py L1230–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1230-L1237) `RowProcessor._process_blank_row`

---

<a id="e-acc-budget-357"></a>

### E-ACC-BUDGET-357 · Value an account data line

`report` · trigger `called-by:RowProcessor._process_single_row` · applies to Financial Report Template · confidence high

An account line takes the collected totals and account details of its reference code; without a match it gets 0.0 per period and no details. When it has a reference code, its values become available to later formulas under that code.

**Edge cases**

- An Account Data line without a reference code shows zeros even if its filter matches accounts, because the collector stores totals only under reference codes.

**Evidence** [financial_report_engine.py L1182–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1182-L1190) `RowProcessor._process_account_row`

---

<a id="e-acc-budget-358"></a>

### E-ACC-BUDGET-358 · Run a custom method line

`integration` · trigger `called-by:RowProcessor._process_single_row` · applies to Financial Report Template · confidence high

The method path is authorized again outside the error handler, so a rejected method stops the report. The method is then called with the report filters, the period list and the row. When the line has `reverse_sign`, every returned value is multiplied by -1. Any error during the call or the sign change is logged and replaced by 0.0 for every period. The values become available to formulas under the line's reference code, if it has one.

**Refused when**

- An unregistered, non-whitelisted or GET-refusing method stops the report.

**Edge cases**

- The returned list is not rounded and its length is not checked.

**Evidence** [financial_report_engine.py L1197–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1197-L1219) `RowProcessor._process_api_row`

**Tests cited** `TestCustomAPIValidation.test_engine_calls_valid_api_method`

---

<a id="e-acc-budget-359"></a>

### E-ACC-BUDGET-359 · Refuse to evaluate an invalid formula line

`calculation` · trigger `called-by:RowProcessor._process_formula_row` · applies to Financial Report Template · confidence high

A calculated line is checked against the reference codes that already have values, then evaluated once per period, and its values are offered to later formulas under its own reference code. If the check reports any issue, the issues are logged, not shown, and the line is 0.0 in every period.

**Edge cases**

- A formula naming a line that has no values yet, or a layout line, fails the trial evaluation and yields zeros.

**Evidence** [financial_report_engine.py L1221–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1221-L1228) `RowProcessor._process_formula_row`; [financial_report_engine.py L1327–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1327-L1331) `FormulaCalculator.__init__`; [financial_report_engine.py L1333–1349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1333-L1349) `FormulaCalculator.evaluate_formula`

**Tests cited** `TestFormulaCalculator.test_handle_invalid_reference_codes`

---

<a id="e-acc-budget-360"></a>

### E-ACC-BUDGET-360 · Evaluate a formula for one period

`calculation` · trigger `called-by:FormulaCalculator.evaluate_formula` · applies to Financial Report Template · confidence high

For each period, every available reference code is bound to its value in that period, with 0.0 for a missing or falsy value, and then the shared math functions are bound over them. The trimmed formula is evaluated in the restricted evaluator, multiplied by -1 when the line has `reverse_sign`, and rounded to the currency precision using the system rounding method. Division by zero or any other error is logged and gives 0.0.

**Settings**

- The currency precision default, and failing that the number format, set the decimals; the System Settings rounding method sets how halves round.

**Edge cases**

- Only calculated lines are rounded here.

**Formula**

value(p) = round(evaluate(formula, p) * sign, currency precision)

**Evidence** [financial_report_engine.py L1365–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1365-L1378) `FormulaCalculator._build_context`; [financial_report_engine.py L1351–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1351-L1363) `FormulaCalculator._evaluate_for_period`; [financial_report_engine.py L1335–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1335-L1336) `FormulaCalculator.evaluate_formula`; [financial_report_engine.py L1327–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1327-L1331) `FormulaCalculator.__init__`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

**Tests cited** `TestFormulaCalculator.test_handle_division_by_zero`, `TestFormulaCalculator.test_handle_missing_values`, `TestFormulaCalculator.test_handle_mismatched_period_data_lengths`

---
