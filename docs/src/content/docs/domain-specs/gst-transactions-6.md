---
title: "GST on transactions (part 6: further requirements for the government API clients, registration checks, turnover records and e-way bill upkeep)"
description: "Further requirements for portal protocols, return-service calls, filing evidence, GSTIN status, settings checks, turnover records and e-way bill handling."
sidebar:
  order: 84
---

This part completes the earlier parts for e-invoice, e-way bill, gstin and pan checks and the government api clients. It continues [part 1](/domain-specs/gst-transactions/), [part 2](/domain-specs/gst-transactions-2/), [part 3](/domain-specs/gst-transactions-3/) and [part 4](/domain-specs/gst-transactions-4/). All requirements here are [India]. The preparation and filing of returns belongs to the gst-returns page; this page states only what the portal clients send, receive and record. Action codes are the portal's interface values and must be sent as written.

## 4. Requirements (further)

### Portal protocol, encryption and credentials

#### GST-R-401 One-time password outcomes returned to the caller [India]
A reply that asks for a one-time password, or says it was wrong, must be returned to the caller so that the user can continue the challenge. Every other failure must propagate unchanged. ([I-EINV-EWB-044](/kb/rules/i-einv-ewb-1/#i-einv-ewb-044))

#### GST-R-402 Refreshing the portal public key [India]
On request the system must fetch the e-invoice and e-way bill portal's public key, and when it differs from the stored one, save it in settings and use it. ([I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046))

- Refusal: the key is unchanged. The caller's original error is raised, or a notice that the key is current. ([I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046))

#### GST-R-403 Session cipher and digests [India]
Session-key encryption and digests must match the portal formats. ([I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077), [I-EINV-EWB-078](/kb/rules/i-einv-ewb-1/#i-einv-ewb-078))

| Operation | Format |
|---|---|
| Encrypt | key text as bytes; AES in ECB mode with no initialization vector; pad to 16-byte blocks; Base64 text ([I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077)) |
| Decrypt | Base64 decode, decrypt, remove padding; the result is bytes and the caller decodes it ([I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077)) |
| Keyed digest | HMAC with SHA-256, Base64 of the binary value ([I-EINV-EWB-078](/kb/rules/i-einv-ewb-1/#i-einv-ewb-078)) |
| Plain digest | SHA-256, hexadecimal ([I-EINV-EWB-078](/kb/rules/i-einv-ewb-1/#i-einv-ewb-078)) |

- A bad key length or invalid padding is an error that reaches the caller. The cipher gives no integrity check of its own. ([I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077))

#### GST-R-404 Decrypting taxpayer service replies [India]
After the error checks of GST-R-062 the system must process a taxpayer reply as follows. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))

1. A reply with an authentication token is handled as a login. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))
2. Otherwise decrypt any response key with the session key, then use it to decrypt the data, and remove the encrypted data from the reply. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))
3. Verify any HMAC against the decrypted bytes, before Base64 decoding and JSON parsing into the result. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))

- Refusal: a digest mismatch stops processing as an integrity failure. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))
- The rule does not say what happens when a reply has data but no response key. Design decision: treat encrypted data with no response key as an explicit error. ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058))

#### GST-R-405 Verifying downloaded return files [India]
A file download must be accepted only after its digest matches. It skips the normal service error check and authentication. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))

1. A reply that is not JSON is treated as an archive only when the address contains tar.gz; otherwise refuse it as unreadable. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))
2. Compare the hexadecimal SHA-256 of the raw bytes with the hash listed for the file. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))
3. Read the first member of the gzip tar archive whose name ends in .json, as UTF-8. Decrypt with the decoded file key, Base64 decode and parse the JSON. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))

- Refusal: digest mismatch, naming the address of the possibly damaged file. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))
- Design decision: refuse an archive with no readable JSON member; the source has no defined result for it. ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))

#### GST-R-406 Combining a multi-file download [India]
When a reply lists several files, the system must decode the file key once, read each address in order with its hash (absolute https addresses as given, others under the path standard/gstn_/files), and combine the results. ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047))

| Situation for a key | Combination ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047)) |
|---|---|
| Nothing accumulated yet | take the result |
| Both objects | merge recursively |
| Both lists | concatenate |
| Both numbers | add; true and false count as numbers |
| Incoming null on an existing key | keep the existing value |
| New key | copy, null included |
| Otherwise | the incoming value replaces |

- An empty list of addresses gives an empty result. ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047))
- Architecture-neutral requirement: files must be combined in listed order, and a failed file must not leave a partial result in use. ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047), [I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048))

