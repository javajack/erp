---
title: "Company, masters, authorisation and setup"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,175 lines of logic in 92 files). **496 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below refer to `research/kb/rules/E-SETUP.jsonl`.

## Purpose and scope

This package holds the master data and site setup that every transaction depends on. It covers the company and its defaults, currency exchange rates, party and item hierarchies, employees and holidays, sales organisation, terms templates, approval rules, the email digest, bulk deletion of a company's transactions, and the steps run at installation. It posts nothing to any ledger.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Definition rules |
|---|---|---|---|---|---|
| Company | A legal entity, optionally in a group tree | abbreviation, currency, country, chart of accounts source, default accounts, warehouses, cost centres, inventory settings | parent Company; owns Account, Cost Center, Warehouse, Department | tree; currency, valuation method and inventory switches lock with history | [E-SETUP-114](/kb/rules/e-setup-1/#e-setup-114) to [E-SETUP-127](/kb/rules/e-setup-2/#e-setup-127) |
| Currency Exchange | Rate between two currencies on a date | date, currencies, rate (9 decimals), buying and selling flags | Currency | key fields fixed after first save | [E-SETUP-012](/kb/rules/e-setup-1/#e-setup-012) to [E-SETUP-014](/kb/rules/e-setup-1/#e-setup-014) |
| Authorization Rule | Approval needed above a threshold | transaction, basis, threshold, restricted and approving user or role, company | User, Role, Customer, Item, Item Group, Employee, Designation | not submittable | [E-SETUP-002](/kb/rules/e-setup-1/#e-setup-002) to [E-SETUP-005](/kb/rules/e-setup-1/#e-setup-005) |
| Authorization Control | Host for the approval check logic | none | none | single | [E-SETUP-001](/kb/rules/e-setup-1/#e-setup-001) |
| Branch | Location label | name | used by Employee | plain master | [E-SETUP-006](/kb/rules/e-setup-1/#e-setup-006) to [E-SETUP-008](/kb/rules/e-setup-1/#e-setup-008) |
| Brand | Item grouping with per-company defaults | name, description, default rows | Item, Item Default | plain master | [E-SETUP-009](/kb/rules/e-setup-1/#e-setup-009) to [E-SETUP-011](/kb/rules/e-setup-1/#e-setup-011) |
| Customer Group | Customer hierarchy | parent, group flag, price list, payment terms, accounts, credit limits | Customer, Price List, Account | tree | [E-SETUP-015](/kb/rules/e-setup-1/#e-setup-015) to [E-SETUP-018](/kb/rules/e-setup-1/#e-setup-018) |
| Department | Organisation hierarchy per company | name, parent, company, disabled | Company, Employee | tree | [E-SETUP-019](/kb/rules/e-setup-1/#e-setup-019) to [E-SETUP-021](/kb/rules/e-setup-1/#e-setup-021) |
| Designation | Job title | name, description | Employee | plain master | [E-SETUP-022](/kb/rules/e-setup-1/#e-setup-022) to [E-SETUP-024](/kb/rules/e-setup-1/#e-setup-024) |
| Driver | Person who drives delivery vehicles | status, licence data, transporter or employee, address | Employee, Supplier, User | status Active, Suspended, Left | [E-SETUP-025](/kb/rules/e-setup-1/#e-setup-025) to [E-SETUP-028](/kb/rules/e-setup-1/#e-setup-028) |
| Driving License Category | Licence class row | class, dates | child of Driver | child table | [E-SETUP-029](/kb/rules/e-setup-1/#e-setup-029) to [E-SETUP-030](/kb/rules/e-setup-1/#e-setup-030) |
| Email Digest | Scheduled summary mail for a company | frequency, content switches, recipients | Company, User | enabled flag | [E-SETUP-031](/kb/rules/e-setup-1/#e-setup-031) to [E-SETUP-036](/kb/rules/e-setup-1/#e-setup-036) |
| Email Digest Recipient | Recipient row | user | child of Email Digest | child table | [E-SETUP-037](/kb/rules/e-setup-1/#e-setup-037) to [E-SETUP-038](/kb/rules/e-setup-1/#e-setup-038) |
| Employee | Person employed by a company | names, status, company, department, reporting manager, user, dates, holiday list | User, Company, Department, Sales Person | tree by reports_to; status Active, Inactive, Suspended, Left | [E-SETUP-128](/kb/rules/e-setup-2/#e-setup-128) to [E-SETUP-139](/kb/rules/e-setup-2/#e-setup-139) |
| Employee Education | Education row | school, qualification, level, year | child of Employee | child table | [E-SETUP-039](/kb/rules/e-setup-1/#e-setup-039) to [E-SETUP-040](/kb/rules/e-setup-1/#e-setup-040) |
| Employee External Work History | Prior employment row | employer, designation, salary | child of Employee | child table | [E-SETUP-041](/kb/rules/e-setup-1/#e-setup-041) to [E-SETUP-042](/kb/rules/e-setup-1/#e-setup-042) |
| Employee Internal Work History | Posting row within the company | branch, department, designation, dates | child of Employee | child table | [E-SETUP-048](/kb/rules/e-setup-1/#e-setup-048) to [E-SETUP-049](/kb/rules/e-setup-1/#e-setup-049) |
| Employee Group | Named list of employees | name, members | Employee | plain master | [E-SETUP-043](/kb/rules/e-setup-1/#e-setup-043) to [E-SETUP-045](/kb/rules/e-setup-1/#e-setup-045) |
| Employee Group Table | Member row | employee, name, user | child of Employee Group | child table | [E-SETUP-046](/kb/rules/e-setup-1/#e-setup-046) to [E-SETUP-047](/kb/rules/e-setup-1/#e-setup-047) |
| Global Defaults | Site-wide defaults | default company and currency, country, display switches | Company, Currency, UOM | single | [E-SETUP-050](/kb/rules/e-setup-1/#e-setup-050) to [E-SETUP-053](/kb/rules/e-setup-1/#e-setup-053) |
| Holiday List | Holidays and weekly offs for a period | from and to date, rows, total, country | Company, Employee, Workstation, Service Level Agreement | plain master | [E-SETUP-056](/kb/rules/e-setup-1/#e-setup-056) to [E-SETUP-059](/kb/rules/e-setup-1/#e-setup-059) |
| Holiday | One holiday row | date, description, weekly off, half day | child of Holiday List | child table | [E-SETUP-054](/kb/rules/e-setup-1/#e-setup-054) to [E-SETUP-055](/kb/rules/e-setup-1/#e-setup-055) |
| Incoterm | Standard delivery term | code, title | transactions | plain master, seeded | [E-SETUP-060](/kb/rules/e-setup-1/#e-setup-060) to [E-SETUP-062](/kb/rules/e-setup-1/#e-setup-062) |
| Item Group | Item hierarchy with defaults and taxes | parent, group flag, per-company defaults, tax rows | Item, Item Default, Item Tax | tree | [E-SETUP-063](/kb/rules/e-setup-1/#e-setup-063) to [E-SETUP-066](/kb/rules/e-setup-1/#e-setup-066) |
| Party Type | Kinds of party that may appear in the ledger | party type, account type | GL Entry, Account | account type locked once used | [E-SETUP-067](/kb/rules/e-setup-1/#e-setup-067) to [E-SETUP-069](/kb/rules/e-setup-1/#e-setup-069) |
| Quotation Lost Reason | Reason a quotation was lost | reason | Quotation | plain master | [E-SETUP-070](/kb/rules/e-setup-1/#e-setup-070) to [E-SETUP-072](/kb/rules/e-setup-1/#e-setup-072) |
| Quotation Lost Reason Detail | Row linking a lost reason | reason | child table | child table | [E-SETUP-073](/kb/rules/e-setup-1/#e-setup-073) to [E-SETUP-074](/kb/rules/e-setup-1/#e-setup-074) |
| Sales Partner | Reseller or agent with commission and public page | commission rate, targets, route, website | Address, Contact, Territory | plain master | [E-SETUP-075](/kb/rules/e-setup-1/#e-setup-075) to [E-SETUP-079](/kb/rules/e-setup-1/#e-setup-079) |
| Sales Person | Sales staff hierarchy | parent, employee, commission rate, targets, enabled | Employee, Customer, sales documents | tree; can be disabled | [E-SETUP-080](/kb/rules/e-setup-1/#e-setup-080) to [E-SETUP-082](/kb/rules/e-setup-1/#e-setup-082) |
| Supplier Group | Supplier hierarchy | parent, accounts, payment terms | Supplier, Account | tree | [E-SETUP-083](/kb/rules/e-setup-1/#e-setup-083) to [E-SETUP-085](/kb/rules/e-setup-1/#e-setup-085) |
| Target Detail | Sales target row | item group, fiscal year, quantity, amount, distribution | child of Sales Person, Sales Partner, Territory | child table | [E-SETUP-086](/kb/rules/e-setup-1/#e-setup-086) to [E-SETUP-087](/kb/rules/e-setup-1/#e-setup-087) |
| Terms and Conditions | Reusable terms template | title, text, applicable sides, disabled | quotations, orders, invoices and others | disabled flag | [E-SETUP-088](/kb/rules/e-setup-1/#e-setup-088) to [E-SETUP-090](/kb/rules/e-setup-1/#e-setup-090) |
| Territory | Sales region hierarchy | parent, group flag, manager, targets | Customer, Sales Person | tree | [E-SETUP-091](/kb/rules/e-setup-1/#e-setup-091) to [E-SETUP-093](/kb/rules/e-setup-1/#e-setup-093) |
| Transaction Deletion Record | Request to delete a company's transactions | company, types to delete, excluded types, task flags, status | Company, many document types | submittable; Queued, Running, Completed, Failed, Cancelled | [E-SETUP-094](/kb/rules/e-setup-1/#e-setup-094) to [E-SETUP-097](/kb/rules/e-setup-1/#e-setup-097) |
| Transaction Deletion Record Item | Excluded type or summary row | document type | child of the deletion record | child table | [E-SETUP-098](/kb/rules/e-setup-1/#e-setup-098) to [E-SETUP-099](/kb/rules/e-setup-1/#e-setup-099) |
| Transaction Deletion Record To Delete | Type selected for deletion | type, company field, child types, count | child of the deletion record | child table | [E-SETUP-100](/kb/rules/e-setup-1/#e-setup-100) to [E-SETUP-101](/kb/rules/e-setup-1/#e-setup-101) |
| UOM | Unit of measure | name, enabled, category, whole-number flag | Item, UOM Conversion Factor | enabled flag | [E-SETUP-102](/kb/rules/e-setup-1/#e-setup-102) to [E-SETUP-104](/kb/rules/e-setup-1/#e-setup-104) |
| UOM Conversion Factor | Factor between two units | category, from, to, value | UOM | plain master | [E-SETUP-105](/kb/rules/e-setup-1/#e-setup-105) to [E-SETUP-107](/kb/rules/e-setup-1/#e-setup-107) |
| Vehicle | Company vehicle | licence plate, insurance, odometer and technical data | Delivery Trip, Employee | plain master | [E-SETUP-108](/kb/rules/e-setup-1/#e-setup-108) to [E-SETUP-111](/kb/rules/e-setup-1/#e-setup-111) |
| Website Item Group | Row linking an item group to web display | item group | child table | child table | [E-SETUP-112](/kb/rules/e-setup-1/#e-setup-112) to [E-SETUP-113](/kb/rules/e-setup-1/#e-setup-113) |

Naming, role permissions and field definitions are recorded per document type in the rules listed in the last column. Permission rules state that a role not listed is refused.

## Lifecycle and states

- Most records here are plain masters with no submit step.
- Employee status is Active, Inactive, Suspended or Left ([E-SETUP-323](/kb/rules/e-setup-3/#e-setup-323)). Only Active keeps the linked user enabled ([E-SETUP-339](/kb/rules/e-setup-3/#e-setup-339)). Left needs a relieving date and no active direct reports ([E-SETUP-332](/kb/rules/e-setup-3/#e-setup-332)).
- Transaction Deletion Record is the one submittable type. Submitting moves it to Queued and then Running; it ends Completed or Failed, and cancelling or discarding gives Cancelled ([E-SETUP-423](/kb/rules/e-setup-4/#e-setup-423), [E-SETUP-432](/kb/rules/e-setup-4/#e-setup-432), [E-SETUP-444](/kb/rules/e-setup-4/#e-setup-444), [E-SETUP-449](/kb/rules/e-setup-4/#e-setup-449)). A Failed record can be retried ([E-SETUP-446](/kb/rules/e-setup-4/#e-setup-446)). Each save of a draft clears status, summary and task flags ([E-SETUP-431](/kb/rules/e-setup-4/#e-setup-431)).
- Hierarchies (Company, Customer Group, Supplier Group, Item Group, Territory, Sales Person, Department, Employee) are stored as trees with `lft` and `rgt` boundaries. An empty parent defaults to the root ([E-SETUP-496](/kb/rules/e-setup-5/#e-setup-496), [E-SETUP-261](/kb/rules/e-setup-3/#e-setup-261), [E-SETUP-269](/kb/rules/e-setup-3/#e-setup-269), [E-SETUP-377](/kb/rules/e-setup-4/#e-setup-377)). Several of them refuse a second root ([E-SETUP-265](/kb/rules/e-setup-3/#e-setup-265), [E-SETUP-380](/kb/rules/e-setup-4/#e-setup-380), [E-SETUP-397](/kb/rules/e-setup-4/#e-setup-397), [E-SETUP-403](/kb/rules/e-setup-4/#e-setup-403), [E-SETUP-419](/kb/rules/e-setup-4/#e-setup-419)).
- Records that lock once used: company currency ([E-SETUP-219](/kb/rules/e-setup-2/#e-setup-219)), valuation method ([E-SETUP-210](/kb/rules/e-setup-2/#e-setup-210)), item-wise inventory accounting ([E-SETUP-211](/kb/rules/e-setup-2/#e-setup-211)), perpetual inventory when turned off ([E-SETUP-227](/kb/rules/e-setup-2/#e-setup-227)), party type account type ([E-SETUP-383](/kb/rules/e-setup-4/#e-setup-383)), department company ([E-SETUP-269](/kb/rules/e-setup-3/#e-setup-269)).

## Main flows

### Creating a company

1. The form proposes the abbreviation and, for a subsidiary, forces the parent's chart ([E-SETUP-144](/kb/rules/e-setup-2/#e-setup-144), [E-SETUP-146](/kb/rules/e-setup-2/#e-setup-146)).
2. Validation runs in the fixed order of [E-SETUP-209](/kb/rules/e-setup-2/#e-setup-209): abbreviation ([E-SETUP-213](/kb/rules/e-setup-2/#e-setup-213)), currency ([E-SETUP-219](/kb/rules/e-setup-2/#e-setup-219)), default accounts ([E-SETUP-215](/kb/rules/e-setup-2/#e-setup-215) to [E-SETUP-218](/kb/rules/e-setup-2/#e-setup-218)), chart source ([E-SETUP-226](/kb/rules/e-setup-2/#e-setup-226)), perpetual inventory and provisional account ([E-SETUP-227](/kb/rules/e-setup-2/#e-setup-227), [E-SETUP-228](/kb/rules/e-setup-2/#e-setup-228)), country and parent change ([E-SETUP-230](/kb/rules/e-setup-2/#e-setup-230)), chart from parent ([E-SETUP-231](/kb/rules/e-setup-2/#e-setup-231)), parent is a group ([E-SETUP-232](/kb/rules/e-setup-2/#e-setup-232)), then reporting currency, inventory account switch, warehouses ([E-SETUP-212](/kb/rules/e-setup-2/#e-setup-212)), valuation method and pending reposts ([E-SETUP-233](/kb/rules/e-setup-2/#e-setup-233)).
3. After saving, the tree position and account currencies are updated ([E-SETUP-220](/kb/rules/e-setup-2/#e-setup-220)), then the chart of accounts, default warehouses and cost centres are created ([E-SETUP-221](/kb/rules/e-setup-2/#e-setup-221), [E-SETUP-223](/kb/rules/e-setup-2/#e-setup-223), [E-SETUP-224](/kb/rules/e-setup-2/#e-setup-224), [E-SETUP-237](/kb/rules/e-setup-2/#e-setup-237)).
4. Follow-up steps install country fixtures and tax templates, departments, default accounts, the cash mode of payment and the currency ([E-SETUP-222](/kb/rules/e-setup-2/#e-setup-222), [E-SETUP-225](/kb/rules/e-setup-2/#e-setup-225), [E-SETUP-234](/kb/rules/e-setup-2/#e-setup-234) to [E-SETUP-236](/kb/rules/e-setup-2/#e-setup-236), [E-SETUP-245](/kb/rules/e-setup-3/#e-setup-245)).

### Renaming and deleting a company

Renaming updates the stored name and user defaults ([E-SETUP-238](/kb/rules/e-setup-2/#e-setup-238)). Deletion is blocked for the demo company, a company with children, BOMs or employees, or while a deletion request runs ([E-SETUP-240](/kb/rules/e-setup-2/#e-setup-240), [E-SETUP-464](/kb/rules/e-setup-4/#e-setup-464)). Otherwise ledger-free master data, settings and templates are removed ([E-SETUP-241](/kb/rules/e-setup-3/#e-setup-241) to [E-SETUP-243](/kb/rules/e-setup-3/#e-setup-243)).

### Deleting a company's transactions

1. A System Manager asks from the company form, confirming with password and company name ([E-SETUP-149](/kb/rules/e-setup-2/#e-setup-149)), which calls [E-SETUP-257](/kb/rules/e-setup-3/#e-setup-257).
2. The list of types is generated, edited, exported or imported ([E-SETUP-436](/kb/rules/e-setup-4/#e-setup-436) to [E-SETUP-442](/kb/rules/e-setup-4/#e-setup-442)). Types are validated ([E-SETUP-425](/kb/rules/e-setup-4/#e-setup-425) to [E-SETUP-427](/kb/rules/e-setup-4/#e-setup-427)) and protected and excluded types kept out ([E-SETUP-421](/kb/rules/e-setup-4/#e-setup-421), [E-SETUP-463](/kb/rules/e-setup-4/#e-setup-463)).
3. Submission locks each listed type and starts the task chain ([E-SETUP-430](/kb/rules/e-setup-4/#e-setup-430), [E-SETUP-432](/kb/rules/e-setup-4/#e-setup-432), [E-SETUP-433](/kb/rules/e-setup-4/#e-setup-433)). Saves of a locked type are refused ([E-SETUP-434](/kb/rules/e-setup-4/#e-setup-434)).
4. The chain is: lead addresses and contacts ([E-SETUP-450](/kb/rules/e-setup-4/#e-setup-450), [E-SETUP-451](/kb/rules/e-setup-4/#e-setup-451)), company sales history ([E-SETUP-452](/kb/rules/e-setup-4/#e-setup-452)), notifications ([E-SETUP-447](/kb/rules/e-setup-4/#e-setup-447)), summary ([E-SETUP-453](/kb/rules/e-setup-4/#e-setup-453)), batch deletion of 5000 documents at a time ([E-SETUP-454](/kb/rules/e-setup-4/#e-setup-454) to [E-SETUP-462](/kb/rules/e-setup-4/#e-setup-462)), bin rebuild ([E-SETUP-448](/kb/rules/e-setup-4/#e-setup-448)) and completion ([E-SETUP-449](/kb/rules/e-setup-4/#e-setup-449)).
5. Each task runs only while the record is Running ([E-SETUP-443](/kb/rules/e-setup-4/#e-setup-443) to [E-SETUP-445](/kb/rules/e-setup-4/#e-setup-445)).

### Approval check on submit

1. The check ends at once if no Authorization Rule exists ([E-SETUP-192](/kb/rules/e-setup-2/#e-setup-192)).
2. It computes discounts in company currency ([E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193), [E-SETUP-196](/kb/rules/e-setup-2/#e-setup-196)).
3. It evaluates user rules, then role rules, then general rules ([E-SETUP-194](/kb/rules/e-setup-2/#e-setup-194), [E-SETUP-195](/kb/rules/e-setup-2/#e-setup-195)), picks the thresholds reached ([E-SETUP-197](/kb/rules/e-setup-2/#e-setup-197)) and lets only a listed approver pass ([E-SETUP-198](/kb/rules/e-setup-2/#e-setup-198)).

### Employee and user

An employee may create a user after insert or on request ([E-SETUP-335](/kb/rules/e-setup-3/#e-setup-335), [E-SETUP-348](/kb/rules/e-setup-3/#e-setup-348)). Saving synchronises roles, names, enabled state and user permissions ([E-SETUP-336](/kb/rules/e-setup-3/#e-setup-336) to [E-SETUP-340](/kb/rules/e-setup-3/#e-setup-340)). Unlinking removes roles and the permission ([E-SETUP-324](/kb/rules/e-setup-3/#e-setup-324), [E-SETUP-343](/kb/rules/e-setup-3/#e-setup-343)).

### Exchange rate lookup

1. Check the request; identical currencies give 1 ([E-SETUP-489](/kb/rules/e-setup-5/#e-setup-489)).
2. Use a stored direct rate, else the reciprocal of a stored opposite rate, within the staleness limit unless stale rates are allowed ([E-SETUP-488](/kb/rules/e-setup-5/#e-setup-488), [E-SETUP-490](/kb/rules/e-setup-5/#e-setup-490)).
3. Otherwise use a pegged rate, a cached value or the external provider ([E-SETUP-491](/kb/rules/e-setup-5/#e-setup-491) to [E-SETUP-493](/kb/rules/e-setup-5/#e-setup-493)).

### Email digest

The daily job loads each enabled digest and sends it on its send date, one savepoint per digest and per recipient ([E-SETUP-317](/kb/rules/e-setup-3/#e-setup-317), [E-SETUP-280](/kb/rules/e-setup-3/#e-setup-280)). Each recipient's copy is rendered with that user's rights and only if they can see all the company records the cards need ([E-SETUP-281](/kb/rules/e-setup-3/#e-setup-281), [E-SETUP-282](/kb/rules/e-setup-3/#e-setup-282)).

### Installation

The post-installation sequence seeds roles, settings, custom fields, success actions, delivery terms, role profiles, defaults, pegged currencies and print formats ([E-SETUP-470](/kb/rules/e-setup-4/#e-setup-470) to [E-SETUP-483](/kb/rules/e-setup-5/#e-setup-483)). Installing or removing certain other apps has its own reactions ([E-SETUP-484](/kb/rules/e-setup-5/#e-setup-484)).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Average discount for approval | 100 minus net total times 100 over list total; no rounding | [E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193) |
| Item-wise discount | larger of the row percentage and the list-to-rate reduction, rounded to field precision | [E-SETUP-196](/kb/rules/e-setup-2/#e-setup-196) |
| Holiday total | half day counts 0.5, any other row 1, weekly offs included | [E-SETUP-365](/kb/rules/e-setup-4/#e-setup-365) |
| Weekly off and public holiday rows | dates generated inside the list period, skipping listed dates | [E-SETUP-368](/kb/rules/e-setup-4/#e-setup-368), [E-SETUP-370](/kb/rules/e-setup-4/#e-setup-370) |
| Company sales figures | current month total, monthly history, annual activity | [E-SETUP-246](/kb/rules/e-setup-3/#e-setup-246) to [E-SETUP-254](/kb/rules/e-setup-3/#e-setup-254) |
| Digest periods and send date | previous day, week or month, with a comparison period | [E-SETUP-312](/kb/rules/e-setup-3/#e-setup-312) to [E-SETUP-314](/kb/rules/e-setup-3/#e-setup-314), [E-SETUP-319](/kb/rules/e-setup-3/#e-setup-319) |
| Digest account amounts and counts | balance differences across the fiscal year boundary | [E-SETUP-295](/kb/rules/e-setup-3/#e-setup-295) to [E-SETUP-304](/kb/rules/e-setup-3/#e-setup-304) |
| Digest order, invoice and quotation cards | company-currency totals and unbilled or unfulfilled shares | [E-SETUP-305](/kb/rules/e-setup-3/#e-setup-305) to [E-SETUP-311](/kb/rules/e-setup-3/#e-setup-311) |
| Change indicator | difference over previous value times 100, truncated | [E-SETUP-292](/kb/rules/e-setup-3/#e-setup-292), [E-SETUP-293](/kb/rules/e-setup-3/#e-setup-293), [E-SETUP-315](/kb/rules/e-setup-3/#e-setup-315) |
| Pegged currency rates | quotient of ratios, or a one-sided ratio | [E-SETUP-485](/kb/rules/e-setup-5/#e-setup-485) to [E-SETUP-487](/kb/rules/e-setup-5/#e-setup-487), [E-SETUP-492](/kb/rules/e-setup-5/#e-setup-492) |
| Batch quantity after deletion | sum of remaining ledger and bundle quantities | [E-SETUP-459](/kb/rules/e-setup-4/#e-setup-459), [E-SETUP-460](/kb/rules/e-setup-4/#e-setup-460) |

## Ledger postings

None. No rule in this package creates ledger entries. It only deletes them (transaction deletion, [E-SETUP-455](/kb/rules/e-setup-4/#e-setup-455); company deletion keeps records when ledger entries exist, [E-SETUP-241](/kb/rules/e-setup-3/#e-setup-241)).

## Validations by document

| Document | What is checked | Rules |
|---|---|---|
| Authorization Rule | approver present and not the restricted party; discount rule limits; subject by basis; duplicates | [E-SETUP-200](/kb/rules/e-setup-2/#e-setup-200) to [E-SETUP-204](/kb/rules/e-setup-2/#e-setup-204) |
| Brand, Item Group | one default row per company with matching links; no repeated tax template per category | [E-SETUP-205](/kb/rules/e-setup-2/#e-setup-205), [E-SETUP-378](/kb/rules/e-setup-4/#e-setup-378), [E-SETUP-379](/kb/rules/e-setup-4/#e-setup-379) |
| Company | see the creation flow; also commencement date on the form | [E-SETUP-147](/kb/rules/e-setup-2/#e-setup-147), [E-SETUP-209](/kb/rules/e-setup-2/#e-setup-209) to [E-SETUP-233](/kb/rules/e-setup-2/#e-setup-233) |
| Currency Exchange | positive rate, different currencies, buying or selling ticked | [E-SETUP-260](/kb/rules/e-setup-3/#e-setup-260) |
| Customer Group | name not a customer, party accounts, credit limits, price list, currencies, rename | [E-SETUP-261](/kb/rules/e-setup-3/#e-setup-261) to [E-SETUP-265](/kb/rules/e-setup-3/#e-setup-265) |
| Department | company fixed, parent a group of the same company | [E-SETUP-269](/kb/rules/e-setup-3/#e-setup-269) |
| Driver | licence dates; user and address follow employee and transporter | [E-SETUP-274](/kb/rules/e-setup-3/#e-setup-274) to [E-SETUP-276](/kb/rules/e-setup-3/#e-setup-276) |
| Email Digest | recipients are enabled system users | [E-SETUP-278](/kb/rules/e-setup-3/#e-setup-278) |
| Employee | name, status, department, dates, emails, user link, admin protection, reporting | [E-SETUP-321](/kb/rules/e-setup-3/#e-setup-321) to [E-SETUP-334](/kb/rules/e-setup-3/#e-setup-334) |
| Employee Group | no repeated employee | [E-SETUP-357](/kb/rules/e-setup-3/#e-setup-357) |
| Global Defaults | search index capability | [E-SETUP-358](/kb/rules/e-setup-3/#e-setup-358) |
| Holiday List | date range and duplicate dates | [E-SETUP-363](/kb/rules/e-setup-4/#e-setup-363), [E-SETUP-364](/kb/rules/e-setup-4/#e-setup-364), [E-SETUP-366](/kb/rules/e-setup-4/#e-setup-366), [E-SETUP-367](/kb/rules/e-setup-4/#e-setup-367) |
| Party Type | account type locked | [E-SETUP-383](/kb/rules/e-setup-4/#e-setup-383) |
| Sales Partner | route, targets, website address | [E-SETUP-386](/kb/rules/e-setup-4/#e-setup-386) to [E-SETUP-388](/kb/rules/e-setup-4/#e-setup-388) |
| Sales Person | targets, disabling with open business, one per employee | [E-SETUP-392](/kb/rules/e-setup-4/#e-setup-392) to [E-SETUP-394](/kb/rules/e-setup-4/#e-setup-394), [E-SETUP-405](/kb/rules/e-setup-4/#e-setup-405) |
| Supplier Group | accounts, currencies, tree deletion | [E-SETUP-401](/kb/rules/e-setup-4/#e-setup-401) to [E-SETUP-403](/kb/rules/e-setup-4/#e-setup-403) |
| Terms and Conditions | template syntax, allowed globals, applicable side | [E-SETUP-406](/kb/rules/e-setup-4/#e-setup-406), [E-SETUP-409](/kb/rules/e-setup-4/#e-setup-409), [E-SETUP-412](/kb/rules/e-setup-4/#e-setup-412) |
| Territory | targets and root | [E-SETUP-405](/kb/rules/e-setup-4/#e-setup-405), [E-SETUP-418](/kb/rules/e-setup-4/#e-setup-418), [E-SETUP-419](/kb/rules/e-setup-4/#e-setup-419) |
| Transaction Deletion Record | permission, types, company field, concurrency, import file | [E-SETUP-424](/kb/rules/e-setup-4/#e-setup-424) to [E-SETUP-430](/kb/rules/e-setup-4/#e-setup-430), [E-SETUP-440](/kb/rules/e-setup-4/#e-setup-440), [E-SETUP-441](/kb/rules/e-setup-4/#e-setup-441) |
| UOM and UOM Conversion Factor | disabled units, merge, factor value and uniqueness | [E-SETUP-465](/kb/rules/e-setup-4/#e-setup-465) to [E-SETUP-467](/kb/rules/e-setup-4/#e-setup-467) |
| Vehicle | insurance and carbon check dates | [E-SETUP-468](/kb/rules/e-setup-4/#e-setup-468) |

Form-only restrictions on lookups and roots are in [E-SETUP-140](/kb/rules/e-setup-2/#e-setup-140) to [E-SETUP-183](/kb/rules/e-setup-2/#e-setup-183). An implementer should decide which of them to enforce on the server.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `enable_perpetual_inventory` | stock accounts required and filled; cannot be turned off once stock exists | [E-SETUP-152](/kb/rules/e-setup-2/#e-setup-152), [E-SETUP-227](/kb/rules/e-setup-2/#e-setup-227), [E-SETUP-234](/kb/rules/e-setup-2/#e-setup-234) |
| Company `enable_item_wise_inventory_account` | locked by stock history | [E-SETUP-211](/kb/rules/e-setup-2/#e-setup-211) |
| Company `valuation_method` | locked when stock of items without their own method exists | [E-SETUP-210](/kb/rules/e-setup-2/#e-setup-210) |
| Company `enable_provisional_accounting_for_non_stock_items` | needs a provisional account; shows the field on Purchase Receipt | [E-SETUP-228](/kb/rules/e-setup-2/#e-setup-228), [E-SETUP-229](/kb/rules/e-setup-2/#e-setup-229), [E-SETUP-243](/kb/rules/e-setup-3/#e-setup-243) |
| Company `accounts_frozen_till_date` | cannot change while reposting is pending up to that date | [E-SETUP-233](/kb/rules/e-setup-2/#e-setup-233) |
| Selling Settings `sales_update_frequency` | when the month total is refreshed | [E-SETUP-246](/kb/rules/e-setup-3/#e-setup-246), [E-SETUP-249](/kb/rules/e-setup-3/#e-setup-249), [E-SETUP-250](/kb/rules/e-setup-3/#e-setup-250) |
| Currency exchange stale limit and service switches | which stored or fetched rate is used | [E-SETUP-488](/kb/rules/e-setup-5/#e-setup-488), [E-SETUP-490](/kb/rules/e-setup-5/#e-setup-490), [E-SETUP-491](/kb/rules/e-setup-5/#e-setup-491) |
| Global Defaults `disable_rounded_total`, `disable_in_words` | hide fields on transactions | [E-SETUP-361](/kb/rules/e-setup-4/#e-setup-361), [E-SETUP-362](/kb/rules/e-setup-4/#e-setup-362) |
| Global Defaults `default_company`, `default_currency`, `country`, `hide_currency_symbol` | become system defaults | [E-SETUP-184](/kb/rules/e-setup-2/#e-setup-184), [E-SETUP-359](/kb/rules/e-setup-3/#e-setup-359), [E-SETUP-360](/kb/rules/e-setup-3/#e-setup-360) |
| Global Defaults `enable_item_search_index` | needs a capable database library | [E-SETUP-358](/kb/rules/e-setup-3/#e-setup-358) |
| Global Defaults `use_posting_datetime_for_naming_documents` | naming uses posting time | [E-SETUP-053](/kb/rules/e-setup-1/#e-setup-053) |
| Employee `create_user_permission`, `create_user_automatically` | user permissions and automatic login | [E-SETUP-334](/kb/rules/e-setup-3/#e-setup-334), [E-SETUP-335](/kb/rules/e-setup-3/#e-setup-335), [E-SETUP-337](/kb/rules/e-setup-3/#e-setup-337) |
| Email Digest content switches | which blocks and cards are sent | [E-SETUP-034](/kb/rules/e-setup-1/#e-setup-034) to [E-SETUP-036](/kb/rules/e-setup-1/#e-setup-036), [E-SETUP-284](/kb/rules/e-setup-3/#e-setup-284) |
| Selling and Accounts settings section toggles | visibility of optional sections | [E-SETUP-483](/kb/rules/e-setup-5/#e-setup-483) |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Company monthly sales and annual history | daily maintenance | [E-SETUP-247](/kb/rules/e-setup-3/#e-setup-247) to [E-SETUP-250](/kb/rules/e-setup-3/#e-setup-250) |
| Email digests | daily maintenance | [E-SETUP-314](/kb/rules/e-setup-3/#e-setup-314), [E-SETUP-317](/kb/rules/e-setup-3/#e-setup-317) |
| Transaction deletion tasks | long queue after commit, or immediately in single-transaction mode | [E-SETUP-443](/kb/rules/e-setup-4/#e-setup-443), [E-SETUP-456](/kb/rules/e-setup-4/#e-setup-456) |

Permission rules for the Customer role on Territory are also adjusted after each migration ([E-SETUP-420](/kb/rules/e-setup-4/#e-setup-420)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `company.company.Company.check_if_transactions_exist` | Whether a company already has transactions | [E-SETUP-208](/kb/rules/e-setup-2/#e-setup-208) |
| `company.company.Company.create_default_tax_template` | Manual creation of default tax templates | [E-SETUP-214](/kb/rules/e-setup-2/#e-setup-214) |
| `company.company.get_children` | Company tree listing | [E-SETUP-251](/kb/rules/e-setup-3/#e-setup-251) |
| `company.company.add_node` | Adding a company from the tree view | [E-SETUP-252](/kb/rules/e-setup-3/#e-setup-252) |
| `company.company.get_default_company_address` | Default address of a company | [E-SETUP-255](/kb/rules/e-setup-3/#e-setup-255) |
| `company.company.get_billing_shipping_address` | Billing and shipping addresses for buying documents | [E-SETUP-256](/kb/rules/e-setup-3/#e-setup-256) |
| `company.company.create_transaction_deletion_request` | Requesting deletion of all transactions of a company | [E-SETUP-257](/kb/rules/e-setup-3/#e-setup-257) |
| `department.department.get_children` | Department tree listing | [E-SETUP-272](/kb/rules/e-setup-3/#e-setup-272) |
| `department.department.add_node` | Adding a department from the tree view | [E-SETUP-273](/kb/rules/e-setup-3/#e-setup-273) |
| `email_digest.email_digest.EmailDigest.send` | Manual sending of a digest | [E-SETUP-279](/kb/rules/e-setup-3/#e-setup-279) |
| `email_digest.email_digest.get_digest_msg` | Preview of a digest | [E-SETUP-318](/kb/rules/e-setup-3/#e-setup-318) |
| `employee.employee.deactivate_sales_person` | Disable the sales person of a relieved employee | [E-SETUP-347](/kb/rules/e-setup-3/#e-setup-347) |
| `employee.employee.create_user` | Creating a user from an employee | [E-SETUP-348](/kb/rules/e-setup-3/#e-setup-348) |
| `employee.employee.get_children` | Employee tree listing | [E-SETUP-351](/kb/rules/e-setup-3/#e-setup-351) |
| `employee.employee.get_contact_details` | Contact details of an employee | [E-SETUP-355](/kb/rules/e-setup-3/#e-setup-355) |
| `global_defaults.global_defaults.GlobalDefaults.get_defaults` | Reading the effective defaults | [E-SETUP-360](/kb/rules/e-setup-3/#e-setup-360) |
| `holiday_list.holiday_list.HolidayList.get_weekly_off_dates` | Adding weekly off days | [E-SETUP-368](/kb/rules/e-setup-4/#e-setup-368) |
| `holiday_list.holiday_list.HolidayList.get_supported_countries` | Countries offered for public holidays | [E-SETUP-369](/kb/rules/e-setup-4/#e-setup-369) |
| `holiday_list.holiday_list.HolidayList.get_local_holidays` | Importing public holidays | [E-SETUP-370](/kb/rules/e-setup-4/#e-setup-370) |
| `holiday_list.holiday_list.HolidayList.clear_table` | Clearing a holiday list | [E-SETUP-371](/kb/rules/e-setup-4/#e-setup-371) |
| `holiday_list.holiday_list.get_events` | Holiday calendar events | [E-SETUP-372](/kb/rules/e-setup-4/#e-setup-372) |
| `party_type.party_type.get_party_type` | Party type search filtered by account | [E-SETUP-384](/kb/rules/e-setup-4/#e-setup-384) |
| `sales_partner.sales_partner.get_commission_rate` | Commission rate of a sales partner | [E-SETUP-391](/kb/rules/e-setup-4/#e-setup-391) |
| `sales_person.sales_person.get_commission_rate` | Commission rate of a sales person | [E-SETUP-398](/kb/rules/e-setup-4/#e-setup-398) |
| `terms_and_conditions.terms_and_conditions.get_terms_and_conditions` | Rendering terms for a transaction | [E-SETUP-407](/kb/rules/e-setup-4/#e-setup-407) |
| `transaction_deletion_record.transaction_deletion_record.get_protected_doctypes` | Protected types cannot be deleted | [E-SETUP-421](/kb/rules/e-setup-4/#e-setup-421) |
| `transaction_deletion_record.transaction_deletion_record.get_company_link_fields` | Company link fields of a type | [E-SETUP-422](/kb/rules/e-setup-4/#e-setup-422) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.generate_to_delete_list` | Generating the list to delete: candidate types | [E-SETUP-436](/kb/rules/e-setup-4/#e-setup-436) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.populate_doctype_details` | Details of a type added by hand | [E-SETUP-438](/kb/rules/e-setup-4/#e-setup-438) |
| `transaction_deletion_record.transaction_deletion_record.export_to_delete_template` | Exporting the list to delete | [E-SETUP-439](/kb/rules/e-setup-4/#e-setup-439) |
| `transaction_deletion_record.transaction_deletion_record.process_import_template` | Uploaded import file checks | [E-SETUP-440](/kb/rules/e-setup-4/#e-setup-440) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.start_deletion_tasks` | Retrying a failed deletion | [E-SETUP-446](/kb/rules/e-setup-4/#e-setup-446) |
| `transaction_deletion_record.transaction_deletion_record.get_doctypes_to_be_ignored` | Standard exclusions from deletion | [E-SETUP-463](/kb/rules/e-setup-4/#e-setup-463) |
| `transaction_deletion_record.transaction_deletion_record.is_deletion_doc_running` | Company deletion guard while a deletion runs | [E-SETUP-464](/kb/rules/e-setup-4/#e-setup-464) |
| `utils.get_exchange_rate` | Exchange rate request checks | [E-SETUP-489](/kb/rules/e-setup-5/#e-setup-489) |

## India-specific behaviour

No rule in this package is marked India-specific. Two points matter to an Indian deployment: the field default of Global Defaults `default_currency` is INR ([E-SETUP-052](/kb/rules/e-setup-1/#e-setup-052)), and company setup runs the regional module named after the company's country ([E-SETUP-245](/kb/rules/e-setup-3/#e-setup-245), [E-SETUP-214](/kb/rules/e-setup-2/#e-setup-214)), whose content belongs to other packages.

## Reports and views

The package has no report definitions. These read-only views compute figures:

- Email digest cards answer how the company stands for the previous day, week or month ([E-SETUP-284](/kb/rules/e-setup-3/#e-setup-284) to [E-SETUP-316](/kb/rules/e-setup-3/#e-setup-316), preview [E-SETUP-318](/kb/rules/e-setup-3/#e-setup-318)).
- Company dashboard and timeline show sales against target and yearly activity ([E-SETUP-253](/kb/rules/e-setup-3/#e-setup-253), [E-SETUP-254](/kb/rules/e-setup-3/#e-setup-254), [E-SETUP-258](/kb/rules/e-setup-3/#e-setup-258)).
- Trees list Company, Department and Employee ([E-SETUP-251](/kb/rules/e-setup-3/#e-setup-251), [E-SETUP-272](/kb/rules/e-setup-3/#e-setup-272), [E-SETUP-351](/kb/rules/e-setup-3/#e-setup-351)).
- Sales Person totals and timeline ([E-SETUP-396](/kb/rules/e-setup-4/#e-setup-396), [E-SETUP-399](/kb/rules/e-setup-4/#e-setup-399), [E-SETUP-400](/kb/rules/e-setup-4/#e-setup-400)).
- Holiday calendar ([E-SETUP-372](/kb/rules/e-setup-4/#e-setup-372)) and the public partner list and page ([E-SETUP-389](/kb/rules/e-setup-4/#e-setup-389), [E-SETUP-390](/kb/rules/e-setup-4/#e-setup-390)).

Other shared lookups that other packages call: brand and item group defaults ([E-SETUP-206](/kb/rules/e-setup-2/#e-setup-206), [E-SETUP-382](/kb/rules/e-setup-4/#e-setup-382)), tree ancestors and descendants ([E-SETUP-266](/kb/rules/e-setup-3/#e-setup-266), [E-SETUP-381](/kb/rules/e-setup-4/#e-setup-381), [E-SETUP-404](/kb/rules/e-setup-4/#e-setup-404)), holiday checks ([E-SETUP-345](/kb/rules/e-setup-3/#e-setup-345), [E-SETUP-346](/kb/rules/e-setup-3/#e-setup-346), [E-SETUP-373](/kb/rules/e-setup-4/#e-setup-373), [E-SETUP-374](/kb/rules/e-setup-4/#e-setup-374)), employee contacts ([E-SETUP-344](/kb/rules/e-setup-3/#e-setup-344), [E-SETUP-349](/kb/rules/e-setup-3/#e-setup-349), [E-SETUP-350](/kb/rules/e-setup-3/#e-setup-350), [E-SETUP-356](/kb/rules/e-setup-3/#e-setup-356)), company addresses ([E-SETUP-207](/kb/rules/e-setup-2/#e-setup-207), [E-SETUP-255](/kb/rules/e-setup-3/#e-setup-255), [E-SETUP-256](/kb/rules/e-setup-3/#e-setup-256)) and terms defaults and rendering ([E-SETUP-407](/kb/rules/e-setup-4/#e-setup-407), [E-SETUP-413](/kb/rules/e-setup-4/#e-setup-413) to [E-SETUP-417](/kb/rules/e-setup-4/#e-setup-417)).

## Porting notes

- Terms templates are user-authored code run on the server. Reproduce the sandbox limits and the double permission check ([E-SETUP-407](/kb/rules/e-setup-4/#e-setup-407) to [E-SETUP-411](/kb/rules/e-setup-4/#e-setup-411)).
- Company setup is a chain of side effects after save; decide on transaction boundaries ([E-SETUP-220](/kb/rules/e-setup-2/#e-setup-220) to [E-SETUP-222](/kb/rules/e-setup-2/#e-setup-222)). Department creation skips tree maintenance and rebuilds afterwards ([E-SETUP-225](/kb/rules/e-setup-2/#e-setup-225)).
- Company deletion and transaction deletion remove rows directly, without document hooks or link checks ([E-SETUP-241](/kb/rules/e-setup-3/#e-setup-241), [E-SETUP-455](/kb/rules/e-setup-4/#e-setup-455)).
- Deletion locks are cache entries with a four hour life, so a long run can outlive them ([E-SETUP-185](/kb/rules/e-setup-2/#e-setup-185), [E-SETUP-433](/kb/rules/e-setup-4/#e-setup-433)).
- Authorisation rule uniqueness is a read before write with no database constraint ([E-SETUP-203](/kb/rules/e-setup-2/#e-setup-203)).
- The digest card cache appears never to hit ([E-SETUP-294](/kb/rules/e-setup-3/#e-setup-294)), and the billed and delivered percentages are unreachable ([E-SETUP-293](/kb/rules/e-setup-3/#e-setup-293), [E-SETUP-310](/kb/rules/e-setup-3/#e-setup-310)).
- Field visibility switches are stored as framework field property overrides ([E-SETUP-229](/kb/rules/e-setup-2/#e-setup-229), [E-SETUP-361](/kb/rules/e-setup-4/#e-setup-361), [E-SETUP-362](/kb/rules/e-setup-4/#e-setup-362)).
- The advance account fields of Company depend on a field that does not exist, so their mandatory condition never holds ([E-SETUP-122](/kb/rules/e-setup-2/#e-setup-122)).
- The test support helpers are not business behaviour to port ([E-SETUP-494](/kb/rules/e-setup-5/#e-setup-494)).

## Open questions

- [E-SETUP-198](/kb/rules/e-setup-2/#e-setup-198): Whether accepting approvers of rules with thresholds above the document value from a different company scope is intended cannot be told from the code.
- [E-SETUP-199](/kb/rules/e-setup-2/#e-setup-199): No caller was found in the sources; whether another application uses this method is unknown.
- [E-SETUP-213](/kb/rules/e-setup-2/#e-setup-213): Whether the uniqueness comparison ignores letter case depends on the database collation.
- [E-SETUP-235](/kb/rules/e-setup-2/#e-setup-235): With several matching income accounts the one chosen depends on the default list ordering.
- [E-SETUP-270](/kb/rules/e-setup-3/#e-setup-270): For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup.
- [E-SETUP-294](/kb/rules/e-setup-3/#e-setup-294): Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping.
- [E-SETUP-318](/kb/rules/e-setup-3/#e-setup-318): Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested.
- [E-SETUP-487](/kb/rules/e-setup-5/#e-setup-487): The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency.
- Whether form-only checks have server counterparts elsewhere was not established for all of them ([E-SETUP-140](/kb/rules/e-setup-2/#e-setup-140) to [E-SETUP-183](/kb/rules/e-setup-2/#e-setup-183)).
- Changing an employee's linked user does not remove the previous user's permissions in the rules read ([E-SETUP-324](/kb/rules/e-setup-3/#e-setup-324), [E-SETUP-337](/kb/rules/e-setup-3/#e-setup-337)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-setup-1/) | E-SETUP-001 to E-SETUP-120 |
| [Part 2](/kb/rules/e-setup-2/) | E-SETUP-121 to E-SETUP-240 |
| [Part 3](/kb/rules/e-setup-3/) | E-SETUP-241 to E-SETUP-360 |
| [Part 4](/kb/rules/e-setup-4/) | E-SETUP-361 to E-SETUP-480 |
| [Part 5](/kb/rules/e-setup-5/) | E-SETUP-481 to E-SETUP-496 |
