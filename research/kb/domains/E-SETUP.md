# E-SETUP: Company, masters, authorisation and setup

Rule ids below refer to `research/kb/rules/E-SETUP.jsonl`.

## Purpose and scope

This package holds the master data and site setup that every transaction depends on. It covers the company and its defaults, currency exchange rates, party and item hierarchies, employees and holidays, sales organisation, terms templates, approval rules, the email digest, bulk deletion of a company's transactions, and the steps run at installation. It posts nothing to any ledger.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Definition rules |
|---|---|---|---|---|---|
| Company | A legal entity, optionally in a group tree | abbreviation, currency, country, chart of accounts source, default accounts, warehouses, cost centres, inventory settings | parent Company; owns Account, Cost Center, Warehouse, Department | tree; currency, valuation method and inventory switches lock with history | E-SETUP-114 to E-SETUP-127 |
| Currency Exchange | Rate between two currencies on a date | date, currencies, rate (9 decimals), buying and selling flags | Currency | key fields fixed after first save | E-SETUP-012 to E-SETUP-014 |
| Authorization Rule | Approval needed above a threshold | transaction, basis, threshold, restricted and approving user or role, company | User, Role, Customer, Item, Item Group, Employee, Designation | not submittable | E-SETUP-002 to E-SETUP-005 |
| Authorization Control | Host for the approval check logic | none | none | single | E-SETUP-001 |
| Branch | Location label | name | used by Employee | plain master | E-SETUP-006 to E-SETUP-008 |
| Brand | Item grouping with per-company defaults | name, description, default rows | Item, Item Default | plain master | E-SETUP-009 to E-SETUP-011 |
| Customer Group | Customer hierarchy | parent, group flag, price list, payment terms, accounts, credit limits | Customer, Price List, Account | tree | E-SETUP-015 to E-SETUP-018 |
| Department | Organisation hierarchy per company | name, parent, company, disabled | Company, Employee | tree | E-SETUP-019 to E-SETUP-021 |
| Designation | Job title | name, description | Employee | plain master | E-SETUP-022 to E-SETUP-024 |
| Driver | Person who drives delivery vehicles | status, licence data, transporter or employee, address | Employee, Supplier, User | status Active, Suspended, Left | E-SETUP-025 to E-SETUP-028 |
| Driving License Category | Licence class row | class, dates | child of Driver | child table | E-SETUP-029 to E-SETUP-030 |
| Email Digest | Scheduled summary mail for a company | frequency, content switches, recipients | Company, User | enabled flag | E-SETUP-031 to E-SETUP-036 |
| Email Digest Recipient | Recipient row | user | child of Email Digest | child table | E-SETUP-037 to E-SETUP-038 |
| Employee | Person employed by a company | names, status, company, department, reporting manager, user, dates, holiday list | User, Company, Department, Sales Person | tree by reports_to; status Active, Inactive, Suspended, Left | E-SETUP-128 to E-SETUP-139 |
| Employee Education | Education row | school, qualification, level, year | child of Employee | child table | E-SETUP-039 to E-SETUP-040 |
| Employee External Work History | Prior employment row | employer, designation, salary | child of Employee | child table | E-SETUP-041 to E-SETUP-042 |
| Employee Internal Work History | Posting row within the company | branch, department, designation, dates | child of Employee | child table | E-SETUP-048 to E-SETUP-049 |
| Employee Group | Named list of employees | name, members | Employee | plain master | E-SETUP-043 to E-SETUP-045 |
| Employee Group Table | Member row | employee, name, user | child of Employee Group | child table | E-SETUP-046 to E-SETUP-047 |
| Global Defaults | Site-wide defaults | default company and currency, country, display switches | Company, Currency, UOM | single | E-SETUP-050 to E-SETUP-053 |
| Holiday List | Holidays and weekly offs for a period | from and to date, rows, total, country | Company, Employee, Workstation, Service Level Agreement | plain master | E-SETUP-056 to E-SETUP-059 |
| Holiday | One holiday row | date, description, weekly off, half day | child of Holiday List | child table | E-SETUP-054 to E-SETUP-055 |
| Incoterm | Standard delivery term | code, title | transactions | plain master, seeded | E-SETUP-060 to E-SETUP-062 |
| Item Group | Item hierarchy with defaults and taxes | parent, group flag, per-company defaults, tax rows | Item, Item Default, Item Tax | tree | E-SETUP-063 to E-SETUP-066 |
| Party Type | Kinds of party that may appear in the ledger | party type, account type | GL Entry, Account | account type locked once used | E-SETUP-067 to E-SETUP-069 |
| Quotation Lost Reason | Reason a quotation was lost | reason | Quotation | plain master | E-SETUP-070 to E-SETUP-072 |
| Quotation Lost Reason Detail | Row linking a lost reason | reason | child table | child table | E-SETUP-073 to E-SETUP-074 |
| Sales Partner | Reseller or agent with commission and public page | commission rate, targets, route, website | Address, Contact, Territory | plain master | E-SETUP-075 to E-SETUP-079 |
| Sales Person | Sales staff hierarchy | parent, employee, commission rate, targets, enabled | Employee, Customer, sales documents | tree; can be disabled | E-SETUP-080 to E-SETUP-082 |
| Supplier Group | Supplier hierarchy | parent, accounts, payment terms | Supplier, Account | tree | E-SETUP-083 to E-SETUP-085 |
| Target Detail | Sales target row | item group, fiscal year, quantity, amount, distribution | child of Sales Person, Sales Partner, Territory | child table | E-SETUP-086 to E-SETUP-087 |
| Terms and Conditions | Reusable terms template | title, text, applicable sides, disabled | quotations, orders, invoices and others | disabled flag | E-SETUP-088 to E-SETUP-090 |
| Territory | Sales region hierarchy | parent, group flag, manager, targets | Customer, Sales Person | tree | E-SETUP-091 to E-SETUP-093 |
| Transaction Deletion Record | Request to delete a company's transactions | company, types to delete, excluded types, task flags, status | Company, many document types | submittable; Queued, Running, Completed, Failed, Cancelled | E-SETUP-094 to E-SETUP-097 |
| Transaction Deletion Record Item | Excluded type or summary row | document type | child of the deletion record | child table | E-SETUP-098 to E-SETUP-099 |
| Transaction Deletion Record To Delete | Type selected for deletion | type, company field, child types, count | child of the deletion record | child table | E-SETUP-100 to E-SETUP-101 |
| UOM | Unit of measure | name, enabled, category, whole-number flag | Item, UOM Conversion Factor | enabled flag | E-SETUP-102 to E-SETUP-104 |
| UOM Conversion Factor | Factor between two units | category, from, to, value | UOM | plain master | E-SETUP-105 to E-SETUP-107 |
| Vehicle | Company vehicle | licence plate, insurance, odometer and technical data | Delivery Trip, Employee | plain master | E-SETUP-108 to E-SETUP-111 |
| Website Item Group | Row linking an item group to web display | item group | child table | child table | E-SETUP-112 to E-SETUP-113 |

