# Audit of rules as code and platform integrations

**26 December 2026** · 86 records · 45 distinct source URLs

## Verdicts by review reason

| Verdict | machine_not_found | machine_fetch_failed | sample_semantic_check | Total |
|---|---:|---:|---:|---:|
| confirmed | 12 | 46 | 22 | 80 |
| confirmed_alt_source | 0 | 0 | 0 | 0 |
| quote_missing | 0 | 0 | 0 | 0 |
| claim_overstated | 0 | 1 | 2 | 3 |
| wrong | 1 | 1 | 0 | 2 |
| outdated | 0 | 0 | 1 | 1 |
| unreachable | 0 | 0 | 0 | 0 |
| Total | 13 | 48 | 25 | 86 |

The review covers each claim, its value and any effective date. A match in an indexed copy of the same document counts as original-source evidence. Layout breaks and punctuation were ignored unless they changed a technical identifier. The [JSONL records](10-rules-as-code-platform-integrations.audit.jsonl) carry the source URLs for individual findings.

“Current” means accurate for the period claimed. Historical reports and announced future rules were assessed as dated statements. A scheduled obligation can be confirmed before commencement. Quote support and factual accuracy are separate tests, particularly when an official summary conflicts with the controlling notification.

## Findings requiring correction

| ID and original claim | Reason | Verdict | Evidence | Correction |
|---|---|---|---|---|
| [10-177](https://www.oecd.org/en/publications/cracking-the-code_3afe6ba5-en.html) OECD proposes official machine-consumable versions | machine_fetch_failed | claim_overstated | The abstract describes what Rules as Code proposes. The working paper explicitly warns readers against attributing its views to the OECD or its members. [Paper disclaimer](https://www.oecd.org/content/dam/oecd/en/publications/reports/2020/10/dechiffrer-le-code_d56cab77/3afe6ba5-en.pdf#page=3) | An OECD working paper describes Rules as Code as a proposal for governments to publish official machine-consumable versions of rules. |
| [10-189](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) India Code anchors commencement to November 13 (value includes sections 35–43) | machine_fetch_failed | wrong | The quote accurately reproduces India Code’s footnote. Its 35–43 range conflicts with G.S.R. 843(E)(a),(c) and the footnote’s own later listing of sections 36 and 37. The November anchor is correct. [Commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf#page=2) | India Code uses 13 November 2025. Under G.S.R. 843(E), sections 1(2), 2, 18–26, 35, 38–43 and 44(1) and (3) commenced then. Sections 36 and 37 are scheduled for 13 May 2027. |
| [10-264](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) NIC sandbox URL in matrix (`einvapisandbox.nic.in`) | machine_not_found | wrong | Both NIC columns show einv-apisandbox.nic.in. The supplied value drops a hostname hyphen. GSTN’s November 2026 brochure retains the hyphen. [2026 brochure](https://www.gstn.org.in/assets/mainDashboard/Pdf/IITF%202026/e-Invoice%20Brochure%20Design_5th%20Nov%2026.pdf#page=17) | The GSTN matrix lists https://einv-apisandbox.nic.in/ for both NIC IRP sandboxes. |
| [10-175](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) Zoho offers 20 September early application before legal effect | sample_semantic_check | outdated | The quoted row gives the update date alone. Adjacent text distinguishes changed transaction defaults from legal effect. This scheduling window ended in September 2025. [Zoho timing](https://www.zoho.com/in/books/kb/taxes/update-new-gst-rates.html) | For the September 2025 transition, Zoho Books offered a 20 September update to transaction defaults. The new rates took effect on 22 September 2025. |
| [10-198](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) Rule 13 targets government-specified SDF data | sample_semantic_check | claim_overstated | The quoted words qualify the transfer restriction in rule 13(4). The assessment, reporting and algorithm obligations in subrules (1)–(3) have no such limitation. [Rule 13](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf#page=29) | From 13 May 2027, rule 13(4) requires SDFs to keep data specified by the Central Government on committee recommendations, and associated traffic data, in India. Other rule 13 duties apply more broadly. |
| [10-330](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) EWB hold notice date (30 July 2026) | sample_semantic_check | claim_overstated | The API release-note entry is dated 30 July 2026. The linked GSTN hold advisory is dated 29 July. The quoted heading alone omits the hold language. [GSTN advisory](https://docs.ewaybillgst.gov.in/Documents/eWaybill_hold_Advisory.pdf#page=1) | GSTN dated the hold advisory 29 July 2026. The EWB API release notes recorded the hold on closure and mandatory Ship-to GSTIN on 30 July 2026. |

## Most consequential problems

1. **DPDP commencement and scope (10-189, 10-198).** Schedule sections 36 and 37 separately from the November 2025 provisions. The [Gazette notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf#page=2) and [government implementation update](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151&lang=2&reg=48) support 13 May 2027 for the 18-month tranche. For designated significant data fiduciaries, start the assessment cycle from designation or class inclusion. Apply the [rule 13(4) transfer restriction](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf#page=29) to specified data and its traffic data. Using that list to trigger all SDF controls would omit broader duties.
2. **NIC sandbox configuration (10-264).** Preserve the hyphen in `einv-apisandbox.nic.in` in configuration and connectivity tests. The [original matrix](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) and [November 2026 GSTN brochure](https://www.gstn.org.in/assets/mainDashboard/Pdf/IITF%202026/e-Invoice%20Brochure%20Design_5th%20Nov%2026.pdf#page=17) agree. Removing it changes the destination.
3. **Tax-rate scheduling (10-175).** Keep the date an administrator prepares rates separate from the date the tax calculation applies them. [Zoho’s transition instructions](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) describe early defaults, including for backdated transactions. Use the applicable statutory date for tax determination and test transactions on both sides of the [22 September 2025 change](https://gstcouncil.gov.in/sites/default/files/AAR/tarwani_soap_industries.pdf).
4. **E-way bill rollout (10-330, related confirmed item 10-277).** Track the [29 July hold](https://docs.ewaybillgst.gov.in/Documents/eWaybill_hold_Advisory.pdf#page=1) separately from the [30 July posting and November sandbox changes](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html). Leave closure and mandatory Ship-to GSTIN on hold pending further notice. Test 14-digit EWB and 11-digit consolidated numbers independently for the [proposed 1 January 2027 change](https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf#page=1).
