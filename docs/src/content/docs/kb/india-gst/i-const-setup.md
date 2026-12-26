---
title: "GST constants, custom fields, setup and shared utilities"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 7
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (7,028 lines of logic in 39 files). **555 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **29 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Every rule reference is written in full, for example [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047).

## Purpose and scope

This package is the foundation of the Indian GST application. Other GST packages rely on it for:

- the vocabulary: states, party categories, registration formats, unit codes, port and currency lists, government reason codes;
- validation of GSTIN, PAN, postal code and document number;
- the extra fields added to the host ERP's documents, and the overrides of their behaviour;
- installation and removal;
- shared services: permission checks, background dispatch, portal health, API logging, print helpers;
- browser behaviour on forms, including estimated tax and e-Invoice and e-Waybill actions.

It creates no accounting or stock entries of its own.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Company Print Options | A label and value printed for a company | `print_label`, `print_value` | Child rows of Company (bank and registration details) | Child table; no submit | [I-CONST-SETUP-103](/kb/rules/i-const-setup-1/#i-const-setup-103), [I-CONST-SETUP-468](/kb/rules/i-const-setup-4/#i-const-setup-468) |
| GST Account | A company's tax accounts for one role | company, `account_type`, central, state, integrated accounts, optional two cess accounts | Child rows of GST Settings; links Company and Account | Child table; no submit | [I-CONST-SETUP-104](/kb/rules/i-const-setup-1/#i-const-setup-104) |
| GST UOM Map | ERP unit to government unit code | unique `uom`, `gst_uom` | Child rows of GST Settings; links UOM | Child table; no submit | [I-CONST-SETUP-105](/kb/rules/i-const-setup-1/#i-const-setup-105) |
| GSTR Import Log | State of one return download | registration, return type, classification, period, request id and time, flags | Found by registration, type, period and classification | Ordinary record, not submittable | [I-CONST-SETUP-106](/kb/rules/i-const-setup-1/#i-const-setup-106), [I-CONST-SETUP-107](/kb/rules/i-const-setup-1/#i-const-setup-107), [I-CONST-SETUP-111](/kb/rules/i-const-setup-1/#i-const-setup-111) |
| India Compliance Taxes and Charges | Estimated tax row on documents that have no native tax table | charge type, account, rate, amount, running total, GST tax type, per-item rates | Child of Stock Entry, Asset Movement, Subcontracting Order and Receipt | Child table; no submit | [I-CONST-SETUP-108](/kb/rules/i-const-setup-1/#i-const-setup-108), [I-CONST-SETUP-184](/kb/rules/i-const-setup-2/#i-const-setup-184) |
| State-wise e-Waybill Threshold | Intrastate waybill limit for a state | state, `intrastate_applicable`, `intrastate_threshold` | Child rows of GST Settings | Child table; no submit | [I-CONST-SETUP-109](/kb/rules/i-const-setup-1/#i-const-setup-109), [I-CONST-SETUP-534](/kb/rules/i-const-setup-5/#i-const-setup-534) |
| e-Invoice Applicable Company | Start date of e-invoicing for a company | company, `applicable_from` | Child rows of GST Settings | Child table; no submit | [I-CONST-SETUP-110](/kb/rules/i-const-setup-1/#i-const-setup-110), [I-CONST-SETUP-498](/kb/rules/i-const-setup-5/#i-const-setup-498) |

## Lifecycle and states

The package has no submittable document type of its own. The states it manages are on other records.

| State | Where | How it moves | Rules |
|---|---|---|---|
| e-Invoice and e-Waybill status | Sales and purchase documents and others that carry the fields | A failed generation is marked Auto-Retry when eligible, else Failed; a timer retries Auto-Retry records | [I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018), [I-CONST-SETUP-019](/kb/rules/i-const-setup-1/#i-const-setup-019), [I-CONST-SETUP-084](/kb/rules/i-const-setup-1/#i-const-setup-084), [I-CONST-SETUP-347](/kb/rules/i-const-setup-3/#i-const-setup-347), [I-CONST-SETUP-349](/kb/rules/i-const-setup-3/#i-const-setup-349), [I-CONST-SETUP-364](/kb/rules/i-const-setup-4/#i-const-setup-364), [I-CONST-SETUP-549](/kb/rules/i-const-setup-5/#i-const-setup-549) |
| Retry pending flag | GST Settings | Set on an eligible failure; reset by the retry job | [I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018), [I-CONST-SETUP-549](/kb/rules/i-const-setup-5/#i-const-setup-549) |
| Return download | GSTR Import Log | Recorded with a request id when queued; polled; then marked no data, cleared or deleted | [I-CONST-SETUP-112](/kb/rules/i-const-setup-1/#i-const-setup-112), [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547), [I-CONST-SETUP-548](/kb/rules/i-const-setup-5/#i-const-setup-548) |
| Download poll job | Scheduled job record | Started when a request id is saved; stopped when none remain | [I-CONST-SETUP-113](/kb/rules/i-const-setup-1/#i-const-setup-113), [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547) |
| Portal health | Shared expiring keys | Slow flag lasts 600 seconds; outage flag 60 seconds per API; in-flight calls are tracked | [I-CONST-SETUP-007](/kb/rules/i-const-setup-1/#i-const-setup-007) to [I-CONST-SETUP-010](/kb/rules/i-const-setup-1/#i-const-setup-010), [I-CONST-SETUP-550](/kb/rules/i-const-setup-5/#i-const-setup-550) |
| Generation outcome | e-Invoice and e-Waybill status | Not Applicable when portal rules exclude the document; Failed on a validation, missing-mandatory or unexpected error (the last is raised again) | [I-CONST-SETUP-084](/kb/rules/i-const-setup-1/#i-const-setup-084) |
| Post-submit edits | Address and transport fields | Allowed on selected fields after submission | [I-CONST-SETUP-141](/kb/rules/i-const-setup-2/#i-const-setup-141), [I-CONST-SETUP-142](/kb/rules/i-const-setup-2/#i-const-setup-142) |

## Main flows

### Installation and removal

1. Installing the app runs GST setup after audit and income tax setup: fields, accounting dimensions, property setters, the India address template and the reconciliation email ([I-CONST-SETUP-120](/kb/rules/i-const-setup-1/#i-const-setup-120), [I-CONST-SETUP-124](/kb/rules/i-const-setup-2/#i-const-setup-124), [I-CONST-SETUP-125](/kb/rules/i-const-setup-2/#i-const-setup-125)).
2. Field groups are merged and created; existing custom fields are updated ([I-CONST-SETUP-121](/kb/rules/i-const-setup-2/#i-const-setup-121)). Fields for hrms, education and healthcare are added only when those apps are installed, at install time or later ([I-CONST-SETUP-122](/kb/rules/i-const-setup-2/#i-const-setup-122)).
3. Defaults are written over whatever was there ([I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129) to [I-CONST-SETUP-131](/kb/rules/i-const-setup-2/#i-const-setup-131)), some fields are hidden ([I-CONST-SETUP-132](/kb/rules/i-const-setup-2/#i-const-setup-132)), units are mapped ([I-CONST-SETUP-133](/kb/rules/i-const-setup-2/#i-const-setup-133)), automatic item tax additions are turned off ([I-CONST-SETUP-134](/kb/rules/i-const-setup-2/#i-const-setup-134)) and a print format default is chosen ([I-CONST-SETUP-135](/kb/rules/i-const-setup-2/#i-const-setup-135)).
4. HSN codes are loaded only if none exist ([I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127)); HSN is added to item variant fields ([I-CONST-SETUP-128](/kb/rules/i-const-setup-2/#i-const-setup-128)). An upgrade or install patch can instead rebuild the HSN master, keeping used and seeded codes and padding short codes ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553)).
5. After setup the account page role is configured when the site supplies `ic_api_secret`, and post-install patches run only if an Indian company exists ([I-CONST-SETUP-120](/kb/rules/i-const-setup-1/#i-const-setup-120)); one of them adjusts settings from past data ([I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129)). Field definitions are applied again on later migrations, but default-only property overrides are not ([I-CONST-SETUP-121](/kb/rules/i-const-setup-2/#i-const-setup-121), [I-CONST-SETUP-136](/kb/rules/i-const-setup-2/#i-const-setup-136)).
6. Uninstalling deletes the fields, overrides, dimension fields and variant entries ([I-CONST-SETUP-145](/kb/rules/i-const-setup-2/#i-const-setup-145) to [I-CONST-SETUP-148](/kb/rules/i-const-setup-2/#i-const-setup-148)).

### Saving a party or an address

1. Normalise the GSTIN and check length, check character and, for operators, the collector format ([I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027) to [I-CONST-SETUP-029](/kb/rules/i-const-setup-1/#i-const-setup-029)).
2. Decide the category, asking the registration service when allowed, then validate category against the identifier ([I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542), [I-CONST-SETUP-032](/kb/rules/i-const-setup-1/#i-const-setup-032), [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033), [I-CONST-SETUP-037](/kb/rules/i-const-setup-1/#i-const-setup-037), [I-CONST-SETUP-038](/kb/rules/i-const-setup-1/#i-const-setup-038)).
3. For parties, derive or check the PAN ([I-CONST-SETUP-543](/kb/rules/i-const-setup-5/#i-const-setup-543)). For addresses, check country, state, state code and postal code ([I-CONST-SETUP-544](/kb/rules/i-const-setup-5/#i-const-setup-544)).
4. On an address change, fill in linked unregistered customers and suppliers, but only those with no PAN or with the PAN contained in the address registration ([I-CONST-SETUP-545](/kb/rules/i-const-setup-5/#i-const-setup-545)).
5. When a registration changes, offer to copy it to other records that held the old one ([I-CONST-SETUP-546](/kb/rules/i-const-setup-5/#i-const-setup-546), [I-CONST-SETUP-458](/kb/rules/i-const-setup-4/#i-const-setup-458)).

### Running a portal action

1. A request that is not AJAX, or that arrives while the portal is busy, queues the action after commit; otherwise it runs after the response is sent ([I-CONST-SETUP-006](/kb/rules/i-const-setup-1/#i-const-setup-006), [I-CONST-SETUP-012](/kb/rules/i-const-setup-1/#i-const-setup-012), [I-CONST-SETUP-013](/kb/rules/i-const-setup-1/#i-const-setup-013)).
2. An error is logged, the record reloaded and the user alerted ([I-CONST-SETUP-014](/kb/rules/i-const-setup-1/#i-const-setup-014), [I-CONST-SETUP-076](/kb/rules/i-const-setup-1/#i-const-setup-076)).
3. The updated record reaches the open form in the reply or through a realtime event ([I-CONST-SETUP-015](/kb/rules/i-const-setup-1/#i-const-setup-015) to [I-CONST-SETUP-017](/kb/rules/i-const-setup-1/#i-const-setup-017), [I-CONST-SETUP-507](/kb/rules/i-const-setup-5/#i-const-setup-507)).
4. A generation failure rolls back and stores a status ([I-CONST-SETUP-084](/kb/rules/i-const-setup-1/#i-const-setup-084), [I-CONST-SETUP-019](/kb/rules/i-const-setup-1/#i-const-setup-019)). Portal server errors, gateway timeouts and account limit errors instead follow the retry decision and generation returns without raising ([I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018), [I-CONST-SETUP-019](/kb/rules/i-const-setup-1/#i-const-setup-019)).

### Downloading returns

1. Record the attempt on the import log; a request id starts the poll job ([I-CONST-SETUP-111](/kb/rules/i-const-setup-1/#i-const-setup-111) to [I-CONST-SETUP-113](/kb/rules/i-const-setup-1/#i-const-setup-113)).
2. Every five minutes queue one job per pending log, and stop the poll job when none remain ([I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547), [I-CONST-SETUP-113](/kb/rules/i-const-setup-1/#i-const-setup-113)).
3. Each job downloads and either waits, records no data, deletes the log on error or completes ([I-CONST-SETUP-548](/kb/rules/i-const-setup-5/#i-const-setup-548)).

### Estimated tax on goods movement documents

1. Set up filters and load the tax template and item rates ([I-CONST-SETUP-486](/kb/rules/i-const-setup-5/#i-const-setup-486) to [I-CONST-SETUP-489](/kb/rules/i-const-setup-5/#i-const-setup-489)).
2. Compute line taxable values ([I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490), [I-CONST-SETUP-494](/kb/rules/i-const-setup-5/#i-const-setup-494)).
3. Compute tax rows and totals in the browser ([I-CONST-SETUP-492](/kb/rules/i-const-setup-5/#i-const-setup-492)). Stock Entry and subcontracting line values are refreshed only on quantity or item changes ([I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490)); asset values come from the asset record ([I-CONST-SETUP-494](/kb/rules/i-const-setup-5/#i-const-setup-494)).
4. Stock returns and subcontracting receipts collect their source references ([I-CONST-SETUP-496](/kb/rules/i-const-setup-5/#i-const-setup-496), [I-CONST-SETUP-497](/kb/rules/i-const-setup-5/#i-const-setup-497)). The stock fetch button adds at most 20 matching sends.

### e-Invoice and e-Waybill from a form

1. Test applicability ([I-CONST-SETUP-498](/kb/rules/i-const-setup-5/#i-const-setup-498), [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499), [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510) to [I-CONST-SETUP-513](/kb/rules/i-const-setup-5/#i-const-setup-513)).
2. Show the actions that the state and permissions allow ([I-CONST-SETUP-501](/kb/rules/i-const-setup-5/#i-const-setup-501), [I-CONST-SETUP-502](/kb/rules/i-const-setup-5/#i-const-setup-502), [I-CONST-SETUP-514](/kb/rules/i-const-setup-5/#i-const-setup-514) to [I-CONST-SETUP-516](/kb/rules/i-const-setup-5/#i-const-setup-516)).
3. Generate, look up or record a number ([I-CONST-SETUP-503](/kb/rules/i-const-setup-5/#i-const-setup-503), [I-CONST-SETUP-517](/kb/rules/i-const-setup-5/#i-const-setup-517) to [I-CONST-SETUP-524](/kb/rules/i-const-setup-5/#i-const-setup-524)).
4. Update vehicle or transporter, or extend validity ([I-CONST-SETUP-527](/kb/rules/i-const-setup-5/#i-const-setup-527) to [I-CONST-SETUP-533](/kb/rules/i-const-setup-5/#i-const-setup-533)).
5. On cancelling the document, deal with the invoice reference first, then the waybill ([I-CONST-SETUP-504](/kb/rules/i-const-setup-5/#i-const-setup-504) to [I-CONST-SETUP-506](/kb/rules/i-const-setup-5/#i-const-setup-506), [I-CONST-SETUP-525](/kb/rules/i-const-setup-5/#i-const-setup-525), [I-CONST-SETUP-526](/kb/rules/i-const-setup-5/#i-const-setup-526)).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| GSTIN check character | Weighted base-36 sum, weights alternating 1 and 2 | [I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028) (browser variant [I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459)) |
| PAN from GSTIN | Characters after the state code, up to index 12, if PAN shaped | [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034) |
| Postal code against state | First three digits within the state's ranges | [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035), [I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036) |
| Place of supply | Depends on sales, purchase or movement document | [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044) to [I-CONST-SETUP-046](/kb/rules/i-const-setup-1/#i-const-setup-046) |
| Overseas, foreign, import scope | Category plus place 96; goods versus services by HSN prefix 99 | [I-CONST-SETUP-039](/kb/rules/i-const-setup-1/#i-const-setup-039), [I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041) |
| Interstate test | Source state code against place of supply; SEZ always interstate | [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097) |
| Printed tax breakup | Group by HSN and rate, sum rounded line values | [I-CONST-SETUP-098](/kb/rules/i-const-setup-1/#i-const-setup-098) to [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102) |
| Date ranges and periods | Framework spans, fiscal year spans, MMYYYY sequences | [I-CONST-SETUP-062](/kb/rules/i-const-setup-1/#i-const-setup-062) to [I-CONST-SETUP-064](/kb/rules/i-const-setup-1/#i-const-setup-064), [I-CONST-SETUP-070](/kb/rules/i-const-setup-1/#i-const-setup-070) to [I-CONST-SETUP-072](/kb/rules/i-const-setup-1/#i-const-setup-072) |
| Time zones | India time to and from site time | [I-CONST-SETUP-053](/kb/rules/i-const-setup-1/#i-const-setup-053), [I-CONST-SETUP-054](/kb/rules/i-const-setup-1/#i-const-setup-054) |
| Nested data merge | Concatenate lists, add numbers, keep old over null | [I-CONST-SETUP-065](/kb/rules/i-const-setup-1/#i-const-setup-065) |
| Template rate per account | Halve for intrastate accounts, negate for reversing roles | [I-CONST-SETUP-471](/kb/rules/i-const-setup-4/#i-const-setup-471), [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472) |
| Browser rounding and estimated totals | Selected rounding method; whole-unit rounding for chosen accounts | [I-CONST-SETUP-491](/kb/rules/i-const-setup-5/#i-const-setup-491), [I-CONST-SETUP-492](/kb/rules/i-const-setup-5/#i-const-setup-492) |
| Claim period options and deadline | Months in range plus Deferred | [I-CONST-SETUP-485](/kb/rules/i-const-setup-5/#i-const-setup-485) |
| Movement and asset taxable value | Quantity times rate, rounded, plus any additional value; or the asset's depreciated value | [I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490), [I-CONST-SETUP-494](/kb/rules/i-const-setup-5/#i-const-setup-494) |
| Waybill extension window | Eight hours either side of expiry | [I-CONST-SETUP-531](/kb/rules/i-const-setup-5/#i-const-setup-531) |
| Waybill address reminder threshold | Interstate global limit or per-state intrastate limit against the absolute grand total | [I-CONST-SETUP-534](/kb/rules/i-const-setup-5/#i-const-setup-534) |

## Ledger postings

| Posting | Status |
|---|---|
| General, stock, payment or tax ledger entries | None are created by this package. |

It only prepares the data that posting code elsewhere uses: account roles ([I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) to [I-CONST-SETUP-052](/kb/rules/i-const-setup-1/#i-const-setup-052)), tax component of each account ([I-CONST-SETUP-051](/kb/rules/i-const-setup-1/#i-const-setup-051)), extra journal entry types ([I-CONST-SETUP-144](/kb/rules/i-const-setup-2/#i-const-setup-144)) and fields such as `company_gstin` on Journal Entry ([I-CONST-SETUP-262](/kb/rules/i-const-setup-3/#i-const-setup-262)) and `gst_tax_type` on Journal Entry Account ([I-CONST-SETUP-315](/kb/rules/i-const-setup-3/#i-const-setup-315)).

## Validations by document

| Document or input | Checks | Rules |
|---|---|---|
| Company, Customer, Supplier, Address | GSTIN length, check character, format per category | [I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027) to [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033), [I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542) |
| Company, Customer, Supplier | PAN format | [I-CONST-SETUP-543](/kb/rules/i-const-setup-5/#i-const-setup-543), [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461) |
| Address | Country against category, state, state code prefix, postal code | [I-CONST-SETUP-544](/kb/rules/i-const-setup-5/#i-const-setup-544), [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035), [I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036), [I-CONST-SETUP-138](/kb/rules/i-const-setup-2/#i-const-setup-138) |
| Parties | Duplicate PAN or GSTIN warning only, never blocking | [I-CONST-SETUP-081](/kb/rules/i-const-setup-1/#i-const-setup-081) to [I-CONST-SETUP-083](/kb/rules/i-const-setup-1/#i-const-setup-083) |
| Transporter | Registration or transporter id | [I-CONST-SETUP-467](/kb/rules/i-const-setup-4/#i-const-setup-467) |
| Transaction numbers | At most 16 characters, limited character set. Sales Invoice is refused; Purchase Invoice only warns, and only for reverse charge without a supplier registration; other custom documents warn. The browser gate is stricter on the first character. Portal generation also needs a permitted document status | [I-CONST-SETUP-069](/kb/rules/i-const-setup-1/#i-const-setup-069), [I-CONST-SETUP-500](/kb/rules/i-const-setup-5/#i-const-setup-500), [I-CONST-SETUP-551](/kb/rules/i-const-setup-5/#i-const-setup-551) |
| Purchase Invoice, Subcontracting Receipt | Supplier reference required by setting | [I-CONST-SETUP-137](/kb/rules/i-const-setup-2/#i-const-setup-137) |
| Purchase Invoice (form) | HSN on import lines; reverse charge locking; claim period | [I-CONST-SETUP-479](/kb/rules/i-const-setup-4/#i-const-setup-479) to [I-CONST-SETUP-481](/kb/rules/i-const-setup-5/#i-const-setup-481) |
| Item | HSN required for sales items when validation is on | [I-CONST-SETUP-319](/kb/rules/i-const-setup-3/#i-const-setup-319), [I-CONST-SETUP-470](/kb/rules/i-const-setup-4/#i-const-setup-470) |
| Journal Entry, Expense Claim (form) | Company GSTIN required when a GST account is used | [I-CONST-SETUP-474](/kb/rules/i-const-setup-4/#i-const-setup-474), [I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475) |
| Company filing scope | Registration must belong to the company and the user must have access | [I-CONST-SETUP-022](/kb/rules/i-const-setup-1/#i-const-setup-022) to [I-CONST-SETUP-025](/kb/rules/i-const-setup-1/#i-const-setup-025), [I-CONST-SETUP-078](/kb/rules/i-const-setup-1/#i-const-setup-078), [I-CONST-SETUP-079](/kb/rules/i-const-setup-1/#i-const-setup-079) |
| Country code | Exactly two characters for foreign countries (foreign documents and overseas reverse charge self-invoices) | [I-CONST-SETUP-061](/kb/rules/i-const-setup-1/#i-const-setup-061) |
| Goods movement | When identical registrations are allowed | [I-CONST-SETUP-075](/kb/rules/i-const-setup-1/#i-const-setup-075) |
| e-Invoice and e-Waybill (form) | Eligibility, number format, required dialog values | [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499), [I-CONST-SETUP-500](/kb/rules/i-const-setup-5/#i-const-setup-500), [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510) to [I-CONST-SETUP-513](/kb/rules/i-const-setup-5/#i-const-setup-513) |
| Portal calls | Refuse when unavailable | [I-CONST-SETUP-011](/kb/rules/i-const-setup-1/#i-const-setup-011) |

## Configuration switches

| Setting (GST Settings unless stated) | Effect | Rules |
|---|---|---|
| `enable_api`, `api_secret`, `sandbox_mode`, `autofill_party_info` | Whether services run and party details are filled | [I-CONST-SETUP-057](/kb/rules/i-const-setup-1/#i-const-setup-057), [I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542) |
| `api_secret` changed on save | Clears the shared account login session and sets the promotion flag | [I-CONST-SETUP-116](/kb/rules/i-const-setup-1/#i-const-setup-116) |
| `enable_e_waybill_from_asset_movement`, `enable_api` | Asset Movement waybill actions and company address filling | [I-CONST-SETUP-493](/kb/rules/i-const-setup-5/#i-const-setup-493), [I-CONST-SETUP-513](/kb/rules/i-const-setup-5/#i-const-setup-513) |
| `validate_gstin_status` | Status refresh and transporter checks | [I-CONST-SETUP-463](/kb/rules/i-const-setup-4/#i-const-setup-463), [I-CONST-SETUP-467](/kb/rules/i-const-setup-4/#i-const-setup-467) |
| `enable_retry_einv_ewb_generation` | Automatic retry of failed generation | [I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018), [I-CONST-SETUP-549](/kb/rules/i-const-setup-5/#i-const-setup-549) |
| `enable_e_invoice`, `e_invoice_applicable_from`, per-company list, `e_invoice_from_pi_applicable_from` | e-Invoice applicability | [I-CONST-SETUP-498](/kb/rules/i-const-setup-5/#i-const-setup-498), [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499) |
| `nil_exempt_e_invoice_treatment` | Whether invoices without taxable lines qualify | [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499) |
| `enable_e_waybill` and per-type switches | Waybill availability by document type | [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510) to [I-CONST-SETUP-513](/kb/rules/i-const-setup-5/#i-const-setup-513) |
| `e_waybill_threshold`, intrastate table | Missing address reminders | [I-CONST-SETUP-534](/kb/rules/i-const-setup-5/#i-const-setup-534), [I-CONST-SETUP-535](/kb/rules/i-const-setup-5/#i-const-setup-535) |
| `auto_cancel_e_invoice`, `auto_cancel_e_waybill`, default reasons | Cancellation with or without a dialog | [I-CONST-SETUP-504](/kb/rules/i-const-setup-5/#i-const-setup-504), [I-CONST-SETUP-505](/kb/rules/i-const-setup-5/#i-const-setup-505), [I-CONST-SETUP-525](/kb/rules/i-const-setup-5/#i-const-setup-525), [I-CONST-SETUP-526](/kb/rules/i-const-setup-5/#i-const-setup-526) |
| `fetch_e_waybill_data` | Default of the data update checkbox | [I-CONST-SETUP-529](/kb/rules/i-const-setup-5/#i-const-setup-529), [I-CONST-SETUP-533](/kb/rules/i-const-setup-5/#i-const-setup-533) |
| `validate_hsn_code`, `min_hsn_digits` | Allowed HSN lengths and requirement | [I-CONST-SETUP-042](/kb/rules/i-const-setup-1/#i-const-setup-042), [I-CONST-SETUP-043](/kb/rules/i-const-setup-1/#i-const-setup-043), [I-CONST-SETUP-319](/kb/rules/i-const-setup-3/#i-const-setup-319), [I-CONST-SETUP-470](/kb/rules/i-const-setup-4/#i-const-setup-470) |
| `hsn_wise_tax_breakup` | Grouping of printed tax breakup | [I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099) |
| `enable_reverse_charge_in_sales` | Whether missing sales reverse charge accounts are tolerated | [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) |
| `require_supplier_invoice_no` | Supplier reference requirement | [I-CONST-SETUP-137](/kb/rules/i-const-setup-2/#i-const-setup-137) |
| `round_off_gst_values` | Whole-unit rounding of estimated taxes | [I-CONST-SETUP-487](/kb/rules/i-const-setup-5/#i-const-setup-487) |
| `enable_overseas_transactions` | Import category reminder | [I-CONST-SETUP-460](/kb/rules/i-const-setup-4/#i-const-setup-460) |
| `enable_sales_through_ecommerce_operators` | E-commerce fields shown | [I-CONST-SETUP-248](/kb/rules/i-const-setup-3/#i-const-setup-248), [I-CONST-SETUP-249](/kb/rules/i-const-setup-3/#i-const-setup-249) |
| `gst_uom_map` | Overrides unit mapping | [I-CONST-SETUP-058](/kb/rules/i-const-setup-1/#i-const-setup-058) |
| Accounts Settings `determine_address_tax_category_from` | Billing or shipping basis | [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044), [I-CONST-SETUP-134](/kb/rules/i-const-setup-2/#i-const-setup-134), [I-CONST-SETUP-139](/kb/rules/i-const-setup-2/#i-const-setup-139) |
| Accounts Settings `enable_accounting_dimensions` | Visibility of dimension sections | [I-CONST-SETUP-123](/kb/rules/i-const-setup-2/#i-const-setup-123) |
| System Settings rounding method, currency formats, week start | Rounding and date ranges | [I-CONST-SETUP-101](/kb/rules/i-const-setup-1/#i-const-setup-101), [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102), [I-CONST-SETUP-062](/kb/rules/i-const-setup-1/#i-const-setup-062) |

Installation overrides several metadata defaults, so a fresh site differs from the field definitions ([I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129) to [I-CONST-SETUP-131](/kb/rules/i-const-setup-2/#i-const-setup-131)).

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Poll queued return downloads | Every five minutes while requests are pending | [I-CONST-SETUP-113](/kb/rules/i-const-setup-1/#i-const-setup-113), [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547), [I-CONST-SETUP-548](/kb/rules/i-const-setup-5/#i-const-setup-548) |
| Retry failed generation | Every five minutes; skipped in sandbox. Retries Sales and Purchase Invoice e-Invoices, then Sales Invoice waybills | [I-CONST-SETUP-549](/kb/rules/i-const-setup-5/#i-const-setup-549) |
| Upgrade patches | Field re-creation, property overrides, HSN master repair | [I-CONST-SETUP-121](/kb/rules/i-const-setup-2/#i-const-setup-121), [I-CONST-SETUP-136](/kb/rules/i-const-setup-2/#i-const-setup-136), [I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553) |
| One-time reminders for Accounts Managers | Set by migrations, dismissed per user | [I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555) |
| Portal actions deferred from a request | After commit or after response | [I-CONST-SETUP-012](/kb/rules/i-const-setup-1/#i-const-setup-012) to [I-CONST-SETUP-014](/kb/rules/i-const-setup-1/#i-const-setup-014) |
| Bulk generation and transporter update | Queued on request | [I-CONST-SETUP-538](/kb/rules/i-const-setup-5/#i-const-setup-538), [I-CONST-SETUP-540](/kb/rules/i-const-setup-5/#i-const-setup-540) |

Event hooks: after install ([I-CONST-SETUP-120](/kb/rules/i-const-setup-1/#i-const-setup-120)), after another app installs ([I-CONST-SETUP-122](/kb/rules/i-const-setup-2/#i-const-setup-122)), Email Template rename and trash ([I-CONST-SETUP-126](/kb/rules/i-const-setup-2/#i-const-setup-126)), uninstall hooks ([I-CONST-SETUP-145](/kb/rules/i-const-setup-2/#i-const-setup-145)), party and address validate and update ([I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542) to [I-CONST-SETUP-546](/kb/rules/i-const-setup-5/#i-const-setup-546)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_gstin_list`, `get_party_for_gstin`, `get_party_contact_details` | Registrations, party and contact lookup with permission checks; the party lookup checks only type-level access and keeps disabled records | [I-CONST-SETUP-020](/kb/rules/i-const-setup-1/#i-const-setup-020), [I-CONST-SETUP-021](/kb/rules/i-const-setup-1/#i-const-setup-021), [I-CONST-SETUP-026](/kb/rules/i-const-setup-1/#i-const-setup-026), [I-CONST-SETUP-554](/kb/rules/i-const-setup-5/#i-const-setup-554) |
| `get_hsn_code_list` | HSN search; no permission check | [I-CONST-SETUP-043](/kb/rules/i-const-setup-1/#i-const-setup-043) |
| `get_all_gst_accounts` | All tax accounts of a company; no permission check | [I-CONST-SETUP-052](/kb/rules/i-const-setup-1/#i-const-setup-052) |
| `check_duplicate_party` | Duplicate warning | [I-CONST-SETUP-081](/kb/rules/i-const-setup-1/#i-const-setup-081) |
| `disable_item_tax_template_notification`, `disable_new_gst_category_notification` | Dismiss reminders for the current user | [I-CONST-SETUP-067](/kb/rules/i-const-setup-1/#i-const-setup-067), [I-CONST-SETUP-068](/kb/rules/i-const-setup-1/#i-const-setup-068), [I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555) |
| `get_api_secret`, `set_api_secret`, `get_auth_session`, `set_auth_session` | Account page credentials and session; page permission required | [I-CONST-SETUP-114](/kb/rules/i-const-setup-1/#i-const-setup-114) to [I-CONST-SETUP-118](/kb/rules/i-const-setup-1/#i-const-setup-118) |

The account page itself is loaded by [I-CONST-SETUP-119](/kb/rules/i-const-setup-1/#i-const-setup-119) and its access rule is [I-CONST-SETUP-080](/kb/rules/i-const-setup-1/#i-const-setup-080).

### Shared server services

| Service | Behaviour | Rules |
|---|---|---|
| API exchange log | Each portal call is queued as an Integration Request (not waiting for the caller's commit), with serialized payloads, and can be attached to a GSTR Action | [I-CONST-SETUP-086](/kb/rules/i-const-setup-1/#i-const-setup-086), [I-CONST-SETUP-087](/kb/rules/i-const-setup-1/#i-const-setup-087), [I-CONST-SETUP-088](/kb/rules/i-const-setup-1/#i-const-setup-088) |
| Portal log links | Adds reference links, and log types when the API is available, to document dashboards | [I-CONST-SETUP-073](/kb/rules/i-const-setup-1/#i-const-setup-073) |
| Movement helpers | Which lines and direction a movement has, and when both sides may share a registration | [I-CONST-SETUP-074](/kb/rules/i-const-setup-1/#i-const-setup-074), [I-CONST-SETUP-075](/kb/rules/i-const-setup-1/#i-const-setup-075) |
| Tax presence | Whether any tax row carries a GST component | [I-CONST-SETUP-085](/kb/rules/i-const-setup-1/#i-const-setup-085) |
| Display text | Join alternatives; keep tax abbreviations in title case | [I-CONST-SETUP-055](/kb/rules/i-const-setup-1/#i-const-setup-055), [I-CONST-SETUP-056](/kb/rules/i-const-setup-1/#i-const-setup-056) |
| Site JSON file | Read a JSON file from the site's public or private files, with a containment check | [I-CONST-SETUP-541](/kb/rules/i-const-setup-5/#i-const-setup-541) |

Methods of other packages called from the browser code here are described with their callers, for example `update_docs_with_previous_gstin` ([I-CONST-SETUP-458](/kb/rules/i-const-setup-4/#i-const-setup-458)), `mark_e_invoice_as_generated` ([I-CONST-SETUP-503](/kb/rules/i-const-setup-5/#i-const-setup-503)) and `generate_e_waybill` ([I-CONST-SETUP-517](/kb/rules/i-const-setup-5/#i-const-setup-517)).

## India-specific behaviour

### Vocabularies

- States and place of supply codes ([I-CONST-SETUP-001](/kb/rules/i-const-setup-1/#i-const-setup-001), [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002)).
- Registration grammars, including government, collector, deductor and overseas forms ([I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030), [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031)).
- Unit codes and their exchange with government systems ([I-CONST-SETUP-058](/kb/rules/i-const-setup-1/#i-const-setup-058) to [I-CONST-SETUP-060](/kb/rules/i-const-setup-1/#i-const-setup-060)).
- Party categories, supply types, filing and action codes, amendment sections ([I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149), [I-CONST-SETUP-150](/kb/rules/i-const-setup-2/#i-const-setup-150)).
- Reason codes, item limits (1000 for e-Invoice, 250 for waybill), the purchase e-invoicing start date constant 2026-12-15 and sandbox identities ([I-CONST-SETUP-151](/kb/rules/i-const-setup-2/#i-const-setup-151) to [I-CONST-SETUP-153](/kb/rules/i-const-setup-2/#i-const-setup-153)).
- Port codes ([I-CONST-SETUP-154](/kb/rules/i-const-setup-2/#i-const-setup-154) to [I-CONST-SETUP-169](/kb/rules/i-const-setup-2/#i-const-setup-169)) and currency names ([I-CONST-SETUP-170](/kb/rules/i-const-setup-2/#i-const-setup-170) to [I-CONST-SETUP-172](/kb/rules/i-const-setup-2/#i-const-setup-172)).
- Separate-GSTIN ship-to is on at once in sandbox and in production only from 31 December 2099 ([I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040)).

### Custom fields

The exact placement, type, defaults and display conditions of each field are in [I-CONST-SETUP-173](/kb/rules/i-const-setup-2/#i-const-setup-173) to [I-CONST-SETUP-457](/kb/rules/i-const-setup-4/#i-const-setup-457).

| Area | Rules |
|---|---|
| Subcontracting Order and Receipt, Stock Entry and Asset Movement: estimated tax sections, references | [I-CONST-SETUP-173](/kb/rules/i-const-setup-2/#i-const-setup-173) to [I-CONST-SETUP-196](/kb/rules/i-const-setup-2/#i-const-setup-196) |
| Asset Movement Item line fields | [I-CONST-SETUP-197](/kb/rules/i-const-setup-2/#i-const-setup-197) to [I-CONST-SETUP-222](/kb/rules/i-const-setup-2/#i-const-setup-222) |
| Company, Customer, Supplier, Address tax details and print options | [I-CONST-SETUP-223](/kb/rules/i-const-setup-2/#i-const-setup-223) to [I-CONST-SETUP-239](/kb/rules/i-const-setup-2/#i-const-setup-239), [I-CONST-SETUP-298](/kb/rules/i-const-setup-3/#i-const-setup-298) to [I-CONST-SETUP-305](/kb/rules/i-const-setup-3/#i-const-setup-305) |
| Header GSTIN, category, place of supply, e-commerce, export and shipping fields | [I-CONST-SETUP-240](/kb/rules/i-const-setup-2/#i-const-setup-240) to [I-CONST-SETUP-262](/kb/rules/i-const-setup-3/#i-const-setup-262) |
| Item line HSN, treatment, taxable value, rates and amounts | [I-CONST-SETUP-263](/kb/rules/i-const-setup-3/#i-const-setup-263) to [I-CONST-SETUP-284](/kb/rules/i-const-setup-3/#i-const-setup-284) |
| Invoice copy, tax type, credit claim, Bill of Entry and distribution fields | [I-CONST-SETUP-285](/kb/rules/i-const-setup-3/#i-const-setup-285) to [I-CONST-SETUP-297](/kb/rules/i-const-setup-3/#i-const-setup-297) |
| Payment Entry and Journal Entry | [I-CONST-SETUP-306](/kb/rules/i-const-setup-3/#i-const-setup-306) to [I-CONST-SETUP-315](/kb/rules/i-const-setup-3/#i-const-setup-315) |
| Tax Category, Item, Item Group, Item Tax Template, Expense Claim | [I-CONST-SETUP-316](/kb/rules/i-const-setup-3/#i-const-setup-316) to [I-CONST-SETUP-325](/kb/rules/i-const-setup-3/#i-const-setup-325) |
| Education and healthcare HSN fields | [I-CONST-SETUP-326](/kb/rules/i-const-setup-3/#i-const-setup-326) to [I-CONST-SETUP-332](/kb/rules/i-const-setup-3/#i-const-setup-332) |
| Reverse charge and out of scope flags and reasons | [I-CONST-SETUP-333](/kb/rules/i-const-setup-3/#i-const-setup-333) to [I-CONST-SETUP-345](/kb/rules/i-const-setup-3/#i-const-setup-345) |
| e-Invoice, waybill and transport fields, movement addresses | [I-CONST-SETUP-346](/kb/rules/i-const-setup-3/#i-const-setup-346) to [I-CONST-SETUP-457](/kb/rules/i-const-setup-4/#i-const-setup-457) |

Property overrides change address and item entry ([I-CONST-SETUP-138](/kb/rules/i-const-setup-2/#i-const-setup-138)), accounts settings ([I-CONST-SETUP-139](/kb/rules/i-const-setup-2/#i-const-setup-139)), receipt transport fields ([I-CONST-SETUP-140](/kb/rules/i-const-setup-2/#i-const-setup-140)), default formats ([I-CONST-SETUP-143](/kb/rules/i-const-setup-2/#i-const-setup-143)) and number series ([I-CONST-SETUP-144](/kb/rules/i-const-setup-2/#i-const-setup-144)).

### Browser behaviour

| Area | Rules |
|---|---|
| Registration and PAN entry, status, category guess, address defaults | [I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459) to [I-CONST-SETUP-467](/kb/rules/i-const-setup-4/#i-const-setup-467) |
| Company, naming warning, HSN, item tax template | [I-CONST-SETUP-468](/kb/rules/i-const-setup-4/#i-const-setup-468) to [I-CONST-SETUP-473](/kb/rules/i-const-setup-4/#i-const-setup-473) |
| Journal, payment and purchase forms, reconciliation | [I-CONST-SETUP-474](/kb/rules/i-const-setup-4/#i-const-setup-474) to [I-CONST-SETUP-483](/kb/rules/i-const-setup-5/#i-const-setup-483) |
| Sales warnings and claim periods | [I-CONST-SETUP-484](/kb/rules/i-const-setup-5/#i-const-setup-484), [I-CONST-SETUP-485](/kb/rules/i-const-setup-5/#i-const-setup-485) |
| Goods movement forms | [I-CONST-SETUP-486](/kb/rules/i-const-setup-5/#i-const-setup-486) to [I-CONST-SETUP-497](/kb/rules/i-const-setup-5/#i-const-setup-497) |
| e-Invoice actions | [I-CONST-SETUP-498](/kb/rules/i-const-setup-5/#i-const-setup-498) to [I-CONST-SETUP-505](/kb/rules/i-const-setup-5/#i-const-setup-505) |
| Waybill actions, dialogs and reminders | [I-CONST-SETUP-506](/kb/rules/i-const-setup-5/#i-const-setup-506) to [I-CONST-SETUP-536](/kb/rules/i-const-setup-5/#i-const-setup-536) |
| Sales Invoice list bulk actions | [I-CONST-SETUP-537](/kb/rules/i-const-setup-5/#i-const-setup-537) to [I-CONST-SETUP-540](/kb/rules/i-const-setup-5/#i-const-setup-540) |

Several of these checks exist only in the browser. A new design should decide which of them the server must enforce (for example [I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475) and [I-CONST-SETUP-480](/kb/rules/i-const-setup-4/#i-const-setup-480)).

## Reports

The package defines no reports. It supplies print-format helpers, registered for templates by [I-CONST-SETUP-552](/kb/rules/i-const-setup-5/#i-const-setup-552).

| Helper | Output | Rules |
|---|---|---|
| Item and total columns | Columns with a non-zero value, plus mandatory ones | [I-CONST-SETUP-095](/kb/rules/i-const-setup-1/#i-const-setup-095), [I-CONST-SETUP-096](/kb/rules/i-const-setup-1/#i-const-setup-096) |
| GST breakup | Taxable value and tax by HSN or item, with rate and amount per component | [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097) to [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102) |
| Waybill decoders, QR and barcode | Labels and encoded images | [I-CONST-SETUP-089](/kb/rules/i-const-setup-1/#i-const-setup-089) to [I-CONST-SETUP-094](/kb/rules/i-const-setup-1/#i-const-setup-094) |

## Porting notes

### Framework assumptions

- Custom fields, property setters, onload data, document versions and permission-filtered queries are host framework features ([I-CONST-SETUP-003](/kb/rules/i-const-setup-1/#i-const-setup-003) to [I-CONST-SETUP-005](/kb/rules/i-const-setup-1/#i-const-setup-005), [I-CONST-SETUP-121](/kb/rules/i-const-setup-2/#i-const-setup-121), [I-CONST-SETUP-136](/kb/rules/i-const-setup-2/#i-const-setup-136)).
- Background work depends on a queue with job deduplication, commit callbacks and post-response callbacks ([I-CONST-SETUP-012](/kb/rules/i-const-setup-1/#i-const-setup-012), [I-CONST-SETUP-013](/kb/rules/i-const-setup-1/#i-const-setup-013), [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547)).
- Portal health lives in a shared cache; the slow and outage flags are shared across sites ([I-CONST-SETUP-009](/kb/rules/i-const-setup-1/#i-const-setup-009), [I-CONST-SETUP-010](/kb/rules/i-const-setup-1/#i-const-setup-010)).
- Secrets are stored encrypted with a masked visible value ([I-CONST-SETUP-114](/kb/rules/i-const-setup-1/#i-const-setup-114), [I-CONST-SETUP-115](/kb/rules/i-const-setup-1/#i-const-setup-115)).
- The HSN seed file is a separate data dependency ([I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127), [I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553)).
- Journal and dropdown option lists are computed once at first import ([I-CONST-SETUP-144](/kb/rules/i-const-setup-2/#i-const-setup-144)).

### Concurrency and transaction hazards

- The action wrapper does not roll back after an error, so partial writes can be committed ([I-CONST-SETUP-014](/kb/rules/i-const-setup-1/#i-const-setup-014)).
- The API log job does not wait for the caller's transaction to commit ([I-CONST-SETUP-086](/kb/rules/i-const-setup-1/#i-const-setup-086)).
- The HSN repair renames records in committing batches; an interrupted run is partly applied and unused custom codes are lost ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553)).
- A return request that reports a non-queue error deletes its import log ([I-CONST-SETUP-548](/kb/rules/i-const-setup-5/#i-const-setup-548)).
- Waybill extension closes its dialog without waiting for the portal reply ([I-CONST-SETUP-533](/kb/rules/i-const-setup-5/#i-const-setup-533)).
- Large write mode may cross transaction boundaries ([I-CONST-SETUP-077](/kb/rules/i-const-setup-1/#i-const-setup-077)).
- The import log index is not unique, so concurrent creators can race ([I-CONST-SETUP-111](/kb/rules/i-const-setup-1/#i-const-setup-111)).
- Recovery rolls back and then commits on its own ([I-CONST-SETUP-084](/kb/rules/i-const-setup-1/#i-const-setup-084)).
- A failed quick entry fetch can leave a shared form class replaced ([I-CONST-SETUP-466](/kb/rules/i-const-setup-4/#i-const-setup-466)).
- Rounding account lists load asynchronously and can be stale ([I-CONST-SETUP-487](/kb/rules/i-const-setup-5/#i-const-setup-487)).
- Account login state is stored site-wide and shared by users ([I-CONST-SETUP-116](/kb/rules/i-const-setup-1/#i-const-setup-116), [I-CONST-SETUP-118](/kb/rules/i-const-setup-1/#i-const-setup-118)).

### Fragile areas

- Party lookup by registration has no record-level check and no defined choice among duplicates ([I-CONST-SETUP-554](/kb/rules/i-const-setup-5/#i-const-setup-554)).
- Editing a rate or additional value alone leaves the movement taxable value stale, and the Stock Entry taxable total is not refreshed ([I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490), [I-CONST-SETUP-492](/kb/rules/i-const-setup-5/#i-const-setup-492)).
- Lookups with no caller in this app: account list by component, map escaping, portal slow clearing, large write mode ([I-CONST-SETUP-048](/kb/rules/i-const-setup-1/#i-const-setup-048), [I-CONST-SETUP-049](/kb/rules/i-const-setup-1/#i-const-setup-049), [I-CONST-SETUP-009](/kb/rules/i-const-setup-1/#i-const-setup-009), [I-CONST-SETUP-077](/kb/rules/i-const-setup-1/#i-const-setup-077)).
- Methods without permission checks ([I-CONST-SETUP-043](/kb/rules/i-const-setup-1/#i-const-setup-043), [I-CONST-SETUP-052](/kb/rules/i-const-setup-1/#i-const-setup-052)), and rate loading in the browser tax service ([I-CONST-SETUP-488](/kb/rules/i-const-setup-5/#i-const-setup-488)).
- Metadata defaults and installed defaults disagree ([I-CONST-SETUP-130](/kb/rules/i-const-setup-2/#i-const-setup-130)).
- One stored pattern for GSTIN has no end anchor ([I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030)).
- Uninstall removes dimension fields without checking ownership, and all HSN variant entries whoever added them ([I-CONST-SETUP-147](/kb/rules/i-const-setup-2/#i-const-setup-147), [I-CONST-SETUP-148](/kb/rules/i-const-setup-2/#i-const-setup-148)).
- Rounding differs between server printing and browser estimates ([I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102), [I-CONST-SETUP-491](/kb/rules/i-const-setup-5/#i-const-setup-491), [I-CONST-SETUP-492](/kb/rules/i-const-setup-5/#i-const-setup-492)).

## Open questions

- Which other words does the external title-casing library change ([I-CONST-SETUP-056](/kb/rules/i-const-setup-1/#i-const-setup-056))?
- What happens when a Stock Entry is passed to the tax breakup, whose line type is not named as the lookup expects ([I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099))?
- The Expense Claim row removal handler is named for a different table and may never fire ([I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475)).
- How does the dialog engine combine the fixed and conditional requirement on the cancellation remark ([I-CONST-SETUP-505](/kb/rules/i-const-setup-5/#i-const-setup-505))?

Behaviour that looks unintended and needs a decision before it is copied:

- A category with no format matcher can fail at run time ([I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033)).
- A missing unit with no mapping row fails instead of defaulting ([I-CONST-SETUP-058](/kb/rules/i-const-setup-1/#i-const-setup-058)).
- An unknown month or quarter label with a year fails ([I-CONST-SETUP-070](/kb/rules/i-const-setup-1/#i-const-setup-070)).
- An archive without a readable JSON member ends in an error from an unset result ([I-CONST-SETUP-066](/kb/rules/i-const-setup-1/#i-const-setup-066)).
- An invalid GSTIN typed in the browser can cause a further failure when a PAN field exists ([I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459)).
- A timestamp that already carries a zone can fail outside the error handling ([I-CONST-SETUP-053](/kb/rules/i-const-setup-1/#i-const-setup-053)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-const-setup-1/) | I-CONST-SETUP-001 to I-CONST-SETUP-120 |
| [Part 2](/kb/rules/i-const-setup-2/) | I-CONST-SETUP-121 to I-CONST-SETUP-240 |
| [Part 3](/kb/rules/i-const-setup-3/) | I-CONST-SETUP-241 to I-CONST-SETUP-360 |
| [Part 4](/kb/rules/i-const-setup-4/) | I-CONST-SETUP-361 to I-CONST-SETUP-480 |
| [Part 5](/kb/rules/i-const-setup-5/) | I-CONST-SETUP-481 to I-CONST-SETUP-555 |