Naming, role permissions and field definitions are recorded per document type in the rules listed in the last column. Permission rules state that a role not listed is refused.

## Lifecycle and states

- Most records here are plain masters with no submit step.
- Employee status is Active, Inactive, Suspended or Left (E-SETUP-323). Only Active keeps the linked user enabled (E-SETUP-339). Left needs a relieving date and no active direct reports (E-SETUP-332).
- Transaction Deletion Record is the one submittable type. Submitting moves it to Queued and then Running; it ends Completed or Failed, and cancelling or discarding gives Cancelled (E-SETUP-423, E-SETUP-432, E-SETUP-444, E-SETUP-449). A Failed record can be retried (E-SETUP-446). Each save of a draft clears status, summary and task flags (E-SETUP-431).
- Hierarchies (Company, Customer Group, Supplier Group, Item Group, Territory, Sales Person, Department, Employee) are stored as trees with `lft` and `rgt` boundaries. An empty parent defaults to the root (E-SETUP-496, E-SETUP-261, E-SETUP-269, E-SETUP-377). Several of them refuse a second root (E-SETUP-265, E-SETUP-380, E-SETUP-397, E-SETUP-403, E-SETUP-419).
- Records that lock once used: company currency (E-SETUP-219), valuation method (E-SETUP-210), item-wise inventory accounting (E-SETUP-211), perpetual inventory when turned off (E-SETUP-227), party type account type (E-SETUP-383), department company (E-SETUP-269).

## Main flows

### Creating a company

