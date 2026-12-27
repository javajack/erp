---
title: "GST on transactions"
description: "Party and GSTIN checks, place of supply, tax determination, reverse charge, ineligible credit and posted-document rules."
sidebar:
  order: 80
---

&lt;!-- parts:start -->
:::note[This specification has 5 parts]
1. [GST on transactions](/domain-specs/gst-transactions/): 56 requirements, GST-R-001 to GST-R-054
2. [GST on transactions (part 2)](/domain-specs/gst-transactions-2/): 46 requirements, GST-R-055 to GST-R-100
3. [GST on transactions (part 3)](/domain-specs/gst-transactions-3/)
4. [GST on transactions (part 4: further requirements for setup, movements, payments and portal hand-off)](/domain-specs/gst-transactions-4/): 54 requirements, GST-R-201 to GST-R-254
5. [GST on transactions (part 6: further requirements for the government API clients, registration checks, turnover records and e-way bill upkeep)](/domain-specs/gst-transactions-6/): 42 requirements, GST-R-401 to GST-R-442

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

## 1. Scope

This page specifies how the system applies India's goods and services tax (GST) to transactions and how it talks to the government systems. It covers: registration numbers and party checks, place of supply, tax determination and component amounts, reverse charge, ineligible input tax credit, imports, advances, electronic invoicing (e-invoice), e-way bills, and the API clients for those services. All of it is India-specific and tagged [India].

It leaves to other pages:

- Returns: GSTR-1, purchase reconciliation with GSTR-2A and 2B, GSTR-3B and input service distribution belong to the gst-returns page. This page says only what a transaction must record so that those work.
- Journal mechanics ([posting engine](/core/posting-engine/), [ledger kernel](/core/ledger-kernel/)), the generic tax engine ([tax engine](/core/tax-engine/)) and the document lifecycle ([documents](/core/documents/)).
- Stock movements and valuation (inventory pages). This page says only what GST adds to them.
- The design view of the GST pack is in [GST pack](/compliance/gst/). This page is the detailed behaviour behind it.

Rule packages used: I-TXN, I-EINV-EWB and I-CONST-SETUP, all re-read line by line.

The page is in three parts:

| Part | Content |
|---|---|
| This part | Scope, records, lifecycles, requirements for setup, parties, place of supply, tax determination, reverse charge, credit, imports and advances |
| [Part 2](/domain-specs/gst-transactions-2/) | Requirements for portal access, e-invoice, e-way bill and failure handling |
| [Part 3](/domain-specs/gst-transactions-3/) | Worked calculations, settings, architecture-neutral requirements, India notes, competitors, defects not to copy, open questions, traceability |

Terms used below:

| Term | Meaning |
|---|---|
| GSTIN | 15-character GST registration number |
| Posted | What the source calls submitted: the final, ledger-affecting state of a document |
| Company side, party side | The company's own registration and address on a document, and the counterparty's |
| Place of supply | The state (or "96-Other Countries") that the supply is taken to happen in, written as a two-digit code, a hyphen and the name |
| Interstate | The place of supply differs from the supplier's state, or the party is a Special Economic Zone (SEZ) |
| Component | One of central (CGST), state or union territory (SGST), integrated (IGST), compensation cess, and cess charged per unit of quantity |
| Reverse charge | The recipient, not the supplier, owes the tax |
| Ineligible credit | GST paid on a purchase that the buyer may not set off |
| IRP, IRN | Invoice registration portal and the invoice reference number it issues |
| EWB | E-way bill, the movement document for goods |
| GSP | GST Suvidha provider, the gateway service between software and the government portals |

## 2. Concepts and records

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| GST configuration | One set of GST switches, thresholds, accounts and credentials for the installation | switches, limits, account rows, credential rows | GST Settings (single record) |
| Company account row | Ledger accounts for each component by use | company, account type, five account links | GST Account (gst_accounts) |
| Credential row | Portal login per registration and service | GSTIN, service, username, password, token data | GST Credential |
| Tax category | A named tax scenario | interstate flag, reverse charge flag, default flag | Tax Category |
| Item tax template | Treatment and rate for an item | GST treatment, GST rate, per-account rates | Item Tax Template |
| Classification code | HSN (goods) or SAC (services) code with default templates | code, description, tax rows | GST HSN Code |
| Party registration data | GSTIN, category, PAN on parties and addresses | gstin, gst_category, pan, state and code | Customer, Supplier, Company, Address |
| Registration status cache | Last known portal status of a GSTIN | status, registration and cancellation dates, blocked flag, check time | GSTIN |
| PAN record | Permanent account number with its status | PAN, status | PAN |
| Transaction GST data | Tax facts stored on each document and line | company and party GSTIN, category, place of supply, scope flags, treatment, taxable value, component rates and amounts | custom fields on sales, purchase, stock and payment documents |
| Invoice registration log | Evidence of an e-invoice | IRN, acknowledgement number and time, signed data, signed QR, cancellation data, sandbox flag | e-Invoice Log |
| E-way bill log | Evidence of an e-way bill | number, data, validity, PDF, latest-data flag, extension schedule | e-Waybill Log |
| Portal exchange log | Every request and reply with a government or provider API | URL, request id, masked headers, body, reply, error, status | Integration Request |
| Import document | Customs bill of entry with duty and import GST | purchase references, taxable values, component amounts | Bill of Entry |

Relations. A company has many registrations (GSTINs); each address may carry one. A transaction freezes the company GSTIN, party GSTIN, party category and place of supply at the time it is prepared. An invoice has at most one live IRN and at most one live e-way bill; each log record keeps the history of one. A portal exchange log row points to the document it served.

~~~mermaid
flowchart LR
  P[Party and address: GSTIN, category, state] --> T[Transaction: place of supply, components]
  C[Company registration and GST accounts] --> T
  I[Item code and template] --> T
  T --> EI[e-Invoice log]
  T --> EW[e-Way Bill log]
  EI --> X[Portal exchange log]
  EW --> X
~~~

## 3. Lifecycles

### E-invoice status on an invoice

