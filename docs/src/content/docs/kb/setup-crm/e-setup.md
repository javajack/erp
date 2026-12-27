---
title: "Company, masters, authorisation and setup"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,175 lines of logic in 92 files). **499 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **29 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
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
| Driving License Category | Licence class row | class, dates | child of Driver | child table | [E-SETUP-029](/kb/rules/e-setup-1/#e-setup-029), [E-SETUP-030](/kb/rules/e-setup-1/#e-setup-030) |
| Email Digest | Scheduled summary mail for a company | frequency, content switches, recipients | Company, User | enabled flag | [E-SETUP-031](/kb/rules/e-setup-1/#e-setup-031) to [E-SETUP-036](/kb/rules/e-setup-1/#e-setup-036) |
| Email Digest Recipient | Recipient row | user | child of Email Digest | child table | [E-SETUP-037](/kb/rules/e-setup-1/#e-setup-037), [E-SETUP-038](/kb/rules/e-setup-1/#e-setup-038) |
| Employee | Person employed by a company | names, status, company, department, reporting manager, user, dates, holiday list | User, Company, Department, Sales Person | tree by reports_to; status Active, Inactive, Suspended, Left | [E-SETUP-128](/kb/rules/e-setup-2/#e-setup-128) to [E-SETUP-139](/kb/rules/e-setup-2/#e-setup-139) |
| Employee Education | Education row | school, qualification, level, year | child of Employee | child table | [E-SETUP-039](/kb/rules/e-setup-1/#e-setup-039), [E-SETUP-040](/kb/rules/e-setup-1/#e-setup-040) |
| Employee External Work History | Prior employment row | employer, designation, salary | child of Employee | child table | [E-SETUP-041](/kb/rules/e-setup-1/#e-setup-041), [E-SETUP-042](/kb/rules/e-setup-1/#e-setup-042) |
| Employee Internal Work History | Posting row within the company | branch, department, designation, dates | child of Employee | child table | [E-SETUP-048](/kb/rules/e-setup-1/#e-setup-048), [E-SETUP-049](/kb/rules/e-setup-1/#e-setup-049) |
| Employee Group | Named list of employees | name, members | Employee | plain master | [E-SETUP-043](/kb/rules/e-setup-1/#e-setup-043) to [E-SETUP-045](/kb/rules/e-setup-1/#e-setup-045) |
| Employee Group Table | Member row | employee, name, user | child of Employee Group | child table | [E-SETUP-046](/kb/rules/e-setup-1/#e-setup-046), [E-SETUP-047](/kb/rules/e-setup-1/#e-setup-047) |
| Global Defaults | Site-wide defaults | default company and currency, country, display switches | Company, Currency, UOM | single | [E-SETUP-050](/kb/rules/e-setup-1/#e-setup-050) to [E-SETUP-053](/kb/rules/e-setup-1/#e-setup-053) |
| Holiday List | Holidays and weekly offs for a period | from and to date, rows, total, country | Company, Employee, Workstation, Service Level Agreement | plain master | [E-SETUP-056](/kb/rules/e-setup-1/#e-setup-056) to [E-SETUP-059](/kb/rules/e-setup-1/#e-setup-059) |
| Holiday | One holiday row | date, description, weekly off, half day | child of Holiday List | child table | [E-SETUP-054](/kb/rules/e-setup-1/#e-setup-054), [E-SETUP-055](/kb/rules/e-setup-1/#e-setup-055) |
| Incoterm | Standard delivery term | code, title | transactions | plain master, seeded | [E-SETUP-060](/kb/rules/e-setup-1/#e-setup-060) to [E-SETUP-062](/kb/rules/e-setup-1/#e-setup-062) |
| Item Group | Item hierarchy with defaults and taxes | parent, group flag, per-company defaults, tax rows | Item, Item Default, Item Tax | tree | [E-SETUP-063](/kb/rules/e-setup-1/#e-setup-063) to [E-SETUP-066](/kb/rules/e-setup-1/#e-setup-066) |
| Party Type | Kinds of party that may appear in the ledger | party type, account type | GL Entry, Account | account type locked once used | [E-SETUP-067](/kb/rules/e-setup-1/#e-setup-067) to [E-SETUP-069](/kb/rules/e-setup-1/#e-setup-069) |
| Quotation Lost Reason | Reason a quotation was lost | reason | Quotation | plain master | [E-SETUP-070](/kb/rules/e-setup-1/#e-setup-070) to [E-SETUP-072](/kb/rules/e-setup-1/#e-setup-072) |
| Quotation Lost Reason Detail | Row linking a lost reason | reason | child table | child table | [E-SETUP-073](/kb/rules/e-setup-1/#e-setup-073), [E-SETUP-074](/kb/rules/e-setup-1/#e-setup-074) |
| Sales Partner | Reseller or agent with commission and public page | commission rate, targets, route, website | Address, Contact, Territory | plain master | [E-SETUP-075](/kb/rules/e-setup-1/#e-setup-075) to [E-SETUP-079](/kb/rules/e-setup-1/#e-setup-079) |
| Sales Person | Sales staff hierarchy | parent, employee, commission rate, targets, enabled | Employee, Customer, sales documents | tree; can be disabled | [E-SETUP-080](/kb/rules/e-setup-1/#e-setup-080) to [E-SETUP-082](/kb/rules/e-setup-1/#e-setup-082) |
| Supplier Group | Supplier hierarchy | parent, accounts, payment terms | Supplier, Account | tree | [E-SETUP-083](/kb/rules/e-setup-1/#e-setup-083) to [E-SETUP-085](/kb/rules/e-setup-1/#e-setup-085) |
| Target Detail | Sales target row | item group, fiscal year, quantity, amount, distribution | child of Sales Person, Sales Partner, Territory | child table | [E-SETUP-086](/kb/rules/e-setup-1/#e-setup-086), [E-SETUP-087](/kb/rules/e-setup-1/#e-setup-087) |
| Terms and Conditions | Reusable terms template | title, text, applicable sides, disabled | quotations, orders, invoices and others | disabled flag | [E-SETUP-088](/kb/rules/e-setup-1/#e-setup-088) to [E-SETUP-090](/kb/rules/e-setup-1/#e-setup-090) |
| Territory | Sales region hierarchy | parent, group flag, manager, targets | Customer, Sales Person | tree | [E-SETUP-091](/kb/rules/e-setup-1/#e-setup-091) to [E-SETUP-093](/kb/rules/e-setup-1/#e-setup-093) |
| Transaction Deletion Record | Request to delete a company's transactions | company, types to delete, excluded types, task flags, status | Company, many document types | submittable; Queued, Running, Completed, Failed, Cancelled | [E-SETUP-094](/kb/rules/e-setup-1/#e-setup-094) to [E-SETUP-097](/kb/rules/e-setup-1/#e-setup-097) |
| Transaction Deletion Record Item | Excluded type or summary row | document type | child of the deletion record | child table | [E-SETUP-098](/kb/rules/e-setup-1/#e-setup-098), [E-SETUP-099](/kb/rules/e-setup-1/#e-setup-099) |
| Transaction Deletion Record To Delete | Type selected for deletion | type, company field, child types, count | child of the deletion record | child table | [E-SETUP-100](/kb/rules/e-setup-1/#e-setup-100), [E-SETUP-101](/kb/rules/e-setup-1/#e-setup-101) |
| UOM | Unit of measure | name, enabled, category, whole-number flag | Item, UOM Conversion Factor | enabled flag | [E-SETUP-102](/kb/rules/e-setup-1/#e-setup-102) to [E-SETUP-104](/kb/rules/e-setup-1/#e-setup-104) |
| UOM Conversion Factor | Factor between two units | category, from, to, value | UOM | plain master | [E-SETUP-105](/kb/rules/e-setup-1/#e-setup-105) to [E-SETUP-107](/kb/rules/e-setup-1/#e-setup-107) |
| Vehicle | Company vehicle | licence plate, insurance, odometer and technical data | Delivery Trip, Employee | plain master | [E-SETUP-108](/kb/rules/e-setup-1/#e-setup-108) to [E-SETUP-111](/kb/rules/e-setup-1/#e-setup-111) |
| Website Item Group | Row linking an item group to web display | item group | child table | child table | [E-SETUP-112](/kb/rules/e-setup-1/#e-setup-112), [E-SETUP-113](/kb/rules/e-setup-1/#e-setup-113) |

Naming, role permissions and field definitions are recorded per document type in the rules listed in the last column. Permission rules state that a role not listed is refused.

## Lifecycle and states

- Most records here are plain masters with no submit step.
- Employee status is Active, Inactive, Suspended or Left ([E-SETUP-340](/kb/rules/e-setup-3/#e-setup-340)). Only Active keeps the linked user enabled ([E-SETUP-356](/kb/rules/e-setup-3/#e-setup-356)). Left needs a relieving date and no active direct reports ([E-SETUP-349](/kb/rules/e-setup-3/#e-setup-349)).
- Transaction Deletion Record is the one submittable type. Submitting moves it to Queued and then Running; it ends Completed or Failed, and cancelling or discarding gives Cancelled ([E-SETUP-449](/kb/rules/e-setup-4/#e-setup-449), [E-SETUP-458](/kb/rules/e-setup-4/#e-setup-458), [E-SETUP-468](/kb/rules/e-setup-4/#e-setup-468), [E-SETUP-473](/kb/rules/e-setup-4/#e-setup-473)). A Failed record can be retried ([E-SETUP-470](/kb/rules/e-setup-4/#e-setup-470)). Each save of a draft clears status, summary and task flags ([E-SETUP-457](/kb/rules/e-setup-4/#e-setup-457)).
- Hierarchies (Company, Customer Group, Supplier Group, Item Group, Territory, Sales Person, Department, Employee) are stored as trees with `lft` and `rgt` boundaries. An empty parent defaults to the root, except on the root itself ([E-SETUP-279](/kb/rules/e-setup-3/#e-setup-279), [E-SETUP-287](/kb/rules/e-setup-3/#e-setup-287), [E-SETUP-386](/kb/rules/e-setup-3/#e-setup-386), [E-SETUP-528](/kb/rules/e-setup-5/#e-setup-528)). Several of them refuse a second root ([E-SETUP-283](/kb/rules/e-setup-3/#e-setup-283), [E-SETUP-389](/kb/rules/e-setup-4/#e-setup-389), [E-SETUP-404](/kb/rules/e-setup-4/#e-setup-404), [E-SETUP-409](/kb/rules/e-setup-4/#e-setup-409), [E-SETUP-445](/kb/rules/e-setup-4/#e-setup-445)).
- Records that lock once used: company currency ([E-SETUP-239](/kb/rules/e-setup-2/#e-setup-239)), valuation method ([E-SETUP-231](/kb/rules/e-setup-2/#e-setup-231)), item-wise inventory accounting ([E-SETUP-232](/kb/rules/e-setup-2/#e-setup-232)), perpetual inventory when turned off ([E-SETUP-247](/kb/rules/e-setup-2/#e-setup-247)), party type account type ([E-SETUP-392](/kb/rules/e-setup-4/#e-setup-392)), department company ([E-SETUP-287](/kb/rules/e-setup-3/#e-setup-287)).

## Main flows

### Creating a company

1. The form proposes the abbreviation and, for a subsidiary, forces the parent's chart ([E-SETUP-144](/kb/rules/e-setup-2/#e-setup-144), [E-SETUP-146](/kb/rules/e-setup-2/#e-setup-146)).
2. Validation runs in the fixed order of [E-SETUP-230](/kb/rules/e-setup-2/#e-setup-230): abbreviation ([E-SETUP-234](/kb/rules/e-setup-2/#e-setup-234)), currency ([E-SETUP-239](/kb/rules/e-setup-2/#e-setup-239)), default accounts ([E-SETUP-235](/kb/rules/e-setup-2/#e-setup-235) to [E-SETUP-238](/kb/rules/e-setup-2/#e-setup-238)), chart source ([E-SETUP-246](/kb/rules/e-setup-2/#e-setup-246)), perpetual inventory and provisional account ([E-SETUP-247](/kb/rules/e-setup-2/#e-setup-247), [E-SETUP-248](/kb/rules/e-setup-2/#e-setup-248)), country and parent change ([E-SETUP-250](/kb/rules/e-setup-2/#e-setup-250)), chart from parent ([E-SETUP-251](/kb/rules/e-setup-2/#e-setup-251)), parent is a group ([E-SETUP-252](/kb/rules/e-setup-2/#e-setup-252)), then reporting currency, inventory account switch, warehouses ([E-SETUP-233](/kb/rules/e-setup-2/#e-setup-233)), valuation method and pending reposts ([E-SETUP-253](/kb/rules/e-setup-2/#e-setup-253)).
3. After saving, the tree position and account currencies are updated ([E-SETUP-240](/kb/rules/e-setup-2/#e-setup-240)), then the chart of accounts, default warehouses and cost centres are created ([E-SETUP-241](/kb/rules/e-setup-2/#e-setup-241), [E-SETUP-243](/kb/rules/e-setup-2/#e-setup-243), [E-SETUP-244](/kb/rules/e-setup-2/#e-setup-244), [E-SETUP-257](/kb/rules/e-setup-2/#e-setup-257)).
4. Follow-up steps install country fixtures and tax templates, departments, default accounts, the cash mode of payment and the currency ([E-SETUP-242](/kb/rules/e-setup-2/#e-setup-242), [E-SETUP-245](/kb/rules/e-setup-2/#e-setup-245), [E-SETUP-254](/kb/rules/e-setup-2/#e-setup-254) to [E-SETUP-256](/kb/rules/e-setup-2/#e-setup-256), [E-SETUP-265](/kb/rules/e-setup-3/#e-setup-265)).

### Renaming and deleting a company

Renaming updates the stored name and user defaults, and an application hook renames the UAE and South Africa VAT settings records that carry the old name ([E-SETUP-258](/kb/rules/e-setup-2/#e-setup-258)). Deletion is blocked for the demo company, a company with children, BOMs or employees, or while a deletion request of any company is Queued or Running ([E-SETUP-260](/kb/rules/e-setup-2/#e-setup-260), [E-SETUP-496](/kb/rules/e-setup-4/#e-setup-496)). Otherwise ledger-free master data, settings and templates are removed ([E-SETUP-261](/kb/rules/e-setup-2/#e-setup-261) to [E-SETUP-263](/kb/rules/e-setup-2/#e-setup-263)).

### Deleting a company's transactions

1. A System Manager asks from the company form, confirming with password and company name ([E-SETUP-529](/kb/rules/e-setup-5/#e-setup-529)), which calls [E-SETUP-493](/kb/rules/e-setup-4/#e-setup-493).
2. The list of types is generated, edited, exported or imported ([E-SETUP-461](/kb/rules/e-setup-4/#e-setup-461) to [E-SETUP-466](/kb/rules/e-setup-4/#e-setup-466), [E-SETUP-495](/kb/rules/e-setup-4/#e-setup-495)). Types are validated ([E-SETUP-451](/kb/rules/e-setup-4/#e-setup-451) to [E-SETUP-453](/kb/rules/e-setup-4/#e-setup-453)) and protected and excluded types kept out ([E-SETUP-447](/kb/rules/e-setup-4/#e-setup-447), [E-SETUP-487](/kb/rules/e-setup-4/#e-setup-487)).
3. Submission locks each listed type and starts the task chain ([E-SETUP-456](/kb/rules/e-setup-4/#e-setup-456), [E-SETUP-458](/kb/rules/e-setup-4/#e-setup-458), [E-SETUP-459](/kb/rules/e-setup-4/#e-setup-459)). Saves of a locked type are refused at validation; cancellation and deletion of its documents are not checked ([E-SETUP-494](/kb/rules/e-setup-4/#e-setup-494)). Cancelling a deletion releases the locks but does not remove jobs already queued ([E-SETUP-458](/kb/rules/e-setup-4/#e-setup-458)).
4. The chain is: lead addresses and contacts ([E-SETUP-474](/kb/rules/e-setup-4/#e-setup-474), [E-SETUP-475](/kb/rules/e-setup-4/#e-setup-475)), company sales history ([E-SETUP-476](/kb/rules/e-setup-4/#e-setup-476)), notifications ([E-SETUP-471](/kb/rules/e-setup-4/#e-setup-471)), summary ([E-SETUP-477](/kb/rules/e-setup-4/#e-setup-477)), batch deletion of 5000 documents at a time ([E-SETUP-478](/kb/rules/e-setup-4/#e-setup-478) to [E-SETUP-486](/kb/rules/e-setup-4/#e-setup-486)), bin rebuild ([E-SETUP-472](/kb/rules/e-setup-4/#e-setup-472)) and completion ([E-SETUP-473](/kb/rules/e-setup-4/#e-setup-473)).
5. Each task runs only while the record is Running ([E-SETUP-467](/kb/rules/e-setup-4/#e-setup-467) to [E-SETUP-469](/kb/rules/e-setup-4/#e-setup-469)).

### Approval check on submit

1. The check ends at once if no Authorization Rule exists ([E-SETUP-214](/kb/rules/e-setup-2/#e-setup-214)).
2. It computes discounts in company currency ([E-SETUP-215](/kb/rules/e-setup-2/#e-setup-215), [E-SETUP-218](/kb/rules/e-setup-2/#e-setup-218)).
3. It evaluates user rules, then role rules, then general rules ([E-SETUP-216](/kb/rules/e-setup-2/#e-setup-216), [E-SETUP-217](/kb/rules/e-setup-2/#e-setup-217)), picks the thresholds reached ([E-SETUP-219](/kb/rules/e-setup-2/#e-setup-219)) and lets only a listed approver pass ([E-SETUP-220](/kb/rules/e-setup-2/#e-setup-220)).

### Employee and user

An employee may create a user after insert or on request ([E-SETUP-202](/kb/rules/e-setup-2/#e-setup-202), [E-SETUP-352](/kb/rules/e-setup-3/#e-setup-352)). Saving synchronises roles, names, enabled state and user permissions ([E-SETUP-353](/kb/rules/e-setup-3/#e-setup-353) to [E-SETUP-357](/kb/rules/e-setup-3/#e-setup-357)). Unlinking removes the employee roles and the Employee user permission, but not the Company permission ([E-SETUP-341](/kb/rules/e-setup-3/#e-setup-341), [E-SETUP-360](/kb/rules/e-setup-3/#e-setup-360)). Creating a user from an employee has its own guards and writes ([E-SETUP-413](/kb/rules/e-setup-4/#e-setup-413), [E-SETUP-414](/kb/rules/e-setup-4/#e-setup-414)).

### Exchange rate lookup

1. Check the request; identical currencies give 1 ([E-SETUP-521](/kb/rules/e-setup-5/#e-setup-521)).
2. Use a stored direct rate, else the reciprocal of a stored opposite rate, within the staleness limit unless stale rates are allowed ([E-SETUP-520](/kb/rules/e-setup-5/#e-setup-520), [E-SETUP-522](/kb/rules/e-setup-5/#e-setup-522)).
3. Otherwise use a pegged rate, a cached value or the external provider ([E-SETUP-523](/kb/rules/e-setup-5/#e-setup-523) to [E-SETUP-525](/kb/rules/e-setup-5/#e-setup-525)).

### Email digest

The daily job loads each enabled digest and sends it on its send date, one savepoint per digest and per recipient ([E-SETUP-295](/kb/rules/e-setup-3/#e-setup-295), [E-SETUP-329](/kb/rules/e-setup-3/#e-setup-329)). Each recipient's copy is rendered with that user's rights and only if they can see all the company records the cards need ([E-SETUP-297](/kb/rules/e-setup-3/#e-setup-297), [E-SETUP-530](/kb/rules/e-setup-5/#e-setup-530)).

### Installation

The post-installation sequence seeds roles, settings, custom fields, success actions, delivery terms, role profiles, defaults, pegged currencies and print formats ([E-SETUP-213](/kb/rules/e-setup-2/#e-setup-213), [E-SETUP-502](/kb/rules/e-setup-4/#e-setup-502) to [E-SETUP-515](/kb/rules/e-setup-5/#e-setup-515)). Installing or removing certain other apps has its own reactions ([E-SETUP-516](/kb/rules/e-setup-5/#e-setup-516)).

## Further behaviour

| Area | Behaviour | Rules |
|---|---|---|
| Company | default accounts set after a chart of accounts import; abbreviation from initials; names suffixed with the abbreviation; a company added from the tree is saved with the normal checks | [E-SETUP-259](/kb/rules/e-setup-2/#e-setup-259), [E-SETUP-264](/kb/rules/e-setup-3/#e-setup-264), [E-SETUP-271](/kb/rules/e-setup-3/#e-setup-271), [E-SETUP-273](/kb/rules/e-setup-3/#e-setup-273) |
| Company listings and addresses | the tree listing ignores some inputs; transaction forms fill company addresses | [E-SETUP-272](/kb/rules/e-setup-3/#e-setup-272), [E-SETUP-330](/kb/rules/e-setup-3/#e-setup-330) |
| Company deletion request | state of the record created from the company form | [E-SETUP-331](/kb/rules/e-setup-3/#e-setup-331) |
| Currency Exchange | record name | [E-SETUP-277](/kb/rules/e-setup-3/#e-setup-277) |
| Customer Group | index for tree searches | [E-SETUP-285](/kb/rules/e-setup-3/#e-setup-285) |
| Department | naming with the company abbreviation, tree upkeep and deletion (deletes calendar events that include it), adding from the tree, listing inputs | [E-SETUP-286](/kb/rules/e-setup-3/#e-setup-286), [E-SETUP-289](/kb/rules/e-setup-3/#e-setup-289), [E-SETUP-332](/kb/rules/e-setup-3/#e-setup-332), [E-SETUP-333](/kb/rules/e-setup-3/#e-setup-333) |
| Employee | contact cache reset, deletion, tree index, user permission lookup, upload rights, contact lookup from a transaction, clearing of contact fields | [E-SETUP-358](/kb/rules/e-setup-3/#e-setup-358), [E-SETUP-359](/kb/rules/e-setup-3/#e-setup-359), [E-SETUP-366](/kb/rules/e-setup-3/#e-setup-366) to [E-SETUP-368](/kb/rules/e-setup-3/#e-setup-368), [E-SETUP-417](/kb/rules/e-setup-4/#e-setup-417) |
| Holiday List | linked records; clearing the table removes all rows without saving | [E-SETUP-384](/kb/rules/e-setup-3/#e-setup-384), [E-SETUP-421](/kb/rules/e-setup-4/#e-setup-421) |
| Sales Partner, Sales Person | form data and naming, sales person email address | [E-SETUP-393](/kb/rules/e-setup-4/#e-setup-393), [E-SETUP-402](/kb/rules/e-setup-4/#e-setup-402), [E-SETUP-429](/kb/rules/e-setup-4/#e-setup-429) |
| Incoterm | seeding of the standard terms | [E-SETUP-385](/kb/rules/e-setup-3/#e-setup-385) |
| Terms and Conditions | the form proposes the company default without the server's checks | [E-SETUP-492](/kb/rules/e-setup-4/#e-setup-492) |
| Transaction deletion | information shown per selected type | [E-SETUP-460](/kb/rules/e-setup-4/#e-setup-460) |
| Vehicle | dashboard links | [E-SETUP-501](/kb/rules/e-setup-4/#e-setup-501) |
| Email Digest | recipient-specific content, permission flag guard, random quote | [E-SETUP-187](/kb/rules/e-setup-2/#e-setup-187), [E-SETUP-298](/kb/rules/e-setup-3/#e-setup-298), [E-SETUP-337](/kb/rules/e-setup-3/#e-setup-337) |
| Site setup | default mail footer, welcome email subject | [E-SETUP-190](/kb/rules/e-setup-2/#e-setup-190), [E-SETUP-527](/kb/rules/e-setup-5/#e-setup-527) |

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Average discount for approval | 100 minus net total times 100 over list total; no rounding | [E-SETUP-215](/kb/rules/e-setup-2/#e-setup-215) |
| Item-wise discount | larger of the row percentage and the list-to-rate reduction, rounded to field precision | [E-SETUP-218](/kb/rules/e-setup-2/#e-setup-218) |
| Holiday total | half day counts 0.5, any other row 1, weekly offs included | [E-SETUP-377](/kb/rules/e-setup-3/#e-setup-377) |
| Weekly off and public holiday rows | dates generated inside the list period, skipping listed dates | [E-SETUP-380](/kb/rules/e-setup-3/#e-setup-380), [E-SETUP-420](/kb/rules/e-setup-4/#e-setup-420) |
| Company sales figures | current month total, monthly history, annual activity | [E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193), [E-SETUP-194](/kb/rules/e-setup-2/#e-setup-194), [E-SETUP-266](/kb/rules/e-setup-3/#e-setup-266) to [E-SETUP-270](/kb/rules/e-setup-3/#e-setup-270), [E-SETUP-274](/kb/rules/e-setup-3/#e-setup-274), [E-SETUP-275](/kb/rules/e-setup-3/#e-setup-275) |
| Digest periods and send date | previous day, week or month, with a comparison period | [E-SETUP-293](/kb/rules/e-setup-3/#e-setup-293), [E-SETUP-302](/kb/rules/e-setup-3/#e-setup-302), [E-SETUP-326](/kb/rules/e-setup-3/#e-setup-326) |
| Digest account amounts and counts | balance differences across the fiscal year boundary | [E-SETUP-310](/kb/rules/e-setup-3/#e-setup-310) to [E-SETUP-316](/kb/rules/e-setup-3/#e-setup-316), [E-SETUP-334](/kb/rules/e-setup-3/#e-setup-334), [E-SETUP-335](/kb/rules/e-setup-3/#e-setup-335) |
| Digest order, invoice and quotation cards | company-currency totals and unbilled or unfulfilled shares | [E-SETUP-317](/kb/rules/e-setup-3/#e-setup-317) to [E-SETUP-323](/kb/rules/e-setup-3/#e-setup-323) |
| Change indicator | difference over previous value times 100, truncated | [E-SETUP-307](/kb/rules/e-setup-3/#e-setup-307), [E-SETUP-308](/kb/rules/e-setup-3/#e-setup-308) |
| Pegged currency rates | quotient of ratios, or a one-sided ratio | [E-SETUP-517](/kb/rules/e-setup-5/#e-setup-517) to [E-SETUP-519](/kb/rules/e-setup-5/#e-setup-519), [E-SETUP-524](/kb/rules/e-setup-5/#e-setup-524) |
| Batch quantity after deletion | sum of remaining ledger and bundle quantities | [E-SETUP-483](/kb/rules/e-setup-4/#e-setup-483), [E-SETUP-484](/kb/rules/e-setup-4/#e-setup-484) |

## Ledger postings

None. No rule in this package creates ledger entries. It only deletes them (transaction deletion, [E-SETUP-479](/kb/rules/e-setup-4/#e-setup-479); company deletion keeps records when ledger entries exist, [E-SETUP-261](/kb/rules/e-setup-2/#e-setup-261)).

## Validations by document

| Document | What is checked | Rules |
|---|---|---|
| Authorization Rule | approver present and not the restricted party; discount rule limits; subject by basis; duplicates | [E-SETUP-222](/kb/rules/e-setup-2/#e-setup-222) to [E-SETUP-226](/kb/rules/e-setup-2/#e-setup-226) |
| Brand, Item Group | one default row per company with matching links; no repeated tax template per category | [E-SETUP-227](/kb/rules/e-setup-2/#e-setup-227), [E-SETUP-387](/kb/rules/e-setup-3/#e-setup-387), [E-SETUP-388](/kb/rules/e-setup-3/#e-setup-388) |
| Company | see the creation flow; also commencement date on the form | [E-SETUP-147](/kb/rules/e-setup-2/#e-setup-147), [E-SETUP-192](/kb/rules/e-setup-2/#e-setup-192), [E-SETUP-230](/kb/rules/e-setup-2/#e-setup-230) to [E-SETUP-253](/kb/rules/e-setup-2/#e-setup-253) |
| Currency Exchange | positive rate, different currencies, buying or selling ticked | [E-SETUP-278](/kb/rules/e-setup-3/#e-setup-278) |
| Customer Group | name not a customer, party accounts, credit limits, price list, currencies, rename | [E-SETUP-279](/kb/rules/e-setup-3/#e-setup-279) to [E-SETUP-283](/kb/rules/e-setup-3/#e-setup-283) |
| Department | company fixed, parent a group of the same company | [E-SETUP-287](/kb/rules/e-setup-3/#e-setup-287) |
| Driver | licence dates; user and address follow employee and transporter | [E-SETUP-290](/kb/rules/e-setup-3/#e-setup-290) to [E-SETUP-292](/kb/rules/e-setup-3/#e-setup-292) |
| Email Digest | recipients are enabled system users | [E-SETUP-294](/kb/rules/e-setup-3/#e-setup-294) |
| Employee | name, status, department, dates, emails, user link, admin protection, reporting | [E-SETUP-338](/kb/rules/e-setup-3/#e-setup-338) to [E-SETUP-351](/kb/rules/e-setup-3/#e-setup-351) |
| Employee Group | no repeated employee | [E-SETUP-370](/kb/rules/e-setup-3/#e-setup-370) |
| Global Defaults | search index capability | [E-SETUP-371](/kb/rules/e-setup-3/#e-setup-371) |
| Holiday List | date range and duplicate dates | [E-SETUP-375](/kb/rules/e-setup-3/#e-setup-375), [E-SETUP-376](/kb/rules/e-setup-3/#e-setup-376), [E-SETUP-378](/kb/rules/e-setup-3/#e-setup-378), [E-SETUP-379](/kb/rules/e-setup-3/#e-setup-379) |
| Party Type | account type locked | [E-SETUP-392](/kb/rules/e-setup-4/#e-setup-392) |
| Sales Partner | route, targets, website address | [E-SETUP-394](/kb/rules/e-setup-4/#e-setup-394) to [E-SETUP-396](/kb/rules/e-setup-4/#e-setup-396) |
| Sales Person | targets, disabling with open business, one per employee | [E-SETUP-399](/kb/rules/e-setup-4/#e-setup-399) to [E-SETUP-401](/kb/rules/e-setup-4/#e-setup-401), [E-SETUP-411](/kb/rules/e-setup-4/#e-setup-411) |
| Supplier Group | accounts, currencies, tree deletion | [E-SETUP-407](/kb/rules/e-setup-4/#e-setup-407) to [E-SETUP-409](/kb/rules/e-setup-4/#e-setup-409) |
| Terms and Conditions | template syntax, allowed globals, applicable side | [E-SETUP-412](/kb/rules/e-setup-4/#e-setup-412), [E-SETUP-435](/kb/rules/e-setup-4/#e-setup-435), [E-SETUP-438](/kb/rules/e-setup-4/#e-setup-438) |
| Territory | targets and root | [E-SETUP-411](/kb/rules/e-setup-4/#e-setup-411), [E-SETUP-444](/kb/rules/e-setup-4/#e-setup-444), [E-SETUP-445](/kb/rules/e-setup-4/#e-setup-445) |
| Transaction Deletion Record | permission, types, company field, concurrency, import file | [E-SETUP-450](/kb/rules/e-setup-4/#e-setup-450) to [E-SETUP-456](/kb/rules/e-setup-4/#e-setup-456), [E-SETUP-465](/kb/rules/e-setup-4/#e-setup-465), [E-SETUP-495](/kb/rules/e-setup-4/#e-setup-495) |
| UOM and UOM Conversion Factor | disabled units, merge, factor value and uniqueness | [E-SETUP-497](/kb/rules/e-setup-4/#e-setup-497) to [E-SETUP-499](/kb/rules/e-setup-4/#e-setup-499) |
| Vehicle | insurance and carbon check dates | [E-SETUP-500](/kb/rules/e-setup-4/#e-setup-500) |

Form behaviour, including restrictions on lookups and roots, is in [E-SETUP-140](/kb/rules/e-setup-2/#e-setup-140) to [E-SETUP-183](/kb/rules/e-setup-2/#e-setup-183), [E-SETUP-212](/kb/rules/e-setup-2/#e-setup-212), [E-SETUP-418](/kb/rules/e-setup-4/#e-setup-418), [E-SETUP-423](/kb/rules/e-setup-4/#e-setup-423), [E-SETUP-425](/kb/rules/e-setup-4/#e-setup-425), [E-SETUP-428](/kb/rules/e-setup-4/#e-setup-428) to [E-SETUP-432](/kb/rules/e-setup-4/#e-setup-432), [E-SETUP-488](/kb/rules/e-setup-4/#e-setup-488) to [E-SETUP-492](/kb/rules/e-setup-4/#e-setup-492) and [E-SETUP-529](/kb/rules/e-setup-5/#e-setup-529). Tree records also refuse a parent that would make a loop ([E-SETUP-419](/kb/rules/e-setup-4/#e-setup-419)). An implementer should decide which of them to enforce on the server.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `enable_perpetual_inventory` | stock accounts required and filled; cannot be turned off once stock exists | [E-SETUP-152](/kb/rules/e-setup-2/#e-setup-152), [E-SETUP-247](/kb/rules/e-setup-2/#e-setup-247), [E-SETUP-254](/kb/rules/e-setup-2/#e-setup-254) |
| Company `enable_item_wise_inventory_account` | locked by stock history | [E-SETUP-232](/kb/rules/e-setup-2/#e-setup-232) |
| Company `valuation_method` | locked when stock of items without their own method exists | [E-SETUP-231](/kb/rules/e-setup-2/#e-setup-231) |
| Company `enable_provisional_accounting_for_non_stock_items` | needs a provisional account; shows the field on Purchase Receipt | [E-SETUP-248](/kb/rules/e-setup-2/#e-setup-248), [E-SETUP-249](/kb/rules/e-setup-2/#e-setup-249), [E-SETUP-263](/kb/rules/e-setup-2/#e-setup-263) |
| Company `accounts_frozen_till_date` | cannot change while reposting is pending up to that date | [E-SETUP-253](/kb/rules/e-setup-2/#e-setup-253) |
| Selling Settings `sales_update_frequency` | when the month total is refreshed | [E-SETUP-266](/kb/rules/e-setup-3/#e-setup-266), [E-SETUP-269](/kb/rules/e-setup-3/#e-setup-269), [E-SETUP-270](/kb/rules/e-setup-3/#e-setup-270) |
| Currency exchange stale limit and service switches | which stored or fetched rate is used; stale rates are allowed by default, otherwise the age limit defaults to 1 day | [E-SETUP-520](/kb/rules/e-setup-5/#e-setup-520), [E-SETUP-522](/kb/rules/e-setup-5/#e-setup-522), [E-SETUP-523](/kb/rules/e-setup-5/#e-setup-523) |
| Global Defaults `disable_rounded_total`, `disable_in_words` | hide fields on transactions | [E-SETUP-373](/kb/rules/e-setup-3/#e-setup-373), [E-SETUP-374](/kb/rules/e-setup-3/#e-setup-374) |
| Global Defaults `default_company`, `default_currency`, `country`, `hide_currency_symbol` | become system defaults | [E-SETUP-205](/kb/rules/e-setup-2/#e-setup-205), [E-SETUP-372](/kb/rules/e-setup-3/#e-setup-372) |
| Global Defaults `enable_item_search_index` | needs a capable database library | [E-SETUP-371](/kb/rules/e-setup-3/#e-setup-371) |
| Global Defaults `use_posting_datetime_for_naming_documents` | naming uses posting time | [E-SETUP-053](/kb/rules/e-setup-1/#e-setup-053) |
| Employee `create_user_permission`, `create_user_automatically` | user permissions and automatic login | [E-SETUP-351](/kb/rules/e-setup-3/#e-setup-351), [E-SETUP-352](/kb/rules/e-setup-3/#e-setup-352), [E-SETUP-354](/kb/rules/e-setup-3/#e-setup-354) |
| Email Digest content switches | which blocks and cards are sent | [E-SETUP-034](/kb/rules/e-setup-1/#e-setup-034) to [E-SETUP-036](/kb/rules/e-setup-1/#e-setup-036), [E-SETUP-299](/kb/rules/e-setup-3/#e-setup-299) |
| Selling and Accounts settings section toggles | visibility of optional sections | [E-SETUP-515](/kb/rules/e-setup-5/#e-setup-515) |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Company monthly sales and annual history | daily maintenance | [E-SETUP-267](/kb/rules/e-setup-3/#e-setup-267) to [E-SETUP-270](/kb/rules/e-setup-3/#e-setup-270) |
| Email digests | daily maintenance | [E-SETUP-326](/kb/rules/e-setup-3/#e-setup-326), [E-SETUP-329](/kb/rules/e-setup-3/#e-setup-329) |
| Transaction deletion tasks | long queue after commit, or immediately in single-transaction mode | [E-SETUP-467](/kb/rules/e-setup-4/#e-setup-467), [E-SETUP-480](/kb/rules/e-setup-4/#e-setup-480) |

Permission rules for the Customer role on Territory are also adjusted after each migration ([E-SETUP-446](/kb/rules/e-setup-4/#e-setup-446)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `company.company.Company.check_if_transactions_exist` | Whether a company already has transactions | [E-SETUP-191](/kb/rules/e-setup-2/#e-setup-191) |
| `company.company.Company.create_default_tax_template` | Manual creation of default tax templates | [E-SETUP-192](/kb/rules/e-setup-2/#e-setup-192) |
| `company.company.get_children` | Company tree listing | [E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193) |
| `company.company.add_node` | Adding a company from the tree view | [E-SETUP-194](/kb/rules/e-setup-2/#e-setup-194) |
| `company.company.get_default_company_address` | Default address of a company | [E-SETUP-195](/kb/rules/e-setup-2/#e-setup-195) |
| `company.company.get_billing_shipping_address` | Billing and shipping addresses for buying documents | [E-SETUP-196](/kb/rules/e-setup-2/#e-setup-196) |
| `company.company.create_transaction_deletion_request` | Requesting deletion of all transactions of a company | [E-SETUP-493](/kb/rules/e-setup-4/#e-setup-493) |
| `department.department.get_children` | Department tree listing | [E-SETUP-197](/kb/rules/e-setup-2/#e-setup-197) |
| `department.department.add_node` | Adding a department from the tree view | [E-SETUP-198](/kb/rules/e-setup-2/#e-setup-198) |
| `email_digest.email_digest.EmailDigest.send` | Manual sending of a digest | [E-SETUP-199](/kb/rules/e-setup-2/#e-setup-199) |
| `email_digest.email_digest.get_digest_msg` | Preview of a digest | [E-SETUP-200](/kb/rules/e-setup-2/#e-setup-200) |
| `employee.employee.deactivate_sales_person` | Disable the sales person of a relieved employee | [E-SETUP-201](/kb/rules/e-setup-2/#e-setup-201) |
| `employee.employee.create_user` | Creating a user from an employee | [E-SETUP-202](/kb/rules/e-setup-2/#e-setup-202) |
| `employee.employee.get_children` | Employee tree listing | [E-SETUP-203](/kb/rules/e-setup-2/#e-setup-203) |
| `employee.employee.get_contact_details` | Contact details of an employee | [E-SETUP-204](/kb/rules/e-setup-2/#e-setup-204) |
| `global_defaults.global_defaults.GlobalDefaults.get_defaults` | Reading the effective defaults | [E-SETUP-205](/kb/rules/e-setup-2/#e-setup-205) |
| `holiday_list.holiday_list.HolidayList.get_weekly_off_dates` | Adding weekly off days | [E-SETUP-380](/kb/rules/e-setup-3/#e-setup-380) |
| `holiday_list.holiday_list.HolidayList.get_supported_countries` | Countries offered for public holidays | [E-SETUP-381](/kb/rules/e-setup-3/#e-setup-381) |
| `holiday_list.holiday_list.HolidayList.get_local_holidays` | Importing public holidays | [E-SETUP-420](/kb/rules/e-setup-4/#e-setup-420) |
| `holiday_list.holiday_list.HolidayList.clear_table` | Clearing a holiday list | [E-SETUP-207](/kb/rules/e-setup-2/#e-setup-207) |
| `holiday_list.holiday_list.get_events` | Holiday calendar events | [E-SETUP-422](/kb/rules/e-setup-4/#e-setup-422) |
| `party_type.party_type.get_party_type` | Party type search filtered by account | [E-SETUP-424](/kb/rules/e-setup-4/#e-setup-424) |
| `sales_partner.sales_partner.get_commission_rate` | Commission rate of a sales partner | [E-SETUP-426](/kb/rules/e-setup-4/#e-setup-426) |
| `sales_person.sales_person.get_commission_rate` | Commission rate of a sales person | [E-SETUP-427](/kb/rules/e-setup-4/#e-setup-427) |
| `terms_and_conditions.terms_and_conditions.get_terms_and_conditions` | Rendering terms for a transaction | [E-SETUP-433](/kb/rules/e-setup-4/#e-setup-433) |
| `transaction_deletion_record.transaction_deletion_record.get_protected_doctypes` | Protected types cannot be deleted | [E-SETUP-447](/kb/rules/e-setup-4/#e-setup-447) |
| `transaction_deletion_record.transaction_deletion_record.get_company_link_fields` | Company link fields of a type | [E-SETUP-448](/kb/rules/e-setup-4/#e-setup-448) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.generate_to_delete_list` | Generating the list to delete: candidate types | [E-SETUP-461](/kb/rules/e-setup-4/#e-setup-461) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.populate_doctype_details` | Details of a type added by hand | [E-SETUP-463](/kb/rules/e-setup-4/#e-setup-463) |
| `transaction_deletion_record.transaction_deletion_record.export_to_delete_template` | Exporting the list to delete | [E-SETUP-464](/kb/rules/e-setup-4/#e-setup-464) |
| `transaction_deletion_record.transaction_deletion_record.process_import_template` | Uploaded import file checks | [E-SETUP-495](/kb/rules/e-setup-4/#e-setup-495) |
| `transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.start_deletion_tasks` | Retrying a failed deletion | [E-SETUP-470](/kb/rules/e-setup-4/#e-setup-470) |
| `transaction_deletion_record.transaction_deletion_record.get_doctypes_to_be_ignored` | Standard exclusions from deletion | [E-SETUP-487](/kb/rules/e-setup-4/#e-setup-487) |
| `transaction_deletion_record.transaction_deletion_record.is_deletion_doc_running` | Company deletion guard while a deletion runs | [E-SETUP-496](/kb/rules/e-setup-4/#e-setup-496) |
| `utils.get_exchange_rate` | Exchange rate request checks | [E-SETUP-521](/kb/rules/e-setup-5/#e-setup-521) |

## India-specific behaviour

No rule in this package is marked India-specific. Two points matter to an Indian deployment: the field default of Global Defaults `default_currency` is INR ([E-SETUP-052](/kb/rules/e-setup-1/#e-setup-052)), and company setup runs the regional module named after the company's country ([E-SETUP-192](/kb/rules/e-setup-2/#e-setup-192), [E-SETUP-265](/kb/rules/e-setup-3/#e-setup-265)), whose content belongs to other packages.

## Reports and views

The package has no report definitions. These read-only views compute figures:

- Email digest cards answer how the company stands for the previous day, week or month ([E-SETUP-293](/kb/rules/e-setup-3/#e-setup-293), [E-SETUP-299](/kb/rules/e-setup-3/#e-setup-299) to [E-SETUP-328](/kb/rules/e-setup-3/#e-setup-328), [E-SETUP-334](/kb/rules/e-setup-3/#e-setup-334), [E-SETUP-335](/kb/rules/e-setup-3/#e-setup-335), preview [E-SETUP-200](/kb/rules/e-setup-2/#e-setup-200)).
- Company dashboard and timeline show sales against target and yearly activity ([E-SETUP-274](/kb/rules/e-setup-3/#e-setup-274) to [E-SETUP-276](/kb/rules/e-setup-3/#e-setup-276)).
- Trees list Company, Department and Employee ([E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193), [E-SETUP-197](/kb/rules/e-setup-2/#e-setup-197), [E-SETUP-203](/kb/rules/e-setup-2/#e-setup-203)).
- Sales Person totals and timeline ([E-SETUP-403](/kb/rules/e-setup-4/#e-setup-403), [E-SETUP-405](/kb/rules/e-setup-4/#e-setup-405), [E-SETUP-406](/kb/rules/e-setup-4/#e-setup-406)).
- Holiday calendar ([E-SETUP-422](/kb/rules/e-setup-4/#e-setup-422)) and the public partner list and page ([E-SETUP-397](/kb/rules/e-setup-4/#e-setup-397), [E-SETUP-398](/kb/rules/e-setup-4/#e-setup-398)).

Other shared lookups that other packages call: brand and item group defaults ([E-SETUP-228](/kb/rules/e-setup-2/#e-setup-228), [E-SETUP-391](/kb/rules/e-setup-4/#e-setup-391)), tree ancestors and descendants ([E-SETUP-284](/kb/rules/e-setup-3/#e-setup-284), [E-SETUP-390](/kb/rules/e-setup-4/#e-setup-390), [E-SETUP-410](/kb/rules/e-setup-4/#e-setup-410)), holiday checks ([E-SETUP-362](/kb/rules/e-setup-3/#e-setup-362), [E-SETUP-363](/kb/rules/e-setup-3/#e-setup-363), [E-SETUP-382](/kb/rules/e-setup-3/#e-setup-382), [E-SETUP-383](/kb/rules/e-setup-3/#e-setup-383)), employee contacts ([E-SETUP-361](/kb/rules/e-setup-3/#e-setup-361), [E-SETUP-364](/kb/rules/e-setup-3/#e-setup-364), [E-SETUP-365](/kb/rules/e-setup-3/#e-setup-365), [E-SETUP-369](/kb/rules/e-setup-3/#e-setup-369)), company addresses ([E-SETUP-195](/kb/rules/e-setup-2/#e-setup-195), [E-SETUP-196](/kb/rules/e-setup-2/#e-setup-196), [E-SETUP-229](/kb/rules/e-setup-2/#e-setup-229)) and terms defaults and rendering ([E-SETUP-433](/kb/rules/e-setup-4/#e-setup-433), [E-SETUP-439](/kb/rules/e-setup-4/#e-setup-439) to [E-SETUP-443](/kb/rules/e-setup-4/#e-setup-443)).

## Porting notes

- Terms templates are user-authored code run on the server. Reproduce the sandbox limits and the double permission check ([E-SETUP-433](/kb/rules/e-setup-4/#e-setup-433) to [E-SETUP-437](/kb/rules/e-setup-4/#e-setup-437)).
- Company setup is a chain of side effects after save; decide on transaction boundaries ([E-SETUP-240](/kb/rules/e-setup-2/#e-setup-240) to [E-SETUP-242](/kb/rules/e-setup-2/#e-setup-242)). Department creation skips tree maintenance and rebuilds afterwards ([E-SETUP-245](/kb/rules/e-setup-2/#e-setup-245)).
- Company deletion and transaction deletion remove rows directly, without document hooks or link checks ([E-SETUP-261](/kb/rules/e-setup-2/#e-setup-261), [E-SETUP-479](/kb/rules/e-setup-4/#e-setup-479)).
- Deletion locks are cache entries with a four hour life, so a long run can outlive them ([E-SETUP-185](/kb/rules/e-setup-2/#e-setup-185), [E-SETUP-459](/kb/rules/e-setup-4/#e-setup-459)).
- Authorisation rule uniqueness is a read before write with no database constraint ([E-SETUP-225](/kb/rules/e-setup-2/#e-setup-225)).
- The digest card cache appears never to hit ([E-SETUP-309](/kb/rules/e-setup-3/#e-setup-309)), and the billed and delivered percentages are unreachable ([E-SETUP-308](/kb/rules/e-setup-3/#e-setup-308), [E-SETUP-322](/kb/rules/e-setup-3/#e-setup-322)).
- Field visibility switches are stored as framework field property overrides ([E-SETUP-249](/kb/rules/e-setup-2/#e-setup-249), [E-SETUP-373](/kb/rules/e-setup-3/#e-setup-373), [E-SETUP-374](/kb/rules/e-setup-3/#e-setup-374)).
- The advance account fields of Company depend on a field that does not exist, so their mandatory condition never holds ([E-SETUP-122](/kb/rules/e-setup-2/#e-setup-122)).
- Deleting a supplier group or an employee can leave a gap in the tree positions ([E-SETUP-359](/kb/rules/e-setup-3/#e-setup-359), [E-SETUP-409](/kb/rules/e-setup-4/#e-setup-409)).
- The test support helpers are not business behaviour to port ([E-SETUP-526](/kb/rules/e-setup-5/#e-setup-526)).

## Open questions

- [E-SETUP-220](/kb/rules/e-setup-2/#e-setup-220): Whether accepting approvers of rules with thresholds above the document value from a different company scope is intended cannot be told from the code.
- [E-SETUP-221](/kb/rules/e-setup-2/#e-setup-221): No caller was found in the sources; whether another application uses this method is unknown.
- [E-SETUP-234](/kb/rules/e-setup-2/#e-setup-234): Whether the uniqueness comparison ignores letter case depends on the database collation.
- [E-SETUP-255](/kb/rules/e-setup-2/#e-setup-255): With several matching income accounts the one chosen depends on the default list ordering.
- [E-SETUP-288](/kb/rules/e-setup-3/#e-setup-288): For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup.
- [E-SETUP-309](/kb/rules/e-setup-3/#e-setup-309): Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping.
- [E-SETUP-200](/kb/rules/e-setup-2/#e-setup-200): Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested.
- [E-SETUP-519](/kb/rules/e-setup-5/#e-setup-519): The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency.
- Whether form-only checks have server counterparts elsewhere was not established for all of them ([E-SETUP-140](/kb/rules/e-setup-2/#e-setup-140) to [E-SETUP-183](/kb/rules/e-setup-2/#e-setup-183), [E-SETUP-418](/kb/rules/e-setup-4/#e-setup-418), [E-SETUP-423](/kb/rules/e-setup-4/#e-setup-423), [E-SETUP-425](/kb/rules/e-setup-4/#e-setup-425), [E-SETUP-428](/kb/rules/e-setup-4/#e-setup-428) to [E-SETUP-432](/kb/rules/e-setup-4/#e-setup-432), [E-SETUP-488](/kb/rules/e-setup-4/#e-setup-488) to [E-SETUP-492](/kb/rules/e-setup-4/#e-setup-492)).
- Changing an employee's linked user does not remove the previous user's permissions in the rules read ([E-SETUP-341](/kb/rules/e-setup-3/#e-setup-341), [E-SETUP-354](/kb/rules/e-setup-3/#e-setup-354)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-setup-1/) | E-SETUP-001 to E-SETUP-120 |
| [Part 2](/kb/rules/e-setup-2/) | E-SETUP-121 to E-SETUP-263 |
| [Part 3](/kb/rules/e-setup-3/) | E-SETUP-264 to E-SETUP-388 |
| [Part 4](/kb/rules/e-setup-4/) | E-SETUP-389 to E-SETUP-511 |
| [Part 5](/kb/rules/e-setup-5/) | E-SETUP-512 to E-SETUP-530 |