1. The form proposes the abbreviation and, for a subsidiary, forces the parent's chart (E-SETUP-144, E-SETUP-146).
2. Validation runs in the fixed order of E-SETUP-209: abbreviation (E-SETUP-213), currency (E-SETUP-219), default accounts (E-SETUP-215 to E-SETUP-218), chart source (E-SETUP-226), perpetual inventory and provisional account (E-SETUP-227, E-SETUP-228), country and parent change (E-SETUP-230), chart from parent (E-SETUP-231), parent is a group (E-SETUP-232), then reporting currency, inventory account switch, warehouses (E-SETUP-212), valuation method and pending reposts (E-SETUP-233).
3. After saving, the tree position and account currencies are updated (E-SETUP-220), then the chart of accounts, default warehouses and cost centres are created (E-SETUP-221, E-SETUP-223, E-SETUP-224, E-SETUP-237).
4. Follow-up steps install country fixtures and tax templates, departments, default accounts, the cash mode of payment and the currency (E-SETUP-222, E-SETUP-225, E-SETUP-234 to E-SETUP-236, E-SETUP-245).

### Renaming and deleting a company

Renaming updates the stored name and user defaults (E-SETUP-238). Deletion is blocked for the demo company, a company with children, BOMs or employees, or while a deletion request runs (E-SETUP-240, E-SETUP-464). Otherwise ledger-free master data, settings and templates are removed (E-SETUP-241 to E-SETUP-243).

### Deleting a company's transactions

1. A System Manager asks from the company form, confirming with password and company name (E-SETUP-149), which calls E-SETUP-257.
2. The list of types is generated, edited, exported or imported (E-SETUP-436 to E-SETUP-442). Types are validated (E-SETUP-425 to E-SETUP-427) and protected and excluded types kept out (E-SETUP-421, E-SETUP-463).
3. Submission locks each listed type and starts the task chain (E-SETUP-430, E-SETUP-432, E-SETUP-433). Saves of a locked type are refused (E-SETUP-434).
4. The chain is: lead addresses and contacts (E-SETUP-450, E-SETUP-451), company sales history (E-SETUP-452), notifications (E-SETUP-447), summary (E-SETUP-453), batch deletion of 5000 documents at a time (E-SETUP-454 to E-SETUP-462), bin rebuild (E-SETUP-448) and completion (E-SETUP-449).
5. Each task runs only while the record is Running (E-SETUP-443 to E-SETUP-445).

### Approval check on submit

1. The check ends at once if no Authorization Rule exists (E-SETUP-192).
2. It computes discounts in company currency (E-SETUP-193, E-SETUP-196).
3. It evaluates user rules, then role rules, then general rules (E-SETUP-194, E-SETUP-195), picks the thresholds reached (E-SETUP-197) and lets only a listed approver pass (E-SETUP-198).

### Employee and user

An employee may create a user after insert or on request (E-SETUP-335, E-SETUP-348). Saving synchronises roles, names, enabled state and user permissions (E-SETUP-336 to E-SETUP-340). Unlinking removes roles and the permission (E-SETUP-324, E-SETUP-343).

### Exchange rate lookup

1. Check the request; identical currencies give 1 (E-SETUP-489).
2. Use a stored direct rate, else the reciprocal of a stored opposite rate, within the staleness limit unless stale rates are allowed (E-SETUP-488, E-SETUP-490).
3. Otherwise use a pegged rate, a cached value or the external provider (E-SETUP-491 to E-SETUP-493).

### Email digest

The daily job loads each enabled digest and sends it on its send date, one savepoint per digest and per recipient (E-SETUP-317, E-SETUP-280). Each recipient's copy is rendered with that user's rights and only if they can see all the company records the cards need (E-SETUP-281, E-SETUP-282).

### Installation

