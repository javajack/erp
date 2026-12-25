# Specification consistency review

**26 December 2026** · Local evidence only

Across 60 pages, 83 assertions conflict with the evidence, 161 lack ledger support and 10 citations point to the wrong subject or part of a statement. The review found 133 high-stakes exceptions. Correct the e-invoice boundary, credit eligibility, return calendars and payroll filing rules before using those examples as tests.

## Section totals

| Section | Pages | SUPPORTED | CONTRADICTED | UNSUPPORTED | CITED-ID PROBLEM |
| --- | --- | --- | --- | --- | --- |
| core | 12 | 99 | 3 | 14 | 0 |
| workflows | 12 | 135 | 14 | 25 | 0 |
| multi-entity | 4 | 46 | 7 | 11 | 1 |
| compliance | 6 | 266 | 25 | 36 | 2 |
| ai | 6 | 64 | 0 | 6 | 4 |
| adaptability | 4 | 59 | 7 | 19 | 2 |
| platform | 5 | 74 | 2 | 6 | 1 |
| product | 4 | 122 | 18 | 15 | 0 |
| roadmap | 3 | 35 | 4 | 7 | 0 |
| start | 4 | 51 | 3 | 22 | 0 |
| Total | 60 | 951 | 83 | 161 | 10 |

## Scope and reading the results

- Paths are relative to `docs/src/content/docs/`. Line numbers start at 1 and include front matter. The review includes 7,378 lines in the ten requested folders, including embedded examples and diagrams. It excludes evidence pages, requirements tables, product choices, fictional inputs and targets. Examples that assert a real tax rule or deadline are in scope.
- The evidence consists of 3,396 claims in ten ledgers, their local summaries and 674 audit records. All 913 distinct IDs cited on the pages resolve, including ranges. The citation findings concern relevance. A range can support several related propositions jointly. An ID printed only to illustrate syntax is not a factual citation.
- Counts use factual occurrences. Each independently testable proposition counts once at its location, even when several claims support it. Related conditions for one rule stay together. Recurring statements on different lines count again. Citation faults are independent of factual status. The accounting checks below are separate from these counts. Supported matches contribute counts only.
- A contradiction can be a scope error. Read the correction for the qualifying case, including where the quoted rule works for an ordinary filer but fails for another class expressly in scope. High stakes means the statement affects tax, filings, deadlines or money. Low stakes covers the rest, including product positioning. A missing ledger match leaves the fact open. The JSON uses null for missing evidence and corrections.
- Audit corrections control over the original wording. A reference describing an audit correction is judged against the audit itself. A missing quote does not by itself disprove a proposition. For example, the audit of 01-381 confirms the metal-scrap direction, while the 07-104 attribution conflicts with the explicit exclusion on the verification page.

### Evidence boundaries that affect interpretation

- The workflow counts and percentages are present in `08-sme-usecases.md` §§2–3. Its model has 38 of 102 rows at 24 or more of 30 types, U048 at 24 and U015 at 23. The ledger records inputs to that model without the frequency judgments. The unsupported flags request a source for the aggregation. The payroll fixture likewise appears in `03-payroll-labour.md` at line 173.
- The eight change counts sum to 455 and the rounded percentages sum to 98%. The missing evidence is a change-to-category mapping in the ledgers. A rate announcement, a statutory start and a vendor release are different events. Neither a help-page date nor a later unrelated release proves first customer availability.
- Product counts use the five-family convention in `06-competitors.md` §§5–6, combining Marg ERP and Marg Books and combining BUSY editions. The original matrix and the audit answer different questions. A narrowed quotation calls for rechecking a cell and does not establish absence. Job ranks follow the published sort in `07-pain-points.md`, using independent accounts, severity and ID. Grouping jobs changes their ordinal positions.
- For glossary items, a matching use of the underlying concept supports its meaning. Where a name is spelled out without an identifiable expansion anywhere in the claim, value or quote fields, the gap is limited to that expansion. It does not cast doubt on the existence of the system.
- The ASUSE figure is for internet use. It cannot measure connection reliability. Likewise the micro-enterprise share cannot measure the number of books per owner. For PAN and GSTIN validation the gap concerns the PAN check, since 01-318 identifies the GSTIN checksum.

## Contradicted statements

