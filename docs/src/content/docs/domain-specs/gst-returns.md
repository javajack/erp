---
title: "GST returns"
description: "GSTR-1 data and filing, supplier statements and reconciliation, IMS, GSTR-3B, bill of entry, input service distribution, ITC-04 and GST reports."
sidebar:
  order: 95
---

&lt;!-- parts:start -->
:::note[This specification has 10 parts]
1. [GST returns](/domain-specs/gst-returns/)
2. [GST returns (part 2): GSTR-1 books](/domain-specs/gst-returns-2/): 24 requirements, GSTR-R-001 to GSTR-R-024
3. [GST returns (part 3): GSTR-1 portal, filing and exports](/domain-specs/gst-returns-3/): 40 requirements, GSTR-R-101 to GSTR-R-140
4. [GST returns (part 4): inward statements and imports](/domain-specs/gst-returns-4/): 22 requirements, GSTR-R-201 to GSTR-R-222
5. [GST returns (part 5): purchase reconciliation, credit month and IMS](/domain-specs/gst-returns-5/): 26 requirements, GSTR-R-301 to GSTR-R-326
6. [GST returns (part 6): GSTR-3B](/domain-specs/gst-returns-6/): 19 requirements, GSTR-R-401 to GSTR-R-419
7. [GST returns (part 7): bill of entry and input service distribution](/domain-specs/gst-returns-7/): 26 requirements, GSTR-R-501 to GSTR-R-556
8. [GST returns (part 8): ITC-04, statement exports and GST reports](/domain-specs/gst-returns-8/): 27 requirements, GSTR-R-601 to GSTR-R-637
9. [GST returns (part 9): settings, India, decisions and open questions](/domain-specs/gst-returns-9/)
10. [GST returns (part 10): traceability](/domain-specs/gst-returns-10/)

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

All of this page is [India]. Requirement ids start with GSTR. Ids in round brackets are business rules in the knowledge base.

Parts of this page:

1. This part: scope, concepts, records and lifecycles.
2. Part 2: GSTR-1 books (GSTR-R-001 onwards).
3. Part 3: GSTR-1 portal, filing and exports (GSTR-R-101 onwards).
4. Part 4: inward statements and imports (GSTR-R-201 onwards).
5. Part 5: reconciliation, claim month and IMS (GSTR-R-301 onwards).
6. Part 6: GSTR-3B (GSTR-R-401 onwards).
7. Part 7: bill of entry and ISD (GSTR-R-501 onwards).
8. Part 8: ITC-04, statement exports and reports (GSTR-R-601 onwards).
9. Part 9: settings, architecture-neutral requirements, India, user pain points, decisions, open questions.
10. Part 10: traceability.

## 1. Scope

In scope: how each return section is derived from the books, how portal data is downloaded, matched, classified and resolved, how filing state is tracked, customs bills of entry, ISD invoices, the job-work statement and GST reports.

Out of scope: tax determination on a transaction, e-invoice and e-way bill (GST transactions page). GSTR-9, GSTR-6 filing, GSTR-3B filing and payment and GSTR-1A have no rules in the knowledge base.

## 2. Concepts and records

**Terms.** GSTIN is a GST registration number. ITC is input tax credit. The portal is the government GST system. The books are the business's own documents. A return period is a month or quarter written MMYYYY.

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| Return period log | State of one return for one period and registration | type, period, GSTIN, filing and generation status, snapshots | GST Return Log |
| Inward record | One document reported by a supplier or the portal | supplier, number, date, taxes, match and decision | GST Inward Supply |
| Import log | Which statements were fetched | GSTIN, period, category, token | GSTR Import Log |
| IMS decision log | Pending saves of decisions | registration, actions | GSTR Action (under the return log) |
| Reconciliation workspace | Screen for matching | company, GSTIN, dates | Purchase Reconciliation Tool |
| IMS workspace | Screen for decisions | GSTIN, period | GST Invoice Management System |
| GSTR-1 workspace | Screen for preparing GSTR-1 | GSTIN, period | GSTR-1 |
| Purchase invoice | Book side of inward supplies | claim month, match status | Purchase Invoice |
| Bill of entry | Customs duty and import IGST | number, assessable value, duty, taxes | Bill of Entry |
| Distribution invoice | ISD passing credit to a branch | source purchase, turnovers, ratio | ISD Distribution Invoice |
| Recipient invoice | Branch receipt of that credit | distributor reference | ISD Recipient Invoice |
| Branch turnover | Turnover by state and year | company, state, period, amount | Turnover Record |
| GSTR-3B report | Stored summary return data | period, filter, JSON | GSTR 3B Report |
| Export workspace | GSTR-2A and 2B files | return type, months | GST Return Export |
| Registration record | Status of a GSTIN | status, dates | GSTIN |