The post-installation sequence seeds roles, settings, custom fields, success actions, delivery terms, role profiles, defaults, pegged currencies and print formats (E-SETUP-470 to E-SETUP-483). Installing or removing certain other apps has its own reactions (E-SETUP-484).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Average discount for approval | 100 minus net total times 100 over list total; no rounding | E-SETUP-193 |
| Item-wise discount | larger of the row percentage and the list-to-rate reduction, rounded to field precision | E-SETUP-196 |
| Holiday total | half day counts 0.5, any other row 1, weekly offs included | E-SETUP-365 |
| Weekly off and public holiday rows | dates generated inside the list period, skipping listed dates | E-SETUP-368, E-SETUP-370 |
| Company sales figures | current month total, monthly history, annual activity | E-SETUP-246 to E-SETUP-254 |
| Digest periods and send date | previous day, week or month, with a comparison period | E-SETUP-312 to E-SETUP-314, E-SETUP-319 |
| Digest account amounts and counts | balance differences across the fiscal year boundary | E-SETUP-295 to E-SETUP-304 |
| Digest order, invoice and quotation cards | company-currency totals and unbilled or unfulfilled shares | E-SETUP-305 to E-SETUP-311 |
| Change indicator | difference over previous value times 100, truncated | E-SETUP-292, E-SETUP-293, E-SETUP-315 |
| Pegged currency rates | quotient of ratios, or a one-sided ratio | E-SETUP-485 to E-SETUP-487, E-SETUP-492 |
| Batch quantity after deletion | sum of remaining ledger and bundle quantities | E-SETUP-459, E-SETUP-460 |

## Ledger postings

None. No rule in this package creates ledger entries. It only deletes them (transaction deletion, E-SETUP-455; company deletion keeps records when ledger entries exist, E-SETUP-241).

## Validations by document

| Document | What is checked | Rules |
|---|---|---|
| Authorization Rule | approver present and not the restricted party; discount rule limits; subject by basis; duplicates | E-SETUP-200 to E-SETUP-204 |
| Brand, Item Group | one default row per company with matching links; no repeated tax template per category | E-SETUP-205, E-SETUP-378, E-SETUP-379 |
| Company | see the creation flow; also commencement date on the form | E-SETUP-147, E-SETUP-209 to E-SETUP-233 |
| Currency Exchange | positive rate, different currencies, buying or selling ticked | E-SETUP-260 |
| Customer Group | name not a customer, party accounts, credit limits, price list, currencies, rename | E-SETUP-261 to E-SETUP-265 |
| Department | company fixed, parent a group of the same company | E-SETUP-269 |
| Driver | licence dates; user and address follow employee and transporter | E-SETUP-274 to E-SETUP-276 |
| Email Digest | recipients are enabled system users | E-SETUP-278 |
| Employee | name, status, department, dates, emails, user link, admin protection, reporting | E-SETUP-321 to E-SETUP-334 |
| Employee Group | no repeated employee | E-SETUP-357 |
| Global Defaults | search index capability | E-SETUP-358 |
| Holiday List | date range and duplicate dates | E-SETUP-363, E-SETUP-364, E-SETUP-366, E-SETUP-367 |
| Party Type | account type locked | E-SETUP-383 |
| Sales Partner | route, targets, website address | E-SETUP-386 to E-SETUP-388 |
| Sales Person | targets, disabling with open business, one per employee | E-SETUP-392 to E-SETUP-394, E-SETUP-405 |
| Supplier Group | accounts, currencies, tree deletion | E-SETUP-401 to E-SETUP-403 |
| Terms and Conditions | template syntax, allowed globals, applicable side | E-SETUP-406, E-SETUP-409, E-SETUP-412 |
| Territory | targets and root | E-SETUP-405, E-SETUP-418, E-SETUP-419 |
| Transaction Deletion Record | permission, types, company field, concurrency, import file | E-SETUP-424 to E-SETUP-430, E-SETUP-440, E-SETUP-441 |
| UOM and UOM Conversion Factor | disabled units, merge, factor value and uniqueness | E-SETUP-465 to E-SETUP-467 |
| Vehicle | insurance and carbon check dates | E-SETUP-468 |