The invoice carries an e-invoice status separate from its document state. ([I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209), [I-TXN-194](/kb/rules/i-txn-2/#i-txn-194), [I-TXN-263](/kb/rules/i-txn-3/#i-txn-263))

~~~mermaid
stateDiagram-v2
  [*] --> Blank
  Blank --> NotApplicable: ineligible or disabled
  Blank --> Pending: eligible submission without IRN
  Pending --> Generated: portal returns IRN
  Pending --> Failed: generation error, no retry
  Pending --> AutoRetry: eligible error, retry on
  AutoRetry --> Generated: retry job succeeds
  AutoRetry --> Failed
  Failed --> Generated: manual generation
  Generated --> Cancelled: portal cancel within the window
  Generated --> ManuallyCancelled: cancellation recorded by user
  Pending --> ManuallyGenerated: user records an outside IRN
  Generated --> PendingCancellation: invoice cancelled while IRN is live
  PendingCancellation --> Cancelled
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| to Not Applicable or Pending | validation and submission of the invoice | applicability (GST-R-066) | status only ([I-TXN-194](/kb/rules/i-txn-2/#i-txn-194)) |
| to Generated | portal success, or duplicate reply matched | payload checks (GST-R-069 to GST-R-072) | IRN, log, QR data stored ([I-EINV-EWB-180](/kb/rules/i-einv-ewb-2/#i-einv-ewb-180), [I-EINV-EWB-190](/kb/rules/i-einv-ewb-2/#i-einv-ewb-190)) |
| to Auto-Retry or Failed | portal error | retry eligibility (GST-R-097) | status written with a new version and the user told; for Auto-Retry the retry-pending flag is also set, without changing the modification time ([I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018), [I-CONST-SETUP-019](/kb/rules/i-const-setup-1/#i-const-setup-019)) |
| to Cancelled | cancel call accepted | 24-hour window, IRN present (GST-R-078) | log updated, IRN cleared ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192)) |
| to Manually Cancelled | user records a cancellation done outside | permission, IRN present | as above without a portal call ([I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206)) |
| to Manually Generated | user enters IRN and acknowledgement | permission | stored without a portal call ([I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199)) |
| to Pending Cancellation | invoice cancelled while the IRN is live | cancellation flow (GST-R-079) | status only ([I-TXN-128](/kb/rules/i-txn-2/#i-txn-128), [I-TXN-190](/kb/rules/i-txn-2/#i-txn-190)) |

### E-way bill status on a document

~~~mermaid
stateDiagram-v2
  [*] --> Blank
  Blank --> Pending: applicable on submission
  Blank --> NotApplicable
  Pending --> Generated: portal success
  Pending --> ManuallyGenerated: user records a number
  Pending --> AutoRetry
  Pending --> Failed
  AutoRetry --> Generated
  Generated --> Cancelled: within 24 hours
  Generated --> ManuallyCancelled: cancellation recorded
  Generated --> Generated: vehicle, transporter or validity update
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| to Pending or Not Applicable | submission | applicability (GST-R-081) | status only ([I-TXN-186](/kb/rules/i-txn-2/#i-txn-186)) |
| to Generated | portal success, or bill found for the same document | payload checks (GST-R-082 to GST-R-086) | number, validity, log, optional PDF ([I-EINV-EWB-261](/kb/rules/i-einv-ewb-3/#i-einv-ewb-261), [I-EINV-EWB-266](/kb/rules/i-einv-ewb-3/#i-einv-ewb-266)) |
| Generated, update | vehicle, transporter or validity call | role, window and validity checks | log data refreshed (GST-R-090 to GST-R-095) |
| to Cancelled | cancel call | 24 hours from creation, not already cancelled | number cleared from the document; log kept ([I-TXN-272](/kb/rules/i-txn-3/#i-txn-272), [I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305)) |
| to Manually Cancelled or Manually Generated | user record | permission | stored without portal call ([I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318), [I-CONST-SETUP-524](/kb/rules/i-const-setup-5/#i-const-setup-524)) |

### Import bill of entry

A Bill of Entry is a postable document created from an import purchase invoice with pending quantity (GST-R-046). It is posted or cancelled like any other document; cancellation reverses its ledger entries. ([I-TXN-131](/kb/rules/i-txn-2/#i-txn-131), [I-TXN-132](/kb/rules/i-txn-2/#i-txn-132), [I-CONST-SETUP-482](/kb/rules/i-const-setup-5/#i-const-setup-482))

### Portal session for a registration

| State | Meaning | Leaves it by |
|---|---|---|
| No token | Never signed in, or token discarded | authentication (NIC standard APIs) or OTP login (returns APIs) |
| Valid token | Cached with its expiry | expiry, or an invalid-token reply, which clears it and signs in once more |
| OTP required (returns) | Portal asked for a one-time code | the user enters the code |

([I-EINV-EWB-022](/kb/rules/i-einv-ewb-1/#i-einv-ewb-022), [I-EINV-EWB-053](/kb/rules/i-einv-ewb-1/#i-einv-ewb-053), [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057))

## 4. Requirements

Every requirement is [India] unless it says otherwise.

### Setup, registrations and accounts

#### GST-R-001 GSTIN shape and check character [India]
The system must normalise a GSTIN (trim, uppercase) on parties, addresses and transactions before using it, and treat an empty value as no registration. A non-empty value must have exactly 15 characters, and its last character must be the correct check character. ([I-TXN-001](/kb/rules/i-txn-1/#i-txn-001), [I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027))

- Check character: with the alphabet of digits followed by A to Z (36 symbols), take the first 14 characters from left to right, multiply each symbol's zero-based position by alternating factors 1 and 2 starting with 1, add the quotient and remainder of each product divided by 36, and require the last character to be the symbol at position (36 - (total mod 36)) mod 36. ([I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028), [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001))
- A transporter identifier skips the check character but not the length. ([I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027), [I-TXN-066](/kb/rules/i-txn-1/#i-txn-066))
- Refusals: wrong length (state the required length); wrong check character. ([I-TXN-001](/kb/rules/i-txn-1/#i-txn-001), [I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027), [I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028))
- A form must refuse input longer than 15 characters and act only at exactly 15. ([I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459))

#### GST-R-002 GSTIN format by category [India]
The system must hold these formats and use them for category checks: ([I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030), [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031))

| Format | Shape (in order) |
|---|---|
| Regular, composition, SEZ, deemed export, input service distributor | 2 digits, 5 letters, 4 digits, 1 letter, 1 non-zero digit or letter, one of Z, 1 to 9, A, B or D to J, 1 digit or letter |
| Government form of the above | 2 digits, 4 letters, 5 digits, 1 letter, 1 digit, Z, 1 digit |
| Tax collector (e-commerce operator) | as the first form with C as the second-last character |
| Tax deductor | 2 digits, 4 letters, 1 digit or letter, 4 digits, 1 letter, 1 non-zero digit or letter, D, 1 digit or letter |
| Non-resident, online service provider (OIDAR), UIN holder | 4 digits, 3 letters, 5 digits, then NR, OS, or UN or ON, then 1 letter or digit; OIDAR starts with 99 |

Refusal: an e-commerce operator GSTIN that does not match the collector format. ([I-CONST-SETUP-029](/kb/rules/i-const-setup-1/#i-const-setup-029), [I-TXN-067](/kb/rules/i-txn-1/#i-txn-067))

#### GST-R-003 GST category of a party or address [India]
Every party and address must carry one category from: Registered Regular, Registered Composition, Unregistered, SEZ, Overseas, Deemed Export, UIN Holders, Tax Deductor, Tax Collector, Input Service Distributor. ([I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149))

Choose it in this order: keep Overseas; keep Deemed Export when a GSTIN is present; otherwise, when portal autofill is available and the GSTIN or category changed (outside data import), prefer the category the portal lookup returns; otherwise infer locally. A lookup failure is not an error. Write and announce only a change. ([I-TXN-002](/kb/rules/i-txn-1/#i-txn-002), [I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542))

Local inference: ([I-TXN-003](/kb/rules/i-txn-1/#i-txn-003), [I-CONST-SETUP-037](/kb/rules/i-const-setup-1/#i-const-setup-037), [I-CONST-SETUP-038](/kb/rules/i-const-setup-1/#i-const-setup-038))

| Situation | Category |
|---|---|
| No GSTIN, known foreign country (or no country and already Overseas) | Overseas |
| No GSTIN otherwise | Unregistered |
| GSTIN matches deductor, then collector format | Tax Deductor, Tax Collector |
| GSTIN matches the regular format | keep Registered Composition, SEZ, Deemed Export or Input Service Distributor if already set, else Registered Regular |
| GSTIN matches UIN format | UIN Holders |
| GSTIN matches OIDAR or non-resident format | Overseas |
| Anything else | Registered Regular |

Compatibility, refused on save: a category other than Unregistered or Overseas without a GSTIN; Unregistered with a GSTIN; a GSTIN that does not match its category's format. ([I-TXN-004](/kb/rules/i-txn-1/#i-txn-004), [I-CONST-SETUP-032](/kb/rules/i-const-setup-1/#i-const-setup-032), [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033))

#### GST-R-004 PAN [India]
A GSTIN must set the party PAN to characters 3 to 12 when they form 5 letters, 4 digits and 1 letter, and to empty otherwise. Without a GSTIN a typed PAN is trimmed, uppercased and refused if malformed; an empty PAN is left alone. ([I-TXN-005](/kb/rules/i-txn-1/#i-txn-005), [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034), [I-CONST-SETUP-543](/kb/rules/i-const-setup-5/#i-const-setup-543))

- For Customer and Supplier forms the fourth PAN character suggests the party type: F is Partnership, C is Company, anything else Individual. ([I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461))
- A duplicate PAN on other parties of the same type, or a duplicate GSTIN on those parties or their linked addresses, must be shown as a warning that does not block saving. The check covers customers, suppliers and companies only and needs permission on that party type. ([I-CONST-SETUP-081](/kb/rules/i-const-setup-1/#i-const-setup-081), [I-CONST-SETUP-082](/kb/rules/i-const-setup-1/#i-const-setup-082), [I-CONST-SETUP-083](/kb/rules/i-const-setup-1/#i-const-setup-083))

#### GST-R-005 Address state, state code and postal code [India]
An address outside India must be Overseas, and its GST state and state number must be cleared. An Indian address must have a state from the official list, the state number is taken from that list (leading zero kept), and it must equal the first two characters of any GSTIN. An Indian address may be Overseas (high seas sale). An address with an empty country counts as outside India. ([I-TXN-009](/kb/rules/i-txn-1/#i-txn-009), [I-TXN-010](/kb/rules/i-txn-1/#i-txn-010), [I-CONST-SETUP-544](/kb/rules/i-const-setup-5/#i-const-setup-544))

- Indian postal codes must be 6 digits not starting with 0, and the first 3 digits must fall in the state's interval. Other Territory (97) and Other Countries (96) have no interval. ([I-TXN-011](/kb/rules/i-txn-1/#i-txn-011), [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035), [I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036))
- Refusals: foreign address with another category; missing or unknown state; GSTIN prefix different from the state number (name the expected state and code); bad postal code format; postal code outside the state's range. ([I-TXN-009](/kb/rules/i-txn-1/#i-txn-009), [I-TXN-010](/kb/rules/i-txn-1/#i-txn-010), [I-TXN-011](/kb/rules/i-txn-1/#i-txn-011))

State codes: ([I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002))

| Codes | States and union territories |
|---|---|
| 01 to 10 | 01 Jammu and Kashmir, 02 Himachal Pradesh, 03 Punjab, 04 Chandigarh, 05 Uttarakhand, 06 Haryana, 07 Delhi, 08 Rajasthan, 09 Uttar Pradesh, 10 Bihar |
| 11 to 20 | 11 Sikkim, 12 Arunachal Pradesh, 13 Nagaland, 14 Manipur, 15 Mizoram, 16 Tripura, 17 Meghalaya, 18 Assam, 19 West Bengal, 20 Jharkhand |
| 21 to 30 | 21 Odisha, 22 Chhattisgarh, 23 Madhya Pradesh, 24 Gujarat, 26 Dadra and Nagar Haveli and Daman and Diu, 27 Maharashtra, 29 Karnataka, 30 Goa |
| 31 to 38, special | 31 Lakshadweep Islands, 32 Kerala, 33 Tamil Nadu, 34 Puducherry, 35 Andaman and Nicobar Islands, 36 Telangana, 37 Andhra Pradesh, 38 Ladakh, 96 Other Countries, 97 Other Territory |

Postal prefix intervals (first three digits, inclusive): ([I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036))

| State | Prefixes | State | Prefixes |
|---|---|---|---|
| Jammu and Kashmir | 180-194 | Assam | 781-788 |
| Himachal Pradesh | 171-177 | West Bengal | 700-743 |
| Punjab | 140-160 | Jharkhand | 813-835 |
| Chandigarh | 140, 160 | Odisha | 751-770 |
| Uttarakhand | 244-263 | Chhattisgarh | 490-497 |
| Haryana | 121-136 | Madhya Pradesh | 450-488 |
| Delhi | 110 | Gujarat | 360-396 |
| Rajasthan | 301-345 | Dadra and Nagar Haveli and Daman and Diu | 362, 396 |
| Uttar Pradesh | 201-285 | Maharashtra | 400-445 |
| Bihar | 800-855 | Karnataka | 560-591 |
| Sikkim | 737 | Goa | 403 |
| Arunachal Pradesh | 790-792 | Lakshadweep | 682 |
| Nagaland | 797-798 | Kerala | 670-695 |
| Manipur | 795 | Tamil Nadu | 600-643 |
| Mizoram | 796 | Puducherry | 533, 605, 607, 609, 673 |
| Tripura | 799 | Andaman and Nicobar | 744 |
| Meghalaya | 793-794 | Andhra Pradesh | 500-535 |
| Telangana | 500-509, 518, 533 | Ladakh | 180, 181, 184, 190-191, 194 |

#### GST-R-006 Keeping related records consistent [India]
When a party or address changes its GSTIN, the system must find the other addresses, suppliers, customers and companies still carrying the old number (subject to the user's read permission), show them, and update them only on confirmation, saving each with normal checks. Removing the number also counts as a change. ([I-TXN-006](/kb/rules/i-txn-1/#i-txn-006), [I-TXN-007](/kb/rules/i-txn-1/#i-txn-007), [I-CONST-SETUP-546](/kb/rules/i-const-setup-5/#i-const-setup-546))

- Refusal: the lookup needs select or read permission on Address, Supplier, Customer and Company; a user without it on any one gets a permission error that interrupts the save. ([I-TXN-006](/kb/rules/i-txn-1/#i-txn-006))
- When an address gets a new non-empty GSTIN, linked customers and suppliers that are Unregistered and have no PAN or the same PAN must receive the address GSTIN, category and PAN, written directly without the party's save checks. Clearing a GSTIN does not propagate. ([I-TXN-012](/kb/rules/i-txn-1/#i-txn-012), [I-CONST-SETUP-545](/kb/rules/i-const-setup-5/#i-const-setup-545))
- A transporter with a GSTIN and no transporter identifier gets the GSTIN as identifier. A separately entered identifier must share the PAN part of the GSTIN and match the registered format (no check character). ([I-TXN-013](/kb/rules/i-txn-1/#i-txn-013), [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014))
- A supplier with a tax category takes its reverse charge flag from that category on every save. ([I-TXN-015](/kb/rules/i-txn-1/#i-txn-015))
- Design decision: apply the confirmed propagation as one atomic batch, because the source leaves earlier saves in place or not depending on the framework. ([I-TXN-007](/kb/rules/i-txn-1/#i-txn-007))

#### GST-R-007 Registration status check [India]
When status validation is on, the system must check the party GSTIN against its portal status for the transaction date (transaction date, else posting date), on sales, purchase and payment documents and again on a submitted document whose party address or place of supply changes. ([I-TXN-055](/kb/rules/i-txn-1/#i-txn-055), [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064), [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122))

- Refresh the cached status when it is missing, not Active or Cancelled, or at least the refresh interval in days old (default 30). With production API access, a refresh is queued after commit in the background with a job identifier built from GSTIN, date and hour (the rules do not state that this prevents a second refresh in the same hour); otherwise the stored record is checked at once. ([I-TXN-064](/kb/rules/i-txn-1/#i-txn-064))
- Refusals: no registration date on the record; transaction date before registration; a cancelled GSTIN on or after the cancellation date; any status other than Active or Cancelled. A background check only logs the violation. ([I-TXN-065](/kb/rules/i-txn-1/#i-txn-065))
- A form shows the status (Active, Cancelled, Not Available, other) and may force a refresh. ([I-CONST-SETUP-463](/kb/rules/i-const-setup-4/#i-const-setup-463))

#### GST-R-008 Company GST accounts [India]
The system must keep, per company, rows that map an account type (Input, Output, Purchase Reverse Charge, Sales Reverse Charge, Output Refund) to a central, state and integrated tax account, and optionally a cess and a per-quantity cess account. ([I-CONST-SETUP-104](/kb/rules/i-const-setup-1/#i-const-setup-104))

- Lookup takes the first row for the company and type. A missing row is an error that names company, type and settings, except Sales Reverse Charge when reverse charge on sales is off. A lookup without a company is refused. ([I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048))
- Each account is classed by component with the suffix for reverse charge or refund; this class drives every later check. The class is held once per account across all companies, so an account listed in more than one row takes the class of the last one. ([I-CONST-SETUP-051](/kb/rules/i-const-setup-1/#i-const-setup-051), [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051))
- Posting any ledger row to a configured GST account without a company GSTIN must be refused (except cancellations, non-Indian and unregistered companies), with a pointer to repair the registration. A journal with GST accounts takes the single registration of the company if there is exactly one, else requires the user to choose. ([I-TXN-036](/kb/rules/i-txn-1/#i-txn-036), [I-TXN-037](/kb/rules/i-txn-1/#i-txn-037), [I-TXN-038](/kb/rules/i-txn-1/#i-txn-038), [I-TXN-039](/kb/rules/i-txn-1/#i-txn-039), [I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475))

#### GST-R-009 Default tax setup [India]
When a company is created for India (or changes country to India) the system must install default tax categories and sales, purchase and item tax templates for the chosen rate (default 18), and create the accounts Customs Duty Payable, Customs Duty Expense, GST Expense and ISD Distribution Provisional where the parent groups exist. ([I-TXN-019](/kb/rules/i-txn-1/#i-txn-019), [I-TXN-020](/kb/rules/i-txn-1/#i-txn-020), [I-TXN-021](/kb/rules/i-txn-1/#i-txn-021))

- Rate scaling: with another rate, rows of the sales and purchase templates whose absolute rate is 18 get the new rate and the others half of it, rounded to 3 places; item tax templates are not rescaled. ([I-TXN-022](/kb/rules/i-txn-1/#i-txn-022))
- Reuse an existing enabled default category with the same interstate and reverse charge flags; never create a second template for a category the company already covers. ([I-TXN-023](/kb/rules/i-txn-1/#i-txn-023), [I-TXN-024](/kb/rules/i-txn-1/#i-txn-024))
- Only one enabled default category may exist for each combination of interstate and reverse charge. ([I-TXN-027](/kb/rules/i-txn-1/#i-txn-027))
- Register the Input, Output, Purchase Reverse Charge and Sales Reverse Charge account triples found by name. ([I-TXN-025](/kb/rules/i-txn-1/#i-txn-025))
- Refusal: caller without write access on the company. ([I-TXN-021](/kb/rules/i-txn-1/#i-txn-021))
- Deleting an Indian company removes its accounts, credentials and applicability rows, and switches e-invoicing off if the restricted company list thereby becomes empty (with the API, e-invoicing and the company restriction all on). ([I-TXN-017](/kb/rules/i-txn-1/#i-txn-017), [I-TXN-018](/kb/rules/i-txn-1/#i-txn-018))

#### GST-R-010 Installation defaults [India]
Installing the India module must seed classification codes (only into an empty table), unit mappings and these settings: validate HSN on with minimum 6 digits, tax breakup by classification code on, reverse charge in sales off, e-way bill on with threshold 50,000, supplier invoice number required, no e-invoice for nil-rated or exempt supplies, API, autofill, automatic generation and retry on, registration status validation off, e-invoice applicability from the install date, reporting time limit 30 days, sandbox only in developer mode. It also sets the returns switches: automatic reconciliation (inward supply period 2, Tuesdays and Fridays), keeping the login until API access ends, the GSTR-1 API, comparison of unfiled data, transaction freezing, expense distribution with ISD credit and automatic ISD recipient invoices, all on. ([I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127), [I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129), [I-CONST-SETUP-130](/kb/rules/i-const-setup-2/#i-const-setup-130), [I-CONST-SETUP-131](/kb/rules/i-const-setup-2/#i-const-setup-131), [I-CONST-SETUP-132](/kb/rules/i-const-setup-2/#i-const-setup-132), [I-CONST-SETUP-133](/kb/rules/i-const-setup-2/#i-const-setup-133))

- Unit mappings are added only for existing units that have none. ([I-CONST-SETUP-133](/kb/rules/i-const-setup-2/#i-const-setup-133))
- Where an Indian company already exists at installation, a later patch adjusts the settings from history dated after 1 April 2019: it turns reverse charge in sales on (and shows its fields) if a reverse charge sales invoice exists, and turns e-way bill from delivery note on unless some delivery note already carries an e-way bill number. ([I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129))

#### GST-R-011 Classification codes on items and lines [India]
With HSN validation on, a sales item must carry a code of length 4, 6 or 8 that is at least the configured minimum (default 6). An item with no tax rows copies the tax templates of its code; a code with no master record then stops the item save. ([I-TXN-030](/kb/rules/i-txn-1/#i-txn-030), [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031))

- On sales transactions, with the switch on, remove spaces from each code; on submission refuse missing or wrong-length codes and list the row numbers; before submission only warn (missing first, then invalid). ([I-TXN-060](/kb/rules/i-txn-1/#i-txn-060), [I-TXN-061](/kb/rules/i-txn-1/#i-txn-061))
- Import purchases (Overseas or SEZ, in scope) always need codes of length 4, 6 or 8, whatever the switch says, refused even on drafts. ([I-TXN-129](/kb/rules/i-txn-2/#i-txn-129))
- A minimum above 8 makes every code invalid; validate the setting. ([I-TXN-030](/kb/rules/i-txn-1/#i-txn-030))

#### GST-R-012 Item tax templates [India]
A template has a treatment (Taxable, Nil-Rated, Exempted, Non-GST) and a GST rate. A non-Taxable treatment forces rate 0; Taxable needs a rate above 0 and at most 100. Each account rate, ignoring its sign, must equal the full GST rate on integrated accounts and half of it on central and state accounts, compared exactly; other accounts are ignored. Refusal lists all offending rows and the expected percentages. ([I-TXN-032](/kb/rules/i-txn-1/#i-txn-032), [I-TXN-033](/kb/rules/i-txn-1/#i-txn-033))

- A form rescales template rows when the rate changes: full for integrated, half for central and state, negative for sales reverse charge and output refund accounts (and purchase reverse charge accounts only when a purchase template tax row using one of them is of type Add), unrounded. ([I-CONST-SETUP-471](/kb/rules/i-const-setup-4/#i-const-setup-471), [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472), [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034))

#### GST-R-443 Repairing the classification code master [India]
When the India module is installed or upgraded over existing data, the system must repair the classification code master once, unless the master was freshly seeded in the same run. ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553), [I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127))

- Keep the master codes that items use, delete every other master code and load the standard list again. ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553))
- Then give each used code of 3, 5 or 7 characters one leading zero, merging into the padded code when it already exists. ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553))
- A custom code that no item uses is lost unless the standard list holds it, and a code used only on transactions is not preserved. ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553))
- The source saves the renames in batches of 100, so an interrupted repair is left partly applied. ([I-CONST-SETUP-553](/kb/rules/i-const-setup-5/#i-const-setup-553))

#### GST-R-444 One-time migration reminders [India]
The system must keep two one-time reminders, each set for every user with the Accounts Manager role. ([I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555))

- Item tax templates: set only when the migration from the old nil-rated or exempt item flag created at least one new template. The migration runs only where items still have that flag. ([I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555))
- GST category: set only when a company in India exists and some purchase invoice has the credit class Input Service Distributor. ([I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555))
- Dismissing a reminder clears it for the current user only; other users keep it until each dismisses it. ([I-CONST-SETUP-555](/kb/rules/i-const-setup-5/#i-const-setup-555), [I-CONST-SETUP-067](/kb/rules/i-const-setup-1/#i-const-setup-067), [I-CONST-SETUP-068](/kb/rules/i-const-setup-1/#i-const-setup-068))

### Party and transaction gates

#### GST-R-013 When GST processing applies [India]
A document is handled as GST when it carries a company GSTIN, or the company is in India and its category is not Unregistered. Opening entries skip ordinary GST checks. A bypassed document still has its tax rows classified (cleared to none), item treatments updated and item details reset. ([I-TXN-040](/kb/rules/i-txn-1/#i-txn-040), [I-TXN-049](/kb/rules/i-txn-1/#i-txn-049), [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051))

#### GST-R-014 Out-of-scope exclusion [India]
Each sales and purchase invoice must carry an out-of-scope flag and reason: Opening Entry for opening entries; Same GSTIN when the company GSTIN equals the party GSTIN; otherwise, for a document linked to an original, only the original's reason Marked by User is inherited; otherwise the user's own tick is recorded as Marked by User. ([I-TXN-041](/kb/rules/i-txn-1/#i-txn-041), [I-TXN-042](/kb/rules/i-txn-1/#i-txn-042))

- An excluded (non-opening) document turns automatic taxes off and clears reverse charge and export-with-tax. If the exclusion is lifted, automatic taxes are restored only if the exclusion turned them off. ([I-TXN-043](/kb/rules/i-txn-1/#i-txn-043))
- An excluded document may carry no GST charges. ([I-TXN-071](/kb/rules/i-txn-1/#i-txn-071))
- After submission the exclusion status may not change; cancel and amend. ([I-TXN-121](/kb/rules/i-txn-1/#i-txn-121))
- When mapping from a source to a target excluded for a reason other than Opening Entry, clear the tax template name, remove GST rows and recompute totals. ([I-TXN-114](/kb/rules/i-txn-1/#i-txn-114))

#### GST-R-015 Mandatory data and order of checks [India]
Validation must require, in this order: company address on sales (billing address on purchases), company GSTIN, place of supply, and GST category (a quotation to a non-customer defaults to Unregistered). ([I-TXN-054](/kb/rules/i-txn-1/#i-txn-054))

Then the checks run in this order, stopping at the first refusal: overseas eligibility; on sales, distributor exclusion, classification codes and reverse charge buyer; on sales and customer payments, OIDAR buyer; registration status, transporter identifier, e-commerce operator GSTIN; category against GSTIN; account checks; reverse charge balance or refund balance; taxable value, item tax detail, item components, templates. ([I-TXN-055](/kb/rules/i-txn-1/#i-txn-055))

- Customer payments with tax rows run this path with export-with-tax forced on; they get no refund balance check and no item-level checks. ([I-TXN-049](/kb/rules/i-txn-1/#i-txn-049), [I-TXN-055](/kb/rules/i-txn-1/#i-txn-055))
- A new document created before the party's address was chosen recomputes the GST details once the address is present, and tells the user if the place of supply changed. ([I-TXN-044](/kb/rules/i-txn-1/#i-txn-044), [I-TXN-050](/kb/rules/i-txn-1/#i-txn-050))

#### GST-R-016 Sales restrictions [India]
The system must refuse: outward supply from an Input Service Distributor address ([I-TXN-059](/kb/rules/i-txn-1/#i-txn-059)); reverse charge sales without the buyer's GSTIN ([I-TXN-062](/kb/rules/i-txn-1/#i-txn-062)); sales or customer payments to an OIDAR GSTIN (99, 2 digits, 3 letters, 5 digits, OS, 1 alphanumeric) ([I-TXN-063](/kb/rules/i-txn-1/#i-txn-063)); any purchase or sale that is overseas or SEZ while overseas transactions are disabled, and such a POS invoice even when enabled; while disabled, saving an SEZ or Overseas address is refused too ([I-TXN-058](/kb/rules/i-txn-1/#i-txn-058)); on sales, place of supply 96-Other Countries for a category other than Overseas, and an Overseas sale with an Indian place of supply unless it has an Indian shipping address ([I-TXN-057](/kb/rules/i-txn-1/#i-txn-057)).

- Repeat the place of supply, overseas, OIDAR, registration status, category and GST account checks on a submitted sales document when its party address or place changes. ([I-TXN-121](/kb/rules/i-txn-1/#i-txn-121), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122))

#### GST-R-017 Numbering for GST documents [India]
A GST document number must be at most 16 characters, start with a letter or digit and contain only letters, digits, hyphen and slash. Sales invoices are checked at validation; self-invoices too. Electronic requests also refuse a bad number, while a purchase under reverse charge without a supplier GSTIN, the qualifying stock movements and the input service distribution invoice only get a warning. ([I-TXN-182](/kb/rules/i-txn-2/#i-txn-182), [I-CONST-SETUP-069](/kb/rules/i-const-setup-1/#i-const-setup-069))

### Place of supply and direction

#### GST-R-018 Place of supply for sales and customer payments [India]
Keep a place already on the document unless a refresh is asked for. Otherwise: ([I-TXN-083](/kb/rules/i-txn-1/#i-txn-083), [I-TXN-084](/kb/rules/i-txn-1/#i-txn-084), [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044), [I-CONST-SETUP-045](/kb/rules/i-const-setup-1/#i-const-setup-045))

1. If the customer is Overseas: 96-Other Countries, unless the shipping address is Indian with a state number, then that state.
2. Else start with the customer billing address. When the configuration says taxes follow the shipping address (not for payments) use the shipping address, if the document names one, and prefer its GSTIN.
3. With no customer GSTIN, use the chosen address's state number and name, when filled.
4. Else use the first two characters of the customer GSTIN, or when there is none (and no address state) of the company GSTIN, mapped to a state.

The result is "code-state"; an unresolved prefix gives no value.

#### GST-R-019 Place of supply for purchases and movements [India]
Purchases and subcontracting documents use the company GSTIN state, else the supplier GSTIN state. Stock entries and asset movements without a destination GSTIN use the destination address state; otherwise the destination GSTIN, else the source GSTIN. ([I-TXN-085](/kb/rules/i-txn-1/#i-txn-085), [I-CONST-SETUP-046](/kb/rules/i-const-setup-1/#i-const-setup-046))

- Only the first number that is filled is tried; if it resolves to no state, no place of supply is set. ([I-CONST-SETUP-046](/kb/rules/i-const-setup-1/#i-const-setup-046))

#### GST-R-020 Interstate test [India]
A supply is interstate if the party category is SEZ (for movements: the source category when inward, the destination category otherwise), even with no place of supply. Else it is interstate exactly when a place of supply exists and its first two characters differ from the source state code. ([I-TXN-089](/kb/rules/i-txn-1/#i-txn-089), [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090), [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097))

Source code: company GSTIN for sales and payments; for movements the source address state when the sender is Unregistered, else the source GSTIN, else destination GSTIN; for purchases 96 for Overseas, the supplier address state for Unregistered, else supplier GSTIN, else company GSTIN. ([I-TXN-090](/kb/rules/i-txn-1/#i-txn-090))

- If the number needed for the source code is missing altogether, there is no further fallback and the check fails with an error. ([I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097), [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090))

#### GST-R-021 Refreshing GST details [India]
The lookup that fills place of supply, category, reverse charge and tax template must run only for a company that is GST-registered. A missing party address falls back to the party master's category and GSTIN. Purchases take the supplier's reverse charge flag unless the request already states one. ([I-TXN-082](/kb/rules/i-txn-1/#i-txn-082), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083), [I-TXN-080](/kb/rules/i-txn-1/#i-txn-080), [I-TXN-081](/kb/rules/i-txn-1/#i-txn-081))

#### GST-R-022 Overseas and export definition [India]
A document is overseas when the category is SEZ, or when it is Overseas and (on sales and payments) the place is 96-Other Countries. An overseas sale without export-with-tax is an export without payment of tax. ([I-TXN-058](/kb/rules/i-txn-1/#i-txn-058), [I-CONST-SETUP-039](/kb/rules/i-const-setup-1/#i-const-setup-039))

#### GST-R-023 Ship-to rollout date [India]
The distinct ship-to GSTIN requirement for e-invoice and e-way bill must be switchable by date. The source enables it at once in sandbox and from 2099-12-31 in production, which means not yet in production. The date is compared with today's date in India, not the document date. Design decision: make this date a dated configuration value. ([I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040))

### Tax determination

#### GST-R-024 Choosing the tax template [India]
Given the looked-up details: ([I-TXN-086](/kb/rules/i-txn-1/#i-txn-086), [I-TXN-087](/kb/rules/i-txn-1/#i-txn-087), [I-TXN-088](/kb/rules/i-txn-1/#i-txn-088))

1. Return no template and no taxes when: the document is excluded for a reason other than Opening Entry or Same GSTIN; company and party GSTIN are equal and the document type does not allow it (asset movements and non-return transfers or issues do); a sale without export-with-tax to SEZ or to 96-Other Countries; a non-sales document from a composition party; a non-sales document with no party GSTIN and no reverse charge.
2. Else, if a tax category is set and a company template exists for it, use it.
3. Else use the enabled default category with the matching interstate and reverse charge flags and the company's enabled template for it (needs a place of supply and company GSTIN). Otherwise leave taxes unchanged.

- Sales documents, subcontracting orders and receipts, stock entries and asset movements take sales tax templates, other documents purchase templates; a payment entry gets no template. ([I-TXN-087](/kb/rules/i-txn-1/#i-txn-087), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083))

Design decision: a disabled template must never be picked, because the explicit-category path does not filter disabled templates. ([I-TXN-087](/kb/rules/i-txn-1/#i-txn-087))

#### GST-R-025 Treatment of each line [India]
Set one treatment per line, first match wins: excluded document gives Out of Scope; overseas sale gives Zero-Rated; import purchase gives Taxable even without GST rows; with no GST rows, keep Exempted or Non-GST from the template or line and otherwise set Nil-Rated; with GST rows use the template treatment, else Taxable, or Nil-Rated when the first ordinary GST row (not Actual, not per quantity) has rate exactly 0. ([I-TXN-099](/kb/rules/i-txn-1/#i-txn-099), [I-TXN-100](/kb/rules/i-txn-1/#i-txn-100), [I-TXN-101](/kb/rules/i-txn-1/#i-txn-101), [I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041))

- An import purchase is a material request, supplier quotation, purchase order, purchase receipt or purchase invoice that has goods and an Overseas or SEZ supplier, or has no goods and an Overseas supplier. It has goods when any line has a classification code not starting with 99 and a quantity other than zero (negative counts). ([I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041))

After calculation, refuse GST on a line that is not Taxable or Zero-Rated, and refuse missing GST on a Taxable line, or a Zero-Rated line with export-with-tax, of a non-import. Lines with zero value, and zero-rated lines without export-with-tax, are excluded from this test. Cess alone does not count as GST. ([I-TXN-110](/kb/rules/i-txn-1/#i-txn-110))

#### GST-R-026 Account checks on tax rows [India]
For rows with a GST component and a non-zero amount: ([I-TXN-068](/kb/rules/i-txn-1/#i-txn-068), [I-TXN-069](/kb/rules/i-txn-1/#i-txn-069), [I-TXN-070](/kb/rules/i-txn-1/#i-txn-070), [I-TXN-071](/kb/rules/i-txn-1/#i-txn-071), [I-TXN-072](/kb/rules/i-txn-1/#i-txn-072), [I-TXN-073](/kb/rules/i-txn-1/#i-txn-073), [I-TXN-074](/kb/rules/i-txn-1/#i-txn-074), [I-TXN-075](/kb/rules/i-txn-1/#i-txn-075))

| Refusal | Rule |
|---|---|
| account not allowed for the direction (sales or purchase) | ([I-TXN-069](/kb/rules/i-txn-1/#i-txn-069)) |
| GST charged when company and party GSTIN are equal | ([I-TXN-070](/kb/rules/i-txn-1/#i-txn-070)) |
| GST on an excluded document | ([I-TXN-071](/kb/rules/i-txn-1/#i-txn-071)) |
| reverse charge account without reverse charge on the document (not on payments) | ([I-TXN-072](/kb/rules/i-txn-1/#i-txn-072)) |
| GST on an export without payment of tax | ([I-TXN-073](/kb/rules/i-txn-1/#i-txn-073)) |
| input GST from a composition supplier, or from a supplier without GSTIN and no reverse charge | ([I-TXN-074](/kb/rules/i-txn-1/#i-txn-074)) |
| central or state tax on an interstate supply, integrated tax on a local one, local supply with only one of central and state | ([I-TXN-075](/kb/rules/i-txn-1/#i-txn-075)) |

- SEZ company addresses skip the geography checks. ([I-TXN-075](/kb/rules/i-txn-1/#i-txn-075))
- The central and state pairing test looks only at the heads of the first configured account group (Output on sales, Input on purchases), so a local document whose GST rows use only other heads (reverse charge or cess only) is refused. ([I-TXN-075](/kb/rules/i-txn-1/#i-txn-075))
- A row may be based on the previous row total only with one shared reference row; "on previous row amount" is refused. ([I-TXN-076](/kb/rules/i-txn-1/#i-txn-076))
- Per-quantity cess must use per quantity or a fixed amount; no other component may use per quantity. ([I-TXN-077](/kb/rules/i-txn-1/#i-txn-077))
- A missing GST account in an item tax template is a warning only. ([I-TXN-078](/kb/rules/i-txn-1/#i-txn-078))
- The same item code (or name) must carry the same template on every row when a tax row is frozen against recalculation. ([I-TXN-052](/kb/rules/i-txn-1/#i-txn-052))

#### GST-R-027 Taxable value of each line [India]
Start from the line net amount. If there are charges before tax, spread them over the lines and put the whole remainder on the last line. ([I-TXN-096](/kb/rules/i-txn-1/#i-txn-096), [I-TXN-097](/kb/rules/i-txn-1/#i-txn-097))

- Charges are: the base total of the row referenced by the first GST row that is based on a previous row total (only GST rows with a nonzero amount count, unless all are zero; if none qualifies, charges are zero), minus the net total (withholding is not subtracted here); with no GST rows, use the last tax row's base total, less the net total and signed withholding. ([I-TXN-096](/kb/rules/i-txn-1/#i-txn-096))
- Weight: line net amount over net total; if net total is zero, quantity over total quantity; else equal. Round each share to the taxable value precision; add the leftover to the last line. ([I-TXN-097](/kb/rules/i-txn-1/#i-txn-097))
- Refusal: a fixed-amount (Actual) GST row whose line has an amount and no rate. ([I-TXN-098](/kb/rules/i-txn-1/#i-txn-098))
- Stock and subcontracting lines: quantity times rate rounded to the line precision, plus for stock entries the separately rounded additional value. The source recomputes this only when the quantity or item changes, so a later change of rate or additional value alone leaves the old taxable value. ([I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490))

#### GST-R-028 Component amounts per line [India]
Each line stores rate and amount for central, state, integrated, cess and per-quantity cess, reset to zero before every calculation. Reverse charge and refund rows are not allocated. ([I-TXN-102](/kb/rules/i-txn-1/#i-txn-102))

- Raw amount: per-quantity cess is rate times quantity; every other component is rate times taxable value divided by 100. ([I-TXN-104](/kb/rules/i-txn-1/#i-txn-104))
- Precision of each amount field, falling back to the system float precision. ([I-TXN-103](/kb/rules/i-txn-1/#i-txn-103))
- Allocate by running total: add the raw amount to a running sum, round it, give the line the rounded change since the previous rounded total, and remember the new rounded total. ([I-TXN-105](/kb/rules/i-txn-1/#i-txn-105))
- Then add to the last line that received tax, for each component, the difference between the posted tax row total and the sum allocated over all lines. ([I-TXN-106](/kb/rules/i-txn-1/#i-txn-106), [I-TXN-107](/kb/rules/i-txn-1/#i-txn-107))
- Refusal: any line component whose stored amount differs from rate times base by more than 1 currency unit (equality passes). ([I-TXN-109](/kb/rules/i-txn-1/#i-txn-109))
- Submitted orders and quotations repeat this when their lines are changed. ([I-TXN-117](/kb/rules/i-txn-1/#i-txn-117), [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118))

#### GST-R-029 Stored data used later [India]
The line's taxable value, treatment, rates and amounts and the header's GSTINs, category, place of supply and flags are the source for returns, portal payloads and print. Bulk reconstruction uses the same diffusion method as live calculation. ([I-TXN-108](/kb/rules/i-txn-1/#i-txn-108), [I-TXN-123](/kb/rules/i-txn-2/#i-txn-123), [I-TXN-124](/kb/rules/i-txn-2/#i-txn-124))

- A print breakup groups by HSN and first non-zero rate (or by item when HSN grouping is off; the source also groups stock entry lines by item), adding each line's amount rounded first and keeping the first line's rate. ([I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099), [I-CONST-SETUP-100](/kb/rules/i-const-setup-1/#i-const-setup-100), [I-CONST-SETUP-101](/kb/rules/i-const-setup-1/#i-const-setup-101), [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102))
- On sales orders, delivery notes and sales invoices with an operator GSTIN and company GSTIN, the e-commerce supply type is the section 9(5) payment category under reverse charge, and section 52 collection otherwise. ([I-TXN-125](/kb/rules/i-txn-2/#i-txn-125))

#### GST-R-030 Whole-rupee tax rounding [India]
When the setting is on, tax amounts of GST accounts are rounded to whole units for Indian companies in documents whose conversion rate is one or unset. ([I-TXN-111](/kb/rules/i-txn-1/#i-txn-111), [I-CONST-SETUP-487](/kb/rules/i-const-setup-5/#i-const-setup-487))

#### GST-R-031 Sales refund rows (exports with tax) [India]
On sales without reverse charge, rows of the refund component must be zero or negative on ordinary sales and zero or positive on returns, and the sum of all GST rows including refunds must round to zero whenever any refund row exists. ([I-TXN-094](/kb/rules/i-txn-1/#i-txn-094), [I-TXN-095](/kb/rules/i-txn-1/#i-txn-095))

### Reverse charge

#### GST-R-032 Automatic reverse charge for unregistered suppliers [India]
With the switch on (default off), a purchase from an Unregistered supplier that is in scope and has a place of supply must switch reverse charge on and install the reverse charge template, unless the grand total is non-zero and at or below the threshold (default 5,000). ([I-TXN-045](/kb/rules/i-txn-1/#i-txn-045))

- A missing or zero total counts as above the threshold. Design decision: evaluate the threshold after totals are computed, because the source reads the total left from the previous save. ([I-TXN-045](/kb/rules/i-txn-1/#i-txn-045))
- Installing the template: set the flag even without a template; replace the tax table only when there is a default template, the same template does not already cover all applicable accounts and none of the existing recognised accounts is inapplicable to the supply. The replacement discards every existing row, including non-GST charges. ([I-TXN-046](/kb/rules/i-txn-1/#i-txn-046), [I-TXN-047](/kb/rules/i-txn-1/#i-txn-047))
- Refusals: missing company; missing Input or Purchase Reverse Charge accounts when a default template exists. ([I-TXN-046](/kb/rules/i-txn-1/#i-txn-046), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048))

#### GST-R-033 Reverse charge entries must balance [India]
Each reverse charge component row must be a deduction with a positive amount (negative on returns) or an addition with the reversed sign; each ordinary component row must be a positive addition (negative on returns). The signed sum, rounded once to the tax amount precision, must be zero. ([I-TXN-091](/kb/rules/i-txn-1/#i-txn-091), [I-TXN-092](/kb/rules/i-txn-1/#i-txn-092), [I-TXN-093](/kb/rules/i-txn-1/#i-txn-093))

Refusals: wrong add or deduct or sign (name the row, account and expected sign); non-zero sum. ([I-TXN-091](/kb/rules/i-txn-1/#i-txn-091), [I-TXN-092](/kb/rules/i-txn-1/#i-txn-092), [I-TXN-093](/kb/rules/i-txn-1/#i-txn-093))

#### GST-R-034 Reverse charge and imports [India]
Reverse charge is refused on imports of goods; it remains allowed on imported services. A form must lock the reverse charge flag for goods imports and clear it on drafts, and lock it on excluded documents other than opening entries. ([I-TXN-135](/kb/rules/i-txn-2/#i-txn-135), [I-CONST-SETUP-481](/kb/rules/i-const-setup-5/#i-const-setup-481))

#### GST-R-035 Self-invoice [India]
A purchase invoice is a self-invoice when in scope, under reverse charge, without supplier GSTIN and with invoice services enabled. A self-invoice to which e-invoicing applies must meet the GST numbering rule and may be registered as an e-invoice (GST-R-066). A purchase with reverse charge and no supplier registration that is not applicable only warns. ([I-TXN-128](/kb/rules/i-txn-2/#i-txn-128), [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182), [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499), [I-TXN-193](/kb/rules/i-txn-2/#i-txn-193))

#### GST-R-036 E-commerce operator [India]
A transaction may name an operator GSTIN, validated as a collector GSTIN. ([I-TXN-067](/kb/rules/i-txn-1/#i-txn-067), [I-CONST-SETUP-029](/kb/rules/i-const-setup-1/#i-const-setup-029))

### Purchases, credit, imports and advances

#### GST-R-037 Order of purchase validation [India]
After shared validation: import codes, ineligibility reason, credit class, customs and distributor flags and notices, reverse charge refused on imports of goods (imports of services are not refused), supplier bill number, comparison with the matched inward record, claim period, reconciliation status, pending bill-of-entry quantity, e-invoice status, self-invoice numbering, and last a warning only for reverse charge without a supplier registration. ([I-TXN-128](/kb/rules/i-txn-2/#i-txn-128), [I-TXN-135](/kb/rules/i-txn-2/#i-txn-135))

#### GST-R-038 Credit class [India]
Excluded documents get none. Otherwise the first that applies: Import Of Goods, Import Of Service, ITC on Reverse Charge, Input Service Distributor, All Other ITC. Goods are lines with a code not starting with 99 and a non-zero quantity; goods win in mixed imports. ([I-TXN-130](/kb/rules/i-txn-2/#i-txn-130), [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099), [I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041))

#### GST-R-039 Supplier bill number [India]
When required by setting (default on), a purchase from a registered supplier needs the supplier's bill number; only an unsubmitted draft saved with mandatory checks suppressed may omit it. Under the same setting, with a company GSTIN, the form also requires the supplier delivery note on a subcontracting receipt, whatever the supplier's category. ([I-TXN-136](/kb/rules/i-txn-2/#i-txn-136), [I-CONST-SETUP-137](/kb/rules/i-const-setup-2/#i-const-setup-137))

#### GST-R-040 Claim period [India]
Every in-scope purchase carries a claim period as MMYYYY or Deferred, defaulting to the posting month. Refuse an invalid value. Warn, without blocking, when the period already has a filed GSTR-3B. Excluded documents have none. ([I-TXN-138](/kb/rules/i-txn-2/#i-txn-138), [I-TXN-139](/kb/rules/i-txn-2/#i-txn-139))

- A choice list offers Deferred and then months from the earlier of the posting fiscal year start (1 April) and three months before posting, to the earlier of the current month end and the November after that fiscal year, marking filed months. ([I-CONST-SETUP-485](/kb/rules/i-const-setup-5/#i-const-setup-485))
- Changing a draft's posting date moves the period unless it is Deferred. ([I-CONST-SETUP-479](/kb/rules/i-const-setup-4/#i-const-setup-479))

#### GST-R-041 Reconciliation state [India]
An in-scope purchase from a supplier with a GSTIN, not composition, unregistered or overseas, starts as Unreconciled; others are Not Applicable. When a matched inward record is present, compare company, GSTINs, bill number and date, reverse charge, place, taxable value and components exactly, and show differences without blocking. Cancelling a purchase releases its inward link. ([I-TXN-140](/kb/rules/i-txn-2/#i-txn-140), [I-TXN-137](/kb/rules/i-txn-2/#i-txn-137), [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141))

#### GST-R-042 Distributor purchases [India]
A purchase billed to an Input Service Distributor address (in scope, not reverse charge) is flagged for distribution; a new invoice from a distributor supplier is directed to a distributor recipient invoice. Both are notices only. Distribution itself belongs to gst-returns. ([I-TXN-133](/kb/rules/i-txn-2/#i-txn-133), [I-TXN-134](/kb/rules/i-txn-2/#i-txn-134))



#### GST-R-043 Ineligible input credit [India]
For an in-scope purchase invoice, receipt or bill of entry the system must decide the restriction reason: an item marked ineligible gives "section 17(5)"; if the first two place of supply characters differ from the company's state (other than 96 or 97) the place restriction replaces it and restricts every row. A bill of entry never applies the place restriction. The reason is stored on invoices and shown as a warning. ([I-TXN-142](/kb/rules/i-txn-2/#i-txn-142), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145))

- Restricted amount of a row = sum of the absolute central, state, integrated, cess and per-quantity cess amounts, excluding reverse charge and refund components. It is summed by tax account. ([I-TXN-146](/kb/rules/i-txn-2/#i-txn-146))
- Opening entries, non-Indian and unregistered cases are not adjusted. ([I-TXN-144](/kb/rules/i-txn-2/#i-txn-144))

#### GST-R-044 Capitalising restricted tax [India]
Valuation ([I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144), [I-TXN-147](/kb/rules/i-txn-2/#i-txn-147), [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292), [I-TXN-293](/kb/rules/i-txn-3/#i-txn-293), [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294))

- Purchase invoice and receipt: for a marked stock row (perpetual inventory) or fixed asset row, add restricted tax divided by stock quantity to the unit valuation rate (negative on returns, not rounded). Other rows stay expenses. Design decision: refuse a zero stock quantity with a message, because the source divides by it. ([I-TXN-147](/kb/rules/i-txn-2/#i-txn-147))
- Assets matching the item and source document take the new unit rate as their purchase amount; in practice this happens from a purchase receipt, or from a stock-updating invoice without perpetual inventory. ([I-TXN-152](/kb/rules/i-txn-2/#i-txn-152))
- A bill of entry row's valuation rate is the full restricted amount (negated on returns), not a per-unit addition. ([I-TXN-156](/kb/rules/i-txn-2/#i-txn-156))
- Landed cost of a bill of entry adds each matching valuation amount to the target row and, when the total is not zero, appends one duty charge row on the GST expense account; every matching target row takes the full amount, even when a bill of entry row is split across receipts. ([I-TXN-158](/kb/rules/i-txn-2/#i-txn-158))

#### GST-R-045 General ledger entries for restricted credit [India]
The company must have a default GST expense account, which acts as a bridge: refuse posting without it when any row is restricted. ([I-TXN-148](/kb/rules/i-txn-2/#i-txn-148))

| Document | Entries |
|---|---|
| Purchase invoice, bill of entry | debit GST expense for the whole restricted amount; credit each input tax account for its share; reversed on returns ([I-TXN-149](/kb/rules/i-txn-2/#i-txn-149)) |
| Also, for invoice rows that update stock or are expense rows | credit GST expense; debit the capitalisation or expense account, except stock or fixed asset rows of a stock-updating invoice under perpetual inventory ([I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-153](/kb/rules/i-txn-2/#i-txn-153)) |
| Bill of entry expense rows | credit GST expense, debit expense account; stock rows (under perpetual inventory) and asset rows stay in GST expense until landed cost ([I-TXN-157](/kb/rules/i-txn-2/#i-txn-157)) |
| Purchase receipt, stock or asset rows | credit GST expense, debit the asset or stock account (against account: the received-not-billed account); then reverse the stock adjustment for stock rows. Input accounts are not touched ([I-TXN-154](/kb/rules/i-txn-2/#i-txn-154), [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155)) |

The destination account is the asset category's fixed asset or capital work in progress account (company fallback), the warehouse's stock account for stock, else the line's expense account. Refuse when no asset account exists. ([I-TXN-151](/kb/rules/i-txn-2/#i-txn-151), [I-TXN-295](/kb/rules/i-txn-3/#i-txn-295))

- Refusal: on a purchase receipt, an empty received-but-not-billed company default (asset or stock) stops posting. ([I-TXN-154](/kb/rules/i-txn-2/#i-txn-154))

#### GST-R-046 Import of goods: bill of entry [India]
A purchase classed Import Of Goods with no GST row on it is flagged for a bill of entry, records the signed quantity still to be covered, and offers creation while pending quantity is positive and the invoice is posted. ([I-TXN-131](/kb/rules/i-txn-2/#i-txn-131), [I-TXN-132](/kb/rules/i-txn-2/#i-txn-132), [I-CONST-SETUP-482](/kb/rules/i-const-setup-5/#i-const-setup-482))

#### GST-R-047 Tax on advances [India]
A customer advance with taxes forces export-with-tax on and is validated like a sale. An advance with GST from any other party type is refused. ([I-TXN-161](/kb/rules/i-txn-2/#i-txn-161))

- Posting a customer advance, or cancelling any payment, with a non-zero GST row is subject to the filed-period restriction (GST-R-053). ([I-TXN-162](/kb/rules/i-txn-2/#i-txn-162))
- When the party on a customer payment changes, its customer address is set to the customer's default address. ([I-TXN-163](/kb/rules/i-txn-2/#i-txn-163))

#### GST-R-048 Reversing advance tax against invoices [India]
When an advance with GST is allocated to a sales invoice or journal entry (at posting, or at later reconciliation), the system must post a reversal per tax head: credit the party account against the invoice and debit each tax account for its share. ([I-TXN-164](/kb/rules/i-txn-2/#i-txn-164), [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171))

- Head total = sum of matching base tax amounts. Net base = base paid amount minus included taxes. Share = head total times converted allocation divided by net base, rounded to base tax precision (zero if the base is zero). Converted allocation is at the source rate for receipts, the target rate for payments, rounded to paid amount precision. ([I-TXN-165](/kb/rules/i-txn-2/#i-txn-165), [I-TXN-166](/kb/rules/i-txn-2/#i-txn-166))
- On the last reference with nothing unallocated, the last share is head total minus the other shares. ([I-TXN-167](/kb/rules/i-txn-2/#i-txn-167))
- The reversal is dated the later of the payment and voucher dates. ([I-TXN-168](/kb/rules/i-txn-2/#i-txn-168))
- Refusals: allocation plus GST exceeds the invoice outstanding by more than 1 (in party currency); a reversal batch of exactly one ledger row; missing read access on the reference. ([I-TXN-164](/kb/rules/i-txn-2/#i-txn-164), [I-TXN-170](/kb/rules/i-txn-2/#i-txn-170))
- Cancelling the invoice or unreconciling reverses exactly the entries made for that reference (mirrored entries, not deletion). ([I-TXN-179](/kb/rules/i-txn-2/#i-txn-179), [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180))

#### GST-R-049 Showing advances on invoices [India]
The available advance list must show amounts gross of unreversed tax, distributing each payment's pending tax proportionally over its rows with cumulative rounding; reconciliation converts gross back to net using the payment's taxable to gross ratio; the invoice's total advance is gross and the outstanding and payment schedule subtract the tax share. Refuse a gross allocation above the invoice total. ([I-TXN-174](/kb/rules/i-txn-2/#i-txn-174), [I-TXN-175](/kb/rules/i-txn-2/#i-txn-175), [I-TXN-176](/kb/rules/i-txn-2/#i-txn-176), [I-TXN-177](/kb/rules/i-txn-2/#i-txn-177), [I-TXN-178](/kb/rules/i-txn-2/#i-txn-178), [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297), [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298))

#### GST-R-050 Stock and asset movement GST [India]
Stock transfers to job workers and between registrations, and asset movements, must carry bill-from and bill-to parties, their GSTINs and categories, place of supply, a tax template and per-line rate, amount and grand total. Rules for them follow the transaction rules above with these differences. ([I-TXN-199](/kb/rules/i-txn-2/#i-txn-199), [I-TXN-200](/kb/rules/i-txn-2/#i-txn-200), [I-TXN-201](/kb/rules/i-txn-2/#i-txn-201), [I-TXN-202](/kb/rules/i-txn-2/#i-txn-202), [I-TXN-228](/kb/rules/i-txn-2/#i-txn-228), [I-TXN-229](/kb/rules/i-txn-2/#i-txn-229), [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230), [I-TXN-231](/kb/rules/i-txn-2/#i-txn-231))

- Skipped: a non-return material transfer or issue without a bill-from address, any returning stock entry without a bill-to address, and an asset movement with no taxes and neither billing link. Totals are still computed. ([I-TXN-199](/kb/rules/i-txn-2/#i-txn-199), [I-TXN-200](/kb/rules/i-txn-2/#i-txn-200))
- Refusals (only when validation is not skipped and e-way bill handling applies): missing company address, company GSTIN, place of supply or category; a GST account not allowed for sales; GST between equal GSTINs (allowed on asset movements and non-return transfers or issues); wrong local or interstate heads; a charge account that is not a GST account. ([I-TXN-200](/kb/rules/i-txn-2/#i-txn-200), [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205), [I-TXN-206](/kb/rules/i-txn-2/#i-txn-206), [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207), [I-TXN-232](/kb/rules/i-txn-2/#i-txn-232))
- When e-way bill handling does not apply, saving clears the template and tax rows; otherwise an Actual charge row is refused. ([I-TXN-201](/kb/rules/i-txn-2/#i-txn-201))
- Line taxable value is the amount plus the additional value, each rounded; an Actual row keeps its typed amount; the grand total is the taxable values plus taxes. ([I-TXN-229](/kb/rules/i-txn-2/#i-txn-229), [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230), [I-TXN-231](/kb/rules/i-txn-2/#i-txn-231))



### Posted documents, amendments and filed periods

#### GST-R-051 Mapping and amendment of documents [India]
An amended document starts with e-way bill, e-invoice numbers and statuses cleared. Mapping from a delivery note or purchase receipt copies every transport field, including empty values. Mapping across sales and purchase directions re-derives the party-dependent fields and place of supply from the target's own party address. A mapped target excluded for a reason other than Opening Entry drops GST rows. Mapping a purchase order to a subcontracting order replaces taxes with the output tax template and fills missing item templates. Mapping to a stock entry clears taxes unless the source is a subcontracting order, fills item templates and orients the movement addresses. ([I-TXN-113](/kb/rules/i-txn-1/#i-txn-113), [I-TXN-114](/kb/rules/i-txn-1/#i-txn-114), [I-TXN-115](/kb/rules/i-txn-1/#i-txn-115), [I-TXN-116](/kb/rules/i-txn-1/#i-txn-116), [I-TXN-211](/kb/rules/i-txn-2/#i-txn-211), [I-TXN-212](/kb/rules/i-txn-2/#i-txn-212), [I-TXN-213](/kb/rules/i-txn-2/#i-txn-213), [I-TXN-214](/kb/rules/i-txn-2/#i-txn-214), [I-TXN-215](/kb/rules/i-txn-2/#i-txn-215), [I-TXN-216](/kb/rules/i-txn-2/#i-txn-216))

#### GST-R-052 Changes after posting [India]
On a posted transaction the system must: resynchronise GSTIN and category from a changed party address; refuse a change of exclusion status; refuse a change of the customer or supplier address or of the place of supply while an e-way bill or IRN exists; repeat the place, overseas, status, category and account checks (also the filed-period check on sales invoices and the OIDAR check on sales) without choosing a new template. ([I-TXN-120](/kb/rules/i-txn-1/#i-txn-120), [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122))

- Transport fields (transporter, transporter ID, document number and date, vehicle, distance, mode, vehicle type) may be edited after posting only while no e-way bill exists. With a bill, refuse the plain edit and direct the user to the portal update actions. ([I-TXN-119](/kb/rules/i-txn-1/#i-txn-119))
- A changed address or place without an IRN reassesses e-invoice status (not when Cancelled or Manually Cancelled); if the result would be Pending, an earlier Failed or Auto-Retry is kept. ([I-TXN-263](/kb/rules/i-txn-3/#i-txn-263))
- Changing the grouping of printed items with a live bill or IRN warns only. ([I-TXN-189](/kb/rules/i-txn-2/#i-txn-189))

#### GST-R-053 Filed-period lock [India]
When the lock is on (default off) an action on a sales document dated on or before the date up to which GSTR-1 is filed for its company GSTIN must be refused unless the user is Administrator or holds the exempt role. The guard runs on posting and cancelling sales invoices, post-posting changes of shipping bill data, party address or place, and posting a customer payment, or cancelling any payment, with non-zero GST. Every passing action marks the period's GSTR-1 data as stale, and with the lock on and an exempted user it leaves a comment on the return log. ([I-TXN-112](/kb/rules/i-txn-1/#i-txn-112), [I-TXN-162](/kb/rules/i-txn-2/#i-txn-162), [I-TXN-188](/kb/rules/i-txn-2/#i-txn-188), [I-TXN-265](/kb/rules/i-txn-3/#i-txn-265))

- With no filed-up-to date, nothing is refused. Design decision: then write no comment, because the source compares against today. ([I-TXN-112](/kb/rules/i-txn-1/#i-txn-112))

#### GST-R-054 Cancellation order [India]
Cancelling a sales invoice must first deal with the live IRN and e-way bill, then apply the filed-period lock, then reverse each linked payment's GST reversal. Purchase cancellation releases the inward record link and reverses the regional ledger rows already stored, under the same accounting period, freeze and period closing refusals as any cancellation. ([I-TXN-190](/kb/rules/i-txn-2/#i-txn-190), [I-TXN-195](/kb/rules/i-txn-2/#i-txn-195), [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141), [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270))

- Refusal: with the final-e-invoice restriction on (default off), a document whose IRN is no longer within the cancellation window (acknowledgement missing or more than a day old) cannot be cancelled; use a return. ([I-TXN-195](/kb/rules/i-txn-2/#i-txn-195))

