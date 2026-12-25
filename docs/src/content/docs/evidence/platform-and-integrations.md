---
title: "Platform, rules-as-code and integration evidence"
description: "Dated rule changes, Indian filing and payment interfaces, hosting obligations and tenant isolation patterns are compared against their sources."
sidebar:
  order: 12
---

This page compares rules engines, statutory updates, Indian filing and payment interfaces, and hosting controls. It uses automated quotation checks and an independent audit of failures and a sample. Dates distinguish legal effect, vendor releases and test availability.

## Key findings

- OpenFisca supports dated parameters, legislative references and expected future values. Open Policy Agent (OPA) retains the previous policy bundle when signature verification fails. (`10-039`, `10-040`, `10-041`, [openfisca.org](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html)) (`10-046`, `10-047`, [openpolicyagent.org](https://www.openpolicyagent.org/docs/management-bundles))
- For the September 2025 transition, Zoho Books offered a 20 September update to transaction defaults. The new rates took effect on 22 September 2025. (`10-175`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html))
- The Goods and Services Tax Network (GSTN) uses turnover **exceeding** the notified threshold. The ₹5 crore step started on 1 August 2023. IRIS describes a separate 30-day reporting rule at **₹10 crore and above** from 1 April 2025. (`10-185`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_overview.pdf)) (`10-084`, [IRIS IRP](https://einvoice6.gst.gov.in/content/wp-content/uploads/2023/05/GST-notification-10-central-tax-english-2023.pdf?x16745=)) (`10-029`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/))
- E-way bill generation uses 180 days from the document date. Extension uses 360 days from generation. Both limits date from 1 January 2025. (`10-214`, `10-215`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html))
- For tax deducted at source (TDS), the earlier of credit or payment selects the law where that test applies. Salary deduction follows payment. (`10-024`, `10-025`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq))
- An Account Aggregator (AA) cannot access customer account credentials or retain the financial information it retrieves. Consent can be revoked in part. (`10-124`, `10-327`, `10-328`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936))
- The Reserve Bank of India (RBI) distinguishes a payment gateway that handles no funds from a payment aggregator that settles collections with merchants. (`10-115`, `10-339`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896))
- Company electronic books must remain accessible in India at all times. The amended rule requires daily backups, and the backup servers must be physically in India. (`10-108`, `10-109`, [mca.gov.in](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open)) (`10-235`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_22_29_00008_201318_1517807327856&filename=OCR27.03.2014.pdf&type=rule))
- The Indian Computer Emergency Response Team (CERT-In) requires reporting listed incidents within six hours of notice and keeping a rolling 180 days of system logs in India. (`10-019`, `10-021`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf))
- The Digital Personal Data Protection (DPDP) Rules place Consent Manager registration in the one-year phase and the main operational rules in the eighteen-month phase. (`10-006`, `10-007`, `10-352`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf))
- PostgreSQL row-level security denies rows by default when enabled without a policy. Superusers and roles with `BYPASSRLS` bypass that protection. (`10-062`, `10-063`, [postgresql.org](https://www.postgresql.org/docs/current/ddl-rowsecurity.html))

## Representing and distributing rules

### Rules as code in public administration

An OECD working paper describes Rules as Code as a proposal for governments to publish official machine-consumable versions of rules. (`10-177`, [oecd.org](https://www.oecd.org/en/publications/cracking-the-code_3afe6ba5-en.html))

| Precedent | What it demonstrates | Evidence |
| --- | --- | --- |
| New Zealand discovery work | Proposes designing rules jointly across disciplines. | `10-178`, [digital.govt.nz](https://www.digital.govt.nz/blog/labplus-better-rules-for-government-discovery-report) |
| France | Government material records use of OpenFisca by Mes Aides and LexImpact. | `10-154`, [beta.gouv.fr](https://www.beta.gouv.fr/startups/openfisca.html) |
| Martin Fowler on bitemporal history | Actual time records when something happened. Record time tracks revisions to what was known about it. | `10-051`, `10-052`, [martinfowler.com](https://martinfowler.com/articles/bitemporal-history.html) |

### Engines and decision languages

| Engine or language | Documented behaviour | Evidence |
| --- | --- | --- |
| OpenFisca | A parameter can have values on multiple dates and carry an optional legislative reference. | `10-039`, `10-040`, [openfisca.org](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html) |
| OpenFisca | An example distinguishes an expected future value from a known value. | `10-041`, [openfisca.org](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html) |
| Catala | Uses literate programming to express legislation alongside executable logic. | `10-152`, [CatalaLang repository](https://github.com/CatalaLang/catala) |
| Blawx | Offers a web tool for declarative logic. | `10-153`, [Lexpedite repository](https://github.com/Lexpedite/blawx) |
| Camunda Decision Model and Notation (DMN) | The default policy for matching rows is `UNIQUE`. Collect and Rule Order allow multiple matching rules. | `10-042`, `10-043`, [docs.camunda.io](https://docs.camunda.io/docs/components/modeler/dmn/decision-table-hit-policy/) |
| Friendly Enough Expression Language (FEEL) | Aims to make expressions readable. | `10-044`, [docs.camunda.io](https://docs.camunda.io/docs/components/modeler/feel/what-is-feel/) |
| Drools | Keeps facts in working memory. | `10-045`, [docs.drools.org](https://docs.drools.org/latest/drools-docs/drools/rule-engine/index.html) |
| OPA | A signed bundle must pass verification before activation. Failure leaves the prior bundle active and reports an error. | `10-046`, `10-047`, [openpolicyagent.org](https://www.openpolicyagent.org/docs/management-bundles) |
| Common Expression Language (CEL) | Can access only data supplied by the host. It is not Turing complete. | `10-048`, [cel.dev](https://cel.dev/) |
| JsonLogic | Excludes loops and setters. | `10-049`, [jsonlogic.com](https://jsonlogic.com/) |
| GoRules ZEN | Offers visual decision tables, switches, expressions and functions. | `10-050`, [gorules repository](https://github.com/gorules/zen) |

### Tax content and calculation order

| Provider | Published behaviour | Evidence |
| --- | --- | --- |
| Stripe Tax | Applies discounts before calculating tax. | `10-053`, [docs.stripe.com](https://docs.stripe.com/tax/calculating) |
| Avalara | Allows alternative dates for calculating tax. | `10-301`, [developer.avalara.com](https://developer.avalara.com/products/avatax/api/models/CreateMultiDocumentModel/) |
| Anrok | Offers a calculator using current rates for a product sale. | `10-179`, [help-center.anrok.com](https://help-center.anrok.com/hc/en-us/articles/46227418672915-Manually-calculate-tax-using-the-Tax-calculator) |
| Vertex O Series | Describes monthly content updates. | `10-155`, [vertexinc.com](https://www.vertexinc.com/sites/default/files/2022-07/mm-vertex-o-series-data-sheet.pdf) |
| Sovos | Advertises automated indirect tax rule updates. | `10-156`, [sovos.com](https://sovos.com/global-tax-determination/) |
| Fonoa | Describes monitoring changes and assessing their impact. | `10-157`, [fonoa.com](https://www.fonoa.com/solutions/topics/tax-content-as-a-service) |
| NetSuite SuiteTax | Selects engines by tax nexus. | `10-162`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_4283864113.html) |
| NetSuite | Warns against treating SuiteTax enablement as reversible. | `10-281`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1513063459.html) |
| Oracle | Each combination of tax regime, configuration owner, tax and tax status must have unique default effective periods. | `10-163`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/financials/26d/faitx/tax-rate-setup.html) |

### Who can change the configuration

Odoo allows companies to use different fiscal localisations. A branch inherits its parent company’s localisation, and switching packages depends on whether entries have been posted. (`10-058`, `10-059`, [odoo.com](https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations.html))

<details><summary>Compare localisation, extension and deployment mechanisms</summary>

| Platform | Mechanism | Evidence |
| --- | --- | --- |
| Odoo | Companies can differ and branches follow the parent. A different fiscal package can be selected only before any entry has been posted. | `10-058`, `10-059`, [odoo.com](https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations.html) |
| Odoo Studio | Offers customisation without writing code. | `10-057`, [odoo.com](https://www.odoo.com/documentation/19.0/applications/studio.html) |
| ERPNext | Documents a separate India Compliance app. | `10-164`, [docs.frappe.io](https://docs.frappe.io/erpnext/india-compliance-app) |
| ERPNext | Supports multiple levels of workflow approval. | `10-300`, [docs.frappe.io](https://docs.frappe.io/erpnext/user/manual/en/workflows) |
| Frappe | Creating a DocType generates a JavaScript Object Notation (JSON) object and a table. | `10-054`, [docs.frappe.io](https://docs.frappe.io/framework/user/en/basics/doctypes) |
| Frappe | Fixtures synchronise records through JSON. | `10-055`, [docs.frappe.io](https://docs.frappe.io/framework/user/en/python-api/hooks) |
| Frappe | Uses RestrictedPython for server scripts. | `10-056`, [docs.frappe.io](https://docs.frappe.io/framework/user/en/desk/scripting/server-script) |
| Microsoft Dynamics 365 Finance | New Regulatory Configuration Service (RCS) provisioning stopped at general availability of 10.0.39. | `10-159`, [learn.microsoft.com](https://learn.microsoft.com/en-us/dynamics365/finance/localizations/global/rcs-overview) |
| Microsoft Studio | Imports configurations from Dataverse to create a separate version. Configurations include Electronic reporting (ER) formats and mappings. | `10-160`, `10-161`, [learn.microsoft.com](https://learn.microsoft.com/en-us/dynamics365/finance/localizations/rcs-lcs-repo-dep-faq) |
| Salesforce | Identifies custom objects and fields by `fullName`. | `10-226`, [developer.salesforce.com](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-metadata.html) |
| Salesforce | The command-line interface retrieves and deploys metadata. | `10-280`, [developer.salesforce.com](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-develop-any-org.html) |
| ServiceNow | Recommends staging tests and committing related fixes in creation order. | `10-227`, `10-228`, [servicenow.com](https://www.servicenow.com/docs/r/zurich/application-development/system-update-sets/update-set-create-test-move-custom.html?contentId=ylUzT1on6uQXkQU~~J5eOw) |

</details>

## Statutory changes and vendor releases

### September 2025 Goods and Services Tax changes

| Date or question | Evidence of the change | Evidence |
| --- | --- | --- |
| 3 September 2025, 11:28 PM | Publication time of the Goods and Services Tax (GST) Council questions and answers. | `10-165`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560&lang=2&reg=3) |
| 17 September 2025 | A Chhattisgarh advance ruling cites Notification 9/2025-Integrated Tax (Rate), effective 22 September 2025. | `10-180`, `10-347`, [gstcouncil.gov.in](https://gstcouncil.gov.in/sites/default/files/AAR/tarwani_soap_industries.pdf) |
| 22 September 2025 | General start date in the Council guidance. It excepts cigarettes, chewing tobacco products such as zarda, unmanufactured tobacco and beedi. | `10-166`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560&lang=2&reg=3) |
| Rate structure | The Press Information Bureau describes two main slabs of 5% and 18% and a special 40% rate on luxury and sin goods. | `10-167`, `10-168`, [pib.gov.in](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=159075&id=159075&lang=1&reg=3) |
| Supply before the change, invoice and payment afterwards | Under section 14(a)(i) of the Central GST Act, 2017, use the earlier of payment receipt and invoice issue. | `10-169`, `10-369`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560&lang=2&reg=3) |
| Supply and receipt before the change, invoice afterwards | Use the date payment was received. | `10-299`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560&lang=2&reg=3) |

### How vendors handled the transition

| Vendor | What changed | Evidence |
| --- | --- | --- |
| TallyPrime | Allows a GST rate revision with an effective date. | `10-170`, [help.tallysolutions.com](https://help.tallysolutions.com/gst-master-setup/india-gst-rate-setup-tally/) |
| TallyPrime | The guide displays an update on 22 September 2025 and uses `Alt+W` for rate history. | `10-231`, `10-232`, [tallysolutions.com](https://tallysolutions.com/gst/gst-rate-change-how-to-update-gst-rates-in-tallyprime/%3Fsrsltid%3DAfmBOooDIaCEkiW1oJE9-XYSgvnFVTIJhwJuSpWj_Is7djDSJLQjWi80) |
| Zoho Books | The GST Slabs Redefined banner offered scheduling. The guide asked users to update by 22 September 2025. | `10-171`, `10-172`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-new-gst-rates.html) |
| Zoho Books | For the September 2025 transition, Zoho Books offered a 20 September update to transaction defaults. The new rates took effect on 22 September 2025. | `10-175`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) |
| Zoho Books | 21 September 2025 was another update option. | `10-176`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) |
| Zoho Books | More than 250 items suppressed the preview. A transaction dated before the scheduled update could default to the new rate. | `10-173`, `10-174`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) |
| Marg ERP | The instructions name 22 September 2025 as the effective date and ask for the latest update labelled GST PFO. | `10-181`, `10-182`, [care.margcompusoft.com](https://care.margcompusoft.com/margerp/gstr-setting/185726/1/how-to-update-gst-tax-rate-of-all-items-in-marg-erp-software) |
| Marg ERP | Back up the financial year and replace the old rate with the new one. | `10-183`, `10-184`, [care.margcompusoft.com](https://care.margcompusoft.com/margerp/gstr-setting/185726/1/how-to-update-gst-tax-rate-of-all-items-in-marg-erp-software) |
| IRIS | The production tax rate master added 40% on 21 September 2025. | `10-032`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |

### Release dates and form changes

<details><summary>See the full sequence of BUSY and TallyPrime release examples</summary>

| Date or period | Release | Documented scope | Evidence |
| --- | --- | --- | --- |
| From May 2025 | BUSY | Table 12 separates Harmonized System of Nomenclature (HSN) data into business-to-business (B2B) and business-to-consumer (B2C) categories. | `10-366`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| 11 September 2025 | BUSY 21 release 273 | Dated statutory release entry. | `10-312`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| 9 October 2025 | BUSY 21 release 274 | The GSTR-7 report breaks invoices down by voucher and adds Voucher No., Voucher Date and Invoice Value. | `10-313`, `10-314`, `10-382`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| 7 February 2026 | BUSY 21 release 277 | Dated release entry. | `10-315`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| 12 February 2026 | BUSY 21 release 278 | Changes GST calculations for most tobacco products and Pan Masala. The vendor dates the amendments to 1 February 2026. | `10-316`, `10-317`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| 22 February 2026 | BUSY 21 release 279 | Dated release entry. | `10-318`, [download2.busy.in](https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf) |
| Download listing | BUSY 21 | The separate download page labels Release 15.0. | `10-234`, [busy.in](https://busy.in/download/) |
| 12 October 2026 | TallyPrime 7.2 | Supports Protean File Validation Utility (FVU) Tool 1.2. | `10-307`, `10-308`, [help.tallysolutions.com](https://help.tallysolutions.com/release-notes-tallyprime-7-2/) |
| 12 October 2026 | TallyPrime 7.2 | Non-salary TDS and tax collected at source (TCS) returns use Forms 144, 143 and 140. Salary TDS uses Form 138. | `10-309`, [help.tallysolutions.com](https://help.tallysolutions.com/release-notes-tallyprime-7-2/) |
| 12 October 2026 | TallyPrime 7.2 | Challan Details and Deductee Details add Interest Allocation, Others Allocation and Date of Payment. | `10-310`, [help.tallysolutions.com](https://help.tallysolutions.com/release-notes-tallyprime-7-2/) |
| 12 October 2026 | TallyPrime 7.2 | E-invoicing and e-way bill login sessions can last up to 30 days. | `10-311`, [help.tallysolutions.com](https://help.tallysolutions.com/release-notes-tallyprime-7-2/) |

</details>

### Income-tax transition on 1 April 2026

| Event | Treatment in the department guidance | Evidence |
| --- | --- | --- |
| Year selection | The Income-tax Act, 1961 continues to govern tax years beginning before 1 April 2026. Tax Year terminology starts with income earned in financial year 2026–27. | `10-022`, `10-023`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act-faq) |
| Credit in March 2026 and payment in April 2026 | Where the earlier-event TDS test applies, the March credit determines the governing Act. | `10-024`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq) |
| Salary | Deduction occurs at payment. | `10-025`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq) |
| Contract example | Using section 194C in place of section 393(1), table serial number 6(i), can cause processing errors. | `10-026`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq) |

## E-invoicing

### Thresholds and dates

GSTN tests whether turnover on a Permanent Account Number (PAN) basis **exceeds** the notified amount in any preceding financial year since 2017–18. Notification 10/2023-Central Tax dated 10 May 2023 substituted five crore rupees for ten crore rupees. (`10-185`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_overview.pdf)) (`10-084`, `10-346`, [IRIS IRP](https://einvoice6.gst.gov.in/content/wp-content/uploads/2023/05/GST-notification-10-central-tax-english-2023.pdf?x16745=))

| Effective date | Notification and date | Turnover threshold in IRIS history | Evidence |
| --- | --- | --- | --- |
| 1 October 2020 | 61/2020, 20 July 2020 | ₹500 crore | `10-078`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| 1 January 2021 | 88/2020, 10 November 2020 | ₹100 crore | `10-079`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| 1 April 2021 | 05/2021, 8 March 2021 | ₹50 crore | `10-080`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| 1 April 2022 | 01/2022, 24 February 2022 | ₹20 crore | `10-081`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| 1 October 2022 | 17/2022, 1 August 2022 | ₹10 crore | `10-082`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| 1 August 2023 | 10/2023, 10 May 2023 | ₹5 crore | `10-083`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |

| Test | Period or boundary | Evidence |
| --- | --- | --- |
| Annual aggregate turnover (AATO) | Review preceding financial years from 2017–18 onwards. | `10-085`, [IRIS IRP](https://einvoice6.gst.gov.in/content/einvoice-mandate/) |
| IRIS reporting window from 1 April 2025 | AATO of ₹10 crore and above requires reporting within 30 days from invoice date. This covers invoices, credit notes and debit notes. | `10-029`, `10-030`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |

### Choosing an Invoice Registration Portal

Enabled taxpayers must register on one of six Invoice Registration Portals (IRPs) before reporting. GSTN lists a direct application programming interface (API), a GST Suvidha Provider (GSP) or an enterprise resource planning (ERP) system as routes. (`10-086`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_overview.pdf)) (`10-092`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf))

| Portal | Host or listing | Evidence |
| --- | --- | --- |
| 1 and 2 | `einvoice1.gst.gov.in` and `einvoice2.gst.gov.in` | `10-087`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_overview.pdf) |
| National Informatics Centre (NIC) | GSTN’s matrix lists NIC1 and NIC2 alongside the four private portals. | `10-263`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |
| 3, Cygnet | `einvoice3.gst.gov.in` | `10-088`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) |
| 4, Clear | `einvoice4.gst.gov.in` | `10-089`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) |
| 5, EY | `einvoice5.gst.gov.in` | `10-090`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) |
| 6, IRIS | `einvoice6.gst.gov.in` | `10-091`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf) |

### Access terms in the 29 November 2023 snapshot

GSTN compared six portals on 29 November 2023. They do not establish a December 2026 entitlement. (`10-262`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf))

| Route | Historical terms | Evidence |
| --- | --- | --- |
| NIC testing | The GSTN matrix lists `einv-apisandbox.nic.in` for both NIC IRP sandboxes. | `10-264`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |
| NIC direct API | Registration option at turnover of ₹100 crore or more. | `10-265`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |
| Cygnet | Direct registration at ₹100 crore or more. The matrix listed no call cap for subscribers. | `10-266`, `10-268`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |
| Clear | Access for eligible e-invoicing taxpayers with no stated usage limit. | `10-267`, `10-332`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |
| Core APIs | Listed as free on the respective portals. | `10-269`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |

### Credentials and onboarding

IRIS asks for a test GST identification number (GSTIN) before production application. Production calls use a client identifier (ID) and secret. (`10-094`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/)) (`10-271`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/api-credentials/))

| Route | Access step | Evidence |
| --- | --- | --- |
| GSP | The GSP route uses the provider’s client ID and client secret. | `10-270`, [gstn.org.in](https://gstn.org.in/assets/mainDashboard/Pdf/GST%20e-invoice%20System%20-%20FAQs%20-%20Version%201.4%20Dt.%2030-3-2021.pdf) |
| Clear’s older IRP guide | Verify a one-time password (OTP) on the registered number, select Through GSP and use the listed name DEFMACRO SOFTWARE PRIVATE LIMITED. | `10-358`, `10-359`, `10-383`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/e-invoicing-gsp-api/getting-started-with-einv-gsp-api/how-to-register-einv-gsp-on-irp) |
| IRIS | Identifies itself as an authorised GSP. | `10-360`, [IRIS IRP](https://einvoice6.gst.gov.in/content/about-us/) |
| IRIS sandbox | OTP verification grants access. The production application requires at least one test GSTIN. | `10-093`, `10-094`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/) |
| IRIS portal | Multi-factor authentication setup became mandatory on 10 July 2025. | `10-031`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |
| IRIS production | Core calls require the production client ID and client secret. | `10-271`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/api-credentials/) |
| IRIS core API | Requires an authentication token. | `10-259`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/overview-of-core-apis/) |
| IRIS pricing | Core APIs are free after onboarding. Premium value-added services are usage-priced. | `10-223`, `10-224`, [IRIS IRP](https://einvoice6.gst.gov.in/content/e-invoice-apis-for-solution-providers/) |

### IRIS validation changes in 2026

| Date | Validation or supply type | Evidence |
| --- | --- | --- |
| 1 February 2026 | The retail sale price (RSP) relaxation requires at least one line with a notified HSN and a document dated on or after 1 February 2026. | `10-187`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |
| 1 February 2026 | The relaxation suppresses 2194 for total item value mismatch, 2234 for central/state GST mismatch and 2235 for integrated GST mismatch. | `10-188`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |
| 22 December 2026 | Reverse charge mechanism (RCM) self-invoice code `RCMDOM` covers inward supplies from an unregistered domestic supplier. | `10-033`, `10-034`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |
| 22 December 2026 | `RCMIMP` covers imported services. API requests require Origin Country and it cannot be `IN`. | `10-035`, `10-186`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |
| 22 December 2026 | For both supply types the supplier GSTIN should be `URP` and the buyer GSTIN should match the login GSTIN. | `10-036`, [IRIS IRP](https://einvoice6.gst.gov.in/content/release-notes/) |

## GST returns, verification and e-way bills

### Return preparation and GSP versions

| Route | Access, version or limit | Evidence |
| --- | --- | --- |
| Offline returns tool | Import Excel templates and upload JSON to the GST portal. | `10-103`, `10-104`, [GST portal](https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf) |
| GSTR-1 | Report special economic zone (SEZ) supplies in the B2B section with the appropriate SEZ flag. | `10-279`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm) |
| ClearTax | Advertises G1–G9 filing through an application service provider (ASP) and GSP solution. | `10-158`, [cleartax.in](https://cleartax.in/enterprise) |
| Clear GST GSP | Sandbox host `api-sandbox.clear.in` and production host `api.clear.in`. | `10-355`, `10-356`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/gst-gsp-api/gst-gsp-api-reference) |
| Clear sandbox | The guide describes fortnightly GSTN processing of requests to create sandbox GSTIN credentials. | `10-357`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/gst-gsp-api/gst-gsp-api-reference) |
| Clear GST references | Lists GST 2.0 and marks GST 1.0 deprecated. | `10-372`, `10-373`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/gst-gsp-api/gst-gsp-api-reference) |
| Clear file upload | The GST File Upload API Reference is marked deprecated. | `10-371`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/gst-api-1/gst-api-reference/file-upload-api-reference) |
| Clear Finance Cloud token requests | 288 requests per day per API client secret, resetting at midnight Coordinated Universal Time (UTC). | `10-361`, `10-362`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/clear-finance-cloud/cfc-api-reference/generate-access-token-api) |

### Registration verification

| Provider | Scope and cost | Evidence |
| --- | --- | --- |
| IRIS | GSTIN details include address, registration date and type. A sync operation refreshes changed details. | `10-221`, `10-222`, [IRIS IRP](https://einvoice6.gst.gov.in/content/kb/get-gstin-details/) |
| Setu | Uses `x-client-id` and `x-client-secret`. Hosts are `dg-sandbox.setu.co` for testing and `dg.setu.co` for production. | `10-364`, `10-365`, [docs.setu.co](https://docs.setu.co/data/gst/quickstart) |
| GSTZen validator | Annual prices are ₹3,500 for 5,000 calls, ₹5,000 for 10,000 or ₹8,250 for 25,000. Taxes are extra and renewal prices can change. | `10-260`, `10-261`, [gstzen.in](https://gstzen.in/gst-validator-api-pricing-details) |

### E-way bill access and document limits

| Check | Published requirement | Evidence |
| --- | --- | --- |
| Generation | The e-way bill (EWB) portal lists schema v1.03 and a sandbox to inspect API results. | `10-037`, `10-038`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/) |
| Direct integration volume | The prerequisites refer to around 10,000 transactions per month per GSTIN. | `10-293`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html) |
| Production access | Test all activities in pre-production. The allowlist accepts at most 3 Indian static Internet Protocol (IP) addresses. | `10-294`, `10-295`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html) |
| Authentication | The old authentication API is deprecated. The replacement encrypts the complete payload with the public key. | `10-216`, `10-217`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Generation from 1 January 2025 | Within 180 days of the document date. | `10-214`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Extension from 1 January 2025 | Within 360 days of EWB generation. | `10-215`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Services | Documents containing only a Services Accounting Code (SAC) cannot generate an EWB. | `10-218`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |

### Changes on hold or in testing

| Status | Change | Evidence |
| --- | --- | --- |
| July 2026 hold | GSTN dated the hold advisory 29 July 2026. The EWB API release notes recorded the hold on closure and mandatory Ship-to GSTIN on 30 July 2026. | `10-330`, `10-278`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| 21 November 2026 | The release note adds Metro Rail as a transport mode. | `10-331`, `10-298`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Sandbox | E-Way Bill 2 and E-Invoice 2 sandbox APIs support 14-digit EWB numbers and 11-digit consolidated EWB numbers. | `10-276`, `10-277`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html) |
| Announcement | The public announcement also lists the 14-digit and 11-digit widths. | `10-350`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/announcements.html) |

## Income tax, company filings and other public interfaces

### Income-tax return access

| Role or operation | Published interface | Evidence |
| --- | --- | --- |
| E-return intermediary (ERI) Type 1 | Qualified tax professionals act for taxpayers and prepare returns. | `10-095`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| ERI Type 2 | Tax software providers act for taxpayers via an API gateway. | `10-096`, `10-098`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| ERI Type 3 | Providers supply tax preparation software and use a web API. | `10-097`, `10-098`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| Type 2 credentials | `ClientID`, Client Secret, `ERIUserID` and `ERIPassword`. | `10-099`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| Session identification | The `AUTH` token is sent as a cookie. | `10-349`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| Inactivity periods | 24 hours for Type 2 and 45 minutes for Type 3. | `10-348`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf) |
| Taxpayer consent | Required to add a client and to prefill details. | `10-100`, `10-101`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/api-specifications) |
| Filing resources | The page lists `PreFillSchemaJSON_V6.5.zip` and the income-tax return (ITR) operation Validate and Submit ITR. | `10-102`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/api-specifications) |
| Non-individual verification | The department identifies the Principal Contact’s digital signature certificate (DSC) for ITR and statutory form verification. | `10-243`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/register-digital-signature-certificate?mobile-app=1) |

### Statements, TDS and identity checks

| Service | Data or access rule | Evidence |
| --- | --- | --- |
| Annual Information Statement (AIS) | Download as a Portable Document Format (PDF) file, JSON or comma-separated values (CSV). | `10-027`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/ais-faq) |
| Form 26AS | From assessment year 2023–24 the department says Form 26AS on the TRACES portal shows only TDS and TCS information. | `10-028`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/ais-faq) |
| TallyPrime 7.2 | Protean FVU 1.2 support covers Forms 144, 143, 140 and 138. | `10-308`, `10-309`, [help.tallysolutions.com](https://help.tallysolutions.com/release-notes-tallyprime-7-2/) |
| Protean | Offers software-based PAN verification through an API. | `10-219`, [tinpan.proteantech.in](https://tinpan.proteantech.in/faqs/online-pan-verification/faq-pan-verify-general.html) |
| PAN applications | Protean specifies new application forms from 1 April 2026. | `10-335`, [tinpan.proteantech.in](https://tinpan.proteantech.in/services/pan/pan-index.html) |
| Bulk PAN and Tax Deduction and Collection Account Number (TAN) | The department’s bulk service is for external agencies. | `10-272`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/how-to-verify-bulk-pan-tan) |
| Bulk PAN template | Up to 100 CSV entries. Use `DD-MMM-YYYY` for birth, incorporation or formation date. Successful validation produces JSON. | `10-273`, `10-274`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/how-to-verify-bulk-pan-tan) |
| Names | Last name is mandatory for individuals and organisation name for non-individuals. | `10-275`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/help/how-to-verify-bulk-pan-tan) |

### Other portals and file formats

| Interface | Documented route | Evidence |
| --- | --- | --- |
| Ministry of Corporate Affairs (MCA) V3 | Vendors must use the latest schema address for all taxonomies in the new eXtensible Business Reporting Language (XBRL) validation tool. | `10-333`, [mca.gov.in](https://www.mca.gov.in/content/mca/global/en/home.html) |
| Controller of Certifying Authorities | eSign authenticates through an electronic Know Your Customer service. | `10-363`, [cca.gov.in](https://cca.gov.in/eSign.html) |
| ICEGATE customs portal | Advertises API integration. | `10-296`, [icegate.gov.in](https://www.icegate.gov.in/) |
| ICEGATE certificates | Lists DSC update guidance dated 22 December 2025. | `10-297`, [icegate.gov.in](https://www.icegate.gov.in/icegate-services/registration) |
| Employees’ Provident Fund Organisation | An archived Electronic Challan-cum-Return layout uses `#~#` as the field separator. This is a legacy example. | `10-258`, [epfindia.gov.in](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/ECR_ForEmployers_FileStructure--OLD.pdf) |
| Employees’ State Insurance Corporation | Consolidated monthly contributions for multiple subcodes can use a common Excel sheet. | `10-220`, [portal.esic.gov.in](https://portal.esic.gov.in/InsuranceGlobalWebV4/ESICInsurancePortal/Documents/consolidated_mc_%26_edit_mc_helpfile.pdf) |
| Udyam | Describes registration as free and paperless. | `10-334`, [udyamregistration.gov.in](https://udyamregistration.gov.in/) |

## Bank accounts and payment interfaces

### Account Aggregator eligibility and consent

The RBI defines a Financial Information User (FIU) as an entity registered with and regulated by a financial sector regulator. Sahamati reports 130+ Financial Information Providers (FIPs) connected to at least one AA, including banks, non-banking financial companies (NBFCs) and insurers. (`10-122`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936)) (`10-254`, `10-255`, [sahamati.org.in](https://sahamati.org.in/fip-aa-mapping/))

| Question | Documented boundary | Evidence |
| --- | --- | --- |
| Who can supply GST data? | The RBI includes GSTN as a FIP. | `10-131`, [RBI](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12412&Mode=0) |
| Which returns? | Form GSTR-1 and Form GSTR-3B. | `10-123`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| Which deposit accounts? | Fixed, savings, recurring and current accounts. | `10-374`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| Which investments? | Equity shares, bonds, debentures, mutual fund units and exchange traded funds. | `10-375`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| What other information? | Insurance policies and National Pension System balances. | `10-376`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| What does consent identify? | The nature of information requested, collection purpose and recipients, if any. | `10-377`, `10-125`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| What dates and identity? | Creation and expiry dates and the NBFC-AA’s identity and signature or digital signature. | `10-126`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| Can consent change? | The customer can revoke consent for parts of the information. | `10-328`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| Who holds credentials? | The NBFC-AA cannot access customer authentication credentials for accounts with FIPs. | `10-124`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |
| Can the aggregator keep a copy? | Financial information retrieved from FIPs cannot reside with the NBFC-AA. | `10-327`, [RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936) |

### Banks and connected payment services

<details><summary>Compare the bank routes, testing options and approval steps</summary>

| Bank or provider | Published access or action | Evidence |
| --- | --- | --- |
| ICICI Bank | Retrieve account balances and statements. | `10-200`, [icici.bank.in](https://www.icici.bank.in/personal-banking/blogs/accounts/current-account/api-banking-icici) |
| HDFC Bank | Corporate users initiate an ERP payment through the aggregator. | `10-201`, [developer.hdfc.bank.in](https://developer.hdfc.bank.in/corporate-aggregator-payment-v1) |
| Axis Bank NEO Connect | Offers transaction banking APIs. | `10-202`, [axis.bank.in](https://www.axis.bank.in/corporate/neo-by-axis-bank/neo-connect) |
| IDFC FIRST Bank | Offers API testing through its API Suite. | `10-203`, [idfcfirst.bank.in](https://www.idfcfirst.bank.in/wholesale-banking/cms/channels/api-host) |
| Kotak NetIT | Host-to-host integration with the customer’s ERP. | `10-204`, [kotak.bank.in](https://www.kotak.bank.in/en/corporate/cash-management-services/digital-payments/h2h-payments.html) |
| State Bank of India, Yono Business | Registration starts on the Sandbox API hub. | `10-206`, [yonobusiness.sbi.bank.in](https://yonobusiness.sbi.bank.in/assets/Whatsnew/Whats-new.html) |
| Yono Business | Direct posting or submission to a checker for approval. | `10-205`, [yonobusiness.sbi.bank.in](https://yonobusiness.sbi.bank.in/assets/Whatsnew/Whats-new.html) |
| OPEN | Initiate one or more payouts in a batch. Confirm the OTP through the Submit API. | `10-207`, [docs.enterprise-connected-banking.open.money](https://docs.enterprise-connected-banking.open.money/reference/fund-transfer-initiate-single-bulk) |
| RazorpayX | An idempotency key identifying a repeat request is mandatory for all payout requests from 15 March 2025. | `10-073`, [razorpay.com](https://razorpay.com/docs/api/x/payouts/) |
| RazorpayX | Supports a virtual payment address (VPA) as a destination and documents a test-key route. | `10-074`, `10-075`, [razorpay.com](https://razorpay.com/docs/api/x/payouts/) |
| Cashfree v2 | The sample uses `x-client-id` and `x-client-secret` headers. | `10-076`, [cashfree.com](https://www.cashfree.com/docs/api-reference/payouts/v2/transfers-v2/standard-transfer-v2) |
| Cashfree | The sample receipt includes `transfer_id`, `cf_transfer_id` and status `RECEIVED`. | `10-077`, [cashfree.com](https://www.cashfree.com/docs/api-reference/payouts/v2/transfers-v2/standard-transfer-v2) |
| Razorpay Smart Collect | Creates customer identifiers on demand for bank transfer receipts. | `10-139`, [razorpay.com](https://razorpay.com/docs/payments/smart-collect/) |
| Decentro | Virtual Account Collections v3 documents virtual account creation. | `10-140`, [docs.decentro.tech](https://docs.decentro.tech/docs/virtual-accounts) |
| M2P | Describes an API banking core for deposits, payments, lending and cards. | `10-142`, [m2pfintech.com](https://m2pfintech.com/) |

</details>

### Unified Payments Interface limits

The National Payments Corporation of India (NPCI) circular OC185B distinguishes enhanced limits for verified merchants from person-to-person (P2P) transfers under existing guidelines. Banks retain discretion over internal limits. (`10-127`, `10-128`, `10-367`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf))

| Instrument | Rule or capability | Evidence |
| --- | --- | --- |
| Unified Payments Interface (UPI), OC185B | Refers to ₹5 lakh per transaction for categories aligned to tax payments. Compliance deadline 15 September 2025. | `10-130`, `10-129`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf) |
| OC185B scope | Enhanced limits apply to verified merchants. Banks may set lower internal limits. | `10-127`, `10-128`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf) |
| P2P | The per-transaction limit continues under existing guidelines. | `10-367`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf) |
| UPI 123Pay, OC209 | On 25 October 2024 the per-transaction limit rose to ₹10,000. Channels include voice and proximity sound payments. | `10-248`, `10-249`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_NO_209_FY_24_25_Guidelines_on_UPI_features_for_UPI_123_Pay_028aef71ad.pdf) |
| UPI AutoPay | A mandate supports recurring payments. | `10-250`, [NPCI](https://www.npci.org.in/PDF/npci/digital-press-kit/UPI-AutoPay-Brand-Guidelines.pdf) |
| Credit line, paragraph 11.1 | UPI can draw on a sanctioned credit line with prior individual consent. The provision excludes payment banks and regional rural banks. | `10-251`, `10-252`, `10-253`, [RBI](https://rbi.org.in/Scripts/NotificationUser.aspx/www.mastercirculars.rbi.org.in/Scripts/NotificationUser.aspx?Id=13808&Mode=0) |

### Razorpay’s UPI Collect change

| Date or exception | Provider guidance | Evidence |
| --- | --- | --- |
| 28 February 2026 | Razorpay deprecated UPI Collect. Non-exempt integrations must move to UPI Intent or a quick response (QR) code. | `10-135`, `10-138`, [razorpay.com](https://razorpay.com/docs/payments/payment-methods/upi/) |
| Market and device exceptions | Merchant category codes 6012 and 6211 for initial public offerings and secondary market transactions, plus iOS mobile app and mobile web transactions. | `10-136`, [razorpay.com](https://razorpay.com/docs/payments/payment-methods/upi/) |
| Other exceptions | UPI mandate execution, modification and revocation only, eRupi vouchers and cross-border payment aggregator businesses. | `10-137`, [razorpay.com](https://razorpay.com/docs/payments/payment-methods/upi/) |

### Recurring collections, bill payment and invoice finance

| Service | Published scope | Evidence |
| --- | --- | --- |
| National Automated Clearing House (NACH) | Frequent, repetitive, high-volume, low-value interbank debit and credit transactions. | `10-244`, [NPCI](https://www.npci.org.in/uploads/Product_Booklet_5_f2e22ecd58.pdf) |
| Setu | Offers UPI and Bharat Bill Payment System (BBPS) collections. | `10-141`, [docs.setu.co](https://docs.setu.co/) |
| Bharat BillPay B2B | The launch names MyJio, biller Arzooo and Axis Bank as the Biller Operating Unit. | `10-245`, [NPCI](https://www.npci.org.in/PDF/npci/press-releases/2023/NBBL-Press-Release-NPCI-Bharat-BillPay-Forays-into-B2B-Category-Offers-Payments-and-Collections-for-Businesses.pdf) |
| Bharat BillPay B2B | The announcement includes grouped payments and partial payments. | `10-246`, `10-247`, [NPCI](https://www.npci.org.in/PDF/npci/press-releases/2023/NBBL-Press-Release-NPCI-Bharat-BillPay-Forays-into-B2B-Category-Offers-Payments-and-Collections-for-Businesses.pdf) |
| Trade Receivables Discounting System (TReDS) | A factoring unit represents an invoice. | `10-208`, [RBI](https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138) |
| RXIL | Presents a TReDS platform. | `10-336`, [rxil.in](https://www.rxil.in/) |
| Invoicemart | Operates a TReDS platform. | `10-337`, [invoicemart.com](https://www.invoicemart.com/about-us/overview) |
| TReDS directions, 23 June 2026, paragraph 20 | Discounted factoring units are without recourse to the seller. | `10-209`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13526) |
| Paragraph 21 | The insurance premium cannot be charged to the seller. | `10-210`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13526) |

## Payment roles and sector-specific hosting rules

### Payment gateways and aggregators

The RBI payment aggregator (PA) direction dated 15 September 2025 defaults to immediate effect. The reviewed version shows an update on 11 November 2026. (`10-134`, `10-368`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896))

| Role or stage | Rule | Evidence |
| --- | --- | --- |
| Payment gateway | Processes a payment transaction without handling funds. | `10-115`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |
| Payment aggregator | Subsequently settles collected funds with merchants. | `10-339`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |
| Non-bank PA | Must seek authorisation and be incorporated in India under the Companies Act, 2013. | `10-116`, `10-117`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |
| Application | Minimum net worth of ₹15 crore at application. | `10-118`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |
| After authorisation | Reach ₹25 crore minimum net worth by the end of the third financial year of grant. | `10-119`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |
| Section 16 | A non-bank PA needs a separate escrow account with a Scheduled Commercial Bank in India. | `10-340`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896) |

### Storage, outsourcing and cloud use

| Scope | Requirement | Evidence |
| --- | --- | --- |
| RBI payment system storage circular, 2018 | System providers must store the entire payment system data in India. The original compliance period was six months. | `10-132`, `10-329`, [RBI](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244) |
| Foreign leg | An overseas copy for the foreign leg is permitted if required. | `10-133`, [RBI](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244) |
| RBI technology outsourcing, 1 October 2023 | The regulated entity’s contract must provide data access and audit rights extending to subcontractors. | `10-120`, `10-121`, [RBI](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12486) |
| RBI Digital Lending Directions, 8 May 2025, paragraph 13(iv) | The regulated entity must ensure storage on Indian servers. If processed abroad, data must be deleted abroad and brought back to India within 24 hours of processing. | `10-211`, `10-212`, [RBI](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12848&Mode=0) |
| Securities and Exchange Board of India (SEBI), section 67.3 | The cloud framework covers stock brokers and depository participants among regulated entities. | `10-213`, `10-284`, [sebi.gov.in](https://www.sebi.gov.in/sebi_data/attachdocs/jun-2025/1750158789381.pdf) |
| Section 67.4 | Immediate compliance for new onboarding. | `10-285`, [sebi.gov.in](https://www.sebi.gov.in/sebi_data/attachdocs/jun-2025/1750158789381.pdf) |

## Company books, logs and incident response

### Electronic books and recoverable copies

The Companies (Accounts) Fourth Amendment, G.S.R. 624(E), starts on Gazette publication. The issue is dated 11 August 2022. (`10-344`, `10-345`, `10-381`, [mca.gov.in](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open))

| Provision | Requirement | Evidence |
| --- | --- | --- |
| Rule 3(1) | Electronic books must be accessible in India at all times. | `10-108`, [mca.gov.in](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open) |
| Rule 3(5), location | Keep backups on servers physically in India even if the books are kept abroad. | `10-235`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_22_29_00008_201318_1517807327856&filename=OCR27.03.2014.pdf&type=rule) |
| Rule 3(5), frequency | The amendment replaces periodic backups with daily backups. | `10-109`, [mca.gov.in](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open) |
| Rule 3(6), annual disclosure | Give the provider’s name, IP address and location where applicable. | `10-236`, `10-378`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_22_29_00008_201318_1517807327856&filename=OCR27.03.2014.pdf&type=rule) |
| Cloud address | Disclose the address supplied by the cloud provider. | `10-237`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_22_29_00008_201318_1517807327856&filename=OCR27.03.2014.pdf&type=rule) |
| Rule 3(6)(e) | If the provider is outside India, give the name and address of the person in control of the books. | `10-110`, [mca.gov.in](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open) |
| Companies Act section 128(5) | Keep at least eight immediately preceding financial years of books with relevant vouchers. Younger companies keep all preceding years. | `10-238`, `10-239`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CG_61_1375_00003_00003_1594717497353&filename=the_companies_act%2C_2013_no._18_of_2013_date_29.08.2013.pdf&type=actfile) |
| Investigation | The Central Government may direct longer retention. | `10-321`, [upload.indiacode.nic.in](https://upload.indiacode.nic.in/showfile?actid=AC_CG_61_1375_00003_00003_1594717497353&filename=the_companies_act%2C_2013_no._18_of_2013_date_29.08.2013.pdf&type=actfile) |

### CERT-In directions

The 28 April 2022 directions under section 70B(6) of the Information Technology (IT) Act specify a 60-day commencement interval. The reporting scope includes service providers, intermediaries, data centres, bodies corporate and government organisations. (`10-351`, `10-017`, `10-286`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf))

| Control | Direction | Evidence |
| --- | --- | --- |
| Clock source | Synchronise information and communication technology (ICT) system clocks to NIC or National Physical Laboratory (NPL) time servers or sources traceable to them. | `10-018`, `10-342`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| Multiple geographies | Another accurate standard time source is permitted without deviation from NPL and NIC. | `10-343`, `10-370`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| Contact | Designate a point of contact for CERT-In. | `10-020`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| Incident reporting | Report Annexure I incidents, including data breaches and leaks, within 6 hours of noticing them or being notified. | `10-019`, `10-341`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| System logs | Enable logs for all ICT systems and maintain a rolling 180 days in India. | `10-021`, `10-380`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| Direction (v) | Data centres, cloud providers, virtual private server providers and virtual private network providers must retain specified subscriber information for 5 years after cancellation or withdrawal, or longer if required by law. | `10-325`, `10-326`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |

## Personal data and transfer restrictions

### Existing safeguards and the statutory transition

| Provision | Scope | Evidence |
| --- | --- | --- |
| Sensitive personal data or information (SPDI), rule 3 | Includes bank and card details. | `10-111`, [MeitY](https://meity.gov.in/sites/upload_files/dit/files/GSR313E_10511%281%29.pdf) |
| SPDI rule 7 | The recipient must ensure the same level of protection. Transfer requires necessity for a lawful contract or the person’s consent. | `10-319`, `10-322`, `10-323`, [MeitY](https://meity.gov.in/sites/upload_files/dit/files/GSR313E_10511%281%29.pdf) |
| SPDI rule 8 | Names the IS/ISO/IEC 27001 security standard. | `10-112`, [MeitY](https://meity.gov.in/sites/upload_files/dit/files/GSR313E_10511%281%29.pdf) |
| DPDP Act section 44(2) | Provides for omission of IT Act section 43A, scheduled for 13 May 2027. | `10-113`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |

### Commencement by provision

The Gazette issue for the Rules bears 13 November 2025. The Act commencement file carries a digital stamp of 14 November 2025 at 10:37:23. The dates here use the India Code commencement anchor and the Gazette intervals. (`10-192`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)) (`10-320`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf)) (`10-190`, `10-191`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf))

| Date | Provisions | Evidence |
| --- | --- | --- |
| 13 November 2025 | India Code uses 13 November 2025. Under G.S.R. 843(E), sections 1(2), 2, 18–26, 35, 38–43 and 44(1) and (3) commenced then. Sections 36 and 37 are scheduled for 13 May 2027. | `10-189`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |
| Publication | G.S.R. 843(E) includes sections 18–26 in the first phase. | `10-001`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) |
| 13 November 2025 | Rules 1, 2 and 17–21 commenced on publication. | `10-005`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| 13 November 2026 | The one-year phase includes sections 6(9) and 27(1)(d). | `10-002`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) |
| 13 November 2026 | Rule 4 on registration and obligations of Consent Managers takes effect. | `10-006`, `10-352`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| 13 November 2026 | Each Consent Manager must register with the Board. | `10-324`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| 13 May 2027 | The eighteen-month phase includes sections 3–5, 7–17 and 44(2). | `10-003`, `10-004`, `10-379`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) |
| 13 May 2027 | Rule 1(4) schedules Rules 3, 5–16, 22 and 23 for this phase. | `10-007`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |

### Notice, contracts and retention from 13 May 2027

| Provision | Requirement | Evidence |
| --- | --- | --- |
| Rule 3 | The notice itemises personal data and states purposes. | `10-292`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Consent | Consent must be free, specific, informed, unconditional and unambiguous, with a clear affirmative action. | `10-193`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |
| Withdrawal | People should be able to withdraw consent as easily as they gave it. | `10-289`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Section 8(2) | Engaging a processor for activities related to offering goods or services to Data Principals requires a valid contract. | `10-290`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Section 8 | Requires reasonable security safeguards to prevent a personal data breach. | `10-291`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Rule 6 | Safeguards include options such as encryption, obfuscation and masking, and a contractual provision for processors. | `10-008`, `10-196`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 6 security records | A one-year baseline applies to the specified logs and personal data. | `10-384`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 8 and Seventh Schedule | For the specified purposes, retain personal data, associated traffic data and processing logs for at least one year. | `10-012`, `10-353`, `10-354`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 8 exception | Longer retention may be required for compliance. | `10-385`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |

### Rule 7 breach notifications from 13 May 2027

The 72-hour period applies to the detailed Board submission. Rule 7 requires both initial notices without delay. CERT-In’s six-hour reporting period runs from notice of a listed incident. (`10-009`, `10-010`, `10-011`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)) (`10-019`, [CERT-In](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf))

| Recipient | Timing | Evidence |
| --- | --- | --- |
| Affected Data Principals | Communicate without delay. | `10-009`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Board, initial notice | Notify without delay. | `10-010`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Board, detailed information | Within 72 hours of awareness unless the Board allows longer on written request. | `10-011`, `10-197`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |

### Significant Data Fiduciaries and transfers from 13 May 2027

| Provision | Scope | Evidence |
| --- | --- | --- |
| Section 10 designation | Factors include volume and sensitivity, risk to rights, sovereignty and integrity, electoral democracy, state security and public order. | `10-114`, `10-194`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |
| Significant Data Fiduciary (SDF) | The Data Protection Officer must be based in India. | `10-195`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |
| Rule 13 | Undertake a Data Protection Impact Assessment and audit once in every twelve-month period. | `10-013`, `10-014`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 13(4) | From 13 May 2027, rule 13(4) requires SDFs to keep data specified by the Central Government on committee recommendations, and associated traffic data, in India. Other rule 13 duties apply more broadly. | `10-198`, `10-199`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Section 16 | The Central Government may restrict transfers to countries or territories by notification. Higher protections remain in place. | `10-287`, `10-288`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Rule 15 | Conditions on transfers can include general or special orders concerning foreign-state access. | `10-015`, `10-016`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |

## Infrastructure and multi-tenancy

### Hosting locations and assurance

| Provider | Named locations | Evidence |
| --- | --- | --- |
| Amazon Web Services (AWS) | Mumbai `ap-south-1` and Hyderabad `ap-south-2`. | `10-143`, `10-144`, [docs.aws.amazon.com](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html) |
| Microsoft Azure | Central India in Pune, `centralindia`, and South India in Chennai, `southindia`. | `10-145`, `10-146`, [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/reliability/regions-list) |
| Google Cloud Workload Manager | Mumbai `asia-south1` and Delhi `asia-south2`. | `10-240`, [docs.cloud.google.com](https://docs.cloud.google.com/workload-manager/docs/deploy/locations) |
| Yotta | NM1 in Navi Mumbai, D1 in NCR-Delhi and G1 in Gujarat. | `10-241`, [colocation.yotta.com](https://colocation.yotta.com/data-center/) |
| Stripe guidance on software as a service | Discusses System and Organization Controls (SOC) 2 and the ISO 27001 security standard. | `10-242`, [stripe.com](https://stripe.com/resources/more/saas-compliance-requirements-and-how-companies-meet-them) |

### Tenant boundaries and recovery

| Approach | Documented property | Evidence |
| --- | --- | --- |
| Database per tenant | Restoring one tenant’s database leaves other tenants unaffected. | `10-060`, [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/azure-sql/database/saas-tenancy-app-design-patterns) |
| Pooled database | Tenants may contend for shared resources. | `10-061`, [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/azure-sql/database/saas-tenancy-app-design-patterns) |
| Azure design guidance | Highlights tenant-specific encryption keys and individual backup and restore policies. | `10-147`, [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data) |
| AWS key design | Describes one symmetric customer-managed key per tenant across services. | `10-225`, [aws.amazon.com](https://aws.amazon.com/blogs/architecture/simplify-multi-tenant-encryption-with-a-cost-conscious-aws-kms-key-strategy/) |
| Citus | Compares separate schemas with shared tables keyed by tenant. | `10-148`, [docs.citusdata.com](https://docs.citusdata.com/en/stable/get_started/concepts.html) |
| Shared rows | Citus includes `tenant_id` in joins and `WHERE` clauses. | `10-149`, [docs.citusdata.com](https://docs.citusdata.com/en/stable/get_started/concepts.html) |
| PostgreSQL row-level security (RLS) | Enabling RLS without a policy denies access to rows by default. | `10-062`, [postgresql.org](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) |
| Privileged roles | Superusers and `BYPASSRLS` roles bypass RLS. Owners can opt into forced RLS. | `10-063`, `10-064`, [postgresql.org](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) |
| Partition pruning | PostgreSQL describes a query optimisation. | `10-065`, [postgresql.org](https://www.postgresql.org/docs/current/ddl-partitioning.html) |

### Scaling examples

| System | Published example | Evidence |
| --- | --- | --- |
| Citus | Large tenants can move to dedicated nodes. Isolation can cascade to related distributed tables. | `10-066`, `10-067`, [docs.citusdata.com](https://docs.citusdata.com/en/stable/use_cases/multi_tenant.html) |
| Shopify | Assigned each pod a pair of data centres. | `10-150`, [shopify.engineering](https://shopify.engineering/a-pods-architecture-to-allow-shopify-to-scale) |
| Stripe | Describes writing to both stores during an online migration. | `10-151`, [stripe.com](https://stripe.com/blog/online-migrations) |
| Intuit | AWS reports a commerce platform migration to Amazon Aurora MySQL. | `10-282`, [aws.amazon.com](https://aws.amazon.com/rds/aurora/customers/) |
| Zoho Analytics | Describes engine-level RLS and sandboxing. | `10-283`, [zoho.com](https://www.zoho.com/analytics/embedded-analytics-architecture.html) |

### API budgets by customer and application

| Provider | Published scope | Evidence |
| --- | --- | --- |
| Zoho Books | OAuth supplies access and refresh tokens. | `10-072`, [zoho.com](https://www.zoho.com/books/api/v3/oauth/) |
| Zoho Books | 100 requests per minute per organisation. A quota error returns status 429. | `10-068`, `10-071`, [zoho.com](https://www.zoho.com/books/api/v3/introduction/) |
| Zoho Books daily | Free 1,000, Standard 2,000, Professional 5,000 and Premium, Elite and Ultimate 10,000 each. | `10-069`, `10-070`, [zoho.com](https://www.zoho.com/books/api/v3/introduction/) |
| QuickBooks production | 500 requests per minute per realm ID and 10 per second per realm ID and app. | `10-302`, [static.developer.intuit.com](https://static.developer.intuit.com/output_html/qbo/docs/learn/limits-and-throttles.html) |
| Xero | Daily limits depend on the app plan. | `10-338`, [developer.xero.com](https://developer.xero.com/faq) |
| NetSuite | Can reserve concurrency for individual integrations. | `10-303`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_164095787873.html) |

### Accounting data exchange

<details><summary>See supported import, export and local connection examples</summary>

| System | Exchange mechanism | Evidence |
| --- | --- | --- |
| Zoho United States help | Bank statement import formats include CSV, TSV, OFX, QIF, CAMT.053, CAMT.054, MT940 and PDF. | `10-256`, [zoho.com](https://www.zoho.com/us/books/help/banking/add-transactions.html) |
| TallyPrime | The company must be loaded for the documented integration. | `10-229`, [help.tallysolutions.com](https://help.tallysolutions.com/pre-requisites-for-integrations/) |
| TallyPrime 7.0 | Adds JSON import alongside Excel and Extensible Markup Language (XML). | `10-105`, [help.tallysolutions.com](https://help.tallysolutions.com/import-data-from-xml-or-json/) |
| TallyPrime | Exports XML and JSON. | `10-304`, [help.tallysolutions.com](https://help.tallysolutions.com/tally-prime/data-exchange-tally-prime/export-data-in-tally/) |
| Tally client | Supports Hypertext Transfer Protocol (HTTP), hosted XML and Open Database Connectivity (ODBC). | `10-106`, `10-107`, [help.tallysolutions.com](https://help.tallysolutions.com/integration-initiated-from-tally/) |
| Tally Definition Language (TDL) | An example uses an HTTP JSON collection. | `10-306`, [help.tallysolutions.com](https://help.tallysolutions.com/integration-initiated-from-tally/) |
| Tally Connector | Sends JSON or XML and displays the response. The local XML example uses port 9000. | `10-230`, `10-305`, [help.tallysolutions.com](https://help.tallysolutions.com/developer-reference/tally-prime-developer-tools/tally-connector/) |
| BUSY | Exports reports to Excel. | `10-233`, [busy.in](https://busy.in/faqs/how-do-i-importexport-data-from-excel-or-other-programs-into-busy-answerid-52182/) |
| Marg | Exports sale bills to Excel or PDF. | `10-257`, [care.margcompusoft.com](https://care.margcompusoft.com/margerp/billing/15819/1/how-to-export-single-sale-bill-in-excel-pdf-format-in-marg-erp-software) |

</details>

## Validation of this page

The counts cover the entire topic as of 26 December 2026. Each machine result compares a quotation with page text. The independent audit checked failures and a sample of other claims. Its results overlap the machine counts.

| Machine check | Claims |
| --- | ---: |
| Total ledger claims | 385 |
| Exact | 321 |
| Near | 3 |
| Machine-confirmed, exact or near | 324 |
| Fetch failed | 48 |
| Not found | 13 |

| Independent audit | Claims |
| --- | ---: |
| Audited | 86 |
| `confirmed` | 80 |
| `confirmed_alt_source` | 0 |
| `claim_overstated` | 3 |
| `wrong` | 2 |
| `outdated` | 1 |
| `quote_missing` | 0 |
| `unreachable` | 0 |

The page uses the audit’s narrower wording for all 3 overstated claims.

## Corrections applied

| What was wrong | Corrected statement | Evidence |
| --- | --- | --- |
| An expired update window was presented without distinguishing the date of legal effect. | For the September 2025 transition, Zoho Books offered a 20 September update to transaction defaults. The new rates took effect on 22 September 2025. | `10-175`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html) |
| The India Code footnote groups sections 36 and 37 with provisions that started earlier. | India Code uses 13 November 2025. Under G.S.R. 843(E), sections 1(2), 2, 18–26, 35, 38–43 and 44(1) and (3) commenced then. Sections 36 and 37 are scheduled for 13 May 2027. | `10-189`, [India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) |
| The transcribed sandbox hostname omitted a hyphen. | The GSTN matrix lists `einv-apisandbox.nic.in` for both NIC IRP sandboxes. | `10-264`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf) |

## Not verified, excluded

No IDs were excluded for a missing quotation or an unreachable source. The ledger contains no low-confidence entries. Unverified details in the notes are omitted.

## What this does not establish

- The ledger contains no claim for the Open Network for Digital Commerce (ONDC). Its access model, sandbox, limits and versions remain unverified.
- The six-portal comparison dates to 29 November 2023. It cannot confirm current quotas, charges or access grants. (`10-262`, [GST portal](https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf))
- The EWB sandbox changes leave the timing of a full production rollout open. (`10-276`, `10-277`, [E-way bill guide](https://docs.ewaybillgst.gov.in/apidocs/release-notes.html))
- Vendor schedules and guides cannot determine the first working build or the complete legal rate schedule. (`10-171`, `10-172`, [zoho.com](https://www.zoho.com/in/books/kb/taxes/update-new-gst-rates.html)) (`10-180`, [gstcouncil.gov.in](https://gstcouncil.gov.in/sites/default/files/AAR/tarwani_soap_industries.pdf))
- The ERI specification and Form 26AS description leave current sandbox access and automated statement downloads unresolved. (`10-102`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/api-specifications)) (`10-028`, [Income Tax Department](https://www.incometax.gov.in/iec/foportal/ais-faq))
- Account Aggregator coverage does not establish availability for any specific account. The UPI circular leaves the full category and bank limit matrix open. (`10-254`, [sahamati.org.in](https://sahamati.org.in/fip-aa-mapping/)) (`10-127`, `10-128`, `10-367`, [NPCI](https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf))
- The infrastructure examples do not establish service availability for every Indian region or the internal design of an accounting ledger. (`10-240`, [docs.cloud.google.com](https://docs.cloud.google.com/workload-manager/docs/deploy/locations)) (`10-282`, [aws.amazon.com](https://aws.amazon.com/rds/aurora/customers/)) (`10-283`, [zoho.com](https://www.zoho.com/analytics/embedded-analytics-architecture.html))
