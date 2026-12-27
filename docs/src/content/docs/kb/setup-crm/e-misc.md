---
title: "Regional, utilities, integrations, portal and root modules"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 4
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (10,625 lines of logic in 148 files). **615 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **25 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package is the set of features around the ERP core of ERPNext version 16 that do not belong to one business module:

| Area | What it does | Rules |
|---|---|---|
| Regional | Country add-ons for Italy, the United Arab Emirates, Saudi Arabia, South Africa, the United States, Australia, Turkey and Nepal; tax reports; supplier e-invoice import; TDS certificates | ([E-MISC-036](/kb/rules/e-misc-1/#e-misc-036) to [E-MISC-041](/kb/rules/e-misc-1/#e-misc-041), [E-MISC-299](/kb/rules/e-misc-3/#e-misc-299) to [E-MISC-447](/kb/rules/e-misc-4/#e-misc-447)) |
| EDI code lists | Import and lookup of published code lists (genericode) | ([E-MISC-007](/kb/rules/e-misc-1/#e-misc-007) to [E-MISC-016](/kb/rules/e-misc-1/#e-misc-016), [E-MISC-244](/kb/rules/e-misc-3/#e-misc-244) to [E-MISC-266](/kb/rules/e-misc-3/#e-misc-266)) |
| Bank integration | Plaid bank linking and transaction synchronisation | ([E-MISC-025](/kb/rules/e-misc-1/#e-misc-025) to [E-MISC-030](/kb/rules/e-misc-1/#e-misc-030), [E-MISC-267](/kb/rules/e-misc-3/#e-misc-267) to [E-MISC-285](/kb/rules/e-misc-3/#e-misc-285), [E-MISC-288](/kb/rules/e-misc-3/#e-misc-288), [E-MISC-618](/kb/rules/e-misc-6/#e-misc-618) to [E-MISC-623](/kb/rules/e-misc-6/#e-misc-623)) |
| Portal and public pages | Customer and supplier self service, contact form, appointment booking, support and help pages | ([E-MISC-294](/kb/rules/e-misc-3/#e-misc-294) to [E-MISC-298](/kb/rules/e-misc-3/#e-misc-298), [E-MISC-438](/kb/rules/e-misc-4/#e-misc-438) to [E-MISC-481](/kb/rules/e-misc-4/#e-misc-481), [E-MISC-568](/kb/rules/e-misc-5/#e-misc-568) to [E-MISC-579](/kb/rules/e-misc-5/#e-misc-579)) |
| Utilities | Bulk conversion, rename tool, videos, naming, party import, web prices, shared transaction behaviour | ([E-MISC-475](/kb/rules/e-misc-4/#e-misc-475) to [E-MISC-564](/kb/rules/e-misc-5/#e-misc-564)) |
| Root modules | Defaults, permissions, regional override mechanism, application hooks, boot data | ([E-MISC-200](/kb/rules/e-misc-2/#e-misc-200) to [E-MISC-243](/kb/rules/e-misc-2/#e-misc-243), [E-MISC-428](/kb/rules/e-misc-4/#e-misc-428) to [E-MISC-434](/kb/rules/e-misc-4/#e-misc-434), [E-MISC-565](/kb/rules/e-misc-5/#e-misc-565) to [E-MISC-567](/kb/rules/e-misc-5/#e-misc-567)) |
| Shared browser scripts | Behaviour that exists only in the form layer | ([E-MISC-057](/kb/rules/e-misc-1/#e-misc-057) to [E-MISC-199](/kb/rules/e-misc-2/#e-misc-199), [E-MISC-581](/kb/rules/e-misc-5/#e-misc-581) to [E-MISC-608](/kb/rules/e-misc-5/#e-misc-608)) |

Rule ids below point to the exact source ranges. A rule with a client trigger describes something the server does not enforce, so a new system must decide whether to move it to the server.

## Entities

None of the document types in this package is submittable.

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Bulk Transaction Log | Computed summary of one day of bulk conversions | date, succeeded, failed, log_entries | Groups Bulk Transaction Log Detail rows by date | Virtual, system created only ([E-MISC-001](/kb/rules/e-misc-1/#e-misc-001) to [E-MISC-003](/kb/rules/e-misc-1/#e-misc-003), [E-MISC-235](/kb/rules/e-misc-2/#e-misc-235) to [E-MISC-240](/kb/rules/e-misc-2/#e-misc-240)) |
| Bulk Transaction Log Detail | Outcome for one converted document | transaction_name, from_doctype, to_doctype, status, error, date, retried | Points at the source document | Stored, system created only, change tracking ([E-MISC-005](/kb/rules/e-misc-1/#e-misc-005), [E-MISC-006](/kb/rules/e-misc-1/#e-misc-006), [E-MISC-488](/kb/rules/e-misc-4/#e-misc-488)) |
| Code List | A published list of codes | title, publisher, version, canonical_uri, default_common_code | Owns Common Code records | Named by the user or the file URI, renameable ([E-MISC-007](/kb/rules/e-misc-1/#e-misc-007) to [E-MISC-009](/kb/rules/e-misc-1/#e-misc-009), [E-MISC-244](/kb/rules/e-misc-3/#e-misc-244) to [E-MISC-247](/kb/rules/e-misc-3/#e-misc-247)) |
| Common Code | One code of a list | code_list, title, common_code, applies_to, additional_data | Links to any record through applies_to | Random name ([E-MISC-014](/kb/rules/e-misc-1/#e-misc-014) to [E-MISC-016](/kb/rules/e-misc-1/#e-misc-016), [E-MISC-260](/kb/rules/e-misc-3/#e-misc-260) to [E-MISC-266](/kb/rules/e-misc-3/#e-misc-266)) |
| Import Supplier Invoice | One import run of Italian supplier e-invoices | company, item_code, supplier_group, tax_account, series, price list, zip_file, status | Creates draft Purchase Invoices | Change tracking; status driven; declares no role permissions ([E-MISC-017](/kb/rules/e-misc-1/#e-misc-017) to [E-MISC-020](/kb/rules/e-misc-1/#e-misc-020), [E-MISC-305](/kb/rules/e-misc-3/#e-misc-305), [E-MISC-306](/kb/rules/e-misc-3/#e-misc-306), [E-MISC-308](/kb/rules/e-misc-3/#e-misc-308) to [E-MISC-330](/kb/rules/e-misc-3/#e-misc-330), [E-MISC-580](/kb/rules/e-misc-5/#e-misc-580), [E-MISC-624](/kb/rules/e-misc-6/#e-misc-624), [E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)) |
| Lower Deduction Certificate | Supplier certificate for reduced tax withholding (India TDS) | certificate_no, supplier, pan_no, rate, limit, validity, fiscal_year, category, company | Used by Tax Withholding Entry | Frozen once used ([E-MISC-021](/kb/rules/e-misc-1/#e-misc-021) to [E-MISC-024](/kb/rules/e-misc-1/#e-misc-024), [E-MISC-331](/kb/rules/e-misc-3/#e-misc-331) to [E-MISC-336](/kb/rules/e-misc-3/#e-misc-336)) |
| Plaid Settings | Single record with bank data provider credentials | enabled, automatic_sync, client id, secret, environment, European access | Drives Bank, Bank Account, Bank Transaction | Single, change tracking ([E-MISC-025](/kb/rules/e-misc-1/#e-misc-025) to [E-MISC-030](/kb/rules/e-misc-1/#e-misc-030), [E-MISC-267](/kb/rules/e-misc-3/#e-misc-267) to [E-MISC-285](/kb/rules/e-misc-3/#e-misc-285), [E-MISC-288](/kb/rules/e-misc-3/#e-misc-288), [E-MISC-618](/kb/rules/e-misc-6/#e-misc-618) to [E-MISC-623](/kb/rules/e-misc-6/#e-misc-623)) |
| Portal User | Child row linking a login to a party | user | Child of party documents | Child table ([E-MISC-031](/kb/rules/e-misc-1/#e-misc-031)) |
| Rename Tool | Screen for bulk renaming from a CSV file | select_doctype, file_to_rename | Any renameable document type | Single ([E-MISC-032](/kb/rules/e-misc-1/#e-misc-032) to [E-MISC-035](/kb/rules/e-misc-1/#e-misc-035), [E-MISC-493](/kb/rules/e-misc-4/#e-misc-493) to [E-MISC-498](/kb/rules/e-misc-5/#e-misc-498)) |
| South Africa VAT Settings | VAT accounts of one South African company | company, vat_accounts | South Africa VAT Account rows; used by VAT Audit Report | One per company, change tracking ([E-MISC-036](/kb/rules/e-misc-1/#e-misc-036) to [E-MISC-038](/kb/rules/e-misc-1/#e-misc-038), [E-MISC-337](/kb/rules/e-misc-3/#e-misc-337) to [E-MISC-339](/kb/rules/e-misc-3/#e-misc-339)) |
| UAE VAT Account | Child row naming one VAT ledger account | account | Child of UAE VAT Settings | Child table ([E-MISC-039](/kb/rules/e-misc-1/#e-misc-039)) |
| UAE VAT Settings | VAT accounts of one UAE company | company, uae_vat_accounts | Used by reverse charge and UAE VAT 201 | One per company, change tracking, no permission rows ([E-MISC-040](/kb/rules/e-misc-1/#e-misc-040), [E-MISC-041](/kb/rules/e-misc-1/#e-misc-041), [E-MISC-340](/kb/rules/e-misc-3/#e-misc-340), [E-MISC-341](/kb/rules/e-misc-3/#e-misc-341), [E-MISC-628](/kb/rules/e-misc-6/#e-misc-628)) |
| Video | A YouTube or Vimeo video | title, provider, url, youtube_video_id, statistics | Read by YouTube Interactions | Named by title ([E-MISC-042](/kb/rules/e-misc-1/#e-misc-042) to [E-MISC-047](/kb/rules/e-misc-1/#e-misc-047), [E-MISC-499](/kb/rules/e-misc-5/#e-misc-499) to [E-MISC-507](/kb/rules/e-misc-5/#e-misc-507)) |
| Video Settings | Single record for YouTube tracking | enable_youtube_tracking, api_key, frequency, last_youtube_update | Controls Video statistics | Single ([E-MISC-048](/kb/rules/e-misc-1/#e-misc-048), [E-MISC-049](/kb/rules/e-misc-1/#e-misc-049), [E-MISC-508](/kb/rules/e-misc-5/#e-misc-508) to [E-MISC-510](/kb/rules/e-misc-5/#e-misc-510)) |
| Website Attribute | Child row naming an Item Attribute | attribute | Child table | No controller logic ([E-MISC-050](/kb/rules/e-misc-1/#e-misc-050)) |
| Website Filter Field | Child row naming a filter field | fieldname | Child table | No controller logic ([E-MISC-051](/kb/rules/e-misc-1/#e-misc-051)) |

The package also reads or writes many documents of other packages, among them Company, Account, Bank Account, Bank Transaction, Purchase Invoice, Sales Invoice, Supplier, Contact, Address, Appointment, Opportunity and Lead.

## Lifecycle and states

**Import Supplier Invoice.** A saved record has no status. Starting the import sets Processing File Data and commits it before the job is queued ([E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)). The job ends in Error (the archive could not be read), File Import Completed (created count equals found count, also when both are 0) or Partially Completed - Check Error Log ([E-MISC-308](/kb/rules/e-misc-3/#e-misc-308), [E-MISC-311](/kb/rules/e-misc-3/#e-misc-311)). The browser locks the form in the processing and completed states ([E-MISC-020](/kb/rules/e-misc-1/#e-misc-020)).

**Bulk Transaction Log Detail.** A row is Success or Failed ([E-MISC-485](/kb/rules/e-misc-4/#e-misc-485)). A retry turns a Failed row into Success, or leaves it Failed with the new error, and marks it retried. A row whose source was converted successfully later is only marked retried ([E-MISC-490](/kb/rules/e-misc-4/#e-misc-490) to [E-MISC-492](/kb/rules/e-misc-4/#e-misc-492)).

**Lower Deduction Certificate.** Unused until a submitted Tax Withholding Entry names it. A used certificate keeps its key fields and cannot be deleted ([E-MISC-023](/kb/rules/e-misc-1/#e-misc-023), [E-MISC-335](/kb/rules/e-misc-3/#e-misc-335), [E-MISC-336](/kb/rules/e-misc-3/#e-misc-336)).

**Bank synchronisation.** A Bank Transaction is inserted and submitted once per provider transaction id; pending ones are skipped ([E-MISC-284](/kb/rules/e-misc-3/#e-misc-284)). The account's last synchronisation date moves only when something was created ([E-MISC-281](/kb/rules/e-misc-3/#e-misc-281)).

**Portal appointment.** Unverified bookings become Open through the emailed link while it has not expired and the time has not passed; Closed ones report failure ([E-MISC-575](/kb/rules/e-misc-5/#e-misc-575), [E-MISC-576](/kb/rules/e-misc-5/#e-misc-576)). The booking page tells the visitor to confirm by email when the result is Unverified ([E-MISC-199](/kb/rules/e-misc-2/#e-misc-199)).

**Opportunity from the contact form.** Created with status Open ([E-MISC-474](/kb/rules/e-misc-4/#e-misc-474)).

## Main flows

### Italian supplier e-invoice import

1. The user saves an Import Supplier Invoice with company, default item, supplier group, tax account, series and price list; Stock Settings needs a default unit ([E-MISC-305](/kb/rules/e-misc-3/#e-misc-305), [E-MISC-306](/kb/rules/e-misc-3/#e-misc-306), [E-MISC-624](/kb/rules/e-misc-6/#e-misc-624)). The record type itself grants no role any right ([E-MISC-580](/kb/rules/e-misc-5/#e-misc-580)).
2. The user attaches a zip file and starts the import, which needs write permission and runs on the long queue; nothing stops a second start ([E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)).
3. Each entry is decoded; signed p7m and unreadable entries are counted as failures ([E-MISC-310](/kb/rules/e-misc-3/#e-misc-310) to [E-MISC-312](/kb/rules/e-misc-3/#e-misc-312)).
4. Seller, lines, taxes and payment terms are read ([E-MISC-314](/kb/rules/e-misc-3/#e-misc-314) to [E-MISC-323](/kb/rules/e-misc-3/#e-misc-323)). The supplier is found by tax id or created, with contact and address ([E-MISC-324](/kb/rules/e-misc-3/#e-misc-324) to [E-MISC-326](/kb/rules/e-misc-3/#e-misc-326)).
5. A duplicate check refuses an invoice already imported ([E-MISC-327](/kb/rules/e-misc-3/#e-misc-327)).
6. A draft Purchase Invoice is inserted per document block, inside a savepoint, and the XML attached ([E-MISC-313](/kb/rules/e-misc-3/#e-misc-313), [E-MISC-318](/kb/rules/e-misc-3/#e-misc-318), [E-MISC-328](/kb/rules/e-misc-3/#e-misc-328)).
7. The payment schedule is aligned with the calculated total by adjusting the first term ([E-MISC-329](/kb/rules/e-misc-3/#e-misc-329)).
8. Progress is published and the final status set ([E-MISC-308](/kb/rules/e-misc-3/#e-misc-308), [E-MISC-309](/kb/rules/e-misc-3/#e-misc-309)).

### Italian outgoing e-invoice

1. On validation of a Sales Invoice of an Italian company the company, customer, address, tax and payment data are checked and copied ([E-MISC-358](/kb/rules/e-misc-3/#e-misc-358) to [E-MISC-360](/kb/rules/e-misc-3/#e-misc-360), [E-MISC-368](/kb/rules/e-misc-3/#e-misc-368)). SWIFT codes are set on payment schedule rows of any document ([E-MISC-357](/kb/rules/e-misc-3/#e-misc-357)).
2. On submit every payment schedule row needs a payment method code ([E-MISC-361](/kb/rules/e-misc-3/#e-misc-361)).
3. The data set is prepared (header, returns, stamp duty, VAT summary, charge tax lines) ([E-MISC-353](/kb/rules/e-misc-3/#e-misc-353) to [E-MISC-356](/kb/rules/e-misc-3/#e-misc-356)), rendered and attached as a private XML file with a progressive name ([E-MISC-362](/kb/rules/e-misc-3/#e-misc-362), [E-MISC-370](/kb/rules/e-misc-3/#e-misc-370), [E-MISC-371](/kb/rules/e-misc-3/#e-misc-371)).
4. It can be regenerated by hand, exported in bulk as a zip, and is removed on cancel ([E-MISC-351](/kb/rules/e-misc-3/#e-misc-351), [E-MISC-352](/kb/rules/e-misc-3/#e-misc-352), [E-MISC-364](/kb/rules/e-misc-3/#e-misc-364) to [E-MISC-366](/kb/rules/e-misc-3/#e-misc-366)).

### EDI code list import

1. The user uploads a genericode file (Code List create permission; local files only) ([E-MISC-011](/kb/rules/e-misc-1/#e-misc-011), [E-MISC-616](/kb/rules/e-misc-6/#e-misc-616), [E-MISC-254](/kb/rules/e-misc-3/#e-misc-254), [E-MISC-257](/kb/rules/e-misc-3/#e-misc-257)).
2. The list is created or updated; its name is the file's canonical version URI ([E-MISC-247](/kb/rules/e-misc-3/#e-misc-247), [E-MISC-248](/kb/rules/e-misc-3/#e-misc-248), [E-MISC-256](/kb/rules/e-misc-3/#e-misc-256)).
3. The user maps columns and optional filters ([E-MISC-012](/kb/rules/e-misc-1/#e-misc-012), [E-MISC-013](/kb/rules/e-misc-1/#e-misc-013), [E-MISC-259](/kb/rules/e-misc-3/#e-misc-259)).
4. Matching rows create or update Common Codes by exact code text ([E-MISC-617](/kb/rules/e-misc-6/#e-misc-617), [E-MISC-261](/kb/rules/e-misc-3/#e-misc-261) to [E-MISC-265](/kb/rules/e-misc-3/#e-misc-265)).

### Plaid linking and synchronisation

1. The form gets a link token and opens Plaid Link ([E-MISC-027](/kb/rules/e-misc-1/#e-misc-027) to [E-MISC-029](/kb/rules/e-misc-1/#e-misc-029), [E-MISC-269](/kb/rules/e-misc-3/#e-misc-269), [E-MISC-270](/kb/rules/e-misc-3/#e-misc-270), [E-MISC-618](/kb/rules/e-misc-6/#e-misc-618), [E-MISC-619](/kb/rules/e-misc-6/#e-misc-619)).
2. The Bank is created or updated with the access token ([E-MISC-268](/kb/rules/e-misc-3/#e-misc-268), [E-MISC-274](/kb/rules/e-misc-3/#e-misc-274)).
3. Ledger accounts and Bank Accounts are created or updated under an enabled group account of type Bank ([E-MISC-275](/kb/rules/e-misc-3/#e-misc-275) to [E-MISC-279](/kb/rules/e-misc-3/#e-misc-279)).
4. Sync (button or hourly) queues one job per linked company account ([E-MISC-285](/kb/rules/e-misc-3/#e-misc-285), [E-MISC-620](/kb/rules/e-misc-6/#e-misc-620)).
5. Each job fetches from the last synchronisation date (or 12 months back) to today and submits Bank Transactions ([E-MISC-271](/kb/rules/e-misc-3/#e-misc-271), [E-MISC-280](/kb/rules/e-misc-3/#e-misc-280) to [E-MISC-284](/kb/rules/e-misc-3/#e-misc-284)).
6. A broken link is repaired from a button on the Bank form: an update-mode token is requested, then the accounts are re-read and added or updated ([E-MISC-621](/kb/rules/e-misc-6/#e-misc-621) to [E-MISC-623](/kb/rules/e-misc-6/#e-misc-623), [E-MISC-288](/kb/rules/e-misc-3/#e-misc-288)). As written, the browser asks with GET for a POST-only method ([E-MISC-622](/kb/rules/e-misc-6/#e-misc-622)).

### Bulk conversion of documents

1. The user checks submitted rows in a list and confirms ([E-MISC-140](/kb/rules/e-misc-2/#e-misc-140)).
2. The server checks permissions and drops On Hold or Closed sources ([E-MISC-482](/kb/rules/e-misc-4/#e-misc-482), [E-MISC-483](/kb/rules/e-misc-4/#e-misc-483)).
3. A background job converts each source in a savepoint into a draft target and logs the outcome ([E-MISC-485](/kb/rules/e-misc-4/#e-misc-485) to [E-MISC-489](/kb/rules/e-misc-4/#e-misc-489)).
4. A System Manager can retry failures and is given a link to the queued job; the hourly job calls the same method ([E-MISC-490](/kb/rules/e-misc-4/#e-misc-490) to [E-MISC-492](/kb/rules/e-misc-4/#e-misc-492)).

### Portal and public flows

- A saved User receives the Customer or Supplier role from their Contact; a new website user gets a party according to Portal Settings ([E-MISC-294](/kb/rules/e-misc-3/#e-misc-294) to [E-MISC-298](/kb/rules/e-misc-3/#e-misc-298)).
- Portal order, material request, project, task and RFQ pages apply their own access checks ([E-MISC-440](/kb/rules/e-misc-4/#e-misc-440) to [E-MISC-462](/kb/rules/e-misc-4/#e-misc-462), [E-MISC-469](/kb/rules/e-misc-4/#e-misc-469), [E-MISC-470](/kb/rules/e-misc-4/#e-misc-470)).
- An invited supplier opens a submitted RFQ, enters quantities and rates and submits a supplier quotation ([E-MISC-058](/kb/rules/e-misc-1/#e-misc-058), [E-MISC-059](/kb/rules/e-misc-1/#e-misc-059), [E-MISC-457](/kb/rules/e-misc-4/#e-misc-457) to [E-MISC-462](/kb/rules/e-misc-4/#e-misc-462)).
- The project page loads further rows and switches between open and completed lists in the browser ([E-MISC-060](/kb/rules/e-misc-1/#e-misc-060), [E-MISC-061](/kb/rules/e-misc-1/#e-misc-061)); a Rename Tool upload with no rows queues nothing and still deletes the file ([E-MISC-630](/kb/rules/e-misc-6/#e-misc-630)).
- The contact form sends a message and may create a Lead and an Opportunity ([E-MISC-471](/kb/rules/e-misc-4/#e-misc-471) to [E-MISC-474](/kb/rules/e-misc-4/#e-misc-474)).
- A visitor books an appointment from computed slots and verifies by email ([E-MISC-198](/kb/rules/e-misc-2/#e-misc-198), [E-MISC-199](/kb/rules/e-misc-2/#e-misc-199), [E-MISC-568](/kb/rules/e-misc-5/#e-misc-568) to [E-MISC-576](/kb/rules/e-misc-5/#e-misc-576)).

## Desk and form features (browser only)

These behaviours live in the form layer; the server does not enforce them.

| Feature | What happens | Rules |
|---|---|---|
| Update Items dialog | Item choices depend on the document type and subcontracting; new rows fetch item details; reserved stock releases are confirmed | ([E-MISC-081](/kb/rules/e-misc-1/#e-misc-081) to [E-MISC-083](/kb/rules/e-misc-1/#e-misc-083), [E-MISC-581](/kb/rules/e-misc-5/#e-misc-581)) |
| Get items from source documents | Pick sources, warn about ones already taken, then post the whole document for mapping and redraw it | ([E-MISC-084](/kb/rules/e-misc-1/#e-misc-084), [E-MISC-085](/kb/rules/e-misc-1/#e-misc-085), [E-MISC-582](/kb/rules/e-misc-5/#e-misc-582)) |
| Barcode scanning | Caller options, lookup, row choice, quantity steps, a per-scan dialog that can split the remainder, and typed row barcodes | ([E-MISC-092](/kb/rules/e-misc-1/#e-misc-092) to [E-MISC-097](/kb/rules/e-misc-1/#e-misc-097), [E-MISC-583](/kb/rules/e-misc-5/#e-misc-583) to [E-MISC-586](/kb/rules/e-misc-5/#e-misc-586)) |
| POS payment dialog | Prefills outstanding amounts, including the change field | ([E-MISC-125](/kb/rules/e-misc-2/#e-misc-125) to [E-MISC-127](/kb/rules/e-misc-2/#e-misc-127), [E-MISC-587](/kb/rules/e-misc-5/#e-misc-587)) |
| Timesheet timer | The button resumes a running row or starts the first unstarted one | ([E-MISC-161](/kb/rules/e-misc-2/#e-misc-161), [E-MISC-162](/kb/rules/e-misc-2/#e-misc-162), [E-MISC-588](/kb/rules/e-misc-5/#e-misc-588)) |
| Party overview tab | Company and period choice, balances, trend, ageing, pipeline and advance cards, links to ledger and reconciliation | ([E-MISC-166](/kb/rules/e-misc-2/#e-misc-166) to [E-MISC-173](/kb/rules/e-misc-2/#e-misc-173), [E-MISC-589](/kb/rules/e-misc-5/#e-misc-589) to [E-MISC-597](/kb/rules/e-misc-5/#e-misc-597)) |
| Party items tab | Frequently bought list and item restrictions, with inherited rules marked | ([E-MISC-163](/kb/rules/e-misc-2/#e-misc-163) to [E-MISC-165](/kb/rules/e-misc-2/#e-misc-165), [E-MISC-598](/kb/rules/e-misc-5/#e-misc-598)) |
| Financial statements and trend reports | Filters, cell formatting, drill-down, period prefill, switching statements, growth and margin views | ([E-MISC-143](/kb/rules/e-misc-2/#e-misc-143), [E-MISC-149](/kb/rules/e-misc-2/#e-misc-149) to [E-MISC-153](/kb/rules/e-misc-2/#e-misc-153), [E-MISC-599](/kb/rules/e-misc-5/#e-misc-599), [E-MISC-600](/kb/rules/e-misc-5/#e-misc-600)) |
| Setup wizard | Persona, company and financial year checks, chart preview | ([E-MISC-154](/kb/rules/e-misc-2/#e-misc-154) to [E-MISC-158](/kb/rules/e-misc-2/#e-misc-158), [E-MISC-601](/kb/rules/e-misc-5/#e-misc-601)) |
| BOM designer | Tree editing and row menus, loading a STEP model, operation outputs reused by later steps, part pictures and 3D placements | ([E-MISC-174](/kb/rules/e-misc-2/#e-misc-174) to [E-MISC-197](/kb/rules/e-misc-2/#e-misc-197), [E-MISC-604](/kb/rules/e-misc-5/#e-misc-604) to [E-MISC-608](/kb/rules/e-misc-5/#e-misc-608)) |

## Calculations

| Calculation | Behaviour | Rules |
|---|---|---|
| Italian item tax | Rates summed per item code and rounded to the rate precision; tax is net amount times the unrounded rate at net amount precision; total has its own precision | ([E-MISC-350](/kb/rules/e-misc-3/#e-misc-350)) |
| Italian VAT summary and charge lines | Grouped by rate; Actual rows excluded; taxes on previous rows become extra lines | ([E-MISC-354](/kb/rules/e-misc-3/#e-misc-354) to [E-MISC-356](/kb/rules/e-misc-3/#e-misc-356)) |
| Imported line | Rate from line total over quantity when discounted; negative quantity for returns | ([E-MISC-315](/kb/rules/e-misc-3/#e-misc-315) to [E-MISC-317](/kb/rules/e-misc-3/#e-misc-317)) |
| Imported taxes and schedule | Actual rows; first term absorbs the difference to the grand total | ([E-MISC-321](/kb/rules/e-misc-3/#e-misc-321), [E-MISC-329](/kb/rules/e-misc-3/#e-misc-329)) |
| UAE item tax | Tax rows of category Valuation left out; each rate rounded at rate precision, amount at tax precision, then summed; exports zero rated | ([E-MISC-415](/kb/rules/e-misc-4/#e-misc-415) to [E-MISC-418](/kb/rules/e-misc-4/#e-misc-418)) |
| UAE reverse charge | VAT on configured accounts removed from taxes, grand total and outstanding; rounded total recomputed when enabled | ([E-MISC-421](/kb/rules/e-misc-4/#e-misc-421), [E-MISC-422](/kb/rules/e-misc-4/#e-misc-422)) |
| Actual tax rate in SA VAT audit | Amount over taxable amount times 100, 2 decimals | ([E-MISC-401](/kb/rules/e-misc-4/#e-misc-401) to [E-MISC-403](/kb/rules/e-misc-4/#e-misc-403)) |
| Video update due | Hour slots between runs against 1, 6 or 24 | ([E-MISC-505](/kb/rules/e-misc-5/#e-misc-505)) |
| Version ordering of code lists | Digit runs compared as numbers | ([E-MISC-249](/kb/rules/e-misc-3/#e-misc-249)) |
| Web price | First Item Price, then pricing rule, margin, discount | ([E-MISC-527](/kb/rules/e-misc-5/#e-misc-527) to [E-MISC-529](/kb/rules/e-misc-5/#e-misc-529)) |
| Item selection on documents | Valuation rate for internal transfers, price list discount, margin, stock quantity | ([E-MISC-553](/kb/rules/e-misc-5/#e-misc-553), [E-MISC-555](/kb/rules/e-misc-5/#e-misc-555), [E-MISC-557](/kb/rules/e-misc-5/#e-misc-557), [E-MISC-558](/kb/rules/e-misc-5/#e-misc-558)) |
| Portal payment amount | Order total less advance, or outstanding, converted when party currency differs | ([E-MISC-447](/kb/rules/e-misc-4/#e-misc-447)) |
| Whole number units | Quantity at field precision must equal its integer part | ([E-MISC-561](/kb/rules/e-misc-5/#e-misc-561) to [E-MISC-564](/kb/rules/e-misc-5/#e-misc-564)) |
| Activation level | Points from record counts and usage | ([E-MISC-479](/kb/rules/e-misc-4/#e-misc-479) to [E-MISC-481](/kb/rules/e-misc-4/#e-misc-481)) |
| Browser only | Withholding row amount ([E-MISC-079](/kb/rules/e-misc-1/#e-misc-079)), landed cost base amount ([E-MISC-118](/kb/rules/e-misc-1/#e-misc-118)), RFQ totals ([E-MISC-058](/kb/rules/e-misc-1/#e-misc-058)), POS payment prefill and write-off ([E-MISC-126](/kb/rules/e-misc-2/#e-misc-126), [E-MISC-127](/kb/rules/e-misc-2/#e-misc-127)), serial ranges ([E-MISC-090](/kb/rules/e-misc-1/#e-misc-090)), split of a partly scanned row ([E-MISC-584](/kb/rules/e-misc-5/#e-misc-584)), statement growth and margin columns ([E-MISC-600](/kb/rules/e-misc-5/#e-misc-600)), financial year by country ([E-MISC-601](/kb/rules/e-misc-5/#e-misc-601)), SLA countdown ([E-MISC-089](/kb/rules/e-misc-1/#e-misc-089)), legacy stock grid ([E-MISC-144](/kb/rules/e-misc-2/#e-misc-144), [E-MISC-146](/kb/rules/e-misc-2/#e-misc-146), [E-MISC-602](/kb/rules/e-misc-5/#e-misc-602), [E-MISC-603](/kb/rules/e-misc-5/#e-misc-603)), timers ([E-MISC-161](/kb/rules/e-misc-2/#e-misc-161), [E-MISC-162](/kb/rules/e-misc-2/#e-misc-162)), barcode quantities ([E-MISC-095](/kb/rules/e-misc-1/#e-misc-095), [E-MISC-096](/kb/rules/e-misc-1/#e-misc-096)), BOM designer quantities ([E-MISC-183](/kb/rules/e-misc-2/#e-misc-183), [E-MISC-184](/kb/rules/e-misc-2/#e-misc-184), [E-MISC-189](/kb/rules/e-misc-2/#e-misc-189)), fiscal year dates ([E-MISC-157](/kb/rules/e-misc-2/#e-misc-157)) | |

## Ledger postings

This package adds general ledger rows in one case only. Everything else creates drafts, master data or bank statement records.

| Event | Ledger | Effect | Currency and amount | Rules |
|---|---|---|---|---|
| UAE Purchase Invoice with reverse_charge Y | General | One extra row per eligible tax row on its VAT account, against the supplier: credit when the tax is added, debit otherwise | Company amount from the tax row; account amount in company or transaction currency according to the account | ([E-MISC-423](/kb/rules/e-misc-4/#e-misc-423), [E-MISC-424](/kb/rules/e-misc-4/#e-misc-424)) |
| Same document, at validation | None directly | VAT is deducted from the totals, so the supplier balance excludes it | Transaction and company currency | ([E-MISC-421](/kb/rules/e-misc-4/#e-misc-421), [E-MISC-422](/kb/rules/e-misc-4/#e-misc-422)) |
| Bank synchronisation | None | Submits a Bank Transaction with deposit or withdrawal | Provider currency | ([E-MISC-283](/kb/rules/e-misc-3/#e-misc-283), [E-MISC-284](/kb/rules/e-misc-3/#e-misc-284)) |

Cancellation of the reverse charge rows follows the invoice's own ledger reversal, which belongs to another package.

## Validations by document

| Document or action | Refusals and checks | Rules |
|---|---|---|
| Code List, Common Code | Default code must belong to the list; one code per record within a list; required file elements; row without code; upload source and name checks | ([E-MISC-244](/kb/rules/e-misc-3/#e-misc-244), [E-MISC-248](/kb/rules/e-misc-3/#e-misc-248), [E-MISC-616](/kb/rules/e-misc-6/#e-misc-616), [E-MISC-254](/kb/rules/e-misc-3/#e-misc-254), [E-MISC-256](/kb/rules/e-misc-3/#e-misc-256), [E-MISC-617](/kb/rules/e-misc-6/#e-misc-617), [E-MISC-260](/kb/rules/e-misc-3/#e-misc-260), [E-MISC-263](/kb/rules/e-misc-3/#e-misc-263)) |
| Import Supplier Invoice | Default stock unit; known country code; no duplicate invoice; write permission to start; browser filters on tax account and price list | ([E-MISC-019](/kb/rules/e-misc-1/#e-misc-019), [E-MISC-305](/kb/rules/e-misc-3/#e-misc-305), [E-MISC-320](/kb/rules/e-misc-3/#e-misc-320), [E-MISC-327](/kb/rules/e-misc-3/#e-misc-327), [E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)) |
| Lower Deduction Certificate | Dates ordered and inside the fiscal year; rate from 0 to below 100; limit above 0; no overlap; frozen and undeletable once used | ([E-MISC-332](/kb/rules/e-misc-3/#e-misc-332) to [E-MISC-336](/kb/rules/e-misc-3/#e-misc-336)) |
| South Africa VAT Settings | Company unchanged and South African; rows with account, unique, same company, not a group | ([E-MISC-038](/kb/rules/e-misc-1/#e-misc-038), [E-MISC-337](/kb/rules/e-misc-3/#e-misc-337) to [E-MISC-339](/kb/rules/e-misc-3/#e-misc-339)) |
| UAE VAT Settings | UAE company; same row checks | ([E-MISC-041](/kb/rules/e-misc-1/#e-misc-041), [E-MISC-340](/kb/rules/e-misc-3/#e-misc-340), [E-MISC-341](/kb/rules/e-misc-3/#e-misc-341)) |
| UAE Purchase Invoice | No recoverable standard rated expenses with reverse charge; VAT accounts configured | ([E-MISC-420](/kb/rules/e-misc-4/#e-misc-420), [E-MISC-425](/kb/rules/e-misc-4/#e-misc-425)) |
| Italian Sales Invoice | Company, customer, address, tax exemption and payment code data | ([E-MISC-358](/kb/rules/e-misc-3/#e-misc-358) to [E-MISC-361](/kb/rules/e-misc-3/#e-misc-361), [E-MISC-369](/kb/rules/e-misc-3/#e-misc-369)) |
| Nepal | No deletion of submitted or cancelled Sales Invoice or Payment Entry | ([E-MISC-299](/kb/rules/e-misc-3/#e-misc-299)) |
| Plaid | Bank account group required; bank token required for update; account insert failures | ([E-MISC-275](/kb/rules/e-misc-3/#e-misc-275), [E-MISC-276](/kb/rules/e-misc-3/#e-misc-276), [E-MISC-278](/kb/rules/e-misc-3/#e-misc-278), [E-MISC-279](/kb/rules/e-misc-3/#e-misc-279), [E-MISC-288](/kb/rules/e-misc-3/#e-misc-288), [E-MISC-621](/kb/rules/e-misc-6/#e-misc-621), [E-MISC-623](/kb/rules/e-misc-6/#e-misc-623)) |
| Video, Video Settings | Valid web address; YouTube id; key and frequency; key tested | ([E-MISC-499](/kb/rules/e-misc-5/#e-misc-499), [E-MISC-500](/kb/rules/e-misc-5/#e-misc-500), [E-MISC-502](/kb/rules/e-misc-5/#e-misc-502), [E-MISC-503](/kb/rules/e-misc-5/#e-misc-503), [E-MISC-509](/kb/rules/e-misc-5/#e-misc-509), [E-MISC-510](/kb/rules/e-misc-5/#e-misc-510)) |
| All transactions | Previous document consistency; same rate as source (Stop or warn); posting time readable; party account currencies; disabled and whole number units | ([E-MISC-537](/kb/rules/e-misc-5/#e-misc-537) to [E-MISC-542](/kb/rules/e-misc-5/#e-misc-542), [E-MISC-549](/kb/rules/e-misc-5/#e-misc-549), [E-MISC-561](/kb/rules/e-misc-5/#e-misc-561) to [E-MISC-564](/kb/rules/e-misc-5/#e-misc-564)) |
| Reports | Date order, company region and permission | ([E-MISC-373](/kb/rules/e-misc-4/#e-misc-373) to [E-MISC-375](/kb/rules/e-misc-4/#e-misc-375), [E-MISC-381](/kb/rules/e-misc-4/#e-misc-381), [E-MISC-396](/kb/rules/e-misc-4/#e-misc-396) to [E-MISC-398](/kb/rules/e-misc-4/#e-misc-398), [E-MISC-534](/kb/rules/e-misc-5/#e-misc-534)) |
| Booking | Portal enabled, time zone and formats, rate limits | ([E-MISC-568](/kb/rules/e-misc-5/#e-misc-568), [E-MISC-569](/kb/rules/e-misc-5/#e-misc-569), [E-MISC-573](/kb/rules/e-misc-5/#e-misc-573), [E-MISC-574](/kb/rules/e-misc-5/#e-misc-574)) |
| Client only | Setup wizard names and dates ([E-MISC-156](/kb/rules/e-misc-2/#e-misc-156), [E-MISC-157](/kb/rules/e-misc-2/#e-misc-157)), party loading prerequisites ([E-MISC-099](/kb/rules/e-misc-1/#e-misc-099), [E-MISC-106](/kb/rules/e-misc-1/#e-misc-106), [E-MISC-109](/kb/rules/e-misc-1/#e-misc-109)), get-items already-selected warning, which blocks nothing ([E-MISC-084](/kb/rules/e-misc-1/#e-misc-084)), barcode scan checks ([E-MISC-092](/kb/rules/e-misc-1/#e-misc-092), [E-MISC-096](/kb/rules/e-misc-1/#e-misc-096)), SMS fields ([E-MISC-129](/kb/rules/e-misc-2/#e-misc-129)), unsaved form when editing a credit limit ([E-MISC-171](/kb/rules/e-misc-2/#e-misc-171)) | |

Permission rules that guard data passed by clients: party access ([E-MISC-231](/kb/rules/e-misc-2/#e-misc-231)), quiet and required document permission ([E-MISC-232](/kb/rules/e-misc-2/#e-misc-232), [E-MISC-233](/kb/rules/e-misc-2/#e-misc-233)), user permission only checks ([E-MISC-234](/kb/rules/e-misc-2/#e-misc-234)), and report query restrictions including child tables ([E-MISC-531](/kb/rules/e-misc-5/#e-misc-531), [E-MISC-532](/kb/rules/e-misc-5/#e-misc-532)).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Global Defaults default_company | Fallback default company | ([E-MISC-218](/kb/rules/e-misc-2/#e-misc-218), [E-MISC-219](/kb/rules/e-misc-2/#e-misc-219)) |
| Company enable_perpetual_inventory | Perpetual inventory on or off | ([E-MISC-066](/kb/rules/e-misc-1/#e-misc-066), [E-MISC-222](/kb/rules/e-misc-2/#e-misc-222), [E-MISC-224](/kb/rules/e-misc-2/#e-misc-224)) |
| Company default_finance_book, cost_center | Defaults cached per request | ([E-MISC-220](/kb/rules/e-misc-2/#e-misc-220), [E-MISC-225](/kb/rules/e-misc-2/#e-misc-225)) |
| System Settings country | Last fallback for the region | ([E-MISC-227](/kb/rules/e-misc-2/#e-misc-227)) |
| System Settings apply_strict_user_permissions | Blank links in child rows are refused in restricted reports | ([E-MISC-532](/kb/rules/e-misc-5/#e-misc-532)) |
| regional_overrides hook | Replaces a function per country | ([E-MISC-208](/kb/rules/e-misc-2/#e-misc-208), [E-MISC-228](/kb/rules/e-misc-2/#e-misc-228)) |
| Stock Settings stock_uom | Required for supplier invoice import | ([E-MISC-305](/kb/rules/e-misc-3/#e-misc-305), [E-MISC-317](/kb/rules/e-misc-3/#e-misc-317)) |
| Stock Settings show_barcode_field | Set by business domain | ([E-MISC-212](/kb/rules/e-misc-2/#e-misc-212)) |
| User default enable_serial_and_batch_no_for_item = 0 or unset | Hides serial and batch fields | ([E-MISC-064](/kb/rules/e-misc-1/#e-misc-064)) |
| Selling Settings proforma_email_template | Template of the proforma invoice email | ([E-MISC-511](/kb/rules/e-misc-5/#e-misc-511)) |
| Installed apps list | Warning or refusal when the payments app is absent | ([E-MISC-075](/kb/rules/e-misc-1/#e-misc-075), [E-MISC-478](/kb/rules/e-misc-4/#e-misc-478)) |
| Global Defaults demo_company | Offers demo data deletion | ([E-MISC-121](/kb/rules/e-misc-2/#e-misc-121), [E-MISC-202](/kb/rules/e-misc-2/#e-misc-202)) |
| Buying and Selling Settings maintain_same_rate_action, role_to_override_stop_action | Stop, warn or override on rate differences | ([E-MISC-540](/kb/rules/e-misc-5/#e-misc-540)) |
| Accounts add_taxes_from_item_tax_template | Adds tax rows from the item template | ([E-MISC-554](/kb/rules/e-misc-5/#e-misc-554)) |
| fetch_valuation_rate_for_internal_transaction | Valuation rate on internal transfers | ([E-MISC-553](/kb/rules/e-misc-5/#e-misc-553)) |
| Terms and Conditions copy_attachments_to_transaction | Copies attachments to documents | ([E-MISC-536](/kb/rules/e-misc-5/#e-misc-536)) |
| Selling, Buying, Stock naming settings | Naming series or manual names | ([E-MISC-512](/kb/rules/e-misc-5/#e-misc-512), [E-MISC-513](/kb/rules/e-misc-5/#e-misc-513)) |
| Portal Settings default_role | Party type created for a new portal user | ([E-MISC-295](/kb/rules/e-misc-3/#e-misc-295)) |
| Plaid Settings enabled, automatic_sync, enable_european_access, credentials | Linking, hourly sync, countries | ([E-MISC-267](/kb/rules/e-misc-3/#e-misc-267), [E-MISC-269](/kb/rules/e-misc-3/#e-misc-269), [E-MISC-619](/kb/rules/e-misc-6/#e-misc-619), [E-MISC-285](/kb/rules/e-misc-3/#e-misc-285)) |
| Video Settings | Tracking, key, frequency | ([E-MISC-047](/kb/rules/e-misc-1/#e-misc-047), [E-MISC-501](/kb/rules/e-misc-5/#e-misc-501), [E-MISC-504](/kb/rules/e-misc-5/#e-misc-504), [E-MISC-505](/kb/rules/e-misc-5/#e-misc-505), [E-MISC-508](/kb/rules/e-misc-5/#e-misc-508) to [E-MISC-510](/kb/rules/e-misc-5/#e-misc-510), [E-MISC-534](/kb/rules/e-misc-5/#e-misc-534)) |
| CRM Settings enable_opportunity_creation_from_contact_us | Lead and Opportunity from contact form | ([E-MISC-472](/kb/rules/e-misc-4/#e-misc-472)) |
| CRM Settings default_valid_till | Quotation validity sent at boot | ([E-MISC-429](/kb/rules/e-misc-4/#e-misc-429)) |
| Contact Us Settings is_disabled | Contact form does nothing | ([E-MISC-471](/kb/rules/e-misc-4/#e-misc-471)) |
| Support Settings | Help sections, forum posts, external search sources | ([E-MISC-438](/kb/rules/e-misc-4/#e-misc-438), [E-MISC-439](/kb/rules/e-misc-4/#e-misc-439), [E-MISC-464](/kb/rules/e-misc-4/#e-misc-464) to [E-MISC-468](/kb/rules/e-misc-4/#e-misc-468), [E-MISC-578](/kb/rules/e-misc-5/#e-misc-578)) |
| Appointment Booking Settings | Portal on or off, advance days, duration, holidays, agents, redirect, link expiry | ([E-MISC-568](/kb/rules/e-misc-5/#e-misc-568), [E-MISC-570](/kb/rules/e-misc-5/#e-misc-570) to [E-MISC-572](/kb/rules/e-misc-5/#e-misc-572), [E-MISC-576](/kb/rules/e-misc-5/#e-misc-576)) |
| Log settings default | Repost Item Valuation logs kept 60 days | ([E-MISC-210](/kb/rules/e-misc-2/#e-misc-210)) |
| UAE VAT Settings, South Africa VAT Settings | Which accounts count as VAT | ([E-MISC-398](/kb/rules/e-misc-4/#e-misc-398), [E-MISC-420](/kb/rules/e-misc-4/#e-misc-420)) |

Session start also sends a range of settings to the browser and removes disabled default price lists ([E-MISC-215](/kb/rules/e-misc-2/#e-misc-215), [E-MISC-428](/kb/rules/e-misc-4/#e-misc-428) to [E-MISC-434](/kb/rules/e-misc-4/#e-misc-434)).

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| BOM cost resume, parallel reposting, project reminders, overdue agreements, appointment expiry, reposting, project status, rule evaluation | Every 15 minutes, hourly and hourly maintenance | ([E-MISC-207](/kb/rules/e-misc-2/#e-misc-207)) |
| Auto-closing, status updates, fiscal years, depreciation, emails, reordering, subscriptions, ledger health checks and more (most bodies live in other packages) | Daily maintenance | ([E-MISC-611](/kb/rules/e-misc-5/#e-misc-611)) |
| Exchange rate revaluation, stock ledger audit, deferred accounting | Weekly and monthly | ([E-MISC-612](/kb/rules/e-misc-5/#e-misc-612)) |
| Plaid synchronisation | Hourly maintenance when enabled and automatic | ([E-MISC-285](/kb/rules/e-misc-3/#e-misc-285), [E-MISC-620](/kb/rules/e-misc-6/#e-misc-620)) |
| Video statistics | Hourly maintenance when due | ([E-MISC-504](/kb/rules/e-misc-5/#e-misc-504), [E-MISC-505](/kb/rules/e-misc-5/#e-misc-505)) |
| Retry of failed bulk conversions | Hourly maintenance, or on demand | ([E-MISC-490](/kb/rules/e-misc-4/#e-misc-490)) |
| Bulk conversion | Queued per request | ([E-MISC-483](/kb/rules/e-misc-4/#e-misc-483), [E-MISC-485](/kb/rules/e-misc-4/#e-misc-485)) |
| Supplier invoice import | Long queue, 3600 second timeout | ([E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)) |
| Bulk rename | Long queue, 500 rows per job | ([E-MISC-495](/kb/rules/e-misc-5/#e-misc-495), [E-MISC-497](/kb/rules/e-misc-5/#e-misc-497)) |

Events on documents: global validation hooks, user and company events, rename handling and country handlers ([E-MISC-204](/kb/rules/e-misc-2/#e-misc-204) to [E-MISC-206](/kb/rules/e-misc-2/#e-misc-206), [E-MISC-294](/kb/rules/e-misc-3/#e-misc-294), [E-MISC-295](/kb/rules/e-misc-3/#e-misc-295), [E-MISC-300](/kb/rules/e-misc-3/#e-misc-300), [E-MISC-368](/kb/rules/e-misc-3/#e-misc-368)).

More wiring declared by the application:

- Country handlers on invoice submit, cancel, validate and delete, company rename and address validation ([E-MISC-609](/kb/rules/e-misc-5/#e-misc-609)).
- User, communication, contact, lead, campaign and payment request events ([E-MISC-610](/kb/rules/e-misc-5/#e-misc-610)).
- The document types and rows that carry accounting dimension fields ([E-MISC-613](/kb/rules/e-misc-5/#e-misc-613)).
- Link checks skipped on deletion, similar item grouping, call logs on timelines and item search registration ([E-MISC-614](/kb/rules/e-misc-6/#e-misc-614)).
- Regional code sees the company through a temporary request flag around address, validation, ledger row, tax breakup and round-off operations ([E-MISC-632](/kb/rules/e-misc-6/#e-misc-632), [E-MISC-533](/kb/rules/e-misc-5/#e-misc-533)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| import_genericode | Upload a code list file | ([E-MISC-616](/kb/rules/e-misc-6/#e-misc-616)) |
| process_genericode_import | Create common codes | ([E-MISC-617](/kb/rules/e-misc-6/#e-misc-617)) |
| get_link_token, get_plaid_configuration | Link token and client configuration | ([E-MISC-618](/kb/rules/e-misc-6/#e-misc-618), [E-MISC-619](/kb/rules/e-misc-6/#e-misc-619)) |
| add_institution, add_bank_accounts | Save bank and accounts | ([E-MISC-274](/kb/rules/e-misc-3/#e-misc-274) to [E-MISC-278](/kb/rules/e-misc-3/#e-misc-278)) |
| enqueue_synchronization | Queue bank sync | ([E-MISC-620](/kb/rules/e-misc-6/#e-misc-620)) |
| get_link_token_for_update, update_bank_account_ids | Repair a link | ([E-MISC-621](/kb/rules/e-misc-6/#e-misc-621), [E-MISC-623](/kb/rules/e-misc-6/#e-misc-623)) |
| process_file_data | Start supplier invoice import | ([E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)) |
| export_invoices, generate_single_invoice | Italian e-invoice download and regeneration | ([E-MISC-351](/kb/rules/e-misc-3/#e-misc-351), [E-MISC-364](/kb/rules/e-misc-3/#e-misc-364)) |
| transaction_processing, retry | Bulk conversion and retry | ([E-MISC-482](/kb/rules/e-misc-4/#e-misc-482), [E-MISC-483](/kb/rules/e-misc-4/#e-misc-483), [E-MISC-490](/kb/rules/e-misc-4/#e-misc-490)) |
| get_doctypes, upload (Rename Tool) | Renameable types and rename upload | ([E-MISC-493](/kb/rules/e-misc-4/#e-misc-493) to [E-MISC-495](/kb/rules/e-misc-5/#e-misc-495)) |
| get_id_from_url, batch_update_youtube_data | Video id and statistics refresh | ([E-MISC-502](/kb/rules/e-misc-5/#e-misc-502), [E-MISC-506](/kb/rules/e-misc-5/#e-misc-506)) |
| get_task_html, get_timesheet_html | More rows on the project page | ([E-MISC-453](/kb/rules/e-misc-4/#e-misc-453), [E-MISC-455](/kb/rules/e-misc-4/#e-misc-455)) |
| get_help_results_sections | Help search (guests allowed) | ([E-MISC-464](/kb/rules/e-misc-4/#e-misc-464)) |
| send_message (override) | Website contact form (guests, rate limited) | ([E-MISC-471](/kb/rules/e-misc-4/#e-misc-471)) |
| get_appointment_slots, create_appointment | Public booking (guests, rate limited) | ([E-MISC-569](/kb/rules/e-misc-5/#e-misc-569), [E-MISC-574](/kb/rules/e-misc-5/#e-misc-574)) |
| get_context_for_dev | Banking app boot data in developer mode | ([E-MISC-567](/kb/rules/e-misc-5/#e-misc-567)) |
| Bulk Transaction Log list and count | Virtual document listing | ([E-MISC-237](/kb/rules/e-misc-2/#e-misc-237), [E-MISC-239](/kb/rules/e-misc-2/#e-misc-239), [E-MISC-240](/kb/rules/e-misc-2/#e-misc-240), [E-MISC-615](/kb/rules/e-misc-6/#e-misc-615)) |
| process_item_selection | Server side item selection on a document | ([E-MISC-551](/kb/rules/e-misc-5/#e-misc-551), [E-MISC-552](/kb/rules/e-misc-5/#e-misc-552)) |

## India-specific behaviour

The one India-specific area here is the Lower Deduction Certificate for tax deducted at source. The PAN follows the supplier tax id until the certificate is used ([E-MISC-331](/kb/rules/e-misc-3/#e-misc-331)). Dates must be ordered and inside the fiscal year, the rate from 0 to below 100 and the limit above 0 ([E-MISC-332](/kb/rules/e-misc-3/#e-misc-332), [E-MISC-333](/kb/rules/e-misc-3/#e-misc-333)). Periods may not overlap for the same supplier, category and company, though only one other certificate is compared ([E-MISC-334](/kb/rules/e-misc-3/#e-misc-334)). A certificate named by a submitted Tax Withholding Entry is frozen in its key fields and cannot be deleted ([E-MISC-335](/kb/rules/e-misc-3/#e-misc-335), [E-MISC-336](/kb/rules/e-misc-3/#e-misc-336)). Data model and roles are in ([E-MISC-021](/kb/rules/e-misc-1/#e-misc-021) to [E-MISC-024](/kb/rules/e-misc-1/#e-misc-024)); the definition also fills an empty PAN from the supplier `pan` field ([E-MISC-022](/kb/rules/e-misc-1/#e-misc-022)).

Smaller India-relevant points in shared scripts: a withholding row amount is rounded to whole units when its category says so ([E-MISC-079](/kb/rules/e-misc-1/#e-misc-079)), India is among the countries whose financial year runs 1 April to 31 March in the setup wizard ([E-MISC-601](/kb/rules/e-misc-5/#e-misc-601)), and short amounts on party overviews use Indian digit grouping when the currency format asks for it ([E-MISC-591](/kb/rules/e-misc-5/#e-misc-591)).

Other country behaviour:

- **Italy**: custom fields, permissions, report, payment codes and e-invoicing ([E-MISC-214](/kb/rules/e-misc-2/#e-misc-214), [E-MISC-342](/kb/rules/e-misc-3/#e-misc-342) to [E-MISC-372](/kb/rules/e-misc-3/#e-misc-372)).
- **United Arab Emirates** (item tax data also for Saudi Arabia): fields, print formats, export zero rating, reverse charge ([E-MISC-409](/kb/rules/e-misc-4/#e-misc-409) to [E-MISC-425](/kb/rules/e-misc-4/#e-misc-425)).
- **South Africa**: fields, roles, settings and VAT audit ([E-MISC-396](/kb/rules/e-misc-4/#e-misc-396) to [E-MISC-407](/kb/rules/e-misc-4/#e-misc-407)).
- **United States**: 1099 flag, print format and report ([E-MISC-374](/kb/rules/e-misc-4/#e-misc-374) to [E-MISC-380](/kb/rules/e-misc-4/#e-misc-380), [E-MISC-426](/kb/rules/e-misc-4/#e-misc-426), [E-MISC-427](/kb/rules/e-misc-4/#e-misc-427)).
- **Australia**: tax rules at setup ([E-MISC-304](/kb/rules/e-misc-3/#e-misc-304)). **Turkey**: nothing ([E-MISC-408](/kb/rules/e-misc-4/#e-misc-408)). **Nepal**: deletion block ([E-MISC-299](/kb/rules/e-misc-3/#e-misc-299)).
- Address templates per country are installed at setup ([E-MISC-301](/kb/rules/e-misc-3/#e-misc-301) to [E-MISC-303](/kb/rules/e-misc-3/#e-misc-303)).

## Reports

### Electronic Invoice Register
Answers which sales invoices exist for e-invoicing. Filters: from_date (default one month ago), to_date (today), customer, company (required). Columns and figures are exactly those of the sales register, which belongs to another package. A button downloads the e-invoices as a zip ([E-MISC-052](/kb/rules/e-misc-1/#e-misc-052), [E-MISC-343](/kb/rules/e-misc-3/#e-misc-343), [E-MISC-373](/kb/rules/e-misc-4/#e-misc-373), [E-MISC-351](/kb/rules/e-misc-3/#e-misc-351), [E-MISC-352](/kb/rules/e-misc-3/#e-misc-352)).

### IRS 1099
Answers how much was paid to suppliers flagged for 1099 in a fiscal year, for United States companies. Filters: company, fiscal_year, supplier_group. Columns: supplier group, supplier, tax id, total payments. The total is debit minus credit of supplier ledger rows from payment vouchers plus base_paid_amount of paid purchase invoices ([E-MISC-053](/kb/rules/e-misc-1/#e-misc-053), [E-MISC-374](/kb/rules/e-misc-4/#e-misc-374) to [E-MISC-378](/kb/rules/e-misc-4/#e-misc-378)). Address helpers for the printed form have no caller ([E-MISC-379](/kb/rules/e-misc-4/#e-misc-379), [E-MISC-380](/kb/rules/e-misc-4/#e-misc-380)).

### UAE VAT 201
Answers the figures of the VAT return. Filters: company, from_date, to_date ([E-MISC-054](/kb/rules/e-misc-1/#e-misc-054)). Columns: number, legend, amount, VAT amount in company currency ([E-MISC-381](/kb/rules/e-misc-4/#e-misc-381), [E-MISC-382](/kb/rules/e-misc-4/#e-misc-382), [E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

| Box | Figure | Rules |
|---|---|---|
| 1a to 1g | Standard rated sales and VAT per emirate | ([E-MISC-384](/kb/rules/e-misc-4/#e-misc-384), [E-MISC-386](/kb/rules/e-misc-4/#e-misc-386), [E-MISC-387](/kb/rules/e-misc-4/#e-misc-387)) |
| 1 | Sales without a recognised emirate | ([E-MISC-385](/kb/rules/e-misc-4/#e-misc-385)) |
| 2 | Tourist refunds, shown negative | ([E-MISC-383](/kb/rules/e-misc-4/#e-misc-383), [E-MISC-394](/kb/rules/e-misc-4/#e-misc-394)) |
| 3 | Reverse charge supplies | ([E-MISC-389](/kb/rules/e-misc-4/#e-misc-389), [E-MISC-391](/kb/rules/e-misc-4/#e-misc-391)) |
| 4, 5 | Zero rated and exempt supplies | ([E-MISC-383](/kb/rules/e-misc-4/#e-misc-383), [E-MISC-395](/kb/rules/e-misc-4/#e-misc-395)) |
| 9 | Standard rated expenses and recoverable VAT | ([E-MISC-392](/kb/rules/e-misc-4/#e-misc-392), [E-MISC-393](/kb/rules/e-misc-4/#e-misc-393), [E-MISC-518](/kb/rules/e-misc-5/#e-misc-518)) |
| 10 | Recoverable reverse charge | ([E-MISC-390](/kb/rules/e-misc-4/#e-misc-390), [E-MISC-391](/kb/rules/e-misc-4/#e-misc-391), [E-MISC-518](/kb/rules/e-misc-5/#e-misc-518)) |

### VAT Audit Report (South Africa)
Lists tax by invoice, rate and direction. Filters: company, from_date, to_date ([E-MISC-055](/kb/rules/e-misc-1/#e-misc-055), [E-MISC-396](/kb/rules/e-misc-4/#e-misc-396), [E-MISC-397](/kb/rules/e-misc-4/#e-misc-397)). Columns: posting date, account, voucher type (hidden), reference, party type (hidden), party, details, net, tax and gross amounts. Only submitted non-opening invoices and configured VAT accounts count; net is taken once per rate group, deductions are kept apart, gross is net plus tax, and each section has a total ([E-MISC-398](/kb/rules/e-misc-4/#e-misc-398) to [E-MISC-405](/kb/rules/e-misc-4/#e-misc-405)).

### YouTube Interactions
Lists videos that have a view count, most viewed first. Filters: from_date, to_date on the publish date. Columns: published date, title, duration, views, likes, dislikes, comments. A stacked chart shows likes and views; the summary is total views. Nothing is returned without tracking enabled and filters ([E-MISC-056](/kb/rules/e-misc-1/#e-misc-056), [E-MISC-534](/kb/rules/e-misc-5/#e-misc-534), [E-MISC-535](/kb/rules/e-misc-5/#e-misc-535)).

### Other listings
Daily bulk logs ([E-MISC-235](/kb/rules/e-misc-2/#e-misc-235) to [E-MISC-237](/kb/rules/e-misc-2/#e-misc-237), [E-MISC-239](/kb/rules/e-misc-2/#e-misc-239), [E-MISC-240](/kb/rules/e-misc-2/#e-misc-240), [E-MISC-615](/kb/rules/e-misc-6/#e-misc-615)), portal pages for material requests and orders ([E-MISC-441](/kb/rules/e-misc-4/#e-misc-441), [E-MISC-442](/kb/rules/e-misc-4/#e-misc-442), [E-MISC-444](/kb/rules/e-misc-4/#e-misc-444)), project pages ([E-MISC-451](/kb/rules/e-misc-4/#e-misc-451), [E-MISC-452](/kb/rules/e-misc-4/#e-misc-452), [E-MISC-454](/kb/rules/e-misc-4/#e-misc-454)), partner directory ([E-MISC-449](/kb/rules/e-misc-4/#e-misc-449)), support and help pages ([E-MISC-438](/kb/rules/e-misc-4/#e-misc-438), [E-MISC-463](/kb/rules/e-misc-4/#e-misc-463), [E-MISC-578](/kb/rules/e-misc-5/#e-misc-578), [E-MISC-579](/kb/rules/e-misc-5/#e-misc-579)).

## Porting notes

**Framework assumptions**
- The virtual Bulk Transaction Log is a read model over detail rows; its single view and list can count differently when a row has another status ([E-MISC-001](/kb/rules/e-misc-1/#e-misc-001), [E-MISC-235](/kb/rules/e-misc-2/#e-misc-235) to [E-MISC-237](/kb/rules/e-misc-2/#e-misc-237)).
- Company, finance book, cost center and perpetual inventory lookups are cached for one request and are not refreshed after a change in the same request ([E-MISC-220](/kb/rules/e-misc-2/#e-misc-220), [E-MISC-224](/kb/rules/e-misc-2/#e-misc-224)).
- Regional overrides replace the whole function; use a strategy table by country and operation ([E-MISC-228](/kb/rules/e-misc-2/#e-misc-228)).
- Several flows rely on savepoints for per-item isolation ([E-MISC-281](/kb/rules/e-misc-3/#e-misc-281), [E-MISC-313](/kb/rules/e-misc-3/#e-misc-313), [E-MISC-485](/kb/rules/e-misc-4/#e-misc-485), [E-MISC-491](/kb/rules/e-misc-4/#e-misc-491)); a code list import is rolled back as a whole on a failing row ([E-MISC-262](/kb/rules/e-misc-3/#e-misc-262)).
- Server defaults never overwrite values sent by the client ([E-MISC-546](/kb/rules/e-misc-5/#e-misc-546)).

**Concurrency and performance**
- E-invoice file replacement removes and recreates the file and is not atomic ([E-MISC-371](/kb/rules/e-misc-3/#e-misc-371)).
- Project pages share one offset in the browser across four lists ([E-MISC-061](/kb/rules/e-misc-1/#e-misc-061)). Tasks arrive 100 per page while the script starts loading more at 10, so rows repeat ([E-MISC-061](/kb/rules/e-misc-1/#e-misc-061)). On the server the task status argument is ignored ([E-MISC-452](/kb/rules/e-misc-4/#e-misc-452)) and later timesheet pages lose their header data ([E-MISC-454](/kb/rules/e-misc-4/#e-misc-454)).
- Address template setup overwrites user changes ([E-MISC-303](/kb/rules/e-misc-3/#e-misc-303), [E-MISC-304](/kb/rules/e-misc-3/#e-misc-304)).

**Probable defects, to be decided rather than copied**
- Multi-document e-invoice files give every invoice all lines, taxes and terms ([E-MISC-313](/kb/rules/e-misc-3/#e-misc-313)).
- Unescaping of an ampersand in an imported supplier name leaves a semicolon ([E-MISC-325](/kb/rules/e-misc-3/#e-misc-325)).
- Only one other certificate is checked for overlap ([E-MISC-334](/kb/rules/e-misc-3/#e-misc-334)).
- A missing company tax id makes the attachment lookup return nothing at all, which callers cannot iterate ([E-MISC-365](/kb/rules/e-misc-3/#e-misc-365)).
- The 1099 payer and party address helpers can pick an arbitrary address ([E-MISC-379](/kb/rules/e-misc-4/#e-misc-379), [E-MISC-380](/kb/rules/e-misc-4/#e-misc-380)).
- The activation help routine calls the level function without its argument ([E-MISC-481](/kb/rules/e-misc-4/#e-misc-481)).
- The bulk flag stays set when a conversion raises ([E-MISC-487](/kb/rules/e-misc-4/#e-misc-487)); a mapper hook replaces a whole source entry ([E-MISC-486](/kb/rules/e-misc-4/#e-misc-486)).
- The synchronised transaction log count is one short ([E-MISC-281](/kb/rules/e-misc-3/#e-misc-281)); the Bank form calls the update-token method with GET although it accepts POST only, and its empty-token check can never fire ([E-MISC-621](/kb/rules/e-misc-6/#e-misc-621), [E-MISC-622](/kb/rules/e-misc-6/#e-misc-622)).
- The portal role guard flag is never reset ([E-MISC-294](/kb/rules/e-misc-3/#e-misc-294)).
- Code list example values may miss columns with escaped identifiers ([E-MISC-259](/kb/rules/e-misc-3/#e-misc-259)).
- Repricing after item selection appears never to run ([E-MISC-559](/kb/rules/e-misc-5/#e-misc-559)).
- The payment request lookup on portal orders ignores the document type ([E-MISC-444](/kb/rules/e-misc-4/#e-misc-444)).
- The bank account creation call is not awaited before the success message ([E-MISC-030](/kb/rules/e-misc-1/#e-misc-030)).
- The per-scan dialog never completes the scan sequence, so its later steps do not run ([E-MISC-584](/kb/rules/e-misc-5/#e-misc-584)).
- A second import can be started while one is running, and a dead job leaves the status in processing ([E-MISC-626](/kb/rules/e-misc-6/#e-misc-626)).
- A successful bulk log stores the text None as its error, a conversion that returns nothing counts as success, and a retry drops the original arguments ([E-MISC-487](/kb/rules/e-misc-4/#e-misc-487), [E-MISC-488](/kb/rules/e-misc-4/#e-misc-488), [E-MISC-491](/kb/rules/e-misc-4/#e-misc-491)).
- The POS payment dialog submits once per non-zero row ([E-MISC-125](/kb/rules/e-misc-2/#e-misc-125)).
- Removing reverse charge VAT ignores whether a tax row adds or deducts ([E-MISC-421](/kb/rules/e-misc-4/#e-misc-421)).

**Fragile or deprecated areas**
- Deprecation wrappers and their severity by version ([E-MISC-241](/kb/rules/e-misc-2/#e-misc-241), [E-MISC-241](/kb/rules/e-misc-2/#e-misc-241), [E-MISC-242](/kb/rules/e-misc-2/#e-misc-242), [E-MISC-367](/kb/rules/e-misc-3/#e-misc-367)).
- The Rename Tool type list method is deprecated ([E-MISC-493](/kb/rules/e-misc-4/#e-misc-493)).
- The portal time log page refers to a document type that does not seem to exist ([E-MISC-470](/kb/rules/e-misc-4/#e-misc-470)).

## Open questions

- Whether any template calls the unused project page helper ([E-MISC-062](/kb/rules/e-misc-1/#e-misc-062)), the portal attachment helper ([E-MISC-448](/kb/rules/e-misc-4/#e-misc-448)).
- set_perpetual_inventory has no application caller ([E-MISC-222](/kb/rules/e-misc-2/#e-misc-222)); the same holds for the webhook address helper ([E-MISC-290](/kb/rules/e-misc-3/#e-misc-290)), the URL import of code lists ([E-MISC-255](/kb/rules/e-misc-3/#e-misc-255)) and the description field upgrade ([E-MISC-476](/kb/rules/e-misc-4/#e-misc-476)).
- Whether the framework enforces read permission on the document for get_link_token ([E-MISC-618](/kb/rules/e-misc-6/#e-misc-618)).
- The handling of escaped column identifiers in genericode import ([E-MISC-259](/kb/rules/e-misc-3/#e-misc-259)).
- The intent behind the possible defects in ([E-MISC-621](/kb/rules/e-misc-6/#e-misc-621), [E-MISC-313](/kb/rules/e-misc-3/#e-misc-313), [E-MISC-365](/kb/rules/e-misc-3/#e-misc-365), [E-MISC-379](/kb/rules/e-misc-4/#e-misc-379), [E-MISC-380](/kb/rules/e-misc-4/#e-misc-380), [E-MISC-481](/kb/rules/e-misc-4/#e-misc-481), [E-MISC-559](/kb/rules/e-misc-5/#e-misc-559)).
- Whether the Time Log page ([E-MISC-470](/kb/rules/e-misc-4/#e-misc-470)), and the certification page whose document types belong to another application ([E-MISC-577](/kb/rules/e-misc-5/#e-misc-577)), are still in use.
- No document in this tree sets the previous-document link map and no caller of the link filter method was found ([E-MISC-543](/kb/rules/e-misc-5/#e-misc-543)).
- The POS payment dialog has no caller or template in the sources, so its rules may describe unused code ([E-MISC-125](/kb/rules/e-misc-2/#e-misc-125) to [E-MISC-127](/kb/rules/e-misc-2/#e-misc-127), [E-MISC-587](/kb/rules/e-misc-5/#e-misc-587)).
- No script or caller was found for the legacy stock grid, analytics grid and stock balance settings ([E-MISC-144](/kb/rules/e-misc-2/#e-misc-144) to [E-MISC-148](/kb/rules/e-misc-2/#e-misc-148), [E-MISC-602](/kb/rules/e-misc-5/#e-misc-602), [E-MISC-603](/kb/rules/e-misc-5/#e-misc-603)); whether entries on the to date are dropped depends on framework date parsing ([E-MISC-146](/kb/rules/e-misc-2/#e-misc-146)).
- Whether the project page handlers match the current template is not established ([E-MISC-061](/kb/rules/e-misc-1/#e-misc-061)).
- The image saving step of the BOM designer does not check for a missing 3D picture; what would be uploaded is not established ([E-MISC-607](/kb/rules/e-misc-5/#e-misc-607)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-misc-1/) | E-MISC-001 to E-MISC-120 |
| [Part 2](/kb/rules/e-misc-2/) | E-MISC-121 to E-MISC-243 |
| [Part 3](/kb/rules/e-misc-3/) | E-MISC-244 to E-MISC-372 |
| [Part 4](/kb/rules/e-misc-4/) | E-MISC-373 to E-MISC-493 |
| [Part 5](/kb/rules/e-misc-5/) | E-MISC-494 to E-MISC-613 |
| [Part 6](/kb/rules/e-misc-6/) | E-MISC-614 to E-MISC-632 |
