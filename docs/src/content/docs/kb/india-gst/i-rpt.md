---
title: "GST reports"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 6
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (4,120 lines of logic in 33 files). **180 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This area is the set of GST (India Goods and Services Tax) reports of the India Compliance application, with the few actions launched from them: exporting filing files, repairing missing company registrations in the ledger, and refreshing registration status. Every rule here is India-specific. The package defines no document types. It reads documents owned by other packages and by the base ERP. Rule ids are `I-RPT-nnn`; the rules file holds the exact conditions and source evidence.

Vocabulary used below: GSTIN is a GST registration number; ITC is input tax credit (tax on purchases that can be set off); ISD is an Input Service Distributor, a registration that receives invoices and distributes the credit to branches; HSN is the goods and services classification code; UQC is the government unit code; cess is an extra levy, ordinary or "non-ad-valorem" (not value based).

| Report | Answers | Rules |
|---|---|---|
| Bill of Entry Summary | What customs cost was booked per import bill | [I-RPT-001](/kb/rules/i-rpt-1/#i-rpt-001) to [I-RPT-008](/kb/rules/i-rpt-1/#i-rpt-008) |
| e-Invoice Summary | Which invoices have which electronic invoicing outcome | [I-RPT-009](/kb/rules/i-rpt-1/#i-rpt-009) to [I-RPT-018](/kb/rules/i-rpt-1/#i-rpt-018) |
| GST Account-wise Summary | Which accounts carry taxable spend or revenue and credit | [I-RPT-019](/kb/rules/i-rpt-1/#i-rpt-019) to [I-RPT-029](/kb/rules/i-rpt-1/#i-rpt-029) |
| GST Advance Detail | GST paid on advances and GST set off against them | [I-RPT-030](/kb/rules/i-rpt-1/#i-rpt-030) to [I-RPT-035](/kb/rules/i-rpt-1/#i-rpt-035) |
| GST Balance | Balances of GST ledger accounts, by account or registration | [I-RPT-036](/kb/rules/i-rpt-1/#i-rpt-036) to [I-RPT-052](/kb/rules/i-rpt-1/#i-rpt-052) |
| GST Job Work Stock Movement | Goods sent to and received from job workers (ITC-04) | [I-RPT-053](/kb/rules/i-rpt-1/#i-rpt-053) to [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064) |
| GST Purchase Register, GSTR-3B Details | Inward supplies by return section | [I-RPT-065](/kb/rules/i-rpt-1/#i-rpt-065) to [I-RPT-084](/kb/rules/i-rpt-1/#i-rpt-084) |
| GST Sales Register | Outward supplies by GSTR-1 category | [I-RPT-085](/kb/rules/i-rpt-1/#i-rpt-085) to [I-RPT-100](/kb/rules/i-rpt-1/#i-rpt-100) |
| HSN summaries (inward, outward) | Totals by HSN, unit and rate | [I-RPT-101](/kb/rules/i-rpt-1/#i-rpt-101) to [I-RPT-113](/kb/rules/i-rpt-1/#i-rpt-113) |
| GST Tax Rate-wise Summary | Taxable value and tax by rate | [I-RPT-114](/kb/rules/i-rpt-1/#i-rpt-114) to [I-RPT-116](/kb/rules/i-rpt-1/#i-rpt-116) |
| GSTIN Status | Registration health of customers and suppliers | [I-RPT-117](/kb/rules/i-rpt-1/#i-rpt-117) to [I-RPT-125](/kb/rules/i-rpt-2/#i-rpt-125) |
| India Compliance API Usage | How many service calls were made | [I-RPT-126](/kb/rules/i-rpt-2/#i-rpt-126) to [I-RPT-130](/kb/rules/i-rpt-2/#i-rpt-130) |
| ISD Invoice Register | Distributor credit: available, distributed, received | [I-RPT-131](/kb/rules/i-rpt-2/#i-rpt-131) to [I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140) |
| Summary of ITC Availed | Availed credit by class and by inputs, capital goods, services | [I-RPT-141](/kb/rules/i-rpt-2/#i-rpt-141) to [I-RPT-149](/kb/rules/i-rpt-2/#i-rpt-149) |
| Cross-report behaviour | Access, permissions, totals, prepared mode | [I-RPT-150](/kb/rules/i-rpt-2/#i-rpt-150) to [I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170) |
| Report-specific access gaps and differences | Where record restrictions or method checks fall short; inward versus outward HSN | [I-RPT-171](/kb/rules/i-rpt-2/#i-rpt-171) to [I-RPT-180](/kb/rules/i-rpt-2/#i-rpt-180) |

## Entities

No document type is defined by this package (`doctypes.tsv` is empty). The reports read the following.

| Entity | What it represents | Key data used | Relations and lifecycle flags |
|---|---|---|---|
| Sales Invoice and items | Outward supply | posting date, registrations, place of supply, tax lines, electronic status | submitted only in registers; returns and debit notes are flagged; out-of-scope invoices excluded |
| Purchase Invoice and items | Inward supply | supplier registration, stored ITC classification, reverse charge, ineligibility reason, claim period | submitted only; may be distributor-applicable |
| Bill of Entry and items | Import customs document | customs duty, taxable value, component taxes | items point back to purchase invoice lines |
| Journal Entry | Credit reversal or reclaim; customs payment | account-currency debit and credit, ineligibility reason | submitted only |
| ISD Recipient Invoice, ISD distribution invoice, ISD Source Item | Distributed credit | distributed expense, tax and cess | child rows belong to either parent type |
| Payment Entry, Payment Entry Reference, GL Entry | Advances and ledger | GST account postings | cancelled ledger rows excluded |
| Stock Entry, Subcontracting Receipt | Job work movement | challan, worker, quantities, taxes | submitted only |
| GSTIN | Cached registration record | status, dates, blocked flag | created or updated by forced lookup |
| Address, Dynamic Link, Customer, Supplier | Party registrations | GSTIN | |
| GST Settings, GST HSN Code, e-Invoice Log, Integration Request | Configuration and logs | accounts, unit map, switches, acknowledgements | |

## Lifecycle and states

The reports are read-only apart from three flows. One of them starts with what looks like a lookup: asking for pending voucher types already changes field settings ([I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046), [I-RPT-174](/kb/rules/i-rpt-2/#i-rpt-174)).

1. Ledger registration repair changes company GSTIN values on submitted journals and ledger rows, and temporarily allows edits of submitted documents ([I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) to [I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050)).
2. The forced GSTIN lookup creates or updates a GSTIN record ([I-RPT-124](/kb/rules/i-rpt-2/#i-rpt-124)).
3. A slow live report switches itself to prepared (background) mode ([I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170)).

Report document states that matter: registers read submitted documents (for example [I-RPT-004](/kb/rules/i-rpt-1/#i-rpt-004), [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068), [I-RPT-088](/kb/rules/i-rpt-1/#i-rpt-088), [I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142)); e-Invoice Summary accepts any non-draft document with an electronic status ([I-RPT-015](/kb/rules/i-rpt-1/#i-rpt-015)).

## Main flows

### Running any report

1. Linked filter values are checked for select permission ([I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166)).
2. Roles, reference document permission and disabled state are checked ([I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167)).
3. The report validates filters and returns columns and data.
4. User permissions filter the rows ([I-RPT-168](/kb/rules/i-rpt-2/#i-rpt-168)), then the server total row is appended when enabled ([I-RPT-169](/kb/rules/i-rpt-2/#i-rpt-169)).
5. A run over 15 seconds flags the report as prepared ([I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170)).

Step 4 protects less than it seems, because it can only test link columns that a report declares. The gaps, report by report, are listed under Porting notes.

### Repairing missing registrations in the ledger

1. From GST Balance the user asks for voucher types whose ledger rows on GST accounts lack a company GSTIN ([I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046), [I-RPT-051](/kb/rules/i-rpt-1/#i-rpt-051)). If there are none the flow ends.
2. The dialog shows links for manual correction, then lets the user pick one company or all ([I-RPT-052](/kb/rules/i-rpt-1/#i-rpt-052)).
3. The server keeps only companies where the user may write Journal Entry; if none qualify the action is refused ([I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047)). No ledger permission or report role is checked ([I-RPT-175](/kb/rules/i-rpt-2/#i-rpt-175)).
4. Submitted journals without a registration get the company's first registration, even when the company has several ([I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048)). "First" follows the registration list order, which does not exclude distributor addresses ([I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048)).
5. Each pending voucher type copies the voucher's registration onto ledger rows, in batches of up to 100000 rows, committing each batch ([I-RPT-049](/kb/rules/i-rpt-1/#i-rpt-049)).
6. Pending types are re-checked across all Indian companies. While any remain, edits of submitted documents stay enabled for them; otherwise they are disabled. Skipped companies are returned ([I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050)).

### Exporting the job work return (ITC-04)

1. The user presses export; if received rows lack an original challan the user must confirm, since those rows are left out. Export permission is checked and both tables are queried whatever the category filter says ([I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060)).
2. The filing period is derived from the months of the two dates ([I-RPT-061](/kb/rules/i-rpt-1/#i-rpt-061)).
3. Dispatches and receipts are assembled into the government structure ([I-RPT-062](/kb/rules/i-rpt-1/#i-rpt-062)), with units and states translated ([I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063)) and numbers rounded ([I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064)).
4. The browser downloads the JSON.

### Exporting the outward HSN summary

1. The browser sends the displayed filters and rows ([I-RPT-110](/kb/rules/i-rpt-1/#i-rpt-110)).
2. The server checks Sales Invoice access, the registration and dates, and builds the envelope ([I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105), [I-RPT-111](/kb/rules/i-rpt-1/#i-rpt-111)).
3. Rows are validated, mapped and optionally split into business and consumer lists ([I-RPT-112](/kb/rules/i-rpt-1/#i-rpt-112), [I-RPT-113](/kb/rules/i-rpt-1/#i-rpt-113)).

### Refreshing a registration status

1. The user presses refresh on a GSTIN Status row ([I-RPT-122](/kb/rules/i-rpt-2/#i-rpt-122)).
2. The browser validates the number including its check digit ([I-RPT-123](/kb/rules/i-rpt-2/#i-rpt-123)).
3. The public lookup runs and the record is saved ([I-RPT-124](/kb/rules/i-rpt-2/#i-rpt-124)), then matching cells are repainted ([I-RPT-125](/kb/rules/i-rpt-2/#i-rpt-125)). The server makes no permission check on the registration or the party ([I-RPT-122](/kb/rules/i-rpt-2/#i-rpt-122)).

## Calculations

### Rounding

Most report sums use no explicit rounding and no currency conversion. The exceptions are sales register settlement and grouping ([I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090), [I-RPT-091](/kb/rules/i-rpt-1/#i-rpt-091)), HSN totals ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108)), job work export values ([I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064)) and the large consumer test, which compares unrounded magnitudes ([I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092)). The rounding primitive ([I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064)) follows the system rounding method, falling back to legacy banker rounding.

### Imports and customs ([I-RPT-004](/kb/rules/i-rpt-1/#i-rpt-004), [I-RPT-007](/kb/rules/i-rpt-1/#i-rpt-007), [I-RPT-008](/kb/rules/i-rpt-1/#i-rpt-008))

- Assessable value = total taxable value minus total customs duty ([I-RPT-004](/kb/rules/i-rpt-1/#i-rpt-004)).
- Charges are summed per account head from the bill's tax rows; accounts with any GST tax type come first, then the others, each sorted by name ignoring case ([I-RPT-007](/kb/rules/i-rpt-1/#i-rpt-007), [I-RPT-008](/kb/rules/i-rpt-1/#i-rpt-008)). One row per bill, with its purchase invoices and submitted payment journals concatenated ([I-RPT-005](/kb/rules/i-rpt-1/#i-rpt-005), [I-RPT-006](/kb/rules/i-rpt-1/#i-rpt-006)).

### e-Invoice counts ([I-RPT-018](/kb/rules/i-rpt-1/#i-rpt-018))

The dashboard count is the sum of permitted sales and purchase counts, with the earliest and latest posting dates used to route to the report.

### Account-wise credit ([I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021) to [I-RPT-029](/kb/rules/i-rpt-1/#i-rpt-029))

1. Choose vouchers: Sales Invoice, or Purchase Invoice then Bill of Entry ([I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021)). Gather charges, then items ([I-RPT-022](/kb/rules/i-rpt-1/#i-rpt-022), [I-RPT-023](/kb/rules/i-rpt-1/#i-rpt-023)).
2. Item rate and tax are the CGST, SGST and IGST sums; cess adds both kinds. Item credit = base net amount x rate / 100 + cess ([I-RPT-023](/kb/rules/i-rpt-1/#i-rpt-023), [I-RPT-024](/kb/rules/i-rpt-1/#i-rpt-024)).
3. Accumulate amount and total credit on the expense account; only eligible items add to availed credit ([I-RPT-024](/kb/rules/i-rpt-1/#i-rpt-024)). Reverse charge items are counted like any other, items without an account pool in one unnamed row, and for sales the two credit columns show tax on outward supplies.
4. Per document, tax ratio = sum(reported tax minus item credit) / sum(taxable value minus net); eligibility ratio = eligible net / all net ([I-RPT-025](/kb/rules/i-rpt-1/#i-rpt-025)). Bills take neither difference.
5. Charges are split at the first GST tax row: charges before it receive allocated extra credit, charges after it affect amount only ([I-RPT-026](/kb/rules/i-rpt-1/#i-rpt-026)). Deductions are negative ([I-RPT-027](/kb/rules/i-rpt-1/#i-rpt-027)). The last charge before GST takes the whole remainder, even when the tax ratio is zero ([I-RPT-028](/kb/rules/i-rpt-1/#i-rpt-028)).
6. For purchases, credit reversal journals add a separate negative availed adjustment ([I-RPT-029](/kb/rules/i-rpt-1/#i-rpt-029)).

### Advances ([I-RPT-031](/kb/rules/i-rpt-1/#i-rpt-031) to [I-RPT-035](/kb/rules/i-rpt-1/#i-rpt-035))

Paid rows are positive credits on output GST accounts per payment ([I-RPT-033](/kb/rules/i-rpt-1/#i-rpt-033)). Allocation rows are positive debits tied to a payment reference; the allocated amount is the reference amount times the party-side exchange rate, without rounding ([I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034)). Summary view adds the four amounts per payment ([I-RPT-035](/kb/rules/i-rpt-1/#i-rpt-035)). The tax sums stay in account currency although the columns are labelled with company currency ([I-RPT-033](/kb/rules/i-rpt-1/#i-rpt-033)). In summary view a payment with several references can show too little allocated amount, because only one reference amount survives the grouping ([I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034)).

### Balances ([I-RPT-042](/kb/rules/i-rpt-1/#i-rpt-042) to [I-RPT-045](/kb/rules/i-rpt-1/#i-rpt-045))

- Debit and credit are summed per account and company registration ([I-RPT-042](/kb/rules/i-rpt-1/#i-rpt-042)).
- Trial mode: opening = postings before the start date plus in-period rows marked as opening; activity = the other in-period rows. A net opening is shown on one side only ([I-RPT-043](/kb/rules/i-rpt-1/#i-rpt-043)). Closing = opening debit + period debit - opening credit - period credit, on debit if positive, else credit ([I-RPT-044](/kb/rules/i-rpt-1/#i-rpt-044)).
- Summary mode: one column per registration, cumulative through the end date, value = debit - credit ([I-RPT-045](/kb/rules/i-rpt-1/#i-rpt-045)).

### Job work ([I-RPT-058](/kb/rules/i-rpt-1/#i-rpt-058), [I-RPT-062](/kb/rules/i-rpt-1/#i-rpt-062), [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064))

Total tax = CGST + SGST + IGST + both cesses; line total = taxable value + tax ([I-RPT-058](/kb/rules/i-rpt-1/#i-rpt-058)). The export uses absolute values for dispatches and signed quantity for receipts ([I-RPT-062](/kb/rules/i-rpt-1/#i-rpt-062)), rounded to two places ([I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064)). Dispatch groups carry no job worker registration, and empty text values are omitted while zero is kept ([I-RPT-062](/kb/rules/i-rpt-1/#i-rpt-062)).

### Inward registers ([I-RPT-069](/kb/rules/i-rpt-1/#i-rpt-069) to [I-RPT-079](/kb/rules/i-rpt-1/#i-rpt-079))

- Item total tax = central + state + integrated + both cesses; total = taxable value + tax; no rounding or sign change ([I-RPT-069](/kb/rules/i-rpt-1/#i-rpt-069)). Journals use account-currency credit minus debit for reversal and the reverse for reclaim ([I-RPT-070](/kb/rules/i-rpt-1/#i-rpt-070)). Distributed invoices read distributed amounts directly ([I-RPT-071](/kb/rules/i-rpt-1/#i-rpt-071)).
- Composition, exempt, nil-rated and non-GST purchase lines belong to section 5 and so drop out of section 4 ([I-RPT-072](/kb/rules/i-rpt-1/#i-rpt-072)).
- Exempt-type rows are put on the interstate or intrastate side by comparing state codes; SEZ is always interstate ([I-RPT-074](/kb/rules/i-rpt-1/#i-rpt-074)).
- Rows are grouped by voucher type, number, category and subcategory before the subcategory filter ([I-RPT-076](/kb/rules/i-rpt-1/#i-rpt-076)).
- Overview counts distinct voucher numbers per subcategory; a parent sums its children without removing duplicates ([I-RPT-078](/kb/rules/i-rpt-1/#i-rpt-078)). Section 4 adds net credit = available minus reversed, which may be negative ([I-RPT-079](/kb/rules/i-rpt-1/#i-rpt-079)).

### Sales register ([I-RPT-088](/kb/rules/i-rpt-1/#i-rpt-088) to [I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098))

1. Read lines with rate, cess, initial tax and amount ([I-RPT-088](/kb/rules/i-rpt-1/#i-rpt-088)). Invoice total is the rounded total if nonzero, else the grand total, less GST refund rows; the same for the original invoice of a return ([I-RPT-089](/kb/rules/i-rpt-1/#i-rpt-089)).
2. Settlement: per invoice and rate, round the group totals to two places and spread them by cumulative rounding so the rounded lines add up ([I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090)). The last nonzero line takes the remainder and later lines become zero.
3. HSN mode then merges lines with equal invoice, HSN, rate, treatment and unit, re-rounding after each addition (quantity 9 places, money 2) ([I-RPT-091](/kb/rules/i-rpt-1/#i-rpt-091)).
4. Large consumer test: interstate and magnitude strictly above 250000 up to 31 July 2024, above 100000 afterwards ([I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092)). For linked notes the larger of the note and original totals counts. HSN mode does not merge two units that only become equal after conversion to a government unit ([I-RPT-091](/kb/rules/i-rpt-1/#i-rpt-091)).
5. Overview sums per subcategory with distinct invoice counts ([I-RPT-097](/kb/rules/i-rpt-1/#i-rpt-097)); a negative count row corrects invoices counted in more than one of three groups (nil group, operator types, all others) ([I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098)). With the operator setting off, lines that have both an operator registration and reverse charge are missing from the overview ([I-RPT-097](/kb/rules/i-rpt-1/#i-rpt-097)), yet operator invoices still take part in the count correction ([I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098)).

### HSN summaries ([I-RPT-107](/kb/rules/i-rpt-1/#i-rpt-107), [I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108))

Group by subcategory, then code, full unit and rate ([I-RPT-107](/kb/rules/i-rpt-1/#i-rpt-107)). Sum quantity, taxable value and each tax; round each to two places; document value = rounded sum of rounded components ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108)). Inward rows name their cess field differently from what the grouping reads, so inward HSN cess comes out as zero ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108)); see open questions.

The inward summary differs from the outward one: it does not settle rounding across an invoice before grouping, keeps the quantity of services, includes distributor-applicable purchases, and uses posting date unless the basis says claim period ([I-RPT-180](/kb/rules/i-rpt-2/#i-rpt-180)).

### Rate-wise summary ([I-RPT-115](/kb/rules/i-rpt-1/#i-rpt-115), [I-RPT-116](/kb/rules/i-rpt-1/#i-rpt-116))

Taxable rows are grouped by combined rate (integrated + central + state); other treatments group by treatment. Cess sums both kinds. No rounding ([I-RPT-116](/kb/rules/i-rpt-1/#i-rpt-116)).

### Distributor register ([I-RPT-136](/kb/rules/i-rpt-2/#i-rpt-136) to [I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140)) and ITC availed ([I-RPT-143](/kb/rules/i-rpt-2/#i-rpt-143) to [I-RPT-148](/kb/rules/i-rpt-2/#i-rpt-148))

- Purchase view: per invoice and combined rate; cess adds both ([I-RPT-136](/kb/rules/i-rpt-2/#i-rpt-136)). Interstate for overseas and SEZ, else by comparing the state codes of supplier registration and place of supply ([I-RPT-137](/kb/rules/i-rpt-2/#i-rpt-137)).
- Distribution and recipient views sum stored values only; nothing is recalculated ([I-RPT-138](/kb/rules/i-rpt-2/#i-rpt-138), [I-RPT-139](/kb/rules/i-rpt-2/#i-rpt-139)).
- Footer totals de-duplicate repeated invoice values and available amounts ([I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140)).
- Availed credit classes are decided in order: goods import, service import, reverse charge (unregistered or registered), distributor, otherwise domestic ([I-RPT-146](/kb/rules/i-rpt-2/#i-rpt-146)). Service imports and distributor credit have one child only. In the other classes a fixed asset is capital goods; all remaining imported goods are inputs, even with a service code; remaining domestic and reverse charge rows with an HSN starting 99 are input services, the rest inputs ([I-RPT-147](/kb/rules/i-rpt-2/#i-rpt-147)). Parents are lettered from A ([I-RPT-148](/kb/rules/i-rpt-2/#i-rpt-148)). No eligibility flag filters recipient invoices, and returns and credit notes net against ordinary documents ([I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142), [I-RPT-145](/kb/rules/i-rpt-2/#i-rpt-145)).

### Registration check digit ([I-RPT-123](/kb/rules/i-rpt-2/#i-rpt-123))

Uppercase and trim, require 15 characters, weight the first 14 alternately by one and two, add quotient and remainder of each weighted value by the alphabet length, and the expected last character is the negated sum modulo that length. Unknown characters are not rejected separately.

## Ledger postings

This area posts nothing to any ledger. Its only writes are below.

| Write | Target | Effect on amounts | Rules |
|---|---|---|---|
| Fill company GSTIN on journals | Journal Entry | none; direct update, no save events | [I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048) |
| Copy company GSTIN to ledger rows | GL Entry | none; committed per batch | [I-RPT-049](/kb/rules/i-rpt-1/#i-rpt-049) |
| Allow or forbid edits of submitted documents | custom field settings | none | [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046), [I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050) |
| Create or update registration record | GSTIN | none | [I-RPT-124](/kb/rules/i-rpt-2/#i-rpt-124) |
| Mark report as prepared | Report | none | [I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170) |

## Validations by document

Keyed by report, as there are no documents.

| Report or action | Refused when | Rules |
|---|---|---|
| Bill of Entry Summary | company or a date missing, start after end | [I-RPT-002](/kb/rules/i-rpt-1/#i-rpt-002), [I-RPT-003](/kb/rules/i-rpt-1/#i-rpt-003) |
| e-Invoice Summary | electronic invoicing off; date missing or reversed; other voucher type; no access to a requested type | [I-RPT-011](/kb/rules/i-rpt-1/#i-rpt-011) to [I-RPT-014](/kb/rules/i-rpt-1/#i-rpt-014) |
| Registration lists | no access to the company | [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) |
| GST Advance Detail | no company, or no output GST accounts configured | [I-RPT-031](/kb/rules/i-rpt-1/#i-rpt-031) |
| GST Balance | no access, missing company or date, reversed trial dates | [I-RPT-038](/kb/rules/i-rpt-1/#i-rpt-038) to [I-RPT-040](/kb/rules/i-rpt-1/#i-rpt-040) |
| Registration repair | no permitted company | [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047) |
| Job work report and export | missing category or date, reversed dates, no export permission, unsupported period | [I-RPT-054](/kb/rules/i-rpt-1/#i-rpt-054), [I-RPT-055](/kb/rules/i-rpt-1/#i-rpt-055), [I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060), [I-RPT-061](/kb/rules/i-rpt-1/#i-rpt-061) |
| Rounding | unknown rounding method | [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064) |
| GSTR-3B Details | section not 4 or 5 | [I-RPT-083](/kb/rules/i-rpt-1/#i-rpt-083) |
| GST Sales Register | reversed period | [I-RPT-086](/kb/rules/i-rpt-1/#i-rpt-086) |
| HSN reports | reversed dates ([I-RPT-104](/kb/rules/i-rpt-1/#i-rpt-104)); missing or foreign GSTIN ([I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105)) | [I-RPT-104](/kb/rules/i-rpt-1/#i-rpt-104), [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105) |
| HSN export | no Sales Invoice access, missing or foreign GSTIN, no Company permission, missing date, row without HSN | [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105), [I-RPT-111](/kb/rules/i-rpt-1/#i-rpt-111), [I-RPT-112](/kb/rules/i-rpt-1/#i-rpt-112) |
| GST Balance dimension filters | no company access while loading extra dimensions; a selected tree value with no record fails | [I-RPT-037](/kb/rules/i-rpt-1/#i-rpt-037), [I-RPT-041](/kb/rules/i-rpt-1/#i-rpt-041) |
| GSTIN Status | unsupported party type | [I-RPT-117](/kb/rules/i-rpt-1/#i-rpt-117) |
| Forced GSTIN lookup | wrong length or check digit | [I-RPT-123](/kb/rules/i-rpt-2/#i-rpt-123) |
| ISD Invoice Register | missing company or dates, reversed dates, unknown state name | [I-RPT-132](/kb/rules/i-rpt-2/#i-rpt-132) to [I-RPT-134](/kb/rules/i-rpt-2/#i-rpt-134) |
| Any report | linked record not selectable; role, reference permission or disabled state | [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166), [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) |

### State codes used to match places of supply ([I-RPT-134](/kb/rules/i-rpt-2/#i-rpt-134))

A place is written as the two-digit code, a hyphen and the state name. The name must match exactly.

| Code | State | Code | State | Code | State |
|---|---|---|---|---|---|
| 01 | Jammu and Kashmir | 14 | Manipur | 27 | Maharashtra |
| 02 | Himachal Pradesh | 15 | Mizoram | 29 | Karnataka |
| 03 | Punjab | 16 | Tripura | 30 | Goa |
| 04 | Chandigarh | 17 | Meghalaya | 31 | Lakshadweep Islands |
| 05 | Uttarakhand | 18 | Assam | 32 | Kerala |
| 06 | Haryana | 19 | West Bengal | 33 | Tamil Nadu |
| 07 | Delhi | 20 | Jharkhand | 34 | Puducherry |
| 08 | Rajasthan | 21 | Odisha | 35 | Andaman and Nicobar Islands |
| 09 | Uttar Pradesh | 22 | Chhattisgarh | 36 | Telangana |
| 10 | Bihar | 23 | Madhya Pradesh | 37 | Andhra Pradesh |
| 11 | Sikkim | 24 | Gujarat | 38 | Ladakh |
| 12 | Arunachal Pradesh | 26 | Dadra and Nagar Haveli and Daman and Diu | 96 | Other Countries |
| 13 | Nagaland | | | 97 | Other Territory |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| GST Settings `enable_e_invoice` (off) | allows e-Invoice Summary | [I-RPT-011](/kb/rules/i-rpt-1/#i-rpt-011) |
| GST Settings `gst_accounts` | ledger accounts used by the advance and balance reports and the registration repair | [I-RPT-031](/kb/rules/i-rpt-1/#i-rpt-031), [I-RPT-038](/kb/rules/i-rpt-1/#i-rpt-038), [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046), [I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048) |
| GST Settings `gst_uom_map` | overrides built-in unit codes | [I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063), [I-RPT-075](/kb/rules/i-rpt-1/#i-rpt-075) |
| GST Settings `enable_reverse_charge_in_sales` (off) | reverse charge column | [I-RPT-099](/kb/rules/i-rpt-1/#i-rpt-099) |
| GST Settings `enable_overseas_transactions` (off) | export tax column | [I-RPT-099](/kb/rules/i-rpt-1/#i-rpt-099) |
| GST Settings `enable_sales_through_ecommerce_operators` (off) | operator choice, overview group and item columns | [I-RPT-085](/kb/rules/i-rpt-1/#i-rpt-085), [I-RPT-097](/kb/rules/i-rpt-1/#i-rpt-097), [I-RPT-099](/kb/rules/i-rpt-1/#i-rpt-099) |
| System Settings `rounding_method` | rounding algorithm | [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064) |
| Buying Settings `supp_master_name`, Selling Settings `cust_master_name` | show party names when either uses naming series | [I-RPT-118](/kb/rules/i-rpt-1/#i-rpt-118), [I-RPT-119](/kb/rules/i-rpt-1/#i-rpt-119) |
| Report roles, Custom Role, disabled flag, prepared flag | access and execution mode | [I-RPT-150](/kb/rules/i-rpt-2/#i-rpt-150) to [I-RPT-165](/kb/rules/i-rpt-2/#i-rpt-165), [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167), [I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170) |

## Scheduled and background work

There is no scheduled job in this area. A live report running longer than 15 seconds sets its own prepared flag from a separate database connection, so later runs happen in the background ([I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170)). The GSTIN Status report has a configured timeout of 1500 ([I-RPT-159](/kb/rules/i-rpt-2/#i-rpt-159)). The registration repair runs in the request and commits as it goes ([I-RPT-049](/kb/rules/i-rpt-1/#i-rpt-049)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_e_invoice_count` | dashboard card count and drill-down; guarded only by report permission on each invoice type | [I-RPT-018](/kb/rules/i-rpt-1/#i-rpt-018), [I-RPT-173](/kb/rules/i-rpt-2/#i-rpt-173) |
| `get_pending_voucher_types` (GST Balance, POST) | find ledger rows missing registration and open editing of that field; needs only ledger read access | [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046), [I-RPT-174](/kb/rules/i-rpt-2/#i-rpt-174) |
| `update_company_gstin` (POST) | repair them; needs only journal write access | [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047) to [I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050), [I-RPT-175](/kb/rules/i-rpt-2/#i-rpt-175) |
| `download_itc_04_json` | job work return file | [I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060) to [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064) |
| `get_json` (outward HSN) | HSN filing file | [I-RPT-111](/kb/rules/i-rpt-1/#i-rpt-111) to [I-RPT-113](/kb/rules/i-rpt-1/#i-rpt-113) |
| `get_gstin_status` | forced registration lookup | [I-RPT-122](/kb/rules/i-rpt-2/#i-rpt-122), [I-RPT-124](/kb/rules/i-rpt-2/#i-rpt-124) |

## India-specific behaviour

All of it. Points a new implementation is most likely to miss: claim-month versus posting-date basis ([I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068)); section 4 and 5 grouping and priority of classification ([I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067), [I-RPT-072](/kb/rules/i-rpt-1/#i-rpt-072), [I-RPT-073](/kb/rules/i-rpt-1/#i-rpt-073)); GSTR-1 category order and labels ([I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093) to [I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096)); operator reverse charge gets no ordinary subcategory or HSN group ([I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093), [I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096)); HSN split into business and consumer from 1 May 2025, set by the browser default for the HSN report ([I-RPT-103](/kb/rules/i-rpt-1/#i-rpt-103)) and inferred from the period by the sales processing when no choice is passed ([I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096)); government unit codes with fallback OTH ([I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063)) and service codes forced to OTH-OTHERS ([I-RPT-075](/kb/rules/i-rpt-1/#i-rpt-075), [I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096)); ITC-04 period codes ([I-RPT-061](/kb/rules/i-rpt-1/#i-rpt-061)).

## Reports

Each entry gives filters and browser defaults, then columns and figures. Access roles and whether a total row is requested are in [I-RPT-150](/kb/rules/i-rpt-2/#i-rpt-150) to [I-RPT-165](/kb/rules/i-rpt-2/#i-rpt-165).

### Bill of Entry Summary
Filters: company and both dates, defaulting to the last month ([I-RPT-001](/kb/rules/i-rpt-1/#i-rpt-001) to [I-RPT-003](/kb/rules/i-rpt-1/#i-rpt-003)). One row per submitted bill that has items, with customs number and date, lading number, customs duty, assessable value, one column per charge account, totals, purchase invoices, supplier and payment journals ([I-RPT-004](/kb/rules/i-rpt-1/#i-rpt-004) to [I-RPT-008](/kb/rules/i-rpt-1/#i-rpt-008)). Permission: [I-RPT-150](/kb/rules/i-rpt-2/#i-rpt-150); user record restrictions on bills are tested against the customs number, so restricted bills normally stay listed ([I-RPT-171](/kb/rules/i-rpt-2/#i-rpt-171)).

### e-Invoice Summary
Filters: Indian company (optional), voucher type, customer or supplier, status, both dates; a blank status offers to include inapplicable invoices ([I-RPT-009](/kb/rules/i-rpt-1/#i-rpt-009)). Rows are permission-checked sales and purchase invoices sorted by date ([I-RPT-014](/kb/rules/i-rpt-1/#i-rpt-014), [I-RPT-015](/kb/rules/i-rpt-1/#i-rpt-015)), with acknowledgement data from the log ([I-RPT-016](/kb/rules/i-rpt-1/#i-rpt-016)), columns and currency per [I-RPT-017](/kb/rules/i-rpt-1/#i-rpt-017), status colouring per [I-RPT-010](/kb/rules/i-rpt-1/#i-rpt-010). Card: [I-RPT-018](/kb/rules/i-rpt-1/#i-rpt-018). Permission: [I-RPT-151](/kb/rules/i-rpt-2/#i-rpt-151).

### GST Account-wise Summary
Filters: company, optional GSTIN, date range, Sales or Purchase ([I-RPT-019](/kb/rules/i-rpt-1/#i-rpt-019), [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020)). Rows are accounts with amount, total credit and availed credit ([I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021) to [I-RPT-029](/kb/rules/i-rpt-1/#i-rpt-029)). Permission: [I-RPT-152](/kb/rules/i-rpt-2/#i-rpt-152); rows are not restricted by record or company permissions ([I-RPT-172](/kb/rules/i-rpt-2/#i-rpt-172)).

### GST Advance Detail
Filters: company, end date (today), optional customer and receivable account, period and summary switches ([I-RPT-030](/kb/rules/i-rpt-1/#i-rpt-030)). Columns: payment, date, customer, place of supply, paid amount, GST paid, allocated amount, GST allocated and target voucher; summary drops date and target ([I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032) to [I-RPT-035](/kb/rules/i-rpt-1/#i-rpt-035)). The end date caps ledger dates ([I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032)). Outside period mode only payments that are unallocated now are read, so later allocation removes a payment from an earlier-dated run ([I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032)). Permission: [I-RPT-153](/kb/rules/i-rpt-2/#i-rpt-153).

### GST Balance
Filters: company, dates, optional GSTIN, finance book, cost center, project and other enabled dimensions ([I-RPT-036](/kb/rules/i-rpt-1/#i-rpt-036), [I-RPT-037](/kb/rules/i-rpt-1/#i-rpt-037)); the form does not mark the dates mandatory, the server does ([I-RPT-039](/kb/rules/i-rpt-1/#i-rpt-039)); tree selections include descendants ([I-RPT-041](/kb/rules/i-rpt-1/#i-rpt-041)). Trial mode shows opening, activity and closing per account ([I-RPT-043](/kb/rules/i-rpt-1/#i-rpt-043), [I-RPT-044](/kb/rules/i-rpt-1/#i-rpt-044)); summary shows registration columns ([I-RPT-045](/kb/rules/i-rpt-1/#i-rpt-045)). A red warning appears when rows lack a registration ([I-RPT-042](/kb/rules/i-rpt-1/#i-rpt-042)). Repair actions: [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) to [I-RPT-052](/kb/rules/i-rpt-1/#i-rpt-052). Permission: [I-RPT-038](/kb/rules/i-rpt-1/#i-rpt-038), [I-RPT-154](/kb/rules/i-rpt-2/#i-rpt-154).

### GST Job Work Stock Movement
Filters: company, optional GSTIN, category (sent or received), dates, default previous half year ([I-RPT-053](/kb/rules/i-rpt-1/#i-rpt-053) to [I-RPT-055](/kb/rules/i-rpt-1/#i-rpt-055)). Columns common to both: date, challan, job worker and GSTIN, place of supply, return flag, item, HSN, quantity, unit; item type only for sent goods; goods received back also link the original challan and have no value or tax columns ([I-RPT-056](/kb/rules/i-rpt-1/#i-rpt-056)). Sent goods come from subcontracting stock entries and return receipts with taxes and line totals ([I-RPT-057](/kb/rules/i-rpt-1/#i-rpt-057), [I-RPT-058](/kb/rules/i-rpt-1/#i-rpt-058)). Received goods come from material transfers and receipts linked to original challans ([I-RPT-059](/kb/rules/i-rpt-1/#i-rpt-059)). Export: [I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060) to [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064). Permission: [I-RPT-155](/kb/rules/i-rpt-2/#i-rpt-155).

### GST Purchase Register
Filters: company, GSTIN, date range, basis, section 4 or 5, subcategories, and view Summary by Item, by invoice or Overview ([I-RPT-065](/kb/rules/i-rpt-1/#i-rpt-065)). Sources and subcategories: [I-RPT-066](/kb/rules/i-rpt-1/#i-rpt-066), [I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067), [I-RPT-072](/kb/rules/i-rpt-1/#i-rpt-072), [I-RPT-073](/kb/rules/i-rpt-1/#i-rpt-073). Period matching: [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068). Units: [I-RPT-075](/kb/rules/i-rpt-1/#i-rpt-075). Columns: [I-RPT-077](/kb/rules/i-rpt-1/#i-rpt-077). Overview: [I-RPT-078](/kb/rules/i-rpt-1/#i-rpt-078), [I-RPT-079](/kb/rules/i-rpt-1/#i-rpt-079). Browser totals: [I-RPT-080](/kb/rules/i-rpt-1/#i-rpt-080). Permission: [I-RPT-156](/kb/rules/i-rpt-2/#i-rpt-156); only the item and HSN links of item mode are restricted by user permission ([I-RPT-177](/kb/rules/i-rpt-2/#i-rpt-177)).

### GSTR-3B Details
Filters: company, GSTIN, year, month or quarter, basis, section ([I-RPT-081](/kb/rules/i-rpt-1/#i-rpt-081) to [I-RPT-083](/kb/rules/i-rpt-1/#i-rpt-083)). Invoice-wise rows sorted by subcategory and date; section 4 shows the four tax components, section 5 intrastate and interstate values ([I-RPT-084](/kb/rules/i-rpt-1/#i-rpt-084)). Data rules are those of the purchase register. Permission: [I-RPT-160](/kb/rules/i-rpt-2/#i-rpt-160); voucher rows are not restricted by user permission ([I-RPT-177](/kb/rules/i-rpt-2/#i-rpt-177)).

### GST Sales Register
Filters: company, GSTIN, date range, view (by item, by HSN, Overview), category and subcategory ([I-RPT-085](/kb/rules/i-rpt-1/#i-rpt-085), [I-RPT-086](/kb/rules/i-rpt-1/#i-rpt-086)). Filtering by the operator category overwrites the matched rows' category with the ordinary one in the following pass ([I-RPT-095](/kb/rules/i-rpt-1/#i-rpt-095)). Output routing: [I-RPT-087](/kb/rules/i-rpt-1/#i-rpt-087). Amounts: [I-RPT-088](/kb/rules/i-rpt-1/#i-rpt-088) to [I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092). Categories: [I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093) to [I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096). Overview: [I-RPT-097](/kb/rules/i-rpt-1/#i-rpt-097), [I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098). Columns: [I-RPT-099](/kb/rules/i-rpt-1/#i-rpt-099). Overview browser totals skip children, except that the section 9(5) child adds taxable value, and also skip the operator parent row ([I-RPT-100](/kb/rules/i-rpt-1/#i-rpt-100)). Permission: [I-RPT-157](/kb/rules/i-rpt-2/#i-rpt-157); a restriction on customers does not work where the shown customer name differs from the record name ([I-RPT-176](/kb/rules/i-rpt-2/#i-rpt-176)).

### HSN-wise-summary of inward supplies
Filters: company, GSTIN, dates, optional HSN, basis ([I-RPT-101](/kb/rules/i-rpt-1/#i-rpt-101), [I-RPT-104](/kb/rules/i-rpt-1/#i-rpt-104), [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105)). Purchase and bill items are processed as in the purchase register; reversal copies are excluded ([I-RPT-102](/kb/rules/i-rpt-1/#i-rpt-102)). Grouping and columns are shared with the outward report ([I-RPT-107](/kb/rules/i-rpt-1/#i-rpt-107) to [I-RPT-109](/kb/rules/i-rpt-1/#i-rpt-109)); how the two differ is in [I-RPT-180](/kb/rules/i-rpt-2/#i-rpt-180). Permission: [I-RPT-161](/kb/rules/i-rpt-2/#i-rpt-161).

### HSN-wise-summary of outward supplies
Filters: company, GSTIN, dates, optional HSN, split by buyer type ([I-RPT-103](/kb/rules/i-rpt-1/#i-rpt-103) to [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105)). Items are settled, filtered by exact HSN, classified and grouped ([I-RPT-106](/kb/rules/i-rpt-1/#i-rpt-106) to [I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108)). Columns: code, description, unit, quantity, document value, rate, taxable value, four tax amounts, invoice type when split ([I-RPT-109](/kb/rules/i-rpt-1/#i-rpt-109)). Export: [I-RPT-110](/kb/rules/i-rpt-1/#i-rpt-110) to [I-RPT-113](/kb/rules/i-rpt-1/#i-rpt-113). Permission: [I-RPT-162](/kb/rules/i-rpt-2/#i-rpt-162).

### GST Tax Rate-wise Summary
Filters: company, GSTIN, date range, Sales Invoice or Purchase Invoice ([I-RPT-114](/kb/rules/i-rpt-1/#i-rpt-114)). Ordinary purchases include bills of entry ([I-RPT-115](/kb/rules/i-rpt-1/#i-rpt-115)). Columns: description (rate or treatment), taxable value and tax components ([I-RPT-116](/kb/rules/i-rpt-1/#i-rpt-116)). Permission: [I-RPT-158](/kb/rules/i-rpt-2/#i-rpt-158); totals ignore user record restrictions and there is no company access check ([I-RPT-178](/kb/rules/i-rpt-2/#i-rpt-178)).

### GSTIN Status
Filters: party type and status ([I-RPT-117](/kb/rules/i-rpt-1/#i-rpt-117), [I-RPT-121](/kb/rules/i-rpt-2/#i-rpt-121)). Parties come from address links and party masters ([I-RPT-119](/kb/rules/i-rpt-1/#i-rpt-119)). Columns: party, name when applicable, GSTIN, status, registration, update and cancellation dates, blocked, refresh ([I-RPT-118](/kb/rules/i-rpt-1/#i-rpt-118)). Sorted by newest GSTIN modification; a missing blocked value shows as Yes ([I-RPT-120](/kb/rules/i-rpt-1/#i-rpt-120)). Permission: [I-RPT-159](/kb/rules/i-rpt-2/#i-rpt-159); party restrictions on Customer and Supplier are not applied ([I-RPT-179](/kb/rules/i-rpt-2/#i-rpt-179)).

### India Compliance API Usage
Filters: date range (six months to today, capped at today) and grouping ([I-RPT-126](/kb/rules/i-rpt-2/#i-rpt-126)). Only requests for this service; end date inclusive to the last microsecond; the dates are required by the form, not by the report code ([I-RPT-127](/kb/rules/i-rpt-2/#i-rpt-127)). Counts by URL ([I-RPT-128](/kb/rules/i-rpt-2/#i-rpt-128)), by day ([I-RPT-129](/kb/rules/i-rpt-2/#i-rpt-129)) or by referenced document ([I-RPT-130](/kb/rules/i-rpt-2/#i-rpt-130)). Permission: [I-RPT-163](/kb/rules/i-rpt-2/#i-rpt-163).

### ISD Invoice Register
Filters: view (purchase, distribution, recipient), company, dates or range, registrations ([I-RPT-131](/kb/rules/i-rpt-2/#i-rpt-131) to [I-RPT-133](/kb/rules/i-rpt-2/#i-rpt-133)). Views: [I-RPT-135](/kb/rules/i-rpt-2/#i-rpt-135) to [I-RPT-139](/kb/rules/i-rpt-2/#i-rpt-139); recipient state matching: [I-RPT-134](/kb/rules/i-rpt-2/#i-rpt-134); footer: [I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140). The supplier and purchase reference filters restrict the purchase view only ([I-RPT-138](/kb/rules/i-rpt-2/#i-rpt-138), [I-RPT-139](/kb/rules/i-rpt-2/#i-rpt-139)). Permission: [I-RPT-164](/kb/rules/i-rpt-2/#i-rpt-164).

### Summary of ITC Availed
Filters: company, optional GSTIN, date range, basis ([I-RPT-141](/kb/rules/i-rpt-2/#i-rpt-141), [I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142)). Rows are credit classes with children; columns integrated, central, state, cess ([I-RPT-143](/kb/rules/i-rpt-2/#i-rpt-143) to [I-RPT-148](/kb/rules/i-rpt-2/#i-rpt-148)). Footer adds parent rows only ([I-RPT-149](/kb/rules/i-rpt-2/#i-rpt-149)). Permission: [I-RPT-165](/kb/rules/i-rpt-2/#i-rpt-165).

## Porting notes

### Framework assumptions
- Report access, row permissions, total rows and prepared mode are supplied by the framework and must be rebuilt ([I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) to [I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170)).
- Record restrictions reach report rows only through declared link columns, and most queries here are built without permission conditions. Decide deliberately what each report should hide: customs bills ([I-RPT-171](/kb/rules/i-rpt-2/#i-rpt-171)), account analysis ([I-RPT-172](/kb/rules/i-rpt-2/#i-rpt-172)), sales customers ([I-RPT-176](/kb/rules/i-rpt-2/#i-rpt-176)), inward registers ([I-RPT-177](/kb/rules/i-rpt-2/#i-rpt-177)), rate analysis ([I-RPT-178](/kb/rules/i-rpt-2/#i-rpt-178)), party registrations ([I-RPT-179](/kb/rules/i-rpt-2/#i-rpt-179)). The advance report relies on the same framework filtering ([I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032)).
- Permission checks on callable methods are narrow ([I-RPT-122](/kb/rules/i-rpt-2/#i-rpt-122), [I-RPT-173](/kb/rules/i-rpt-2/#i-rpt-173) to [I-RPT-175](/kb/rules/i-rpt-2/#i-rpt-175)).
- The HSN export recognises the total row by its label, which a translation can break ([I-RPT-112](/kb/rules/i-rpt-1/#i-rpt-112)). The export also takes the rows the browser sends and ignores grid column filtering ([I-RPT-110](/kb/rules/i-rpt-1/#i-rpt-110), [I-RPT-111](/kb/rules/i-rpt-1/#i-rpt-111)).
- The GSTIN Status update button puts party names into HTML attributes unescaped ([I-RPT-121](/kb/rules/i-rpt-2/#i-rpt-121)).
- The repair writes values directly, bypassing document events ([I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048)), and changes site-wide field settings even from a lookup ([I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046)).
- Some filter defaults and checks exist only in the browser, including the HSN split date ([I-RPT-103](/kb/rules/i-rpt-1/#i-rpt-103)) and totals logic ([I-RPT-080](/kb/rules/i-rpt-1/#i-rpt-080), [I-RPT-100](/kb/rules/i-rpt-1/#i-rpt-100), [I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140), [I-RPT-149](/kb/rules/i-rpt-2/#i-rpt-149)).
- The log lookup for invoices skips row permissions and relies on already filtered party values ([I-RPT-016](/kb/rules/i-rpt-1/#i-rpt-016)).

### Concurrency hazards
- Repair batches commit as they go, so partial progress is possible, and rows are updated by name without rechecking concurrent corrections ([I-RPT-049](/kb/rules/i-rpt-1/#i-rpt-049)).
- The prepared-mode timer can race with normal completion ([I-RPT-170](/kb/rules/i-rpt-2/#i-rpt-170)).

### Performance hot spots
- Tree filters read bounds once per selection ([I-RPT-041](/kb/rules/i-rpt-1/#i-rpt-041)).
- Sales and HSN reports fetch all item rows before filtering by category or HSN ([I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090), [I-RPT-106](/kb/rules/i-rpt-1/#i-rpt-106)).

### Fragile areas
- Several queries request no order or limit, so output order depends on the database ([I-RPT-005](/kb/rules/i-rpt-1/#i-rpt-005), [I-RPT-129](/kb/rules/i-rpt-2/#i-rpt-129)); rate bucket ordering is not guaranteed numeric ([I-RPT-116](/kb/rules/i-rpt-1/#i-rpt-116)).
- The advance allocation query selects an unaggregated reference amount under grouping ([I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034)).
- Sales subtotals and purchase parent counts can count one voucher more than once ([I-RPT-078](/kb/rules/i-rpt-1/#i-rpt-078), [I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098)).
- The registration repair always uses the first registration ([I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048)).
- The status repaint edits screen cells only ([I-RPT-125](/kb/rules/i-rpt-2/#i-rpt-125)); repeated loads can add several click handlers ([I-RPT-122](/kb/rules/i-rpt-2/#i-rpt-122)).
- The forced lookup response omits blocked status, and a number the public service does not know is stored as status Invalid, which the report can neither filter nor colour ([I-RPT-124](/kb/rules/i-rpt-2/#i-rpt-124)).
- The ITC-04 period code is chosen by containment, so a partial or backwards range can still get a code ([I-RPT-061](/kb/rules/i-rpt-1/#i-rpt-061)).

## Open questions

- Which reference amount survives when one payment has several references, and will a strict database reject the grouped query ([I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034))?
- Is ignoring inward cess in the inward HSN summary intended, or should the inward query supply the field the summary reads ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108))?
- Does job work export work for users other than Administrator? The permission check names a report where a document type is expected, so a not-found failure is expected but was not executed ([I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060)).
- Should address registrations really require a name in both party masters when either uses naming series ([I-RPT-119](/kb/rules/i-rpt-1/#i-rpt-119))?

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-rpt-1/) | I-RPT-001 to I-RPT-120 |
| [Part 2](/kb/rules/i-rpt-2/) | I-RPT-121 to I-RPT-180 |