~~~mermaid
erDiagram
  RETURN_LOG ||--o{ SNAPSHOT : stores
  IMPORT_LOG }o--|| RETURN_LOG : "same period"
  INWARD_RECORD }o--o| BOOK : "linked to"
  BOOK ||--o| CLAIM_MONTH : has
  BILL_OF_ENTRY }o--o{ PURCHASE_INVOICE : "clears lines of"
  DISTRIBUTION }o--|| PURCHASE_INVOICE : "draws credit from"
  RECIPIENT }o--o| DISTRIBUTION : receives
~~~

A book is a purchase invoice, bill of entry or ISD recipient invoice.

## 3. Lifecycles

### 3.1 GSTR-1 filing status

~~~mermaid
stateDiagram-v2
  [*] --> NotFiled
  NotFiled --> NotFiled: upload or reset
  NotFiled --> ReadyToFile: summary matches books
  ReadyToFile --> Filed: acknowledgement
  NotFiled --> Filed: manual mark or portal sync
  Filed --> NotFiled: unfile (no acknowledgement)
  ReadyToFile --> NotFiled: stale summary or new upload
~~~

| Transition | Trigger | Checks | Effects | Rules |
|---|---|---|---|---|
| Upload | User | No unfinished action, permissions | Status Not Filed; poll IP, P, PE, ER; P marks uploaded | [I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151), [I-GSTR1-156](/kb/rules/i-gstr1-2/#i-gstr1-156), [I-GSTR1-157](/kb/rules/i-gstr1-2/#i-gstr1-157), [I-GSTR1-158](/kb/rules/i-gstr1-2/#i-gstr1-158) |
| Reset | User | Same | Status Not Filed before the reply | [I-GSTR1-153](/kb/rules/i-gstr1-2/#i-gstr1-153), [I-GSTR1-154](/kb/rules/i-gstr1-2/#i-gstr1-154) |
| Prepare to file | User | Summaries equal exactly | Ready to File or Not Filed | [I-GSTR1-159](/kb/rules/i-gstr1-2/#i-gstr1-159), [I-GSTR1-162](/kb/rules/i-gstr1-2/#i-gstr1-162), [I-GSTR1-163](/kb/rules/i-gstr1-2/#i-gstr1-163) |
| File | User with code | Stored authenticated summary | Filed, date, acknowledgement, filed-through date | [I-GSTR1-164](/kb/rules/i-gstr1-2/#i-gstr1-164), [I-GSTR1-165](/kb/rules/i-gstr1-2/#i-gstr1-165) |
| Manual mark | User | Public list or force | Filed without acknowledgement | [I-GSTR1-172](/kb/rules/i-gstr1-2/#i-gstr1-172) |
| Unfile | User with write | No acknowledgement | Data removed, filed-through date rolled back | [I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182), [I-GSTR1-183](/kb/rules/i-gstr1-2/#i-gstr1-183) |
| Change after filing | Document submit or cancel | Filed-period guard | Log loses "latest"; refusal or comment | [I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113) |

### 3.2 Generation status

~~~mermaid
stateDiagram-v2
  [*] --> Blank
  Blank --> InProgress: request
  InProgress --> Generated: success
  InProgress --> Failed: error
  Failed --> InProgress: request again
  Generated --> InProgress: request again
~~~

A request is refused while In Progress or Queued ([I-GSTR1-173](/kb/rules/i-gstr1-2/#i-gstr1-173), [I-GSTR1-177](/kb/rules/i-gstr1-2/#i-gstr1-177), [I-GSTR1-178](/kb/rules/i-gstr1-2/#i-gstr1-178), [I-GSTR1-179](/kb/rules/i-gstr1-2/#i-gstr1-179)).

### 3.3 Inward record and book matching

~~~mermaid
stateDiagram-v2
  [*] --> Unmatched
  Unmatched --> Matched: automatic (Exact, Suggested, Mismatch)
  Unmatched --> Matched: manual link
  Matched --> Unlinked: unlink with exclusion
  Matched --> Unmatched: unlink or delete or cancel
  Unmatched --> Amended: superseded by amendment
  Matched --> Amended: superseded by amendment
~~~

| Transition | Trigger | Effects on the book | Rules |
|---|---|---|---|
| Automatic match | Reconciliation run | Match Found, claim month recalculated | [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146), [I-GSTR2-RECO-152](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-152) |
| Manual link | User | Old links released, Manual Match | [I-GSTR2-RECO-118](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-118) |
| Unlink | User | Unreconciled; claim month kept | [I-GSTR2-RECO-120](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-120), [I-GSTR2-RECO-121](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-121) |
| Accept, Pending, Ignore | User | Reconciled, Unreconciled, Ignored | [I-GSTR2-RECO-182](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-182), [I-GSTR2-RECO-183](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-183) |
| Cancel book | Document cancel | Link and status cleared, No Action | [I-GSTR2-RECO-218](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-218) |
| Amendment arrives | Import | Predecessor Amended, pointers copied | [I-GSTR2-RECO-017](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-017) |

### 3.4 IMS decision and upload

Decisions are No Action, Accepted, Rejected, Pending ([I-GSTR2-RECO-100](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-100)). A decision differing from the last uploaded one is pending upload; a successful save or reset sets the previous action to the sent one ([I-GSTR2-RECO-014](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-014), [I-GSTR2-RECO-089](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-089), [I-GSTR2-RECO-091](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-091)). A portal action is polled IP, P, PE, ER ([I-GSTR2-RECO-113](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-113)).

### 3.5 Input credit claim month

A book's claim month is Deferred or MMYYYY. It starts as the posting month, is recalculated by matching and IMS decisions, and is frozen once it is in a filed period ([I-GSTR2-RECO-021](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-021), [I-GSTR2-RECO-029](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-029), [I-GSTR2-RECO-030](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-030)).

### 3.6 Bill of entry and ISD invoices

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: validation and posting
  Submitted --> Cancelled: reverse posting
~~~

| Voucher | On submit | On cancel | Rules |
|---|---|---|---|
| Bill of entry | Post ledger; reduce pending quantity | Reverse; restore pending; unlink inward records | [I-GSTR3B-ISD-035](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-035), [I-GSTR3B-ISD-031](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-031), [I-GSTR3B-ISD-040](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-040) |
| Distribution | Post; update distributed percentage; queue turnover; create receipt | Reverse; recompute percentage | [I-GSTR3B-ISD-128](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-128), [I-GSTR3B-ISD-129](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-129), [I-GSTR3B-ISD-130](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-130) |
| Recipient | Post | Reverse; unlink inward records | [I-GSTR3B-ISD-163](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-163), [I-GSTR3B-ISD-162](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-162) |

### 3.7 Background jobs

GSTR-3B report: In Process, Generated or Failed on each save ([I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202), [I-GSTR3B-ISD-204](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-204), [I-GSTR3B-ISD-205](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-205)). Statement export: queued, then a private file that is reusable until a newer sync or 24 hours ([I-GSTR3B-ISD-279](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-279), [I-GSTR3B-ISD-286](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-286)).
