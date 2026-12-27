# Notes: restaurants and food service

Research date: 27 December 2026. Claims: research/sectors/restaurants-and-food-service.claims.jsonl (S-RST-001 to S-RST-059), plus reused ids from research/deep/claims.

## Searches made

- Existing claims searched for restaurant, premises, aggregator, 9(5), FSSAI, liquor, composition, franchise, cash, presumptive and withholding words.
- Web: section 9(5) delivery and restaurant notifications; 56th and 57th Council rate and credit changes; notification 06/2026 (central tax rate); GSTR-1 Tables 14 and 15; specified premises FAQ; explanation (iv) of notification 11/2017; CCPA service charge and appeal status; FSSAI amendment, bill number, loose sweets, used cooking oil, menu labelling; liquor VAT and bar registers; sweet shop rulings; tips; circulars 172 and 178; vendor pages on KOT, recipes and payouts; e-way bill threshold.

## Pages opened and relied on

See source_url in the claims file.

## Failed to open

| Source | Result | Effect |
|---|---|---|
| taxinformation.cbic.gov.in, egazette 2026 PDF, gst.karnataka.gov.in (this session) | Certificate error | Notification 06/2026 central text taken from a secondary copy; reused claims 01-279 and 01-281 |
| incometaxindia.gov.in | HTTP 403 | Income-tax points rest on existing claims only |
| pib.gov.in, aninews.in | HTTP 403 | CCPA release read from consumeraffairs.gov.in; appeal status from LiveLaw |
| gst.kar.nic.in | Host not found | Not used |
| Business Standard, taxtmi news, legalitysimplified | HTTP 403 | Not used |

Pages read through WebFetch as HTML are returned as a reader's extract, so quotes from secondary HTML pages are less certain than quotes from PDFs.

## Differences from the task's assumptions and between sources

- Restaurant credit is no longer a flat "no ITC": from 1 November 2026 there is a same-line exception.
- Section 9(5) does not cover restaurant service at specified premises.
- The 2021 ice cream circular states 18%; the September 2025 schedule puts ice cream at 5%. The goods-versus-service reasoning is kept.
- The 2021 circular's return tables for restaurants were replaced by GSTR-1 Table 14.
- A payout guide still shows 1% e-commerce deduction; the statute claim gives 0.1%.
- FSSAI bill number: 1 October 2021 (two sources), 2 October 2021 (TaxGuru body text), 1 January 2022 (search summary only).
- FSSAI perpetual validity: the FAQ says licences issued on or after 1 April 2026; some secondary pages say from 10 March 2026. The FAQ is followed.
- Maharashtra liquor VAT: the change to 10% is dated October 2023 in one report and July 2025 in an industry statement. No notification was opened.
- E-invoice threshold: GSTN guidance differs at exactly ₹5 crore (claim 01-085).
- Delhi service charge appeals: one search result said the division bench had upheld the guidelines; LiveLaw shows admission with no interim relief. LiveLaw is followed.

## Not confirmed

As listed on the page under "Not verified and open questions". Also not researched: state professional tax, trade and music licences, legal metrology for weighed sweets, and the labour codes for hotel and restaurant staff (left to the payroll module).

## Checks

- check_page.py prints OK.
- Sources re-fetched for S-RST-002, 034, 039, 044 and 048; the composition bar (S-RST-017) confirmed against section 10(2)(b) of the Act text. The re-fetch may have been served from the 15-minute cache.
- Journals J1 to J15 balance (checked by script).