Form-only restrictions on lookups and roots are in E-SETUP-140 to E-SETUP-183. An implementer should decide which of them to enforce on the server.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `enable_perpetual_inventory` | stock accounts required and filled; cannot be turned off once stock exists | E-SETUP-152, E-SETUP-227, E-SETUP-234 |
| Company `enable_item_wise_inventory_account` | locked by stock history | E-SETUP-211 |
| Company `valuation_method` | locked when stock of items without their own method exists | E-SETUP-210 |
| Company `enable_provisional_accounting_for_non_stock_items` | needs a provisional account; shows the field on Purchase Receipt | E-SETUP-228, E-SETUP-229, E-SETUP-243 |
| Company `accounts_frozen_till_date` | cannot change while reposting is pending up to that date | E-SETUP-233 |
| Selling Settings `sales_update_frequency` | when the month total is refreshed | E-SETUP-246, E-SETUP-249, E-SETUP-250 |
| Currency exchange stale limit and service switches | which stored or fetched rate is used | E-SETUP-488, E-SETUP-490, E-SETUP-491 |
| Global Defaults `disable_rounded_total`, `disable_in_words` | hide fields on transactions | E-SETUP-361, E-SETUP-362 |
| Global Defaults `default_company`, `default_currency`, `country`, `hide_currency_symbol` | become system defaults | E-SETUP-184, E-SETUP-359, E-SETUP-360 |
| Global Defaults `enable_item_search_index` | needs a capable database library | E-SETUP-358 |
| Global Defaults `use_posting_datetime_for_naming_documents` | naming uses posting time | E-SETUP-053 |
| Employee `create_user_permission`, `create_user_automatically` | user permissions and automatic login | E-SETUP-334, E-SETUP-335, E-SETUP-337 |
| Email Digest content switches | which blocks and cards are sent | E-SETUP-034 to E-SETUP-036, E-SETUP-284 |
| Selling and Accounts settings section toggles | visibility of optional sections | E-SETUP-483 |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Company monthly sales and annual history | daily maintenance | E-SETUP-247 to E-SETUP-250 |
| Email digests | daily maintenance | E-SETUP-314, E-SETUP-317 |
| Transaction deletion tasks | long queue after commit, or immediately in single-transaction mode | E-SETUP-443, E-SETUP-456 |

