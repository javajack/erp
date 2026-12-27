---
title: "GST returns (part 3): GSTR-1 portal, filing and exports"
description: "The government section format, portal downloads, books-versus-portal comparison, filing state, adjustment journals and exports for GSTR-1."
sidebar:
  order: 97
---

Everything on this part is [India]. "Portal" means the government GST system. The books rules are in part 2.

## Requirements: portal section format

### GSTR-R-101 Section registry and direction

The system must convert a portal payload section by section in a fixed order (registered, large consumer, export, other consumer, nil, registered notes, unregistered notes, HSN, documents, advances received, advances adjusted, operator, summary), merging by subtype, skipping empty or unknown keys ([I-GSTR1-054](/kb/rules/i-gstr1-1/#i-gstr1-054)). Writing regroups rows by portal key (five registered variants to b2b, two export to exp, three HSN to hsn, two operator to supeco) and writes each section that has a writer and rows; the summary is never written ([I-GSTR1-056](/kb/rules/i-gstr1-1/#i-gstr1-056)). Only subcategory data is written: quarterly side lists, rounding difference and timestamps never reach the upload ([I-GSTR1-301](/kb/rules/i-gstr1-3/#i-gstr1-301)).

### GSTR-R-102 Shared mapping rules

Only listed keys present in the input are mapped, explicit blanks kept; defaults apply only if truthy or zero and the row wins; unknown codes pass through; group header comes from the first row; blank cleanup removes null, empty string, empty map and empty list dictionary entries but keeps zero, false and list positions; reversing a key table with a collision is an error ([I-GSTR1-057](/kb/rules/i-gstr1-1/#i-gstr1-057)). Dates are day-month-year on the portal and year-month-day inside; a known state number expands to "number-name" on read and is cut back on write; differential percentage is dropped when false or zero ([I-GSTR1-058](/kb/rules/i-gstr1-1/#i-gstr1-058)). Supply type on write is INTRA when the place code equals the seller GSTIN's first two characters, else INTER. Refusal: no seller GSTIN ([I-GSTR1-059](/kb/rules/i-gstr1-1/#i-gstr1-059)).

Field correspondence tables must be preserved per section ([I-GSTR1-257](/kb/rules/i-gstr1-3/#i-gstr1-257), [I-GSTR1-258](/kb/rules/i-gstr1-3/#i-gstr1-258), [I-GSTR1-259](/kb/rules/i-gstr1-3/#i-gstr1-259), [I-GSTR1-260](/kb/rules/i-gstr1-3/#i-gstr1-260), [I-GSTR1-261](/kb/rules/i-gstr1-3/#i-gstr1-261), [I-GSTR1-262](/kb/rules/i-gstr1-3/#i-gstr1-262), [I-GSTR1-263](/kb/rules/i-gstr1-3/#i-gstr1-263), [I-GSTR1-264](/kb/rules/i-gstr1-3/#i-gstr1-264), [I-GSTR1-265](/kb/rules/i-gstr1-3/#i-gstr1-265), [I-GSTR1-266](/kb/rules/i-gstr1-3/#i-gstr1-266), [I-GSTR1-267](/kb/rules/i-gstr1-3/#i-gstr1-267)). Item wrappers: read over zero defaults (an explicit null from the portal replaces the zero); document totals add non-blank item amounts without rounding; wrapped items are numbered from 1 on write ([I-GSTR1-060](/kb/rules/i-gstr1-1/#i-gstr1-060)). Sign changes touch only non-blank fields ([I-GSTR1-061](/kb/rules/i-gstr1-1/#i-gstr1-061)).

### GSTR-R-103 Per-section read and write

| Section | Read | Write | Rules |
|---|---|---|---|
| Registered invoices | Buyer GSTIN, name and group errors copied to each invoice; special types SEWP, SEWOP, DE override the reverse flag; keyed by subtype and number, duplicates overwrite | Group by buyer GSTIN; money and differential rounded to 2; a false differential removed; a stored unknown type is sent unchanged | [I-GSTR1-062](/kb/rules/i-gstr1-1/#i-gstr1-062), [I-GSTR1-063](/kb/rules/i-gstr1-1/#i-gstr1-063), [I-GSTR1-064](/kb/rules/i-gstr1-1/#i-gstr1-064) |
| Large consumer | Place from group, large consumer type added; only taxable, IGST, cess totals | Group by place; same three amounts, face value and differential rounded to 2, a false differential removed | [I-GSTR1-065](/kb/rules/i-gstr1-1/#i-gstr1-065), [I-GSTR1-066](/kb/rules/i-gstr1-1/#i-gstr1-066) |
| Other consumer | Flat rows appended under "place - rate" (missing rate is 0) | One row per stored row, not summed; money rounded to 2, rate not; supply type derived | [I-GSTR1-067](/kb/rules/i-gstr1-1/#i-gstr1-067), [I-GSTR1-068](/kb/rules/i-gstr1-1/#i-gstr1-068) |
| Registered notes | A C note negates face value and items; D keeps signs | Absolute face and item values, rounded to 2; legacy deemed-export label accepted | [I-GSTR1-069](/kb/rules/i-gstr1-1/#i-gstr1-069), [I-GSTR1-070](/kb/rules/i-gstr1-1/#i-gstr1-070) |
| Unregistered notes | C negates document value and item taxable, IGST, cess | Absolute values rounded to 2; place omitted for EXPWP and EXPWOP | [I-GSTR1-071](/kb/rules/i-gstr1-1/#i-gstr1-071), [I-GSTR1-072](/kb/rules/i-gstr1-1/#i-gstr1-072) |
| Exports | Buckets WPAY and WOPAY, empty group keeps a bucket; flat items; shipping dates converted | Group by stored type; money rounded to 2 | [I-GSTR1-073](/kb/rules/i-gstr1-1/#i-gstr1-073), [I-GSTR1-074](/kb/rules/i-gstr1-1/#i-gstr1-074) |
| Advances | Flat lines over zero defaults; receipts +1, adjustments -1; a repeated place and rate replaces the earlier row | Negate adjustments again; round amounts and differential to 2; group by place under the first row's header, so later rows' differential, delete marker and errors are lost and a delete marker on the first row covers the whole place | [I-GSTR1-075](/kb/rules/i-gstr1-1/#i-gstr1-075), [I-GSTR1-076](/kb/rules/i-gstr1-1/#i-gstr1-076), [I-GSTR1-303](/kb/rules/i-gstr1-3/#i-gstr1-303) |
| Nil | Codes INTRB2B, INTRB2C, INTRAB2B, INTRAB2C; rows with all three amounts zero dropped; taxable = sum of the three rounded to 2 | Three amounts rounded to 2, total omitted | [I-GSTR1-077](/kb/rules/i-gstr1-1/#i-gstr1-077), [I-GSTR1-078](/kb/rules/i-gstr1-1/#i-gstr1-078) |
| Operator | clttx = collects, paytx = pays; keyed by operator GSTIN, duplicates overwrite | Only net supply value rounded; tax amounts sent as stored; a row without type fails | [I-GSTR1-079](/kb/rules/i-gstr1-1/#i-gstr1-079), [I-GSTR1-080](/kb/rules/i-gstr1-1/#i-gstr1-080) |
| Documents | Nature codes 1 to 12; keyed by nature and first serial; unknown numeric code or missing first serial fails | Excluded ranges skipped; numbered from 1 per nature; drafts added to cancelled | [I-GSTR1-081](/kb/rules/i-gstr1-1/#i-gstr1-081), [I-GSTR1-082](/kb/rules/i-gstr1-1/#i-gstr1-082), [I-GSTR1-083](/kb/rules/i-gstr1-1/#i-gstr1-083) |
| HSN | Legacy data list and split b2b, b2c lists; document value = taxable + four taxes rounded to 2; same HSN, unit, rate overwrites | Separate counter per list; quantity and money rounded to 2; description trimmed to 30 characters; a hyphenated unit on an HSN starting 99 is written as NA | [I-GSTR1-084](/kb/rules/i-gstr1-1/#i-gstr1-084), [I-GSTR1-085](/kb/rules/i-gstr1-1/#i-gstr1-085), [I-GSTR1-086](/kb/rules/i-gstr1-1/#i-gstr1-086) |

Nature codes in order: outward invoices, inward from unregistered, revised invoice, debit note, credit note, receipt voucher, payment voucher, refund voucher, job-work challan, approval challan, liquid gas challan, other challan ([I-GSTR1-081](/kb/rules/i-gstr1-1/#i-gstr1-081)). A general mapper used for other government files copies truthy or zero defaults, skips missing or empty values (zero and False are kept, except in fields marked discard-if-zero, which are skipped when false), applies per-field formatters, rounds listed float fields to 2 and, for job work, accumulates totals without rounding; a numeric place string expands to "number-name" (an unknown number yields the literal text None as the name) ([I-GSTR1-092](/kb/rules/i-gstr1-1/#i-gstr1-092), [I-GSTR1-093](/kb/rules/i-gstr1-1/#i-gstr1-093), [I-GSTR1-094](/kb/rules/i-gstr1-1/#i-gstr1-094), [I-GSTR1-304](/kb/rules/i-gstr1-3/#i-gstr1-304)).

### GSTR-R-104 Errors reported by the portal

In error mode only rows with an error code or message are listed ([I-GSTR1-055](/kb/rules/i-gstr1-1/#i-gstr1-055)). For registered invoices and notes, large consumer and export sections, errors sent on individual invoices are not kept (group errors are), and rejected document ranges and operator rows never appear ([I-GSTR1-302](/kb/rules/i-gstr1-3/#i-gstr1-302)). The error view lists category, code, message, invoice, buyer and place without totals ([I-GSTR1-235](/kb/rules/i-gstr1-2/#i-gstr1-235)).

### GSTR-R-105 Customer names from downloads

For registered invoices and registered notes, names are resolved once per section read and stored on rows; a Customer created later does not refresh them ([I-GSTR1-306](/kb/rules/i-gstr1-3/#i-gstr1-306)).

## Requirements: access, login and downloads

### GSTR-R-106 Portal availability

Comparison and filing through the portal need: general API switch, a secret, production mode, the GSTR-1 API switch and a Returns credential for the GSTIN ([I-GSTR1-105](/kb/rules/i-gstr1-1/#i-gstr1-105)). A login is needed before generation when the filing status or preference is unknown, a filed period has no filed data, or a non-filed period has no unfiled data while unfiled comparison is on; a quarterly closing month also inspects the two earlier months and needs login if fewer than two of their logs exist (an earlier month with filed data is skipped). Refusal: a period that is not six characters ([I-GSTR1-107](/kb/rules/i-gstr1-1/#i-gstr1-107)).

### GSTR-R-107 Login and verification codes

- Requests to the code endpoints require read permission on Company and, for the company of the GSTIN, read access to GST Inward Supply (login code) or GST Return Log (verification code) (GSTIN to company by company GSTIN, else linked address); "All" without a company and unlinked GSTINs are refused; the verification code also needs write access to GSTR-1 ([I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121), [I-GSTR1-307](/kb/rules/i-gstr1-3/#i-gstr1-307)).
- Session setup needs a Returns credential (no password); sandbox is refused; a payload failing its integrity tag is refused; an authorisation failure restarts login ([I-GSTR1-256](/kb/rules/i-gstr1-3/#i-gstr1-256)). Disabled API or missing credential is refused ([I-GSTR1-122](/kb/rules/i-gstr1-2/#i-gstr1-122)).
- A successful code caches authentication for 15 minutes; a missing code outside a background job clears the token and asks for a new one; in a worker it raises invalid token ([I-GSTR1-123](/kb/rules/i-gstr1-2/#i-gstr1-123)). If the new request neither succeeds nor is refused, the source fails with an unexplained error ([I-GSTR1-305](/kb/rules/i-gstr1-3/#i-gstr1-305)).
- A token is stored only when the response carries one; expiry = now + min(portal value, 360) minutes ([I-GSTR1-255](/kb/rules/i-gstr1-3/#i-gstr1-255)).
- The electronic verification code is requested with PAN and form type; an unusable token restarts login first ([I-GSTR1-124](/kb/rules/i-gstr1-2/#i-gstr1-124)).

### GSTR-R-108 Token renewal

Every 10 minutes the system must renew Returns sessions expiring from now (inclusive) to now + 60 minutes (exclusive), only when the API is enabled and not sandbox and, unless keep-logged-in is on, between hour 8 (inclusive) and 20 (exclusive). Each registration is committed separately and failures logged ([I-GSTR1-125](/kb/rules/i-gstr1-2/#i-gstr1-125)). A renewal is not sent for a missing or expired token; an authorisation failure clears only the credential matching GSTIN, username and old token ([I-GSTR1-254](/kb/rules/i-gstr1-3/#i-gstr1-254)). The renewal writes the new token, expiry and session key ([I-GSTR1-308](/kb/rules/i-gstr1-3/#i-gstr1-308)).

### GSTR-R-109 Choose and request sections

Download only when the stored portal snapshot for the filing status is empty. Filed returns: fetch the summary first, then only the sections it names whose record count is not zero (a missing count still requests it), none if the nil marker is non-empty (including "N"), operator and amendment sections never ([I-GSTR1-115](/kb/rules/i-gstr1-1/#i-gstr1-115), [I-GSTR1-116](/kb/rules/i-gstr1-1/#i-gstr1-116)). Otherwise request B2B, B2CL, B2CS, CDNR, CDNUR, EXP, NIL, AT, TXP, SUPECO, HSNSUM, DOCISS. Refusal: a log without company GSTIN ([I-GSTR1-115](/kb/rules/i-gstr1-1/#i-gstr1-115)).

### GSTR-R-110 Partial and queued responses

"No documents" responses are skipped; tokens with estimated minutes are collected; other error responses are skipped; successful ones merged; queued imports are recorded only after all requests succeed; an unrecognised failure aborts ([I-GSTR1-117](/kb/rules/i-gstr1-1/#i-gstr1-117)). The log records nil = marker Y; a filed raw payload replaces the raw store; the converted data replaces filed or unfiled detail and discards the reconciliation; one queued section marks the log Queued and notifies the user ([I-GSTR1-118](/kb/rules/i-gstr1-1/#i-gstr1-118)).

### GSTR-R-111 Queued download lifecycle

- A queued import is one record per GSTIN, type, period and classification holding the token and estimated time ([I-GSTR1-120](/kb/rules/i-gstr1-1/#i-gstr1-120)).
- A job every 5 minutes queues one worker per record with a token, deduplicated by record; the estimated time is ignored; the job stops itself when no record with a token remains ([I-GSTR1-126](/kb/rules/i-gstr1-2/#i-gstr1-126)).
- The worker picks the client by return type; GSTR-3B type has none ([I-GSTR1-127](/kb/rules/i-gstr1-2/#i-gstr1-127)). Each file's SHA-256 must match, then it is unpacked, decrypted and merged (objects merge, lists join, two numbers add, null never replaces) ([I-GSTR1-309](/kb/rules/i-gstr1-3/#i-gstr1-309)). The IMS client recognises only "queued" ([I-GSTR1-310](/kb/rules/i-gstr1-3/#i-gstr1-310)).
- Outcome: no documents marks the record "not found" and, for 2A, clears the stored category; queued keeps polling; other errors delete the record; success clears the token and saves ([I-GSTR1-128](/kb/rules/i-gstr1-2/#i-gstr1-128)).
- GSTR-1 files merge one level deep into filed or unfiled detail; an empty payload is refused; the log is marked Generated even with other files outstanding ([I-GSTR1-119](/kb/rules/i-gstr1-1/#i-gstr1-119)).
- A failed download rolls back, so the record is polled again although deletion was requested; a lost login clears the token ([I-GSTR1-311](/kb/rules/i-gstr1-3/#i-gstr1-311)). The new system must decide this explicitly.

### GSTR-R-112 Filing status, locks and filed GSTR-3B

- Stored status is reused; otherwise the public list for the financial year gives the first GSTR-1 entry for the period, else Not Filed. An empty public response fails instead ([I-GSTR1-108](/kb/rules/i-gstr1-1/#i-gstr1-108)).
- Acknowledgement sync keeps GSTR-1 entries (later duplicate wins), requires a parsable filing date for every entry (one bad date stops the batch), updates a log only when the acknowledgement number differs, and inserts missing logs ([I-GSTR1-110](/kb/rules/i-gstr1-1/#i-gstr1-110)).
- The filed-through date of the registration must be raised to the end of the latest filed month under a row lock, never lowered, even when nothing else changed; a missing registration record is created ([I-GSTR1-111](/kb/rules/i-gstr1-1/#i-gstr1-111)).
- Filed GSTR-3B entries are saved on every sync ([I-GSTR1-112](/kb/rules/i-gstr1-1/#i-gstr1-112)).
- A filed log without acknowledgement triggers a non-throwing public refresh when the API is enabled and not in sandbox mode ([I-GSTR1-174](/kb/rules/i-gstr1-2/#i-gstr1-174)).
- One IMS log for all periods per registration ([I-GSTR1-114](/kb/rules/i-gstr1-1/#i-gstr1-114)).

## Requirements: return period log, cache and generation

### GSTR-R-113 The return period log

A log is identified by return type, period and GSTIN; existing logs are returned unchanged; creation resolves the company and needs Company read and log create permission ([I-GSTR1-095](/kb/rules/i-gstr1-1/#i-gstr1-095)). It stores generation status (blank, In Progress, Generated, Failed, plus the undeclared Queued), attachments (filed, unfiled, books, reconciliation and summaries, raw portal, upload errors, authenticated summary), latest and nil flags ([I-GSTR1-096](/kb/rules/i-gstr1-1/#i-gstr1-096)). Read, create and write go to four accounting roles, delete to managers only; logs are application-created ([I-GSTR1-097](/kb/rules/i-gstr1-1/#i-gstr1-097), [I-GSTR1-280](/kb/rules/i-gstr1-3/#i-gstr1-280)).

### GSTR-R-114 Stored snapshots

Snapshots are private compressed JSON files ([I-GSTR1-102](/kb/rules/i-gstr1-1/#i-gstr1-102)). A missing file record reads as empty; a missing physical file clears the pointer; an update to a pointer with no file record fails ([I-GSTR1-100](/kb/rules/i-gstr1-1/#i-gstr1-100), [I-GSTR1-285](/kb/rules/i-gstr1-3/#i-gstr1-285)). Writing a detail snapshot stamps its creation time and removes its summary, optionally reconciliation too ([I-GSTR1-101](/kb/rules/i-gstr1-1/#i-gstr1-101)). Deleting cascades: detail removes summary; filed also removes unfiled ([I-GSTR1-103](/kb/rules/i-gstr1-1/#i-gstr1-103)). Raw portal reads and writes are serialised by a lock on type, period and GSTIN, merging top-level keys only when overwrite is off (the queued-download saver) and otherwise replacing the stored payload, and invalidating the section summary ([I-GSTR1-104](/kb/rules/i-gstr1-1/#i-gstr1-104)). The files required are always books; with the portal also reconciliation, and filed (status Filed) or unfiled (when comparison is on), each with its summary; the cache is complete only when latest and all present ([I-GSTR1-106](/kb/rules/i-gstr1-1/#i-gstr1-106)). Summaries are reused only on a latest log, else rebuilt; a newly built reconciliation summary gets the negative amendment row when one is available ([I-GSTR1-149](/kb/rules/i-gstr1-2/#i-gstr1-149), [I-GSTR1-150](/kb/rules/i-gstr1-2/#i-gstr1-150)).

### GSTR-R-115 Generation request

1. Refuse if the log is In Progress or Queued ([I-GSTR1-173](/kb/rules/i-gstr1-2/#i-gstr1-173)).
2. Default empty preference to Monthly; a changed preference forces a books rebuild; remove a named snapshot to synchronise, then books on recompute ([I-GSTR1-175](/kb/rules/i-gstr1-2/#i-gstr1-175), [I-GSTR1-170](/kb/rules/i-gstr1-2/#i-gstr1-170), [I-GSTR1-171](/kb/rules/i-gstr1-2/#i-gstr1-171)). These two actions need only read access on the form in the source.
3. Books-only returns stored data; a complete cache returns immediately; otherwise validate login only if needed ([I-GSTR1-176](/kb/rules/i-gstr1-2/#i-gstr1-176)).
4. Mark In Progress and queue the job ([I-GSTR1-177](/kb/rules/i-gstr1-2/#i-gstr1-177)). A worker failure commits Failed, notifies the user and re-raises ([I-GSTR1-178](/kb/rules/i-gstr1-2/#i-gstr1-178)).

Completion marks Generated and latest and publishes an event ([I-GSTR1-179](/kb/rules/i-gstr1-2/#i-gstr1-179)).

### GSTR-R-116 Worker logic

- Without the portal, or for a non-filed period with comparison off, build books only with status Not Filed ([I-GSTR1-142](/kb/rules/i-gstr1-2/#i-gstr1-142)).
- A missing filing preference is resolved from the yearly portal preference (Q means Quarterly, any other matched code Monthly, no matching quarter leaves it empty) ([I-GSTR1-143](/kb/rules/i-gstr1-2/#i-gstr1-143)) and propagated to every month of the April to March year for GSTR-1 and GSTR-3B logs, creating missing logs; changed logs lose latest; other unset logs are backfilled ([I-GSTR1-144](/kb/rules/i-gstr1-2/#i-gstr1-144)).
- Portal retrieval: reuse stored filed or unfiled snapshot, else download. A validation error commits Failed and falls back to books; the callback then marks the log Generated and latest ([I-GSTR1-145](/kb/rules/i-gstr1-2/#i-gstr1-145)).
- Books are reused only if latest and non-empty, else rebuilt with the date window from the log's preference and the reconciliation reset ([I-GSTR1-146](/kb/rules/i-gstr1-2/#i-gstr1-146)).
- With immediate portal data, compare, add aggregated groups to non-filed books, summarise and call back; queued work exits before the comparison ([I-GSTR1-147](/kb/rules/i-gstr1-2/#i-gstr1-147)).
- Aggregate maps are flattened to lists for display ([I-GSTR1-148](/kb/rules/i-gstr1-2/#i-gstr1-148)). Cached screen data carries status, acknowledgement, nil flag, preference, upload errors and pending actions ([I-GSTR1-141](/kb/rules/i-gstr1-2/#i-gstr1-141)).

### GSTR-R-117 Invalidation when transactions change

On submit and before cancel of sales invoices, and before an update of a submitted invoice's port, shipping bill number or date, the system must run the filed-period check (opening invoices are skipped) ([I-GSTR1-251](/kb/rules/i-gstr1-3/#i-gstr1-251)), and for customer payments with GST tax rows on submit, and taxed payments before cancel, once, for ordinary, reverse-charge and refund taxes ([I-GSTR1-253](/kb/rules/i-gstr1-3/#i-gstr1-253)).

- The posting month's log loses "latest" and a staleness event is published ([I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113)).
- When restriction is on, posting on or before the filed-through date is refused unless Administrator or the configured role; permitted back-dating adds a comment; with no cutoff, a posting dated today or earlier also adds one ([I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113)).
- A submitted sales invoice refuses a GST scope change (cancel and amend), and refuses address or place-of-supply changes while an e-invoice or e-way bill exists ([I-GSTR1-252](/kb/rules/i-gstr1-3/#i-gstr1-252)).
- Only the posting month's log is cleared, so a quarter-closing log can stay "latest" after a change in an earlier month ([I-GSTR1-282](/kb/rules/i-gstr1-3/#i-gstr1-282), [I-GSTR1-284](/kb/rules/i-gstr1-3/#i-gstr1-284)).

## Requirements: comparison

### GSTR-R-118 Comparison inputs and keys

Reuse a latest stored comparison; else walk subtypes present on either side; drop "missing in books" placeholders and old upload statuses; default shipping metadata on export portal rows ([I-GSTR1-135](/kb/rules/i-gstr1-2/#i-gstr1-135)). Other consumer, nil and advance sections are collapsed per key: sum numeric fields taken from the first row, except rate and face value; a field null on the first row can escape ([I-GSTR1-134](/kb/rules/i-gstr1-2/#i-gstr1-134)). The comparable row copies the portal row if present, else the books row, keeps rate and face value and zeroes other numbers; for these grouped rows the portal side uses only its first row, and the comparable row clears transaction type, number, date, buyer and reverse charge ([I-GSTR1-136](/kb/rules/i-gstr1-2/#i-gstr1-136)).

### GSTR-R-119 Differences and statuses

Draft counts are added to cancellations before comparing ([I-GSTR1-137](/kb/rules/i-gstr1-2/#i-gstr1-137)). Difference = books minus portal, false as zero, rounded to 2; rate and face value ignored; buyer GSTIN, place and shipping fields compared only if the template has them ([I-GSTR1-138](/kb/rules/i-gstr1-2/#i-gstr1-138)). A missing portal record means "missing in the return", a missing books record "missing in books", otherwise "mismatch" with the field names; exact matches are omitted ([I-GSTR1-139](/kb/rules/i-gstr1-2/#i-gstr1-139)).

Before filing, each books row is marked Uploaded, Not Uploaded or Mismatch, and portal-only records get a zeroed "Missing in Books" placeholder; filed returns get neither. Books and exceptions are saved ([I-GSTR1-140](/kb/rules/i-gstr1-2/#i-gstr1-140)).

## Requirements: upload, preparation and filing

### GSTR-R-120 One unfinished action

A new action is refused while any action has no status, unless forced, which marks all unfinished ones Ignored ([I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151)). Actions are reset, upload, proceed-to-file and file; each records token, request id and time (filing uses the acknowledgement); without a token no action is recorded ([I-GSTR1-109](/kb/rules/i-gstr1-1/#i-gstr1-109), [I-GSTR1-152](/kb/rules/i-gstr1-2/#i-gstr1-152)). Actions require registration access and write permission on the log; upload data is rebuilt on the server from books (delete portal-only records on, already uploaded off) and needs export permission; status polling resolves the matching processor ([I-GSTR1-180](/kb/rules/i-gstr1-2/#i-gstr1-180), [I-GSTR1-181](/kb/rules/i-gstr1-2/#i-gstr1-181)).

### GSTR-R-121 Reset

Set Not Filed, record the nil choice, send reset, record the action ([I-GSTR1-153](/kb/rules/i-gstr1-2/#i-gstr1-153)). Poll: IP stays pending; P Processed, PE Processed with errors, ER Error, unknown leaves it unfinished; any answer other than IP notifies, and P also empties unfiled detail and reconciliation ([I-GSTR1-154](/kb/rules/i-gstr1-2/#i-gstr1-154)).

### GSTR-R-122 Upload

- An empty payload exits; otherwise at least one recognised section key must be present ([I-GSTR1-155](/kb/rules/i-gstr1-2/#i-gstr1-155)).
- Set Not Filed, clear old upload errors, send and record ([I-GSTR1-156](/kb/rules/i-gstr1-2/#i-gstr1-156)).
- Poll as for reset; unknown codes remain unfinished ([I-GSTR1-157](/kb/rules/i-gstr1-2/#i-gstr1-157)). PE stores the rejected rows as the error report; only P sets Uploaded, copies books and summary to unfiled and empties the reconciliation ([I-GSTR1-158](/kb/rules/i-gstr1-2/#i-gstr1-158)).

### GSTR-R-123 Upload content filter

Nil, HSN and documents are sent whatever their upload status; quarterly side lists and rounding also skip the status filter but never reach the file ([I-GSTR1-301](/kb/rules/i-gstr1-3/#i-gstr1-301)). A legacy missing-HSN check is unreachable ([I-GSTR1-208](/kb/rules/i-gstr1-2/#i-gstr1-208)). Otherwise per key, judged by its first record: no status kept; Uploaded removed unless inclusion is on; Missing in Books flagged D when deletion is on, else removed. Stored books are unchanged ([I-GSTR1-209](/kb/rules/i-gstr1-2/#i-gstr1-209)). Inclusion and deletion default off; with the API disabled inclusion is forced on and deletion off ([I-GSTR1-207](/kb/rules/i-gstr1-2/#i-gstr1-207)). The file is normalised, converted, stripped of blanks, filtered by section and returned with GSTIN and period (fp) ([I-GSTR1-210](/kb/rules/i-gstr1-2/#i-gstr1-210)).

### GSTR-R-124 Prepare to file

Send the prepare request with the nil marker only for nil. On RET00003 or a nil request record Processed and compare at once; otherwise poll; partial and error results also go to comparison ([I-GSTR1-159](/kb/rules/i-gstr1-2/#i-gstr1-159), [I-GSTR1-160](/kb/rules/i-gstr1-2/#i-gstr1-160)). Fetch the authenticated summary; take the nil flag from it, even when it reports an error; on a summary error stop without storing the summary or comparing ([I-GSTR1-161](/kb/rules/i-gstr1-2/#i-gstr1-161)).

### GSTR-R-125 Readiness gate

Compare only top-level categories, excluding the amendment line and quarterly side lists: taxable value only for nil; record count only for documents; taxable value and four taxes otherwise; exact, no tolerance; also unvisited portal categories that are non-zero ([I-GSTR1-162](/kb/rules/i-gstr1-2/#i-gstr1-162)). No difference sets Ready to File; otherwise Not Filed and the differing categories are reported ([I-GSTR1-163](/kb/rules/i-gstr1-2/#i-gstr1-163)).

### GSTR-R-126 File

Send the stored authenticated summary with PAN and code joined by a vertical bar. RET09001 (summary stale) sets Not Filed and discards the summary; there is no separate local readiness check ([I-GSTR1-164](/kb/rules/i-gstr1-2/#i-gstr1-164)). An acknowledgement stores the PAN on the registration, marks Filed with today's date and number, raises the filed-through date and records the action; without it nothing is recorded ([I-GSTR1-165](/kb/rules/i-gstr1-2/#i-gstr1-165)). Liability is shown split into ordinary rows (flags set) and the net amendment row, without extra rounding ([I-GSTR1-166](/kb/rules/i-gstr1-2/#i-gstr1-166)).

### GSTR-R-127 Manual marking and unfiling

- Mark as filed: needs read access; query the public list even when forced; if not listed as filed, stop unless forced; mark Filed without acknowledgement, raise the filed-through date and generate ([I-GSTR1-172](/kb/rules/i-gstr1-2/#i-gstr1-172)).
- Unfile: needs write permission, locks the log, refused whenever an acknowledgement exists; with force pending actions become Ignored ([I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182)). Then delete filed and unfiled data and clear latest for a previously Filed log, set Not Filed, and only if the filed-through date equals this month end, set it to the latest earlier filed month end or clear it ([I-GSTR1-183](/kb/rules/i-gstr1-2/#i-gstr1-183)).

## Requirements: filed overview

### GSTR-R-128 Portal summary mapping

Map portal fields to counts, values, taxes and actual values, treatment totals and document counts ([I-GSTR1-268](/kb/rules/i-gstr1-3/#i-gstr1-268), [I-GSTR1-269](/kb/rules/i-gstr1-3/#i-gstr1-269)) and section codes to names, the line type winning over the section name ([I-GSTR1-270](/kb/rules/i-gstr1-3/#i-gstr1-270)). Document count = net issued; nil taxable = sum of the three treatments rounded to 2 ([I-GSTR1-088](/kb/rules/i-gstr1-1/#i-gstr1-088)). Export and operator lines need their breakdowns, else the whole summary is discarded ([I-GSTR1-089](/kb/rules/i-gstr1-1/#i-gstr1-089)). Categories in fixed order, zero rows hidden; contribution flags as in books; the measure is count plus taxable plus four taxes rounded to 2 ([I-GSTR1-090](/kb/rules/i-gstr1-1/#i-gstr1-090)). Amended parent rows of present categories are pooled into one net amendment liability row with record count 0, added when its measure is not zero ([I-GSTR1-091](/kb/rules/i-gstr1-1/#i-gstr1-091)).

## Requirements: adjustment journals

### GSTR-R-129 Rounding journal

After a successful filing or mark-as-filed the system may offer it, then the reverse-charge journal once the first closes ([I-GSTR1-225](/kb/rules/i-gstr1-2/#i-gstr1-225), [I-GSTR1-233](/kb/rules/i-gstr1-2/#i-gstr1-233), [I-GSTR1-239](/kb/rules/i-gstr1-2/#i-gstr1-239)). Needs journal create right, output accounts and a round-off account ([I-GSTR1-185](/kb/rules/i-gstr1-2/#i-gstr1-185)). Lines: skip taxable value and zero amounts; IGST, CGST, SGST to their accounts, cess to the first of ad valorem and non ad valorem; debit positive residual, credit negative; balance the net on round-off ([I-GSTR1-226](/kb/rules/i-gstr1-2/#i-gstr1-226)).

### GSTR-R-130 Reverse-charge journal

The source sums the tax-row amounts of submitted reverse-charge sales in the window (the month, or the whole quarter for a quarterly filer in the closing month) by account where the tax type is set, ignoring company, GSTIN and account list, and proposes positive sums as debit, negative as credit; no balancing line. Nothing is proposed without the journal create right or with an empty list of sales reverse-charge accounts ([I-GSTR1-184](/kb/rules/i-gstr1-2/#i-gstr1-184)). The new system must scope by company and registration; see Do not copy.

### GSTR-R-131 Saving and posting

The user confirms posting date (default period end) and auto submit (default on) ([I-GSTR1-227](/kb/rules/i-gstr1-2/#i-gstr1-227)). Saving creates a draft; submission only for auto submit; the source always writes the reverse-charge remark ([I-GSTR1-186](/kb/rules/i-gstr1-2/#i-gstr1-186)).

- Account-currency rows are rounded at field precision, converted by exchange rate and rounded again; foreign accounts need multi-currency mode; a zero row is refused ([I-GSTR1-247](/kb/rules/i-gstr1-3/#i-gstr1-247)).
- Both sides on one row and a non-zero difference are refused ([I-GSTR1-248](/kb/rules/i-gstr1-3/#i-gstr1-248)).
- Posting: Dr each debit line account, Cr each credit line account. Refused for closed accounting period, disabled account, frozen date, closed period, opening entry after period close, or a single-row batch; the accounting-period and frozen-date refusals have role exemptions ([I-GSTR1-249](/kb/rules/i-gstr1-3/#i-gstr1-249)).
- Cancellation posts the swapped amounts, keeping the source date in a mutable ledger or dated on the cancellation day in an immutable one, with the same period checks; it cancels linked exchange gain or loss journals, runs withholding cancellation and unlinks advance and asset references ([I-GSTR1-250](/kb/rules/i-gstr1-3/#i-gstr1-250)).

The general ledger rules of the core pages apply.

### GSTR-R-132 Ledger balance shown beside the return

Credit minus debit of the configured Output accounts for company, GSTIN and the books window, IGST, CGST, SGST and combined cess; absent shows zero; no cancellation filter is applied explicitly. The query is refused when the company has no Output account row ([I-GSTR1-187](/kb/rules/i-gstr1-2/#i-gstr1-187), [I-GSTR1-224](/kb/rules/i-gstr1-2/#i-gstr1-224), [I-GSTR1-286](/kb/rules/i-gstr1-3/#i-gstr1-286)).

## Requirements: exports

### GSTR-R-133 Common rules

Every download reads only stored files; nothing is generated, and missing data fails ([I-GSTR1-293](/kb/rules/i-gstr1-3/#i-gstr1-293)). All four downloads (government spreadsheet, books workbook, reconciliation workbook and JSON) need registration access and GSTR-1 export permission ([I-GSTR1-192](/kb/rules/i-gstr1-2/#i-gstr1-192), [I-GSTR1-200](/kb/rules/i-gstr1-2/#i-gstr1-200), [I-GSTR1-202](/kb/rules/i-gstr1-2/#i-gstr1-202), [I-GSTR1-207](/kb/rules/i-gstr1-2/#i-gstr1-207)). File name: GSTR-1, kind (Gov, Books, Reconcile), GSTIN, period, plus the single section or "multi-section" for government files ([I-GSTR1-190](/kb/rules/i-gstr1-2/#i-gstr1-190)). Section names are not validated; unknown ones contribute nothing ([I-GSTR1-294](/kb/rules/i-gstr1-3/#i-gstr1-294)). The user's section choice is one stored value ([I-GSTR1-191](/kb/rules/i-gstr1-2/#i-gstr1-191), [I-GSTR1-295](/kb/rules/i-gstr1-3/#i-gstr1-295), [I-GSTR1-230](/kb/rules/i-gstr1-2/#i-gstr1-230)); an empty selection is refused in the browser ([I-GSTR1-231](/kb/rules/i-gstr1-2/#i-gstr1-231), [I-GSTR1-232](/kb/rules/i-gstr1-2/#i-gstr1-232)).

### GSTR-R-134 Government spreadsheet and JSON

Spreadsheet source = filed snapshot if present else books ([I-GSTR1-192](/kb/rules/i-gstr1-2/#i-gstr1-192)); the JSON is always built from the stored books ([I-GSTR1-207](/kb/rules/i-gstr1-2/#i-gstr1-207)). The steps below are the spreadsheet's. Expand item rows (registered, large consumer, export, notes), differential x 100 ([I-GSTR1-193](/kb/rules/i-gstr1-2/#i-gstr1-193)). Overlay aggregated groups, drop placeholders and excluded ranges, add drafts to cancelled, and make note and adjusted-advance numbers absolute unless the document type is D ([I-GSTR1-194](/kb/rules/i-gstr1-2/#i-gstr1-194)). HSN rows are routed to legacy, b2b or b2c sheets ([I-GSTR1-189](/kb/rules/i-gstr1-2/#i-gstr1-189), [I-GSTR1-195](/kb/rules/i-gstr1-2/#i-gstr1-195)). Template V2.1 from May 2025 else V2.0, filled by column position from row 5 ([I-GSTR1-196](/kb/rules/i-gstr1-2/#i-gstr1-196), [I-GSTR1-271](/kb/rules/i-gstr1-3/#i-gstr1-271)). Column order per sheet is the contract ([I-GSTR1-197](/kb/rules/i-gstr1-2/#i-gstr1-197), [I-GSTR1-198](/kb/rules/i-gstr1-2/#i-gstr1-198), [I-GSTR1-199](/kb/rules/i-gstr1-2/#i-gstr1-199)).

### GSTR-R-135 Books workbook

One invoice sheet (registered, large consumer, export, other consumer, notes), other consumer totals copied to item columns, placeholders removed, no totals ([I-GSTR1-200](/kb/rules/i-gstr1-2/#i-gstr1-200), [I-GSTR1-201](/kb/rules/i-gstr1-2/#i-gstr1-201)). Extra sheets for nil, HSN, advances, documents only when they have rows; operator supplies appear nowhere ([I-GSTR1-289](/kb/rules/i-gstr1-3/#i-gstr1-289), [I-GSTR1-290](/kb/rules/i-gstr1-3/#i-gstr1-290), [I-GSTR1-291](/kb/rules/i-gstr1-3/#i-gstr1-291)). Stored rows are not transformed: signs kept, excluded ranges listed, drafts not added ([I-GSTR1-292](/kb/rules/i-gstr1-3/#i-gstr1-292)).

- The download is refused without GST Return Log registration access and GSTR-1 export permission; a missing log or an unreadable books file fails. ([I-GSTR1-200](/kb/rules/i-gstr1-2/#i-gstr1-200))

### GSTR-R-136 Reconciliation workbook

Uses the stored comparison without recomparing ([I-GSTR1-296](/kb/rules/i-gstr1-3/#i-gstr1-296)). Summary sheet holds the non-subtype rows (amounts are books minus portal) ([I-GSTR1-202](/kb/rules/i-gstr1-2/#i-gstr1-202)); category sheets in fixed order with paired Books and GSTR-1 bands; a category with no rows gets no sheet and operator supplies are never exported ([I-GSTR1-203](/kb/rules/i-gstr1-2/#i-gstr1-203)). Taxable difference = books minus portal; tax difference = sum of four tax differences; no rounding ([I-GSTR1-204](/kb/rules/i-gstr1-2/#i-gstr1-204)). Columns per sheet type ([I-GSTR1-205](/kb/rules/i-gstr1-2/#i-gstr1-205), [I-GSTR1-206](/kb/rules/i-gstr1-2/#i-gstr1-206)); identity columns come from the portal record, else books ([I-GSTR1-297](/kb/rules/i-gstr1-3/#i-gstr1-297)). Differing pairs are highlighted exactly ([I-GSTR1-298](/kb/rules/i-gstr1-3/#i-gstr1-298)); drafts can make cancelled cells look different ([I-GSTR1-299](/kb/rules/i-gstr1-3/#i-gstr1-299)). Export styling must be local to each file ([I-GSTR1-300](/kb/rules/i-gstr1-3/#i-gstr1-300)).

## Requirements: screen behaviour

These are user interface behaviours of the source. The new system must keep the protective checks; layout is free.

### GSTR-R-137 Selection and defaults

Company, company GSTIN, year and month are required; the GSTIN list excludes ISD registrations; years from the current year down to 2017 (July onward in 2017, up to the current month this year), defaulting to the previous month; changing company, registration, month, year or preference clears results, and a registration or month change reloads the preference (Monthly fallback) ([I-GSTR1-167](/kb/rules/i-gstr1-2/#i-gstr1-167), [I-GSTR1-168](/kb/rules/i-gstr1-2/#i-gstr1-168), [I-GSTR1-211](/kb/rules/i-gstr1-2/#i-gstr1-211), [I-GSTR1-212](/kb/rules/i-gstr1-2/#i-gstr1-212), [I-GSTR1-213](/kb/rules/i-gstr1-2/#i-gstr1-213), [I-GSTR1-214](/kb/rules/i-gstr1-2/#i-gstr1-214), [I-GSTR1-215](/kb/rules/i-gstr1-2/#i-gstr1-215), [I-GSTR1-188](/kb/rules/i-gstr1-2/#i-gstr1-188), [I-GSTR1-288](/kb/rules/i-gstr1-3/#i-gstr1-288)). A GSTR-1 return log offers opening the matching return ([I-GSTR1-098](/kb/rules/i-gstr1-1/#i-gstr1-098), [I-GSTR1-099](/kb/rules/i-gstr1-1/#i-gstr1-099)).

### GSTR-R-138 Tabs and actions

Tabs: books, unfiled, filed or draft, reconcile, errors; a tab without data is hidden (the errors tab whenever there are no errors), and in Ready to File the books, unfiled and reconcile tabs are hidden and the filing tab is activated ([I-GSTR1-218](/kb/rules/i-gstr1-2/#i-gstr1-218)). Primary action: Generate by default; Upload when Not Filed (proceed instead for nil); proceed when Uploaded; file when Ready to File; once data is loaded, a changed nil flag selects Reset in every state except Not Filed, overriding Generate, proceed and file; with existing data, no primary action is set up for a Filed return or when API access is disabled ([I-GSTR1-219](/kb/rules/i-gstr1-2/#i-gstr1-219), [I-GSTR1-229](/kb/rules/i-gstr1-2/#i-gstr1-229)). The nil choice shows only with no records and a non-Filed status; the source never offers it to quarterly filers ([I-GSTR1-220](/kb/rules/i-gstr1-2/#i-gstr1-220)). Staleness events warn the matching open form; missing-credentials and generation-failure events are not filtered by the form's selection ([I-GSTR1-216](/kb/rules/i-gstr1-2/#i-gstr1-216), [I-GSTR1-217](/kb/rules/i-gstr1-2/#i-gstr1-217), [I-GSTR1-284](/kb/rules/i-gstr1-3/#i-gstr1-284)). Summary tree and detail views, columns and filters ([I-GSTR1-221](/kb/rules/i-gstr1-2/#i-gstr1-221), [I-GSTR1-222](/kb/rules/i-gstr1-2/#i-gstr1-222), [I-GSTR1-228](/kb/rules/i-gstr1-2/#i-gstr1-228), [I-GSTR1-234](/kb/rules/i-gstr1-2/#i-gstr1-234), [I-GSTR1-272](/kb/rules/i-gstr1-3/#i-gstr1-272), [I-GSTR1-273](/kb/rules/i-gstr1-3/#i-gstr1-273), [I-GSTR1-274](/kb/rules/i-gstr1-3/#i-gstr1-274), [I-GSTR1-275](/kb/rules/i-gstr1-3/#i-gstr1-275), [I-GSTR1-276](/kb/rules/i-gstr1-3/#i-gstr1-276), [I-GSTR1-277](/kb/rules/i-gstr1-3/#i-gstr1-277), [I-GSTR1-278](/kb/rules/i-gstr1-3/#i-gstr1-278), [I-GSTR1-279](/kb/rules/i-gstr1-3/#i-gstr1-279)).

### GSTR-R-139 Confirmations

- Upload with drafts present must warn they are omitted ([I-GSTR1-241](/kb/rules/i-gstr1-2/#i-gstr1-241)). Reset warns saved details are removed ([I-GSTR1-242](/kb/rules/i-gstr1-3/#i-gstr1-242)).
- Mark as filed: if the portal does not list it, ask before forcing; manual undo asks confirmation (Back to Upload does not), and the undo call in effect always forces ([I-GSTR1-233](/kb/rules/i-gstr1-2/#i-gstr1-233), [I-GSTR1-244](/kb/rules/i-gstr1-3/#i-gstr1-244)).
- Proceed result: Ready to File or back to Upload with differing categories and an offer to synchronise unfiled data ([I-GSTR1-243](/kb/rules/i-gstr1-3/#i-gstr1-243)).
- Filing dialog: PAN mandatory, five letters, four digits, one letter (checked on a trimmed, upper-cased copy; original sent); code then confirmation; the source accepts an unticked confirmation ([I-GSTR1-236](/kb/rules/i-gstr1-2/#i-gstr1-236), [I-GSTR1-237](/kb/rules/i-gstr1-2/#i-gstr1-237), [I-GSTR1-238](/kb/rules/i-gstr1-2/#i-gstr1-238)). RET13506 asks again for the code; RET09001 returns to upload ([I-GSTR1-239](/kb/rules/i-gstr1-2/#i-gstr1-239)).

### GSTR-R-140 Polling and login resume

Status polls wait 2, 3, 15, 30, 60, 120, 300, 600, 720 seconds; a resumed request polls at once; a response without status stops; after the last delay one further poll is scheduled with no delay, and an IP answer from it is treated as final ([I-GSTR1-245](/kb/rules/i-gstr1-3/#i-gstr1-245), [I-GSTR1-246](/kb/rules/i-gstr1-3/#i-gstr1-246)). A login challenge loops until it succeeds and then retries the request ([I-GSTR1-240](/kb/rules/i-gstr1-2/#i-gstr1-240)). Notifications: P success, PE partial, ER error, sent for upload and reset once the status leaves IP; the pre-filing check notifies only on a mismatch ([I-GSTR1-129](/kb/rules/i-gstr1-2/#i-gstr1-129)).

## Worked examples

**Readiness** ([I-GSTR1-162](/kb/rules/i-gstr1-2/#i-gstr1-162)). Books b2b: taxable 100,000.00, IGST 18,000.00. Portal: taxable 100,000.00, IGST 18,000.01. The category differs (no tolerance), so status becomes Not Filed. Nil supplies compare taxable value only.

**Cutoff** ([I-GSTR1-111](/kb/rules/i-gstr1-1/#i-gstr1-111), [I-GSTR1-183](/kb/rules/i-gstr1-2/#i-gstr1-183)). Filed-through 30 June. Syncing a filed July raises it to 31 July. Unfiling an unacknowledged July restores 30 June; unfiling June leaves 31 July unchanged.

**Upload filter** ([I-GSTR1-209](/kb/rules/i-gstr1-2/#i-gstr1-209)). Key INV-1 Uploaded (removed), INV-2 Mismatch (kept), INV-3 Missing in Books with deletion on (kept, flag D), INV-4 without status (kept).
