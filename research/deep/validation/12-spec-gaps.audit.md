# Specification gaps audit · 26 December 2026

Of 23 claims, 19 were confirmed from the cited documents, one from another ICAI publication and three need narrower wording. All three disputed quotations appear in the cited documents.

## Counts by verdict and reason

| Verdict | machine_fetch_failed | sample_semantic_check | Total |
|---|---:|---:|---:|
| confirmed | 13 | 6 | 19 |
| confirmed_alt_source | 0 | 1 | 1 |
| quote_missing | 0 | 0 | 0 |
| claim_overstated | 0 | 3 | 3 |
| wrong | 0 | 0 | 0 |
| outdated | 0 | 0 | 0 |
| unreachable | 0 | 0 | 0 |
| Total | 13 | 10 | 23 |

## Claims requiring correction

| ID and source | Verdict | Original claim | Correction |
|---|---|---|---|
| [12-001](https://content.dgft.gov.in/Website/dgftprod/9c3a442d-45e3-467b-b8e0-217902e9fa7d/HBP%20Chapter%202.pdf) | claim_overstated | IEC is required for import or export subject to exemptions. | Goods imports and exports require an IEC unless exempt. For services or technology, an IEC is necessary only when the provider takes Foreign Trade Policy benefits or deals in specified services or technologies. |
| [12-005](https://sell.amazon.in/sell-online/product-categories/home-products) | claim_overstated | Amazon pays delivered orders in seven-day cycles net of its fees. | Amazon India deducts seller fees. Under STEP, automatic disbursements are weekly for Basic, Standard and Advanced sellers and daily for Premium sellers. Delivery-based reserves affect when funds become eligible. |
| [12-020](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf#page=8) | claim_overstated | Erasure also extends to data supplied to a processor. | From May 2027, unless retention is legally necessary, a data fiduciary must cause its processor to erase personal data supplied for processing on withdrawal of consent or as soon as it is reasonable to assume the specified purpose is no longer being served, whichever comes first. |

## Most consequential problems

1. **12-020 and 12-033 · Schedule processor erasure for May 2027.** [Section 8(7)](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf#page=7) requires the fiduciary to pass erasure through to processors and preserves legally necessary retention. Capture the consent and purpose triggers and check retention obligations before deleting records. [G.S.R. 843(E), clause (c)](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf#page=2) gives section 8 eighteen months from publication in November 2025. The [reported twelve-month proposal](https://www.moneycontrol.com/technology/after-january-meeting-meity-gives-platforms-till-feb-4-to-weigh-in-on-dpdp-rule-timelines-article-13793342.html) did not establish a new deadline.
2. **12-001 · Avoid blocking ordinary service exports.** Classify the transaction before requiring an IEC. Apply the goods rule and exemptions in [Foreign Trade Policy paragraph 2.05](https://content.dgft.gov.in/Website/dgftprod/4f665d2f-20cc-4887-ae6a-5ec912bc0d44/FTP2023_Chapter02.pdf#page=4). For services and technology, check benefits and specified categories under the [section 7 proviso](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_11_60_00003_199222_1517807323477&filename=a1992-22.pdf&type=actfile#page=7).
3. **12-005 · Separate reserve release from bank payouts.** Amazon India’s [STEP benefits table](https://sellercentral.amazon.in/help/hub/reference/external/GLLFE8KLFKXT63KL) gives Basic, Standard, Advanced and Premium sellers respective reserves of 10, 7, 7 and 3 days. The first three have weekly automatic payouts and Premium has daily payouts. Use the seller’s schedule and [delivery-based eligibility](https://sellercentral.amazon.in/help/hub/reference/external/G202124090?locale=en-IN) to forecast cash receipts.

### Implementation limits on confirmed claims

- **12-010, 12-011 and 12-025** — Select the accounting framework before posting consolidation entries. [AS 27 paragraph 28](https://kb.icai.org/pdfs/69255asb55316-as27.pdf#page=8) uses proportionate consolidation for jointly controlled entities subject to exceptions. [Ind AS 111 paragraph 24](https://www.mca.gov.in/Ministry/pdf/IndAS111_2020_10112020.pdf#page=6) generally points joint ventures to the equity method. Apply the [Ind AS 28 loss limits](https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTk1MTI1MjI0&docCategory=Accounting+Standards&type=open#page=13). The [October exposure draft](https://www.icai.org/post/asb-exp-draft-indas28) was a consultation. The [December amendment](https://egazette.gov.in/WriteReadData/2026/278961.pdf#page=150) takes effect on 1 April 2027.
- **12-024** — [SilpaSathi](https://silpasathi.wb.gov.in/service-delivery-timeline) lists a renewal service. The [2018 state notice](https://labour.wb.gov.in/sites/default/files/upload/notice/SAR_736_Labour_Department_No._175.pdf#page=1) describes deemed renewal and removes the fee. Avoid creating a mandatory paid application from the old guide. The [December bill, clauses 1 and 14](https://prsindia.org/files/bills_acts/bills_states/west-bengal/2026/Bill37of2026WB.pdf) would exempt shops from registration on notified commencement. I found no commencement notice by the cutoff.
- **12-026** — The [older advisory](https://tutorial.gst.gov.in/downloads/news/einovice_to_gstr1.pdf) and [IRP guidance](https://einvoice6.gst.gov.in/content/what-is-e-invoicing-under-gst/) agree on transmission but describe different timing. Reconcile the actual GST portal status without assuming a two-day delay.

### Evidence and scope

I checked all 23 URLs, including search-indexed copies of blocked PDFs. I matched wording across the document, allowing spacing and punctuation changes. The JSONL links point to the matching page where I could correct a misplaced PDF fragment. I treated the department’s www copy of the [Form 131 FAQ](https://www.incometaxindia.gov.in/documents/d/guest/form-131-faqs) as the same document.

For **12-016**, the original CDN file was inaccessible, so `quote_found` is null. [ICAI slide 32](https://boslive.icai.org/pdf/20230130_98_Declaration_and_Payment_of_Dividend_1675345469.pdf#page=32) reproduces the excerpt and [Companies Act section 8(1)(c)](https://www.indiacode.nic.in/bitstream/123456789/2114/3/a2013-18.pdf#page=31) corroborates the rule.

`supports_claim` assesses the quotation in context. `current` assesses the wording as of the cutoff. The handbook expressly states 12-001, but the statutory condition narrows its scope. A claim about what a seminar, FAQ or proposal said is assessed as an attribution. For the tax transition, I checked [sections 265 and 276 of the 2025 Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=348) and the department’s [guidance on earlier circulars](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act).
