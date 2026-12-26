# GST integration and field issues in India

## Summary

**Evidence cut-off 26 December 2026.** Read alongside ledger 01 for the underlying law. This chapter covers interface behaviour and recovery. Each 13-series reference resolves to a row in [the evidence ledger](claims/13-gst-integration-field-issues.jsonl). A field report establishes that a problem was described, without establishing frequency or persistence in a current release.

- Treat registration, transport and filing as separate outcomes. An IRN can survive failed waybill generation, and a return can have business errors under HTTP 200 (13-226, 13-279).
- Preserve the submitted identity. Reusing a cancelled invoice key is barred, case changes collapse, and another IRP may already have registered the invoice (13-414, 13-361–362, 13-125).
- Reconcile by registration and period as well as invoice. One developer describes a valid file rejected because the form supplied a different GSTIN and another period label preventing matches (13-047, 13-062).
- Keep portal sign-in, taxpayer API sessions and filing OTPs separate. Different clocks apply (13-200, 13-206, 13-209–210, 13-245, 13-388).
- A transfer to GSTR-1 can lose its visible IRN on edit. Preserve the earlier record and compare tax amounts before accepting the edited version (13-288–290).
- Separate the notified invoice format from the JSON accepted by each endpoint. NIC specifies 1.1 while the Gazette changes INV-01 to 1.2 on 1 January 2027 (13-392, 13-403).
- The January RCM change has Gazette support. The longer waybill numbers are described as proposed in the dated advisory and available in sandbox in release notes (13-404, 13-260–261, 13-257).

## Findings

### 1. Who gets access, on what terms?

| Route | Verified behaviour | Implementation decision |
|---|---|---|
| Direct waybill | NIC describes roughly 10,000 monthly transactions per GSTIN, up to three Indian static IPs and a test summary. Same-PAN locations can share a client pair with distinct users (13-195–198). | Store client and taxpayer secrets separately. Record approval and environment for each account. |
| Provider waybill | Select the GSP in Registration and create credentials (13-199). Missing association is a reported failure (13-030). | Check enrolment before suggesting a password reset. |
| Invoice | The dated matrix names six IRPs (13-194). IRIS distinguishes ASP, GSP and ERP intermediaries. Sandbox registration, test cases and production approval are separate. Indian IP and signatory OTP constraints are provider-specific (13-267–269). | Build a capability record for each IRP. Use the historical matrix only to identify candidates. |
| Returns | An ASP can use a GSP (13-270). The Sandbox provider requires a taxpayer token and an application key for status (13-338). | Request taxpayer authorization under the intended registration. Avoid sharing tokens between clients. |
| Costs | Core IRP reporting and IRN generation are free. Extras can carry charges (13-192–193). India Compliance meters requests and counts detail fetches and completion checks (13-350–355). | Estimate the full request sequence, including reconciliation. |

### 2. How should authentication and retries work?

| Adapter | Establish and renew | Recovery rule proposed for this product |
|---|---|---|
| NIC invoice | POST `/v1.04/auth` with client_id, client_secret and Gstin. Encode credentials in Base64 before public-key encryption. AppKey protects Sek. Read TokenExpiry. Repeat login normally returns the same token. ForceRefreshAccessToken is time-limited (13-200–205, 13-323). | Serialize renewal per account. Do not advance local expiry on a cache hit. |
| NIC waybill | Encode credentials then use the waybill public key. NIC describes app_key as a random identifier and uses it for SEK encryption. Renew on expiry (13-206–208, 13-324). | Use separate serialization tests for the two key descriptions. Limit portability to explicitly supported routes (13-365). |
| Returns through Sandbox | Portal username and GSTIN initiate OTP. The verified taxpayer token goes in authorization, alongside x-api-key. Filing uses signatory PAN and EVC OTP (13-276, 13-338, 13-280). | Keep authorization and signature prompts distinct. Scrub query strings before logging. |
| Throttling | Sandbox documents rate-based 429 and increasing waits. An India Compliance issue reports 429 with GEN5005 for an account limit (13-271–272, 13-051). | Back off for rate pressure. Hold an exhausted plan for operator intervention. On ambiguous write results reconcile before dispatching again. |

**Unknown outcome procedure.** Persist a request fingerprint and attempt record. If registration times out, freeze that document key, use the original route and look up doctype, docnum and docdate. Compare returned contents against the submitted snapshot. Resolve an exact match as recovered, quarantine any difference and escalate an inconclusive lookup. If an IRN exists but transport failed, enqueue only the missing leg. This is a proposed procedure derived from 13-327, 13-342, 13-414, 13-416, 13-226 and 13-125.

### 3. What goes on the invoice wire?

| Checkpoint | Behaviour evidenced for December |
|---|---|
| Schema | Version 1.1. Required blocks include TranDtls, DocDtls, SellerDtls, BuyerDtls, ItemList and ValDtls. Sample transaction attributes include SupTyp, RegRev, EcmGstin and IgstOnIntra (13-392, 13-275, 13-211). |
| Lines | Require SlNo, IsServc, HsnCd, UnitPrice, TotAmt, AssAmt, GstRt and TotItemVal. Quantity and UQC depend on goods versus service. Check duplicate numeric line IDs (13-385, 13-214–215). |
| Identity | Preserve original case and a comparison key in uppercase. Check leading characters separately from the return number character set. Derive year from invoice date (13-361–362, 13-329, 13-411, 13-413). |
| Response | Persist AckNo, AckDt, Irn, SignedInvoice and SignedQRCode. Use the recipient-based rule for RCM where applicable (13-325–326, 13-254). |
| Totals | Validate AssAmt against gross less discount, then aggregate lines. Apply invoice discount, charges and round-off at header. Test the two published tolerances below. Retain a separate bookkeeping delta even for an accepted payload (13-083, 13-217–221). |
| Exceptions | Check note-specific validation, RCM or EXPWP tax inclusion, zero IGST on EXPWOP or SEZWOP, and notified RSP exceptions before enforcing the ordinary arithmetic errors (13-216, 13-222–223, 13-252). |
| Foreign and SEZ | IRP treats exports and SEZ as interstate. Direct export expects recipient PIN 999999 and export expects URP. Provide port as ship-to when requesting the export waybill with the IRN (13-212, 13-227, codes 2248 and 2275 below). |
| Consumer | Keep B2C out of IRN requests and assess dynamic QR separately under the circular's turnover test (13-410, 13-273). |
| Deadline and voiding | Apply the IRP age test to credit and debit notes as well as invoices. Resolve active transport before cancellation. A cancelled key cannot be reused (13-246–247, 13-224, 13-414). |

**RCM transition.** December voluntary handling uses a minimum production document date of 15 December. NIC assigns registration to the recipient. Use URP for supplier and the login GSTIN as buyer. IRIS requires reverse charge Y and excludes IGST-on-intra. RCMDOM excludes supplier states 96 and 97. RCMIMP requires those alternatives, service, IGST and buyer-state POS. Check foreign ItemList.OrgCntry consistently across import lines. For domestic rows the field may be absent or India (13-254, 13-258–259, 13-262–266). See the separate 2027 table for scope and the version transition.

### 4. How should dispatch and changes be represented?

1. Model a slip separately. Require transporterId and leave transDocNo, transMode and vehicleNo blank for Part A. Apply the vehicle exception only after checking the route (13-231, 13-395).
2. Capture first Part B time as a validity anchor. Later edits leave that anchor unchanged. Generator or assigned transporter can update the vehicle. Transporter reassignment belongs to the current transporter, or generator when unassigned, on an active unexpired bill (13-233–234, 13-331, 13-363–364).
3. Consolidate per vehicle and retain constituent expiry times. There is no independent consolidated validity (13-240, 13-332). Check extension, verification and rejection separately (13-238–241).
4. Distinguish unknown PIN, wrong state, and missing route. The waybill master can accept an absent PIN through a postal prefix check. A missing distance can still produce a bill with an alert. Keep the returned destination code separately because Other Country can be normalized (13-396–398).
5. Check the route before using a new mode. The Metro Rail update names the mode, while the deployment advisory separates web production from API sandbox (13-256, 13-242). For rail, validate the RR prefix against the railway system (13-251).
6. Treat non-filing as a registration state. Check successive return periods before resuming dispatch. The FAQ uses consecutive returns while a vendor message refers to months (13-393–394, 13-039).

### 5. What must a returns connector observe?

| Operation | Contract or portal behaviour |
|---|---|
| GSTR-1 save | Store both reference_id and transaction_id. Query status with year, month and reference_id. Parse business errors before requesting a filing summary (13-277–279, 13-420). |
| Sections | Use the mapping below. Keep invoice series and note series. An issued note may cover several originals. Validate summaries separately from invoice entry (13-284, 13-287, 13-292–294). |
| IRP comparison | Match local books to registration responses and GSTR-1 downloads. Keep an explicit state for records visible only in Excel after filing. Treat an edited blank IRN as a reconciliation lead (13-288–291). |
| IFF | Distinguish saved, submitted and filed. The first two months have a save deadline. A saved record can reach 2A before filing reaches 2B. Review the conflicting late-filing answers below (13-286, 13-316–318, 13-333, 13-341). |
| Amendments | Check draft state, period, previous-year cutoff and same-period 1A eligibility independently. A 1A change can update supplier 3B before recipient 2B (13-401, 13-295–298). |
| Inward | Download 2A JSON or Excel. For Sandbox 2B, GET the year/month document, POST regeneration and use the separate GET status path. Inspect both status layers (13-299–302, 13-423–426). |
| IMS | Preserve no action separately from active acceptance. Track rejection and pending remarks, ordinary pending expiry and the special credit-note window. Record the recipient’s prior reversal and reduction decision. Ineligible and RCM bypasses need separate reconciliation (13-303–310, 13-335, 13-389, 13-399–400). |
| 3B | Snapshot 1, 1A and IFF liability sources, ITC reclaim and RCM balances separately. Poll after save and offset. Confirm offset before filing. Do not silently carry a negative prefill into a different ledger (13-311–313, 13-320, 13-336–340, 13-358, 13-421–422). |
| Annual and job work | Check portal signing options for 9 and ITC-04. For 9C, distinguish the JSON upload from supporting documents and the proceed-to-file condition (13-314–315, 13-321–322, 13-334). |

**IMS processing example.** On Sandbox, record the proposed decision and the prior state. After a save or reset, retain reference_id and poll the status call. Keep P in processing. On S, reconcile affected invoices, request the required 2B recomputation and record its separate result. A reset restores no action, which can later become deemed acceptance. A supplier should also check added-back liabilities after rejection (13-303–304, 13-424–426, 13-441–444).

### 6. Lookup surfaces and operation details

The following index distinguishes provider routes from portal behaviour. Endpoint fragments apply only to the linked implementation. “Public” describes the data sought and does not establish anonymous API access.

