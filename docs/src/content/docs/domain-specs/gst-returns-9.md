---
title: "GST returns (part 9): settings, India, decisions and open questions"
description: "Settings, architecture-neutral requirements, Indian practice and gaps, user pain points, behaviour not to copy and open questions."
sidebar:
  order: 103
---

## 6. Settings

| Setting | Values, default | Effect | Rules |
|---|---|---|---|
| enable_api (with api_secret or site secret) | off in metadata, on after install | Gate for all portal calls | [I-REST-076](/kb/rules/i-rest-1/#i-rest-076), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061), [I-GSTR1-174](/kb/rules/i-gstr1-2/#i-gstr1-174) |
| enable_gstr_1_api | on after install | GSTR-1 portal calls, with per-registration credentials | [I-GSTR1-105](/kb/rules/i-gstr1-1/#i-gstr1-105), [I-GSTR1-207](/kb/rules/i-gstr1-2/#i-gstr1-207), [I-GSTR1-211](/kb/rules/i-gstr1-2/#i-gstr1-211), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| sandbox_mode | off; developer install on | Blocks live calls | [I-GSTR1-122](/kb/rules/i-gstr1-2/#i-gstr1-122), [I-GSTR2-RECO-188](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-188), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| credentials table | rows per GSTIN and service | Registration eligibility | [I-GSTR2-RECO-198](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-198), [I-GSTR1-256](/kb/rules/i-gstr1-3/#i-gstr1-256) |
| compare_unfiled_data | on after install | Compare unfiled data before filing | [I-GSTR1-106](/kb/rules/i-gstr1-1/#i-gstr1-106), [I-GSTR1-107](/kb/rules/i-gstr1-1/#i-gstr1-107), [I-GSTR1-142](/kb/rules/i-gstr1-2/#i-gstr1-142), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| restrict_changes_after_gstr_1, role_allowed_to_modify | freeze on after install | Block document changes in filed periods | [I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| keep_gst_login_till_api_access_ends | on after install; forced on by auto reconciliation | Session renewal | [I-GSTR1-125](/kb/rules/i-gstr1-2/#i-gstr1-125), [I-GSTR2-RECO-197](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-197) |
| gstr1_download_sections (user default) | section list | Download dialogs | [I-GSTR1-230](/kb/rules/i-gstr1-2/#i-gstr1-230) |
| enable_auto_reconciliation | off in metadata, on after install | Scheduled download and reconcile | [I-GSTR2-RECO-197](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-197), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| reconcile_on_(weekday) | Tuesday and Friday on | Days it runs | [I-GSTR2-RECO-197](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-197) |
| inward_supply_period | 2 months | Download window | [I-GSTR2-RECO-196](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-196) |
| enable_sales_through_ecommerce_operators | off | Operator sections | [I-GSTR1-024](/kb/rules/i-gstr1-1/#i-gstr1-024), [I-RPT-085](/kb/rules/i-rpt-1/#i-rpt-085), [I-RPT-097](/kb/rules/i-rpt-1/#i-rpt-097) |
| enable_reverse_charge_in_sales, enable_overseas_transactions | off | Columns and categories | [I-RPT-099](/kb/rules/i-rpt-1/#i-rpt-099), [I-REST-196](/kb/rules/i-rest-2/#i-rest-196) |
| gst_accounts | per company and account type | Tax accounts for all derivations | [I-GSTR1-047](/kb/rules/i-gstr1-1/#i-gstr1-047), [I-GSTR3B-ISD-346](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-346), [I-RPT-031](/kb/rules/i-rpt-1/#i-rpt-031) |
| gst_uom_map | empty | Unit codes | [I-GSTR1-021](/kb/rules/i-gstr1-1/#i-gstr1-021), [I-GSTR3B-ISD-234](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-234), [I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063) |
| auto_create_isd_recipient_invoice | 1 | Companion receipt | [I-GSTR3B-ISD-129](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-129) |
| distribute_expense_with_isd_credit | on after install; metadata default disputed (see open questions) | Distribute expense | [I-GSTR3B-ISD-083](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-083), [I-GSTR3B-ISD-172](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-172), [I-REST-213](/kb/rules/i-rest-2/#i-rest-213), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| validate_gstin_status, gstin_status_refresh_interval | off, 30 days | Registration status checks | [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061), [I-REST-197](/kb/rules/i-rest-2/#i-rest-197) |
| autofill_party_info, archive_party_info_days | on after install, 7 | Lookup and cache | [I-REST-061](/kb/rules/i-rest-1/#i-rest-061), [I-REST-076](/kb/rules/i-rest-1/#i-rest-076) |
| round_off_gst_values | off | Whole-rupee tax | [I-GSTR3B-ISD-345](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-345), [I-REST-201](/kb/rules/i-rest-2/#i-rest-201) |
| company default_customs_expense_account, default_customs_payable_account | none | Bill of entry accounts | [I-GSTR3B-ISD-023](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-023) |
| company default_gst_expense_account | none | Ineligible and unregistered tax | [I-GSTR3B-ISD-039](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-039), [I-GSTR3B-ISD-091](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-091) |
| company default_isd_provisional_account | none | ISD clearing | [I-GSTR3B-ISD-086](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-086), [I-GSTR3B-ISD-115](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-115) |
| report enqueue_report, filter_by | off, ITC Claim Period | GSTR-3B generation | [I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198), [I-GSTR3B-ISD-203](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-203) |
| rounding_method (system) | legacy banker's, banker's, commercial | All rounding | [I-GSTR1-006](/kb/rules/i-gstr1-1/#i-gstr1-006), [I-GSTR3B-ISD-360](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-360) |
| currency_precision (system) | 2 when unset | Residual rounding | [I-GSTR1-049](/kb/rules/i-gstr1-1/#i-gstr1-049), [I-GSTR1-226](/kb/rules/i-gstr1-2/#i-gstr1-226) |
| check_supplier_invoice_uniqueness | accounts setting | Copying bill numbers | [I-GSTR2-RECO-125](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-125) |
| delete_linked_ledger_entries, enable_immutable_ledger | off | Ledger deletion and reversal dating | [I-GSTR3B-ISD-041](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-041), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367) |
| use_legacy_budget_controller, merge_similar_account_heads | accounts settings | Posting of return journals | [I-GSTR1-249](/kb/rules/i-gstr1-3/#i-gstr1-249), [I-GSTR3B-ISD-365](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-365) |
| enable_audit_trail | off; cannot be switched off once on | Protects history | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003) |

## 7. Architecture-neutral requirements

- Architecture-neutral requirement: allocation of rounding must follow one deterministic order so totals reconcile ([I-GSTR1-226](/kb/rules/i-gstr1-2/#i-gstr1-226), [I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090)).
- Architecture-neutral requirement: match candidates must be processed in a defined order with a tie-break ([I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146)).
- Architecture-neutral requirement: one active upload, save or reset per registration and period, enforced atomically ([I-GSTR2-RECO-109](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-109), [I-GSTR2-RECO-113](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-113)).
- Architecture-neutral requirement: downloads and uploads are retryable; an upsert by identity must be protected against concurrent insert ([I-GSTR2-RECO-010](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-010), [I-GSTR2-RECO-011](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-011)).
- Architecture-neutral requirement: stored portal data must be replaced atomically and dependent summaries and exports invalidated ([I-GSTR3B-ISD-274](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-274), [I-GSTR3B-ISD-293](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-293)).
- Architecture-neutral requirement: jobs start only after the data they need is committed ([I-GSTR3B-ISD-124](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-124), [I-GSTR3B-ISD-271](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-271)).
- Architecture-neutral requirement: quantity pending on a purchase and the distributed percentage must be maintained under lock ([I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030), [I-GSTR3B-ISD-145](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-145)).
- Architecture-neutral requirement: a voucher posts completely or not at all; cancellation reverses, never edits, under an immutable ledger ([I-GSTR3B-ISD-395](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-395), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367)).
- Architecture-neutral requirement: every decision, manual mark and bulk write is attributable and auditable ([I-GSTR2-RECO-033](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-033), [I-REST-012](/kb/rules/i-rest-1/#i-rest-012)).
- Design decision: a filed return must keep an immutable copy of what was filed, separate from the regenerable view, because later edits change a re-derived report ([I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202)).

## 8. India

Everything above is [India]. Research below is real-world practice, not knowledge-base behaviour.

| Practice (claim) | Gap or check against the rules |
|---|---|
| From the July 2025 return outward liability in 3B is auto-populated and not editable; corrections go through GSTR-1A (claim 01-157) | The 3B report here derives liability from books ([I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236)); no rule describes GSTR-1A or a comparison with the portal's figures |
| GSTR-1A may amend once, before 3B (claim 01-149, claim 13-295) | Not supported |
| No action in IMS is deemed acceptance when 2B is generated (claim 13-303) | Local No Action is stored as such ([I-GSTR2-RECO-100](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-100)); show the consequence |
| Pending is limited to the 3B due date of the 2B period plus one tax period (claim 13-308, claim 01-349) | No expiry in the rules ([I-GSTR2-RECO-224](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-224) only suggests pending) |
| Changes to IMS actions after the 2B draft need recomputation (claim 13-304) | Regeneration exists ([I-GSTR3B-ISD-247](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-247)) but is user driven |
| Reduced-credit declaration on acceptance (claim 13-309) | Supported with clamps ([I-GSTR2-RECO-095](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-095)) |
| 3B table 4: reversals in 4(B), reclaims disclosed in 4(D) (claim 01-154, claim 01-198) | Matches the classes ([I-GSTR3B-ISD-211](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-211), [I-GSTR3B-ISD-232](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-232)) |
| Large interstate B2C threshold above 1 lakh (claim 01-151) | Matches ([I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092)) |
| HSN table split B2B and B2C from May 2025 (claim 13-292, claim 01-031) | Matches the split date ([I-REST-183](/kb/rules/i-rest-2/#i-rest-183)); portal blocks manual HSN (claim 13-382) |
| Document series table mandatory when supplies exist (claim 01-258) | See part 2 |
| ISD must distribute credit of the month in that month and allocate shared credit by turnover of attributable recipients (claim 01-176) | Turnover ratios are entered per distribution ([I-GSTR3B-ISD-072](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-072)); no attribution of single-beneficiary credit, no GSTR-6 filing rule read |
| ITC-04 is half-yearly above 5 crore turnover, else annual (claim 01-193) | The export also offers quarterly codes ([I-GSTR3B-ISD-256](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-256)); validate the period against turnover |
| Reversal for unpaid suppliers after 180 days and for suppliers who did not file 3B (claim 01-225, claim 01-227) | Only journal entries capture reversals ([I-GSTR3B-ISD-225](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-225)); nothing computes them; no rule read computes the rules 42 and 43 apportionment either |
| 3B filing needs ledger offset and asynchronous save (claim 13-421, claim 13-422) | No 3B filing, offset or payment in the rules read |

## 9. What competing products do and user pain points

The research records vendor behaviour, not a product comparison.

- Vendors support liability calculation, saving, offset and 3B filing through OTP (claim 13-311).
- Plan budgets must cover 2B, IMS and 2A calls separately, and GSTR-1 preparation can need repeated completion checks (claim 13-354, claim 13-355).
- Offline GSTR-1 upload has a line ceiling (claim 13-356).
- Editing an imported e-invoice record in GSTR-1 clears its source and IRN (claim 13-289).
- Duplicate document series or duplicate invoices fail return validation (claim 13-402).

## 10. Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Quarter-end partition moves records absent from earlier months | Loses expected rows | [I-GSTR1-053](/kb/rules/i-gstr1-1/#i-gstr1-053) |
| Reverse-charge journal ignores company, GSTIN or accounts in places | Wrong posting | [I-GSTR1-184](/kb/rules/i-gstr1-2/#i-gstr1-184) |
| Invalidation misses the quarter's closing log | Stale data | [I-GSTR1-282](/kb/rules/i-gstr1-3/#i-gstr1-282) |
| Failed queued download is polled again | Endless retry | [I-GSTR1-311](/kb/rules/i-gstr1-3/#i-gstr1-311) |
| Server ignores the rounding remark; unticked confirmation accepted | Control not enforced | [I-GSTR1-186](/kb/rules/i-gstr1-2/#i-gstr1-186), [I-GSTR1-238](/kb/rules/i-gstr1-2/#i-gstr1-238) |
| Identity search omits recipient GSTIN and acknowledgement updates across recipients | Cross-registration effects | [I-GSTR2-RECO-011](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-011), [I-GSTR2-RECO-014](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-014) |
| IMS save empties queued or missing categories | Deletes data not answered | [I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285) |
| 2B rejected-list deletion not limited to leftovers | Deletes wrong rows | [I-GSTR2-RECO-067](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-067) |
| Regeneration wait ends at first in-progress answer | False result | [I-REST-192](/kb/rules/i-rest-2/#i-rest-192), [I-GSTR2-RECO-255](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-255) |
| Regenerate and status endpoints check a caller-named permission | Authorisation gap | [I-GSTR2-RECO-289](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-289) |
| Manual link checks no company, amount or submission; accept and ignore have no server checks | Integrity | [I-GSTR2-RECO-118](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-118), [I-GSTR2-RECO-100](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-100) |
| Claim month rewrite overrides user choices and touches cancelled documents | Silent change | [I-GSTR2-RECO-290](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-290) |
| Credit-note declaration shortcuts declare nil | Wrong reversal | [I-GSTR2-RECO-270](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-270) |
| Supplier attachment is a public file | Data exposure | [I-GSTR2-RECO-281](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-281) |
| Bill line membership not paired to its row, repeated lines can exceed pending | Over-consumption | [I-GSTR3B-ISD-014](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-014), [I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030) |
| Payment journal for a fully paid bill, or with no bank account | Invalid entry | [I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042) |
| Landed cost fails for unbilled lines and apportions duty for every receipt | Failure, double counting | [I-GSTR3B-ISD-045](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-045), [I-GSTR3B-ISD-047](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-047), [I-GSTR3B-ISD-048](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-048) |
| Receipt tolerance of 0.01 in binary floating point | Random refusals | [I-GSTR3B-ISD-171](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-171) |
| Duplicate tax types each take the full amount | Over-posting | [I-GSTR3B-ISD-388](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-388) |
| Purchase lines omitted by item code pass the integrity check | Under-distribution | [I-GSTR3B-ISD-142](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-142) |
| Cancellation leaves turnover record; bulk turnover filed one year earlier | Wrong ratios | [I-GSTR3B-ISD-128](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-128), [I-GSTR3B-ISD-390](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-390) |
| Turnover endpoint does not check the company argument | Exposure | [I-GSTR3B-ISD-117](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-117) |
| ITC-04 export checks only type-level right and aborts on a missing date | Exposure, fragility | [I-GSTR3B-ISD-255](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-255), [I-GSTR3B-ISD-389](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-389) |
| Export job deduplicated without the user | Second user gets no file | [I-GSTR3B-ISD-279](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-279) |
| Style dictionaries shared across exports | Leaks between files | [I-GSTR3B-ISD-375](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-375) |
| HSN summary reads a cess key the inward query does not supply | Inward cess shown as zero | [I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108) |
| Summary report caches metadata changes before user confirms | Site-wide write on read | [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) |

## 11. Open questions

- Which record wins when identity or predecessor filters match several records, and which candidate wins among equal matches ([I-GSTR2-RECO-010](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-010), [I-GSTR2-RECO-016](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-016), [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146))?
- Which fuzzy-scorer version and default must be matched at borderline values ([I-GSTR2-RECO-150](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-150))?
- Is the portal error report for notes the same shape as for invoices ([I-GSTR2-RECO-087](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-087))? Does every empty 2B include a document map ([I-GSTR2-RECO-049](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-049))? Do amended 2A distributions carry originals ([I-GSTR2-RECO-288](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-288))?
- distribute_expense_with_isd_credit: one rule says it has no default, so off; others say it defaults on; installation switches it on ([I-GSTR3B-ISD-172](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-172), [I-REST-213](/kb/rules/i-rest-2/#i-rest-213), [I-REST-219](/kb/rules/i-rest-2/#i-rest-219), [I-REST-061](/kb/rules/i-rest-1/#i-rest-061)).
- Server and browser legacy rounding treat negative exact halves differently ([I-GSTR3B-ISD-361](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-361), [I-REST-202](/kb/rules/i-rest-2/#i-rest-202)). Which governs a signed credit-note figure?
- How does a quarter label parse in the GSTR-1 date construction ([I-GSTR1-020](/kb/rules/i-gstr1-1/#i-gstr1-020))? Are the split HSN categories meant to inherit filters ([I-GSTR1-277](/kb/rules/i-gstr1-3/#i-gstr1-277))? Which values can the portal send for a non-nil summary ([I-GSTR1-116](/kb/rules/i-gstr1-1/#i-gstr1-116))?
- Can a purchase line without item code be distributed ([I-GSTR3B-ISD-142](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-142))? Is a constant job-work nature intended ([I-GSTR3B-ISD-259](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-259))?
- Is inward cess meant to appear in the inward HSN summary ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108))? Which reference amount survives a multi-reference advance in summary mode ([I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034))?
- The IMS declaration rule for credit notes: is zero intended ([I-GSTR2-RECO-270](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-270))?

## Not covered

- Packages I-RPT and I-REST: only return-related rules are cited; withholding, depreciation, C-Form, account enrolment, payments and generic utilities are outside this page (listed in the notes file).
- Transaction tax determination, e-invoice and e-way bill are on the GST transactions page.
- GSTR-9, GSTR-6 filing, GSTR-3B filing and payment, GSTR-1A: no rules read describe them.
