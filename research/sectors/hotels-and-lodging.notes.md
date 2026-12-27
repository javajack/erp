# Notes: hotels and lodging

Research date: 27 December 2026. Claims: research/sectors/hotels-and-lodging.claims.jsonl (S-HTL-001 to S-HTL-059), plus reused ids from research/deep/claims. Seven claims (advance voucher, time of supply, credit note, credit reversal, liquor, GSTR-1 Table 14(b), FSSAI number) repeat restaurant claims so that this file stands on its own.

## Searches made

- Existing claims searched for hotel, accommodation, room, banquet, immovable property, commission, rent, contractor, fees, intermediary, composition and USALI words.
- Web: section 9(5) accommodation entry; long-stay exemption; immigration rules and penalty; PAN quoting under the 2026 Rules; circular 5/2002; 56th and 57th Council hotel changes and FAQ; meal plans; laundry rate; intermediary omission and reverse charge; homestay schemes; hotel licences; music licensing; luxury tax and local levies; service composition; night audit; OTA reconciliation and commission invoices; city ledger; banquet hall rate; money changing; USALI; management contracts.

## Failed to open

| Source | Result | Effect |
|---|---|---|
| Booking.com partner help (India tax) | HTTP 403 | Not used |
| India Code copy of notification 17/2017 | No data | Secondary reproduction used |
| GST Council copy of notification 04/2024 | HTTP 404 on the address tried | Secondary reproduction used |
| One PMS blog on city ledger | HTTP 403 | City ledger is defined by the page itself |
| TaxGuru address guessed for circular 5/2002 | HTTP 404 | Another TaxGuru page used |
| incometaxindia.gov.in, pib.gov.in | HTTP 403 earlier in the session | Not retried |

Pages read through WebFetch as HTML come back as a reader's extract, so quotes from secondary HTML pages are less certain than quotes from PDFs.

## Differences from the task's assumptions and between sources

- "Declared tariff" is no longer the test: the definition in notification 05/2025 uses value of supply per unit per day.
- Form C is now Form III under the Immigration and Foreigners Rules, 2025.
- Accommodation at or below ₹7,500 has a mandatory 5% rate without credit; from 1 November 2026 there is a narrow same-line credit. The HNA FAQ of September 2025 says there is no same-line relaxation; it predates the change.
- Section 9(5) covers only accommodation suppliers not liable to register, so most hotels charge their own GST.
- The intermediary place rule was omitted from 30 March 2026; one search result said a separate commencement date was needed. Claim 01-287 and A2Z Taxcorp treat it as effective on assent.
- Tax deducted by operators is 0.1%; some OTA guides still show 1%.
- PAN threshold for cash bills: two secondary pages show ₹1 lakh in the final rules, one still shows a draft, and one search result listed ₹50,000.
- One sales page gives the service composition rate as 3% per side; a reproduction page showed only "3 per cent". Claim 01-014 and section 10(2A) are consistent with 3% central plus 3% State.
- Several pages still describe a nil slab for rooms up to ₹1,000; that exemption ended in 2022 and was not used.

## Not confirmed

As listed on the page under "Not verified and open questions". Also not researched: trade licence and shops registration, lift and swimming pool permits, professional tax, labour codes and gratuity for hotel staff (payroll module), legal metrology.

## Checks

- check_page.py prints OK.
- Sources re-fetched for S-HTL-001, 006, 024, 029, 045 and 047; each quote found. The re-fetch may have been served from cache.
- Journals J1 to J14 balance (checked by script).
