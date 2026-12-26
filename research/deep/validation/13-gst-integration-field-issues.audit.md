# GST integration field issues audit

**26 December 2026** · 75 claims · 41 source pages and documents

## Verdicts by input reason

| Verdict | sample_semantic_check |
|---|---:|
| confirmed | 70 |
| confirmed_alt_source | 0 |
| quote_missing | 0 |
| claim_overstated | 5 |
| wrong | 0 |
| outdated | 0 |
| unreachable | 0 |
| **Total** | **75** |

All 75 quotations were located, allowing for list numbering, table reading order and typography. The [indexed GSTR-9C manual](https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf#page=13) was the same document. No substitute sources were needed.

The audit includes each row’s value and effective date. A reported error establishes that a source describes that incident or code. A general rule needs support for its full scope. For 13-176, the quotation literally supports the threshold in the message, but the governing rule differs. Current production behavior remains unknown for closed reports [13-046](https://github.com/resilient-tech/india-compliance/issues/3253) and [13-051](https://github.com/resilient-tech/india-compliance/issues/3730). Vendor capabilities reflect published documentation. No live filings or authenticated API calls were made.

## Claims requiring correction

| Source | Claim | Verdict | Correction |
|---|---|---|---|
| [13-026](https://help.tallysolutions.com/valid-distance-for-same-pincode/) | Reported issue — Identical endpoint PINs produce disallowed zero distance  | claim_overstated | TallyPrime reports a rejection when matching PINs yield zero distance. Enter the actual distance for same-PIN movements. Tally documents 1–100 km, and NIC’s direct e-way bill API allows up to 300 km for Line Sales. |
| [13-041](https://help.tallysolutions.com/multiple-vouchers-errors/#update-part-b-not-applicable) | Reported issue — Bulk Part B change unavailable  | claim_overstated | TallyPrime can reject multi-selection for Part B in the Voucher Register. Use the e-Way Bill Register to select eligible transactions and update Part B with F7. |
| [13-176](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | 283 — At least 5Cr turnover requires six or more HSN digits  | claim_overstated | E-way bill error 283 says ₹5 crore and above. For B2B and export HSN reporting, the six-digit minimum applies above ₹5 crore of preceding-year aggregate turnover. Exactly ₹5 crore falls in the four-digit band under Notification 78/2020. |
| [13-291](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | Excel preparation can be deferred above the record cutoff. (&lt;500 immediate, &gt;500 delayed) | claim_overstated | For GSTR-1’s e-invoice Excel download, zero records trigger a message, 1–499 download immediately and more than 500 require preparation. The FAQ leaves exactly 500 unspecified. |
| [13-331](https://docs.ewaybillgst.gov.in/html/faq_new.html) | Generator or assigned transporter can update the vehicle number.  | claim_overstated | For a valid e-way bill eligible for vehicle updates, the current assigned transporter can change the vehicle number. The generator can do so when no transporter is assigned. Gold e-way bills exclude vehicle updates. |

## Most consequential problems

1. **HSN precision at exactly ₹5 crore affects invoice acceptance (13-176).** Keep the text of error 283 for diagnostics. Apply the preceding-year turnover bands in [Notification 78/2020](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf) and the B2B and export scope in [NIC’s advisory](https://docs.ewaybillgst.gov.in/Documents/EWB-HSN-Advisory.pdf). Test equality separately because the [API error list](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) disagrees with the notification.
2. **Vehicle updates require assignment checks (13-331, 13-041).** Use the [Part B API permissions](https://docs.ewaybillgst.gov.in/apidocs/version1.03/vehicle-number-update.html) and check the latest assignment. [NIC error 811](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) rules out Gold vehicle updates. Tally’s [November workflow](https://help.tallysolutions.com/update-e-way-bill-part-b-online/) supports updating multiple eligible transactions. A restriction in one screen should not disable bulk work throughout the product.
3. **Identical PINs can still require travel (13-026).** Ask for actual distance. The [direct generation API](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) allows a higher maximum for Line Sales than the [IRN route](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) documents.
4. **The Excel cutoff has gaps (13-291).** Handle the [portal’s no-data response](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) separately. At exactly 500 records, accept either a download or a preparation message.

### Confirmed claims that need implementation safeguards

- **13-071, 13-091 and 13-266.** [IRIS’s error table and 22 December release](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) allow flagged intra-state IGST in eligible cases and require supplier URP on RCMDOM and RCMIMP self-invoices. Those self-invoices disallow the intra-state IGST flag. The [implementation advisory](https://cgstcustvmzone.gov.in/subject-advisory-on-implementation-of-e-invoicing-for-rcm-domestic-supplies-rcmdom-and-import-of-services-rcmimp-with-effect-from-1st-january-2027-2/) permits voluntary production use from 15–31 December 2026 before the 1 January 2027 requirement for covered taxpayers.
- **13-001 and 13-246.** For AATO of ₹10 crore or more, count the document date as day one. [GSTN’s worked example](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf) makes 30 April the last reporting date for a document dated 1 April. Include credit and debit notes requiring IRNs.
- **13-256 and 13-261.** [GSTN’s Metro Rail announcement](https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf) distinguishes web production from API sandbox access. Verify API deployment before enabling it. Preserve existing identifier lengths while accommodating the [proposed 14-digit and 11-digit formats](https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf). The [November release notes](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) identify sandbox availability.
- **13-301 and 13-341.** Treat the 14th as the scheduled quarterly GSTR-2B date. [GSTN’s IMS guidance](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531283_299%20Important%20advisory%20on%20GSTR%202B%20and%20IMS.pdf) requires a pending prior GSTR-3B to be filed before on-demand computation. The [IFF FAQ](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) allows filing already submitted details after the 13th.