| File | Line | Statement as written | Claim ID | Correction | Stakes |
| --- | --- | --- | --- | --- | --- |
| core/organisation-model.md | 51 | Professional tax (employer and employee) &#124; Legal entity per state &#124; State, frequency &#124; Payroll pack | 03-248, 03-278, 05-063 | Check workplace and assessing authority. A state alone need not identify a single registration. | high |
| core/organisation-model.md | 64 | a business vertical may hold a second GSTIN in the same state | 05-066, 05-119 | The same-state option is by qualifying place of business, not simply a business vertical. | high |
| core/tax-engine.md | 54 | "rate": 0.05, | 01-273, 01-275 | For the apparent single room-day example at ₹8,000 the rate is 18% and tax ₹1,440. The 5% band ends at ₹7,500 per unit per day. If the base combines units, show the qualifying unit prices. See lines 53–61. | high |
| workflows/finance-routines.md | 101 | accept, reject or keep pending each supplier invoice | 01-159, 01-259, 01-349 | Only eligible records can be kept pending and the applicable time limit varies. | high |
| workflows/finance-routines.md | 133 | Return of delayed payments to micro and small suppliers (companies that have such dues) &#124; 30 April and 31 October &#124; &#96;02-223&#96; | 02-221 | The half-yearly return is for specified companies with payments pending beyond 45 days from acceptance or deemed acceptance. Earlier delay alone is insufficient. | high |
| workflows/finance-routines.md | 138 | Return of deposits (companies) &#124; 30 June &#124; &#96;02-185&#96; | 02-185 | Limit DPT-3 to covered companies. Apply the non-government condition and test covered deposits and non-deposit transactions. | high |
| workflows/finance-routines.md | 140 | Tax audit report where applicable &#124; 30 September &#124; &#96;02-132&#96; | 02-132, 02-133, 02-135 | Tie the report to one month before the applicable return deadline. 30 September is the ordinary 31 October class example. A 30 November return yields a 31 October report date. | high |
| workflows/finance-routines.md | 159 | Fixed asset bought or sold &#124; Capitalise, tag, start depreciation; tax on sale &#124; Asset register with tax depreciation | 04-063, 04-092 | Start book depreciation on availability for use, which can be later than purchase. | high |
| workflows/finance-routines.md | 162 | Supplier invoice wrong or missing on the portal &#124; Reject or keep pending | 01-158, 01-159, 01-224 | A missing document has no IMS action to take. Chase reporting first. For a visible error check eligibility for rejection or pending. | high |
| workflows/fixed-assets.md | 37 | Statutory &#124; Useful life prescribed or justified under company law and accounting standards &#124; Individual asset or component &#124; Straight line or written-down value, pro-rata from date put to use | 04-063, 04-092 | Begin book depreciation when the asset is available for use, even if actual use starts later. Keep the tax use date separate. | high |
| workflows/payroll-accounting.md | 32 | Contract staff and consultants &#124; Not payroll: supplier bills with withholding | 02-038, 03-227, 03-231 | Distinguish direct employment from contractor personnel. For genuine vendor payments test payer, service, threshold and exceptions before withholding. | high |
| workflows/purchases-and-payables.md | 80 | Not yet visible &#124; Supplier has not reported the invoice | 07-001, 01-148, 01-159 | Absence from the expected statement can reflect timing or IMS status even when the supplier uploaded the invoice. Verify the cause. | high |
| workflows/purchases-and-payables.md | 81 | Matched &#124; Appears in the tax portal statement and agrees &#124; Credit claimable | 01-209, 01-211, 01-214, 01-224 | Matching is one gate. Require receipt, business use, actual tax payment subject to §41, unrestricted credit, return filing, time and block checks before claiming. | high |
| workflows/sales-and-receivables.md | 89 | Point-in-time sale &#124; Revenue on invoice | 04-058, 04-108 | Recognise when the risks and rewards or control test is satisfied under the applicable framework. Invoice date may differ. | high |
| workflows/sales-and-receivables.md | 91 | unbilled revenue asset until invoiced | 04-114 | Distinguish conditional rights from unconditional receivables. An unconditional right can precede invoicing. | high |
| workflows/sales-and-receivables.md | 102 | only B2B invoices are individual | 01-151, 01-388 | Retain invoice-level detail where required for large interstate unregistered supplies too. A daily total cannot reconstruct those disclosures. | high |
| workflows/sales-and-receivables.md | 108 | franchise fee recognised over the term | 04-108, 04-109, 04-113 | Allocate to promised obligations and recognise as they are satisfied. Term-based release requires corresponding performance. | high |
| multi-entity/consolidation.md | 38 | Translation &#124; Assets and liabilities at closing rate, income and expense at average rate, equity at historical rates; the difference goes to a translation reserve | 05-042 | For non-integral foreign operations use transaction-date rates for income and expense. No unconditional average is established. | high |
| multi-entity/inter-branch-and-inter-company.md | 14 | Only where tax law treats the branches as distinct (different tax registrations) | 01-068, 01-110 | Even a non-supply movement within one registration can require a challan or e-way bill. | high |
| multi-entity/inter-branch-and-inter-company.md | 50 | Tax &#124; Output tax under the sender's registration &#124; Input credit under the receiver's registration | 01-209, 01-214 | Recipient credit depends on eligibility, documentation and use. Post pending or cost where appropriate. | high |
| multi-entity/inter-branch-and-inter-company.md | 54 | The transfer invoice is a real statutory document (numbered, registered, reported in returns) with no profit-and-loss effect. | 01-074, 01-075, 01-077, 01-084 | Register the transfer invoice on an IRP only where the issuing class, turnover and document gates apply. | high |
| multi-entity/inter-branch-and-inter-company.md | 58 | The choice and the valuation rule are pack settings on the entity. | 05-071, 05-073, 05-075, 01-175 | From April 2025 qualifying third-party input services require ISD. Classify internally generated services separately and apply valuation rules, including the full-credit deemed-nil case. | high |
| multi-entity/inter-branch-and-inter-company.md | 86 | Tax &#124; Real tax on both sides: output in A, input in B, with all ordinary compliance | 05-207, 01-209, 01-214 | Test taxability and each recipient’s eligibility separately. The cited loan clarification exempts the interest component in its fact pattern. | high |
| multi-entity/inter-branch-and-inter-company.md | 100 | Loan &#124; Loan given; interest accrual and invoice &#124; Borrowing; interest expense with withholding | 02-037 | Withhold on interest only for covered payers, amounts and recipients. | high |
| compliance/calendar.md | 37 | Monthly, state dates &#124; Professional tax &#124; Employers in levying states | 03-258, 03-275 | Set the period by jurisdiction. MP has monthly remittance, while Tamil Nadu has a local half-year cycle. | high |
| compliance/calendar.md | 40 | Quarterly &#124; Advance tax instalments (15 June, 15 September, 15 December, 15 March) &#124; Businesses liable to advance tax | 02-124 | These are the ordinary instalments. Section 58(2) rows 1 and 3 pay the full advance by 15 March. | high |
| compliance/calendar.md | 45 | Yearly &#124; Income-tax return; tax audit report where applicable &#124; All; audit above limits | 02-146 | Companies and firms including LLPs file. Apply the individual filing tests to proprietors. | high |
| compliance/calendar.md | 46 | Yearly &#124; Financial statements, annual return, auditor appointment | 02-183, 02-184 | Notify the appointment within 15 days of the meeting. Regular tenure runs from first to sixth AGM. | high |
| compliance/calendar.md | 46 | director identity renewal | 02-190, 02-191 | DIR-3 KYC Web is due by 30 June following every third consecutive financial year for covered DIN holders. Specified contact changes have a 30-day clock. | high |
| compliance/calendar.md | 46 | deposits return | 02-185 | Limit annual DPT-3 to covered companies and apply the exclusions. | high |
| compliance/company-law-and-entities.md | 59 | Listed and larger companies and their group members, by net-worth roadmap | 04-254, 02-170, 02-171, 02-304 | Apply the roadmap by listing venue, entity class, qualifying net worth and specified group links. There is an SME exchange carve-out. | high |
| compliance/company-law-and-entities.md | 62 | the professional body's levels for non-company entities | 02-227, 04-240, 04-244 | The research records a non-company MSME versus Large test replacing the earlier levels. Keep this distinct from SMC, small company and supplier status. | high |
| compliance/company-law-and-entities.md | 73 | Reporting &#124; Half-yearly return of dues to such suppliers for companies; the Schedule III disclosure | 02-221, 02-223 | The half-yearly filing applies to specified companies with MSE payments pending beyond 45 days. | high |
| compliance/company-law-and-entities.md | 74 | Disputes &#124; A recorded written objection changes the clock; the evidence is kept | 02-213 | A written objection within 15 days shifts acceptance to the date the supplier removes the objection. | high |
| compliance/gst.md | 50 | needs the recipient's credit reversal evidence | 01-071, 01-289, 01-340 | Test reversal of attributable credit actually taken. The former prescribed evidence procedure was withdrawn. Separate optional internal documentation from a mandatory certificate or proof route. | high |
| compliance/gst.md | 51 | Exports and SEZ &#124; With payment of tax or under bond or undertaking; shipping bill and realisation evidence tracked; refund eligibility computed | 01-293, 01-390, 01-391 | Restrict SEZ zero-rating to authorised operations. Paid-IGST refunds are conditional on notification and exclusions. Do not offer both routes indiscriminately. | high |
| compliance/gst.md | 75 | tax actually charged, supplier's filing | 01-209, 01-211 | Require payment to government subject to §41, unrestricted communicated credit, registered business use and the claimant’s §39 return. Tax charged and supplier reporting alone do not establish entitlement. | high |
| compliance/gst.md | 77 | Accept, reject, keep pending per document | 01-159, 01-259, 01-260, 01-349 | Offer pending only for eligible record types and periods within their applicable window. | high |
| compliance/gst.md | 81 | Self-invoice generated; from January 2027 such self-invoices enter invoice registration with their own type codes | 01-058, 01-309, 01-327 | Limit recipient invoicing to applicable unregistered supplies and imports of services. The January 2027 extension applies to the covered e-invoice class. Registered suppliers report their own covered RCM invoices. | high |
| compliance/gst.md | 82 | Mandatory from April 2025 for third-party services received for several registrations | 01-175, 01-179, 05-071 | Do not require multiple beneficiaries on each invoice. For a receiving office test attribution to one or more distinct persons. Rule 39 documentation changed in November 2026. | high |
| compliance/pack-architecture.md | 61 | Highest aggregate turnover in any year since the start of GST | 01-076 | Use preceding financial years from 2017–18. Exclude the running year from this test. | high |
| compliance/pack-architecture.md | 62 | Year-to-date payments and credits per party per withholding category &#124; Deductor registration and party &#124; Withholding thresholds | 02-020, 02-021, 05-053 | Test the statutory payer and payee aggregate. Separate branch TANs are reporting identities and do not establish separate statutory thresholds. | high |
| compliance/pack-architecture.md | 63 | Year-to-date purchases from and sales to a party &#124; Entity and party &#124; Value-based withholding and collection rules | 02-043, 02-263, 02-147 | Retain buyer-side purchase withholding and specific collection rows. Stop general goods-sale collection from April 2025. | high |
| compliance/payroll-statutory.md | 50 | State insurance &#124; Yes &#124; Yes &#124; Monthly &#124; Monthly contribution, half-yearly return &#124; Verified; November 2026 regulation changes to re-confirm | 03-090, 03-199, 03-200, 03-202 | The older guide describes a half-year process. Under the November 2026 material file monthly Form 2 within 15 days, with a 45-day period-end outer limit and a separate closure rule. Confirm the operative text. | high |
| compliance/payroll-statutory.md | 67 | Contractor bills carry withholding | 03-221 | Only covered work payments by designated payers meeting the applicable single or aggregate test trigger ordinary resident contractor withholding. | high |
| compliance/withholding-tax.md | 34 | earlier of credit and payment unless the row says otherwise | 02-020, 02-051, 02-311 | The earlier-event default applies in the resident and non-resident tables. The any-person table defaults to payment unless otherwise specified. | high |
| compliance/withholding-tax.md | 42 | withholding over collection on the same transaction | 02-043, 02-083, 02-316 | Apply the actual overlap exception. For example, the tour exclusion requires a buyer liable to deduct who has deducted. There is no blanket withholding priority. | high |
| compliance/withholding-tax.md | 44 | Invalid or missing tax identity &#124; Status is checked as of the payment date and the higher rate applied by rule | 02-020, 02-113, 02-114 | Check PAN at the applicable deduction event, which can be credit before payment. Apply the relevant exceptions. | high |
| compliance/withholding-tax.md | 46 | sales to large buyers | 02-043, 02-147, 02-263 | The qualifying large buyer withholds on excess purchases. General seller collection under §206C(1H) ended in April 2025. Keep specified §394 sales separate. | high |
| adaptability/change-playbooks.md | 33 | Documents dated before it compute at old rates | 01-045 | Use the applicable time-of-supply rule even for pre-dated invoices. The document date alone cannot select a rate across a change. | high |
| adaptability/change-playbooks.md | 35 | Advances &#124; An advance received before the change keeps the tax position it had; the final invoice adjusts by rule | 01-043, 01-044, 01-045 | Apply the supply-specific advance rule and §14. A pre-change payment alone cannot freeze the rate if both supply and invoice follow the change. | high |
| adaptability/change-playbooks.md | 45 | &#42;Based on the e-invoicing threshold, ₹500 crore to ₹5 crore in six steps.&#42; | 10-078, 10-079, 10-080, 10-081, 10-082, 10-083 | Six effective levels, ₹500, ₹100, ₹50, ₹20, ₹10 and ₹5 crore, give five reductions after launch. | low |
| adaptability/regulatory-change-model.md | 16 | E-invoicing threshold &#124; The turnover threshold fell in six steps from ₹500 crore (1 October 2020) to ₹5 crore (1 August 2023), tested on a PAN basis against any preceding year since 2017-18. A separate 30-day reporting limit applies from 1 April 2025 at a different threshold &#124; Thresholds as dated data; a derived fact (turnover history) that is distinct from the rule; two rules with different scopes that are easy to conflate | 10-078, 10-079, 10-080, 10-081, 10-082, 10-083 | There were six levels but only five falls between the stated endpoints. | low |
| adaptability/regulatory-change-model.md | 17 | Council decision, FAQ, rate notification and the general effective date of 22 September were four separate events days apart | 10-165, 10-166, 10-180, 10-032 | The dated sequence in the research is the 3 September FAQ, 17 September notification, 21 September IRIS rate master and 22 September general start. The evidence does not place the decision and FAQ days apart. | low |
| adaptability/rule-packs.md | 89 | - when: { party.kind: &#91;consumer, unregistered&#93; } | 01-076 | Include exports where covered even if the overseas buyer is unregistered. Separate domestic B2C from exports before this exclusion. | high |
| adaptability/rule-packs.md | 91 | - when: { entity.aggregate_turnover_max_since_start: "&gt;= threshold(in.gst.einvoice_threshold)" } | 01-076, 01-084, 01-085 | Compare PAN aggregate turnover in any preceding FY from 2017–18 using strict &gt; ₹5 crore. Equality does not trigger the mandate. | high |
| platform/security-and-privacy.md | 14 | the company discloses its service provider's name, address and location details annually | 02-155, 10-110 | Report provider name, IP, applicable location and cloud address with the annual financials. For an overseas provider include the India controller’s name and address. | high |
| platform/security-and-privacy.md | 19 | breach notification to affected people and the Board, with a detailed report within 72 hours | 10-009, 10-010, 10-011, 09-281 | Give the initial Board notice without delay and notify affected principals promptly. The 72 hours runs from awareness for Board details, subject to an extension. | high |
| product/capability-map.md | 140 | Forty-three of the 50 capabilities screened are documented by at least four of the five leading families. | 06-086, 06-014, 06-149, 06-030, 06-093, 06-366, 06-250, 06-122 | The research matrix reports 50 at four or more using its family definitions. Roles and bill capture alone contradict the seven exclusions on the thesis page. An audit-adjusted total needs a fresh cell-level count. | low |
| product/disruption-thesis.md | 18 | little or no public API | 06-177, 06-178, 06-256 | Separate Swipe from the API generalisation. Its documentation describes REST billing and invoice endpoints, webhook events, credentials and sandbox use. | low |
| product/disruption-thesis.md | 24 | Of 50 capabilities screened, &#42;&#42;43&#42;&#42; are documented by at least four of the five leading families | 06-086, 06-014, 06-149, 06-030, 06-093, 06-366, 06-250, 06-122 | The original family matrix counts 50 of 50. Its four-family rows include user roles and extraction. State the matrix basis and distinguish any narrower audit screen. | low |
| product/disruption-thesis.md | 26 | user roles | 06-086, 06-014, 06-149, 06-030 | Four families document rights or roles, including Marg Books and BUSY Basic. | low |
| product/disruption-thesis.md | 26 | user activity log | 06-313, 06-359, 06-325, 06-031 | The original matrix records four activity or operator history entries. Mark BUSY’s log for verification because the 06-031 audit substantiates price only. | low |
| product/disruption-thesis.md | 26 | credit notes | 06-093, 06-012, 06-027, 06-290 | The matrix records four including Marg Books. The audit limits 06-093 to voucher extraction, so recheck the Tally note type before calling four verified. | low |
| product/disruption-thesis.md | 26 | debit notes | 06-093, 06-134, 06-027, 06-290 | The matrix records four including Marg Books. Confirm the Tally note type separately after the 06-093 audit. | low |
| product/disruption-thesis.md | 26 | direct return upload | 06-070, 06-135, 06-107, 06-031, 06-111 | The matrix counts four for GSTR-1 filing or upload. Recheck BUSY’s GSTR-1 scope separately after the price-only audit. Generic direct upload is documented in 06-111. | low |
| product/disruption-thesis.md | 26 | bank statement import | 06-073, 06-012, 06-108, 06-114 | Four are listed for import or capture. The 06-108 audit separates Marg’s import bullet from the bank-count quote. Reverify that bullet. | low |
| product/disruption-thesis.md | 26 | bill scanning into entries (two families) | 06-093, 06-366, 06-250, 06-122 | Four families advertise extraction or scanning, including Vyapar OCR. Do not infer automatic posting without review. | low |
| product/personas-and-jobs.md | 50 | 10 &#124; Not be blocked at the moment of invoicing or dispatch | 07-012, 07-014, 07-015 | This combines evidence ranks 10, 11 and 12. Label the table a regrouped priority list or keep the three ranks separate. | low |
| product/personas-and-jobs.md | 51 | 11 &#124; Fix a filed statement cleanly | 07-018 | The processed-statement default problem is rank 13 under the research sort. | low |
| product/personas-and-jobs.md | 52 | 12 &#124; Run batch work without hitting a wall | 07-032 | The batch ceiling is rank 14. | low |
| product/personas-and-jobs.md | 53 | 13 &#124; Keep billing when the internet drops | 07-055 | Connectivity disruption is rank 15. | low |
| product/personas-and-jobs.md | 54 | 14 &#124; Never lose my data or access to it | 07-057, 07-095 | Data access loss ranks 16 and licence expiry ranks 17. | low |
| product/personas-and-jobs.md | 55 | 15 &#124; Trace a correction through to returns | 07-007 | Tracing outward corrections ranks 22. | low |
| product/personas-and-jobs.md | 67 | Mismatches highlighted automatically &#124; BUSY &#124; Controller and reconciliation agents | 07-104 | The audit could not recover this review and the verification page excludes it. Remove the attribution or source a new observation. The audit does not establish feature absence. | low |
| product/principles.md | 14 | The e-invoice threshold moved six times in three years | 10-078, 10-079, 10-080, 10-081, 10-082, 10-083 | Count the initial level plus five reductions in under three years. | low |
| roadmap/verify-before-build.md | 14 | Reported consistently by secondary sources citing a gazette notification | 03-073, 03-074, 03-078 | The ledger labels the PIB announcement and EPFO FAQ primary. Confirm the gazette independently, retaining the September split. | high |
| roadmap/verify-before-build.md | 41 | carried into the 2025 Act according to secondary sources | 02-219 | The ledger cites primary 2025 Act §37(1), (2)(g) and (3) for the actual-payment test from 1 April 2026. | high |
| roadmap/verify-before-build.md | 42 | field-level rules and dates came from secondary material because the official document could not be fetched | 02-221, 02-222, 02-223 | The 2024 Order and item 3 fields have primary entries. Only the cited half-year due-date source is secondary. | high |
| roadmap/verify-before-build.md | 44 | final templates unverified | 04-149, 04-151, 04-204, 04-206, 04-207 | Distinguish unverified details from the final guidance already used for non-corporate owner and partner presentation and LLP contribution disclosures. | high |
| start/how-to-read.md | 51 | Every researched fact was recorded in a claims ledger with a source address, a verbatim quote from the source, an effective date and a confidence level. | 02-223, 01-045 | The effective_date field is often null. Distinguish a recorded field from a verified effective date. Some audit quotations were also missing. | low |
| start/overview.md | 61 | A tax invoice must be registered with the government before it is valid for larger businesses | 01-074, 01-075, 01-076, 01-077, 01-397 | Limit invalidity to invoices covered by Rule 48(4). Test supply, class, threshold and exclusions. Size alone does not cover all invoices. | high |
| start/overview.md | 74 | Edits change history | 09-130, 09-132 | Some packages use linked reversal entries, including ERPNext on cancellation. Qualify the claim by product and operation. | low |

## Statements without a ledger match

| File | Line | Statement as written | Stakes |
| --- | --- | --- | --- |
| core/chart-of-accounts.md | 469 | the mental model of most Indian accountants | low |
| core/chart-of-accounts.md | 469 | user-defined sub-groups | low |
| core/configuration-model.md | 8 | "Highly configurable" usually ends as hundreds of unexplained switches | low |
| core/dimensions-and-books.md | 77 | reverse on the first day of the next period where the applicable standard requires | high |
| core/ledger-kernel.md | 110 | statutory transfer of profit to reserves or capital | high |
| core/master-data.md | 42 | PAN and GSTIN formats and checksums | low |
| core/open-items.md | 8 | Indian businesses run on credit and track it &#42;&#42;bill by bill&#42;&#42;. | low |
| core/organisation-model.md | 8 | An Indian business has three structures that rarely line up | low |
| core/organisation-model.md | 8 | Most accounting products force them into one "company" record with a few extra fields. | low |
| core/organisation-model.md | 53 | Shops and establishment &#124; Branch &#124; Renewal date | high |
| core/organisation-model.md | 55 | IEC &#124; Legal entity &#124; &#124; Import and export documents | high |
| core/organisation-model.md | 56 | Sector licences (FSSAI, drug licence, trade licence) &#124; Branch &#124; Number, expiry &#124; Printed on documents, compliance calendar | high |
| core/organisation-model.md | 104 | Change of constitution (proprietorship to company, firm to LLP) &#124; New legal entity with new PAN | high |
| core/tax-engine.md | 75 | Base &#124; Taxable value of the supply &#124; Payment amount as defined for the category, usually excluding the transaction tax when shown separately | high |
| workflows/banking-and-cash.md | 8 | Bank reconciliation is where most small-business books fall behind. | low |
| workflows/banking-and-cash.md | 14 | Bank API (connected banking) &#124; Near real time | low |
| workflows/banking-and-cash.md | 15 | Works across many banks without per-bank integration | low |
| workflows/banking-and-cash.md | 52 | Money collected through intermediaries reaches the bank later and net of fees. Each tender has a clearing account. | high |
| workflows/banking-and-cash.md | 56 | next working day or later | high |
| workflows/banking-and-cash.md | 56 | net of merchant discount and tax on it | high |
| workflows/banking-and-cash.md | 57 | UPI through a provider &#124; Same day or next day, sometimes gross with a separate fee invoice &#124; As above | high |
| workflows/banking-and-cash.md | 60 | Marketplace or aggregator &#124; Weekly or by cycle, net of commission, returns and taxes &#124; From the settlement feed | high |
| workflows/expenses-and-reimbursements.md | 8 | Small spends are numerous, poorly documented and paid from mixed sources | low |
| workflows/expenses-and-reimbursements.md | 55 | Payments to individuals that attract withholding &#124; Flagged; rare in claims but common in petty contractor payments | low |
| workflows/finance-routines.md | 75 | Ticks the statement weekly or monthly | low |
| workflows/finance-routines.md | 145 | March to September | low |
| workflows/fixed-assets.md | 37 | Straight line or written-down value | high |
| workflows/fixed-assets.md | 62 | Register in the statutory format with opening, additions, disposals and closing for cost and depreciation. | high |
| workflows/journals-and-adjustments.md | 38 | speed of entry is the main reason accountants stay with incumbent tools | low |
| workflows/loans-and-capital.md | 53 | Convertible instruments &#124; Recorded as liability or equity per the applicable standard and terms | high |
| workflows/loans-and-capital.md | 57 | Cap table link &#124; The platform stores class-wise share counts for the notes to accounts and can sync with a cap-table tool; it is not a cap-table manager | high |
| workflows/period-close.md | 8 | In most small businesses it happens once a year in the accountant's office. | low |
| workflows/purchases-and-payables.md | 18 | duties to cost | high |
| workflows/purchases-and-payables.md | 18 | import tax to input credit | high |
| workflows/sales-and-receivables.md | 8 | many users start at the invoice | low |
| workflows/sales-and-receivables.md | 104 | Marketplace and aggregator sellers &#124; Customer is the consumer but the money comes from the operator, net of fees, in settlements | high |
| workflows/sales-and-receivables.md | 105 | withholding by nearly every customer | low |
| workflows/sales-and-receivables.md | 107 | works under reverse charge in some cases | high |
| workflows/sales-and-receivables.md | 109 | Education, healthcare &#124; Largely exempt supplies with some taxable lines; fee schedules and concessions | high |
| multi-entity/access-and-approvals.md | 72 | Small businesses cannot always separate duties among few people. | low |
| multi-entity/consolidation.md | 12 | Who needs it &#124; Companies with subsidiaries, associates or joint ventures, where the law requires consolidated statements &#124; Any owner with more than one business | high |
| multi-entity/consolidation.md | 13 | Rules &#124; Accounting standards: full consolidation, equity method, eliminations, minority interest &#124; None: simple addition with internal dealings removed | high |
| multi-entity/consolidation.md | 14 | Entities included &#124; Defined by control and significant influence &#124; Whatever the owner chooses, including firms and proprietorships that are not legally a group | high |
| multi-entity/consolidation.md | 34 | Scope &#124; Group structure with dated ownership percentages; method per entity: full, proportionate, equity, or excluded with reason | high |
| multi-entity/consolidation.md | 38 | equity at historical rates | high |
| multi-entity/consolidation.md | 44 | Equity method &#124; Share of profit of associates and joint ventures as one line | high |
| multi-entity/consolidation.md | 55 | Consolidating worksheet &#124; One column per entity, eliminations, and the total: the working paper auditors ask for | low |
| multi-entity/inter-branch-and-inter-company.md | 14 | Always: invoice, debit note or loan agreement | high |
| multi-entity/inter-branch-and-inter-company.md | 108 | A group often pays from one entity's bank for everyone. | low |
| multi-entity/patterns.md | 37 | 12 &#124; Joint venture &#124; 3 &#124; Venture's own &#124; Classification by control; equity or proportionate method | high |
| compliance/calendar.md | 8 | Owners ask one question more than any other | low |
| compliance/calendar.md | 49 | Charge creation | high |
| compliance/calendar.md | 49 | share allotment | high |
| compliance/calendar.md | 49 | director change | high |
| compliance/calendar.md | 70 | the outward return depends on registered invoices | high |
| compliance/calendar.md | 70 | the withholding statement depends on challans | high |
| compliance/calendar.md | 70 | certificates depend on the statement being processed | high |
| compliance/company-law-and-entities.md | 14 | one PAN | high |
| compliance/company-law-and-entities.md | 15 | Hindu undivided family &#124; Family capital, member loans &#124; As above &#124; As above &#124; Karta's authority | high |
| compliance/company-law-and-entities.md | 20 | As company with more instrument types | high |
| compliance/company-law-and-entities.md | 21 | Section 8 company &#124; Company capital; funds by restriction &#124; Accrual &#124; Schedule III with fund disclosures &#124; No distribution to members | high |
| compliance/company-law-and-entities.md | 50 | Loans, deposits, charges &#124; &#91;Loans and capital&#93;(/workflows/loans-and-capital/) registers feeding the returns | high |
| compliance/company-law-and-entities.md | 58 | Most small and medium companies and non-company entities | low |
| compliance/company-law-and-entities.md | 60 | Tax computation standards &#124; Everyone, for tax &#124; Tax layer adjustments | high |
| compliance/company-law-and-entities.md | 76 | Late payment by buyers and the 45-day rule are among the best-evidenced pains on both sides of the ledger | low |
| compliance/company-law-and-entities.md | 80 | event-based filings for charges | high |
| compliance/company-law-and-entities.md | 80 | share allotments | high |
| compliance/company-law-and-entities.md | 80 | director changes | high |
| compliance/gst.md | 44 | invoice-cum-bill of supply | high |
| compliance/gst.md | 80 | Capital goods &#124; Credit tied to the asset; no depreciation on the credit portion; reversal on early disposal | high |
| compliance/gst.md | 105 | Three-way diff: books, outward return, summary return &#124; Mismatches are the commonest notice trigger | low |
| compliance/gst.md | 117 | Pharmacies &#124; Rates by precise tariff line; expiry returns and breakage as credit notes or fresh supplies &#124; Classification precision; returns long after the sale | high |
| compliance/gst.md | 118 | Old gold from consumers; making charges; job work &#124; Purchases from unregistered persons; mixed supply | high |
| compliance/gst.md | 119 | Works contracts and real estate &#124; Advances, stage billing, retention; special schemes &#124; Time of supply and valuation | high |
| compliance/gst.md | 120 | Transporters &#124; Reverse charge on freight; forward-charge election by year &#124; Recipient-side liability and elections | high |
| compliance/gst.md | 123 | Franchise networks &#124; Royalty as a service; advertising funds; transfers between a franchisor's own registrations &#124; Related-party valuation | high |
| compliance/pack-architecture.md | 39 | the commonest modelling mistake is to collapse them | low |
| compliance/pack-architecture.md | 47 | Company or LLP identification number &#124; Entity &#124; Registrar filings | high |
| compliance/pack-architecture.md | 49 | Importer-exporter code, letter of undertaking &#124; Entity &#124; Export documents and refunds | high |
| compliance/payroll-statutory.md | 55 | Statutory bonus &#124; No &#124; Yes &#124; Within eight months of year-end &#124; Register &#124; Verified | high |
| compliance/payroll-statutory.md | 64 | the test fixture in the research balances to the rupee | low |
| compliance/payroll-statutory.md | 81 | Perquisites &#124; Valued by rule (accommodation, vehicle, concessional loans, stock awards) | high |
| compliance/withholding-tax.md | 8 | Withholding is the area users most often get wrong | low |
| compliance/withholding-tax.md | 43 | Lower or nil deduction certificates &#124; Stored with validity dates, rate and amount limit | high |
| compliance/withholding-tax.md | 68 | Certificates &#124; Generated after the statement is processed; issue tracked per party | high |
| compliance/withholding-tax.md | 97 | loans accepted or repaid in cash | high |
| ai/api-design.md | 80 | &#96;type&#96;, &#96;title&#96;, &#96;status&#96;, &#96;detail&#96; &#124; Standard problem details | low |
| ai/api-design.md | 148 | the common practice across the accounting and payments APIs studied | low |
| ai/api-design.md | 148 | several incumbent APIs for Indian SMEs publish daily and per-minute caps | low |
| ai/mcp-server.md | 8 | any compliant assistant, coding tool or agent framework | low |
| ai/mcp-server.md | 113 | RS--&gt;&gt;Cl: 401 + pointer to protected-resource metadata | low |
| ai/principles.md | 56 | Send e-mail reminder | low |
| adaptability/change-playbooks.md | 36 | Use the rate of the original invoice | high |
| adaptability/extensibility.md | 66 | Incumbent desktop products owe much of their reach to deep customisation languages | low |
| adaptability/extensibility.md | 66 | much of their upgrade pain to the same thing | low |
| adaptability/extensibility.md | 66 | customisations blocking upgrades | low |
| adaptability/extensibility.md | 66 | 95% case | low |
| adaptability/regulatory-change-model.md | 17 | products shipped support between the same day and several weeks later | low |
| adaptability/regulatory-change-model.md | 54 | 455 dated changes | low |
| adaptability/regulatory-change-model.md | 58 | Rule or condition &#124; 115 &#124; 25% | low |
| adaptability/regulatory-change-model.md | 59 | Rate or threshold value &#124; 111 &#124; 24% | low |
| adaptability/regulatory-change-model.md | 60 | Workflow or process step &#124; 92 &#124; 20% | low |
| adaptability/regulatory-change-model.md | 61 | Document or return schema &#124; 51 &#124; 11% | low |
| adaptability/regulatory-change-model.md | 62 | Withdrawal, deferral or reversal &#124; 33 &#124; 7% | low |
| adaptability/regulatory-change-model.md | 63 | Report format &#124; 20 &#124; 4% | low |
| adaptability/regulatory-change-model.md | 64 | Whole regime &#124; 20 &#124; 4% | low |
| adaptability/regulatory-change-model.md | 65 | Integration or API &#124; 13 &#124; 3% | low |
| adaptability/regulatory-change-model.md | 67 | about half of all changes are a value or a condition | low |
| adaptability/regulatory-change-model.md | 67 | one change in fourteen is a withdrawal or deferral | low |
| adaptability/regulatory-change-model.md | 67 | the six e-invoicing threshold steps gave between 24 and 83 days | low |
| adaptability/rule-packs.md | 141 | the default most businesses use | low |
| platform/integrations.md | 50 | Company registry &#124; Annual filings, events &#124; Form data and validated files; signing by the company's officers &#124; Detailed validation rules unverified | high |
| platform/integrations.md | 74 | the customer's CA very often works in a different product | low |
| platform/migration-and-onboarding.md | 8 | Switching cost is the incumbents' strongest defence. | low |
| platform/multi-tenancy-and-scale.md | 42 | the single-book owner is the overwhelming majority of registered enterprises | low |
| platform/multi-tenancy-and-scale.md | 78 | A substantial share of small establishments work with unreliable connectivity | low |
| platform/security-and-privacy.md | 19 | deletion duties | high |
| product/capability-map.md | 14 | Use-case matrix over 30 business types | low |
| product/capability-map.md | 142 | Inter-branch posting, inter-company and consolidation serve a minority of businesses | low |
| product/capability-map.md | 147 | Thirty-eight finance workflows are needed by at least 24 of the 30 business types studied. | low |
| product/capability-map.md | 162 | input-tax reconciliation sits exactly at the 80% line | low |
| product/capability-map.md | 162 | receivable ageing just below it | low |
| product/disruption-thesis.md | 14 | Ubiquity among accountants | low |
| product/disruption-thesis.md | 14 | desktop reliability | low |
| product/disruption-thesis.md | 16 | large installed base | low |
| product/disruption-thesis.md | 18 | Shallow accounting; limited multi-entity | low |
| product/disruption-thesis.md | 19 | Not a ledger | low |
| product/disruption-thesis.md | 38 | Retrofitting them onto a desktop voucher model or a per-screen cloud app is a rewrite. | low |
| product/disruption-thesis.md | 60 | CAs influence software choice | low |
| product/personas-and-jobs.md | 15 | Serves tens to hundreds of clients | low |
| product/personas-and-jobs.md | 61 | Command search and full keyboard operation &#124; TallyPrime &#124; &#91;Keyboard-first experience&#93;(/ai/human-experience/) | low |
| product/principles.md | 12 | 38 of 102 finance use cases are shared by at least 80% of the 30 business types studied | low |
| roadmap/risks-and-open-questions.md | 43 | Reach scores weight 30 business types equally. | low |
| roadmap/verify-before-build.md | 17 | Most goods nil from 22 September 2025 | high |
| roadmap/verify-before-build.md | 18 | Secondary sources disagree on some forms (for example which form carries virtual digital asset statements, and certificate numbers). | high |
| roadmap/verify-before-build.md | 23 | A consultation on shortening the period was reported in January 2026 | high |
| roadmap/verify-before-build.md | 32 | a secondary source refers to a revised mechanism from 1 April 2026 | high |
| roadmap/verify-before-build.md | 39 | - Rates for payments to non-residents depend on treaties, surcharge and cess; not researched to rule level. | high |
| roadmap/verify-before-build.md | 58 | The incurred-loss allowance model for entities outside Ind AS | high |
| start/glossary.md | 45 | An account that offsets another, such as accumulated depreciation | low |
| start/glossary.md | 48 | Property, plant and equipment | low |
| start/glossary.md | 50 | converged with IFRS | low |
| start/glossary.md | 70 | GSP / ASP &#124; GST Suvidha provider / application service provider | low |
| start/glossary.md | 72 | Permanent account number / tax deduction account number | low |
| start/glossary.md | 73 | Ministry of Corporate Affairs / Registrar of Companies | low |
| start/glossary.md | 77 | Provident fund, employees' state insurance | low |
| start/glossary.md | 80 | Indian Computer Emergency Response Team | low |
| start/glossary.md | 81 | Unified Payments Interface | low |
| start/glossary.md | 82 | Chartered accountant | low |
| start/glossary.md | 88 | Application programming interface | low |
| start/glossary.md | 93 | A pattern that records events in the same transaction as the data change | low |
| start/overview.md | 60 | Of 102 finance use cases studied across 30 kinds of business, 38 are needed by at least four in five. | low |
| start/overview.md | 60 | All 38 are kernel, cash, tax or close functions. | low |
| start/overview.md | 70 | Company is the unit; branches and registrations are add-ons | low |
| start/overview.md | 71 | Tax logic in program code; updates ship as releases | low |
| start/overview.md | 72 | API added later, covering part of the product | low |
| start/overview.md | 73 | AI as an assistant bolted onto screens | low |
| start/scope-and-non-goals.md | 32 | Statutory audit, tax advice, return filing as a professional service &#124; Belongs to licensed professionals | high |
| start/scope-and-non-goals.md | 33 | Lending, payments licence, insurance &#124; Regulated activities | high |
| start/scope-and-non-goals.md | 67 | Micro business &#124; One owner, one place, often below registration thresholds &#124; Simple mode; phase 1 | low |
| start/scope-and-non-goals.md | 71 | CA and accounting practices &#124; Hundreds of client books &#124; Practice workspace from phase 1 | low |

## Cited-ID problems

| File | Line | Statement as written | Claim ID | Citation finding and repair | Stakes |
| --- | --- | --- | --- | --- | --- |
| multi-entity/patterns.md | 104 | 05-064 to 05-124 for registrations and transfers | 05-103, 05-104, 05-105, 05-106, 05-107, 05-108, 05-109, 05-110, 05-111, 05-112, 05-113, 05-114, 05-115, 05-116, 05-117 | The registration range crosses combined statements, reliefs and franchise or revenue claims. Cite 05-064 to 05-094 and 05-118 to 05-124 for registration and transfer rules. Branch bookkeeping has its own range. | high |
| compliance/payroll-statutory.md | 92 | Wage definition and the half test with a worked example | 03-208 | This is the second proviso and exclusions. For the worked example use 03-308 and recheck its inconsistent allowance total. | high |
| compliance/payroll-statutory.md | 98 | Accounting entries and fixtures | 03-134, 03-147, 03-148, 03-149, 03-150 | These describe entries and benefit recognition. Cite a calculated fixture separately, e.g. 03-075 for PF amounts only. | high |
| ai/api-design.md | 148 | caps that interrupt batch work | 07-033 | This describes an outage requiring human intervention. Use 07-032 for a batch hitting an API ceiling. | low |
| ai/api-design.md | 150 | Token exchange with an actor chain for delegated agents | 09-311 | This is an A2A task lifecycle. The RFC 8693 actor chain is 09-059. | low |
| ai/mcp-server.md | 11 | deprecated server-initiated sampling and dynamic client registration | 09-060 | This record describes version metadata and headers. Cite 09-028 for dynamic registration deprecation. | low |
| ai/mcp-server.md | 166 | Existing finance MCP servers differ widely in whether writes are confirmed | 09-032 | This concerns annotation trust. Use 09-072, 09-263 and 09-316 for finance write policies. | low |
| adaptability/regulatory-change-model.md | 50 | replacement of e-way bill authentication with full-payload encryption | 10-216 | Deprecation alone is recorded here. The replacement payload requirement is 10-217. | low |
| adaptability/regulatory-change-model.md | 50 | new columns in GSTR-7 | 10-313 | This dates BUSY release 274. Use 10-314 and 10-382 for fields or 01-346 for the form change. | high |
| platform/multi-tenancy-and-scale.md | 42 | the single-book owner is the overwhelming majority of registered enterprises | 08-001, 08-005 | These are MSME and size-class counts including UAP. They do not measure owners, book sets or organisational complexity. | low |

## Posting rules and chart of accounts

Reviewed all 163 rules in order for the event, gate, debit, credit and tax treatment, including paired entries and reversals. J074, J077 and J163 intentionally have no GL effect. Each of the other 160 admits equal debits and credits with consistent inputs. No row unconditionally swaps the two sides. The following cases can still produce the wrong economic result or fail to clear. The amounts here illustrate the checks.

All 322 chart roles were checked against their headings and normal sides. There are 123 assets, 66 liabilities, 29 equity or fund roles, 32 income roles and 72 expense roles. All 23 departures from the usual class side are consistent with contra accounts or cost recovery. No definite type or normal-side inversion was found. A normal side is a default for sign checks, with exceptions below.

| File | Line | Rule or role | Reason and treatment |
| --- | --- | --- | --- |
| core/posting-rule-catalogue.md | 45 | J004 · conditional double recognition | If the sale already debited AR and credited sales and output tax, tender acceptance must debit card or UPI clearing and credit AR. The printed credit to sales and tax is correct only for a single combined sale and tender entry. J005 then clears the gross amount. |
| core/posting-rule-catalogue.md | 60–61 | J019–J020 · progress delta | Debit the contract asset for earned revenue not already recognised. With 250 newly earned and 200 billed out of that asset, recognise 250 then move 200 to receivables, leaving 50. Posting only the 50 excess in J019 and crediting the asset 200 in J020 would understate income and overdraw the asset. The worked example at line 294 uses the correct gross delta. |
| core/posting-rule-catalogue.md | 64–66 | J023–J025 · fee base | J023 says the proceeds exclude the fee, yet J024 debits the principal payable for the fee. For 100 collected including 10 gross fee, credit payable 100, debit it 10 for the commission and tax, then debit it 90 on remittance. Starting at 90 would leave only 80. If the fee is collected separately, credit fee income and tax against that separate receipt and omit J024. |
| core/posting-rule-catalogue.md | 67–69 | J026–J028 · clearing identity | J026 debits Marketplace settlement. The fee and payout credit Settlement clearing. Bind all three to the same marketplace control and settlement key or post an explicit transfer. Otherwise the individual entries balance but the two controls stay open. At line 289 the check is 1,180 − 118 − 1,062 = 0. |
| core/posting-rule-catalogue.md | 72 | J031 · taxed advances | With a gross deposit of 118 and tax of 18 already posted, the remaining advance debit is 100. For a 590 folio debit 100 advance and 472 AR against 500 room income and 72 incremental output tax. Crediting full tax of 90 would leave an 18 gap unless prior output tax is also debited as in J014. Enforce the net instruction in the last column. |
| core/posting-rule-catalogue.md | 151 | J080 · net interest payment | The printed bank-only credit fits gross settlement. If withholding is due on accrued interest of 20 and the lender receives 18, debit accrued interest 20 and credit bank 18 and withholding payable 2, plus matching principal legs. If withheld at accrual, clear only the remaining lender balance. Do not withhold twice. |
| core/posting-rule-catalogue.md | 211–212 | J115–J116 · transit cut-off | A dispatch credits goods before the destination debits them. Until acceptance, the origin has a due-from with no reciprocal liability. At cut-off debit owned goods in transit and credit the destination due-to, then reclassify transit to local goods on receipt. Avoid duplicating J116. See 05-098 to 05-100. |
| core/posting-rule-catalogue.md | 217 | J121 · elimination scope | The signs work for matched income and expense plus matched AR and AP. If the buyer capitalised the recharge or holds stock, there is no corresponding expense to credit. Clear the reciprocal balance separately and eliminate against the actual cost, asset and unrealised margin as appropriate. Preserve third-party tax balances. See 05-024 and 05-038. |
| core/chart-of-accounts.md | 170 | A099 · asset label | Debit is correct for qualifying borrowing costs capitalised during construction. “Capitalised borrowing” can be read as the principal. Keep principal in debt and map only eligible cost here, consistent with J086 and 04-070. |
| core/chart-of-accounts.md | 281–282 | E187 and E188 · gross versus net | Calls unpaid correctly carry a debit against called-up capital. If “Paid equity capital” already means the paid amount, deducting E188 again understates equity. Use called-up 100 less unpaid 20 or paid 80 alone. |
| core/chart-of-accounts.md | 291–293, 369–371, 431 | E197–E199, X255–X257, X320 · two-sided balances | Translation and OCI reserves can accumulate losses. Inventory changes can be credits as stock grows and debits as it falls. Reconciliation differences can run either way. Keep the proposed classes but allow both signs. In particular J111 correctly debits the remeasurement loss despite E198’s default credit. |
| core/open-items.md | 18 | Supplier credit note · cross-check against J036 and J037 | A supplier credit note reducing a purchase is grouped with purchase bills as a credit payable. It should debit AP, reducing the open bill or leaving a supplier debit, with a credit to the underlying cost or asset and applicable input tax reversal. A 100 bill less a 20 supplier credit leaves 80 payable. The catalogue itself has the correct direction. |

The eight synthetic cases on lines 289–296 recompute correctly. In particular, the disposal balances at 1,013 per side, closing WIP is 150, the FX sequence leaves a net loss of 100 and the year-end sweep transfers 200 once. J155 also balances because processed cost includes stock at the worker plus the conversion charge, while AP includes only the gross conversion bill.

The JSONL contains only the three factual exception classes. The journal and account observations concern posting design and are confined to this section.