| Evidence | Surface | Finding |
|---|---|---|
| [13-428](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | developer.sandbox.co.in | Sandbox authentication exchanges API key and secret for a JWT access token. |
| [13-429](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | developer.sandbox.co.in | Track GST Returns takes GSTIN in body and financial_year in query. Optional gstr filters the response. |
| [13-430](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | developer.sandbox.co.in | Search GSTIN by PAN takes PAN in the body and state_code in query. |
| [13-431](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | developer.sandbox.co.in | Changed GSTINs use two-digit state_code, DD-MM-YYYY and optional page. |
| [13-432](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | developer.sandbox.co.in | x-accept-cache allows cached results when acceptable. |
| [13-433](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/e-way-bill/overview) | developer.sandbox.co.in | Waybill routes include GET error-list and hsn, plus POST gstin/search and transin/search. |
| [13-343](https://docs.mastersindia.co/gst-verification-api) | docs.mastersindia.co | Masters India lists POST /oauth/access_token. |
| [13-344](https://docs.mastersindia.co/gst-verification-api/search-gstin) | docs.mastersindia.co | Masters India documents GET searchgstin with gstin. |
| [13-345](https://docs.mastersindia.co/gst-verification-api/e-invoice-status) | docs.mastersindia.co | Masters India documents GET einvoicestatus with gstin. |
| [13-346](https://docs.mastersindia.co/gst-verification-api/gstin-search-by-pan-v2) | docs.mastersindia.co | Masters India shows GET gstinbypan with pan and gstin_details=yes. |
| [13-347](https://docs.mastersindia.co/gst-verification-api/track-return) | docs.mastersindia.co | Masters India shows GET trackReturns with gstin and fy. |
| [13-348](https://docs.mastersindia.co/gst-verification-api/api-count) | docs.mastersindia.co | Masters India shows GET countapi with action=count. |
| [13-349](https://tutorial.gst.gov.in/userguide/taxpayersdashboard/Search_HSN_SAC_Tax_Rates_manual.htm) | tutorial.gst.gov.in | Portal HSN lookup is available before login via User Services. |
| [13-328](https://einv-apisandbox.nic.in/version1.04/Sync-GSTIN-Details-from-CP.html) | einv-apisandbox.nic.in | GET /eivital/v1.04/Master/syncgstin/&lt;GSTIN&gt; takes the registration in the URL. |
| [13-327](https://einv-apisandbox.nic.in/version1.03/Get_IRNdetailsbyDocDetails.html) | einv-apisandbox.nic.in | Version 1.03 supports IRN lookup by doctype, docnum and docdate. |
| [13-338](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status) | developer.sandbox.co.in | Send taxpayer token from Verify OTP in authorization and Sandbox key in x-api-key. |
| [13-203](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | POST /v1.04/auth uses client_id, client_secret and Gstin. |
| [13-323](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | Base64-encode credential JSON before encryption with the e-Invoice public key. |
| [13-324](https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html) | docs.ewaybillgst.gov.in | Base64-encode credential JSON before encryption with the e-Waybill public key. |
| [13-365](https://docs.ewaybillgst.gov.in/apidocs/downloads/API-interoperableservices.pdf) | docs.ewaybillgst.gov.in | The interoperability guide describes token reuse across the two invoice and two waybill systems. |
| [13-366](https://docs.ewaybillgst.gov.in/Documents/Enhancement_of_Interoperable_EWB_Services.pdf) | docs.ewaybillgst.gov.in | The interoperability update includes cross-portal transporter updates. |

### 7. Return sections, status calls and reconciliation controls

| Evidence | Surface | Finding |
|---|---|---|
| [13-434](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-2a/overview) | developer.sandbox.co.in | Use B2BA, CDNA and ECOMA for amendments and AMDHIST for history. |
| [13-435](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-2a/overview) | developer.sandbox.co.in | GSTR-2A retrieval includes invoices, notes, ISD, imports, TDS/TCS and amendments. |
| [13-436](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-9/overview) | developer.sandbox.co.in | Annual GSTR-9 is scoped to one GSTIN and financial year. |
| [13-437](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-9/overview) | developer.sandbox.co.in | Annual workflow includes Section 8A review, draft save, EVC OTP and submission tracking. |
| [13-438](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Vendor dates IMS launch to October 1 and user actions to October 14, 2024. |
| [13-439](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Recipients can accept, reject or mark invoices pending via API. |
| [13-440](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Large IMS downloads use decrypted JSON via file-details. |
| [13-441](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | POST invoices/status/save records decisions and POST invoices/status/reset restores no action. |
| [13-442](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Use the save or reset reference_id to check asynchronous IMS results. |
| [13-443](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | IMS status_cd distinguishes P for processing from S for success. |
| [13-444](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | GET added-back-liabilities/{year}/{month} identifies invoices added back following recipient rejection. |
| [13-319](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | B2BA and B2CLA use 9A. B2CL spans 5A and 5B. |
| [13-282](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | B2CS rate consolidation uses 7 and B2CSA amendments use 10. |
| [13-283](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | CDNR and CDNUR use 9B. CDNRA and CDNURA use 9C. |
| [13-284](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | Table 13 covers invoice and DN/CN series, EXP uses 6A and EXPA uses 9A. |
| [13-285](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | Nil and exempt supplies use 8A–8D, HSN uses 12 and advance adjustment uses 11B. |
| [13-316](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | tutorial.gst.gov.in | IFF lists B2B tables 4A–4C, 6B and 6C plus CDNR 9B, B2BA 9A and CDNRA 9C. |
| [13-318](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | tutorial.gst.gov.in | IFF flows to 2A even before filing but 2B needs filing. |
| [13-287](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | GSTR-1 supports a single credit or debit note covering multiple invoices. |
| [13-288](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | E-invoice flows to GSTR-1 B2B 4A–4C, 6B, 6C, exports 6A and notes 9B. |
| [13-289](https://tutorial.gst.gov.in/downloads/E-invoice_Advisory_GSTR-1_v3.pdf) | tutorial.gst.gov.in | Editing or deleting imported GSTR-1 records clears Source, IRN and IRN date. |
| [13-290](https://tutorial.gst.gov.in/downloads/E-invoice_Advisory_GSTR-1_v3.pdf) | tutorial.gst.gov.in | If GSTR-1 is already filed only Excel download remains for these e-invoice details. |
| [13-292](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) | tutorial.gst.gov.in | Report HSN separately for B2B and B2C in Table 12. |
| [13-293](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) | tutorial.gst.gov.in | The amendment check uses only the differential value |
| [13-382](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Manual HSN entry is blocked but this check excludes data imported from e-invoices. |
| [13-294](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Table 13 is required with data in 4–10, 14 or 15. |
| [13-295](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | GSTR-1A opens after the later of GSTR-1 filing and due date and closes at same-period 3B filing. |
| [13-296](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Optional GSTR-1A changes flow to 3B. |
| [13-297](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Recipient sees supplier GSTR-1A credit in the following 2B. |
| [13-401](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Uploaded invoices remain drafts until filing. |
| [13-402](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Duplicate series within a GSTIN and financial year and duplicate return invoices fail validation. |
| [13-276](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/authentication/generate_otp) | developer.sandbox.co.in | OTP inputs require portal username and taxpayer GSTIN. |
| [13-277](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/save) | developer.sandbox.co.in | Sample 200 response contains nested data.data.reference_id and a transaction_id field. |
| [13-278](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status) | developer.sandbox.co.in | Use year and month path parameters and required reference_id query parameter. |
| [13-279](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status) | developer.sandbox.co.in | Both business outcomes can use HTTP 200. |
| [13-280](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/file) | developer.sandbox.co.in | File with authorized signatory PAN and EVC OTP query parameters. |
| [13-281](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | Generate summary, authorize with EVC OTP, file and verify. |
| [13-420](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status) | developer.sandbox.co.in | Query return status for post-save errors. |
| [13-421](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-3b/overview) | developer.sandbox.co.in | Save and offset complete asynchronously. Poll for completion and validation errors. |
| [13-422](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-3b/overview) | developer.sandbox.co.in | Allocate ITC and cash per tax head and finish offset before filing. |
| [13-423](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/document) | developer.sandbox.co.in | Fetch via GET /gst/compliance/tax-payer/gstrs/gstr-2b/{year}/{month}. |
| [13-424](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/regenerate_gstr_2b) | developer.sandbox.co.in | Request regeneration via POST /gst/compliance/tax-payer/gstrs/gstr-2b/{year}/{month}/regenerate. |
| [13-425](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/gstr_2b_regeneration_status) | developer.sandbox.co.in | Check regeneration via GET /gst/compliance/tax-payer/gstrs/gstr-2b/regenerate. |
| [13-426](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/gstr_2b_regeneration_status) | developer.sandbox.co.in | Example response separates outer status_cd from inner err_cd, err_msg and status_cd. |
| [13-303](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf) | tutorial.gst.gov.in | No action becomes acceptance at 2B generation. |
| [13-304](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf) | tutorial.gst.gov.in | Recompute from IMS after a changed action or an action after the draft date. |
| [13-305](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | October 2025 IMS FAQ extends pending to credit notes and upward revisions. |
| [13-306](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Pending cases include downward CN after rejection and downward invoice or DN after acceptance with 3B filed. |
| [13-307](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Credit notes and specified records have a limited pending period. |
| [13-308](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Pending formula uses the 3B due date based on the applicable 2B period plus one. |
| [13-309](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Recipients can specify the reduction where ITC was already reversed or unused, including CN cases. |
| [13-310](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Recipients can comment on rejection or pending. |
| [13-399](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf) | tutorial.gst.gov.in | General pending records stay out of 2B and 3B until resolved or the section 16(4) limit. |
| [13-400](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | No earlier ITC and selection of NO avoid a second reduction on acceptance. |
| [13-335](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf) | tutorial.gst.gov.in | Inward RCM reported through Table 4B of IFF, GSTR 1 or GSTR 1A bypasses IMS for 3B. |
| [13-389](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf) | tutorial.gst.gov.in | POS or section 16(4) exclusions bypass IMS and appear under unavailable 2B credit. |
| [13-312](https://tutorial.gst.gov.in/downloads/news/itc_pending_ledger.pdf) | tutorial.gst.gov.in | Eligible amounts reversed in 4(B)2 can be reclaimed in 4(A)5 and must also appear in 4D(1). |
| [13-336](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf) | www.mahagst.gov.in | Liability prefill uses GSTR-1, GSTR-1A and IFF. |
| [13-337](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-3b/overview) | developer.sandbox.co.in | Poll GET /gst/compliance/tax-payer/gstrs/{year}/{month}/status. EVC OTP generation needs PAN and gstr=gstr-3b. |
| [13-339](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/itc_reclaim_closing_balance) | developer.sandbox.co.in | GET path ends in /gstr-3b/itc-reclaim/closing-balance. |
| [13-340](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/rcm_closing_balance) | developer.sandbox.co.in | GET path ends in /gstr-3b/rcm/closing-balance. |
| [13-320](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) | tutorial.gst.gov.in | The FAQ describes a GSTR-1/1A prefill calculation replacing negative values with zero. |
| [13-358](https://tutorial.gst.gov.in/userguide/ledgers/FAQs_negativeliabilitystatement.htm) | tutorial.gst.gov.in | The negative liability FAQ describes composition taxpayers. |
| [13-314](https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm) | tutorial.gst.gov.in | GSTR-9 supports DSC or EVC |
| [13-315](https://tutorial.gst.gov.in/userguide/inputtaxcredit/FAQs_itc04.htm) | tutorial.gst.gov.in | ITC-04 portal offers DSC and EVC. |
| [13-321](https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf) | tutorial.gst.gov.in | The offline utility workflow uploads GSTR-9C JSON on the portal. |
| [13-322](https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf) | tutorial.gst.gov.in | Proceed to file requires successful upload of reconciliation JSON and audited accounts. |

### 8. Recovery steps documented by practitioners

| Evidence | Surface | Finding |
|---|---|---|
| [13-416](https://help.tallysolutions.com/duplicate-irn-error/) | help.tallysolutions.com | Vendor suggests Get IRN to retrieve an existing registration. |
| [13-417](https://help.tallysolutions.com/duplicate-ewb-error/) | help.tallysolutions.com | Vendor recommends checking for an active waybill before reusing a voucher number. |
| [13-418](https://help.tallysolutions.com/update-uqc-in-unit/) | help.tallysolutions.com | Correct and save the UQC before trying generation again. |
| [13-419](https://github.com/resilient-tech/india-compliance/issues/3253) | github.com | Reporter links sequence disruption and portal differences to backdated posting followed by current generation. |
| [13-367](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | Record processing stuck |
| [13-371](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | DSC filing error from signatory PAN mismatch |
| [13-376](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | RT 3BAS1076 earlier period unfiled |
| [13-388](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | An expired EVC code can look incorrect. |
| [13-390](https://www.caclubindia.com/forum/gst-portal-is-live-now-611496.asp) | www.caclubindia.com | January 10, 2025 report of slow loading, login errors and return access difficulties |
| [13-342](https://einv-apisandbox.nic.in/NoteonTopErrors.html) | einv-apisandbox.nic.in | Log and monitor responses and mark success to prevent replay. |

### 9. Adapter-specific checks before dispatch

| Evidence | Surface | Finding |
|---|---|---|
| [13-193](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) | tutorial.gst.gov.in | Separate IRP services can cost extra. |
| [13-197](https://docs.ewaybillgst.gov.in/apidocs/on-boarding-process.html) | docs.ewaybillgst.gov.in | Submit test summary and complete IP whitelisting for production. |
| [13-269](https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/) | einvoice6.gst.gov.in | Register GSTIN in sandbox, integrate and submit test cases for production approval. |
| [13-205](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | AppKey protects Sek. The response includes TokenExpiry. |
| [13-208](https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html) | docs.ewaybillgst.gov.in | App_key protects the session key using AES 256 (AES/ECB/PKCS7Padding). |
| [13-220](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Sum item totals, subtract invoice discount, add invoice charges and round-off. |
| [13-223](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Zero IGST can bypass the value check on EXPWOP and SEZWOP even with an actual rate. |
| [13-225](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Debit notes, credit notes and services are excluded from waybill generation. |
| [13-234](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Later Part B changes do not restart validity. |
| [13-242](https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf) | docs.ewaybillgst.gov.in | The advisory distinguishes production web availability from sandbox API testing. |
| [13-251](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) | docs.ewaybillgst.gov.in | Rail updates use RR prefixes P for PMS, F for FOIS and L for leased wagons. |
| [13-263](https://einv-apisandbox.nic.in/release-notes.html) | einv-apisandbox.nic.in | RCM import is service-only and the note excludes waybill generation. |
| [13-264](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | ItemList.OrgCntry must be common across import rows. Domestic allows omission or India. |
| [13-326](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | SignedInvoice and SignedQRCode carry digital signatures. |
| [13-330](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Duplicate generation for one document is barred across consignor, consignee and transporter. |
| [13-362](https://einvoice6.gst.gov.in/content/advisory-on-case-insensitivity-in-irn-generation-effective-june-1-2025/) | einvoice6.gst.gov.in | Case variants are converted to uppercase. |
| [13-381](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760529178_364%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) | www.mahagst.gov.in | Correct Table 3.2 upstream via 1A or later GSTR-1/IFF. |
| [13-398](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Unavailable route can yield a waybill with an alert. Generator owns distance accuracy. |

## Error-code catalogue

The trigger column gives the condition evidenced by the message. For generic failures the underlying cause is UNVERIFIED. Fixes are proposed checks. Use the originating system’s code namespace and apply release exceptions before concluding that the transaction is invalid. The IRN rows use IRIS troubleshooting and the waybill rows use NIC.

| Code | System | Meaning | Typical cause or trigger | Proposed fix | Evidence |
|---|---|---|---|---|---|
| 2143 | IRN | Ownership | IRN outside user GSTIN | Check credential scope | [13-063](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2148 | IRN | Lookup | Requested IRN unavailable | Verify identifier and lookup window | [13-064](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2150 | IRN | Duplicate | Duplicate registration | Fetch by document before resending | [13-065](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2154 | IRN | Repeat lookup | IRN details missing on repeat request | Reconcile earlier submission | [13-066](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2155 | IRN | Issuer identity | Missing supplier GSTIN | Check supplier mapping | [13-067](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2159 | IRN | Reverse charge | Invalid reverse charge flag | Validate enum | [13-068](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2163 | IRN | Dating | Future document date | Check date serialization | [13-069](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2169 | IRN | API actor | Requester neither supplier nor e-commerce GSTIN | Check header identity | [13-070](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2172 | IRN | Tax split | IGST rejected on intra-state transaction | Review tax split and any applicable exception | [13-071](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2173 | IRN | Cardinality | Item count over limit | Stop and verify accepted batch size | [13-072](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2174 | IRN | Tax split | CGST/SGST rejected on inter-state transaction | Recheck place of supply | [13-073](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2176 | IRN | Classification | Unknown HSN | Sync code master | [13-074](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2177 | IRN | Unit | UQC outside list | Map units | [13-075](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2182 | IRN | Taxable aggregate | Taxable line sum mismatch | Recompute taxable header | [13-076](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2183 | IRN | State tax aggregate | SGST line sum mismatch | Sum SGST from rounded rows | [13-077](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2184 | IRN | Central tax aggregate | CGST line sum mismatch | Sum CGST from rounded rows | [13-078](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2185 | IRN | Integrated tax aggregate | IGST line sum mismatch | Reconcile IGST | [13-079](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2186 | IRN | Cess aggregate | Cess line sum mismatch | Check cess aggregation | [13-080](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2187 | IRN | State cess aggregate | State cess line sum mismatch | Separate state cess | [13-081](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2189 | IRN | Grand total | Invoice total mismatch | Rebuild from payload | [13-082](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2193 | IRN | Line base | AssAmt differs from TotAmt less Discount | Check discount allocation | [13-083](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2194 | IRN | Line total | Line total inconsistent with taxable amount and tax | Check tax and applicable relaxation | [13-084](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2195 | IRN | Operator role | Operator GSTIN lacks TCS registration | Review operator role | [13-085](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2200 | IRN | Origin | Dispatch state invalid | Check dispatch master | [13-086](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2201 | IRN | Port | Port code invalid | Verify customs port | [13-087](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2202 | IRN | Destination | Country code invalid | Use destination master | [13-088](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2203 | IRN | Currency | Foreign currency invalid | Check currency code | [13-089](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2211 | IRN | Identity collision | Supplier and recipient GSTIN equal | Verify parties | [13-090](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2213 | IRN | Supplier class | URP supplier rejected | Check supply type before applying legacy rule | [13-091](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2227 | IRN | Tax parity | Unequal state and central amounts | Reconcile tax split | [13-092](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2228 | IRN | Empty payload | Empty item array | Check filtered lines | [13-093](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2231 | IRN | SEZ issuer | SEZ supplier registration rejected | Review supplier eligibility | [13-094](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2232 | IRN | Place of supply | POS other than expected 96 | Verify transaction class | [13-095](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2233 | IRN | Line identity | Repeated line serials | Assign unique sequence | [13-096](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2234 | IRN | Split computation | SGST/CGST inconsistent with base and rate | Recalculate and check exception | [13-097](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2235 | IRN | Integrated computation | IGST inconsistent with base and rate | Recalculate and check exception | [13-098](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2238 | IRN | Quantity | Quantity omitted | Check item mapping | [13-099](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2239 | IRN | Unit | Missing UQC | Check unit mapping | [13-100](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2240 | IRN | Rate master | Incorrect GST rate | Check dated rate master | [13-101](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2242 | IRN | Place of supply | POS 96 rejected for transaction | Recheck domestic classification | [13-102](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2243 | IRN | State master | Invalid POS code | Use state list | [13-103](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2246 | IRN | SEZ eligibility | SEZ recipient incompatible | Review supply code | [13-104](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2247 | IRN | SEZ eligibility | SEZ recipient required | Confirm SEZ status | [13-105](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2248 | IRN | Export identity | Export expects URP recipient | Check foreign recipient mapping | [13-106](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2256 | IRN | Integrity | Signature invalid | Quarantine payload and check signature | [13-107](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2258 | IRN | Origin mismatch | Supplier state conflicts with GSTIN | Match supplier prefix | [13-108](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2259 | IRN | Origin state | Supplier state code invalid | Refresh origin state | [13-109](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2260 | IRN | Destination state | Recipient state invalid | Refresh billing state | [13-110](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2265 | IRN | Buyer mismatch | Recipient state conflicts with GSTIN | Match buyer prefix | [13-111](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2266 | IRN | Cess computation | Cess mismatch | Recompute line cess | [13-112](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2267 | IRN | State cess computation | State cess mismatch | Recompute line state cess | [13-113](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2270 | IRN | Cancellation | Cancellation window over | Route for review | [13-114](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2271 | IRN | Delivery address | Ship-to state invalid | Validate delivery address | [13-115](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2272 | IRN | Delivery PIN | B2B ship-to PIN 999999 rejected | Use actual PIN | [13-116](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2273 | IRN | Dispatch PIN | Dispatch PIN 999999 rejected | Verify dispatch address | [13-117](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2275 | IRN | Export PIN | Direct export recipient expects PIN 999999 | Check export mapping | [13-118](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2276 | IRN | Supplier PIN | Supplier PIN 999999 rejected | Verify supplier address | [13-119](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2278 | IRN | Cancelled key | Previously generated IRN cancelled | Check cancellation history | [13-120](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2279 | IRN | Version | Schema version invalid | Select supported version | [13-121](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2280 | IRN | Document class | Document type invalid | Validate enum | [13-122](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2288 | IRN | Buyer | Invalid recipient GSTIN | Refresh buyer | [13-123](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2291 | IRN | Supplier | Invalid supplier GSTIN | Refresh issuer | [13-124](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 2295 | IRN | Cross-IRP duplicate | Another IRP registered IRN | Query original provider | [13-125](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3026 | IRN | Activation | E-invoice option disabled | Check enablement | [13-126](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3038 | IRN | PIN master | PIN not found | Check master before escalation | [13-127](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3039 | IRN | Geography | PIN and state disagree | Compare the pair | [13-128](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3047 | IRN | Goods classification | HSN outside goods | Check goods flag | [13-129](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3048 | IRN | Service classification | HSN outside services | Check service flag | [13-130](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 3076 | IRN | Registration status | GSTIN inactive | Recheck registration | [13-131](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 100 | EWB | Encoding | Malformed JSON | Validate serialization | [13-132](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 101 | EWB | Login | Username rejected | Check account | [13-133](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 102 | EWB | Login | Password rejected | Refresh secret | [13-134](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 103 | EWB | Client | Client ID rejected | Verify environment | [13-135](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 105 | EWB | Session | Invalid token | Check token binding | [13-136](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 106 | EWB | Session expiry | Token expired | Renew once | [13-137](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 109 | EWB | Encryption | Decryption failure | Check key and encoding | [13-138](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 110 | EWB | Client pair | Client credential pair rejected | Review provisioning | [13-139](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 111 | EWB | Enrollment | GSTIN missing GSP registration | Complete enrolment | [13-140](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 117 | EWB | Endpoint | Option disabled in Eway Bill 2 | Check endpoint support | [13-141](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 118 | EWB | Backoff | Retry requested after five minutes | Delay next attempt | [13-142](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 201 | EWB | Direction | Invalid supply type | Check direction | [13-143](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 202 | EWB | Supply detail | Invalid subtype | Use subtype list | [13-144](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 203 | EWB | Subtype mapping | Subtype outside transaction class | Validate combination | [13-145](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 204 | EWB | Source document | Invalid document type | Map to supported code | [13-146](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 205 | EWB | Document mapping | Document conflicts with transaction and subtype | Check matrix | [13-147](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 206 | EWB | Identifier | Invalid invoice number | Inspect formatting | [13-148](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 207 | EWB | Document date | Invalid invoice date | Review date parsing | [13-149](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 208 | EWB | Issuer | Supplier GSTIN invalid | Validate issuer | [13-150](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 209 | EWB | Origin | Supplier address missing | Check origin | [13-151](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 210 | EWB | Origin | Supplier PIN missing or invalid | Validate PIN | [13-152](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 211 | EWB | Origin | Supplier state missing or invalid | Check state master | [13-153](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 212 | EWB | Receiver | Invalid consignee GSTIN | Review buyer | [13-154](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 213 | EWB | Destination | Invalid consignee address | Review delivery details | [13-155](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 214 | EWB | Destination | Invalid consignee PIN | Verify destination PIN | [13-156](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 215 | EWB | Destination | Invalid consignee state | Verify destination state | [13-157](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 216 | EWB | Classification | Invalid HSN | Sync codes | [13-158](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 217 | EWB | Quantity unit | Invalid UQC | Map item unit | [13-159](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 218 | EWB | Tax rate | Intra-state tax rate invalid | Check split | [13-160](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 219 | EWB | Tax rate | Inter-state tax rate invalid | Check IGST | [13-161](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 220 | EWB | Mode | Transport mode invalid | Map mode | [13-162](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 221 | EWB | Route | Distance invalid | Check route | [13-163](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 222 | EWB | Transporter | Transporter ID invalid | Validate ID | [13-164](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 225 | EWB | Vehicle | Vehicle format invalid | Normalize registration | [13-165](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 226 | EWB | Movement identifiers | Transaction and vehicle numbers blank | Check transport inputs | [13-166](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 227 | EWB | Requester | User GSTIN missing | Check requester | [13-167](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 233 | EWB | Item list | No items | Check serialization | [13-168](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 234 | EWB | Invoice amount | Required amount missing | Check totals | [13-169](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 238 | EWB | Session | Authorization token invalid | Review session binding | [13-170](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 239 | EWB | Operation | Invalid action | Check operation | [13-171](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 251 | EWB | Rate parity | CGST and SGST rates differ | Compare rates | [13-172](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 278 | EWB | Actor | User GSTIN conflicts with transporter | Review authority | [13-173](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 281 | EWB | Transporter change | Expired bill blocks transporter update | Check validity | [13-174](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 282 | EWB | HSN length | Below 5Cr turnover requires at least four HSN digits | Check turnover band | [13-175](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 283 | EWB | HSN length | At least 5Cr turnover requires six or more HSN digits | Check turnover band | [13-176](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 303 | EWB | Vehicle | Vehicle number required | Complete vehicle information | [13-177](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 305 | EWB | Departure | Origin place required | Complete departure location | [13-178](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 307 | EWB | Reason | Reason invalid | Map reason | [13-179](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 311 | EWB | Vehicle change | Expired bill blocks vehicle change | Review extension eligibility | [13-180](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 315 | EWB | Cancellation | Validity lapsed for cancellation | Stop cancellation | [13-181](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 316 | EWB | Cancellation | Verified bill blocks cancellation | Escalate | [13-182](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 322 | EWB | Consolidation | Consolidation failed | Check component status | [13-183](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 813 | EWB | Concurrency | Simultaneous duplicate | Serialize submissions | [13-184](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 814 | EWB | Gold restriction | Gold excludes multi-vehicle initiation | Review route | [13-185](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 815 | EWB | Gold restriction | Gold requires road mode | Check classification | [13-186](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 818 | EWB | Consolidation | Lapsed validity prevents consolidation | Check each bill | [13-187](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 820 | EWB | Age gate | Document older than 180 days | Block stale document | [13-188](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 821 | EWB | Extension | Extension beyond 360 days | Check original generation | [13-189](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 823 | EWB | Rail reference | Invalid RR number | Verify rail document | [13-190](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 858 | EWB | Address mapping | Ship-to PIN conflicts with ActToStateCode for BILL_TO_SHIP_TO or combination | Check delivery state | [13-191](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) |
| 620 | EWB | Minimum total | Invoice below assessable value plus tax | Recalculate invoice total and check RSP exception | [13-387](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |

## Limits and windows

These are scoped to the linked documents. Vendor messages are diagnostic hints. Dates for announced 2027 changes appear separately in the change log. A period in the source is preserved as a period rather than assigned an invented day.

| Evidence | Scope | Rule or reported check | Value |
|---|---|---|---|
| [13-001](https://help.tallysolutions.com/irn-generation-error/) | help.tallysolutions.com | IRN attempt outside window | 30 days |
| [13-003](https://help.tallysolutions.com/invalid-address-length/#invalid-address-1) | help.tallysolutions.com | Party address over field capacity | 100 characters |
| [13-008](https://help.tallysolutions.com/invalid-bill-from-location) | help.tallysolutions.com | Bill-from place too short or long | 3–50 characters |
| [13-009](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-mandatory) | help.tallysolutions.com | Vendor message requires six HSN digits at or above 5 Cr | 6 digits at ≥5 Cr in message |
| [13-013](https://help.tallysolutions.com/mismatch-in-field-doc-no/#field-doc-no-mismatch) | help.tallysolutions.com | Document number has length or character defects | 16 characters |
| [13-015](https://help.tallysolutions.com/invalid-product-description) | help.tallysolutions.com | Stock name length outside expected range | 3–100 characters |
| [13-017](https://help.tallysolutions.com/invalid-transin-value/) | help.tallysolutions.com | Transporter ID rejected as failing the stated 15-digit test | 15 digits in vendor message |
| [13-018](https://help.tallysolutions.com/field-transport-document-number-mismatch/) | help.tallysolutions.com | Transport document number length prompt | 15 characters in prompt |
| [13-019](https://help.tallysolutions.com/field-legal-name-error/) | help.tallysolutions.com | Legal name outside size range | 3–100 characters |
| [13-024](https://help.tallysolutions.com/irn-details-cannot-be-provided/) | help.tallysolutions.com | IRN lookup outside support period | 3 days in vendor guide |
| [13-026](https://help.tallysolutions.com/valid-distance-for-same-pincode/) | help.tallysolutions.com | Identical endpoint PINs produce disallowed zero distance | zero distance |
| [13-028](https://help.tallysolutions.com/incorrect-pin-to-pin-distance/#distance-between-pincode-high-or-low) | help.tallysolutions.com | PIN-distance rejection guide refers to a 10% comparison | 10% deviation |
| [13-037](https://help.tallysolutions.com/ewb-extension-distance-error/) | help.tallysolutions.com | Extension distance exceeds original distance | remaining ≤ original |
| [13-039](https://help.tallysolutions.com/blocked-gstin/#consignor-gstin-blocked) | help.tallysolutions.com | Non-filing blocks generation | past two months in guide |
| [13-044](https://help.tallysolutions.com/error-820/) | help.tallysolutions.com | Transaction too old for generation | 180 days |
| [13-142](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | docs.ewaybillgst.gov.in | Retry requested after five minutes | 5 minutes |
| [13-175](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | docs.ewaybillgst.gov.in | Below 5Cr turnover requires at least four HSN digits | &lt;5 Cr → ≥4 digits |
| [13-176](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | docs.ewaybillgst.gov.in | At least 5Cr turnover requires six or more HSN digits | ≥5 Cr → ≥6 digits |
| [13-188](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | docs.ewaybillgst.gov.in | Document older than 180 days | 180 days |
| [13-189](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | docs.ewaybillgst.gov.in | Extension beyond 360 days | 360 days |
| [13-192](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) | tutorial.gst.gov.in | Core e-invoice reporting and IRN generation carry no additional charge. | Free core |
| [13-195](https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html) | docs.ewaybillgst.gov.in | Direct prerequisite is approximately ten thousand monthly generations or updates per GSTIN. | ~10,000/month/GSTIN |
| [13-196](https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html) | docs.ewaybillgst.gov.in | Production allows up to three Indian static IPs. | 3 IPs |
| [13-200](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | Token lifetime differs between regular and sandbox use. | 360 min / sandbox 60 min |
| [13-201](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | During validity a repeat authentication normally returns the same token. | 360 min |
| [13-202](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | ForceRefreshAccessToken enables early renewal near expiry. | last 10 min |
| [13-204](https://einv-apisandbox.nic.in/version1.04/authentication.html) | einv-apisandbox.nic.in | AppKey starts as random bytes and expands in Base64. | 32 bytes → 44 characters |
| [13-206](https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html) | docs.ewaybillgst.gov.in | Renew the access token by authenticating again. | 360 min |
| [13-207](https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html) | docs.ewaybillgst.gov.in | The EWB description calls app_key a random unique identifier. | 32 characters in prose |
| [13-209](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | developer.sandbox.co.in | After OTP verification the vendor supports session refresh. | 6 hours |
| [13-210](https://gstzen.in/a/gst-government-portal-api-faq.html) | gstzen.in | GSTZen describes optional session extensions. | 6 h increments up to 30 days |
| [13-212](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Exports and SEZ are interstate. Observe the JSON cap. | 2 MB |
| [13-213](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Invoice item cardinality is bounded. | 1–1,000 |
| [13-215](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Line numbers are numeric and checked for duplicates. Validate HSN length. | ≥4 digits |
| [13-217](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Use the rupee portion less one through the upward-rounded value plus one. | whole rupees −1 to rounded up +1 |
| [13-218](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | The item IGST example permits a range around the calculated amount. | 2345.04 → 2344–2347 |
| [13-219](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Round_off_amount adjusts Total_Invoice_Value_INR. | −99.99 to +99.99 |
| [13-221](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | The invoice example illustrates asymmetric tolerance. | 10241.61 → 10240–10243 |
| [13-224](https://einv-apisandbox.nic.in/version1.03/cancel-irn.html) | einv-apisandbox.nic.in | An active or valid waybill prevents IRN cancellation. | 24 hours from generation |
| [13-228](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | If no route is stored the provided distance is used subject to a cap. | 4,000 |
| [13-229](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Identical PINs require actual distance. | 1–100 |
| [13-230](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | For short routes the lower bound differs from an ordinary percentage test. | &lt;100 km → 1 to calculated +10% |
| [13-232](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | The invoice line limit is 250 | 250 items |
| [13-233](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Validity begins with first Part B entry. | first entry |
| [13-235](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Regular transport validity uses commenced distance blocks. | 1 day per 200 km or part |
| [13-236](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Over-dimensional cargo validity expires at midnight of the final day. | 1 day per 20 km or part |
| [13-237](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | FAQ gives a general carriage threshold. | &gt;₹50,000 |
| [13-238](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Generator cancellation is unavailable after officer verification. | within 24 h of generation |
| [13-239](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Silence implies acceptance at the earlier deadline. | 72 h from generation or delivery |
| [13-241](https://docs.ewaybillgst.gov.in/apidocs/version1.03/extend-validity.html) | docs.ewaybillgst.gov.in | The extension window straddles expiry. | −8 h to +8 h |
| [13-244](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) | docs.ewaybillgst.gov.in | December 2024 release sets generation and extension age limits from January 2025. | 180 days from document / 360 from generation |
| [13-245](https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf) | docs.ewaybillgst.gov.in | MFA rollout by AATO in 2025. | Jan 1 &gt;₹20 Cr, Feb 1 &gt;₹5 Cr, Apr 1 remaining |
| [13-246](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf) | www.mahagst.gov.in | IRP age gate covers invoices and credit and debit notes requiring IRN. | AATO ≥10 crore, 30 days |
| [13-247](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf) | www.mahagst.gov.in | Inclusive example places the last reporting day in the same month. | Apr 1 → Apr 30, 2025 |
| [13-248](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) | tutorial.gst.gov.in | Document details in Table 13 become mandatory for GSTR-1/1A from the May 2025 return period. | May 2025 period |
| [13-249](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf) | www.mahagst.gov.in | Notice schedules the auto-populated liability lock for the July 2025 tax period. | July 2025 |
| [13-252](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) | einvoice6.gst.gov.in | RSP relaxation suppresses 2194, 2234 and 2235 when at least one line is notified and the document meets the date gate. | document ≥1 Feb 2026 |
| [13-257](https://einv-apisandbox.nic.in/release-notes.html) | einv-apisandbox.nic.in | Longer waybill identifiers are available in second-instance sandbox APIs. | 14 and 11 digits in sandbox |
| [13-258](https://einv-apisandbox.nic.in/release-notes.html) | einv-apisandbox.nic.in | RCMDOM and RCMIMP production document floor. | 15 Dec 2026 |
| [13-259](https://einv-apisandbox.nic.in/release-notes.html) | einv-apisandbox.nic.in | RCMDOM and RCMIMP reporting opens voluntarily. | 15 Dec 2026 |
| [13-265](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) | einvoice6.gst.gov.in | RCMIMP requires service, IGST only and POS matching buyer state. | supplier state 96 or 97 |
| [13-266](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) | einvoice6.gst.gov.in | Buyer equals login GSTIN, reverse charge Y, no IGST-on-intra. RCMDOM excludes two supplier states. | exclude 96 and 97 |
| [13-267](https://einvoice6.gst.gov.in/content/kb/applying-for-production-access/) | einvoice6.gst.gov.in | IRIS production requires Indian static IP addresses. | 1–4 IPs |
| [13-268](https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/) | einvoice6.gst.gov.in | Intermediary type includes ASP, GSP and ERP. Authorised signatory receives an OTP. | 10 min |
| [13-271](https://developer.sandbox.co.in/guides/developer-resources/rate_limits) | developer.sandbox.co.in | The vendor returns 429 for excess traffic with environment-specific rates. | 25 test / 500 production per minute |
| [13-272](https://developer.sandbox.co.in/guides/developer-resources/rate_limits) | developer.sandbox.co.in | Vendor advises pausing and increasing retry waits. | start at 1 s |
| [13-273](https://cbic-gst.gov.in/pdf/Circular_Refund_146.pdf) | cbic-gst.gov.in | Circular describes the B2C dynamic QR threshold and commencement. | aggregate turnover &gt;500 crore rupees |
| [13-274](https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/) | cgstcustvmzone.gov.in | Intended coverage is registered taxpayers at or above the stated AATO, conditional on statutory provisions and notifications. | ₹5 crore AATO provisional |
| [13-286](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | tutorial.gst.gov.in | IFF submission error can indicate cumulative value above the limit. | 50 lakh message |
| [13-291](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Excel preparation can be deferred above the record cutoff. | &lt;500 immediate, &gt;500 delayed |
| [13-295](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | GSTR-1A opens after the later of GSTR-1 filing and due date and closes at same-period 3B filing. | later of filing/due date → before 3B |
| [13-296](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Optional GSTR-1A changes flow to 3B. | once per period |
| [13-297](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Recipient sees supplier GSTR-1A credit in the following 2B. | next period |
| [13-298](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | FAQ lists the previous-year invoice amendment cutoff. | 30 November following FY |
| [13-299](https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm) | tutorial.gst.gov.in | For larger 2A sets download invoices via generated JSON or Excel. | &gt;500 invoices |
| [13-300](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) | tutorial.gst.gov.in | Monthly 2B generation falls in the following month. | 14th |
| [13-301](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) | tutorial.gst.gov.in | Quarterly 2B generation follows quarter end. | 14th of following month |
| [13-302](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) | tutorial.gst.gov.in | High document count enables advanced 2B search. | &gt;1,000 across tables |
| [13-304](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf) | tutorial.gst.gov.in | Recompute from IMS after a changed action or an action after the draft date. | after 14th or action changed |
| [13-305](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | October 2025 IMS FAQ extends pending to credit notes and upward revisions. | October 2025 period |
| [13-307](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Credit notes and specified records have a limited pending period. | 1 month or 1 quarter |
| [13-308](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | tutorial.gst.gov.in | Pending formula uses the 3B due date based on the applicable 2B period plus one. | 2B period + 1 tax period |
| [13-317](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | tutorial.gst.gov.in | FAQ permits filing saved or submitted details later than the save deadline. | 13th of succeeding month |
| [13-320](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) | tutorial.gst.gov.in | The FAQ describes a GSTR-1/1A prefill calculation replacing negative values with zero. | zero floor in FAQ |
| [13-329](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Invoice number allows alphanumerics, dash and slash. | 16 characters |
| [13-334](https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf) | tutorial.gst.gov.in | Balance sheet and profit/loss or income/expenditure attachments have per-section upload limits. | 2 files per section, ≤5 MB each |
| [13-341](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | tutorial.gst.gov.in | IFF for the first two months of the quarter is due the following month. | 13th |
| [13-350](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | Trial credits start at email verification. | 500 credits / 3 months |
| [13-351](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | Smallest credit purchase includes GST and quantities step by the same size. | 1,000 credits ₹590 incl GST |
| [13-352](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | Order pricing declines by tier. | first 10k ₹0.50, next 40k ₹0.40, rest ₹0.30 |
| [13-353](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | Sign-in is free. Combined registration and transport includes a second request for details. | 1 credit per request, 2 combined |
| [13-354](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | Budget separately for monthly inward statements and IMS. | 2B ≥1, IMS 6, 2A 11 credits |
| [13-355](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | docs.indiacompliance.app | GSTR-1 preparation can require repeated completion checks. | comparison ≤12, upload and prepare ≥5 credits |
| [13-356](https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf) | tutorial.gst.gov.in | Offline GSTR-1/IFF has a line-item ceiling per upload. | 19,000 lines |
| [13-357](https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf) | tutorial.gst.gov.in | JSON file size is capped | 5 MB |
| [13-360](https://einvoice6.gst.gov.in/content/public-keys/) | einvoice6.gst.gov.in | Production verification entries show separate validity cutoffs. | 20 Nov 2024 and 20 Jun 2026 |
| [13-361](https://einvoice6.gst.gov.in/content/advisory-on-case-insensitivity-in-irn-generation-effective-june-1-2025/) | einvoice6.gst.gov.in | IRP treats document numbers case-insensitively for IRN generation. | 1 June 2025 |
| [13-369](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | Revised date exceeds period end | last day of tax period |
| [13-378](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596799_340%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) | www.mahagst.gov.in | Initial notice targets April 2025 for locking interstate 3B Table 3.2. | April 2025 proposed |
| [13-379](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760529178_364%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) | www.mahagst.gov.in | After deferral a notice targets July 2025 for Table 3.2. | July 2025 proposed |
| [13-380](https://cgstcustvmzone.gov.in/returns-advisory-on-reporting-values-in-table-3-2-of-gstr-3b/) | cgstcustvmzone.gov.in | Specific notice sets the GSTR-3B Table 3.2 auto-fill lock from the November 2025 period. | November 2025 |
| [13-383](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Standalone same-PIN rule has a Line Sales exception. | 100 km, Line Sales 300 km |
| [13-384](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | General PIN route validation flags excessive deviation. | outside ±10% |
| [13-386](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) | docs.ewaybillgst.gov.in | Waybill relaxation requires at least one notified RSP line. | from 1 February 2026 |
| [13-388](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | tutorial.gst.gov.in | An expired EVC code can look incorrect. | 10 minutes |
| [13-393](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Non-filing blocks generation at the consecutive GSTR 3B cutoff. | ≥2 consecutive returns |
| [13-394](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | File missed returns to bring the outstanding run below the cutoff. | &lt;2 consecutive periods |
| [13-395](https://docs.ewaybillgst.gov.in/html/faq_new.html) | docs.ewaybillgst.gov.in | Vehicle number exception for in-state movement from consignor business to transporter for further movement. | &lt;50 km in FAQ |
| [13-396](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Missing EWB master PIN can pass if the prefix matches the state under postal mapping. | first 3 digits |
| [13-397](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Other Country accepts two codes and persists one. | 96 or 99 → 99 |
| [13-399](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf) | tutorial.gst.gov.in | General pending records stay out of 2B and 3B until resolved or the section 16(4) limit. | until decision or statutory limit |
| [13-401](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Uploaded invoices remain drafts until filing. | until filing |
| [13-402](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | tutorial.gst.gov.in | Duplicate series within a GSTIN and financial year and duplicate return invoices fail validation. | per GSTIN per FY |
| [13-407](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf) | gstcouncil.gov.in | The amendment replaces ten crore rupees with five crore rupees. | ₹5 crore substituted |
| [13-408](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf) | gstcouncil.gov.in | HSN table uses preceding financial year turnover and assigns the boundary to the lower band. | ≤₹5 crore 4 digits, &gt;₹5 crore 6 |
| [13-409](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf) | gstcouncil.gov.in | The turnover lookback changes to any preceding financial year starting 2017–18. | from FY 2017–18 |
| [13-412](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | NIC validation text lists a document date floor. | from 1 Apr 2025 |
| [13-413](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | Invoice date supplies the fiscal year. | 1 April to 31 March |
| [13-415](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | einv-apisandbox.nic.in | A zero distance requests the calculated PIN route with IRN. | 0 for automatic route |
| [13-427](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | docs.ewaybillgst.gov.in | Short-route example includes the upper bound despite a strict inequality in prose. | 60 km → 66 km |
| [13-436](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-9/overview) | developer.sandbox.co.in | Annual GSTR-9 is scoped to one GSTIN and financial year. | once per FY per GSTIN |
| [13-438](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Vendor dates IMS launch to October 1 and user actions to October 14, 2024. | 14 Oct 2024 for actions |
| [13-440](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | developer.sandbox.co.in | Large IMS downloads use decrypted JSON via file-details. | one-day URLs |

## Field-issue ledger

Each entry records a support case, published troubleshooting scenario, developer report or observed failure pattern. Different operations affected by one UI restriction have separate remedies to test. The cause column records the proximate trigger where available. Workarounds are proposed operator actions. The final column reproduces the short evidence excerpt with whitespace collapsed. Historical reports require reproduction before classifying a current release as affected.

| ID | System | Symptom | Cause or trigger | Proposed workaround | Evidence URL | Quote |
|---|---|---|---|---|---|---|
| 13-001 | IRN | IRN attempt outside window | invoice older than allowed window | Check reporting eligibility before posting | [help.tallysolutions.com](https://help.tallysolutions.com/irn-generation-error/) | Cause This error occurs when you try to generate an IRN for an invoice with an invoice date older than 30 days. |
| 13-002 | IRN | IRN already used | existing IRN reused | Retrieve and compare the existing IRN | [help.tallysolutions.com](https://help.tallysolutions.com/duplicate-irn-error/) | Cause This error occurs when you try to generate an e-Invoice with an IRN, that is already used in another e-Invoice. |
| 13-003 | IRN | Party address over field capacity | party address exceeds field length | Split at address boundaries and preview | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-address-length/#invalid-address-1) | if the Party address entered in TallyPrime exceeds the 100-character limit allowed in the Address 1 or Address 2 field of the e-Invoice system. |
| 13-004 | IRN | GSTIN inactive or cancelled | department or taxpayer cancellation or inactivity | Revalidate the registration | [help.tallysolutions.com](https://help.tallysolutions.com/gstin-inactive-or-cancelled/) | Cause GSTIN is inactive or cancelled by department or tax payer. Resolution Validate the party’s GSTIN/UIN and update the correct GSTIN. |
| 13-005 | IRN | Company or party tax ID absent or invalid | company or party identifier missing or invalid | Check both masters independently | [help.tallysolutions.com](https://help.tallysolutions.com/company-invalid-gstin/) | Cause Invalid GSTIN (For Company or Party) GSTIN/UIN is not specified/invalid (For Company or Party) Invalid Supplier GSTIN (For Company) Invalid Consignee GSTIN (For Party) |
| 13-006 | IRN | Missing company or party state | company or ledger state absent | Resolve the blank state before export | [help.tallysolutions.com](https://help.tallysolutions.com/state-field-required/) | when the State is not defined in the Company Features or in the party ledger used in the invoice, due to which the State field |
| 13-007 | IRN | Unit master lacks current UQC | unit master mapping missing | Map local units to accepted codes | [help.tallysolutions.com](https://help.tallysolutions.com/update-uqc-in-unit/) | Cause This error occurs when the Unit Quantity Code (UQC) is not updated in the Unit master. |
| 13-008 | IRN | Bill-from place too short or long | bill-from place outside size range | Validate before serialization | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-bill-from-location) | Invoice bill from place is lesser than 3 characters or greater than 50 characters, then the vouchers get rejected by the e-Invoice system. |
| 13-009 | IRN | Vendor message requires six HSN digits at or above 5 Cr | vendor applies inclusive turnover band | Check the applicable master and turnover rule | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-mandatory) | 6 digit HSN code is mandatory for taxpayers with greater than or equal to 5 Cr. |
| 13-010 | IRN | Supply classification disagrees with HSN/SAC | supply type and classification disagree | Check goods versus services | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#mismatch-hsn-and-supply) | Mismatch between HSN/SAC and Type of Supply. HSN code(s)-{0} is invalid. Invalid HSN Code Description not available Resolution In TallyPrime Release 5.0 and later, validate |
| 13-011 | IRN | Invalid HSN code | HSN absent or invalid in validation | Validate the item against the current list | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-invalid) | HSN code(s)-{0} is invalid. Invalid HSN Code Description not available Resolution In TallyPrime Release 5.0 and later, validate and enter the correct HSN code for |
| 13-012 | IRN | Party or additional ledger reclassified as rounding | later change in ledger type | Review ledger changes and recompute | [help.tallysolutions.com](https://help.tallysolutions.com/field-rounding-off-amount-error/) | Type of Ledger of Party ledger or additional ledgers used for recording a transaction are later changed to Invoice Rounding. |
| 13-013 | IRN | Document number has length or character defects | overlength, spaces or special characters | Validate before allocating a number | [help.tallysolutions.com](https://help.tallysolutions.com/mismatch-in-field-doc-no/#field-doc-no-mismatch) | the Voucher Number (Document Number) does not meet the required format, such as exceeding 16 characters, containing spaces or invalid special characters, or starting with |
| 13-014 | IRN | Sales discount ledger also marked for GST | discount and GST flags combined | Reconcile line and ledger discounts | [help.tallysolutions.com](https://help.tallysolutions.com/assessable-amount-error/) | discount ledger is configured under the Sales Account with: Type of Ledger as Discount. GST applicability enabled. |
| 13-015 | IRN | Stock name length outside expected range | stock item name length | Review the item name | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-product-description) | Cause The Stock Item Name should be between 3 to 100 characters. Resolution Open the Stock Item in the alteration mode. |
| 13-016 | IRN | Generation attempted for a future invoice | posting date ahead of submission | Check posting date and clock | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-doc-date/) | Cause This error occurs if you have recorded an invoice for a future date and are trying to generate an e-Invoice for the same. |
| 13-017 | IRN | Transporter ID rejected as failing the stated 15-digit test | vendor ID validation | Check the transport registration | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-transin-value/) | Cause This error occurs when the Transporter ID is not a valid ID of 15 digits. |
| 13-018 | IRN | Transport document number length prompt | document number length | Verify against the actual waybill document | [help.tallysolutions.com](https://help.tallysolutions.com/field-transport-document-number-mismatch/) | Cause The Doc/Lading/RR/AirWay No. should be of 15 characters. Resolution Open the voucher in the alteration mode and set Provide GST/e-Way Bill/e-Invoice details to Yes |
| 13-019 | IRN | Legal name outside size range | registered name length | Verify registered name and mapping | [help.tallysolutions.com](https://help.tallysolutions.com/field-legal-name-error/) | Cause The Legal Name is either too short (less than 3 characters) or exceeds 100 characters. |
| 13-020 | IRN | Portal enrolment incomplete | registration missing | Finish portal registration | [help.tallysolutions.com](https://help.tallysolutions.com/e-invoice-option-disabled/) | Cause This error occurs when you have not registered for e-Invoicing with the necessary details on the e-Invoice portal. |
| 13-021 | IRN | Cross-portal retrieval or cancellation restriction | retrieval tied to portal in this vendor flow | Check originating portal | [help.tallysolutions.com](https://help.tallysolutions.com/cancel-the-current-e-invoice-generation-request-done-in-the-e-invoice1-portal/) | e-Invoice2 portal , then this error occurs, as you can get IRN or cancel from TallyPrime only on the e-Invoice1 portal . |
| 13-022 | IRN | SEZ party has regular tax ID | regular identifier attached to SEZ party | Confirm registration type | [help.tallysolutions.com](https://help.tallysolutions.com/sezwop-transaction-error/) | for a party with Registration Type as SEZ but it has GSTIN/UIN of a Regular party. |
| 13-023 | IRN | Custom state created in place of listed state | new state created instead of listed state | Remap to predefined state | [help.tallysolutions.com](https://help.tallysolutions.com/gstin-state-code-mismatch-error/#supplier-gstin-state-code-mismatch) | if you have created a New State for the Supplier or Recipient ledger instead selecting from the predefined List of States. |
| 13-024 | IRN | IRN lookup outside support period | retrieval attempted too late | Use archived response | [help.tallysolutions.com](https://help.tallysolutions.com/irn-details-cannot-be-provided/) | Currently e-Invoice support for getting IRN info is limited to 3 days from day of Generation. |
| 13-025 | IRN | Company or party PIN incorrect | wrong party or company PIN | Check PIN against postal master | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-from-pincode-or-to-pincode/) | Cause This error occurs if the Pincode of either Company or any Party ledger is wrong. |
| 13-026 | EWB | Identical endpoint PINs produce disallowed zero distance | identical endpoint PINs | Confirm actual route | [help.tallysolutions.com](https://help.tallysolutions.com/valid-distance-for-same-pincode/) | when the Pincodes of both the Consignor (From) and Consignee (To) are the same, resulting in a distance of zero, which is not allowed. |
| 13-027 | EWB | Party registration suspended | party registration status | Confirm status for transaction date | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-consignee-gstin/) | Cause This error occurs when GSTIN of the party gets Cancelled or Suspended or becomes Invalid due to some reason. |
| 13-028 | EWB | PIN-distance rejection guide refers to a 10% comparison | portal route comparison | Compare with portal route | [help.tallysolutions.com](https://help.tallysolutions.com/incorrect-pin-to-pin-distance/#distance-between-pincode-high-or-low) | if the Pin-to-Pin distance is either more than or less than 10% of the Pin to Pin Distance as per Portal. |
| 13-029 | EWB | Incorrect credentials can cause login failure | wrong username or password | Recheck login before retry | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-login-credentials/) | Cause The username or password may be incorrect or contains special characters. Resolution Provide correct username or password in the e-Way Bill Login screen at |
| 13-030 | EWB | GSTIN missing provider registration | missing GSP association | Register with chosen GSP | [help.tallysolutions.com](https://help.tallysolutions.com/gstin-not-registered/) | Cause The entered GSTIN is not registered using Tally as a GSP. Resolution Register this GSTIN for e-Way Bill with Tally as a GSP. |
| 13-031 | EWB | Invalid sub-supply selection | subtype rejected | Validate subtype | [help.tallysolutions.com](https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-sub-supply-type) | Invalid Sub-supply Type Invalid Supply Type Invalid Document Type Document Type does not match with transaction & Sub trans Type Invalid Document type for the |
| 13-032 | EWB | Supply type rejected | supply type rejected | Check inward or outward direction | [help.tallysolutions.com](https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-supply-type) | Invalid Supply Type Invalid Document Type Document Type does not match with transaction & Sub trans Type Invalid Document type for the given Supply Type |
| 13-033 | EWB | Document and transaction types incompatible | invalid cross-field combination | Validate combination before sending | [help.tallysolutions.com](https://help.tallysolutions.com/document-type-or-sub-type-errors/#doc-type-mismatch) | Document Type does not match with transaction & Sub trans Type Invalid Document type for the given Supply Type Resolution Open the voucher in alteration |
| 13-034 | EWB | State or PIN missing or invalid on a transport party | missing or invalid state or PIN | Inspect origin and destination | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-or-missing-pin-code/) | when the State or Pincode are either not entered or are invalid in the Consignor or Consignee details. |
| 13-035 | EWB | Transport mode or date missing or invalid | unselected or invalid mode or date | Check selected mode and dates | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-mode) | when the Transport Mode or Transport Date under Transport Details are either not selected or an invalid value is entered. |
| 13-036 | EWB | Transport document predates invoice | transport date earlier than invoice | Compare source documents | [help.tallysolutions.com](https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-date) | Transporter document date cannot be earlier than the invoice date Resolution In the Voucher Alteration screen, set Provide e-Way Bill detail |
| 13-037 | EWB | Extension distance exceeds original distance | remaining distance above original | Recheck remaining route against original | [help.tallysolutions.com](https://help.tallysolutions.com/ewb-extension-distance-error/) | Remaining Distance entered while extending the e-Way Bill exceeds the Actual Distance specified during the original e-Way Bill generation. |
| 13-038 | EWB | Waybill already generated for voucher number | number used on an existing bill | Find active record before retry | [help.tallysolutions.com](https://help.tallysolutions.com/duplicate-ewb-error/) | Cause This error occurs when an e-Way Bill has already been generated for the same document (voucher) number. |
| 13-039 | EWB | Non-filing blocks generation | returns outstanding | Check filing status and request refresh | [help.tallysolutions.com](https://help.tallysolutions.com/blocked-gstin/#consignor-gstin-blocked) | when the GSTIN is blocked due to non-filing of GST returns for the past two months. |
| 13-040 | EWB | Bulk transporter change unavailable | multiple vouchers selected | Process individually | [help.tallysolutions.com](https://help.tallysolutions.com/multiple-vouchers-errors/#update-transporter-id-not-applicable) | Update Transporter ID is not applicable when multiple vouchers are selected. Update Part B is not applicable when multiple vouchers are selected. |
| 13-041 | EWB | Bulk Part B change unavailable | multiple vouchers selected | Process individually | [help.tallysolutions.com](https://help.tallysolutions.com/multiple-vouchers-errors/#update-part-b-not-applicable) | Update Part B is not applicable when multiple vouchers are selected. Cancel EWB is not applicable when multiple vouchers are selected. |
| 13-042 | EWB | Bulk cancellation unavailable | multiple vouchers selected | Process individually | [help.tallysolutions.com](https://help.tallysolutions.com/multiple-vouchers-errors/#cancel-ewb-not-applicable) | Cancel EWB is not applicable when multiple vouchers are selected. Resolution Press Alt+G (Go To) &gt; e-Way Bill Register . |
| 13-043 | EWB | No dummy credentials for item validation | dummy credentials unavailable | Isolate test credentials | [help.tallysolutions.com](https://help.tallysolutions.com/sandbox-access-error/) | during the alteration of a stock item, you don’t have any dummy credentials to validate HSN/SAC info for e-Way Bill. |
| 13-044 | EWB | Transaction too old for generation | transaction age beyond limit | Check age before dispatch | [help.tallysolutions.com](https://help.tallysolutions.com/error-820/) | Cause: The transaction date is more than 180 days and is not eligible for e-Way Bill generation. |
| 13-045 | Reconciliation | Portal-only voucher cannot be set to Reconciled or Mismatched | voucher only on portal | Review missing book entry | [help.tallysolutions.com](https://help.tallysolutions.com/ims-errors-and-resolutions/) | One or more vouchers are available only on the portal. For such vouchers, the IMS Reconciliation Status cannot be set to Reconciled or Mismatched. |
| 13-046 | Reconciliation | Sequencing disrupted with ERP and portal discrepancy | UNVERIFIED beyond reported discrepancy | Review ordering before submission | [github.com](https://github.com/resilient-tech/india-compliance/issues/3253) | This causes invoice number sequence disruption and creates a discrepancy between ERP and GST Portal records. |
| 13-047 | Reconciliation | Form default conflicts with file GSTIN | form defaults to All | Derive registration from file and authorize it | [github.com](https://github.com/resilient-tech/india-compliance/issues/4044) | The form's GSTIN, which is "All" on every open, is compared with the file's GSTIN, so a correct file gets "Invalid Response Received". |
| 13-048 | GST | Sync prompt for nil, exempt and non-GST summary differences | summary disagreement on nil, exempt or non-GST | Diff each summary category | [github.com](https://github.com/resilient-tech/india-compliance/issues/4289) | GSTIN Sync Required Summary for the following categories has not matched. Please sync with GSTIN. Nil-Rated, Exempted, Non-GST |
| 13-049 | GST | Address blocked for unregistered customer without GSTIN | validation applied to unregistered address | Review address validation by registration type | [github.com](https://github.com/resilient-tech/india-compliance/issues/3677) | CRM address cant be created without GSTIN even though GST category is set to unregistered. |
| 13-050 | GST | Purchase reconciliation DocType missing after installation | UNVERIFIED after installation | Check installed app and migrations | [github.com](https://github.com/resilient-tech/india-compliance/issues/2646) | Could not find DocType: Purchase Reconciliation Tool errro after india_compliance installation · Issue #2646 · |
| 13-051 | GST | Plan limit error GEN5005 accompanies 429 | account plan ceiling in response | Inspect quota before retrying | [github.com](https://github.com/resilient-tech/india-compliance/issues/3730) | the following error is returned: 429 : "{ "status_cd":"0", "error":{ "error_cd":"GEN5005", "message":"Account plan limit exceeded" }}" |
| 13-052 | GST | Overseas place of supply uses port instead of shipping address | port substituted for ship-to | Review address precedence | [github.com](https://github.com/resilient-tech/india-compliance/issues/2648) | Incorrect Place of Supply in Overseas Transactions – Origin Port Address Used Instead of Shipping Address |
| 13-053 | GST | Customer classification differs from IRP | customer and IRP treatments differ | Refresh registration and review treatment | [www.zoho.com](https://www.zoho.com/in/books/kb/e-invoicing/tax-treatment-not-applicable.html) | when the GST treatment associated with your customer in Zoho Books does not match their GST treatment in the IRP. |
| 13-054 | GST | Externally generated IRN needs manual update | IRN generated externally | Import verified reference | [www.zoho.com](https://www.zoho.com/in/books/kb/e-invoicing/irn-update-in-zoho-books.html) | If you generate an IRN for an e-Invoice in the IRP, you should manually update it in the corresponding e-Invoice in Zoho Books. |
| 13-055 | GST | Invoice voided locally after portal push | local void follows push | Reconcile remote status | [www.zoho.com](https://www.zoho.com/in/books/kb/gst/convert-voided-invoice-to-draft.html) | This error occurs when an invoice is pushed to the GST portal and then voided in Zoho Books. |
| 13-056 | GST | Vendor tax ID differs across bill and upload | vendor IDs differ across files | Compare IDs before matching | [www.zoho.com](https://www.zoho.com/in/books/kb/gst/transactions-shown-as-missing-in-zoho-books.html) | The vendor GST number mentioned in the bill created in Zoho Books is different from the bill uploaded by your vendor in the GSTN portal. |
| 13-057 | GST | IRP submission missing on GST portal | UNVERIFIED after successful push was reported | Check transfer and compare return download | [www.zoho.com](https://www.zoho.com/in/books/kb/e-invoicing/transaction-missing-in-gst-portal.html) | I pushed a transaction to the IRP but I’m not able to find it in the GST portal. |
| 13-058 | GST | Push blocked by customer enablement message | customer GSTIN flagged by message | Check status independently | [www.zoho.com](https://www.zoho.com/in/books/kb/e-invoicing/einvoicing-not-enabled-customer.html) | I’m trying to push an invoice to IRP but unable to do so as it states e-invoicing is not enabled for my customer’s GSTIN. |
| 13-059 | GST | Repeated calls with inactive or unknown tax IDs | unchanged request with inactive or unknown ID | Sync registration before retry | [einv-apisandbox.nic.in](https://einv-apisandbox.nic.in/NoteonTopErrors.html) | Multiple requests with same payload having same inactive GSTINs / non existing GSTINs. The API continues to give the same error response unless the GSTIN |
| 13-060 | GST | Buyer PIN paired with wrong state | wrong buyer state for PIN | Validate pair against current master | [einv-apisandbox.nic.in](https://einv-apisandbox.nic.in/NoteonTopErrors.html) | Pincode -670101 of Buyer does not belong to his/her State - 29" -- State code should have been 32 3. |
| 13-061 | GST | HSN 39200000 rejected in place of 3920 | extra trailing zeroes | Use exact master code | [einv-apisandbox.nic.in](https://einv-apisandbox.nic.in/NoteonTopErrors.html) | HSN code(s)-39200000 is invalid" Should have been 3920 2. "HSN code(s)-73170000 is invalid" Should have been 7317 3. |
| 13-062 | GST | Form period label prevents 2B matching | form period saved as reconciliation period | Read and validate period from file | [github.com](https://github.com/resilient-tech/india-compliance/issues/4044) | The tool's Period (e.g. "This Fiscal Year") is sent as the return period, so 2B rows are saved under that label and never match in reconciliation, |
| 13-367 | Returns | Record processing stuck | processing stalled | Edit failed record and save again | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Records got error occurred due to process stuck in progress. Please click on edit button of Error Occurred record and try saving again. |
| 13-368 | Returns | Repeat upload or amendment across periods can trigger a same-number error | prior upload or amendment | Check earlier periods | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Can not add/amend same invoice number When this issue/error comes: User uploading/amending the same invoice that are uploaded/amended in previous return period or F.Y. Suggested solution: You |
| 13-369 | Returns | Revised date exceeds period end | revision after period end | Verify amendment period | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Revised date cannot be later than the last day of the tax period When this issue/error comes: User want to |
| 13-370 | Returns | Counterparty already submitted invoice | counterparty upload | Compare both uploads | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Invoice already filed by counter party When this issue/error comes: The error occurs when counter party already uploaded the invoice in return Suggested solution: |
| 13-371 | Returns | DSC filing error from signatory PAN mismatch | signatory and selected PAN differ | Compare signatory and certificate PAN | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | DSC not working while filing the return Suggested solution: This particular error comes when PAN of Authorized signatory doesn't match with the PAN you have selected |
| 13-372 | Returns | Offline upload fails | UNVERIFIED offline failure | Regenerate JSON with current tool | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | File could not be uploaded When this issue/error comes: While filing offline Suggested solution: Download the latest version of Offline tool to generate the JSON |
| 13-373 | Returns | Original record not found for amendment | original cannot be located | Locate original filing and series | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Original Invoice cannot be tracked When this issue/error comes: This error occurs when the user wants to amend the invoice but is not able to |
| 13-374 | Returns | Incomplete or absent upload | incomplete upload | Compare accepted rows to export | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Data mismatch When this issue/error comes: The error occurs when user upload insufficient data/no data is uploaded by the user. |
| 13-375 | Returns | 2A differs from credit liability statement | UNVERIFIED report difference | Align report periods | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Mismatch in ITC from 2A and credit liability statement When this issue/error comes: Auto generation of GSTR 2A Suggested solution: The |
| 13-376 | Returns | RT 3BAS1076 earlier period unfiled | prior period outstanding | Check prior filing | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | GSTR3B is not filed for previous period &lt;Return period&gt; Error Code: RT 3BAS1076 When this issue/error comes: The error comes when the taxpayer is trying to file a new return without filing the previous return. |
| 13-377 | Returns | RT- 3BWC1007 expired filing code | OTP expiry | Request fresh OTP | [tutorial.gst.gov.in](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | Your OTP is expired please try again. Error Code: RT- 3BWC1007 When this issue/error comes: The error occurs during filing |
| 13-390 | Returns | January 10, 2025 report of slow loading, login errors and return access difficulties | UNVERIFIED service disruption | Keep evidence and defer writes until status is known | [www.caclubindia.com](https://www.caclubindia.com/forum/gst-portal-is-live-now-611496.asp) | on January 10, 2025. But there are reporting issues, such as slow loading, login errors, and difficulty accessing return filing sections. |
| 13-391 | Returns | GSTR-1 Beta Generate fails to retrieve data | UNVERIFIED report generation error | Check version and reproduce before resubmitting | [github.com](https://github.com/resilient-tech/india-compliance/issues/2741) | clicking the "Generate" button in the GSTR-1 Beta report throws an error, and the data is not fetched. |

## API and schema change log

### 2024 through 26 December 2026

Dates describe the cited update, named tax period or commencement as indicated. A sandbox observation alone cannot establish production rollout.

| Date or environment | Change | Evidence |
|---|---|---|
| 18 Jul 2024 | 18 July 2024 update describes cross-instance use for some invoice and waybill services. | [13-243](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Oct 2024 | Vendor dates IMS launch to October 1 and user actions to October 14, 2024. · 14 Oct 2024 for actions | [13-438](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) |
| 18 Dec 2024 announcement → 1 Jan 2025 | December 2024 release sets generation and extension age limits from January 2025. · 180 days from document / 360 from generation | [13-244](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Jan–Apr 2025 | MFA rollout by AATO in 2025. · Jan 1 &gt;₹20 Cr, Feb 1 &gt;₹5 Cr, Apr 1 remaining | [13-245](https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf) |
| 1 Apr 2025 | IRP age gate covers invoices and credit and debit notes requiring IRN. · AATO ≥10 crore, 30 days | [13-246](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf) |
| Apr 2025 target | Initial notice targets April 2025 for locking interstate 3B Table 3.2. · April 2025 proposed | [13-378](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596799_340%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) |
| May 2025 period | Document details in Table 13 become mandatory for GSTR-1/1A from the May 2025 return period. · May 2025 period | [13-248](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) |
| 1 Jun 2025 | IRP treats document numbers case-insensitively for IRN generation. · 1 June 2025 | [13-361](https://einvoice6.gst.gov.in/content/advisory-on-case-insensitivity-in-irn-generation-effective-june-1-2025/) |
| Jul 2025 target | Notice schedules the auto-populated liability lock for the July 2025 tax period. · July 2025 | [13-249](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf) |
| Jul 2025 revised target | After deferral a notice targets July 2025 for Table 3.2. · July 2025 proposed | [13-379](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760529178_364%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) |
| Oct 2025 period | October 2025 IMS FAQ extends pending to credit notes and upward revisions. · October 2025 period | [13-305](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) |
| Nov 2025 period | Specific notice sets the GSTR-3B Table 3.2 auto-fill lock from the November 2025 period. · November 2025 | [13-380](https://cgstcustvmzone.gov.in/returns-advisory-on-reporting-values-in-table-3-2-of-gstr-3b/) |
| 2 Dec 2025 | December 2025 update rejects TDS/TCS supplier registrations. | [13-250](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| 1 Feb 2026 | RSP relaxation suppresses 2194, 2234 and 2235 when at least one line is notified and the document meets the date gate. · document ≥1 Feb 2026 | [13-252](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) |
| 1 Feb 2026 | Waybill relaxation requires at least one notified RSP line. · from 1 February 2026 | [13-386](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| 30 Jul 2026 | July 2026 notice holds waybill closure and mandatory Ship-to GSTIN. | [13-253](https://einv-apisandbox.nic.in/release-notes.html) |
| 16 Oct 2026 | October 2026 release adds recipient registration for RCMDOM and RCMIMP and uses recipient GSTIN in IRN calculation. | [13-254](https://einv-apisandbox.nic.in/release-notes.html) |
| 21 Nov 2026 | November 2026 update adds Metro Rail mode. | [13-256](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Sandbox at review | Longer waybill identifiers are available in second-instance sandbox APIs. · 14 and 11 digits in sandbox | [13-257](https://einv-apisandbox.nic.in/release-notes.html) |
| 15 Dec 2026 | RCMDOM and RCMIMP production document floor. · 15 Dec 2026 | [13-258](https://einv-apisandbox.nic.in/release-notes.html) |
| 15 Dec 2026 | RCMDOM and RCMIMP reporting opens voluntarily. · 15 Dec 2026 | [13-259](https://einv-apisandbox.nic.in/release-notes.html) |

### Announced for 2027

| Effective date or context | Evidence status | Change | Source |
|---|---|---|---|
| 2027-01-01 | Gazette | Gazette changes the FORM GST INV-01 heading from schema 1.1 to 1.2. | [13-403](https://egazette.gov.in/WriteReadData/2026/277451.pdf) |
| 2027-01-01 | Gazette | Scope adds receipts from unregistered persons taxable under recipient reverse charge and import of services. | [13-404](https://egazette.gov.in/WriteReadData/2026/277451.pdf) |
| Associated code definitions | Gazette definitions | Definitions retain SEZWP and distinguish SEZWPA and SEZWPNA. RCMDOM covers domestic unregistered RCM and RCMIMP imported services. | [13-405](https://egazette.gov.in/WriteReadData/2026/277451.pdf) |
| 2027-01-01 | NIC implementation notice | NIC announces mandatory RCMDOM and RCMIMP reporting from January after voluntary December access. | [13-260](https://einv-apisandbox.nic.in/release-notes.html) |
| 2027-01-01 | GSTN proposal | GSTN proposes longer waybill and consolidated identifiers from January. · 12→14 and 10→11 digits | [13-261](https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf) |

## Conflicts and unknowns

| Decision | Competing evidence and disposition |
|---|---|
| Turnover at exactly ₹5 crore | The zone announcement describes intended RCM functionality at or above this amount subject to notifications (13-274). The original instrument uses a strict comparator, the lookback changes, the later amendment substitutes the amount and the January text changes supply scope (13-406–409, 13-404). Prefer the gazetted rule chain for liability. Keep enablement separate. UNVERIFIED whether a particular IRP will enforce the inclusive comparator at the boundary. |
| HSN at the same boundary | Vendor message 13-009 and waybill errors 282/283 place equality in the upper band. The invoice notification places equality in the lower band (13-408). Keep the statutory invoice test separate from operational acceptance. Do not pad an HSN with zeroes (13-061). |
| Table 3.2 | The general FAQ describes edits (13-313). The April target, deferral, July announcement and later November target are separate (13-378–381, 13-249). Prefer the specific November notice for 3.2. Correct upstream. UNVERIFIED live editability for every other 3B cell. The composition statement in 13-358 cannot establish general 3B negative carry-forward. |
| IFF late filing | The save/submit guidance allows later filing while the late-fee answer rules it out (13-317, 13-333). Same source, no clear precedence. Warn before the earlier cutoff and inspect actual submission status. |
| IRP versions and SEZ | The Gazette determines the notified form. NIC’s current validation text governs the documented call (13-392, 13-403). NIC describes a paid SEZ split with advisory awaited while the Gazette retains the older label alongside both additional labels (13-255, 13-405). UNVERIFIED first production request requiring the new version or refusing the old code at each IRP. |
| Role checks | The generic URP supplier rejection in 13-091 cannot be applied to RCMDOM and RCMIMP, which have more specific instructions (13-262). Check supply type before applying a catalogue entry. |
| Distance | Standalone short-route prose says less than the upper limit yet the example includes it (13-427). Preserve this as a boundary test. Verify the route separately before extending the Line Sales exception to an IRN call (13-229, 13-383). |
| Transporter identifier | A vendor error speaks of digits (13-017). NIC reassignment accepts GSTIN or TRANSIN (13-364). Prefer the endpoint specification. A digits-only validator inferred from the message would be unsafe. |
| Interoperability | A vendor reports a cross-portal restriction (13-021), whereas NIC describes common authentication and specific cross-portal operations (13-365–366). Shared authentication alone gives no guarantee about an individual client operation. |
| Time windows | The fixed document floor in NIC developer text (13-412), relative IRP age rule (13-246) and vendor retrieval horizon (13-024) describe different checks. UNVERIFIED universal production floor or identical retention across IRPs. |
| Rollout | Use the dated GSTN proposal and scoped NIC release over undifferentiated homepage wording for waybill widths. Test both formats until production behaviour is confirmed (13-257, 13-261). Treat held closure and mandatory ship-to changes as disabled pending new evidence (13-253). |

### Remaining verification gaps

- **UNVERIFIED** current direct NIC invoice turnover, request quotas per GSTIN, IP caps across all IRPs, ASP commercial contracts and GSP admission costs. Checked the [historical comparison](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf), IRIS onboarding, NIC developer and GST developer pages. The comparison predates this review and flattened columns interleave providers.
- **UNVERIFIED** currently trusted signing key, rollover schedule, numeric government-wide throttles, timeout guarantees, idempotency headers and refresh overlap outside the cited paths. Checked IRIS key listings, NIC authentication and error references. The listed production verification dates in 13-360 are historical. No live credentials or signing requests were used.
- **UNVERIFIED** a universal returns upload byte ceiling, polling cadence, API DSC signing protocol, API-only ITC-04 and 9C filing, general 3B negative carry-forward, and the complete IMS write payload. Checked [GST developer](https://developer.gst.gov.in/apiportal/), [Vayana](https://docs.gsp.vayana.com/GSTN/_index/), GST tutorials, Clear, Masters India and Sandbox documents. The developer page exposed a shell and Vayana returned access denied. Offline-tool limits below are scoped to that tool.
- **UNVERIFIED** anonymous or unrestricted access, per-caller limits for verification, a government HSN API entitlement or an exhaustive list of authorized callers. Checked Masters India endpoint examples and the portal’s HSN user guide. The pre-login web route only establishes user-interface access.
- **UNVERIFIED** PIN master propagation delay, outage duration, any due-date traffic explanation and current prevalence of historical bugs. Checked NIC’s master fallback, GST known issues, India Compliance, CAclubindia and Frappe discussions. The forum and tracker rows are observations. They cannot establish an SLA or continuing defect.
- **UNVERIFIED** complete statutory exceptions for each consignment, updated provider-specific support for all RCM error numbers and universal January cutover timing. The catalogue covers verified messages, without asserting that every code is enabled on every route.

## Product requirements derived

These are proposed controls for an SME platform. They are not additional statutory obligations.

| Priority | Testable requirement | Basis |
|---|---|---|
| MUST | Partition credentials, token caches, master data, books and queues by tenant, GSTIN, environment and provider. A request for another registration must fail before dispatch. | 13-047, 13-198, 13-338 |
| MUST | Require explicit filing authority. Bind approval to the exact summary, period and registration. Invalidate approval after edits. Never expose tokens, EVCs or private keys to an MCP transcript. | 13-280–281, 13-289, 13-338 |
| MUST | Use a durable outbox and one active writer for each fiscal year, issuer or applicable RCM recipient, document type and normalized number. Preserve original spelling. Block reruns after cancellation. | 13-254, 13-361–362, 13-413–414 |
| MUST | Store request digest, redacted exchange, signed artifacts, acknowledgement, provider, actor and source voucher revision. Verify signatures against approved environment keys before treating evidence as trusted. | 13-325–326, 13-342, 13-359–360 |
| MUST | Recover lost replies by document lookup and comparison before replay or IRP failover. An IRN with no waybill must resume at the missing transport step. | 13-065, 13-125, 13-226, 13-327, 13-416 |
| MUST | Keep fixed-precision line, invoice and posting totals. Test the two published examples, round-off extremes, note exceptions and RSP suppression. Preserve every difference for review. | 13-216–223, 13-252, 13-386–387 |
| MUST | Validate state, PIN, HSN and UQC against versioned masters. Record alerts separately from hard rejects. Never invent a PIN, unit or longer commodity code. | 13-007, 13-060–061, 13-396–398, 13-418 |
| MUST | Keep separate state for slip, transport activation, reassignment, consolidation, extension, rejection and cancellation. Verify all member expiries before dispatch. | 13-231–241, 13-332, 13-363–364 |
| MUST | Poll each acknowledged save and offset until the returned business outcome is resolved. Block filing while any operation is pending or mismatched. | 13-277–281, 13-420–422 |
| MUST | Reconcile books, IRP responses, outward returns, recipient actions, fresh 2B and published balances. Recompute after relevant changes. Require a recorded reason for any manual override. | 13-288–290, 13-297, 13-303–310, 13-339–340 |
| MUST | Version January rules by effective date and adapter capability. Accept both identifier widths on import and preserve leading zeroes. Test voluntary December and mandatory January separately. | 13-257–266, 13-403–405 |
| SHOULD | Show registrations approaching reporting or dispatch deadlines and distinguish credentials, exhausted credits, rate pressure and portal availability. Keep a human-operated recovery path with subsequent evidence import. | 13-051, 13-246, 13-271–272, 13-390 |
| SHOULD | Estimate request credits before bulk downloads. Reuse validated snapshots and show the time of extraction and any later action that invalidates them. | 13-304, 13-350–355 |
| COULD | Run a read-only preflight from the assistant that explains each rejected field with source, code, relevant period and proposed correction. Separate the correction from the authorized write. | 13-083, 13-125, 13-342 |

## Sources

The ledger contains 444 claims across 143 URLs. Each row links to the source used for its quote. Primary identifies a government publication, including official copies of advisories. Official-vendor covers the named provider’s own documentation, including IRIS implementation guidance. Community denotes first-person reports or project discussions. Confidence concerns the scoped claim. Null effective dates indicate no single established commencement in the excerpt.

| Source | Type | URL | Claim IDs |
|---|---|---|---|
| 1 | official-vendor | [https://help.tallysolutions.com/irn-generation-error/](https://help.tallysolutions.com/irn-generation-error/) | 13-001 |
| 2 | official-vendor | [https://help.tallysolutions.com/duplicate-irn-error/](https://help.tallysolutions.com/duplicate-irn-error/) | 13-002, 13-416 |
| 3 | official-vendor | [https://help.tallysolutions.com/invalid-address-length/#invalid-address-1](https://help.tallysolutions.com/invalid-address-length/#invalid-address-1) | 13-003 |
| 4 | official-vendor | [https://help.tallysolutions.com/gstin-inactive-or-cancelled/](https://help.tallysolutions.com/gstin-inactive-or-cancelled/) | 13-004 |
| 5 | official-vendor | [https://help.tallysolutions.com/company-invalid-gstin/](https://help.tallysolutions.com/company-invalid-gstin/) | 13-005 |
| 6 | official-vendor | [https://help.tallysolutions.com/state-field-required/](https://help.tallysolutions.com/state-field-required/) | 13-006 |
| 7 | official-vendor | [https://help.tallysolutions.com/update-uqc-in-unit/](https://help.tallysolutions.com/update-uqc-in-unit/) | 13-007, 13-418 |
| 8 | official-vendor | [https://help.tallysolutions.com/invalid-bill-from-location](https://help.tallysolutions.com/invalid-bill-from-location) | 13-008 |
| 9 | official-vendor | [https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-mandatory](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-mandatory) | 13-009 |
| 10 | official-vendor | [https://help.tallysolutions.com/invalid-hsn-sac-and-description/#mismatch-hsn-and-supply](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#mismatch-hsn-and-supply) | 13-010 |
| 11 | official-vendor | [https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-invalid](https://help.tallysolutions.com/invalid-hsn-sac-and-description/#hsn-code-invalid) | 13-011 |
| 12 | official-vendor | [https://help.tallysolutions.com/field-rounding-off-amount-error/](https://help.tallysolutions.com/field-rounding-off-amount-error/) | 13-012 |
| 13 | official-vendor | [https://help.tallysolutions.com/mismatch-in-field-doc-no/#field-doc-no-mismatch](https://help.tallysolutions.com/mismatch-in-field-doc-no/#field-doc-no-mismatch) | 13-013 |
| 14 | official-vendor | [https://help.tallysolutions.com/assessable-amount-error/](https://help.tallysolutions.com/assessable-amount-error/) | 13-014 |
| 15 | official-vendor | [https://help.tallysolutions.com/invalid-product-description](https://help.tallysolutions.com/invalid-product-description) | 13-015 |
| 16 | official-vendor | [https://help.tallysolutions.com/invalid-doc-date/](https://help.tallysolutions.com/invalid-doc-date/) | 13-016 |
| 17 | official-vendor | [https://help.tallysolutions.com/invalid-transin-value/](https://help.tallysolutions.com/invalid-transin-value/) | 13-017 |
| 18 | official-vendor | [https://help.tallysolutions.com/field-transport-document-number-mismatch/](https://help.tallysolutions.com/field-transport-document-number-mismatch/) | 13-018 |
| 19 | official-vendor | [https://help.tallysolutions.com/field-legal-name-error/](https://help.tallysolutions.com/field-legal-name-error/) | 13-019 |
| 20 | official-vendor | [https://help.tallysolutions.com/e-invoice-option-disabled/](https://help.tallysolutions.com/e-invoice-option-disabled/) | 13-020 |
| 21 | official-vendor | [https://help.tallysolutions.com/cancel-the-current-e-invoice-generation-request-done-in-the-e-invoice1-portal/](https://help.tallysolutions.com/cancel-the-current-e-invoice-generation-request-done-in-the-e-invoice1-portal/) | 13-021 |
| 22 | official-vendor | [https://help.tallysolutions.com/sezwop-transaction-error/](https://help.tallysolutions.com/sezwop-transaction-error/) | 13-022 |
| 23 | official-vendor | [https://help.tallysolutions.com/gstin-state-code-mismatch-error/#supplier-gstin-state-code-mismatch](https://help.tallysolutions.com/gstin-state-code-mismatch-error/#supplier-gstin-state-code-mismatch) | 13-023 |
| 24 | official-vendor | [https://help.tallysolutions.com/irn-details-cannot-be-provided/](https://help.tallysolutions.com/irn-details-cannot-be-provided/) | 13-024 |
| 25 | official-vendor | [https://help.tallysolutions.com/invalid-from-pincode-or-to-pincode/](https://help.tallysolutions.com/invalid-from-pincode-or-to-pincode/) | 13-025 |
| 26 | official-vendor | [https://help.tallysolutions.com/valid-distance-for-same-pincode/](https://help.tallysolutions.com/valid-distance-for-same-pincode/) | 13-026 |
| 27 | official-vendor | [https://help.tallysolutions.com/invalid-consignee-gstin/](https://help.tallysolutions.com/invalid-consignee-gstin/) | 13-027 |
| 28 | official-vendor | [https://help.tallysolutions.com/incorrect-pin-to-pin-distance/#distance-between-pincode-high-or-low](https://help.tallysolutions.com/incorrect-pin-to-pin-distance/#distance-between-pincode-high-or-low) | 13-028 |
| 29 | official-vendor | [https://help.tallysolutions.com/invalid-login-credentials/](https://help.tallysolutions.com/invalid-login-credentials/) | 13-029 |
| 30 | official-vendor | [https://help.tallysolutions.com/gstin-not-registered/](https://help.tallysolutions.com/gstin-not-registered/) | 13-030 |
| 31 | official-vendor | [https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-sub-supply-type](https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-sub-supply-type) | 13-031 |
| 32 | official-vendor | [https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-supply-type](https://help.tallysolutions.com/document-type-or-sub-type-errors/#invalid-supply-type) | 13-032 |
| 33 | official-vendor | [https://help.tallysolutions.com/document-type-or-sub-type-errors/#doc-type-mismatch](https://help.tallysolutions.com/document-type-or-sub-type-errors/#doc-type-mismatch) | 13-033 |
| 34 | official-vendor | [https://help.tallysolutions.com/invalid-or-missing-pin-code/](https://help.tallysolutions.com/invalid-or-missing-pin-code/) | 13-034 |
| 35 | official-vendor | [https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-mode](https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-mode) | 13-035 |
| 36 | official-vendor | [https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-date](https://help.tallysolutions.com/invalid-transporter-mode-or-date/#invalid-transporter-date) | 13-036 |
| 37 | official-vendor | [https://help.tallysolutions.com/ewb-extension-distance-error/](https://help.tallysolutions.com/ewb-extension-distance-error/) | 13-037 |
| 38 | official-vendor | [https://help.tallysolutions.com/duplicate-ewb-error/](https://help.tallysolutions.com/duplicate-ewb-error/) | 13-038, 13-417 |
| 39 | official-vendor | [https://help.tallysolutions.com/blocked-gstin/#consignor-gstin-blocked](https://help.tallysolutions.com/blocked-gstin/#consignor-gstin-blocked) | 13-039 |
| 40 | official-vendor | [https://help.tallysolutions.com/multiple-vouchers-errors/#update-transporter-id-not-applicable](https://help.tallysolutions.com/multiple-vouchers-errors/#update-transporter-id-not-applicable) | 13-040 |
| 41 | official-vendor | [https://help.tallysolutions.com/multiple-vouchers-errors/#update-part-b-not-applicable](https://help.tallysolutions.com/multiple-vouchers-errors/#update-part-b-not-applicable) | 13-041 |
| 42 | official-vendor | [https://help.tallysolutions.com/multiple-vouchers-errors/#cancel-ewb-not-applicable](https://help.tallysolutions.com/multiple-vouchers-errors/#cancel-ewb-not-applicable) | 13-042 |
| 43 | official-vendor | [https://help.tallysolutions.com/sandbox-access-error/](https://help.tallysolutions.com/sandbox-access-error/) | 13-043 |
| 44 | official-vendor | [https://help.tallysolutions.com/error-820/](https://help.tallysolutions.com/error-820/) | 13-044 |
| 45 | official-vendor | [https://help.tallysolutions.com/ims-errors-and-resolutions/](https://help.tallysolutions.com/ims-errors-and-resolutions/) | 13-045 |
| 46 | community | [https://github.com/resilient-tech/india-compliance/issues/3253](https://github.com/resilient-tech/india-compliance/issues/3253) | 13-046, 13-419 |
| 47 | community | [https://github.com/resilient-tech/india-compliance/issues/4044](https://github.com/resilient-tech/india-compliance/issues/4044) | 13-047, 13-062 |
| 48 | community | [https://github.com/resilient-tech/india-compliance/issues/4289](https://github.com/resilient-tech/india-compliance/issues/4289) | 13-048 |
| 49 | community | [https://github.com/resilient-tech/india-compliance/issues/3677](https://github.com/resilient-tech/india-compliance/issues/3677) | 13-049 |
| 50 | community | [https://github.com/resilient-tech/india-compliance/issues/2646](https://github.com/resilient-tech/india-compliance/issues/2646) | 13-050 |
| 51 | community | [https://github.com/resilient-tech/india-compliance/issues/3730](https://github.com/resilient-tech/india-compliance/issues/3730) | 13-051 |
| 52 | community | [https://github.com/resilient-tech/india-compliance/issues/2648](https://github.com/resilient-tech/india-compliance/issues/2648) | 13-052 |
| 53 | official-vendor | [https://www.zoho.com/in/books/kb/e-invoicing/tax-treatment-not-applicable.html](https://www.zoho.com/in/books/kb/e-invoicing/tax-treatment-not-applicable.html) | 13-053 |
| 54 | official-vendor | [https://www.zoho.com/in/books/kb/e-invoicing/irn-update-in-zoho-books.html](https://www.zoho.com/in/books/kb/e-invoicing/irn-update-in-zoho-books.html) | 13-054 |
| 55 | official-vendor | [https://www.zoho.com/in/books/kb/gst/convert-voided-invoice-to-draft.html](https://www.zoho.com/in/books/kb/gst/convert-voided-invoice-to-draft.html) | 13-055 |
| 56 | official-vendor | [https://www.zoho.com/in/books/kb/gst/transactions-shown-as-missing-in-zoho-books.html](https://www.zoho.com/in/books/kb/gst/transactions-shown-as-missing-in-zoho-books.html) | 13-056 |
| 57 | official-vendor | [https://www.zoho.com/in/books/kb/e-invoicing/transaction-missing-in-gst-portal.html](https://www.zoho.com/in/books/kb/e-invoicing/transaction-missing-in-gst-portal.html) | 13-057 |
| 58 | official-vendor | [https://www.zoho.com/in/books/kb/e-invoicing/einvoicing-not-enabled-customer.html](https://www.zoho.com/in/books/kb/e-invoicing/einvoicing-not-enabled-customer.html) | 13-058 |
| 59 | primary | [https://einv-apisandbox.nic.in/NoteonTopErrors.html](https://einv-apisandbox.nic.in/NoteonTopErrors.html) | 13-059, 13-060, 13-061, 13-342 |
| 60 | official-vendor | [https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/](https://einvoice6.gst.gov.in/content/kb/troubleshooting-common-errors/) | 13-063, 13-064, 13-065, 13-066, 13-067, 13-068, 13-069, 13-070, 13-071, 13-072, 13-073, 13-074, 13-075, 13-076, 13-077, 13-078, 13-079, 13-080, 13-081, 13-082, 13-083, 13-084, 13-085, 13-086, 13-087, 13-088, 13-089, 13-090, 13-091, 13-092, 13-093, 13-094, 13-095, 13-096, 13-097, 13-098, 13-099, 13-100, 13-101, 13-102, 13-103, 13-104, 13-105, 13-106, 13-107, 13-108, 13-109, 13-110, 13-111, 13-112, 13-113, 13-114, 13-115, 13-116, 13-117, 13-118, 13-119, 13-120, 13-121, 13-122, 13-123, 13-124, 13-125, 13-126, 13-127, 13-128, 13-129, 13-130, 13-131, 13-252, 13-265, 13-266 |
| 61 | primary | [https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html](https://docs.ewaybillgst.gov.in/apidocs/api-error-codes-list.html) | 13-132, 13-133, 13-134, 13-135, 13-136, 13-137, 13-138, 13-139, 13-140, 13-141, 13-142, 13-143, 13-144, 13-145, 13-146, 13-147, 13-148, 13-149, 13-150, 13-151, 13-152, 13-153, 13-154, 13-155, 13-156, 13-157, 13-158, 13-159, 13-160, 13-161, 13-162, 13-163, 13-164, 13-165, 13-166, 13-167, 13-168, 13-169, 13-170, 13-171, 13-172, 13-173, 13-174, 13-175, 13-176, 13-177, 13-178, 13-179, 13-180, 13-181, 13-182, 13-183, 13-184, 13-185, 13-186, 13-187, 13-188, 13-189, 13-190, 13-191 |
| 62 | primary | [https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) | 13-192, 13-193 |
| 63 | primary | [https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) | 13-194 |
| 64 | primary | [https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html](https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html) | 13-195, 13-196 |
| 65 | primary | [https://docs.ewaybillgst.gov.in/apidocs/on-boarding-process.html](https://docs.ewaybillgst.gov.in/apidocs/on-boarding-process.html) | 13-197, 13-198, 13-199 |
| 66 | primary | [https://einv-apisandbox.nic.in/version1.04/authentication.html](https://einv-apisandbox.nic.in/version1.04/authentication.html) | 13-200, 13-201, 13-202, 13-203, 13-204, 13-205, 13-323 |
| 67 | primary | [https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html](https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html) | 13-206, 13-207, 13-208, 13-324 |
| 68 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-1/overview) | 13-209, 13-281, 13-282, 13-283, 13-284, 13-285, 13-319 |
| 69 | official-vendor | [https://gstzen.in/a/gst-government-portal-api-faq.html](https://gstzen.in/a/gst-government-portal-api-faq.html) | 13-210 |
| 70 | primary | [https://einv-apisandbox.nic.in/version1.03/generate-irn.html](https://einv-apisandbox.nic.in/version1.03/generate-irn.html) | 13-211, 13-212, 13-213, 13-214, 13-215, 13-216, 13-217, 13-218, 13-219, 13-220, 13-221, 13-222, 13-223, 13-225, 13-226, 13-227, 13-228, 13-229, 13-230, 13-264, 13-275, 13-325, 13-326, 13-385, 13-392, 13-410, 13-411, 13-412, 13-413, 13-414, 13-415 |
| 71 | primary | [https://einv-apisandbox.nic.in/version1.03/cancel-irn.html](https://einv-apisandbox.nic.in/version1.03/cancel-irn.html) | 13-224 |
| 72 | primary | [https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html](https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html) | 13-231, 13-232, 13-330, 13-383, 13-384, 13-396, 13-397, 13-398, 13-427 |
| 73 | primary | [https://docs.ewaybillgst.gov.in/html/faq_new.html](https://docs.ewaybillgst.gov.in/html/faq_new.html) | 13-233, 13-234, 13-235, 13-236, 13-237, 13-238, 13-239, 13-240, 13-331, 13-332, 13-393, 13-394, 13-395 |
| 74 | primary | [https://docs.ewaybillgst.gov.in/apidocs/version1.03/extend-validity.html](https://docs.ewaybillgst.gov.in/apidocs/version1.03/extend-validity.html) | 13-241 |
| 75 | primary | [https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf](https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf) | 13-242 |
| 76 | primary | [https://docs.ewaybillgst.gov.in/apidocs/release-notes.html](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) | 13-243, 13-244, 13-250, 13-251, 13-256, 13-386, 13-387 |
| 77 | primary | [https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf](https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf) | 13-245 |
| 78 | primary | [https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf) | 13-246, 13-247 |
| 79 | primary | [https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) | 13-248, 13-292, 13-293 |
| 80 | primary | [https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf) | 13-249, 13-336 |
| 81 | primary | [https://einv-apisandbox.nic.in/release-notes.html](https://einv-apisandbox.nic.in/release-notes.html) | 13-253, 13-254, 13-255, 13-257, 13-258, 13-259, 13-260, 13-262, 13-263 |
| 82 | primary | [https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf](https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf) | 13-261 |
| 83 | official-vendor | [https://einvoice6.gst.gov.in/content/kb/applying-for-production-access/](https://einvoice6.gst.gov.in/content/kb/applying-for-production-access/) | 13-267 |
| 84 | official-vendor | [https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/](https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/) | 13-268, 13-269 |
| 85 | primary | [https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) | 13-270, 13-287, 13-288, 13-291, 13-294, 13-295, 13-296, 13-297, 13-298, 13-329, 13-382, 13-401, 13-402 |
| 86 | official-vendor | [https://developer.sandbox.co.in/guides/developer-resources/rate_limits](https://developer.sandbox.co.in/guides/developer-resources/rate_limits) | 13-271, 13-272 |
| 87 | primary | [https://cbic-gst.gov.in/pdf/Circular_Refund_146.pdf](https://cbic-gst.gov.in/pdf/Circular_Refund_146.pdf) | 13-273 |
| 88 | primary | [https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/](https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/) | 13-274 |
| 89 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/authentication/generate_otp](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/authentication/generate_otp) | 13-276 |
| 90 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/save](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/save) | 13-277 |
| 91 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/common/gst_return_status) | 13-278, 13-279, 13-338, 13-420 |
| 92 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/file](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-1/file/file) | 13-280 |
| 93 | primary | [https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm](https://tutorial.gst.gov.in/userguide/returns/FAQs_IFF.htm) | 13-286, 13-316, 13-317, 13-318, 13-333, 13-341 |
| 94 | primary | [https://tutorial.gst.gov.in/downloads/E-invoice_Advisory_GSTR-1_v3.pdf](https://tutorial.gst.gov.in/downloads/E-invoice_Advisory_GSTR-1_v3.pdf) | 13-289, 13-290 |
| 95 | primary | [https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm](https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm) | 13-299 |
| 96 | primary | [https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) | 13-300, 13-301, 13-302 |
| 97 | primary | [https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf) | 13-303, 13-389, 13-399 |
| 98 | primary | [https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf) | 13-304, 13-335 |
| 99 | primary | [https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf) | 13-305, 13-306, 13-307, 13-308, 13-309, 13-310, 13-400 |
| 100 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-3b/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-3b/overview) | 13-311, 13-337, 13-421, 13-422 |
| 101 | primary | [https://tutorial.gst.gov.in/downloads/news/itc_pending_ledger.pdf](https://tutorial.gst.gov.in/downloads/news/itc_pending_ledger.pdf) | 13-312 |
| 102 | primary | [https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) | 13-313, 13-320 |
| 103 | primary | [https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm](https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm) | 13-314 |
| 104 | primary | [https://tutorial.gst.gov.in/userguide/inputtaxcredit/FAQs_itc04.htm](https://tutorial.gst.gov.in/userguide/inputtaxcredit/FAQs_itc04.htm) | 13-315 |
| 105 | primary | [https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf](https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf) | 13-321, 13-322, 13-334 |
| 106 | primary | [https://einv-apisandbox.nic.in/version1.03/Get_IRNdetailsbyDocDetails.html](https://einv-apisandbox.nic.in/version1.03/Get_IRNdetailsbyDocDetails.html) | 13-327 |
| 107 | primary | [https://einv-apisandbox.nic.in/version1.04/Sync-GSTIN-Details-from-CP.html](https://einv-apisandbox.nic.in/version1.04/Sync-GSTIN-Details-from-CP.html) | 13-328 |
| 108 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/itc_reclaim_closing_balance](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/itc_reclaim_closing_balance) | 13-339 |
| 109 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/rcm_closing_balance](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-3b/rcm_closing_balance) | 13-340 |
| 110 | official-vendor | [https://docs.mastersindia.co/gst-verification-api](https://docs.mastersindia.co/gst-verification-api) | 13-343 |
| 111 | official-vendor | [https://docs.mastersindia.co/gst-verification-api/search-gstin](https://docs.mastersindia.co/gst-verification-api/search-gstin) | 13-344 |
| 112 | official-vendor | [https://docs.mastersindia.co/gst-verification-api/e-invoice-status](https://docs.mastersindia.co/gst-verification-api/e-invoice-status) | 13-345 |
| 113 | official-vendor | [https://docs.mastersindia.co/gst-verification-api/gstin-search-by-pan-v2](https://docs.mastersindia.co/gst-verification-api/gstin-search-by-pan-v2) | 13-346 |
| 114 | official-vendor | [https://docs.mastersindia.co/gst-verification-api/track-return](https://docs.mastersindia.co/gst-verification-api/track-return) | 13-347 |
| 115 | official-vendor | [https://docs.mastersindia.co/gst-verification-api/api-count](https://docs.mastersindia.co/gst-verification-api/api-count) | 13-348 |
| 116 | primary | [https://tutorial.gst.gov.in/userguide/taxpayersdashboard/Search_HSN_SAC_Tax_Rates_manual.htm](https://tutorial.gst.gov.in/userguide/taxpayersdashboard/Search_HSN_SAC_Tax_Rates_manual.htm) | 13-349 |
| 117 | official-vendor | [https://docs.indiacompliance.app/docs/getting-started/india_compliance_account](https://docs.indiacompliance.app/docs/getting-started/india_compliance_account) | 13-350, 13-351, 13-352, 13-353, 13-354, 13-355 |
| 118 | primary | [https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf](https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf) | 13-356, 13-357 |
| 119 | primary | [https://tutorial.gst.gov.in/userguide/ledgers/FAQs_negativeliabilitystatement.htm](https://tutorial.gst.gov.in/userguide/ledgers/FAQs_negativeliabilitystatement.htm) | 13-358 |
| 120 | official-vendor | [https://einvoice6.gst.gov.in/content/public-keys/](https://einvoice6.gst.gov.in/content/public-keys/) | 13-359, 13-360 |
| 121 | official-vendor | [https://einvoice6.gst.gov.in/content/advisory-on-case-insensitivity-in-irn-generation-effective-june-1-2025/](https://einvoice6.gst.gov.in/content/advisory-on-case-insensitivity-in-irn-generation-effective-june-1-2025/) | 13-361, 13-362 |
| 122 | primary | [https://docs.ewaybillgst.gov.in/apidocs/version1.03/update-transporter.html](https://docs.ewaybillgst.gov.in/apidocs/version1.03/update-transporter.html) | 13-363, 13-364 |
| 123 | primary | [https://docs.ewaybillgst.gov.in/apidocs/downloads/API-interoperableservices.pdf](https://docs.ewaybillgst.gov.in/apidocs/downloads/API-interoperableservices.pdf) | 13-365 |
| 124 | primary | [https://docs.ewaybillgst.gov.in/Documents/Enhancement_of_Interoperable_EWB_Services.pdf](https://docs.ewaybillgst.gov.in/Documents/Enhancement_of_Interoperable_EWB_Services.pdf) | 13-366 |
| 125 | primary | [https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf](https://tutorial.gst.gov.in/offlineutilities/gsterrorandresolution/gstissuesandsuggestedsolutions.pdf) | 13-367, 13-368, 13-369, 13-370, 13-371, 13-372, 13-373, 13-374, 13-375, 13-376, 13-377, 13-388 |
| 126 | primary | [https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596799_340%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596799_340%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) | 13-378 |
| 127 | primary | [https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760529178_364%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760529178_364%20Advisory%20on%20reporting%20values%20in%20Table%203.2%20of%20GSTR-3B.pdf) | 13-379, 13-381 |
| 128 | primary | [https://cgstcustvmzone.gov.in/returns-advisory-on-reporting-values-in-table-3-2-of-gstr-3b/](https://cgstcustvmzone.gov.in/returns-advisory-on-reporting-values-in-table-3-2-of-gstr-3b/) | 13-380 |
| 129 | community | [https://www.caclubindia.com/forum/gst-portal-is-live-now-611496.asp](https://www.caclubindia.com/forum/gst-portal-is-live-now-611496.asp) | 13-390 |
| 130 | community | [https://github.com/resilient-tech/india-compliance/issues/2741](https://github.com/resilient-tech/india-compliance/issues/2741) | 13-391 |
| 131 | primary | [https://egazette.gov.in/WriteReadData/2026/277451.pdf](https://egazette.gov.in/WriteReadData/2026/277451.pdf) | 13-403, 13-404, 13-405 |
| 132 | primary | [https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf) | 13-406 |
| 133 | primary | [https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf) | 13-407 |
| 134 | primary | [https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf) | 13-408 |
| 135 | primary | [https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf) | 13-409 |
| 136 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/document](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/document) | 13-423 |
| 137 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/regenerate_gstr_2b](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/regenerate_gstr_2b) | 13-424 |
| 138 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/gstr_2b_regeneration_status](https://developer.sandbox.co.in/api-reference/gst/compliance/endpoints/taxpayer/gstr-2b/gstr_2b_regeneration_status) | 13-425, 13-426 |
| 139 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/public/overview) | 13-428, 13-429, 13-430, 13-431, 13-432 |
| 140 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/e-way-bill/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/e-way-bill/overview) | 13-433 |
| 141 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-2a/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-2a/overview) | 13-434, 13-435 |
| 142 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-9/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/gstr-9/overview) | 13-436, 13-437 |
| 143 | official-vendor | [https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview](https://developer.sandbox.co.in/api-reference/gst/compliance/guides/taxpayer/invoice-management-system/overview) | 13-438, 13-439, 13-440, 13-441, 13-442, 13-443, 13-444 |



## Audit corrections

An independent audit re-opened the sources for 75 of the 444 claims (a spread sample; every quote had already been found on its page by script). 70 were confirmed. The 5 below were not, and where this note and the correction differ, the correction stands. The claims ledger carries the same corrections.

| Claim | Verdict | Correction or note |
|---|---|---|
| 13-026 | claim overstated | TallyPrime reports a rejection when matching PINs yield zero distance. Enter the actual distance for same-PIN movements. Tally documents 1–100 km, and NIC’s direct e-way bill API allows up to 300 km for Line Sales. |
| 13-041 | claim overstated | TallyPrime can reject multi-selection for Part B in the Voucher Register. Use the e-Way Bill Register to select eligible transactions and update Part B with F7. |
| 13-176 | claim overstated | E-way bill error 283 says ₹5 crore and above. For B2B and export HSN reporting, the six-digit minimum applies above ₹5 crore of preceding-year aggregate turnover. Exactly ₹5 crore falls in the four-digit band under Notification 78/2020. |
| 13-291 | claim overstated | For GSTR-1’s e-invoice Excel download, zero records trigger a message, 1–499 download immediately and more than 500 require preparation. The FAQ leaves exactly 500 unspecified. |
| 13-331 | claim overstated | For a valid e-way bill eligible for vehicle updates, the current assigned transporter can change the vehicle number. The generator can do so when no transporter is assigned. Gold e-way bills exclude vehicle updates. |