Permission rules for the Customer role on Territory are also adjusted after each migration (E-SETUP-420).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `company.company.Company.check_if_transactions_exist` | Whether a company already has transactions | E-SETUP-208 |
| `company.company.Company.create_default_tax_template` | Manual creation of default tax templates | E-SETUP-214 |
| `company.company.get_children` | Company tree listing | E-SETUP-251 |
| `company.company.add_node` | Adding a company from the tree view | E-SETUP-252 |
| `company.company.get_default_company_address` | Default address of a company | E-SETUP-255 |
| `company.company.get_billing_shipping_address` | Billing and shipping addresses for buying documents | E-SETUP-256 |
| `company.company.create_transaction_deletion_request` | Requesting deletion of all transactions of a company | E-SETUP-257 |
| `department.department.get_children` | Department tree listing | E-SETUP-272 |
| `department.department.add_node` | Adding a department from the tree view | E-SETUP-273 |
| `email_digest.email_digest.EmailDigest.send` | Manual sending of a digest | E-SETUP-279 |
| `email_digest.email_digest.get_digest_msg` | Preview of a digest | E-SETUP-318 |
| `employee.employee.deactivate_sales_person` | Disable the sales person of a relieved employee | E-SETUP-347 |
| `employee.employee.create_user` | Creating a user from an employee | E-SETUP-348 |
| `employee.employee.get_children` | Employee tree listing | E-SETUP-351 |
| `employee.employee.get_contact_details` | Contact details of an employee | E-SETUP-355 |
| `global_defaults.global_defaults.GlobalDefaults.get_defaults` | Reading the effective defaults | E-SETUP-360 |
| `holiday_list.holiday_list.HolidayList.get_weekly_off_dates` | Adding weekly off days | E-SETUP-368 |
| `holiday_list.holiday_list.HolidayList.get_supported_countries` | Countries offered for public holidays | E-SETUP-369 |
| `holiday_list.holiday_list.HolidayList.get_local_holidays` | Importing public holidays | E-SETUP-370 |
| `holiday_list.holiday_list.HolidayList.clear_table` | Clearing a holiday list | E-SETUP-371 |
| `holiday_list.holiday_list.get_events` | Holiday calendar events | E-SETUP-372 |
| `party_type.party_type.get_party_type` | Party type search filtered by account | E-SETUP-384 |
| `sales_partner.sales_partner.get_commission_rate` | Commission rate of a sales partner | E-SETUP-391 |
| `sales_person.sales_person.get_commission_rate` | Commission rate of a sales person | E-SETUP-398 |
| `terms_and_conditions.terms_and_conditions.get_terms_and_conditions` | Rendering terms for a transaction | E-SETUP-407 |
| `transaction_deletion_record.transaction_deletion_record.get_protected_doctypes` | Protected types cannot be deleted | E-SETUP-421 |
| `transaction_deletion_record.transaction_deletion_record.get_company_link_fields` | Company link fields of a type | E-SETUP-422 |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.generate_to_delete_list` | Generating the list to delete: candidate types | E-SETUP-436 |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.populate_doctype_details` | Details of a type added by hand | E-SETUP-438 |
| `transaction_deletion_record.transaction_deletion_record.export_to_delete_template` | Exporting the list to delete | E-SETUP-439 |
| `transaction_deletion_record.transaction_deletion_record.process_import_template` | Uploaded import file checks | E-SETUP-440 |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.start_deletion_tasks` | Retrying a failed deletion | E-SETUP-446 |
| `transaction_deletion_record.transaction_deletion_record.get_doctypes_to_be_ignored` | Standard exclusions from deletion | E-SETUP-463 |
| `transaction_deletion_record.transaction_deletion_record.is_deletion_doc_running` | Company deletion guard while a deletion runs | E-SETUP-464 |
| `utils.get_exchange_rate` | Exchange rate request checks | E-SETUP-489 |

## India-specific behaviour

No rule in this package is marked India-specific. Two points matter to an Indian deployment: the field default of Global Defaults `default_currency` is INR (E-SETUP-052), and company setup runs the regional module named after the company's country (E-SETUP-245, E-SETUP-214), whose content belongs to other packages.

## Reports and views

The package has no report definitions. These read-only views compute figures:

- Email digest cards answer how the company stands for the previous day, week or month (E-SETUP-284 to E-SETUP-316, preview E-SETUP-318).
- Company dashboard and timeline show sales against target and yearly activity (E-SETUP-253, E-SETUP-254, E-SETUP-258).
- Trees list Company, Department and Employee (E-SETUP-251, E-SETUP-272, E-SETUP-351).
- Sales Person totals and timeline (E-SETUP-396, E-SETUP-399, E-SETUP-400).
- Holiday calendar (E-SETUP-372) and the public partner list and page (E-SETUP-389, E-SETUP-390).

Other shared lookups that other packages call: brand and item group defaults (E-SETUP-206, E-SETUP-382), tree ancestors and descendants (E-SETUP-266, E-SETUP-381, E-SETUP-404), holiday checks (E-SETUP-345, E-SETUP-346, E-SETUP-373, E-SETUP-374), employee contacts (E-SETUP-344, E-SETUP-349, E-SETUP-350, E-SETUP-356), company addresses (E-SETUP-207, E-SETUP-255, E-SETUP-256) and terms defaults and rendering (E-SETUP-407, E-SETUP-413 to E-SETUP-417).

## Porting notes

- Terms templates are user-authored code run on the server. Reproduce the sandbox limits and the double permission check (E-SETUP-407 to E-SETUP-411).
- Company setup is a chain of side effects after save; decide on transaction boundaries (E-SETUP-220 to E-SETUP-222). Department creation skips tree maintenance and rebuilds afterwards (E-SETUP-225).
- Company deletion and transaction deletion remove rows directly, without document hooks or link checks (E-SETUP-241, E-SETUP-455).
- Deletion locks are cache entries with a four hour life, so a long run can outlive them (E-SETUP-185, E-SETUP-433).
- Authorisation rule uniqueness is a read before write with no database constraint (E-SETUP-203).
- The digest card cache appears never to hit (E-SETUP-294), and the billed and delivered percentages are unreachable (E-SETUP-293, E-SETUP-310).
- Field visibility switches are stored as framework field property overrides (E-SETUP-229, E-SETUP-361, E-SETUP-362).
- The advance account fields of Company depend on a field that does not exist, so their mandatory condition never holds (E-SETUP-122).
- The test support helpers are not business behaviour to port (E-SETUP-494).

## Open questions

- E-SETUP-198: Whether accepting approvers of rules with thresholds above the document value from a different company scope is intended cannot be told from the code.
- E-SETUP-199: No caller was found in the sources; whether another application uses this method is unknown.
- E-SETUP-213: Whether the uniqueness comparison ignores letter case depends on the database collation.
- E-SETUP-235: With several matching income accounts the one chosen depends on the default list ordering.
- E-SETUP-270: For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup.
- E-SETUP-294: Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping.
- E-SETUP-318: Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested.
- E-SETUP-487: The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency.
- Whether form-only checks have server counterparts elsewhere was not established for all of them (E-SETUP-140 to E-SETUP-183).
- Changing an employee's linked user does not remove the previous user's permissions in the rules read (E-SETUP-324, E-SETUP-337).