#### GST-R-407 Which registration and credential a service may use [India]
The system must answer the following questions about credentials before using a service. ([I-EINV-EWB-097](/kb/rules/i-einv-ewb-1/#i-einv-ewb-097), [I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107), [I-EINV-EWB-108](/kb/rules/i-einv-ewb-1/#i-einv-ewb-108), [I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109))

| Question | Answer |
|---|---|
| Default registration for a service | none with no service named; none for the returns service without settings, or for e-invoice or e-way bill when the feature is off; both of the latter use the combined credential; take the first matching row's GSTIN, with no fallback ([I-EINV-EWB-097](/kb/rules/i-einv-ewb-1/#i-einv-ewb-097)) |
| Does a credential exist | yes on an exact GSTIN and service match; password and expiry are not tested; a missing row is "no", or a refusal naming the GSTIN when the caller asks for errors ([I-EINV-EWB-108](/kb/rules/i-einv-ewb-1/#i-einv-ewb-108)) |
| Is a returns session recent | first returns row for the GSTIN; yes when expiry is strictly later than now minus the grace period (default 30 minutes), so a session expired less than 30 minutes ago still counts; an absent or earlier expiry gives none; a missing row gives no, or a refusal when asked ([I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107)) |
| May the GSTR-1 filing interface be used | only with production API access, the GSTR-1 API switch on and a returns credential ([I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109)) |

- When only the credential is missing for filing, a warning naming the registration is sent if the caller asked for warnings (off by default). ([I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109))
- The source has no caller for the grace-period check. Design decision: do not treat an expired session as usable for a portal call. ([I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107))

#### GST-R-408 Registration used by a GSTR-1 client [India]
A GSTR-1 client created from a document must take the company GSTIN from that document and log its calls against it; without a document it must use the GSTIN passed in. ([I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470))

- A document's GSTIN overrides a passed value even when empty, which is then refused. ([I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470))
- Refusals, in order: no company GSTIN; sandbox mode. ([I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470))

### Calls to the taxpayer service

#### GST-R-409 Downloading e-invoices through the taxpayer service [India]
The system must offer three reads of the taxpayer e-invoice data, each accepting a one-time password and sending the company GSTIN. ([I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065), [I-EINV-EWB-066](/kb/rules/i-einv-ewb-1/#i-einv-ewb-066))

| Read | Sent ([I-EINV-EWB-066](/kb/rules/i-einv-ewb-1/#i-einv-ewb-066)) |
|---|---|
| List | action IRNLIST, period, supply type, optional supplier and recipient GSTIN (empty by default); no period header |
| Detail | action IRNDTL and the IRN; no period |
| File | action FILEDETL, period and token |

- A document's company GSTIN and reference take precedence over a separately passed registration. ([I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065))
- Refusals: sandbox mode; no company GSTIN. ([I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065))
- Codes EINV30107, EINV30108 and EINV30118 mean no documents; EINV30109 means the request is queued. ([I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065))
- Only the detail read is used by the source, in duplicate IRN recovery (GST-R-075). ([I-EINV-EWB-066](/kb/rules/i-einv-ewb-1/#i-einv-ewb-066))

#### GST-R-410 Return service reply categories [India]
The system must treat these return service codes as outcomes, in addition to those of GST-R-062. ([I-EINV-EWB-067](/kb/rules/i-einv-ewb-1/#i-einv-ewb-067))

| Outcome | Codes ([I-EINV-EWB-067](/kb/rules/i-einv-ewb-1/#i-einv-ewb-067)) |
|---|---|
| No documents | RET11416, RET13508, RET13509, RET13510, RET2B1016, RT-3BAS1009, RET11417, RETWEB_04 |
| Not yet generated | RET2B1023, GTR2B-002 |
| Requested too early | RET2B1018 |
| Queued | RTN_24 |
| Authorization failed | RET11402, RET2B1010 |
| Not applicable | GTR2B-001, RTNECO-01 |
| Generation not needed | IMS2005 |

#### GST-R-411 Preparing to file and the filing one-time code [India]
Before filing a return the system must be able to retrieve files, check status, prepare the filing and request the filing code. ([I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068), [I-EINV-EWB-465](/kb/rules/i-einv-ewb-4/#i-einv-ewb-465))

| Step | Call |
|---|---|
| Retrieve files | action FILEDET with a token; no login one-time password ([I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068)) |
| Check status | read RETSTATUS with period, reference and period header ([I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068)) |
| Prepare filing | post RETNEWPTF with GSTIN and period, adding the nil flag only for a nil return; return type in two headers and the period in its header ([I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068)) |
| Request filing code | read EVCOTP with PAN and form type; a missing or expired session starts an OTP login first ([I-EINV-EWB-465](/kb/rules/i-einv-ewb-4/#i-einv-ewb-465)) |

- Status check and preparation accept a login one-time password. ([I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068))
- Refusals for the filing code: no permission on the GSTIN for the return log; no write permission on GSTR-1. ([I-EINV-EWB-465](/kb/rules/i-einv-ewb-4/#i-einv-ewb-465))

#### GST-R-412 Return, statement and balance operations [India]
The client must support the following operations for a registration and period. ([I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069), [I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072), [I-EINV-EWB-073](/kb/rules/i-einv-ewb-1/#i-einv-ewb-073), [I-EINV-EWB-074](/kb/rules/i-einv-ewb-1/#i-einv-ewb-074))

| Area | Operations |
|---|---|
| GSTR-2A | caller's action with the period and period header; accepts a login OTP ([I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069)) |
| GSTR-2B | GET2B with period, and a file number only when non-zero (period header, OTP); regenerate (GEN2B, update); poll (GENSTS2B with the transaction id); neither of the last two sends the period header ([I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069)) |
| GSTR-1 | chosen read action; save (RETSAVE); reset (RESET); read an e-invoice section (EINV); file (RETFILE) ([I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071)) |
| GSTR-3B | summary (RETSUM); save (RETSAVE); submit (RETSUBMIT); offset (RETOFFSET); file (RETFILE) ([I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072)) |
| Liability and interest | read auto-liability (AUTOLIAB) and interest (RETINT); validate (VALID); compute interest (CMPINT); save prior liability (RETBKP) ([I-EINV-EWB-073](/kb/rules/i-einv-ewb-1/#i-einv-ewb-073)) |
| Balances | read reversal and reverse-charge closing balances (CLOSINGBAL, RCMCLOSINGBAL) and opening balances (OPENINGBAL, RCMOPNBAL); submit opening balances (SAVEOB, SAVERCMOPNBAL) ([I-EINV-EWB-074](/kb/rules/i-einv-ewb-1/#i-einv-ewb-074)) |

- Filing carries the signature as EVC with an identifier made of PAN, a vertical bar and the code. Filing accepts no login OTP. The GSTR-1 body is signed as in GST-R-062. ([I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072))
- GSTR-1 reads, save and reset accept a login OTP; GSTR-3B calls do not. ([I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072))
- Design decision: a filing, offset or reset call must not be repeated automatically after an unknown outcome. The rules give no idempotency guarantee for them. ([I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072))

#### GST-R-413 Invoice management system calls [India]
The client must read and change the recipient's invoice management inbox. ([I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075), [I-EINV-EWB-076](/kb/rules/i-einv-ewb-1/#i-einv-ewb-076))

- Read by registration and section (GETINV, no period header). Fetch files by registration and token (FILEDET, with the period header). ([I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075))
- Only a queued reply skips file assembly; a no-documents reply goes on to the file loader, unlike the general file fetch. ([I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075))
- Save (SAVE) or reset (RESETIMS) sends recipient registration and invoice data with request type SAVE or RESET. Check progress (REQSTS) by registration and internal transaction id. ([I-EINV-EWB-076](/kb/rules/i-einv-ewb-1/#i-einv-ewb-076))
- Design decision: handle a no-documents file reply as an empty result. ([I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075))

### Filing evidence

#### GST-R-414 Recording a portal operation on its return record [India]
When a portal operation returns a token, the system must add an action entry (request type, request id, token, current time and status when given) to the parent return record. Without a token the record is unchanged. ([I-EINV-EWB-130](/kb/rules/i-einv-ewb-2/#i-einv-ewb-130))

- The parent's permission check and validations apply; link checks are skipped because the referenced call logs may later be purged. ([I-EINV-EWB-130](/kb/rules/i-einv-ewb-2/#i-einv-ewb-130))

#### GST-R-415 Refreshing filing history [India]
The system must refresh public filing history for a registration and apply it to return records after commit. ([I-EINV-EWB-167](/kb/rules/i-einv-ewb-2/#i-einv-ewb-167), [I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433))

1. Request the history for a financial year, by default that of the preceding period. A failure propagates by default; in non-strict use it is logged. An empty reply does nothing. ([I-EINV-EWB-167](/kb/rules/i-einv-ewb-2/#i-einv-ewb-167))
2. Outward returns first: keep the last entry per period and registration. Insert a missing record with company, GSTIN, period, type, status, acknowledgement and filing date (read day-month-year). Update type, status, acknowledgement and date of an existing record only when the acknowledgement changed. ([I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432))
3. Advance the filed-up-to date to the last day of the month of the greatest Filed period (by year, then month), counting unchanged entries too. It only moves forward (part 3, architecture-neutral requirements). ([I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120))
4. Then summary returns, Filed entries only, in source order: load or create the record and write period, company, registration, type, Filed, acknowledgement and date, even when the acknowledgement repeats. ([I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433))

- An invalid filing date interrupts processing. ([I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433))
- Outward inserts use normal permissions; summary writes bypass them. ([I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433))
- If the GSTIN has no record when the filed-up-to date is advanced, one is inserted with status Active and that date, without a portal lookup or permission check, so the refresh policy treats it as just checked. ([I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120))

#### GST-R-416 Filing frequency preference and period labels [India]
The system must store on each period's return record whether the registration files monthly or quarterly. ([I-EINV-EWB-170](/kb/rules/i-einv-ewb-2/#i-einv-ewb-170), [I-EINV-EWB-171](/kb/rules/i-einv-ewb-2/#i-einv-ewb-171), [I-EINV-EWB-172](/kb/rules/i-einv-ewb-2/#i-einv-ewb-172))

- Quarter: April to June is 1, July to September 2, October to December 3, January to March 4. The first entry for that quarter gives the preference: Q means Quarterly, anything else Monthly; no entry gives nothing. The month is the first two characters of the period; a month outside 1 to 12 is an error. ([I-EINV-EWB-171](/kb/rules/i-einv-ewb-2/#i-einv-ewb-171))
- Skip periods with no preference and rows that already hold it. A changed preference is written and marks the record's data stale. A missing record is inserted with return type, period and registration only. ([I-EINV-EWB-170](/kb/rules/i-einv-ewb-2/#i-einv-ewb-170))
- Then fill the registration's GSTR-1 and GSTR-3B records that have no preference (except period ALL), using the financial year of each record's own period, without changing their modification time. A null result is written too. ([I-EINV-EWB-170](/kb/rules/i-einv-ewb-2/#i-einv-ewb-170))
- Financial year label of a period: before April, previous year, hyphen, last two digits of the period year; otherwise the year, hyphen, the last two digits plus one. The default period is one month before now. ([I-EINV-EWB-172](/kb/rules/i-einv-ewb-2/#i-einv-ewb-172))
- The increment is not padded, so April 2008 gives 2008-9. Design decision: always use two digits. ([I-EINV-EWB-172](/kb/rules/i-einv-ewb-2/#i-einv-ewb-172))

#### GST-R-417 Reading filing status [India]
The system must answer filing status questions as follows. ([I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166), [I-EINV-EWB-168](/kb/rules/i-einv-ewb-2/#i-einv-ewb-168))

- GSTR-1 status of a period: from the history of that period's financial year, the first GSTR-1 entry for the period, else Not Filed. The source fails when the lookup returns nothing (confidence of this rule is medium). Design decision: report unknown, not Not Filed, when the history could not be read. ([I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166))
- Latest filed GSTR-3B of a company and registration: the Filed record with the greatest year, then month; at most one. ([I-EINV-EWB-168](/kb/rules/i-einv-ewb-2/#i-einv-ewb-168))

#### GST-R-418 Marking GSTR-1 data stale [India]
When a permitted action changes filing data (GST-R-053), the system must mark the GSTR-1 record of the posting month, year and company registration as not the latest and tell open screens for that registration and period. ([I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421))

- With the restriction on and the comment condition met, add a comment with document type, link, action and user; create the record if missing. ([I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421))
- The company of a new record is found by a direct GSTIN match, else the first linked address match; it needs company read permission, else the step is refused. ([I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421))

#### GST-R-419 Year label used to probe a session [India]
The login probe of GST-R-062 must ask for the financial year of today, not of any document: January to March give the previous year, hyphen, last two digits of this year; from 1 April this year, hyphen, last two digits of next year. ([I-EINV-EWB-467](/kb/rules/i-einv-ewb-4/#i-einv-ewb-467))

### Settings checks

#### GST-R-420 Validating the GST account table [India]
Saving settings (outside installation) must check the account rows of GST-R-008. ([I-EINV-EWB-098](/kb/rules/i-einv-ewb-1/#i-einv-ewb-098), [I-EINV-EWB-099](/kb/rules/i-einv-ewb-1/#i-einv-ewb-099), [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100))

| Check, row by row | Refusal |
|---|---|
| Any central, state, integrated, cess or per-quantity cess account already used, in any field, row or company | row and account ([I-EINV-EWB-098](/kb/rules/i-einv-ewb-1/#i-einv-ewb-098)) |
| Then: account type already used by an earlier row of the same company (an empty type counts) | row, type and company ([I-EINV-EWB-099](/kb/rules/i-einv-ewb-1/#i-einv-ewb-099)) |
| Finally: an account that belongs to another company than its row | all such rows, accounts and actual owners, reported together ([I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100)) |

- Different companies may use the same account type. The first two checks stop before the ownership report. ([I-EINV-EWB-099](/kb/rules/i-einv-ewb-1/#i-einv-ewb-099), [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100))

#### GST-R-421 Choosing accounts and registrations in settings [India]
Settings must offer only Indian companies for account and credential rows, and only non-group tax accounts of the row's company for the five account fields. ([I-EINV-EWB-146](/kb/rules/i-einv-ewb-2/#i-einv-ewb-146))

- The registrations offered for a company are all distinct GSTINs on its linked addresses, distributor addresses included, with the company default first if it is missing from them. Refused without read permission on the company; with no company the user is asked to choose one. ([I-EINV-EWB-146](/kb/rules/i-einv-ewb-2/#i-einv-ewb-146))
- Design decision: enforce the account kind on the server; the saved-settings checks of GST-R-420 do not test it. ([I-EINV-EWB-146](/kb/rules/i-einv-ewb-2/#i-einv-ewb-146), [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100))

### Classification codes and GSTIN checks

#### GST-R-422 What the classification length check tests [India]
With HSN validation on, a code must be present and its number of characters must be 4, 6 or 8 and at least the configured minimum. With it off both tests are skipped. ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082))

- The minimum is converted to a whole number (truncating a decimal; 0 if unreadable). If no length qualifies, every code is refused. ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082))
- Refusals: missing code; wrong length, listing the permitted lengths. ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082))
- Content is not tested. Design decision: also require digits only. ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082))

#### GST-R-423 Check digit on unexpected characters [India]
The check digit of GST-R-001 must be computed only over digits and capital letters. ([I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129))

- The source gives an unknown body character the value -1 and carries on, so such a value is not necessarily refused; empty input fails with a technical error. ([I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129))
- Design decision: refuse any other character, and refuse or skip empty input explicitly. ([I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129))

#### GST-R-424 Choosing the registration status service [India]
The system must choose between the public lookup and the e-invoice portal for a GSTIN's status. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163), [I-EINV-EWB-164](/kb/rules/i-einv-ewb-2/#i-einv-ewb-164), [I-EINV-EWB-119](/kb/rules/i-einv-ewb-1/#i-einv-ewb-119), [I-EINV-EWB-419](/kb/rules/i-einv-ewb-4/#i-einv-ewb-419))

1. Normalise and check length and check digit first; a failure is raised even in non-strict use. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163), [I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))
2. Non-strict requests are skipped while a server failure is cached. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163))
3. Use the public lookup for a strict request (the default of the selection), with e-invoicing off, or without a GSTIN on the first combined credential. It is refused in sandbox mode, gives empty names when absent and reads dates day first. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163))
4. Otherwise ask the e-invoice portal under the credential's registration for status, block flag and registration and cancellation dates. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163))

| Use | Behaviour |
|---|---|
| Strict | the original error reaches the caller ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163), [I-EINV-EWB-164](/kb/rules/i-einv-ewb-2/#i-einv-ewb-164)) |
| Non-strict | log, clear the message; only a provider server error is cached, for 60 seconds ([I-EINV-EWB-164](/kb/rules/i-einv-ewb-2/#i-einv-ewb-164)) |
| Manual registration check by a user | strict public lookup; skipped during import ([I-EINV-EWB-119](/kb/rules/i-einv-ewb-1/#i-einv-ewb-119)) |
| Manual transporter check by a user | transporter lookup, non-strict; skipped during import; no reply leaves the record ([I-EINV-EWB-419](/kb/rules/i-einv-ewb-4/#i-einv-ewb-419)) |

- An unreadable date is ignored on both routes. A portal reply carrying a tolerated error code has no status or dates. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163))
- Both routes need API access on; the e-invoice portal route also needs the job scheduler enabled. ([I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163))

#### GST-R-425 Storing a registration status reply [India]
The system must write a status reply into the GSTIN's record of GST-R-099, outside data import. ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))

1. Use a supplied reply, else look up (transporter lookup when asked, otherwise GSTIN), non-strict unless requested. No result changes nothing. ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))
2. Update the existing record of that GSTIN, else insert one; no user permission check. Expand the status codes, set blocked only for the value B, stamp the check time, and give a Cancelled record without a cancellation date its registration date. ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))
3. Then run the caller's check for the transaction date, else posting date. ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))

- A reply without a block value therefore clears a block (GST-R-099 design decision). A new record from a transporter lookup has a transporter status only. ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121))

#### GST-R-426 Status checks from documents and forms [India]
A check from a document must refresh only when due and must otherwise judge the stored record. ([I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122), [I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475))

- Background path: no GSTIN, stop. Use the transaction date, else posting date, and apply the refresh policy as for a draft, even on a submitted document. When not due (also when API access is off or sandbox is on) validate the stored record strictly; with no record or date nothing is checked. When due, queue a job after commit that refreshes and validates non-strictly, so it only logs. ([I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122))
- The job is named by GSTIN, date and hour; the rules do not state that this name prevents a second refresh in the same hour. ([I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122))
- Design decision: de-duplicate by GSTIN, date and hour. ([I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122))
- Form path: with no GSTIN return nothing. Unless forced (off by default) or due, return the stored record without validating. Otherwise refresh at once without a validation callback, raising lookup errors only when forced. No permission check is made. ([I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475))
- Design decision: require permission for a forced refresh, since it calls a portal. ([I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475))

#### GST-R-427 Date boundaries of a registration [India]
The status validation of GST-R-007 must be applied with these boundaries. ([I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124), [I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125))

1. With no stored record or no transaction date, check nothing. ([I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124))
2. A record with no registration date is refused as unregistered or undated; a transaction before registration is refused, stating the date. Stop at the first defect. ([I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124))
3. A Cancelled record passes only for a transaction strictly before the cancellation date; a missing cancellation date is read as today. ([I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125))
4. Any status other than Active or Cancelled is refused. ([I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125))

- Non-strict use logs the first defect and does not refuse. ([I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124), [I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125))

#### GST-R-428 Manual PAN status refresh [India]
The system must not report a PAN status refresh as done when none happened. The source offers a manual refresh that announces completion although its lookup always exits first. Design decision: offer no refresh until a PAN status service exists. ([I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131))

### Bulk update of item taxes from a classification code

#### GST-R-429 Replacing the tax rows of all items with a code [India]
For a saved classification code, and only after the user confirms that matching items will be overwritten, the system must replace the tax rows of every item carrying the code, in a background job. ([I-EINV-EWB-145](/kb/rules/i-einv-ewb-2/#i-einv-ewb-145), [I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084), [I-EINV-EWB-085](/kb/rules/i-einv-ewb-1/#i-einv-ewb-085), [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086))

1. Select all items with the code that the user may read, without a page limit, newest first. None: stop. ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084))
2. Delete their item tax rows. Insert the new rows only when the code's list is non-empty, so an empty list clears them. ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084))
3. Each new row copies template, tax category and effective date; missing minimum and maximum rates become 0 and a missing position becomes its 1-based order; explicit empty values stay empty. ([I-EINV-EWB-085](/kb/rules/i-einv-ewb-1/#i-einv-ewb-085))
4. Stamp each item with one common time and the user, and add an informational comment naming the classification code. ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084), [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086))

- The writes bypass the ordinary per-item save and its checks. ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084))
- The deletion matches rows by parent name alone. Design decision: restrict it to item tax rows of items, check write permission, and apply delete, insert and audit atomically. ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084), [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086))

### Turnover records

#### GST-R-430 Turnover record [India]
The system must keep turnover per company, GST state and period, and must refuse overlapping records. ([I-EINV-EWB-137](/kb/rules/i-einv-ewb-2/#i-einv-ewb-137), [I-EINV-EWB-138](/kb/rules/i-einv-ewb-2/#i-einv-ewb-138), [I-EINV-EWB-139](/kb/rules/i-einv-ewb-2/#i-einv-ewb-139))

- A supplied GSTIN is trimmed and upper-cased for a length and check digit test (the stored value is not rewritten). Its first two characters give the state, which fills a missing state. ([I-EINV-EWB-137](/kb/rules/i-einv-ewb-2/#i-einv-ewb-137))
- Refusals, in order: wrong length; wrong check digit; a supplied state differing from the GSTIN's state. ([I-EINV-EWB-137](/kb/rules/i-einv-ewb-2/#i-einv-ewb-137))
- Overlap: another record of the same company and state that starts no later than this one ends and ends no earlier than it starts. Shared boundary dates count; the GSTIN plays no part. The refusal links one conflicting record. ([I-EINV-EWB-138](/kb/rules/i-einv-ewb-2/#i-einv-ewb-138))
- Label: two-digit year of the start date, hyphen, two-digit year of the end date, space, state. ([I-EINV-EWB-139](/kb/rules/i-einv-ewb-2/#i-einv-ewb-139))
- A new record on the form defaults the company from the user and both dates from the current fiscal year, when there is one. Registrations offered follow GST-R-421 and choosing one sets its state. ([I-EINV-EWB-153](/kb/rules/i-einv-ewb-2/#i-einv-ewb-153), [I-EINV-EWB-154](/kb/rules/i-einv-ewb-2/#i-einv-ewb-154))
- Design decision: require start date on or before end date; the source does not. ([I-EINV-EWB-138](/kb/rules/i-einv-ewb-2/#i-einv-ewb-138))

#### GST-R-431 Reading and writing turnover for the reference year [India]
The reference period of a date (posting date, else today) is the active fiscal year containing it, both boundaries moved back one calendar year. ([I-EINV-EWB-140](/kb/rules/i-einv-ewb-2/#i-einv-ewb-140))

- Fiscal years are not filtered by company; the one with the latest start that contains the date is taken. A date outside all of them is refused. ([I-EINV-EWB-140](/kb/rules/i-einv-ewb-2/#i-einv-ewb-140))
- Read: one record of the company and state overlapping the period, newest first, not prorated; none gives no value. The distribution form then clears the branch turnover. ([I-EINV-EWB-140](/kb/rules/i-einv-ewb-2/#i-einv-ewb-140))
- Write: a supplied GSTIN replaces the state by its own. Convert and round the amount. An overlapping record has only its amount changed; else insert. Permissions are bypassed, record validations run. A failed write (a negative amount, a missing state) is logged and not raised; errors in period, rounding or lookup are raised. ([I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141))
- Precision: the configured currency precision (0 counts), else that of the number format (0 for thousands-only formats, 3 or 8 for those formats, otherwise 2). Round the signed value with the system method; under legacy banker rounding a negative half at a precision above zero goes toward positive infinity. ([I-EINV-EWB-431](/kb/rules/i-einv-ewb-4/#i-einv-ewb-431))
- An update keeps the stored GSTIN and dates, so another registration of the same state overwrites the amount. Design decision: decide whether turnover is per state or per registration, lock or upsert atomically, and report failed writes to the user. ([I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141))

#### GST-R-432 Computing turnover from sales [India]
Turnover computed from sales must be the sum of the signed taxable values of the lines of submitted, in-scope sales invoices of the company GSTIN, within the company and inclusive posting date bounds when given. ([I-EINV-EWB-142](/kb/rules/i-einv-ewb-2/#i-einv-ewb-142))

- Returns reduce the sum. No treatment filter applies, so nil-rated, exempt, non-GST and export lines count. No currency conversion, refund subtraction or extra rounding. ([I-EINV-EWB-142](/kb/rules/i-einv-ewb-2/#i-einv-ewb-142))
- No GSTIN or no rows gives 0. The source's data conversion records a figure only when it is non-zero. ([I-EINV-EWB-142](/kb/rules/i-einv-ewb-2/#i-einv-ewb-142))

### Changes to submitted invoices

#### GST-R-433 Recomputing GST scope on a submitted edit [India]
On a submitted edit of a GST company's document the system must recompute the scope flag of GST-R-014 and refuse the edit if it differs. ([I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439))

1. Skip opening entries. A company GSTIN is enough for the document to be a GST document; without it require India and a category other than Unregistered. ([I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439))
2. Invoice: equal company and party GSTIN put it out of scope. ([I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439))
3. Else an invoice with an original inherits only the reason Marked by User; else a stale automatic reason or no exclusion gives in scope, and a user exclusion is kept. ([I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439))

- Refusal: a changed result requires cancel and amend. ([I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439))

#### GST-R-434 Account, geography and charge checks after an address edit [India]
After a permitted address or place of supply edit (GST-R-052), the system must repeat these checks on tax rows that have both an amount and a GST type; with none, no account check runs. ([I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442), [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443))

1. Account sets: the first settings row per type for the company. Sales allow Output, Sales Reverse Charge and Output Refund; purchases allow Input and Purchase Reverse Charge. ([I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442))
2. Then, in order: account allowed; party GSTIN equal to company GSTIN; excluded document; reverse charge account without reverse charge; sales or purchase restrictions (GST-R-026). ([I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442))
3. Geography, skipped when the company address is SEZ. Interstate: party SEZ, or place prefix differs from the source (company GSTIN for sales; 96 for Overseas purchases; supplier address state for Unregistered; else supplier, else company GSTIN). Interstate refuses central and state accounts; intrastate refuses integrated and requires both central and state. ([I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443))
4. Charge basis and item template checks run even for an SEZ company: no previous-row amount; all previous-total references the same row (unreadable counts as 0); per-quantity cess by quantity or Actual, others not by quantity; a missing template account is only warned. ([I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443))

- Refusals are those of GST-R-026. No template is re-chosen (GST-R-052). ([I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442), [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443))

#### GST-R-435 Shipping bill details after submission [India]
Port code, shipping bill number and date may be edited on a submitted sales invoice subject to the filed-period lock of GST-R-053 and to nothing that depends on the IRN. ([I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428))

- Refusal: lock on, a GSTR-1 filed date exists for the company GSTIN, posting date on or before it, user neither holds the exempt role nor is Administrator. ([I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428))
- An allowed change marks the period's GSTR-1 data stale; with the lock on it comments when the posting date is on or before the filed date, read as today when nothing is filed. Unchanged values skip the check. ([I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428))

### E-way bill handling

#### GST-R-436 Checks offered before generating from the form [India]
Before offering generation the form must apply these checks; the server gates of GST-R-082 remain authoritative. ([I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402), [I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483))

- Eligible: e-way bills on, company GSTIN, in scope, and a line (asset rows for asset movements) with a code outside prefix 99 and quantity not numeric zero. A missing quantity or text zero passes. Portal actions also need API access on. ([I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402))
- Without a bill, the document number must be at most 16 characters with the shape of GST-R-069, even when eligibility failed. ([I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402))
- With API access the main action calls the server and a download of the offline file is also offered; without it the main action downloads. ([I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483))
- Label the action Part A only unless Road has a vehicle number, Air or Rail a receipt number, or Ship both. ([I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483))
- Ineligible documents disable the main action, naming a missing party address or equal party and company GSTIN; the download stays. A sales invoice needing an e-invoice and lacking an IRN only warns. ([I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483))

#### GST-R-437 Data asked for manual, fetch and cancel actions [India]
Recording a bill made elsewhere must require its number, date and time, and validity end. Fetching an existing bill takes a date, default today. Marking cancelled requires a reason and a time, default now. ([I-EINV-EWB-487](/kb/rules/i-einv-ewb-4/#i-einv-ewb-487))

- The validity end is required only by the source's form; its server accepts whatever it gets. Design decision: require it on the server. ([I-EINV-EWB-487](/kb/rules/i-einv-ewb-4/#i-einv-ewb-487))

#### GST-R-438 Storing the transport values supplied for generation [India]
Transport values supplied with a generation request (GST-R-087) must be written to the document as follows. ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297))

- Transporter, its name from the supplier record, transporter GSTIN, vehicle as typed, distance as a whole number (truncating; 0 if unreadable), receipt number and date, mode and vehicle type; port address on sales invoices and delivery notes. A version entry is requested. ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297))
- Delivery note, stock entry, subcontracting receipt and asset movement then receive the sub-supply code for this request only; all but the receipt also the description. A missing or unknown sub-type can fail after the write. ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297))
- Every field is written, so an omitted one is blanked and an omitted distance becomes 0. No status or existing-bill check is made and the after-submit guard of GST-R-090 is bypassed. ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297))
- Design decision: validate the sub-type and the absence of a bill first, and change only supplied fields. ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297))

#### GST-R-439 Checking and converting extension values [India]
In addition to GST-R-093 the system must apply these rules to an extension. ([I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315), [I-EINV-EWB-317](/kb/rules/i-einv-ewb-3/#i-einv-ewb-317), [I-EINV-EWB-456](/kb/rules/i-einv-ewb-4/#i-einv-ewb-456), [I-EINV-EWB-458](/kb/rules/i-einv-ewb-4/#i-einv-ewb-458))

| Item | Rule |
|---|---|
| Window | now from expiry minus 8 hours to plus 8 hours, both inclusive; outside, refuse and point to scheduling. A bill without expiry is read as expiring now and passes ([I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315)) |
| Authority | only no assigned transporter, or the company's own GSTIN; else that transporter must extend ([I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315)) |
| Transit type | In Movement clears it; In Transit requires one (Road, Warehouse, Others). Membership of a given value is not tested ([I-EINV-EWB-317](/kb/rules/i-einv-ewb-3/#i-einv-ewb-317)) |
| Current place | keep ASCII letters, digits, space and at, hash, dash, slash, comma, ampersand, period, parentheses, asterisk; empty if absent or under 3 characters before or after; else first 50 ([I-EINV-EWB-456](/kb/rules/i-einv-ewb-4/#i-einv-ewb-456)) |
| Remaining distance | whole number, truncating, 0 if unreadable; used in the request and stored on the document ([I-EINV-EWB-458](/kb/rules/i-einv-ewb-4/#i-einv-ewb-458)) |
| Bill number, PIN code | plain whole-number conversion; a failure stops the call ([I-EINV-EWB-458](/kb/rules/i-einv-ewb-4/#i-einv-ewb-458)) |

- Design decision: refuse a missing expiry, an unknown transit type, and a distance that is unreadable or 0. ([I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315), [I-EINV-EWB-317](/kb/rules/i-einv-ewb-3/#i-einv-ewb-317), [I-EINV-EWB-458](/kb/rules/i-einv-ewb-4/#i-einv-ewb-458))

#### GST-R-440 Recording a scheduled extension [India]
Scheduling an extension (GST-R-094) must store, on the log of the document's bill number, the scheduled mark, the submitted values, the reason and the remark, and add a comment with the scheduled time, the user and the non-empty details. ([I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295))

- Without a document or values nothing is recorded. A portal result is required only when not scheduling. ([I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295))
- Scheduling must not change validity, the freshness mark or call the portal. ([I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295))

#### GST-R-441 Refreshing stored bill data [India]
Fetching a bill must store the reply on its log, mark it latest and set the validity from the reply, read day first. ([I-EINV-EWB-284](/kb/rules/i-einv-ewb-3/#i-einv-ewb-284))

- A reply without validity clears the stored validity. A malformed non-empty value fails before anything is written. ([I-EINV-EWB-284](/kb/rules/i-einv-ewb-3/#i-einv-ewb-284))

#### GST-R-442 Meanings of e-way bill error codes [India]
The system must describe the portal's error codes (GST-R-061), one per line, splitting the reply at commas and trimming each code; an unknown code is shown as its own description. Design decision: treat these as descriptions of portal checks only, not as local refusals. ([I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407), [I-EINV-EWB-409](/kb/rules/i-einv-ewb-4/#i-einv-ewb-409), [I-EINV-EWB-410](/kb/rules/i-einv-ewb-4/#i-einv-ewb-410), [I-EINV-EWB-411](/kb/rules/i-einv-ewb-4/#i-einv-ewb-411), [I-EINV-EWB-412](/kb/rules/i-einv-ewb-4/#i-einv-ewb-412), [I-EINV-EWB-413](/kb/rules/i-einv-ewb-4/#i-einv-ewb-413), [I-EINV-EWB-414](/kb/rules/i-einv-ewb-4/#i-einv-ewb-414), [I-EINV-EWB-415](/kb/rules/i-einv-ewb-4/#i-einv-ewb-415), [I-EINV-EWB-416](/kb/rules/i-einv-ewb-4/#i-einv-ewb-416))

| Codes | Subject | Rule |
|---|---|---|
| 201 to 207 | supply, sub-type, document type, their compatibility, number and date | [I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407) |
| 208 to 215 | sender then recipient GSTIN, address, PIN and state | [I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407) |
| 216 to 226 | classification code, unit, tax rates, mode, distance, transporter ID, transport document, vehicle number | [I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407) |
| 227 to 240 | missing user or party data, items, totals, rates; credentials, token, action, issue failure | [I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407) |
| 301 to 339 | vehicle change, cancellation, verification, destination, consolidation, lookups, reassignment | [I-EINV-EWB-409](/kb/rules/i-einv-ewb-4/#i-einv-ewb-409) |
| 341 to 372 | rejection (including over 72 hours from generation), consolidation, verification, header identity, prior-day retrieval, transporter updates, ship-to states | [I-EINV-EWB-410](/kb/rules/i-einv-ewb-4/#i-einv-ewb-410) |
| 373 to 396 | export and import addresses, SEZ rates, the 8-hour extension window, remaining distance, consolidated trips | [I-EINV-EWB-411](/kb/rules/i-einv-ewb-4/#i-einv-ewb-411) |
| 397 to 425 | multiple-vehicle movement, officer retrieval and searches | [I-EINV-EWB-412](/kb/rules/i-einv-ewb-4/#i-einv-ewb-412) |
| 426 to 452 | inspection and detention, postal-state mismatches, cross-portal limits, URP or SEZ on export and import | [I-EINV-EWB-413](/kb/rules/i-einv-ewb-4/#i-einv-ewb-413) |
| 600 to 624 | syntax, already issued document (604), dispatch and shipping GSTINs, transaction type, totals, tax split | [I-EINV-EWB-414](/kb/rules/i-einv-ewb-4/#i-einv-ewb-414) |
| 627 to 659 | negative amounts, oversize mode, authority conflicts, CKD/SKD and SEZ state rules, enrolment limits, four-day wait, rate limiting, remarks | [I-EINV-EWB-415](/kb/rules/i-einv-ewb-4/#i-einv-ewb-415) |
| 670 to 685 | officer dashboard and reports | [I-EINV-EWB-416](/kb/rules/i-einv-ewb-4/#i-einv-ewb-416) |

## Do not copy without a decision

| What the source does | Why doubtful | Rules |
|---|---|---|
| Passes a possibly absent response key into decryption | Unclear failure | ([I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058)) |
| Has no result for an archive without a JSON member | Undefined outcome | ([I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048)) |
| Adds numbers, true and false included, when merging files | A flag or repeated total can be corrupted | ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047)) |
| Counts a recently expired session as valid | A call can fail | ([I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107)) |
| Lets a no-documents reply reach the inbox file loader | Likely failure | ([I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075)) |
| Fails when the filing history cannot be read | No status for the user | ([I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166)) |
| Leaves the company blank on records created by preference sync | Later history sync does not fill it | ([I-EINV-EWB-170](/kb/rules/i-einv-ewb-2/#i-einv-ewb-170)) |
| Writes the year label without padding | Wrong label for years ending 00 to 08 | ([I-EINV-EWB-172](/kb/rules/i-einv-ewb-2/#i-einv-ewb-172)) |
| Accepts any character in a code and gives unknown GSTIN characters a value | Bad data passes | ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082), [I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129)) |
| Queues the same status refresh repeatedly | Extra portal calls | ([I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122)) |
| Allows a forced status refresh without a permission check | Any caller can spend portal calls | ([I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475)) |
| Announces a PAN refresh that did nothing | Misleading | ([I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131)) |
| Deletes item tax rows by parent name and writes in bulk without item checks | Data loss | ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084)) |
| Overwrites turnover of another registration in the same state and hides failed writes | Wrong turnover | ([I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141)) |
| Writes all transport fields, blanks included, without status or bill checks | Data loss and portal mismatch | ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297)) |
| Reads a missing expiry as now and does not test the transit value | Invalid extension sent | ([I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315), [I-EINV-EWB-317](/kb/rules/i-einv-ewb-3/#i-einv-ewb-317)) |

## Open questions

1. No caller was found for the session grace check, the list and file e-invoice downloads or the GSTR-3B client. Are they needed? ([I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107), [I-EINV-EWB-066](/kb/rules/i-einv-ewb-1/#i-einv-ewb-066), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072))
2. Should a filing-status answer distinguish "not filed" from "unknown"? ([I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166))
3. Is turnover meant to be held per state or per registration? ([I-EINV-EWB-138](/kb/rules/i-einv-ewb-2/#i-einv-ewb-138), [I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141))
4. Should a blank tax list on a classification code really clear the taxes of all its items? ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084))
5. The rules give no retry or idempotency behaviour for filing, offset and reset calls. What may be repeated? ([I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072))

## Traceability

Test hints are short scenarios derived from the rules; they are not verified tests.

| Requirement | Rules | Test hint |
|---|---|---|
| GST-R-401 | [I-EINV-EWB-044](/kb/rules/i-einv-ewb-1/#i-einv-ewb-044) | invalid OTP reply reaches the form |
| GST-R-402 | [I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046) | unchanged key |
| GST-R-403 | [I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077), [I-EINV-EWB-078](/kb/rules/i-einv-ewb-1/#i-einv-ewb-078) | round trip and known digest |
| GST-R-404 | [I-EINV-EWB-058](/kb/rules/i-einv-ewb-1/#i-einv-ewb-058) | wrong HMAC |
| GST-R-405 | [I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048) | hash mismatch |
| GST-R-406 | [I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047), [I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048) | two files with lists, numbers and nulls |
| GST-R-407 | [I-EINV-EWB-097](/kb/rules/i-einv-ewb-1/#i-einv-ewb-097), [I-EINV-EWB-107](/kb/rules/i-einv-ewb-1/#i-einv-ewb-107), [I-EINV-EWB-108](/kb/rules/i-einv-ewb-1/#i-einv-ewb-108), [I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109) | session expired 10 minutes ago |
| GST-R-408 | [I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470) | document with empty GSTIN |
| GST-R-409 | [I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065), [I-EINV-EWB-066](/kb/rules/i-einv-ewb-1/#i-einv-ewb-066) | sandbox refused; queued code |
| GST-R-410 | [I-EINV-EWB-067](/kb/rules/i-einv-ewb-1/#i-einv-ewb-067) | each code maps to its outcome |
| GST-R-411 | [I-EINV-EWB-068](/kb/rules/i-einv-ewb-1/#i-einv-ewb-068), [I-EINV-EWB-465](/kb/rules/i-einv-ewb-4/#i-einv-ewb-465) | nil return preparation |
| GST-R-412 | [I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069), [I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071), [I-EINV-EWB-072](/kb/rules/i-einv-ewb-1/#i-einv-ewb-072), [I-EINV-EWB-073](/kb/rules/i-einv-ewb-1/#i-einv-ewb-073), [I-EINV-EWB-074](/kb/rules/i-einv-ewb-1/#i-einv-ewb-074) | file number 0 omitted |
| GST-R-413 | [I-EINV-EWB-075](/kb/rules/i-einv-ewb-1/#i-einv-ewb-075), [I-EINV-EWB-076](/kb/rules/i-einv-ewb-1/#i-einv-ewb-076) | queued and no-document replies |
| GST-R-414 | [I-EINV-EWB-130](/kb/rules/i-einv-ewb-2/#i-einv-ewb-130) | operation without token |
| GST-R-415 | [I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120), [I-EINV-EWB-167](/kb/rules/i-einv-ewb-2/#i-einv-ewb-167), [I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433) | unchanged acknowledgement still moves cutoff |
| GST-R-416 | [I-EINV-EWB-170](/kb/rules/i-einv-ewb-2/#i-einv-ewb-170), [I-EINV-EWB-171](/kb/rules/i-einv-ewb-2/#i-einv-ewb-171), [I-EINV-EWB-172](/kb/rules/i-einv-ewb-2/#i-einv-ewb-172) | period April 2008 label |
| GST-R-417 | [I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166), [I-EINV-EWB-168](/kb/rules/i-einv-ewb-2/#i-einv-ewb-168) | no entry for period |
| GST-R-418 | [I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421) | posting in a filed month |
| GST-R-419 | [I-EINV-EWB-467](/kb/rules/i-einv-ewb-4/#i-einv-ewb-467) | 1 April takes the new label |
| GST-R-420 | [I-EINV-EWB-098](/kb/rules/i-einv-ewb-1/#i-einv-ewb-098), [I-EINV-EWB-099](/kb/rules/i-einv-ewb-1/#i-einv-ewb-099), [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100) | account reused across companies |
| GST-R-421 | [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100), [I-EINV-EWB-146](/kb/rules/i-einv-ewb-2/#i-einv-ewb-146) | group account refused |
| GST-R-422 | [I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082) | minimum 6 with a 4-character code |
| GST-R-423 | [I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129) | lowercase or symbol in GSTIN |
| GST-R-424 | [I-EINV-EWB-119](/kb/rules/i-einv-ewb-1/#i-einv-ewb-119), [I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121), [I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163), [I-EINV-EWB-164](/kb/rules/i-einv-ewb-2/#i-einv-ewb-164), [I-EINV-EWB-419](/kb/rules/i-einv-ewb-4/#i-einv-ewb-419) | strict and non-strict with e-invoicing on |
| GST-R-425 | [I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121) | reply without block value |
| GST-R-426 | [I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122), [I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475) | submitted document with stale status |
| GST-R-427 | [I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124), [I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125) | transaction on the cancellation date |
| GST-R-428 | [I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131) | manual PAN refresh |
| GST-R-429 | [I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084), [I-EINV-EWB-085](/kb/rules/i-einv-ewb-1/#i-einv-ewb-085), [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086), [I-EINV-EWB-145](/kb/rules/i-einv-ewb-2/#i-einv-ewb-145) | code with an empty tax list |
| GST-R-430 | [I-EINV-EWB-137](/kb/rules/i-einv-ewb-2/#i-einv-ewb-137), [I-EINV-EWB-138](/kb/rules/i-einv-ewb-2/#i-einv-ewb-138), [I-EINV-EWB-139](/kb/rules/i-einv-ewb-2/#i-einv-ewb-139), [I-EINV-EWB-153](/kb/rules/i-einv-ewb-2/#i-einv-ewb-153), [I-EINV-EWB-154](/kb/rules/i-einv-ewb-2/#i-einv-ewb-154) | records sharing a boundary date |
| GST-R-431 | [I-EINV-EWB-140](/kb/rules/i-einv-ewb-2/#i-einv-ewb-140), [I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141), [I-EINV-EWB-431](/kb/rules/i-einv-ewb-4/#i-einv-ewb-431) | negative half at precision 2 |
| GST-R-432 | [I-EINV-EWB-142](/kb/rules/i-einv-ewb-2/#i-einv-ewb-142) | sales and a credit note |
| GST-R-433 | [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) | edit that makes GSTINs equal |
| GST-R-434 | [I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442), [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443) | place change from local to interstate |
| GST-R-435 | [I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428) | shipping bill edit with IRN in a filed month |
| GST-R-436 | [I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402), [I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483) | quantity missing on a goods line |
| GST-R-437 | [I-EINV-EWB-487](/kb/rules/i-einv-ewb-4/#i-einv-ewb-487) | manual record without validity |
| GST-R-438 | [I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297) | request omitting distance |
| GST-R-439 | [I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315), [I-EINV-EWB-317](/kb/rules/i-einv-ewb-3/#i-einv-ewb-317), [I-EINV-EWB-456](/kb/rules/i-einv-ewb-4/#i-einv-ewb-456), [I-EINV-EWB-458](/kb/rules/i-einv-ewb-4/#i-einv-ewb-458) | exactly 8 hours after expiry |
| GST-R-440 | [I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295) | schedule before window |
| GST-R-441 | [I-EINV-EWB-284](/kb/rules/i-einv-ewb-3/#i-einv-ewb-284) | reply without validity |
| GST-R-442 | [I-EINV-EWB-407](/kb/rules/i-einv-ewb-4/#i-einv-ewb-407), [I-EINV-EWB-409](/kb/rules/i-einv-ewb-4/#i-einv-ewb-409), [I-EINV-EWB-410](/kb/rules/i-einv-ewb-4/#i-einv-ewb-410), [I-EINV-EWB-411](/kb/rules/i-einv-ewb-4/#i-einv-ewb-411), [I-EINV-EWB-412](/kb/rules/i-einv-ewb-4/#i-einv-ewb-412), [I-EINV-EWB-413](/kb/rules/i-einv-ewb-4/#i-einv-ewb-413), [I-EINV-EWB-414](/kb/rules/i-einv-ewb-4/#i-einv-ewb-414), [I-EINV-EWB-415](/kb/rules/i-einv-ewb-4/#i-einv-ewb-415), [I-EINV-EWB-416](/kb/rules/i-einv-ewb-4/#i-einv-ewb-416) | two codes, one unknown |
