---
title: "GST on transactions (part 3)"
description: "Worked calculations, settings, India notes, defects not to copy, open questions and traceability for GST transactions."
sidebar:
  order: 82
---

## Scope of this part

This is part 3 of [GST on transactions](/domain-specs/gst-transactions/): worked calculations, settings, architecture-neutral requirements, India notes, competitor observations, defects not to copy, open questions and traceability. Requirements are in part 1 and [part 2](/domain-specs/gst-transactions-2/).

## 5. Calculations in full

All amounts are in company currency unless stated. "Round" means round to 2 decimals with the configured method unless stated.

### 5.1 Rounding method and sign [India]
Two rounding paths exist, and they differ for negative halves. ([I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289))

| Input | Ordinary calculation (signed value) | Portal payload (magnitude, then sign) |
|---|---|---|
| 2.675 | 2.68 | 2.68 |
| -2.675 | -2.67 (half goes toward positive infinity) | -2.68 |

This is the default legacy banker method: scale by 100, round to 8 decimals, then round to an integer, with exact halves upward when precision is above 0 and to even when precision is 0. ([I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289))

### 5.2 Distributing document charges over taxable value [India]
Three lines of 100.00 each, taxable charges 100.00, weighted by line net amount. ([I-TXN-097](/kb/rules/i-txn-1/#i-txn-097))

| Step | Line 1 | Line 2 | Line 3 |
|---|---|---|---|
| Share = 100 x 100 / 300, rounded | 33.33 | 33.33 | 33.33 |
| Remainder 100.00 - 99.99 added to the last line, not rounded again | | | +0.01 |
| Taxable value | 133.33 | 133.33 | 133.34 |

Weights are line net amounts; if their total is zero, quantities; if that is zero, equal shares. ([I-TXN-097](/kb/rules/i-txn-1/#i-txn-097))

### 5.3 Component amounts per line [India]
Three lines with taxable value 10.05, CGST 9 percent. The raw amount of each is 0.9045. Each line gets round(cumulative raw) minus what was already allocated. ([I-TXN-104](/kb/rules/i-txn-1/#i-txn-104), [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105))

| Line | Cumulative raw | Cumulative rounded | Allocated |
|---|---|---|---|
| 1 | 0.9045 | 0.90 | 0.90 |
| 2 | 1.8090 | 1.81 | 0.91 |
| 3 | 2.7135 | 2.71 | 0.90 |

If the tax row on the document says 2.72, the difference 0.01 is added to the last line that received any tax, giving 0.91 on line 3. A difference of more than 1 between a line's stored and computed amount blocks the save; exactly 1 passes. ([I-TXN-107](/kb/rules/i-txn-1/#i-txn-107), [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109))

### 5.4 Ineligible credit on a stock purchase [India]
Purchase invoice that updates stock under perpetual inventory: 2 units, taxable 10,000.00, CGST 900.00, SGST 900.00, item marked ineligible. ([I-TXN-142](/kb/rules/i-txn-2/#i-txn-142), [I-TXN-146](/kb/rules/i-txn-2/#i-txn-146))

1. Restricted tax = 900 + 900 = 1,800.00. ([I-TXN-146](/kb/rules/i-txn-2/#i-txn-146))
2. Valuation rate increases by 1,800 / 2 = 900.00 per stock unit, unrounded. ([I-TXN-147](/kb/rules/i-txn-2/#i-txn-147))
3. Ledger entries: ([I-TXN-149](/kb/rules/i-txn-2/#i-txn-149), [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-153](/kb/rules/i-txn-2/#i-txn-153))

| Entry | Debit | Credit |
|---|---|---|
| GST expense account | 1,800.00 | |
| CGST input | | 900.00 |
| SGST input | | 900.00 |
| GST expense account (transfer out) | | 1,800.00 |

No debit to a destination account is added here, because the stock posting carries the increased valuation. ([I-TXN-153](/kb/rules/i-txn-2/#i-txn-153))

For a non-stock expense line of 5,000.00 with IGST 900.00 marked ineligible: debit GST expense 900.00, credit IGST input 900.00, credit GST expense 900.00, debit the line's expense account 900.00. ([I-TXN-149](/kb/rules/i-txn-2/#i-txn-149), [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-153](/kb/rules/i-txn-2/#i-txn-153))

### 5.5 Reversing tax on an advance [India]
A customer pays 11,800.00 that includes CGST 900.00 and SGST 900.00. Net paid base = 11,800 - 1,800 = 10,000.00. ([I-TXN-166](/kb/rules/i-txn-2/#i-txn-166))

| Allocation to an invoice | CGST reversed | SGST reversed |
|---|---|---|
| 5,000.00 of the net base | round(900 x 5,000 / 10,000) = 450.00 | 450.00 |

The reversal credits the reference account for the party against the invoice with the total and debits each tax head against the payment. ([I-TXN-171](/kb/rules/i-txn-2/#i-txn-171))

Last share: tax 100.00 on a net base of 300.00, three references of 100.00 each and nothing unallocated. The first two get round(33.333...) = 33.33; the last gets 100.00 - 66.66 = 33.34. ([I-TXN-165](/kb/rules/i-txn-2/#i-txn-165), [I-TXN-167](/kb/rules/i-txn-2/#i-txn-167))

### 5.6 Portal payload: carried remainder and reconciliation [India]
Line component amounts 0.9045, 0.9090 and 0.9035, each rounded after adding the previous remainder. ([I-TXN-250](/kb/rules/i-txn-3/#i-txn-250), [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226))

| Line | Amount + previous remainder | Sent | Remainder carried |
|---|---|---|---|
| 1 | 0.9045 | 0.90 | 0.0045 |
| 2 | 0.9135 | 0.91 | 0.0035 |
| 3 | 0.9070 | 0.91 | -0.0030 |

Residual handling, with line total 1,000.00, included tax 180.00, rounding adjustment 0 and discount 0: ([I-TXN-241](/kb/rules/i-txn-2/#i-txn-241), [I-EINV-EWB-223](/kb/rules/i-einv-ewb-2/#i-einv-ewb-223))

| Grand total | Residual | Result |
|---|---|---|
| 1,180.00 | 0 | discount + 0 |
| 1,179.95 | -0.05 | rounding adjustment -0.05 |
| 1,179.90 | -0.10 | discount 0.10 |
| 1,230.00 | 50.00 | other charges 50.00 |

The residual is compared before any rounding, so implement it in exact decimals. ([I-TXN-241](/kb/rules/i-txn-2/#i-txn-241))

Unit price: taxable 100.00, quantity 3 gives 33.333. With quantity 0 the price is the taxable amount. ([I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236))

### 5.7 Threshold and time windows [India]
General threshold 50,000; state A row "applicable, 100,000"; state B row "not applicable". ([I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337), [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339), [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340))

| Supply | Value | Status |
|---|---|---|
| Interstate | 50,000.00 | Pending (equality counts) |
| Within state A | 99,999.99 | Not Applicable |
| Within state A | 100,000.00 | Pending |
| Within state B | any | Not Applicable |

| Window | Example |
|---|---|
| IRN cancel | Acknowledged 10 Dec 14:00: allowed up to and including 11 Dec 14:00 ([I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209)) |
| Bill extension | Expiry 12 Dec 23:59: allowed 12 Dec 15:59 to 13 Dec 07:59 inclusive ([I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449)) |
| Reporting limit 30 days | Invoice dated 1 Nov: last day 1 Dec ([I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178)) |
| Returns session | Portal offers 600 minutes: stored 360 ([I-EINV-EWB-053](/kb/rules/i-einv-ewb-1/#i-einv-ewb-053)) |

## 6. Settings

Settings are on one GST settings record unless stated. Returns and reconciliation settings belong to the gst-returns page.

| Setting | Values | Default | Effect |
|---|---|---|---|
| Enable API | on, off | off | Gates all portal access ([I-EINV-EWB-353](/kb/rules/i-einv-ewb-3/#i-einv-ewb-353), [I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001)) |
| API secret (settings or site) | secret | empty | Required with Enable API ([I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001), [I-EINV-EWB-105](/kb/rules/i-einv-ewb-1/#i-einv-ewb-105)) |
| Sandbox mode | on, off | off | GST-R-065 ([I-EINV-EWB-357](/kb/rules/i-einv-ewb-3/#i-einv-ewb-357)) |
| Use fallback for NIC | on, off | on | Enriched instead of standard connection ([I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024)) |
| Credentials table | rows | none | Login per GSTIN and service ([I-EINV-EWB-352](/kb/rules/i-einv-ewb-3/#i-einv-ewb-352), [I-EINV-EWB-343](/kb/rules/i-einv-ewb-3/#i-einv-ewb-343)) |
| NIC public key, GSTN certificate | text | downloaded | Encryption ([I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360), [I-EINV-EWB-361](/kb/rules/i-einv-ewb-3/#i-einv-ewb-361), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462)) |
| Enable e-invoice | on, off | off | GST-R-066 ([I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355)) |
| E-invoice applicable from | date, 2021-01-01 or later | empty | Start date ([I-EINV-EWB-354](/kb/rules/i-einv-ewb-3/#i-einv-ewb-354), [I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101)) |
| Only for selected companies, company table | on, off; rows | off | Per-company start date ([I-EINV-EWB-357](/kb/rules/i-einv-ewb-3/#i-einv-ewb-357), [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102)) |
| Purchase e-invoice from | date | later of 2026-12-15 and start date | Self-invoices ([I-EINV-EWB-094](/kb/rules/i-einv-ewb-1/#i-einv-ewb-094)) |
| Auto generate e-invoice | on, off | on | On posting ([I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355)) |
| Generate e-way bill with e-invoice | on, off | on | Includes transport block ([I-EINV-EWB-358](/kb/rules/i-einv-ewb-3/#i-einv-ewb-358), [I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243)) |
| Treatment of nil and exempt | Do Not Generate, with Other Charges, with Taxable Values | Do Not Generate | Applicability and payload ([I-EINV-EWB-369](/kb/rules/i-einv-ewb-3/#i-einv-ewb-369), [I-EINV-EWB-480](/kb/rules/i-einv-ewb-4/#i-einv-ewb-480)) |
| Reporting time limit (days) | integer, 0 off | 30 | Refuses late generation ([I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368), [I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178)) |
| Fetch details from GST portal | on, off | on | Duplicate recovery ([I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366)) |
| Auto cancel e-invoice, reason | on, off; Duplicate, Order Cancelled, Data Entry Mistake | off; Data Entry Mistake | On invoice cancel ([I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366), [I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367)) |
| Restrict cancel when IRN final | on, off | off | GST-R-079 ([I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367)) |
| Enable e-way bill | on, off | on | GST-R-082 ([I-EINV-EWB-353](/kb/rules/i-einv-ewb-3/#i-einv-ewb-353)) |
| E-way bill threshold | amount | 50,000 | GST-R-081 ([I-EINV-EWB-354](/kb/rules/i-einv-ewb-3/#i-einv-ewb-354), [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337)) |
| State-wise intrastate thresholds | state, applicable, amount | none; applicable on for a new row | Overrides ([I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368), [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339)) |
| E-way bill from delivery note, purchase invoice, purchase receipt, subcontracting and stock, asset movement | on, off | off | Form switches ([I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356), [I-EINV-EWB-357](/kb/rules/i-einv-ewb-3/#i-einv-ewb-357), [I-EINV-EWB-361](/kb/rules/i-einv-ewb-3/#i-einv-ewb-361), [I-EINV-EWB-365](/kb/rules/i-einv-ewb-3/#i-einv-ewb-365)) |
| Auto generate e-way bill | on, off | on | Follows e-invoice switches when e-invoicing is on ([I-EINV-EWB-354](/kb/rules/i-einv-ewb-3/#i-einv-ewb-354), [I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150)) |
| Fetch e-way bill data, attach print | on, off | on, on | After generation ([I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355), [I-EINV-EWB-353](/kb/rules/i-einv-ewb-3/#i-einv-ewb-353), [I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093)) |
| Auto cancel e-way bill, reason | on, off; three reasons | off; Data Entry Mistake | On document cancel ([I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366)) |
| Automatic retry | on, off | off | GST-R-097 ([I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364)) |
| Autofill party information | on, off | on | GST-R-063 ([I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356)) |
| Archive party information (days) | integer, 0 off | 7 | Reuse of lookups ([I-EINV-EWB-358](/kb/rules/i-einv-ewb-3/#i-einv-ewb-358), [I-EINV-EWB-160](/kb/rules/i-einv-ewb-2/#i-einv-ewb-160)) |
| Validate GSTIN status, refresh interval | on, off; days, minimum 15 | on; 30 | GST-R-007 ([I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360), [I-EINV-EWB-359](/kb/rules/i-einv-ewb-3/#i-einv-ewb-359), [I-EINV-EWB-106](/kb/rules/i-einv-ewb-1/#i-einv-ewb-106)) |
| Keep GST login until API access ends | on, off | off | Renewal hours ([I-EINV-EWB-353](/kb/rules/i-einv-ewb-3/#i-einv-ewb-353), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399)) |
| GST accounts table | accounts per company and type | from setup | GST-R-008 ([I-EINV-EWB-351](/kb/rules/i-einv-ewb-3/#i-einv-ewb-351)) |
| Round off GST values | on, off | off | Whole-unit rounding ([I-EINV-EWB-351](/kb/rules/i-einv-ewb-3/#i-einv-ewb-351), [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111)) |
| HSN-wise tax breakup | on, off | on | Printing ([I-EINV-EWB-351](/kb/rules/i-einv-ewb-3/#i-einv-ewb-351)) |
| Validate HSN, minimum digits | on, off; 4, 6, 8 | on; 6 | Classification ([I-EINV-EWB-352](/kb/rules/i-einv-ewb-3/#i-einv-ewb-352), [I-TXN-030](/kb/rules/i-txn-1/#i-txn-030)) |
| Reverse charge for unregistered suppliers, threshold | on, off; amount | off; 5,000 | GST-R-032 ([I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360), [I-EINV-EWB-359](/kb/rules/i-einv-ewb-3/#i-einv-ewb-359), [I-TXN-045](/kb/rules/i-txn-1/#i-txn-045)) |
| Reverse charge in sales | on, off | off | Sales reverse charge accounts ([I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048)) |
| Overseas transactions | on, off | off | SEZ and overseas ([I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356), [I-EINV-EWB-440](/kb/rules/i-einv-ewb-4/#i-einv-ewb-440)) |
| Require supplier invoice number | on, off | on | GST-R-039 ([I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360)) |
| Sales through e-commerce operators | on, off | off | Operator fields ([I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364)) |
| Restrict changes after GSTR-1, exempt role | on, off; role | off; none | GST-R-053 ([I-EINV-EWB-365](/kb/rules/i-einv-ewb-3/#i-einv-ewb-365), [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112)) |
| System rounding method (system setting) | legacy banker, banker, commercial | legacy banker | All rounding ([I-TXN-289](/kb/rules/i-txn-3/#i-txn-289), [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219)) |
| Float precision (system setting) | integer | 3 | Component precision fallback ([I-TXN-103](/kb/rules/i-txn-1/#i-txn-103)) |
| Rejected material valuation (buying setting) | on, off | off | Charge split ([I-TXN-293](/kb/rules/i-txn-3/#i-txn-293)) |
| GST expense account (company) | account | none | Required for restricted credit ([I-TXN-148](/kb/rules/i-txn-2/#i-txn-148)) |
| Stock and asset received-not-billed (company) | accounts | none | Receipt entries ([I-TXN-154](/kb/rules/i-txn-2/#i-txn-154)) |
| Merge similar account heads (accounts setting) | on, off | off | Payment cancellation batching ([I-TXN-270](/kb/rules/i-txn-3/#i-txn-270)) |
| Unit mapping table | unit to portal code | none | Payload units ([I-EINV-EWB-358](/kb/rules/i-einv-ewb-3/#i-einv-ewb-358), [I-TXN-249](/kb/rules/i-txn-3/#i-txn-249)) |

## 7. Architecture-neutral requirements

| Topic | Requirement |
|---|---|
| Ordering | Portal calls follow the database commit of the document; never call a portal inside the posting transaction. ([I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206), [I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208)) |
| Ordering | Cancel a linked e-way bill and record it durably before cancelling the IRN. ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-TXN-271](/kb/rules/i-txn-3/#i-txn-271)) |
| Atomicity | A successful portal result must be recorded on the document and in the log together. Design decision: record the raw reply first in a durable store, because a crash after the portal call otherwise loses the number. ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269)) |
| Atomicity | A failed attempt discards its partial changes and then commits only its status. ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183), [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184)) |
| Idempotency | A repeated generation must be safe: recover by duplicate reply (IRN) or by document search (bill) before creating anything new. ([I-EINV-EWB-180](/kb/rules/i-einv-ewb-2/#i-einv-ewb-180), [I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265)) |
| Idempotency | The research suggests a durable outbox and one active writer per fiscal year, issuer, document type and normalized number. (claim 13-414, claim 13-361) |
| Concurrency | Login, application-key creation and log creation must be single-writer per key; the source has no lock. ([I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003), [I-EINV-EWB-052](/kb/rules/i-einv-ewb-1/#i-einv-ewb-052), [I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195)) |
| Concurrency | The filed-up-to date only moves forward and is updated under a row lock. ([I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120)) |
| Isolation | Credentials, tokens and caches must be separated by tenant, GSTIN, environment and provider. Design decision: health flags may be shared, secrets may not. (claim 13-198) |
| Background work | Bulk and retry work commits per document and continues after a failure. ([I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211)) |
| Reposting and back-dating | Restricted-credit valuation must be recomputed whenever item valuation is recomputed, including landed cost and reposting. ([I-TXN-144](/kb/rules/i-txn-2/#i-txn-144), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145)) |
| Reposting and back-dating | Actions dated in a filed period are refused when the lock is on, and otherwise mark return data stale. ([I-TXN-112](/kb/rules/i-txn-1/#i-txn-112), [I-EINV-EWB-117](/kb/rules/i-einv-ewb-1/#i-einv-ewb-117)) |
| Reversal | Cancelling a payment or invoice reverses its advance tax entries with compensating rows. ([I-TXN-179](/kb/rules/i-txn-2/#i-txn-179), [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270)) |
| Audit | Every portal call and every status change is traceable; logs are kept after cancellation and amendment. ([I-EINV-EWB-420](/kb/rules/i-einv-ewb-4/#i-einv-ewb-420), [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444), [I-EINV-EWB-253](/kb/rules/i-einv-ewb-3/#i-einv-ewb-253)) |
| Time | Portal times are Indian time; store an unambiguous instant and apply windows on it. ([I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271), [I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079)) |

## 8. India

Everything on this page is India-specific. The points below compare the described behaviour with research on current practice. Each is a gap or a thing to confirm, not a rule taken from the source.

### Portal rules the source does not enforce locally
| Practice reported | Source behaviour | Claim |
|---|---|---|
| Invoice portal matches document numbers without regard to case | No normalisation in the rules read | (claim 13-361, claim 13-362) |
| A number cannot be registered twice, even after cancellation | No local block on reuse after cancellation | (claim 13-414) |
| A live e-way bill prevents IRN cancellation | Handled by cancelling the bill first | (claim 13-224) |
| For turnover of 10 crore and above, invoices older than 30 days cannot be reported | One day limit for everyone, default 30 | (claim 13-246) |
| E-way bills only for documents within 180 days; extension capped at 360 days | Shown only as portal errors | (claim 01-125, claim 01-126, claim 13-188, claim 13-189) |
| Up to 1,000 invoice items and 250 e-way bill items | Both enforced | (claim 13-213, claim 13-232) |
| Distance checks for identical PINs and short routes, with a longer limit for line sales | Only the 100 km same-PIN check | (claim 13-229, claim 13-230, claim 13-383, claim 13-384) |
| Extension window from 8 hours before to 8 hours after expiry | Matches | (claim 13-241) |
| Another invoice portal may already hold the IRN | One invoice portal route | (claim 13-125, claim 13-327) |
| Signed invoice and QR code are digitally signed; printed e-invoices need the QR code | Signature not verified | (claim 13-326, claim 01-325) |
| Multi-factor login is being extended to all e-way bill users | Login flow has no second factor | (claim 01-124, claim 01-127, claim 01-128) |
| Direct e-way bill generation is blocked for invoices that qualify for e-invoicing | A direct bill is built whenever no IRN exists | (claim 01-120) |

### Announced changes to plan for
- From 1 January 2027 the invoice schema heading moves from 1.1 to 1.2 and the scope adds reverse-charge receipts from unregistered persons and imports of services. The source sends 1.1. (claim 13-403, claim 13-404, claim 01-309)
- Voluntary reporting of domestic and import reverse-charge self-invoices opens on 15 December 2026, with recipient registration used in the IRN. (claim 13-254, claim 13-258, claim 13-259)
- Separate SEZ supply types with and without tax are described alongside the older label. (claim 13-405)
- E-way bill numbers are proposed to grow from 12 to 14 digits; longer numbers are already in a sandbox. Store the number as text of at least 14 digits. (claim 13-257, claim 13-261, claim 01-313, claim 01-136)

### Law and product gaps
- Blocked credit depends on categories such as passenger vehicles and construction of immovable property; the source relies on a flag on the item and on place of supply. (claim 01-214, claim 01-216)
- Registered persons other than composition dealers generally do not pay tax on advances for goods; the advance requirements here do not separate goods from services. (claim 01-043)
- Reverse charge also applies to notified categories such as renting a residential dwelling to a registered person; the source has no category list apart from the unregistered-supplier threshold. (claim 01-382)

## 9. What competing products do, and user pain points

From research only.

| Observation | Claim |
|---|---|
| A large accounting product documents refusal for invoices older than 30 days | (claim 13-001) |
| Users hit missing state on company or party when generating | (claim 13-006) |
| Invalid HSN codes and padded codes (8 digits for a 4-digit code) are rejected | (claim 13-011, claim 13-061) |
| Future-dated invoices and transport documents dated before the invoice are rejected | (claim 13-016, claim 13-036) |
| Cross-portal retrieval or cancellation can be restricted | (claim 13-021) |
| Wrong sub-supply selection for movement documents | (claim 13-031) |
| ERP and portal numbering drift apart | (claim 13-046) |
| Plan limit errors surface as HTTP 429 and GEN5005 | (claim 13-051) |
| A gateway vendor limits calls per minute (25 test, 500 production) and advises backing off from 1 second | (claim 13-271, claim 13-272) |
| Some providers require Indian static IP addresses in production | (claim 13-267) |
| A vendor sells prepaid credits with tiered prices; a combined request costs two credits | (claim 13-351, claim 13-352, claim 13-353) |
| Vendors recommend fetching the existing IRN, checking for a live e-way bill before reusing a number, and fixing the unit code before retrying | (claim 13-416, claim 13-417, claim 13-418) |
| Transport details that are incomplete can give an IRN alone, with the bill generated later | (claim 13-226) |

## 10. Do not copy without a decision

| What the source does | Why doubtful | Rules |
|---|---|---|
| Repeats a request without limit on an invalid public key, and re-encrypts an already encrypted body | Endless loop and corrupt data | ([I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008), [I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464)) |
| Caches and replaces application keys without a lock | Competing keys | ([I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003)) |
| Masks only top-level secret names; stores OTP and e-way bill token in clear | Secret leak | ([I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017)) |
| Loses the real error when a reply is empty or binary | Missing audit evidence | ([I-EINV-EWB-010](/kb/rules/i-einv-ewb-1/#i-einv-ewb-010)) |
| Crashes on an error reply without codes | Unhandled failure | ([I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041)) |
| Shares one slow-portal flag across portals | One slow service defers the other | ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007)) |
| Sends the token read before a new login | Stale token | ([I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057)) |
| Compares certificate expiry in mixed time zones | Wrong refusal near expiry | ([I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079), [I-EINV-EWB-054](/kb/rules/i-einv-ewb-1/#i-einv-ewb-054)) |
| Any save of a GSTIN record clears the blocked flag | Blocked party becomes usable | ([I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), [I-EINV-EWB-468](/kb/rules/i-einv-ewb-4/#i-einv-ewb-468)) |
| PAN status fetch is disabled but still offered | Misleading result | ([I-EINV-EWB-133](/kb/rules/i-einv-ewb-2/#i-einv-ewb-133), [I-EINV-EWB-135](/kb/rules/i-einv-ewb-2/#i-einv-ewb-135)) |
| Revalidating a document with an IRN sets Not Applicable | Status loses the IRN fact | ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201)) |
| Accepts drafts for server-side IRN generation | IRN for a document that may change | ([I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479)) |
| Duplicate recovery continues only from the form, and fallback data is linked unchecked | Unlinked or wrong IRN | ([I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186)) |
| Does not verify the signature on the signed invoice | Untrusted evidence | ([I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187), [I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188)) |
| Manual link overwrites without checks | Wrong IRN or bill recorded | ([I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193), [I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288)) |
| Matches a duplicate bill by document number only | Links another party's bill | ([I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287)) |
| Cancellation blocking depends on metadata loaded only when features are on | Blocks every cancellation when off | ([I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205)) |
| Writes transport details before the portal accepts them or before checks | Local data differs from portal | ([I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260), [I-EINV-EWB-274](/kb/rules/i-einv-ewb-3/#i-einv-ewb-274), [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281)) |
| Bulk transporter update overwrites all fields with blanks and checks only type permission | Data loss | ([I-EINV-EWB-256](/kb/rules/i-einv-ewb-3/#i-einv-ewb-256)) |
| Log creation can fail after a successful portal call when no log exists | Portal and books diverge | ([I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195), [I-EINV-EWB-293](/kb/rules/i-einv-ewb-3/#i-einv-ewb-293)) |
| Document switches for e-way bills are checked only in the browser | Server bypass | ([I-EINV-EWB-403](/kb/rules/i-einv-ewb-4/#i-einv-ewb-403), [I-EINV-EWB-405](/kb/rules/i-einv-ewb-4/#i-einv-ewb-405)) |
| Postal prefix check silently skipped because state name is not loaded | Bad address reaches portal | ([I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229)) |
| Negative distance passes | Invalid payload | ([I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327)) |
| Daily scheduled extension runs after expiry and drops failures | Extensions lost | ([I-EINV-EWB-279](/kb/rules/i-einv-ewb-3/#i-einv-ewb-279), [I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280)) |
| Compares distance before converting text | Type error | ([I-EINV-EWB-316](/kb/rules/i-einv-ewb-3/#i-einv-ewb-316), [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455)) |
| Missing creation time counts as now for manual cancel but blocks automatic cancel | Inconsistent | ([I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336)) |
| Every vehicle change comment shows place and state as changed | Noisy audit | ([I-EINV-EWB-275](/kb/rules/i-einv-ewb-3/#i-einv-ewb-275)) |
| Puts unescaped values into comment HTML | Script injection risk | ([I-EINV-EWB-447](/kb/rules/i-einv-ewb-4/#i-einv-ewb-447)) |
| Retries the whole backlog each run without limit or back-off | Rate limit pressure | ([I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282)) |
| Action wrapper commits partial writes after an error | Inconsistent data | ([I-CONST-SETUP-014](/kb/rules/i-const-setup-1/#i-const-setup-014)) |
| A download log lookup without a classification can reuse a classified log, with no tie order; a zero or missing delay keeps an old request time | Wrong log reused, stale schedule | ([I-CONST-SETUP-111](/kb/rules/i-const-setup-1/#i-const-setup-111), [I-CONST-SETUP-112](/kb/rules/i-const-setup-1/#i-const-setup-112)) |
| Trusts the record list supplied by the browser when copying a new GSTIN | Changes unrelated records | ([I-CONST-SETUP-546](/kb/rules/i-const-setup-5/#i-const-setup-546)) |
| Ship-to rule switches on at a placeholder date of 2099-12-31 | Production does not apply it before that date (sandbox applies it at once) | ([I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040)) |
| Permission failure can interrupt saving a party when offering related records | Save blocked | ([I-TXN-006](/kb/rules/i-txn-1/#i-txn-006)) |
| Dangling party link fails address save | Crash | ([I-TXN-012](/kb/rules/i-txn-1/#i-txn-012)) |
| Compares transporter PAN before normalising | False mismatch | ([I-TXN-014](/kb/rules/i-txn-1/#i-txn-014)) |
| Rate substitution loses sign; text zero zeroes all rates | Wrong templates | ([I-TXN-022](/kb/rules/i-txn-1/#i-txn-022)) |
| Account registration can add a second row for one type | Ambiguous accounts | ([I-TXN-025](/kb/rules/i-txn-1/#i-txn-025)) |
| Minimum digits above 8 rejects every code | Lock-out | ([I-TXN-030](/kb/rules/i-txn-1/#i-txn-030)) |
| Unregistered reverse charge threshold reads the total before it is recalculated | Wrong threshold decision | ([I-TXN-045](/kb/rules/i-txn-1/#i-txn-045)) |
| Pairing check looks only at the first account group | False refusal | ([I-TXN-048](/kb/rules/i-txn-1/#i-txn-048), [I-TXN-075](/kb/rules/i-txn-1/#i-txn-075)) |
| Crashes when charges exist and there are no items | Unhandled | ([I-TXN-097](/kb/rules/i-txn-1/#i-txn-097)) |
| Zero currency precision treated as missing | Wrong rounding | ([I-TXN-103](/kb/rules/i-txn-1/#i-txn-103)) |
| Two rates of one component on a line can be refused | False discrepancy | ([I-TXN-106](/kb/rules/i-txn-1/#i-txn-106), [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109)) |
| Filed-period comment uses today when nothing is filed | Misleading history | ([I-TXN-112](/kb/rules/i-txn-1/#i-txn-112)) |
| Submitted address change does not re-derive place of supply or tax | Stale tax | ([I-TXN-120](/kb/rules/i-txn-1/#i-txn-120)) |
| Invoice valuation first uses the previous ineligibility reason and keeps stale flags | Wrong capitalisation | ([I-TXN-145](/kb/rules/i-txn-2/#i-txn-145)) |
| Divides by stock quantity without a zero check | Crash on rejected-only rows | ([I-TXN-147](/kb/rules/i-txn-2/#i-txn-147)) |
| Cancellation does not restore the asset value | Wrong asset cost | ([I-TXN-152](/kb/rules/i-txn-2/#i-txn-152)) |
| Reduces stock entries below zero and moves sides | Odd ledger | ([I-TXN-155](/kb/rules/i-txn-2/#i-txn-155)) |
| Last-share residual lost when another reference type is last | Rounding left over | ([I-TXN-165](/kb/rules/i-txn-2/#i-txn-165), [I-TXN-167](/kb/rules/i-txn-2/#i-txn-167)) |
| Re-creates delinked advance entries without a lock (confidence medium) | Duplicate postings | ([I-TXN-169](/kb/rules/i-txn-2/#i-txn-169)) |
| Zero denominator in reconciliation is unguarded | Crash | ([I-TXN-175](/kb/rules/i-txn-2/#i-txn-175), [I-TXN-280](/kb/rules/i-txn-3/#i-txn-280)) |
| Refund rows use signed amounts against a positive total | Possibly wrong on returns | ([I-TXN-240](/kb/rules/i-txn-2/#i-txn-240)) |
| Server and browser round and read missing item rates differently | Preview differs from saved | ([I-TXN-230](/kb/rules/i-txn-2/#i-txn-230)) |
| Browser category and status checks differ from the server | Confusing messages | ([I-TXN-307](/kb/rules/i-txn-3/#i-txn-307), [I-TXN-330](/kb/rules/i-txn-3/#i-txn-330), [I-TXN-332](/kb/rules/i-txn-3/#i-txn-332)) |
| Clears the GSTIN value while reading PAN from it | Possible browser error | ([I-TXN-310](/kb/rules/i-txn-3/#i-txn-310)) |
| Draft purchase forms show reconciliation status | Guard never applies | ([I-TXN-321](/kb/rules/i-txn-3/#i-txn-321)) |
| Preview of marketplace supply type differs from stored value | Confusing | ([I-TXN-331](/kb/rules/i-txn-3/#i-txn-331)) |

## 11. Open questions

1. Refund rows on returns: is subtracting the signed amount from a positive grand total intended? ([I-TXN-240](/kb/rules/i-txn-2/#i-txn-240))
2. After a successful OTP, must the caller repeat the request to use the new token? ([I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057))
3. Should self-invoice e-invoicing be limited to documents from the legal effective date? ([I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196))
4. Should the service accept drafts for IRN generation? ([I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479))
5. In standard mode, where is the distance alert located in the reply? ([I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032))
6. Which master list revisions replace the pinned currency and port lists? ([I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252))
7. How should an operator recover a failed scheduled extension? ([I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280))
8. Is the extension update time meant to be stored on the log? ([I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296))
9. Can cancellation succeed on the portal when no log exists? The path was traced but not run. ([I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195))
10. Can a return-download call reply with "not generated" to a file request? ([I-EINV-EWB-062](/kb/rules/i-einv-ewb-1/#i-einv-ewb-062))
11. Should deduction-only GST postings be excluded from advance reconciliation? ([I-TXN-172](/kb/rules/i-txn-2/#i-txn-172))
12. Can a withheld duplicate regional row survive payment cancellation in a customised flow? ([I-TXN-270](/kb/rules/i-txn-3/#i-txn-270))
13. Turnover exactly at 5 crore and the matching HSN digit requirement: the portal message and the notification differ on which band equality falls in. (claim 13-175)
14. When does each invoice portal require schema 1.2 and refuse 1.1? (claim 13-403)
15. The source gives every standard login 6 hours without reading an expiry from the reply; research reports 360 minutes in regular use and 60 in sandbox. Confirm the lifetime to use. (claim 13-200, [I-EINV-EWB-022](/kb/rules/i-einv-ewb-1/#i-einv-ewb-022))
16. Research file 13 lists as unverified: the currently trusted signing key, government-wide rate limits, time-out guarantees and idempotency support. These need live confirmation.
17. The rule base was read for behaviour, not run; no test in it was executed for this page.

### Not covered on this page
- Bill of Entry's own field validation and full posting; only its GST credit effects and landed cost links are here.
- GSTR-1, 2A/2B reconciliation, GSTR-3B, ISD, turnover records and filing-history sync: page gst-returns.
- Custom field definitions and most state, port and currency code lists in I-CONST-SETUP were not read.


## 12. Traceability

Test hints name scenarios from the test references on the cited rules; they are leads, not verified coverage of the whole requirement.

| Requirement | Rules | Test hint |
|---|---|---|
| GST-R-001 | [I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027), [I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028), [I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459), [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001), [I-TXN-066](/kb/rules/i-txn-1/#i-txn-066) | validate new party |
| GST-R-002 | [I-CONST-SETUP-029](/kb/rules/i-const-setup-1/#i-const-setup-029), [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030), [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031), [I-TXN-067](/kb/rules/i-txn-1/#i-txn-067) | is oidar gstin; ecommerce gstin |
| GST-R-003 | [I-CONST-SETUP-032](/kb/rules/i-const-setup-1/#i-const-setup-032), [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033), [I-CONST-SETUP-037](/kb/rules/i-const-setup-1/#i-const-setup-037), [I-CONST-SETUP-038](/kb/rules/i-const-setup-1/#i-const-setup-038), [I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149), [I-CONST-SETUP-542](/kb/rules/i-const-setup-5/#i-const-setup-542), [I-TXN-002](/kb/rules/i-txn-1/#i-txn-002), [I-TXN-003](/kb/rules/i-txn-1/#i-txn-003), [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004) | guess gst category for oidar; validate new party with tcs |
| GST-R-004 | [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034), [I-CONST-SETUP-081](/kb/rules/i-const-setup-1/#i-const-setup-081), [I-CONST-SETUP-082](/kb/rules/i-const-setup-1/#i-const-setup-082), [I-CONST-SETUP-083](/kb/rules/i-const-setup-1/#i-const-setup-083), [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461), [I-CONST-SETUP-543](/kb/rules/i-const-setup-5/#i-const-setup-543), [I-TXN-005](/kb/rules/i-txn-1/#i-txn-005) | get pan from gstin; oidar gstin on address does not set pan |
| GST-R-005 | [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002), [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035), [I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036), [I-CONST-SETUP-544](/kb/rules/i-const-setup-5/#i-const-setup-544), [I-TXN-009](/kb/rules/i-txn-1/#i-txn-009), [I-TXN-010](/kb/rules/i-txn-1/#i-txn-010), [I-TXN-011](/kb/rules/i-txn-1/#i-txn-011) | validate pincode |
| GST-R-006 | [I-CONST-SETUP-545](/kb/rules/i-const-setup-5/#i-const-setup-545), [I-CONST-SETUP-546](/kb/rules/i-const-setup-5/#i-const-setup-546), [I-TXN-006](/kb/rules/i-txn-1/#i-txn-006), [I-TXN-007](/kb/rules/i-txn-1/#i-txn-007), [I-TXN-012](/kb/rules/i-txn-1/#i-txn-012), [I-TXN-013](/kb/rules/i-txn-1/#i-txn-013), [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014), [I-TXN-015](/kb/rules/i-txn-1/#i-txn-015) | oidar gstin on address does not set pan |
| GST-R-007 | [I-CONST-SETUP-463](/kb/rules/i-const-setup-4/#i-const-setup-463), [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064), [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122) | saved gstin status is validated; block tax changing address after submit |
| GST-R-008 | [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047), [I-CONST-SETUP-051](/kb/rules/i-const-setup-1/#i-const-setup-051), [I-CONST-SETUP-104](/kb/rules/i-const-setup-1/#i-const-setup-104), [I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475), [I-TXN-036](/kb/rules/i-txn-1/#i-txn-036), [I-TXN-037](/kb/rules/i-txn-1/#i-txn-037), [I-TXN-038](/kb/rules/i-txn-1/#i-txn-038), [I-TXN-039](/kb/rules/i-txn-1/#i-txn-039), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048), [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051) | submit gst transaction with company gstin; submit non gst transaction |
| GST-R-009 | [I-TXN-017](/kb/rules/i-txn-1/#i-txn-017), [I-TXN-018](/kb/rules/i-txn-1/#i-txn-018), [I-TXN-019](/kb/rules/i-txn-1/#i-txn-019), [I-TXN-020](/kb/rules/i-txn-1/#i-txn-020), [I-TXN-021](/kb/rules/i-txn-1/#i-txn-021), [I-TXN-022](/kb/rules/i-txn-1/#i-txn-022), [I-TXN-023](/kb/rules/i-txn-1/#i-txn-023), [I-TXN-024](/kb/rules/i-txn-1/#i-txn-024), [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025), [I-TXN-027](/kb/rules/i-txn-1/#i-txn-027) | tax templates use existing default tax category; company is cleared from gst settings |
| GST-R-010 | [I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127), [I-CONST-SETUP-129](/kb/rules/i-const-setup-2/#i-const-setup-129), [I-CONST-SETUP-130](/kb/rules/i-const-setup-2/#i-const-setup-130), [I-CONST-SETUP-131](/kb/rules/i-const-setup-2/#i-const-setup-131), [I-CONST-SETUP-132](/kb/rules/i-const-setup-2/#i-const-setup-132), [I-CONST-SETUP-133](/kb/rules/i-const-setup-2/#i-const-setup-133) | (no matching test) |
| GST-R-011 | [I-TXN-030](/kb/rules/i-txn-1/#i-txn-030), [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031), [I-TXN-060](/kb/rules/i-txn-1/#i-txn-060), [I-TXN-061](/kb/rules/i-txn-1/#i-txn-061), [I-TXN-129](/kb/rules/i-txn-2/#i-txn-129) | missing hsn code; invalid hsn digits |
| GST-R-012 | [I-CONST-SETUP-471](/kb/rules/i-const-setup-4/#i-const-setup-471), [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472), [I-TXN-032](/kb/rules/i-txn-1/#i-txn-032), [I-TXN-033](/kb/rules/i-txn-1/#i-txn-033), [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034) | validate tax rates; validate zero tax options |
| GST-R-013 | [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040), [I-TXN-049](/kb/rules/i-txn-1/#i-txn-049), [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051) | gst details reset when transaction becomes ineligible; transaction for unregistered company |
| GST-R-014 | [I-TXN-041](/kb/rules/i-txn-1/#i-txn-041), [I-TXN-042](/kb/rules/i-txn-1/#i-txn-042), [I-TXN-043](/kb/rules/i-txn-1/#i-txn-043), [I-TXN-071](/kb/rules/i-txn-1/#i-txn-071), [I-TXN-114](/kb/rules/i-txn-1/#i-txn-114), [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121) | out of scope of gst set by ic; out of scope of gst |
| GST-R-015 | [I-TXN-044](/kb/rules/i-txn-1/#i-txn-044), [I-TXN-049](/kb/rules/i-txn-1/#i-txn-049), [I-TXN-050](/kb/rules/i-txn-1/#i-txn-050), [I-TXN-054](/kb/rules/i-txn-1/#i-txn-054), [I-TXN-055](/kb/rules/i-txn-1/#i-txn-055) | correct place of supply on address update by erpnext; place of supply is set |
| GST-R-016 | [I-TXN-057](/kb/rules/i-txn-1/#i-txn-057), [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058), [I-TXN-059](/kb/rules/i-txn-1/#i-txn-059), [I-TXN-062](/kb/rules/i-txn-1/#i-txn-062), [I-TXN-063](/kb/rules/i-txn-1/#i-txn-063), [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122) | sales to oidar is blocked after submit; block tax changing address after submit |
| GST-R-017 | [I-CONST-SETUP-069](/kb/rules/i-const-setup-1/#i-const-setup-069), [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182) | invalid doc no stops before the portal; purchase invoice doc no is the bill no |
| GST-R-018 | [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044), [I-CONST-SETUP-045](/kb/rules/i-const-setup-1/#i-const-setup-045), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083), [I-TXN-084](/kb/rules/i-txn-1/#i-txn-084) | pos payment entry for overseas customer; pos sales invoice |
| GST-R-019 | [I-CONST-SETUP-046](/kb/rules/i-const-setup-1/#i-const-setup-046), [I-TXN-085](/kb/rules/i-txn-1/#i-txn-085) | place of supply falls back to unregistered bill to address; sco to se place of supply follows bill to |
| GST-R-020 | [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097), [I-TXN-089](/kb/rules/i-txn-1/#i-txn-089), [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090) | invalid gst account outstate; invalid gst account instate |
| GST-R-021 | [I-TXN-080](/kb/rules/i-txn-1/#i-txn-080), [I-TXN-081](/kb/rules/i-txn-1/#i-txn-081), [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083) | get regional address details; sco to se place of supply follows bill to |
| GST-R-022 | [I-CONST-SETUP-039](/kb/rules/i-const-setup-1/#i-const-setup-039), [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058) | validate overseas gst category; export without payment of gst |
| GST-R-023 | [I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040) | is ship to gstin applicable rolls over in ist |
| GST-R-024 | [I-TXN-086](/kb/rules/i-txn-1/#i-txn-086), [I-TXN-087](/kb/rules/i-txn-1/#i-txn-087), [I-TXN-088](/kb/rules/i-txn-1/#i-txn-088) | explicit tax category without template falls back; out of scope of gst |
| GST-R-025 | [I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041), [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099), [I-TXN-100](/kb/rules/i-txn-1/#i-txn-100), [I-TXN-101](/kb/rules/i-txn-1/#i-txn-101), [I-TXN-110](/kb/rules/i-txn-1/#i-txn-110) | import service purchase transaction are taxable; out of scope of gst |
| GST-R-026 | [I-TXN-052](/kb/rules/i-txn-1/#i-txn-052), [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068), [I-TXN-069](/kb/rules/i-txn-1/#i-txn-069), [I-TXN-070](/kb/rules/i-txn-1/#i-txn-070), [I-TXN-071](/kb/rules/i-txn-1/#i-txn-071), [I-TXN-072](/kb/rules/i-txn-1/#i-txn-072), [I-TXN-073](/kb/rules/i-txn-1/#i-txn-073), [I-TXN-074](/kb/rules/i-txn-1/#i-txn-074), [I-TXN-075](/kb/rules/i-txn-1/#i-txn-075), [I-TXN-076](/kb/rules/i-txn-1/#i-txn-076), [I-TXN-077](/kb/rules/i-txn-1/#i-txn-077), [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078) | invalid gst account type; transaction for items with duplicate taxes |
| GST-R-027 | [I-CONST-SETUP-490](/kb/rules/i-const-setup-5/#i-const-setup-490), [I-TXN-096](/kb/rules/i-txn-1/#i-txn-096), [I-TXN-097](/kb/rules/i-txn-1/#i-txn-097), [I-TXN-098](/kb/rules/i-txn-1/#i-txn-098) | taxable value with charges; taxable value with charges before and after tax |
| GST-R-028 | [I-TXN-102](/kb/rules/i-txn-1/#i-txn-102), [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103), [I-TXN-104](/kb/rules/i-txn-1/#i-txn-104), [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105), [I-TXN-106](/kb/rules/i-txn-1/#i-txn-106), [I-TXN-107](/kb/rules/i-txn-1/#i-txn-107), [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109), [I-TXN-117](/kb/rules/i-txn-1/#i-txn-117), [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118) | gst details set correctly; rounding gst details across many items |
| GST-R-029 | [I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099), [I-CONST-SETUP-100](/kb/rules/i-const-setup-1/#i-const-setup-100), [I-CONST-SETUP-101](/kb/rules/i-const-setup-1/#i-const-setup-101), [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102), [I-TXN-108](/kb/rules/i-txn-1/#i-txn-108), [I-TXN-123](/kb/rules/i-txn-2/#i-txn-123), [I-TXN-124](/kb/rules/i-txn-2/#i-txn-124), [I-TXN-125](/kb/rules/i-txn-2/#i-txn-125) | gst tax invoice print; ecommerce supply type virtual field |
| GST-R-030 | [I-CONST-SETUP-487](/kb/rules/i-const-setup-5/#i-const-setup-487), [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111) | multicurrency invoice skips gst round off; single currency invoice still rounds off gst |
| GST-R-031 | [I-TXN-094](/kb/rules/i-txn-1/#i-txn-094), [I-TXN-095](/kb/rules/i-txn-1/#i-txn-095) | validate gst refund accounts; validate gst refund accounts for credit note |
| GST-R-032 | [I-TXN-045](/kb/rules/i-txn-1/#i-txn-045), [I-TXN-046](/kb/rules/i-txn-1/#i-txn-046), [I-TXN-047](/kb/rules/i-txn-1/#i-txn-047), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048) | transaction with rcm to unregistered supplier; rcm transaction with returns |
| GST-R-033 | [I-TXN-091](/kb/rules/i-txn-1/#i-txn-091), [I-TXN-092](/kb/rules/i-txn-1/#i-txn-092), [I-TXN-093](/kb/rules/i-txn-1/#i-txn-093) | reverse charge transaction; rcm transaction with returns |
| GST-R-034 | [I-CONST-SETUP-481](/kb/rules/i-const-setup-5/#i-const-setup-481), [I-TXN-135](/kb/rules/i-txn-2/#i-txn-135) | itc classification |
| GST-R-035 | [I-CONST-SETUP-499](/kb/rules/i-const-setup-5/#i-const-setup-499), [I-TXN-128](/kb/rules/i-txn-2/#i-txn-128), [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182), [I-TXN-193](/kb/rules/i-txn-2/#i-txn-193) | validate invoice length; itc classification |
| GST-R-036 | [I-CONST-SETUP-029](/kb/rules/i-const-setup-1/#i-const-setup-029), [I-TXN-067](/kb/rules/i-txn-1/#i-txn-067) | ecommerce gstin |
| GST-R-037 | [I-TXN-128](/kb/rules/i-txn-2/#i-txn-128) | itc classification; validate invoice length |
| GST-R-038 | [I-CONST-SETUP-041](/kb/rules/i-const-setup-1/#i-const-setup-041), [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099), [I-TXN-130](/kb/rules/i-txn-2/#i-txn-130) | out of scope of gst; import service purchase transaction are taxable |
| GST-R-039 | [I-CONST-SETUP-137](/kb/rules/i-const-setup-2/#i-const-setup-137), [I-TXN-136](/kb/rules/i-txn-2/#i-txn-136) | bill no required on submit of generated draft |
| GST-R-040 | [I-CONST-SETUP-479](/kb/rules/i-const-setup-4/#i-const-setup-479), [I-CONST-SETUP-485](/kb/rules/i-const-setup-5/#i-const-setup-485), [I-TXN-138](/kb/rules/i-txn-2/#i-txn-138), [I-TXN-139](/kb/rules/i-txn-2/#i-txn-139) | get itc period options; get itc period options empty inputs |
| GST-R-041 | [I-TXN-137](/kb/rules/i-txn-2/#i-txn-137), [I-TXN-140](/kb/rules/i-txn-2/#i-txn-140), [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141) | (no matching test) |
| GST-R-042 | [I-TXN-133](/kb/rules/i-txn-2/#i-txn-133), [I-TXN-134](/kb/rules/i-txn-2/#i-txn-134) | (no matching test) |
| GST-R-043 | [I-TXN-142](/kb/rules/i-txn-2/#i-txn-142), [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145), [I-TXN-146](/kb/rules/i-txn-2/#i-txn-146) | purchase invoice with update stock; purchase invoice with ineligible pos |
| GST-R-044 | [I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144), [I-TXN-147](/kb/rules/i-txn-2/#i-txn-147), [I-TXN-152](/kb/rules/i-txn-2/#i-txn-152), [I-TXN-156](/kb/rules/i-txn-2/#i-txn-156), [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158), [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292), [I-TXN-293](/kb/rules/i-txn-3/#i-txn-293), [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294) | purchase invoice with update stock; purchase receipt and then purchase invoice |
| GST-R-045 | [I-TXN-148](/kb/rules/i-txn-2/#i-txn-148), [I-TXN-149](/kb/rules/i-txn-2/#i-txn-149), [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-151](/kb/rules/i-txn-2/#i-txn-151), [I-TXN-153](/kb/rules/i-txn-2/#i-txn-153), [I-TXN-154](/kb/rules/i-txn-2/#i-txn-154), [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155), [I-TXN-157](/kb/rules/i-txn-2/#i-txn-157), [I-TXN-295](/kb/rules/i-txn-3/#i-txn-295) | purchase receipt and then purchase invoice; purchase invoice with update stock |
| GST-R-046 | [I-CONST-SETUP-482](/kb/rules/i-const-setup-5/#i-const-setup-482), [I-TXN-131](/kb/rules/i-txn-2/#i-txn-131), [I-TXN-132](/kb/rules/i-txn-2/#i-txn-132) | boe applicability auto set without gst taxes; boe applicability auto uncheck when not import of goods |
| GST-R-047 | [I-TXN-161](/kb/rules/i-txn-2/#i-txn-161), [I-TXN-162](/kb/rules/i-txn-2/#i-txn-162), [I-TXN-163](/kb/rules/i-txn-2/#i-txn-163) | receipt from oidar party without gst is allowed; advance from oidar party with gst is blocked |
| GST-R-048 | [I-TXN-164](/kb/rules/i-txn-2/#i-txn-164), [I-TXN-165](/kb/rules/i-txn-2/#i-txn-165), [I-TXN-166](/kb/rules/i-txn-2/#i-txn-166), [I-TXN-167](/kb/rules/i-txn-2/#i-txn-167), [I-TXN-168](/kb/rules/i-txn-2/#i-txn-168), [I-TXN-170](/kb/rules/i-txn-2/#i-txn-170), [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171), [I-TXN-179](/kb/rules/i-txn-2/#i-txn-179), [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180) | advance payment entry; payment entry allocation with rounding off |
| GST-R-049 | [I-TXN-174](/kb/rules/i-txn-2/#i-txn-174), [I-TXN-175](/kb/rules/i-txn-2/#i-txn-175), [I-TXN-176](/kb/rules/i-txn-2/#i-txn-176), [I-TXN-177](/kb/rules/i-txn-2/#i-txn-177), [I-TXN-178](/kb/rules/i-txn-2/#i-txn-178), [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297), [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298) | payment entry allocation; payment entry allocation with inclusive tax invoice |
| GST-R-050 | [I-TXN-199](/kb/rules/i-txn-2/#i-txn-199), [I-TXN-200](/kb/rules/i-txn-2/#i-txn-200), [I-TXN-201](/kb/rules/i-txn-2/#i-txn-201), [I-TXN-202](/kb/rules/i-txn-2/#i-txn-202), [I-TXN-228](/kb/rules/i-txn-2/#i-txn-228), [I-TXN-229](/kb/rules/i-txn-2/#i-txn-229), [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230), [I-TXN-231](/kb/rules/i-txn-2/#i-txn-231) | taxes populate from template and flow to asset rows; taxes calculation when item is null |
| GST-R-051 | [I-TXN-113](/kb/rules/i-txn-1/#i-txn-113), [I-TXN-114](/kb/rules/i-txn-1/#i-txn-114), [I-TXN-115](/kb/rules/i-txn-1/#i-txn-115), [I-TXN-116](/kb/rules/i-txn-1/#i-txn-116), [I-TXN-211](/kb/rules/i-txn-2/#i-txn-211), [I-TXN-212](/kb/rules/i-txn-2/#i-txn-212), [I-TXN-213](/kb/rules/i-txn-2/#i-txn-213), [I-TXN-214](/kb/rules/i-txn-2/#i-txn-214), [I-TXN-215](/kb/rules/i-txn-2/#i-txn-215), [I-TXN-216](/kb/rules/i-txn-2/#i-txn-216) | item tax template set on sco items from po; item tax template not overwritten on sco items |
| GST-R-052 | [I-TXN-119](/kb/rules/i-txn-1/#i-txn-119), [I-TXN-120](/kb/rules/i-txn-1/#i-txn-120), [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122), [I-TXN-189](/kb/rules/i-txn-2/#i-txn-189), [I-TXN-263](/kb/rules/i-txn-3/#i-txn-263) | transporter details after submit; sync persists on save after submit |
| GST-R-053 | [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112), [I-TXN-162](/kb/rules/i-txn-2/#i-txn-162), [I-TXN-188](/kb/rules/i-txn-2/#i-txn-188), [I-TXN-265](/kb/rules/i-txn-3/#i-txn-265) | post submit edit flags gstr1 for refresh; backdated transaction with comment |
| GST-R-054 | [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141), [I-TXN-190](/kb/rules/i-txn-2/#i-txn-190), [I-TXN-195](/kb/rules/i-txn-2/#i-txn-195), [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270) | advance payment entry; cancel e invoice |
| GST-R-055 | [I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001), [I-EINV-EWB-018](/kb/rules/i-einv-ewb-1/#i-einv-ewb-018), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033) | api blocked unless scheduler active; timeout sent with request |
| GST-R-056 | [I-EINV-EWB-002](/kb/rules/i-einv-ewb-1/#i-einv-ewb-002), [I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003), [I-EINV-EWB-092](/kb/rules/i-einv-ewb-1/#i-einv-ewb-092), [I-EINV-EWB-103](/kb/rules/i-einv-ewb-1/#i-einv-ewb-103), [I-EINV-EWB-104](/kb/rules/i-einv-ewb-1/#i-einv-ewb-104), [I-EINV-EWB-343](/kb/rules/i-einv-ewb-3/#i-einv-ewb-343), [I-EINV-EWB-344](/kb/rules/i-einv-ewb-3/#i-einv-ewb-344) | validate credentials; no credentials warning on unrelated update |
| GST-R-057 | [I-EINV-EWB-004](/kb/rules/i-einv-ewb-1/#i-einv-ewb-004), [I-EINV-EWB-005](/kb/rules/i-einv-ewb-1/#i-einv-ewb-005), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-030](/kb/rules/i-einv-ewb-1/#i-einv-ewb-030), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033), [I-EINV-EWB-037](/kb/rules/i-einv-ewb-1/#i-einv-ewb-037), [I-EINV-EWB-038](/kb/rules/i-einv-ewb-1/#i-einv-ewb-038), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368) | timeout sent with request; empty day is an empty list |
| GST-R-058 | [I-EINV-EWB-006](/kb/rules/i-einv-ewb-1/#i-einv-ewb-006), [I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008), [I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014), [I-EINV-EWB-015](/kb/rules/i-einv-ewb-1/#i-einv-ewb-015), [I-EINV-EWB-016](/kb/rules/i-einv-ewb-1/#i-einv-ewb-016), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033), [I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466) | no read timeout for downloads; connect timeout marks server down |
| GST-R-059 | [I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009), [I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013), [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262) | slow response marks portal slow; fast response does not mark portal slow |
| GST-R-060 | [I-EINV-EWB-020](/kb/rules/i-einv-ewb-1/#i-einv-ewb-020), [I-EINV-EWB-021](/kb/rules/i-einv-ewb-1/#i-einv-ewb-021), [I-EINV-EWB-022](/kb/rules/i-einv-ewb-1/#i-einv-ewb-022), [I-EINV-EWB-023](/kb/rules/i-einv-ewb-1/#i-einv-ewb-023), [I-EINV-EWB-026](/kb/rules/i-einv-ewb-1/#i-einv-ewb-026), [I-EINV-EWB-027](/kb/rules/i-einv-ewb-1/#i-einv-ewb-027), [I-EINV-EWB-035](/kb/rules/i-einv-ewb-1/#i-einv-ewb-035), [I-EINV-EWB-036](/kb/rules/i-einv-ewb-1/#i-einv-ewb-036) | is authenticated check; enriched auth no encryption |
| GST-R-061 | [I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011), [I-EINV-EWB-027](/kb/rules/i-einv-ewb-1/#i-einv-ewb-027), [I-EINV-EWB-028](/kb/rules/i-einv-ewb-1/#i-einv-ewb-028), [I-EINV-EWB-029](/kb/rules/i-einv-ewb-1/#i-einv-ewb-029), [I-EINV-EWB-036](/kb/rules/i-einv-ewb-1/#i-einv-ewb-036), [I-EINV-EWB-040](/kb/rules/i-einv-ewb-1/#i-einv-ewb-040), [I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041), [I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181), [I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186), [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263), [I-EINV-EWB-264](/kb/rules/i-einv-ewb-3/#i-einv-ewb-264), [I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265), [I-EINV-EWB-272](/kb/rules/i-einv-ewb-3/#i-einv-ewb-272), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273), [I-EINV-EWB-406](/kb/rules/i-einv-ewb-4/#i-einv-ewb-406), [I-EINV-EWB-408](/kb/rules/i-einv-ewb-4/#i-einv-ewb-408), [I-EINV-EWB-417](/kb/rules/i-einv-ewb-4/#i-einv-ewb-417), [I-EINV-EWB-418](/kb/rules/i-einv-ewb-4/#i-einv-ewb-418) | generate e invoice with cancelled shipping gstin enriched; generate e invoice with cancelled shipping gstin standard |
| GST-R-062 | [I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008), [I-EINV-EWB-049](/kb/rules/i-einv-ewb-1/#i-einv-ewb-049), [I-EINV-EWB-050](/kb/rules/i-einv-ewb-1/#i-einv-ewb-050), [I-EINV-EWB-051](/kb/rules/i-einv-ewb-1/#i-einv-ewb-051), [I-EINV-EWB-052](/kb/rules/i-einv-ewb-1/#i-einv-ewb-052), [I-EINV-EWB-053](/kb/rules/i-einv-ewb-1/#i-einv-ewb-053), [I-EINV-EWB-054](/kb/rules/i-einv-ewb-1/#i-einv-ewb-054), [I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055), [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057), [I-EINV-EWB-059](/kb/rules/i-einv-ewb-1/#i-einv-ewb-059), [I-EINV-EWB-060](/kb/rules/i-einv-ewb-1/#i-einv-ewb-060), [I-EINV-EWB-061](/kb/rules/i-einv-ewb-1/#i-einv-ewb-061), [I-EINV-EWB-063](/kb/rules/i-einv-ewb-1/#i-einv-ewb-063), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464), [I-EINV-EWB-469](/kb/rules/i-einv-ewb-4/#i-einv-ewb-469) | login stays active through the day; failed renew asks for otp |
| GST-R-063 | [I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042), [I-EINV-EWB-043](/kb/rules/i-einv-ewb-1/#i-einv-ewb-043), [I-EINV-EWB-112](/kb/rules/i-einv-ewb-1/#i-einv-ewb-112), [I-EINV-EWB-155](/kb/rules/i-einv-ewb-2/#i-einv-ewb-155), [I-EINV-EWB-156](/kb/rules/i-einv-ewb-2/#i-einv-ewb-156), [I-EINV-EWB-157](/kb/rules/i-einv-ewb-2/#i-einv-ewb-157), [I-EINV-EWB-158](/kb/rules/i-einv-ewb-2/#i-einv-ewb-158), [I-EINV-EWB-159](/kb/rules/i-einv-ewb-2/#i-einv-ewb-159), [I-EINV-EWB-160](/kb/rules/i-einv-ewb-2/#i-einv-ewb-160), [I-EINV-EWB-161](/kb/rules/i-einv-ewb-2/#i-einv-ewb-161), [I-EINV-EWB-162](/kb/rules/i-einv-ewb-2/#i-einv-ewb-162), [I-EINV-EWB-474](/kb/rules/i-einv-ewb-4/#i-einv-ewb-474) | get gstin info; invalid gstin |
| GST-R-064 | [I-EINV-EWB-005](/kb/rules/i-einv-ewb-1/#i-einv-ewb-005), [I-EINV-EWB-010](/kb/rules/i-einv-ewb-1/#i-einv-ewb-010), [I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017), [I-EINV-EWB-420](/kb/rules/i-einv-ewb-4/#i-einv-ewb-420) | base api mask sensitive info mapping; mask sensitive info headers only |
| GST-R-065 | [I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009), [I-EINV-EWB-025](/kb/rules/i-einv-ewb-1/#i-einv-ewb-025), [I-EINV-EWB-034](/kb/rules/i-einv-ewb-1/#i-einv-ewb-034), [I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042), [I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127), [I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178), [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-200](/kb/rules/i-einv-ewb-2/#i-einv-ewb-200), [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246), [I-EINV-EWB-249](/kb/rules/i-einv-ewb-2/#i-einv-ewb-249), [I-EINV-EWB-250](/kb/rules/i-einv-ewb-3/#i-einv-ewb-250), [I-EINV-EWB-325](/kb/rules/i-einv-ewb-3/#i-einv-ewb-325), [I-EINV-EWB-328](/kb/rules/i-einv-ewb-3/#i-einv-ewb-328), [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463) | e invoice ship to gstin in sandbox; is ship to gstin applicable rolls over in ist |
| GST-R-066 | [I-EINV-EWB-094](/kb/rules/i-einv-ewb-1/#i-einv-ewb-094), [I-EINV-EWB-114](/kb/rules/i-einv-ewb-1/#i-einv-ewb-114), [I-EINV-EWB-176](/kb/rules/i-einv-ewb-2/#i-einv-ewb-176), [I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196), [I-EINV-EWB-197](/kb/rules/i-einv-ewb-2/#i-einv-ewb-197), [I-EINV-EWB-198](/kb/rules/i-einv-ewb-2/#i-einv-ewb-198), [I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-200](/kb/rules/i-einv-ewb-2/#i-einv-ewb-200) | e invoice applicability for purchase invoice; validate e invoice applicability |
| GST-R-067 | [I-EINV-EWB-090](/kb/rules/i-einv-ewb-1/#i-einv-ewb-090), [I-EINV-EWB-113](/kb/rules/i-einv-ewb-1/#i-einv-ewb-113), [I-EINV-EWB-115](/kb/rules/i-einv-ewb-1/#i-einv-ewb-115), [I-EINV-EWB-116](/kb/rules/i-einv-ewb-1/#i-einv-ewb-116), [I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201), [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202), [I-EINV-EWB-203](/kb/rules/i-einv-ewb-2/#i-einv-ewb-203), [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426), [I-EINV-EWB-438](/kb/rules/i-einv-ewb-4/#i-einv-ewb-438) | upgrade keeps out of scope invoices out of pending; invoice update after submit |
| GST-R-068 | [I-EINV-EWB-174](/kb/rules/i-einv-ewb-2/#i-einv-ewb-174), [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-177](/kb/rules/i-einv-ewb-2/#i-einv-ewb-177), [I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178), [I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208), [I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368), [I-EINV-EWB-476](/kb/rules/i-einv-ewb-4/#i-einv-ewb-476), [I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479) | einvoice bulk all succeed; einvoice bulk first fails second succeeds |
| GST-R-069 | [I-EINV-EWB-216](/kb/rules/i-einv-ewb-2/#i-einv-ewb-216), [I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217), [I-EINV-EWB-218](/kb/rules/i-einv-ewb-2/#i-einv-ewb-218), [I-EINV-EWB-235](/kb/rules/i-einv-ewb-2/#i-einv-ewb-235), [I-EINV-EWB-286](/kb/rules/i-einv-ewb-3/#i-einv-ewb-286), [I-TXN-245](/kb/rules/i-txn-3/#i-txn-245) | validate transaction; purchase invoice doc no is the bill no |
| GST-R-070 | [I-EINV-EWB-228](/kb/rules/i-einv-ewb-2/#i-einv-ewb-228), [I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229), [I-EINV-EWB-230](/kb/rules/i-einv-ewb-2/#i-einv-ewb-230), [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231), [I-EINV-EWB-232](/kb/rules/i-einv-ewb-2/#i-einv-ewb-232), [I-TXN-239](/kb/rules/i-txn-2/#i-txn-239), [I-TXN-243](/kb/rules/i-txn-3/#i-txn-243), [I-TXN-248](/kb/rules/i-txn-3/#i-txn-248), [I-TXN-253](/kb/rules/i-txn-3/#i-txn-253), [I-TXN-254](/kb/rules/i-txn-3/#i-txn-254), [I-TXN-255](/kb/rules/i-txn-3/#i-txn-255), [I-TXN-256](/kb/rules/i-txn-3/#i-txn-256), [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257) | get address details; request data for foreign transactions |
| GST-R-071 | [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219), [I-EINV-EWB-220](/kb/rules/i-einv-ewb-2/#i-einv-ewb-220), [I-EINV-EWB-221](/kb/rules/i-einv-ewb-2/#i-einv-ewb-221), [I-EINV-EWB-222](/kb/rules/i-einv-ewb-2/#i-einv-ewb-222), [I-EINV-EWB-223](/kb/rules/i-einv-ewb-2/#i-einv-ewb-223), [I-EINV-EWB-224](/kb/rules/i-einv-ewb-2/#i-einv-ewb-224), [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225), [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226), [I-EINV-EWB-227](/kb/rules/i-einv-ewb-2/#i-einv-ewb-227), [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-238](/kb/rules/i-txn-2/#i-txn-238), [I-TXN-239](/kb/rules/i-txn-2/#i-txn-239), [I-TXN-240](/kb/rules/i-txn-2/#i-txn-240), [I-TXN-241](/kb/rules/i-txn-2/#i-txn-241), [I-TXN-246](/kb/rules/i-txn-3/#i-txn-246), [I-TXN-247](/kb/rules/i-txn-3/#i-txn-247), [I-TXN-248](/kb/rules/i-txn-3/#i-txn-248), [I-TXN-249](/kb/rules/i-txn-3/#i-txn-249), [I-TXN-250](/kb/rules/i-txn-3/#i-txn-250), [I-TXN-251](/kb/rules/i-txn-3/#i-txn-251), [I-TXN-252](/kb/rules/i-txn-3/#i-txn-252) | get all item details; progressive item tax amount |
| GST-R-072 | [I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040), [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-237](/kb/rules/i-einv-ewb-2/#i-einv-ewb-237), [I-EINV-EWB-238](/kb/rules/i-einv-ewb-2/#i-einv-ewb-238), [I-EINV-EWB-239](/kb/rules/i-einv-ewb-2/#i-einv-ewb-239), [I-EINV-EWB-240](/kb/rules/i-einv-ewb-2/#i-einv-ewb-240), [I-EINV-EWB-241](/kb/rules/i-einv-ewb-2/#i-einv-ewb-241), [I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242), [I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243), [I-EINV-EWB-244](/kb/rules/i-einv-ewb-2/#i-einv-ewb-244), [I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246), [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247), [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248), [I-EINV-EWB-251](/kb/rules/i-einv-ewb-3/#i-einv-ewb-251), [I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252), [I-EINV-EWB-480](/kb/rules/i-einv-ewb-4/#i-einv-ewb-480) | rcm domestic e invoice workflow; generate e invoice with goods item |
| GST-R-073 | [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364) | slow inflight call is busy; worker is never busy |
| GST-R-074 | [I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032), [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182), [I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-189](/kb/rules/i-einv-ewb-2/#i-einv-ewb-189), [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271), [I-EINV-EWB-388](/kb/rules/i-einv-ewb-4/#i-einv-ewb-388), [I-EINV-EWB-390](/kb/rules/i-einv-ewb-4/#i-einv-ewb-390) | generate e invoice with goods item; server down retries purchase invoice |
| GST-R-075 | [I-EINV-EWB-031](/kb/rules/i-einv-ewb-1/#i-einv-ewb-031), [I-EINV-EWB-180](/kb/rules/i-einv-ewb-2/#i-einv-ewb-180), [I-EINV-EWB-185](/kb/rules/i-einv-ewb-2/#i-einv-ewb-185), [I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186), [I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187), [I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366) | e invoice for duplicate irn; handle duplicate irn response enriched api |
| GST-R-076 | [I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263) | generate e invoice with cancelled shipping gstin enriched; generate e invoice with cancelled shipping gstin standard |
| GST-R-077 | [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182), [I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183), [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184), [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444) | failed e invoice generation; server down retries purchase invoice |
| GST-R-078 | [I-EINV-EWB-190](/kb/rules/i-einv-ewb-2/#i-einv-ewb-190), [I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192), [I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209) | cancel e invoice; irn cancel failure after e waybill cancel is retryable |
| GST-R-079 | [I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201), [I-EINV-EWB-204](/kb/rules/i-einv-ewb-2/#i-einv-ewb-204), [I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205), [I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206), [I-EINV-EWB-213](/kb/rules/i-einv-ewb-2/#i-einv-ewb-213), [I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214), [I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334), [I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367), [I-EINV-EWB-478](/kb/rules/i-einv-ewb-4/#i-einv-ewb-478) | auto cancel e invoice; portal cancel is deferred to after commit |
| GST-R-080 | [I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193), [I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194), [I-EINV-EWB-253](/kb/rules/i-einv-ewb-3/#i-einv-ewb-253) | mark e invoice as generated; mark e invoice as cancelled |
| GST-R-081 | [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337), [I-EINV-EWB-338](/kb/rules/i-einv-ewb-3/#i-einv-ewb-338), [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339), [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340), [I-EINV-EWB-490](/kb/rules/i-einv-ewb-4/#i-einv-ewb-490) | inter state supply returns default threshold; intra state no state config returns default threshold |
| GST-R-082 | [I-EINV-EWB-233](/kb/rules/i-einv-ewb-2/#i-einv-ewb-233), [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303), [I-EINV-EWB-309](/kb/rules/i-einv-ewb-3/#i-einv-ewb-309), [I-EINV-EWB-310](/kb/rules/i-einv-ewb-3/#i-einv-ewb-310), [I-EINV-EWB-311](/kb/rules/i-einv-ewb-3/#i-einv-ewb-311), [I-EINV-EWB-312](/kb/rules/i-einv-ewb-3/#i-einv-ewb-312), [I-EINV-EWB-313](/kb/rules/i-einv-ewb-3/#i-einv-ewb-313), [I-EINV-EWB-403](/kb/rules/i-einv-ewb-4/#i-einv-ewb-403), [I-EINV-EWB-404](/kb/rules/i-einv-ewb-4/#i-einv-ewb-404), [I-EINV-EWB-405](/kb/rules/i-einv-ewb-4/#i-einv-ewb-405) | validate applicability; validate doctype for e waybill |
| GST-R-083 | [I-EINV-EWB-300](/kb/rules/i-einv-ewb-3/#i-einv-ewb-300), [I-EINV-EWB-302](/kb/rules/i-einv-ewb-3/#i-einv-ewb-302), [I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321), [I-EINV-EWB-322](/kb/rules/i-einv-ewb-3/#i-einv-ewb-322), [I-EINV-EWB-323](/kb/rules/i-einv-ewb-3/#i-einv-ewb-323), [I-EINV-EWB-423](/kb/rules/i-einv-ewb-4/#i-einv-ewb-423) | e waybill overseas customer with domestic shipping; e waybill for inter state sales return |
| GST-R-084 | [I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040), [I-EINV-EWB-324](/kb/rules/i-einv-ewb-3/#i-einv-ewb-324), [I-EINV-EWB-325](/kb/rules/i-einv-ewb-3/#i-einv-ewb-325), [I-EINV-EWB-326](/kb/rules/i-einv-ewb-3/#i-einv-ewb-326), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) | is ship to gstin applicable rolls over in ist; e waybill for sez outward invoice |
| GST-R-085 | [I-EINV-EWB-254](/kb/rules/i-einv-ewb-3/#i-einv-ewb-254), [I-EINV-EWB-319](/kb/rules/i-einv-ewb-3/#i-einv-ewb-319), [I-EINV-EWB-320](/kb/rules/i-einv-ewb-3/#i-einv-ewb-320), [I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321), [I-EINV-EWB-331](/kb/rules/i-einv-ewb-3/#i-einv-ewb-331), [I-EINV-EWB-332](/kb/rules/i-einv-ewb-3/#i-einv-ewb-332), [I-EINV-EWB-333](/kb/rules/i-einv-ewb-3/#i-einv-ewb-333), [I-EINV-EWB-481](/kb/rules/i-einv-ewb-4/#i-einv-ewb-481) | get data; e waybill for non taxable items |
| GST-R-086 | [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327), [I-TXN-243](/kb/rules/i-txn-3/#i-txn-243), [I-TXN-244](/kb/rules/i-txn-3/#i-txn-244) | generate e waybill; set transporter details |
| GST-R-087 | [I-EINV-EWB-039](/kb/rules/i-einv-ewb-1/#i-einv-ewb-039), [I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260), [I-EINV-EWB-261](/kb/rules/i-einv-ewb-3/#i-einv-ewb-261), [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263), [I-EINV-EWB-264](/kb/rules/i-einv-ewb-3/#i-einv-ewb-264), [I-EINV-EWB-266](/kb/rules/i-einv-ewb-3/#i-einv-ewb-266), [I-EINV-EWB-267](/kb/rules/i-einv-ewb-3/#i-einv-ewb-267), [I-EINV-EWB-268](/kb/rules/i-einv-ewb-3/#i-einv-ewb-268), [I-EINV-EWB-304](/kb/rules/i-einv-ewb-3/#i-einv-ewb-304) | ui manual already generated raises; auto gen already generated skips silently |
| GST-R-088 | [I-EINV-EWB-080](/kb/rules/i-einv-ewb-1/#i-einv-ewb-080), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269), [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270), [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271), [I-EINV-EWB-283](/kb/rules/i-einv-ewb-3/#i-einv-ewb-283), [I-EINV-EWB-290](/kb/rules/i-einv-ewb-3/#i-einv-ewb-290), [I-EINV-EWB-292](/kb/rules/i-einv-ewb-3/#i-einv-ewb-292), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294), [I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355), [I-EINV-EWB-471](/kb/rules/i-einv-ewb-4/#i-einv-ewb-471) | generate e waybill; mark e waybill as generated |
| GST-R-089 | [I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265), [I-EINV-EWB-285](/kb/rules/i-einv-ewb-3/#i-einv-ewb-285), [I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287), [I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288), [I-EINV-EWB-299](/kb/rules/i-einv-ewb-3/#i-einv-ewb-299) | links the row for this doc; nothing on the portal that day |
| GST-R-090 | [I-EINV-EWB-314](/kb/rules/i-einv-ewb-3/#i-einv-ewb-314), [I-EINV-EWB-427](/kb/rules/i-einv-ewb-4/#i-einv-ewb-427), [I-EINV-EWB-484](/kb/rules/i-einv-ewb-4/#i-einv-ewb-484) | validate if e waybill is set; check e waybill validity |
| GST-R-091 | [I-EINV-EWB-274](/kb/rules/i-einv-ewb-3/#i-einv-ewb-274), [I-EINV-EWB-275](/kb/rules/i-einv-ewb-3/#i-einv-ewb-275), [I-EINV-EWB-306](/kb/rules/i-einv-ewb-3/#i-einv-ewb-306), [I-EINV-EWB-484](/kb/rules/i-einv-ewb-4/#i-einv-ewb-484) | update vehicle info; get update vehicle data |
| GST-R-092 | [I-EINV-EWB-276](/kb/rules/i-einv-ewb-3/#i-einv-ewb-276), [I-EINV-EWB-277](/kb/rules/i-einv-ewb-3/#i-einv-ewb-277), [I-EINV-EWB-307](/kb/rules/i-einv-ewb-3/#i-einv-ewb-307) | update transporter; get update transporter data |
| GST-R-093 | [I-EINV-EWB-278](/kb/rules/i-einv-ewb-3/#i-einv-ewb-278), [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296), [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308), [I-EINV-EWB-316](/kb/rules/i-einv-ewb-3/#i-einv-ewb-316), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449), [I-EINV-EWB-450](/kb/rules/i-einv-ewb-4/#i-einv-ewb-450), [I-EINV-EWB-451](/kb/rules/i-einv-ewb-4/#i-einv-ewb-451), [I-EINV-EWB-452](/kb/rules/i-einv-ewb-4/#i-einv-ewb-452), [I-EINV-EWB-453](/kb/rules/i-einv-ewb-4/#i-einv-ewb-453), [I-EINV-EWB-454](/kb/rules/i-einv-ewb-4/#i-einv-ewb-454), [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455), [I-EINV-EWB-457](/kb/rules/i-einv-ewb-4/#i-einv-ewb-457), [I-EINV-EWB-459](/kb/rules/i-einv-ewb-4/#i-einv-ewb-459), [I-EINV-EWB-460](/kb/rules/i-einv-ewb-4/#i-einv-ewb-460), [I-EINV-EWB-461](/kb/rules/i-einv-ewb-4/#i-einv-ewb-461) | get extend validity data; schedule e waybill for extension |
| GST-R-094 | [I-EINV-EWB-279](/kb/rules/i-einv-ewb-3/#i-einv-ewb-279), [I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280), [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-485](/kb/rules/i-einv-ewb-4/#i-einv-ewb-485) | schedule e waybill for extension |
| GST-R-095 | [I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-272](/kb/rules/i-einv-ewb-3/#i-einv-ewb-272), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273), [I-EINV-EWB-289](/kb/rules/i-einv-ewb-3/#i-einv-ewb-289), [I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305), [I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336) | cancel e waybill; mark e waybill as cancelled |
| GST-R-096 | [I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334), [I-EINV-EWB-335](/kb/rules/i-einv-ewb-3/#i-einv-ewb-335), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336), [I-EINV-EWB-486](/kb/rules/i-einv-ewb-4/#i-einv-ewb-486) | no auto cancel when setting disabled; auto cancel e waybill on dn cancel |
| GST-R-097 | [I-EINV-EWB-096](/kb/rules/i-einv-ewb-1/#i-einv-ewb-096), [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364) | server down retries purchase invoice; gst error retry enabled |
| GST-R-098 | [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-255](/kb/rules/i-einv-ewb-3/#i-einv-ewb-255), [I-EINV-EWB-256](/kb/rules/i-einv-ewb-3/#i-einv-ewb-256), [I-EINV-EWB-257](/kb/rules/i-einv-ewb-3/#i-einv-ewb-257), [I-EINV-EWB-259](/kb/rules/i-einv-ewb-3/#i-einv-ewb-259), [I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489) | einvoice bulk all succeed; einvoice bulk first fails second succeeds |
| GST-R-099 | [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), [I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126), [I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127), [I-EINV-EWB-128](/kb/rules/i-einv-ewb-1/#i-einv-ewb-128), [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165), [I-EINV-EWB-372](/kb/rules/i-einv-ewb-4/#i-einv-ewb-372), [I-EINV-EWB-373](/kb/rules/i-einv-ewb-4/#i-einv-ewb-373), [I-EINV-EWB-374](/kb/rules/i-einv-ewb-4/#i-einv-ewb-374), [I-EINV-EWB-468](/kb/rules/i-einv-ewb-4/#i-einv-ewb-468) | validate gst transporter id |
| GST-R-100 | [I-EINV-EWB-088](/kb/rules/i-einv-ewb-1/#i-einv-ewb-088), [I-EINV-EWB-089](/kb/rules/i-einv-ewb-1/#i-einv-ewb-089), [I-EINV-EWB-091](/kb/rules/i-einv-ewb-1/#i-einv-ewb-091), [I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093), [I-EINV-EWB-095](/kb/rules/i-einv-ewb-1/#i-einv-ewb-095), [I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101), [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102), [I-EINV-EWB-105](/kb/rules/i-einv-ewb-1/#i-einv-ewb-105), [I-EINV-EWB-106](/kb/rules/i-einv-ewb-1/#i-einv-ewb-106), [I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150), [I-EINV-EWB-400](/kb/rules/i-einv-ewb-4/#i-einv-ewb-400) | auto reconciliation keeps gst login till api access ends; validate e invoice applicability date |
