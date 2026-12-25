# India GST for accounting software · 26 December 2026

## Summary

- Registration, composition and quarterly filing need separate decisions. Evaluate national PAN turnover, then apply State, activity and mandatory-registration tests. [01-002](#c002), [01-003](#c003), [01-004](#c004), [01-005](#c005), [01-009](#c009), [01-012](#c012), [01-016](#c016), [01-017](#c017)
- Keep distinct registrations in separate books for GST. A branch movement can create a taxable supply without a sale. Distinguish third-party service credits from internally generated services. [01-008](#c008), [01-048](#c048), [01-050](#c050), [01-051](#c051), [01-175](#c175), [01-179](#c179)
- The 56th Council transition left special rates alongside 5%, 18% and 40%. The 28% goods schedule was removed in February 2026. The cited compensation cess collection period ended on 31 March 2026. [01-022](#c022), [01-023](#c023), [01-270](#c270), [01-272](#c272), [01-274](#c274)
- For hotels test the accommodation value and the premises status separately. November 2026 introduced limited input-service exceptions at the low rate. [01-027](#c027), [01-028](#c028), [01-034](#c034), [01-273](#c273), [01-278](#c278), [01-279](#c279)
- For later discounts from November 2026, distinguish a commercial rebate from a tax credit note and retain recipient reversal evidence. [01-071](#c071), [01-289](#c289), [01-290](#c290), [01-340](#c340), [01-341](#c341)
- Apply the e-invoice mandate above ₹5 crore under the notification chain. Apply the 30-day IRP window at ₹10 crore and above. Use a separate B2C payment QR test. [01-074](#c074), [01-076](#c076), [01-084](#c084), [01-086](#c086), [01-103](#c103), [01-331](#c331)
- Test movement independently of invoice tax. The 180-day source-document limit and 360-day extension limit run from different events. Mandatory Ship-To GSTIN and voluntary closure were put on hold. [01-110](#c110), [01-112](#c112), [01-125](#c125), [01-126](#c126), [01-132](#c132), [01-133](#c133)
- Route outward corrections through GSTR-1A before 3B. Reconcile the recipient’s next-period 2B separately and preserve IMS decisions and recomputations. [01-150](#c150), [01-157](#c157), [01-159](#c159), [01-259](#c259), [01-262](#c262), [01-343](#c343)
- Keep RCM cash liability, eligible credit, temporary reversals and reclaims separate. Never equate a matching inward record with full eligibility. [01-209](#c209), [01-211](#c211), [01-225](#c225), [01-227](#c227), [01-233](#c233), [01-238](#c238), [01-239](#c239)
- Screen specified waste purchases for supplier registration. Apply the reverse-charge and deduction rules with their own conditions. [01-182](#c182), [01-184](#c184), [01-282](#c282), [01-381](#c381)
- Version refund calculations by credit type and availment date. The November 2026 inverted-duty change and April 2027 capital-credit change have different start dates. [01-302](#c302), [01-305](#c305), [01-316](#c316)
- Prepare for the notified January 2027 recipient e-invoice scope and INV-01 version 1.2. E-way bill number expansion has a different evidence status. [01-107](#c107), [01-309](#c309), [01-311](#c311), [01-313](#c313)


## Findings

**Reading the evidence.** Each linked ID opens the underlying page. The matching record in [the JSONL ledger](claims/01-gst.jsonl) carries the exact extract, source class, confidence and date. Extracts are search anchors for the cited passage. Read the surrounding clauses and schedules for qualifications. For comparison collapse runs of whitespace in visible HTML or extracted PDF text to one space. A dash means the original effective date is UNVERIFIED and is stored as null.

¹ Dates identify the operative change, including backdating. A month, quarter or FY implementation uses the first day of the relevant period. For guidance, waivers, releases and proposals the date can instead identify the cited clarification, start of the affected window, release or stated target. A target records intent only. Historical rows describe their stated period. Use the later amendment in the same topic and the conflict register before configuring a current rule.

CT denotes Central Tax notifications, CTR Central Tax (Rate), IT Integrated Tax and ITR Integrated Tax (Rate). Unless stated as a combined or integrated figure, a central amount is one component. Verify the corresponding State or UT notification separately. The evidence scale is high for direct dated support, medium for undated rules, summaries and provider documentation, low for unresolved contradictions or unconfirmed leads. Confidence concerns what the source supports, including the fact that a proposal was made.

### Decision tests for the accounting interface

These are derived acceptance tests. Inputs are hypothetical and assume no additional exemption or extension. Each result is limited to the named test.

| Input | Expected application behaviour | Basis |
| --- | --- | --- |
| Prior-year national turnover exactly ₹5 crore, never higher, ordinary registered supplier | Allow the turnover leg of QRMP. Use the four-digit invoice rule with B2C exception. The IRN amount test alone does not trigger. | [01-016](#c016), [01-017](#c017), [01-029](#c029), [01-074](#c074), [01-076](#c076), [01-084](#c084) |
| AATO ₹10 crore and covered credit note dated 1 April | Queue before 30 April ends. Flag 1 May as outside the IRP window. Retain the independent §34 deadline. | [01-070](#c070), [01-103](#c103), [01-331](#c331) |
| Two domestic GSTINs under one PAN, invoice-free goods transfer, full buyer ITC | Raise a distinct-person supply review. Capture invoice value and branch entitlement, then test EWB separately. Do not apply the head-office services example to goods. | [01-008](#c008), [01-048](#c048), [01-050](#c050), [01-051](#c051), [01-110](#c110) |
| One central software invoice serves two registered branches with relevant turnovers 3 and 7, eligible pool ₹1,000 | Allocate ₹300 and ₹700 at ISD before head conversion, preserve the denominator and credit period. Handle internally delivered management work separately. | [01-051](#c051), [01-175](#c175), [01-176](#c176), [01-179](#c179), [01-200](#c200) |
| A room sold for exactly ₹7,500 in December, another unit exceeded ₹7,500 at that property last FY | Apply low-room treatment to the stay. Evaluate restaurant service at a specified premises even for this guest. Inspect eligible same-line inputs separately. | [01-027](#c027), [01-034](#c034), [01-273](#c273), [01-275](#c275), [01-278](#c278) |
| Taxable and exempt lines share a transport invoice | Use taxable consignment value including applicable tax and cess and exclude exempt goods. Run route and job-work exceptions before the threshold result. | [01-110](#c110), [01-111](#c111), [01-112](#c112), [01-285](#c285) |
| Wholly within West Bengal, ₹80,000 ordinary dispatch versus qualifying job-work return in December | Require the ordinary movement EWB. Apply the local exception for qualifying return to principal. An interstate job-work trip requires a new test. | [01-112](#c112), [01-285](#c285) |
| Supplier reports invoice but leaves corresponding 3B unfiled. Customer has paid the supplier | Close the payment-age test independently. Continue monitoring the supplier-filing test through the September and November checkpoints. | [01-225](#c225), [01-226](#c226), [01-227](#c227) |
| Customer accepted a credit note and had claimed only part of the corresponding ITC | Record attributable credit actually availed for the reversal test and subtract any amount already reversed. Keep the supplier’s reduction decision linked. | [01-071](#c071), [01-259](#c259), [01-261](#c261), [01-289](#c289) |
| Restaurant marketplace order also contains merchant-liable goods | Identify who invoices and pays for each line, remove covered §9(5) service from TCS net value and reconcile ECO and merchant reporting separately. | [01-191](#c191), [01-202](#c202), [01-389](#c389) |
| SEZ unit has a valid GSTIN but purchase lacks authorised-operation evidence | Classify as interstate and pause zero-rating approval pending proof. Keep paid and unpaid routes and endorsements distinct. | [01-035](#c035), [01-292](#c292), [01-294](#c294), [01-390](#c390) |
| December receipt from unregistered vendor subject to RCM with January self-bill | Track the 30-day document clock now. Review the IRP transition against the dated invoice and applicable rollout rules before transmission. Transition grandfathering is UNVERIFIED. | [01-058](#c058), [01-059](#c059), [01-107](#c107), [01-309](#c309), [01-311](#c311) |

### Registration by entity, State and capacity

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c001"></a>[01-001][S001] | 2017-07-01 | CT 09/2017 | CGST commencement included §§6–9, 11–21, 31–41 and 44–50. The notification enumerates exceptions. | primary · high |
| <a id="c002"></a>[01-002][S002] | — | CGST §2(6) | Aggregate turnover combines taxable, exempt, export and interstate supplies across the PAN nationally. Exclude inward RCM and GST including cess. | primary · medium |
| <a id="c003"></a>[01-003][S002] | — | CGST §22(1) | Ordinary taxable supply threshold exceeds ₹20 lakh in a financial year. The statutory special-category starting point is over ₹10 lakh, subject to State enhancements. | primary · medium |
| <a id="c004"></a>[01-004][S003] | 2019-04-01 | CT 10/2019 | Exclusive goods suppliers gained a conditional registration exemption through ₹40 lakh. Exclude §24 cases, voluntary or continuing registrations and listed goods including 2105 00 00, 2106 90 20 and chapter 24 in the original table. | primary · high |
| <a id="c005"></a>[01-005][S003] | 2019-04-01 | CT 10/2019(c) | The exemption excludes intra-State supplies in Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Puducherry, Sikkim, Telangana, Tripura and Uttarakhand. | primary · high |
| <a id="c006"></a>[01-006][S002] | — | CGST §25(1) | Apply in every liable State or UT within 30 days of liability. Casual and non-resident applicants must apply at least five days before business starts. | primary · medium |
| <a id="c007"></a>[01-007][S002] | — | CGST §25(1)–(2) | Default to one registration per State or UT. Multiple places can obtain separate registrations subject to conditions. Separate SEZ unit or developer registration from outside business in the same State. | primary · medium |
| <a id="c008"></a>[01-008][S002] | — | CGST §25(4)–(5) | Multiple registrations are distinct persons, including within one State. Establishments in another State or UT are also treated as distinct under (5). | primary · medium |
| <a id="c009"></a>[01-009][S002] | — | CGST §24 | Compulsory classes include taxable casual and non-resident suppliers, RCM payers, §9(5) payers, §51 deductors, ISDs, agents and specified e-commerce participants. Check exemptions before applying. | primary · medium |
| <a id="c010"></a>[01-010][S002] | — | CGST §25(6),(9) | A §51 deductor can use TAN in lieu of PAN. UIN is a separate identity for specified international bodies, missions and notified persons including for refunds. | primary · medium |
| <a id="c011"></a>[01-011][S002] | — | CGST §27 | Casual and non-resident certificates last the shorter of requested duration and 90 days. A further ≤90 days requires cause. Require estimated tax deposit and top-up on extension. | primary · medium |
| <a id="c318"></a>[01-318][S141] | — | GST Council registration flyer | For ordinary PAN-based GSTIN use 15 positions, first two State, next ten PAN, two entity code and last checksum. | primary · medium |
| <a id="c408"></a>[01-408][S141] | — | GST Council registration flyer | Exclusive non-liable or wholly exempt supply and an agriculturist to extent of produce from cultivation have registration relief. | primary · medium |
| <a id="c409"></a>[01-409][S141] | — | CT 05/2017 per GST flyer | Historical registration relief for suppliers whose entire tax is payable by recipients under RCM is subject to later exclusions. | primary · medium |
| <a id="c204"></a>[01-204][S092] | 2019-02-01 | ICAI registration handbook | Special-category States for registration narrowed to Manipur, Mizoram, Nagaland and Tripura. | secondary · medium |
| <a id="c205"></a>[01-205][S092] | — | ICAI registration handbook | ₹40 lakh exception list also identifies fly ash bricks, aggregates and blocks, fossil-meal bricks, building bricks and earthen or roofing tiles. | secondary · medium |
| <a id="c319"></a>[01-319][S141] | — | IT 10/2017 as amended by IT 03/2019 | Interstate taxable service suppliers through ₹20 lakh national turnover, or ₹10 lakh in Manipur, Mizoram, Nagaland and Tripura, have a registration exemption per flyer. | primary · medium |
| <a id="c320"></a>[01-320][S141] | 2018-10-22 | IT 03/2018 per GST flyer | Interstate handicraft suppliers have relief from compulsory registration through the specified threshold, subject to instrument conditions. | primary · high |
| <a id="c201"></a>[01-201][S089] | 2023-10-01 | CT 34/2023 | Conditional §52 platform goods seller exemption requires both years within local registration threshold, no interstate goods, one State or UT via ECO, PAN validation and enrolment before supply. Enrolment ends on registration. | primary · high |
| <a id="c164"></a>[01-164][S074] | 2023-08-04 | CT 38/2023 | Rule 10A bank information deadline becomes earlier of 30 days after grant or before GSTR-1 or IFF for covered registrants. | primary · high |

### Composition, monthly filing and QRMP eligibility

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c012"></a>[01-012][S004] | 2019-04-01 | CT 14/2019 | §10(1) composition election ceiling became ₹1.5 crore preceding FY, ₹75 lakh for Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Sikkim, Tripura and Uttarakhand, subject to exclusions. | primary · high |
| <a id="c013"></a>[01-013][S005] | 2019-04-01 | CTR 02/2019 | Conditional alternative for persons outside §10(1) with prior turnover ≤₹50 lakh on first ₹50 lakh supplies, 3% central component. | primary · high |
| <a id="c014"></a>[01-014][S006] | — | CGST r7 | Central composition components are 0.5% on qualifying manufacturers’ turnover, 2.5% for Schedule II 6(b), 0.5% on taxable turnover for other §10(1) suppliers and 3% under §10(2A). | primary · medium |
| <a id="c015"></a>[01-015][S002] | — | CGST §10 | Composition taxpayers cannot collect tax from customers or take ITC. Check common PAN election, barred interstate outward supplies and lapse on crossing the limit. | primary · medium |
| <a id="c016"></a>[01-016][S007] | 2021-01-01 | CT 84/2020 | QRMP permits quarterly returns with monthly payment for opting taxpayers through ₹5 crore preceding FY. Crossing in a quarter ends eligibility from the next quarter. | primary · high |
| <a id="c017"></a>[01-017][S008] | — | GSTN QRMP FAQ | Use PAN turnover ≤₹5 crore for current and preceding FY where applicable. Require regular status or exit from composition, last due 3B filed and no saved GSTR-1 for the applicable period. | primary · medium |
| <a id="c321"></a>[01-321][S023] | — | CGST §10(1) proviso | Additional services other than Schedule II 6(b) are limited to higher of 10% preceding FY State or UT turnover and ₹5 lakh. | primary · medium |

### Simplified registration, platform warehouses and cancellation

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c322"></a>[01-322][S142] | 2025-11-01 | CT 18/2025 r9A | Portal-selected r8, 12 and 17 applications qualify for electronic registration within three working days based on risk parameters. | primary · high |
| <a id="c263"></a>[01-263][S114] | 2025-11-01 | GSTN update r14A | Simplified REG-01 election where assessed monthly registered-customer output tax ≤₹2.5 lakh including cess. One such registration per PAN per State/UT. Aadhaar for primary authorised signatory and at least one promoter/partner. Three working days from ARN subject to authentication. | primary · high |
| <a id="c323"></a>[01-323][S142] | 2026-04-01 | CT 18/2025 r14A(5) | REG-32 withdrawal requires returns for at least one tax period instead of three months, all due returns and no initiated §29 proceedings. | primary · high |
| <a id="c018"></a>[01-018][S009] | 2026-11-01 | CT 05/2026 r14B | Eligible goods suppliers without local physical presence may use a consenting §52 operator warehouse as principal place in another State or UT. REG-01 identifies home GSTIN. Covered monthly B2B output liability excluding same PAN must not exceed ₹2.5 lakh. | primary · high |
| <a id="c019"></a>[01-019][S009] | 2026-11-01 | CT 05/2026 r20 | Cancellation via REG-16 requires due filings and corresponding 3B where GSTR-1 or IFF has been furnished. | primary · high |
| <a id="c020"></a>[01-020][S009] | 2026-12-01 | CT 05/2026 r19(3) | For continuing r14A registrants the principal-place amendment takes effect on submission and required online validation. | primary · high |
| <a id="c021"></a>[01-021][S009] | 2026-12-01 | CT 05/2026 r44 | Rule 44(4) adds REG16 to the special credit calculation reporting provision. | primary · high |
| <a id="c291"></a>[01-291][S137] | 2026-12-01 | CT 08/2026 r20(5),(6) | Timely required returns and amounts paid allow electronic cancellation effective as requested and communication in REG-38. Missing prescribed statements or unpaid dues route to officer. | primary · high |
| <a id="c401"></a>[01-401][S023] | — | CGST §45 | Covered §39(1) filers submit final return within three months from later of cancellation date or cancellation order. | primary · medium |
| <a id="c402"></a>[01-402][S006] | — | CGST r81 | Final return uses GSTR-10. | primary · medium |

### Rate schedules, compensation cess and 2026 amendments

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c274"></a>[01-274][S125] | 2025-09-22 | 56th Council FAQ | General transition date 22 September with specified tobacco products deferred. | primary · medium |
| <a id="c022"></a>[01-022][S010] | 2025-09-22 | ITR 09/2025 | Replacement goods schedules I, II and III set integrated rates of 5%, 18% and 40% respectively. | primary · high |
| <a id="c023"></a>[01-023][S010] | 2025-09-22 | ITR 09/2025 | Schedules IV, V and VI prescribe 3%, 0.25% and 1.50%. The original schedule VII carried 28%. | primary · high |
| <a id="c271"></a>[01-271][S122] | 2025-09-22 | Cess Rate 02/2025 | Substituted nil against specified serials including 2, 3, 4, 4A, 4B, 39, 40, 54 and 55. | primary · high |
| <a id="c025"></a>[01-025][S011] | 2026-02-01 | CTR 19/2025 | Central schedule II at 9% takes biris 2403 19 21 and 2403 19 29. Schedule III at 20% takes specified pan masala and tobacco including cigarettes. Central schedule VII at 14% is omitted. | primary · medium |
| <a id="c026"></a>[01-026][S011] | 2026-02-01 | Cess Rate 03/2025 | Nil compensation cess replaces the listed chapter 21 and 24 pan masala and tobacco entries. | primary · medium |
| <a id="c272"></a>[01-272][S123] | 2026-02-01 | ITR 19/2025 | Integrated schedule II 18% adds biris 2403 19 21 and 29. Schedule III 40% adds specified pan masala and tobacco. Schedule VII 28% omitted. | primary · high |
| <a id="c270"></a>[01-270][S121] | 2022-07-01 | Cess 01/2022 | Notified compensation cess collection period runs through 31 March 2026. | primary · high |
| <a id="c277"></a>[01-277][S127] | 2026-10-08 | 57th Council release | The release describes process recommendations covering registration, returns, refunds and adjudication. | primary · medium |
| <a id="c283"></a>[01-283][S132] | 2026-11-01 | CTR 02/2026 | Retreaded tractor tyres 4012 enter 2.5% central schedule and are carved out of the 9% entry. Entry 237 includes specified registered seaweed biostimulants. | primary · high |
| <a id="c284"></a>[01-284][S133] | 2026-11-01 | CTR 03/2026 | Adds psyllium seeds 1211 90 13 as entry 87A in CT Rate 10/2025 schedule. | primary · high |
| <a id="c105"></a>[01-105][S049] | 2026-02-01 | CT 20/2025 r31D | Use declared retail sale price less applicable tax on matching descriptions under 2106 90 20, 2401, 2402, 2403, 2404 11 00 and 2404 19 00, subject to exclusions including biris and tobacco leaves. | primary · high |
| <a id="c385"></a>[01-385][S049] | 2026-02-01 | CT 20/2025 r31D | Tax per component = RSP × component rate / (100 + sum of rates in percent). Use maximum on multiple printed prices, increased price on upward alteration and area-specific package where applicable. | primary · high |
| <a id="c106"></a>[01-106][S048] | 2026-02-01 | IRIS production | For at least one notified RSP HSN and document date from 1 February, IRIS suppresses checks 2194, 2234 and 2235. | official-vendor · medium |

### Product classification and sector-specific charges

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c024"></a>[01-024][S010] | 2025-09-22 | ITR 09/2025 Sch I | Pharmacy examples in the 5% schedule include serial 232 vaccines, 233 heading 3003 and 234 heading 3004 medicaments. Apply the descriptions and exceptions individually. | primary · high |
| <a id="c357"></a>[01-357][S156] | 2025-09-22 | ITR 10/2025 | Exemption schedule includes Annexure I entries for gene therapy, Agalsidase Beta and Imiglucerase. | primary · high |
| <a id="c355"></a>[01-355][S155] | 2025-09-22 | ITR 15/2025 serial 26 | Job work on chapter 71 diamonds 1.5%, listed categories including chapters 1–22 food products, chapter 30 goods and chapters 50–63 textiles 5%, residual job work and alcoholic liquor manufacture 18%. | primary · high |
| <a id="c376"></a>[01-376][S023] | — | CGST §8 | Composite supply follows principal supply. Mixed supply follows highest applicable rate constituent. | primary · medium |
| <a id="c203"></a>[01-203][S091] | — | Haryana AAAR Subway case facts | The record describes recurring royalty calculated as a percentage of gross sales. This example supplies a contract basis only. | primary · medium |
| <a id="c276"></a>[01-276][S126] | — | CBIC schedule 9973 | Published IP entry for transfer or permitting use or enjoyment shows 18%. Classification of a specific franchise agreement remains separate. | primary · medium |
| <a id="c027"></a>[01-027][S012] | 2025-04-01 | CTR 05/2025 | Specified-premises test uses any unit of hotel accommodation above ₹7,500 per day or equivalent in the preceding FY, by premises. | primary · high |
| <a id="c028"></a>[01-028][S012] | 2025-04-01 | CTR 05/2025 declarations | Alternatively declare specified premises from 1 January through 31 March of preceding FY, or within 15 days of registration application acknowledgement for new applicants. | primary · high |
| <a id="c034"></a>[01-034][S015] | 2025-04-01 | GST restaurant FAQ | Restaurant service at specified premises bears 18% with ITC. Outside specified premises the FAQ gives 5% without ITC. | primary · high |
| <a id="c273"></a>[01-273][S124] | 2025-09-22 | Government FAQ 2 Q6 and 56th transition | Accommodation ≤₹7,500 per unit per day moves to mandatory 5%, no election to 18% with ITC. Original no-credit wording must be read with November 2026 amendment. | primary · high |
| <a id="c356"></a>[01-356][S155] | 2025-09-22 | ITR 15/2025 serial 7(i) | Integrated accommodation rate entry 7(i) substituted to 5% with original credit restriction. | primary · high |
| <a id="c275"></a>[01-275][S126] | — | CBIC schedule 9963 | Residual accommodation above ₹7,500 and specified-premises restaurant service appear at 9% plus 9% = 18%. The same page’s low-room row shows older 12% treatment. | primary · medium |
| <a id="c278"></a>[01-278][S128] | 2026-11-01 | ITR 06/2026 item 7(i) | 5% accommodation condition now permits same-line hotel input service credit limited to tax at 5%. Gazette example gives ₹500 credit on ₹10,000 subcontract accommodation carrying ₹1,800 tax for a ₹7,000 onward booking. | primary · high |
| <a id="c279"></a>[01-279][S128] | 2026-11-01 | ITR 06/2026 item 7(ii) | Restaurant condition now carves out same-line restaurant services procured other than at specified premises from the credit prohibition. | primary · high |
| <a id="c280"></a>[01-280][S129] | 2026-11-01 | CTR 06/2026 | GTA definition covers road transport of goods with a consignment note by any name. | primary · high |
| <a id="c281"></a>[01-281][S130] | 2026-11-01 | CTR 09/2026 | §9(5) delivery entry excludes postal and courier services and excepts underlying providers liable for §22(1) registration. | primary · high |

### Invoice HSN and SAC versus outward summaries

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c029"></a>[01-029][S013] | 2021-04-01 | CT 78/2020 | Invoice HSN minimum 4 digits through ₹5 crore preceding FY and 6 above. Through ₹5 crore the supplier may omit HSN on invoices to unregistered persons. | primary · high |
| <a id="c030"></a>[01-030][S014] | 2022-11-01 | GSTN Table 12 phase 2 | GSTR-1 HSN phase 2 allowed manual entry with warnings and applied the 4/6 digit goods and services split. | primary · high |
| <a id="c031"></a>[01-031][S014] | 2025-05-01 | GSTN Table 12 phase 3 | From May returns GSTR-1/1A splits B2B and B2C. Select HSN from the list with master description, no manual code entry. | primary · high |
| <a id="c032"></a>[01-032][S014] | 2025-05-01 | GSTN phase 3 validation | Use amendment differentials. At launch value mismatches warned, B2B rows elsewhere required a B2B summary and B2C could be empty. | primary · high |
| <a id="c033"></a>[01-033][S014] | 2025-05-01 | GSTN phase 3 mapping | B2B sources include 4A, 4B, 6B, 6C and registered sides of 8, 9A/B/C and 15/15A as applicable. B2C reconciliation includes 5A, 6A, 7A and 7B. | primary · high |
| <a id="c258"></a>[01-258][S014] | 2025-05-01 | GSTN GSTR-1/1A Table 13 | Document-issued details mandatory when B2B or B2C supplies appear. Blank Table 13 triggers error. | primary · high |

### Place of supply for goods and domestic services

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c035"></a>[01-035][S016] | — | IGST §§7–8 | Compare supplier location with place of supply, including different States or UTs for interstate classification. To or by an SEZ unit or developer is interstate even within one State. | primary · medium |
| <a id="c036"></a>[01-036][S016] | — | IGST §10(1)(a)–(c) | Ordinary movement ends at delivery. Under third-person direction before or during movement, use that person’s principal place of business. Without movement use location at delivery. | primary · medium |
| <a id="c037"></a>[01-037][S017] | 2023-10-01 | Act 31 of 2023 §4, IGST §10(1)(ca) | For unregistered buyers override (a) and (c) with recorded invoice address, State name suffices. Fall back to supplier location. The text does not override (b). | secondary · medium |
| <a id="c038"></a>[01-038][S016] | — | IGST §§10(d),(e),11 | Assembly or installation uses site. Onboard supply uses loading point. Imports use importer location and exports a location outside India. | primary · medium |
| <a id="c039"></a>[01-039][S016] | — | IGST §12(2) | Domestic services default to registered customer location, otherwise recipient location with address on record, failing that supplier location. Check §§12(3)–(14) first. | primary · medium |
| <a id="c040"></a>[01-040][S016] | — | IGST §12(3)–(4) | Lodging follows property location, with recipient fallback for foreign property and allocation for multiple States. Restaurant and catering follow actual performance. | primary · medium |
| <a id="c366"></a>[01-366][S016] | — | IGST §12(5)–(6) | Training and appraisal use registered recipient location or actual performance for unregistered. Admission and ancillary services use event or attraction location. | primary · medium |
| <a id="c367"></a>[01-367][S016] | — | IGST §12(7) | Event organisation and sponsorship follow registered customer location, otherwise event location or recipient location for foreign event. Allocate multi-State single price. | primary · medium |
| <a id="c368"></a>[01-368][S016] | 2023-10-01 | Finance Act 2023 §161 | Proviso to §12(8) omitted. Freight including mail and courier uses registered customer location or handover point for unregistered. | primary · high |
| <a id="c369"></a>[01-369][S016] | — | IGST §12(9)–(10) | Passenger transport uses registered customer or unregistered embarkation. Unknown prepaid embarkation invokes default. Onboard services use first scheduled departure. | primary · medium |
| <a id="c370"></a>[01-370][S016] | — | IGST §12(11) | Fixed telecom uses installation, postpaid mobile billing address. Prepaid via distributor uses distributor address, direct uses sale or receipt location, electronic recharge uses recorded recipient location. | primary · medium |
| <a id="c371"></a>[01-371][S016] | — | IGST §12(12)–(14) | Banking and broking use recipient record else supplier. Insurance uses registered location or recipient record. Covered government advertising allocated by destination States. | primary · medium |

### Cross-border service tests

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c041"></a>[01-041][S016] | — | IGST §13(2) | When either party is outside India apply specific exceptions before defaulting to recipient location, then supplier when recipient location is unavailable in ordinary business. | primary · medium |
| <a id="c372"></a>[01-372][S016] | — | IGST §13(3)–(7) | Cross-border physical goods or personal presence cases use performance, remote work on goods uses goods location. Check re-exported temporary repair or processing exception. Property and event follow situs with territorial and allocation rules. | primary · medium |
| <a id="c373"></a>[01-373][S016] | — | IGST §13(8)(a),(c) | Account-holder services of specified financial providers and hiring transport including yachts but excluding aircraft and vessels through one month use supplier location. | primary · medium |
| <a id="c374"></a>[01-374][S016] | 2023-10-01 | Finance Act 2023 §162 | IGST §13(9) omitted. | primary · high |
| <a id="c375"></a>[01-375][S016] | — | IGST §13(10)–(12) | Cross-border passenger transport uses embarkation, onboard service first scheduled departure. OIDAR follows recipient. Taxable-territory deeming needs two consistent indicators among internet address supplied, card, bill address, IP, bank, SIM and landline. | primary · medium |
| <a id="c287"></a>[01-287][S111] | 2026-03-30 | Finance Act 2026 via Council | Council records omission of IGST §13(8)(b) intermediary place rule on assent. Revisit §13 default and other exceptions. | primary · high |

### Tax point, advances, rate transitions and consideration

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c042"></a>[01-042][S002] | — | CGST §12(2) | Goods default to earlier invoice or last required issue date versus payment. For excess receipts through ₹1,000 supplier may choose invoice date for the excess. | primary · medium |
| <a id="c043"></a>[01-043][S018] | 2017-11-15 | CT 66/2017 | Non-composition registered persons covered by this notice use §12(2)(a) for outward goods, removing the advance trigger for them including §14 situations. | primary · high |
| <a id="c044"></a>[01-044][S002] | — | CGST §13(2) | Services use earlier payment including advance or timely invoice. If late use earlier payment or provision. If neither test applies use receipt in recipient books. | primary · medium |
| <a id="c045"></a>[01-045][S002] | — | CGST §14 | For supplies before a rate change use the earlier invoice or payment if both follow the change, otherwise the one before it in a split case. For supplies after change use earlier of two prior events or the later-side event when split. Bank credit after four working days from change overrides ordinary payment dating. | primary · medium |
| <a id="c046"></a>[01-046][S002] | — | CGST §15(1)–(2) | Use transaction price when unrelated and price is sole consideration. Include qualifying separate levies, supplier debts borne by recipient, incidentals, late consideration charges and direct price subsidies other than Central or State subsidies. | primary · medium |
| <a id="c047"></a>[01-047][S002] | — | CGST §15(3), May 2025 text | Deduct invoice-recorded supply-time discounts. This version conditions later reductions on prior agreement, invoice linkage and corresponding ITC reversal. Check subsequent amendment before use. | primary · medium |
| <a id="c288"></a>[01-288][S136] | 2026-11-01 | CT 03/2026 | Finance Act 2026 §§153–155 brought into force. | primary · high |
| <a id="c289"></a>[01-289][S023] | 2026-11-01 | Finance Act 2026 §153 | §15(3)(b) now tests supplier credit note and recipient reversal of attributable ITC under §34 for a later discount. Former prior-agreement and specific-link wording is replaced. | primary · high |
| <a id="c290"></a>[01-290][S023] | 2026-11-01 | Finance Act 2026 §154 | §34(1) expressly adds the §15(3)(b) discount as a credit-note reason. | primary · high |
| <a id="c339"></a>[01-339][S148] | 2024-06-26 | CBIC 212/06/2024 | Later discount reversal evidence procedure used CA/CMA certificate with UDIN or recipient undertaking where annual tax including cess for that recipient ≤₹5 lakh. | primary · high |
| <a id="c340"></a>[01-340][S149] | 2025-10-01 | CBIC 253/10/2025 | Circular 212 procedure withdrawn. Its prescribed evidence route ceases to be required. | primary · high |
| <a id="c341"></a>[01-341][S150] | 2025-09-12 | CBIC 251/08/2025 via Council | Commercial credit note without reducing underlying taxable value or tax does not itself require recipient discount ITC reversal. | primary · high |

### Related parties, transfers and head-office services

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c048"></a>[01-048][S002] | — | CGST Sch I para 2 | Business supplies between distinct persons or related persons count even without consideration. Apply to stock sent to a differently registered branch. Employer gifts to employees have a ₹50,000 FY exception. | primary · medium |
| <a id="c049"></a>[01-049][S006] | — | CGST rr28(1),30–31 | Outside agency use open market value, then like kind and quality, then cost at 110% and residual reasonable means. Services may elect residual without r30. | primary · medium |
| <a id="c050"></a>[01-050][S006] | — | CGST r28(1) provisos | For resale as such the supplier may choose 90% of recipient’s like-goods price to an unrelated buyer. Full ITC eligibility makes invoice value deemed open market value. | primary · medium |
| <a id="c051"></a>[01-051][S019] | 2023-07-17 | CBIC 199/11/2023 | For internally generated HO services with full branch ITC an omitted invoice may imply nil open market value. Salary need not be included even without full ITC. | primary · high |
| <a id="c052"></a>[01-052][S019] | 2023-07-17 | CBIC 199/11/2023 Q1 | The circular then allowed a choice on third-party service credits. Check later §20 before using this treatment. | primary · high |
| <a id="c053"></a>[01-053][S017] | 2023-10-26 | CT 52/2023 and 12/2024 r28(2) | Covered corporate guarantee to bank or financial institution for related recipient in India uses higher of 1% per annum of guarantee or actual consideration, subject to full-ITC invoice-value proviso. | secondary · medium |
| <a id="c054"></a>[01-054][S020] | 2023-10-26 | CT 12/2024 | The 2024 amendment expressly backdates the India and annualisation wording of r28(2) to 26 October 2023. | primary · high |

### Reverse charge by supplier, recipient and type of supply

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c055"></a>[01-055][S021] | — | CTR 13/2017 through April 2019 | Historical services list includes qualifying GTA, advocate legal services, sponsorship to bodies corporate or partnerships and director services to the company or body corporate. Supplier and recipient columns both matter. | primary · medium |
| <a id="c337"></a>[01-337][S021] | — | CTR 13/2017 through April 2019 | Historical list also includes arbitral tribunal to business, insurance agent to insurer, recovery agent to bank, FI or NBFC and specified non-corporate security personnel services to registered recipients subject to exceptions. | primary · medium |
| <a id="c384"></a>[01-384][S160] | 2022-07-18 | CTR 05/2022 entry 1 | GTA RCM exception requires registered GTA opting for forward tax, charging it on invoice and making Annexure III declaration. | primary · high |
| <a id="c336"></a>[01-336][S147] | 2023-08-01 | CBIC 201/13/2023 | Personal-capacity director services such as private property rent fall outside director RCM. Evaluate other entries independently. | primary · high |
| <a id="c382"></a>[01-382][S160] | 2022-07-18 | CTR 05/2022 5AA | Residential dwelling rental to a registered person enters reverse charge. | primary · high |
| <a id="c383"></a>[01-383][S161] | 2023-01-01 | CTR 15/2022 | Exempt registered proprietor renting dwelling personally for own residence on own account outside the business. | primary · high |
| <a id="c073"></a>[01-073][S024] | 2024-10-10 | CTR 09/2024 entry 5AB | As introduced, renting property other than residential dwelling by unregistered supplier to registered recipient enters RCM. Check later exclusions. | primary · high |
| <a id="c269"></a>[01-269][S120] | 2025-01-16 | CTR 07/2025 via Council | Composition recipients excluded from entry 5AB. Body corporate sponsorship providers shifted to forward charge. Earlier composition rent period 10 October 2024 to 15 January 2025 regularised as-is. | primary · high |
| <a id="c381"></a>[01-381][S159] | 2024-10-10 | CTR 06/2024 | Metal scrap chapters 72–81 supplied by unregistered person to registered person enters RCM. | primary · high |
| <a id="c282"></a>[01-282][S131] | 2026-11-01 | CTR 04/2026 | RCM entries for supply by unregistered to registered include used cooking oil 1518, plastic waste and scrap 3915, tyre waste and scrap 4004 and electrical/electronic scrap 8549. | primary · high |
| <a id="c056"></a>[01-056][S002] | — | CGST §12(3) | Goods RCM takes earliest of receipt, payment (books or bank debit, earlier) or day following 30 days from supplier document. If indeterminate use recipient books entry. | primary · medium |
| <a id="c057"></a>[01-057][S002] | — | CGST §13(3) | Services RCM compares payment with day after 60 days for supplier invoices or recipient invoice issue where self-issued. Use books fallback. For foreign associated enterprises take earlier recipient books entry or payment. | primary · medium |
| <a id="c058"></a>[01-058][S002] | — | CGST §31(3)(f),(g) | For §9(3)/(4) liability on receipt from an unregistered supplier issue recipient invoice. Issue payment voucher when paying the supplier under RCM. | primary · medium |
| <a id="c059"></a>[01-059][S022] | 2024-11-01 | CT 20/2024 | Rule 47A puts the §31(3)(f) self-invoice within 30 days of receipt of goods or services or both. | primary · high |
| <a id="c338"></a>[01-338][S148] | 2024-06-26 | CBIC 211/5/2024 | For unregistered RCM use recipient invoice FY for §16(4). Tax payment and §§16–17 remain necessary. Delay can attract interest and §122 penalty. | primary · high |
| <a id="c327"></a>[01-327][S093] | — | Government e-invoice FAQ | Covered supplier issuing §9(3) RCM invoice reports it. The older exclusion for incoming self-invoices and imported services needs a 2027 override. | primary · medium |

### Issue, numbering, adjustments and movement documents

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c060"></a>[01-060][S002] | — | CGST §31(1),(7) | Issue goods invoice by removal for movement or delivery or making available otherwise. Approval sales before supply use earlier of supply or six months from removal. | primary · medium |
| <a id="c061"></a>[01-061][S006] | — | CGST r47 | Service invoice normally within 30 days of supply. Insurers, banks and financial institutions including NBFCs have 45 days. Specified distinct-person cases including telecom may use book entry or quarter-end timing. | primary · medium |
| <a id="c324"></a>[01-324][S023] | — | CGST §31(4)–(6) | Continuous goods invoice by each statement or payment. Continuous services by ascertainable due date, otherwise by receipt or applicable event completion. On early termination invoice to extent supplied at cessation. | primary · medium |
| <a id="c062"></a>[01-062][S006] | — | CGST r46(a)–(d) | Record supplier name, address, GSTIN, issue date, registered recipient name, address and GSTIN or UIN. Use consecutive, FY-unique numbers up to 16 characters across one or multiple series with letters, numbers, hyphen and slash. | primary · medium |
| <a id="c063"></a>[01-063][S017] | — | CGST r46(e),(f) | Unregistered taxable supply ≥₹50,000 requires customer and delivery details including State and code. Below that capture on request. Special online services require recipient State independent of value. | secondary · medium |
| <a id="c064"></a>[01-064][S006] | — | CGST r46(g)–(q) | Capture HSN or service code, description, goods quantity and unit/UQC, total and discounted taxable amount, tax rates and amounts by component including cess, interstate POS and State, differing delivery address, RCM flag and signature subject to exceptions. | primary · medium |
| <a id="c065"></a>[01-065][S002] | — | CGST §31(3)(b)–(e) | Bill of supply for exempt or composition sales. The statute allows prescribed low-value exceptions below ₹200. Record advance receipt voucher and possible refund voucher if supply and invoice never follow. | primary · medium |
| <a id="c066"></a>[01-066][S006] | — | CGST rr49–50 | Bill of supply records parties, serial, date, classification, description, net value and signature. Receipt voucher tracks advance, rate, tax, POS and reverse charge. Use 18% when rate unknown and interstate when nature unknown. | primary · medium |
| <a id="c067"></a>[01-067][S006] | — | CGST rr51–52 | Refund voucher references receipt number and date, description, amount and tax. Payment voucher identifies supplier, recipient, serial, date, supply, payment, rate, tax, interstate POS and signature. | primary · medium |
| <a id="c068"></a>[01-068][S006] | — | CGST r55 | Serialised delivery challan ≤16 characters can cover job work, non-supply movements and unknown-quantity liquid gas. Include parties and identifiers, date, HSN, quantity, value, applicable tax, interstate POS and signature. | primary · medium |
| <a id="c069"></a>[01-069][S002] | 2019-02-01 | CT 02/2019 §34 | One or more original invoices can support one or more credit notes for excess value or tax, returns or deficiency. Debit notes address undercharges and are reported in issue month. | primary · high |
| <a id="c070"></a>[01-070][S002] | 2022-10-01 | CT 18/2022 §34(2) | Declare credit notes in issue month by earlier of 30 November following supply FY and filing relevant annual return. This is the tax adjustment cutoff. | primary · high |
| <a id="c071"></a>[01-071][S023] | 2025-10-01 | CT 16/2025 §34(2) | Supplier reduction is barred where registered recipient has not reversed attributable ITC actually availed, or in other cases the incidence has been passed on. | primary · high |
| <a id="c072"></a>[01-072][S006] | — | CGST r53(1A) | Maintain note type, FY-unique serial, date, party identity, corresponding invoice or bill references, affected value, tax rate and adjustment, with signature controls. | primary · medium |
| <a id="c325"></a>[01-325][S143] | 2020-09-30 | CT 72/2020 | Rule 46(r) requires QR embedding IRN for e-invoices. Electronic QR may be produced for verification in lieu of physical invoice. | primary · high |
| <a id="c397"></a>[01-397][S006] | — | CGST r48(5),(6) | A nonconforming invoice where r48(4) applies is not treated as an invoice. Subrules (1) and (2) do not apply to a compliant electronic invoice. | primary · medium |

### E-invoicing applicability and turnover transitions

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c074"></a>[01-074][S025] | 2020-10-01 | CT 13/2020 | Rule 48(4) mandate starts on 1 October for registered suppliers above the turnover test supplying registered buyers. Operative comparator is exceeds. Excludes r54(2),(3),(4),(4A). Read together with CT 61 and 70. | primary · high |
| <a id="c075"></a>[01-075][S026] | 2020-10-01 | CT 61/2020 read with 13/2020 | Opening threshold substituted to >₹500 crore. SEZ units explicitly excluded as suppliers. | primary · high |
| <a id="c076"></a>[01-076][S027] | 2020-10-01 | CT 70/2020 read with 13/2020 | Use any preceding FY from 2017–18 onwards. Add exports. | primary · high |
| <a id="c077"></a>[01-077][S006] | — | CGST r54(2)–(4A) | Relevant supplier classes cover insurers, banking or financial institutions including NBFCs, goods transport agency services, passenger transportation and multiplex film admission. | primary · medium |
| <a id="c078"></a>[01-078][S028] | 2020-10-01 | CT 73/2020 | Exceptional 1–31 October 2020 procedure gave 30 days from invoice to obtain IRN for qualifying nonconforming invoices or lose invoice status. | primary · high |
| <a id="c079"></a>[01-079][S029] | 2021-01-01 | CT 88/2020 | E-invoice boundary lowered from >₹500 crore to >₹100 crore. | primary · high |
| <a id="c080"></a>[01-080][S030] | 2021-04-01 | CT 05/2021 | Boundary lowered from >₹100 crore to >₹50 crore. | primary · high |
| <a id="c081"></a>[01-081][S031] | 2021-06-01 | CT 23/2021 | Government departments and local authorities added to exclusions. | primary · high |
| <a id="c082"></a>[01-082][S032] | 2022-04-01 | CT 01/2022 | Boundary lowered from >₹50 crore to >₹20 crore. | primary · high |
| <a id="c083"></a>[01-083][S033] | 2022-10-01 | CT 17/2022 | Boundary lowered from >₹20 crore to >₹10 crore. | primary · high |
| <a id="c084"></a>[01-084][S034] | 2023-08-01 | CT 10/2023 | Boundary lowered from >₹10 crore to >₹5 crore by replacing only the amount in CT 13/2020 as amended. | primary · high |
| <a id="c085"></a>[01-085][S035] | 2023-08-01 | GSTN overview B | The guidance says both exceeds and ₹5 crore and above. These differ at exactly ₹5 crore. | primary · low |
| <a id="c326"></a>[01-326][S035] | — | GSTN overview D | Scope includes invoices and credit and debit notes for B2B, SEZ with or without payment, exports with or without payment and deemed exports. | primary · medium |
| <a id="c330"></a>[01-330][S144] | 2023-11-01 | Gujarat State Tax September advisory | Earlier IRP 30-day restriction described for AATO greater than ₹100 crore. Later GSTN text differs at the boundary. | primary · high |
| <a id="c103"></a>[01-103][S048] | 2025-04-01 | IRIS 31 Mar release | AATO ≥₹10 crore must report invoices, credit and debit notes within 30 days of invoice date. Later IRN generation blocked. | official-vendor · medium |
| <a id="c331"></a>[01-331][S145] | 2025-04-01 | GSTN 5 November 2024 | Earlier ₹100 crore described inclusively. New ≥₹10 crore window includes invoices, CN and DN. April 1 document last reportable April 30. | primary · high |

### B2C dynamic payment QR and IRP verification QR

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c086"></a>[01-086][S036] | 2020-12-01 | CT 14/2020 with 71/2020 | B2C dynamic QR applies above ₹500 crore, excluding referenced r54 classes and IGST §14 registrants. A displayed code with payment cross-reference can qualify. | primary · high |
| <a id="c087"></a>[01-087][S037] | 2020-12-01 | CT 71/2020 | Dynamic QR start moved to December and the turnover period became any prior FY from 2017–18. | primary · high |
| <a id="c088"></a>[01-088][S038] | 2020-12-01 | CT 89/2020 | Conditional §125 B2C QR penalty waiver initially covered December 2020 to March 2021 subject to subsequent compliance. | primary · high |
| <a id="c089"></a>[01-089][S039] | 2021-03-30 | CT 06/2021 | The waiver endpoint moved to 30 June and the compliance condition to 1 July 2021 in this amendment. | primary · high |
| <a id="c090"></a>[01-090][S040] | — | CBIC 146/02/2021 | Dynamic QR details include supplier GSTIN, UPI ID, payee account and IFSC, invoice number/date, total and tax breakup. Exports are outside this B2C requirement. | primary · medium |
| <a id="c329"></a>[01-329][S093] | — | Government e-invoice FAQ | QR includes party GSTINs, invoice number and generation date, value including taxable value and gross tax, line count, highest taxable line HSN, IRN and generation date. | primary · medium |

### INV-01 and provider field mapping through December 2026

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c091"></a>[01-091][S041] | — | CT 60/2020 INV-01 | Schema 1.1 uses 1..1 mandatory singleton and 1..n mandatory repeated structures. IRP generates IRN even though the completed invoice requires it. | primary · medium |
| <a id="c092"></a>[01-092][S041] | — | INV-01 §§1,4 | Require version, supply type, document type INV/CRN/DBN, number ≤16 and DD/MM/YYYY date. Supplier legal name, GSTIN, address 1, place, State code and six-digit PIN appear as mandatory. | primary · medium |
| <a id="c093"></a>[01-093][S041] | — | INV-01 §5 | Recipient legal name, GSTIN (URP where applicable), POS State code, address 1, place and State code are mandatory. Printed form marks recipient PIN optional with export note. | primary · medium |
| <a id="c094"></a>[01-094][S041] | — | INV-01 A1.2–3 | Require line array, serial, service indicator, HSN/SAC, unit price, gross, taxable amount, GST rate and item total. Document totals require taxable value and INR invoice total. Conditional sections add mandatory children. | primary · medium |
| <a id="c332"></a>[01-332][S146] | — | IRIS mandatory JSON header | Starred fields include usergstin, SupTyp, Typ, No, Dt. RegRev, EcmGstin and IgstOnIntra are unstarred. | official-vendor · medium |
| <a id="c333"></a>[01-333][S146] | — | IRIS mandatory JSON parties | SellerDtls and BuyerDtls each mark Gstin, LglNm, Addr1, Loc, Pin, Stcd mandatory, plus buyer Pos. | official-vendor · medium |
| <a id="c334"></a>[01-334][S146] | — | IRIS mandatory JSON values | Starred item fields include SlNo, IsServc, HsnCd, UnitPrice, TotAmt, AssAmt, GstRt, TotItemVal. Totals include AssVal and TotInvVal. | official-vendor · medium |
| <a id="c335"></a>[01-335][S146] | — | IRIS JSON additional groups | Export fields include ShipBNo, ShipBDt, Port, RefClm, ForCur, CntCode and ExpDuty. Movement fields include TransId, TransName, TransMode, Distance, TransDocNo, TransDocDt, VehNo and VehType. | official-vendor · medium |
| <a id="c104"></a>[01-104][S048] | 2025-09-21 | IRIS production | 40% entered the IRP master ahead of the goods rate commencement. | official-vendor · medium |
| <a id="c107"></a>[01-107][S048] | 2026-12-22 | IRIS release | RCMDOM and RCMIMP support recipient self-invoices. Supplier GSTIN URP, buyer equals login, reverse charge Y. Domestic excludes supplier States 96 and 97. | official-vendor · medium |
| <a id="c108"></a>[01-108][S048] | 2026-12-22 | IRIS release | RCMIMP requires supplier State 96 or 97, service Y, IGST only, buyer State POS and non-IN origin country. Domestic origin blank or IN. | official-vendor · medium |
| <a id="c396"></a>[01-396][S048] | 2026-12-22 | IRIS IRP release | RCM types exclude IGST-on-intra. Error codes 2315, 2317–2324, 2326 and 2327. Coverage includes API, web, Excel v0.15 and JSON upload. | official-vendor · medium |

### IRPs, sandbox, credentials, generation, recovery and cancellation

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c095"></a>[01-095][S042] | — | GSTN API comparison 29 Nov 2023 | Six IRPs listed are NIC1, NIC2, Cygnet, Clear, EY and IRIS. Guide includes sandbox and production onboarding links. | primary · medium |
| <a id="c096"></a>[01-096][S043] | — | GSTN provider matrix | einvoice1 and einvoice2 are NIC, 3 Cygnet, 4 Clear, 5 EY and 6 IRIS under gst.gov.in. Standard reporting and IRN generation free. Value-added services may cost extra. Direct, GSP and ERP options listed. | primary · medium |
| <a id="c097"></a>[01-097][S042] | — | GSTN API comparison | Published eligibility matrix uses ₹100 crore or more for direct API on NIC and Cygnet. Clear lists all eligible taxpayers. Treat as dated provider guidance. | primary · medium |
| <a id="c098"></a>[01-098][S044] | — | IRIS Authentication | Use taxpayer IRP credentials plus API client ID and secret. Auth token lifetime six hours. | official-vendor · medium |
| <a id="c099"></a>[01-099][S045] | — | IRIS Generate IRN | Validate schema and active supplier on document date. IRPs check duplicates across providers. Include movement details to request EWB alongside IRN. | official-vendor · medium |
| <a id="c100"></a>[01-100][S035] | — | GSTN overview | IRP returns signed invoice with unique IRN and QR for issuance. | primary · medium |
| <a id="c101"></a>[01-101][S046] | — | IRIS Get by IRN | IRIS documents retrieval within three days of IRN generation and earlier data for VAS users. | official-vendor · medium |
| <a id="c102"></a>[01-102][S047] | — | IRIS Cancel IRN | IRIS requires no active EWB. Its example interprets one day as through the end of the next day. | official-vendor · low |
| <a id="c395"></a>[01-395][S042] | — | GSTN API comparison 29 November 2023 | IRIS entry describes direct integration for e-invoice enabled B2B and SEZ taxpayers. Guide lists NIC sandbox https://einvapisandbox.nic.in/ and Clear sandbox https://irpsandbox.clear.in/app/onboarding. | primary · medium |
| <a id="c139"></a>[01-139][S060] | 2024-07-18 | NIC interoperable API features | Reuse token across NIC pairs. Get IRN, Cancel IRN and Eway bill by IRN use destination header irp = NIC1 or NIC2 for the other portal. Omission selects local data. Invalid code 3098. | primary · high |
| <a id="c206"></a>[01-206][S093] | — | Government e-invoice FAQ | FAQ gives 24 hours from IRN generation to cancel on IRP. | primary · medium |
| <a id="c328"></a>[01-328][S093] | — | Government e-invoice FAQ | Active or verified EWB prevents cancellation. No partial IRN cancellation, amendment on IRP or reuse of cancelled invoice number. | primary · medium |

### E-way bills, movement exceptions and validity

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c109"></a>[01-109][S050] | 2018-04-01 | CT 15/2018 | Activates selected EWB provisions of CT 12/2018 rule 2, expressly excepting clause (7) of (ii). | primary · high |
| <a id="c110"></a>[01-110][S006] | — | CGST r138(1) | Registered person causing goods movement above ₹50,000 provides EWB-01 Part A before commencement for supply, other purposes including transfers, or inward from unregistered. Authorised transporters can furnish. | primary · medium |
| <a id="c111"></a>[01-111][S006] | — | CGST r138 explanation 2 | Use §15 consignment value with GST and cess. Remove exempt goods value on combined exempt/taxable invoice. | primary · medium |
| <a id="c112"></a>[01-112][S006] | — | CGST r138 provisos | Across States or UTs the principal or registered job worker generates EWB for job work irrespective of value. A similar override covers specified exempt handicraft movers. | primary · medium |
| <a id="c113"></a>[01-113][S006] | — | CGST r138(2)–(5) | Capture transport or vehicle details in Part B and update for changes. Up to 50 km within State or UT from consignor to transporter can omit conveyance details. Final transporter-to-consignee leg has a corresponding update exception. | primary · medium |
| <a id="c114"></a>[01-114][S006] | — | CGST r138(9)–(14) | Check non-motorised exemption. Counterparty silence through 72 hours or delivery, whichever first, implies acceptance. Exceptional extensions can occur within eight hours of expiry. | primary · medium |
| <a id="c115"></a>[01-115][S051] | — | NIC FAQ | Generator can cancel within 24 hours of generation unless already verified in transit. | primary · medium |
| <a id="c116"></a>[01-116][S052] | 2021-01-01 | CT 94/2020 | Rule 138(10) replaces 100 km with 200 km for ordinary distance bands. | primary · high |
| <a id="c117"></a>[01-117][S006] | — | CGST r138(10) | Round partial distance up to a whole day per band. ODC and multimodal with a ship leg use 20 km bands. First day expires at midnight following the generation date. | primary · medium |
| <a id="c118"></a>[01-118][S051] | — | NIC FAQ | Example distance 310 km consumes two ordinary validity days. | primary · medium |
| <a id="c398"></a>[01-398][S051] | — | NIC EWB FAQ | Use individual EWBs for separate invoices even with identical consignor and consignee. No clubbing invoices to generate one EWB. | primary · medium |
| <a id="c207"></a>[01-207][S020] | 2025-02-11 | CT 12/2024 rr24,27 with CT 09/2025 | Rule 138 enrolment via ENR-03 for required or opting unregistered generators gives a unique enrolment number. | primary · high |
| <a id="c208"></a>[01-208][S079] | 2025-02-11 | CT 09/2025 commencement | Amendment rules 2, 24, 27 and 32 commence in February. | primary · high |
| <a id="c125"></a>[01-125][S055] | 2025-01-01 | NIC EWB updates | EWB generation restricted to base documents dated within 180 days. | primary · high |
| <a id="c126"></a>[01-126][S055] | 2025-01-01 | NIC EWB updates | Extensions capped at 360 days from original generation. | primary · high |

### EWB web and API enforcement by release

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c119"></a>[01-119][S053] | — | NIC v1.03 Generate | GENEWAYBILL wraps encrypted data. Map supplyType, subSupplyType, docType, docNo, docDate, fromGstin, toGstin, actual and billing State codes, transactionType, totalValue, tax amounts, totInvValue, transporterId, transMode, transDocNo, transDistance, vehicleNo and vehicleType. | primary · medium |
| <a id="c120"></a>[01-120][S054] | 2020-11-21 | NIC v1.03 release | Direct EWB generation blocked for e-invoice-eligible B2B/export INV records dated later than 1 October 2020 per release. | primary · high |
| <a id="c121"></a>[01-121][S054] | 2021-06-06 | NIC release | Supplier must be active. Recipient may be active or suspended. Nonfiling blocks apply separately. | primary · high |
| <a id="c122"></a>[01-122][S055] | 2023-08-20 | NIC MFA history | MFA mandatory for AATO over ₹100 crore per NIC retrospective advisory. | primary · high |
| <a id="c123"></a>[01-123][S054] | 2024-07-18 | NIC interoperability update | NIC announced cross-instance services and sandbox testing for pairs of EWB and invoice systems. | primary · high |
| <a id="c124"></a>[01-124][S055] | 2025-01-01 | NIC EWB updates | MFA requirement expands to AATO above ₹20 crore. | primary · high |
| <a id="c127"></a>[01-127][S055] | 2025-02-01 | NIC EWB updates | Next MFA cohort above ₹5 crore. | primary · high |
| <a id="c128"></a>[01-128][S055] | 2025-04-01 | NIC EWB updates | MFA extends to all remaining taxpayers and users. | primary · high |
| <a id="c129"></a>[01-129][S054] | 2025-12-02 | NIC release | Disallow TDS/TCS registrations as supplier in EWB generation. | primary · high |
| <a id="c130"></a>[01-130][S054] | 2025-12-02 | NIC release | For rail updates prefix RR with P for PMS, F for FOIS or L for leased wagons. | primary · high |
| <a id="c131"></a>[01-131][S054] | 2026-02-01 | NIC RSP advisory | Total invoice value validation relaxed where at least one line has a notified RSP HSN. | primary · high |
| <a id="c132"></a>[01-132][S056] | 2026-07-29 | GSTN hold advisory | August rollout of June proposals put on hold until further notice. No corresponding production changes requested. | primary · high |
| <a id="c133"></a>[01-133][S054] | 2026-07-30 | NIC release | Withdrawal covers voluntary closure and mandatory Ship-To GSTIN, including the May release entry. | primary · high |
| <a id="c134"></a>[01-134][S009] | 2026-11-01 | CT 05/2026 r138(2A) | Metro railway added alongside rail for goods transport. | primary · high |
| <a id="c135"></a>[01-135][S057] | 2026-11-20 | GSTN Metro status | Web production supports Metro with mandatory transport document number. API explicitly described as sandbox at this update. | primary · high |
| <a id="c136"></a>[01-136][S054] | 2026-11-21 | NIC sandbox update | 14-digit EWB and 11-digit consolidated numbers available in sandbox, alongside Metro support. | primary · high |

### EWB API operations and transport fields

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c411"></a>[01-411][S164] | — | NIC EWB API prerequisites | Published direct prerequisites include automated invoice generation, around 10,000 monthly EWB transactions per GSTIN, pre-production tests and allowlisting up to three Indian static IPs. | primary · medium |
| <a id="c412"></a>[01-412][S165] | — | NIC EWB API onboarding | Sandbox request, test report and production approval precede Registration → For API. Same-PAN businesses can share client credentials but need separate user logins. For GSP select the provider under Registration. | primary · medium |
| <a id="c413"></a>[01-413][S166] | — | NIC v1.03 authentication | POST /auth/ with client-id, client-secret and Gstin. Encrypted credential payload uses action ACCESSTOKEN. Renew after 360 minutes. | primary · medium |
| <a id="c414"></a>[01-414][S053] | — | NIC v1.03 generation | POST /ewayapi/ with client-id, client-secret, gstin, authtoken. Response status 1 success or 0 failure. Store ewayBillNo, ewayBillDate, validUpto and alert or errorCodes. | primary · medium |
| <a id="c415"></a>[01-415][S053] | — | NIC v1.03 Part A | For a Part A slip require transporterId and leave transDocNo, transMode and vehicleNo empty. Invoice limit 250 items. Transport document date must be on or after source document date. | primary · medium |
| <a id="c416"></a>[01-416][S053] | — | NIC v1.03 validation | For e-invoice-enabled supplier B2B and export tax invoices the validation includes 1 October 2020 itself. Generate EWB with IRN or by reference to IRN. Cancelled other GSTIN may qualify if active on document date. | primary · medium |
| <a id="c417"></a>[01-417][S053] | — | NIC v1.03 addresses | Bill-to GSTIN, name and toStateCode follow billing party. Address, PIN and actToStateCode follow ship-to. Similarly use fromStateCode for billing and actFromStateCode for dispatch. Pass URP for unregistered. | primary · medium |
| <a id="c418"></a>[01-418][S053] | — | NIC v1.03 distance | Zero requests stored PIN distance when available. General ±10% check, example 60 km through 66. Missing route prompts alert. Same PIN maximum 100 km under ordinary rule. | primary · medium |
| <a id="c419"></a>[01-419][S167] | — | NIC master codes | Mode 1 road, 2 rail, 3 air, 4 ship, 5 in transit, 6 Metro. Subtypes include 4 job work, 5 own use, 6 job-work returns, 7 sales return. Document INV, BIL, BOE, CHL or OTH. | primary · medium |
| <a id="c420"></a>[01-420][S168] | — | NIC v1.03 Part B | VEHEWB update includes ewbNo, vehicleNo, fromPlace, fromState, reasonCode, reasonRem, transDocNo, transDocDate, transMode and vehicleType. | primary · medium |
| <a id="c421"></a>[01-421][S169] | — | NIC v1.03 retrieval | GET /ewayapi/GetEwayBill with ewbNo and authenticated requester headers. | primary · medium |
| <a id="c422"></a>[01-422][S170] | — | NIC v1.03 cancellation | CANEWB includes ewbNo, cancelRsnCode and cancelRmrk. Persist cancelled number and date on success. | primary · medium |
| <a id="c423"></a>[01-423][S171] | — | NIC v1.03 extension | EXTENDVALIDITY from eight hours before to eight hours after expiry by current transporter, else generator if unassigned. Supply reason, present location and remainingDistance. | primary · medium |
| <a id="c424"></a>[01-424][S172] | — | NIC interoperability update | Body identifies August 2025 enhancements for first Part B entry, extension and transporter updates across EWB 1 and 2. Header date conflicts. | primary · medium |
| <a id="c425"></a>[01-425][S173] | 2026-11-21 | NIC developer homepage | Homepage states Metro and longer EWB numbers introduced, without environment qualification in that announcement. | primary · high |
| <a id="c426"></a>[01-426][S174] | 2025-08-05 | NIC portal index | Portal lists enhanced interoperability on 5 August 2025. | primary · high |
| <a id="c427"></a>[01-427][S172] | — | NIC interoperability update header | PDF header reads 5 August 2024 while its body references August 2025. | primary · low |

### Intra-State movements and local exceptions

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c137"></a>[01-137][S058] | 2018-06-06 | West Bengal 13/2018 CT/GST | Historical intra-State EWB threshold above ₹1 lakh where both ends in West Bengal and route never leaves State. | primary · high |
| <a id="c138"></a>[01-138][S059] | 2018-07-12 | West Bengal 14/2018 CT/GST | Exempts specified intra-State movements to job workers, between job workers and back to principal other than final delivery of finished goods. | primary · high |
| <a id="c285"></a>[01-285][S134] | 2026-06-01 | West Bengal TC 01/2026 on 02/2026 | Intra-State threshold now above ₹50,000. Specified dispatch, onward job-worker movement and return to principal remain exempt. | primary · high |

**UNVERIFIED state leads.** The following secondary table is a research queue. Exclude these figures from filing and dispatch decisions until the jurisdiction, notification, commodity, route and current amendments are verified.

### Secondary threshold reports awaiting primary confirmation

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c286"></a>[01-286][S135] | — | Taxmann 22 Dec 2026 | Secondary report gives ₹1 lakh intra-State thresholds for Delhi and Tamil Nadu. Primary instruments and exclusions unresolved. | secondary · low |
| <a id="c377"></a>[01-377][S158] | — | BUSY intra-State table | UNVERIFIED secondary leads for ₹1 lakh include Bihar, Delhi, Jharkhand subject to goods, MP with district caveat, Maharashtra, Punjab, Rajasthan with ₹2 lakh same-city lead and Tamil Nadu. | secondary · low |
| <a id="c378"></a>[01-378][S158] | — | BUSY intra-State table | UNVERIFIED ₹50,000 leads with special cases include Chhattisgarh 15 goods, Goa 22 categories, Gujarat job work and yarn, Kerala ₹10 lakh gold or precious stones. | secondary · low |
| <a id="c379"></a>[01-379][S158] | — | BUSY intra-State table | UNVERIFIED ₹50,000 leads include Andhra Pradesh, Arunachal Pradesh, Assam, Haryana, Himachal Pradesh, J&K, Karnataka, Manipur, Meghalaya, Mizoram, Nagaland, Odisha and Puducherry. | secondary · low |
| <a id="c380"></a>[01-380][S158] | — | BUSY intra-State table | UNVERIFIED ₹50,000 leads include Sikkim, Telangana, Tripura, UP, Uttarakhand, A&N, Chandigarh, DNH and DD, Ladakh and Lakshadweep. Table assigns West Bengal reduction to December 2023. | secondary · low |

### Outward, quarterly and payment calendar

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c140"></a>[01-140][S061] | — | GSTN GSTR-1 FAQ | Ordinary outward due day 11 monthly and 13 after quarter for quarterly filers. Apply specific extensions. | primary · medium |
| <a id="c141"></a>[01-141][S062] | 2021-01-01 | CT 82/2020 | Rule 59 IFF allows registered-recipient invoices for first two months up to ₹50 lakh per month, next month days 1–13. Exclude already furnished data from quarter GSTR-1. | primary · high |
| <a id="c142"></a>[01-142][S063] | 2021-01-01 | CT 85/2020 | Fixed deposit option for first two months uses 35% of prior quarterly cash tax or prior quarter’s final monthly cash tax for monthly history. Check full prior period and balance exceptions. | primary · high |
| <a id="c143"></a>[01-143][S006] | — | CGST r61 | QRMP PMT-06 for months one and two due by day 25 of following month. | primary · medium |
| <a id="c144"></a>[01-144][S064] | — | GSTN 3B FAQ | Standard GSTR-3B due 20th after month, 22nd or 24th after quarter according to State or UT. | primary · medium |
| <a id="c145"></a>[01-145][S065] | — | GSTN QRMP advisory | 22nd group includes Chhattisgarh, MP, Gujarat, Maharashtra, Karnataka, Goa, Kerala, Tamil Nadu, Telangana, AP, Dadra and Nagar Haveli and Daman and Diu, Puducherry, Andaman and Nicobar, Lakshadweep. | primary · medium |
| <a id="c146"></a>[01-146][S065] | — | GSTN QRMP advisory | 24th group includes Himachal Pradesh, Punjab, Uttarakhand, Haryana, Rajasthan, UP, Bihar, Sikkim, Arunachal Pradesh, Nagaland, Manipur, Mizoram, Tripura, Meghalaya, Assam, West Bengal, Jharkhand, Odisha, J&K, Ladakh, Chandigarh and Delhi. | primary · medium |
| <a id="c149"></a>[01-149][S020] | 2024-07-10 | CT 12/2024 | Rule 59 permits optional same-period GSTR-1A amendments or additions before 3B. | primary · high |
| <a id="c150"></a>[01-150][S061] | — | GSTN GSTR-1A FAQ | Open after later of GSTR-1 filing and due date. Once only, before same-period 3B. Feeds supplier 3B and recipient next-period 2B. | primary · medium |
| <a id="c151"></a>[01-151][S020] | 2024-08-01 | CT 12/2024 | Rule 59 B2C large interstate invoice threshold drops from above ₹2.5 lakh to above ₹1 lakh. Consolidate intra-State unregistered and interstate through ₹1 lakh by applicable dimensions. | primary · high |
| <a id="c343"></a>[01-343][S020] | 2024-07-10 | CT 12/2024 GSTR-1A | Recipient GSTIN cannot be amended through GSTR-1A. | primary · high |
| <a id="c266"></a>[01-266][S117] | 2025-01-10 | CT 01/2025 | December 2024 monthly GSTR-1 extended to 13 January and October–December quarterly to 15 January 2025. | primary · high |
| <a id="c267"></a>[01-267][S118] | 2025-01-10 | CT 02/2025 | December 2024 monthly 3B extended to 22 January 2025 and Q3 cohorts to 24 and 26 January. | primary · high |
| <a id="c257"></a>[01-257][S112] | 2026-04-20 | CT 01/2026 | March 2026 monthly GSTR-3B extension moved the deadline to 21 April. | primary · high |

### GSTR-3B mapping, liability locking and payment workflow

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c152"></a>[01-152][S064] | — | GSTN 3B mapping | 3.1 reports outward buckets plus inward RCM in (d), 3.2 carries interstate details. Table 4(A) separates goods imports (1), eligible RCM (3), ISD (4) and other (5). 5.1 includes interest. | primary · medium |
| <a id="c153"></a>[01-153][S067] | 2022-07-05 | CT 14/2022 | GSTR-3B introduces 3.1.1 for §9(5), with separate ECO and registered supplier reporting. 3.2 extends to 3.1.1(i). | primary · high |
| <a id="c154"></a>[01-154][S067] | 2022-07-05 | CT 14/2022 | 3B 4(B)(1) lists rr38,42,43 and §17(5). 4(D) becomes Other Details and includes reclaims. | primary · high |
| <a id="c155"></a>[01-155][S064] | — | GSTN 3B FAQ | General FAQ still describes editable prefill with red warnings for downward 3.1, 4B or 3.2 and upward 4A edits. | primary · low |
| <a id="c156"></a>[01-156][S068] | 2025-01-27 | GSTN postponement | GSTN deferred the proposed January liability lock. | primary · high |
| <a id="c157"></a>[01-157][S069] | 2025-07-01 | GSTN advisory 7 Jun 2025 | From July return filed in August the advisory specifies non-editable auto-populated outward liability from GSTR-1/1A/IFF and corrections via 1A. | primary · high |
| <a id="c197"></a>[01-197][S088] | — | GSTN 3B manual | 3.2 breaks out interstate unregistered, composition and UIN sales. 4 is ITC, 5 exempt/nil/non-GST inward, 5.1 prior interest and late fee, 6 payment. | primary · medium |
| <a id="c198"></a>[01-198][S067] | 2022-07-05 | CT 14/2022 Table 4D | 4(D)(1) discloses prior 4(B)(2) reclaims and 4(D)(2) identifies §16(4) and POS-restricted amounts. | primary · high |
| <a id="c388"></a>[01-388][S064] | — | GSTN 3B outward mapping | GSTR-1 Tables 4, 5, 6C, 7 and corresponding amendments, notes and advance adjustments map to 3.1(a). 6A and 6B go to (b), Table 8 nil/exempt to (c), non-GST to (e). | primary · medium |
| <a id="c389"></a>[01-389][S064] | — | GSTN 3B operator mapping | Table 15 and 15A map operator supplies into 3.1.1(i), 14(b) and 14A(b) supplier-side into 3.1.1(ii). | primary · medium |
| <a id="c403"></a>[01-403][S088] | — | GSTN GSTR-3B manual | 4(A)(2) covers imported services and (3) other RCM credit after declaration of liability. Prior reversals reclaimed in (5). | primary · medium |
| <a id="c262"></a>[01-262][S114] | 2025-11-01 | GST Council November bulletin | Interstate unregistered, composition and UIN reporting in 3B becomes non-editable from November, sourced from 1/1A/IFF. | primary · high |
| <a id="c254"></a>[01-254][S110] | 2026-01-01 | Council January portal bulletin | From January 3B Table 5.1 recognises minimum cash balance through offset. Delayed last 3B interest for cancelled taxpayers collected through GSTR-10. | primary · high |
| <a id="c255"></a>[01-255][S110] | 2026-01-01 | Council January portal bulletin | Table 6.1 suggests cross-use toward IGST after exhaustion of IGST ITC. | primary · high |
| <a id="c256"></a>[01-256][S111] | 2026-02-01 | Council March portal bulletin | Prior-period liability breakup uses document dates from 1/1A/IFF. From February after offset open tab and save or edit before EVC/DSC. Bulletin notes confirmation also appearing for current-only cases. | primary · high |

### GSTR-2A, GSTR-2B and Invoice Management System

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c147"></a>[01-147][S062] | 2021-01-01 | CT 82/2020 | Rule 60 framework separates 2A recipient data including Part C TDS/TCS and Part D imports from monthly 2B credit statement. | primary · high |
| <a id="c148"></a>[01-148][S066] | — | GSTN 2B FAQ | Read-only auto-draft normally generated on 14th of month after monthly or quarterly period. Retain versions where IMS recomputes it. | primary · medium |
| <a id="c196"></a>[01-196][S087] | — | GSTN inward manual | 2A is read-only. It draws B2B uploads from GSTR-1/1A/IFF/5, ISD submissions, filed 7 and 8 and ICEGATE imports. | primary · medium |
| <a id="c158"></a>[01-158][S070] | 2024-10-14 | GSTN IMS FAQ | IMS enables recipient actions on received records from 14 October. No Action is deemed acceptance at 2B generation. | primary · high |
| <a id="c159"></a>[01-159][S071] | — | GSTN IMS advisory | Accept, reject or pend eligible documents. Pending defers inclusion. Changes after 2B require recomputation before 3B. Filing ends that action window. | primary · medium |
| <a id="c160"></a>[01-160][S070] | 2024-10-14 | GSTN IMS initial FAQ | Initial pending exclusions include original credit notes and upward credit-note amendments. This is historical behaviour. | primary · high |
| <a id="c161"></a>[01-161][S072] | 2025-10-01 | GST Council October bulletin | IMS extends to goods import bills of entry including from SEZ for October period. | primary · high |
| <a id="c348"></a>[01-348][S070] | 2024-10-14 | GSTN IMS FAQ | Registered supplier RCM invoices bypass IMS and continue into 2B under this guidance. | primary · high |
| <a id="c259"></a>[01-259][S113] | 2025-10-01 | GSTN IMS advisory 23 Sep | Prospective for records filed after rollout. Pending for one month or one quarter according to filer, based on supplier communication. Includes credit notes, upward amendments and downward CN amendments if original rejected. | primary · high |
| <a id="c260"></a>[01-260][S113] | 2025-10-01 | GSTN IMS downward amendments | Downward invoice, debit note or ECO amendment qualifies for this pending option where original accepted and 3B filed. | primary · high |
| <a id="c261"></a>[01-261][S113] | 2025-10-01 | GSTN IMS ITC declaration | Declare actual credit reduction on specified records. Never-availed credit needs no reversal, partial availment limits reversal, earlier reversal can be reflected. | primary · high |
| <a id="c349"></a>[01-349][S152] | 2025-10-01 | GSTN IMS FAQ | Eligible pending window ends at 3B due date for applicable 2B plus one tax period. Thereafter pending disabled and inaction deemed accepted. | primary · high |
| <a id="c241"></a>[01-241][S023] | 2025-10-01 | Finance Act 2025 §127 | §38 wording changed from auto-generated statement. The provision distinguishes potentially available credit and unavailable amounts in whole or part. | primary · high |

### Mismatch resolution and the three-year filing bar

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c162"></a>[01-162][S073] | 2022-12-26 | CT 26/2022 | Rule 88C DRC-01B addresses prescribed outward liability differences. Pay differential plus interest via DRC-03 or explain within seven days. | primary · high |
| <a id="c163"></a>[01-163][S074] | 2023-08-04 | CT 38/2023 | Rule 88D DRC-01C flags prescribed excess 3B credit versus 2B. Pay with applicable interest or explain within seven days. | primary · high |
| <a id="c350"></a>[01-350][S073] | 2022-12-26 | CT 26/2022 r59 | Unresolved r88C difference blocks subsequent outward statement or IFF until payment or explanation. | primary · high |
| <a id="c351"></a>[01-351][S074] | 2023-08-04 | CT 38/2023 r59 | Unresolved r88D intimation similarly gates subsequent GSTR-1 or IFF pending payment or explanation. | primary · high |
| <a id="c165"></a>[01-165][S075] | 2023-10-01 | CT 28/2023 per GSTN | Three-year bar runs from due date under §§37,39,44,52 covering GSTR-1, 3B, 4, 5, 5A, 6, 7, 8 and 9. | primary · high |
| <a id="c166"></a>[01-166][S075] | 2025-07-01 | GSTN advisory 7 Jun 2025 | Initial advisory announced July 2025 tax-period portal enforcement. | primary · low |
| <a id="c167"></a>[01-167][S072] | 2025-12-01 | GST Council October bulletin | Later implementation statement specifies 1 December for November 2025 tax period, including GSTR-1/1A. | primary · high |
| <a id="c168"></a>[01-168][S023] | — | CGST §37(5) | Government may notify restricted or conditional exceptions to outward filing bar for a registrant or class. | primary · medium |
| <a id="c264"></a>[01-264][S115] | 2025-12-01 | GSTN implementation examples | First barred examples include October 2022 monthly 1/IFF and 3B, July–September quarterly 1 and 3B, FY 2021–22 GSTR-4 and FY 2020–21 GSTR-9/9C. | primary · high |

### Composition, annual reconciliation and non-resident returns

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c169"></a>[01-169][S006] | — | CGST r62 | Composition CMP-08 quarterly self-assessed payment statement due 18th next month. GSTR-4 is annual. | primary · medium |
| <a id="c170"></a>[01-170][S020] | 2024-07-10 | CT 12/2024 | Annual composition GSTR-4 due 30 June from FY 2024–25 onward. | primary · high |
| <a id="c171"></a>[01-171][S009] | 2026-11-01 | CT 05/2026 r62(5) | The separate r62(5) reference changes April to June. | primary · high |
| <a id="c172"></a>[01-172][S076] | 2021-08-01 | CT 30/2021 | Covered filers owe annual GSTR-9 by 31 December after FY. Add self-certified GSTR-9C only above ₹5 crore annual aggregate turnover. Exclusions include ISD, §51 and §52 payers, casual and non-resident persons. | primary · high |
| <a id="c173"></a>[01-173][S077] | 2025-09-17 | CT 15/2025 | From FY 2024–25 annual return exemption applies for a year with aggregate turnover through ₹2 crore. | primary · high |
| <a id="c265"></a>[01-265][S116] | 2024-07-10 | CT 14/2024 | Annual return exemption through ₹2 crore for FY 2023–24 specifically. | primary · high |
| <a id="c344"></a>[01-344][S020] | 2024-07-10 | CT 12/2024 GSTR-9 | §9(5) ECO at 4G1, supplier at 5C1. Turnover computation uses 4N + 5M − 4G − 4G1. | primary · high |
| <a id="c358"></a>[01-358][S009] | 2026-11-01 | CT 05/2026 GSTR-9 and 9C | Instructions extend year references to FY 2025–26 onwards including 9C turnover reconciliation 5B–5F, 5H–5N and table 14. | primary · high |
| <a id="c359"></a>[01-359][S009] | 2026-11-01 | CT 05/2026 GSTR-4 | Table 5 splits goods, services outside operator liability 1(a), operator-liable services 1(b) and RCM including imports. Include 1(b) in turnover but exclude it from composition liability. | primary · high |
| <a id="c399"></a>[01-399][S002] | — | CGST §39(5) | Registered non-resident files by earlier of 13 days after calendar month and seven days after registration period ends. | primary · medium |
| <a id="c400"></a>[01-400][S009] | 2026-11-01 | CT 05/2026 GSTR-5 | GSTR-5 instructions change day 20 to day 13. | primary · high |

### Mandatory ISD and distribution across registrations

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c174"></a>[01-174][S078] | 2025-04-01 | CT 16/2024 | Finance Act 2024 §§11 and 12 commence on 1 April 2025. | primary · high |
| <a id="c175"></a>[01-175][S023] | 2025-04-01 | CGST §20 and CT 16/2024 | Office receiving input-service invoices for or on behalf of distinct persons must register as ISD and distribute. Includes specified CGST and IGST reverse-charge services with tax paid by same-State distinct person. | primary · high |
| <a id="c176"></a>[01-176][S020] | 2025-04-01 | CT 12/2024 amendment 8 with 09/2025 | Distribute available credit within month via GSTR-6. Cap at available amount. Direct single-beneficiary credit to it. Allocate shared pool C as C × recipient relevant turnover / relevant turnover of attributable recipients, including exempt and unregistered. | primary · high |
| <a id="c177"></a>[01-177][S079] | 2025-04-01 | CT 09/2025 | The commencement table activates amendment rule 8 on 1 April 2025. | primary · high |
| <a id="c178"></a>[01-178][S002] | — | CGST §39(4) | Monthly ISD return due within 13 days after month-end. | primary · medium |
| <a id="c179"></a>[01-179][S009] | 2026-11-01 | CT 05/2026 rr36,39,54 | ISD documentation now refers to input services attributable to one or more distinct persons. Rule 39(1A) drops common and r39(1)(i) inserts “or central tax” after “input tax credit of integrated tax”. | primary · high |
| <a id="c180"></a>[01-180][S009] | 2026-11-01 | CT 05/2026 r60 | Rule 60(2) adds communication to ISD in GSTR-6A. | primary · high |
| <a id="c200"></a>[01-200][S020] | 2025-04-01 | CT 12/2024 r39 with CT 09/2025 | Use preceding FY turnover, else last quarter before distribution month with data for all if any lacked turnover. Separate eligible and ineligible. Local central and State heads remain separate and out-of-State share converts to IGST. | primary · high |
| <a id="c347"></a>[01-347][S020] | 2025-04-01 | CT 12/2024 r39(1A) with CT 09/2025 | Same PAN and State code registrant can issue r54(1A) invoice or credit or debit note to transfer applicable RCM input service credit to ISD. | primary · high |
| <a id="c360"></a>[01-360][S009] | 2026-11-01 | CT 05/2026 GSTR-6 | Omit Tables 7 and 11 and revise Table 8 reference and instructions. | primary · high |

### GST TDS and GSTR-7

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c181"></a>[01-181][S080] | 2018-10-01 | CT 50/2018 | §51 TDS commences for specified public bodies, including qualifying authorities with 51% or more participation, specified societies and PSUs. | primary · high |
| <a id="c182"></a>[01-182][S002] | — | CGST §51 | Central deduction 1% on payment or credit where contract taxable supply exceeds ₹2.5 lakh. Exclude invoice GST and cess. No deduction where supplier and POS are in the same State or UT different from recipient registration. Remit within ten days after month-end. | primary · medium |
| <a id="c183"></a>[01-183][S081] | 2024-10-10 | CT 25/2024 | Specified registered recipients of registered suppliers’ chapter 72–81 metal scrap enter §51. | primary · high |
| <a id="c184"></a>[01-184][S082] | 2026-11-01 | CT 07/2026 | Registered-to-registered §51 list covers used cooking oil 1518, plastics scrap 3915, tyre waste 4004, metal scrap chapters 72–81 and electrical/electronics waste 8549. | primary · high |
| <a id="c185"></a>[01-185][S083] | 2026-11-01 | CT 06/2026 | CT 05/2017 exemption unavailable to suppliers of the specified oil, plastics, tyre, metal and electronic waste categories. | primary · high |
| <a id="c186"></a>[01-186][S002] | 2024-11-01 | CGST §39(3), Finance No. 2 Act 2024 §124 | Monthly deductor return required even in zero deduction months. | primary · high |
| <a id="c187"></a>[01-187][S002] | — | CGST §51(5) | Deductee claims cash ledger credit for deducted tax reflected in deductor return. | primary · medium |
| <a id="c268"></a>[01-268][S119] | 2018-10-01 | GST TDS SOP with CT 50/2018 | Interstate TDS 2% IGST, intra-State 1% CGST plus 1% SGST. | primary · high |
| <a id="c199"></a>[01-199][S022] | 2024-11-01 | CT 20/2024 r66 | Explicit next-month tenth-day deadline inserted into rule 66 for GSTR-7. | primary · high |
| <a id="c346"></a>[01-346][S020] | 2025-04-01 | CT 12/2024 amendment 37 with CT 09/2025 | GSTR-7 Table 3 adds document number, date and value alongside deductee GSTIN, payment and deduction by tax head. | primary · high |
| <a id="c345"></a>[01-345][S151] | 2025-09-01 | GSTN GSTR-7 advisory | GSTR-7 invoice-level portal reporting required from September period. | primary · high |

### Operators, TCS, GSTR-8 and platform liability

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c188"></a>[01-188][S017] | 2018-10-01 | CT 51/2018 commencement note | Section 52 TCS commences. | secondary · medium |
| <a id="c189"></a>[01-189][S084] | 2018-10-01 | CT 52/2018 with 51/2018 | Original central collection 0.5% on net intra-State taxable supplies through a non-agent operator collecting consideration. | primary · high |
| <a id="c190"></a>[01-190][S085] | 2024-07-10 | CT 15/2024 | Central TCS component reduced from 0.5% to 0.25%. | primary · high |
| <a id="c191"></a>[01-191][S002] | — | CGST §52 | Exclude §9(5) services in computing net value and deduct returns. Operator pays and furnishes monthly statement within ten days after month-end. | primary · medium |
| <a id="c192"></a>[01-192][S062] | — | CGST r60(5) | Section 52 statement is GSTR-8 and collection flows into Part C of supplier 2A. | primary · medium |
| <a id="c387"></a>[01-387][S162] | — | GST Council minutes, item before 3(xii) | Agreed TCS rate recommendation totals 0.5%, split 0.25% central and local, or 0.5% integrated. This record alone does not establish commencement. | primary · medium |
| <a id="c202"></a>[01-202][S090] | 2022-01-01 | CBIC 167/23/2021 | For restaurant services covered by §9(5) ECO pays GST in cash and issues invoice. No §52 TCS or GSTR-8 for those lines. Other supplies retain their own treatment. | primary · high |

### Job-work accounting and ITC-04

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c193"></a>[01-193][S086] | 2021-10-01 | CT 35/2021 | ITC-04 period becomes six months starting April and October if prior FY turnover exceeds ₹5 crore, annual otherwise. | primary · high |
| <a id="c194"></a>[01-194][S006] | — | CGST r45(3) | ITC-04 due by 25th of month after specified period, subject to extensions. | primary · medium |
| <a id="c195"></a>[01-195][S002] | — | CGST §143 | Job work permits chains. Return or qualifying supply normally within one year for inputs, three for capital goods, except moulds, dies, jigs, fixtures and tools. Check extension and deemed supply on non-return. | primary · medium |

### ITC entitlement, deadlines and blocked expenditure

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c209"></a>[01-209][S023] | — | CGST §16(1),(2) | Require registered business use, prescribed tax document, supply receipt including qualifying directed delivery or service, actual tax payment to Government under §41 and §39 filing. Lots wait for final receipt. | primary · medium |
| <a id="c210"></a>[01-210][S023] | 2022-01-01 | Finance Act 2021 §109 | §16(2)(aa) adds supplier reporting and communication under §37. | primary · high |
| <a id="c211"></a>[01-211][S023] | 2022-10-01 | Finance Act 2022 §100 | §16(2)(ba) requires no restriction on credit communicated under §38. | primary · high |
| <a id="c212"></a>[01-212][S023] | — | CGST §16(3)–(4) | Disallow credit where depreciation claimed on tax component of capital goods or plant and machinery. Ordinary deadline earlier of 30 November after invoice or debit note FY and furnishing relevant annual return. | primary · medium |
| <a id="c213"></a>[01-213][S023] | — | CGST §16(5)–(6) | FY 2017–18 through 2020–21 relief covers §39 returns filed through 30 November 2021. Revocation relief where unexpired at cancellation compares normal cutoff with qualifying cancellation-period returns filed within 30 days of revocation, taking later. | primary · medium |
| <a id="c214"></a>[01-214][S023] | 2019-02-01 | CGST §17(5)(a)–(ab), Amendment Act 2018 §9 | Block passenger vehicles with ≤13 approved seats including driver unless taxable resale, passenger transport or driver training. Test vessels, aircraft and associated insurance, repair and maintenance separately with use and supplier exceptions. | primary · high |
| <a id="c215"></a>[01-215][S023] | — | CGST §17(5)(b) | Restrictions cover food, catering, beauty, health, cosmetic care, specified vehicle leasing, life and health insurance, club/fitness membership and vacation travel. Test same-category or taxable composite/mixed supply exception for (i) and statutory employer obligation. | primary · medium |
| <a id="c216"></a>[01-216][S023] | 2017-07-01 | Finance Act 2025 §124 retrospective | Own-account immovable construction exception uses plant and machinery. Works contract construction generally blocked except further works contract supply or qualifying plant and machinery. Include qualifying capitalised renovations. | primary · high |
| <a id="c217"></a>[01-217][S023] | — | CGST §17(5)(e)–(i) | Also screen composition tax, non-resident purchases except imported goods, personal consumption, lost, stolen, destroyed or written-off goods, gifts, free samples and §74 tax for periods through FY 2023–24. | primary · medium |
| <a id="c218"></a>[01-218][S023] | 2023-10-01 | Finance Act 2023 §139 | Block acquisitions used or intended for Companies Act §135 CSR obligations. | primary · high |

### Invoice matching and temporary reversals

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c219"></a>[01-219][S094] | 2019-10-09 | CT 49/2019 | Rule 36(4) capped additional unmatched invoice/debit-note ITC at 20% of eligible uploaded credit. | primary · high |
| <a id="c220"></a>[01-220][S095] | 2020-01-01 | CT 75/2019 | Unmatched cap reduced from 20% to 10%. | primary · high |
| <a id="c221"></a>[01-221][S096] | 2020-02-01 | CT 30/2020 period relief | Apply r36(4) cumulatively February–August 2020, true up in September 3B. | primary · high |
| <a id="c222"></a>[01-222][S052] | 2021-01-01 | CT 94/2020 r36 | Reduce 10% to 5% and account for IFF. | primary · high |
| <a id="c223"></a>[01-223][S097] | 2021-04-01 | CT 27/2021 affected periods | Cumulative April–June 2021 test and adjustment in June monthly or quarterly 3B. | primary · high |
| <a id="c224"></a>[01-224][S098] | 2022-01-01 | CT 40/2021 | Covered §37 invoices and debit notes require supplier GSTR-1/IFF and 2B communication under r36(4), replacing provisional percentage. | primary · high |
| <a id="c225"></a>[01-225][S099] | 2022-10-01 | CT 19/2022 | Rule 37 unpaid value plus tax after 180 days from invoice, excluding RCM, triggers adjustment with applicable interest in immediately following 3B period. Re-avail on payment. | primary · high |
| <a id="c226"></a>[01-226][S073] | 2022-10-01 | CT 26/2022 retrospective r37 | Explicit whole or partial nonpayment, payment or reversal proportionate to amount unpaid. | primary · high |
| <a id="c227"></a>[01-227][S073] | 2022-12-26 | CT 26/2022 r37A | When supplier reported via GSTR-1/IFF but corresponding 3B remains unfiled through 30 September after ITC-availment FY, reverse by 30 November. Late reversal attracts interest. Re-avail on supplier filing. | primary · high |
| <a id="c342"></a>[01-342][S099] | 2022-10-01 | CT 19/2022 r37 | Schedule I supplies without consideration and §15(2)(b) additions are deemed paid for this test. | primary · high |
| <a id="c238"></a>[01-238][S011] | 2023-08-01 | GSTN reclaim statement via Council | From August monthly or July–September quarterly, track temporary reversal 4(B)(2), subsequent reclaim in 4(A)(5) and disclosure 4(D)(1). | primary · medium |
| <a id="c239"></a>[01-239][S011] | 2024-08-01 | GSTN RCM statement via Council | From August monthly or July–September quarterly reconcile RCM 3.1(d) with 4(A)(2) and (3). | primary · medium |
| <a id="c240"></a>[01-240][S011] | — | GSTN December 2025 notice | Published proposed ceilings use balance plus current 4(B)(2) for 4(D)(1) and RCM balance plus current 3.1(d) for 4(A)(2)+(3). The notice says shortly. | primary · medium |

### Common credit, capital assets, ledgers and utilisation

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c228"></a>[01-228][S006] | — | CGST r42 | Inputs/services C1 = T − (exclusive nonbusiness T1 + exclusive exempt T2 + blocked T3). C2 = C1 − exclusive taxable including zero-rated T4. Ordinary exempt share D1 = E/F × C2, E exempt supplies and F total State turnover. | primary · medium |
| <a id="c229"></a>[01-229][S006] | — | CGST r42 | Where shared nonbusiness use applies D2 = 5% of C2. Eligible common C3 = C2 − D1 − D2. General annual finalisation before September return due date following FY. Construction has special rules. | primary · medium |
| <a id="c230"></a>[01-230][S006] | — | CGST r43 | Common capital goods use five years from invoice. Monthly Tm = Tc/60, exempt allocation Te = E/F × Tr. Retain the asset-level history for use changes. | primary · medium |
| <a id="c231"></a>[01-231][S006] | — | CGST rr85–87 | PMT-01 electronic liability register, PMT-02 credit ledger and PMT-05 cash ledger are separate. PMT-06 is the deposit challan. | primary · medium |
| <a id="c232"></a>[01-232][S023] | — | CGST §§2(82),49 | Electronic credit ledger applies to output tax. RCM excluded from that definition. Cash ledger covers tax, interest, penalty, fees and other permitted payments. | primary · medium |
| <a id="c233"></a>[01-233][S100] | — | CBIC 172/04/2022 | CBIC expressly rules out paying reverse charge through electronic credit ledger. | primary · medium |
| <a id="c234"></a>[01-234][S023] | — | CGST §49(5),(8) | Central, State and UT credit first pay respective heads then IGST, with central credit precedence over local credit for IGST. No central↔State/UT offset. Clear prior self-assessed dues before current then other demands. | primary · medium |
| <a id="c235"></a>[01-235][S006] | 2019-03-29 | CT 16/2019 r88A | Exhaust IGST credit first against IGST, then central and State/UT in either order, before using central or State/UT credit. | primary · high |
| <a id="c236"></a>[01-236][S052] | 2021-01-01 | CT 94/2020 r86B | Monthly taxable supply excluding exempt and zero-rated over ₹50 lakh caps electronic credit use at 99% of output liability unless exempt. | primary · high |
| <a id="c237"></a>[01-237][S052] | 2021-01-01 | CT 94/2020 r86B exceptions | Tests include qualifying persons paying >₹1 lakh income tax in each of two specified years, previous FY unutilised-credit refunds >₹1 lakh under either §54(3) limb, cumulative FY cash above 1%, specified public bodies or authorised removal. | primary · high |
| <a id="c386"></a>[01-386][S049] | 2026-02-01 | CT 20/2025 r86B(f) | Non-manufacturers get an exception only for r31D goods on which supplier paid tax on RSP basis. | primary · high |

### Late fee limits, conditional waivers and interest

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c242"></a>[01-242][S002] | — | CGST §47 | Central statutory late fee before relief ₹100 per day up to ₹5,000 under (1). Annual §44 filing ₹100 daily capped at 0.25% State/UT turnover under (2). | primary · medium |
| <a id="c352"></a>[01-352][S153] | 2017-07-01 | CT 76/2018 affected months | Central GSTR-3B daily fee limited to ₹25, nil central tax ₹10 from July 2017. | primary · high |
| <a id="c353"></a>[01-353][S153] | 2018-12-22 | CT 76/2018 filing window | Late 3B July 2017–September 2018 filed 22 December 2018–31 March 2019 qualified for waiver. | primary · high |
| <a id="c354"></a>[01-354][S154] | 2018-01-23 | CT 04/2018 | GSTR-1 central daily limit ₹25 or ₹10 for nil outward supplies. | primary · high |
| <a id="c243"></a>[01-243][S101] | 2021-06-01 | CT 19/2021 | June 2021 month or quarter onward central 3B caps ₹250 nil central tax, otherwise ₹1,000 through ₹1.5 crore prior FY or ₹2,500 above that through ₹5 crore. | primary · high |
| <a id="c244"></a>[01-244][S102] | 2021-06-01 | CT 20/2021 | June month or quarter onward central GSTR-1 caps ₹250 nil outward, otherwise ₹1,000 through ₹1.5 crore prior FY and ₹2,500 above through ₹5 crore. | primary · high |
| <a id="c245"></a>[01-245][S103] | 2021-04-01 | CT 21/2021 FY scope | FY 2021–22 onward central GSTR-4 late fee capped at ₹250 nil central tax or ₹1,000 otherwise. | primary · high |
| <a id="c246"></a>[01-246][S104] | 2021-06-01 | CT 22/2021 | GSTR-7 central late fee ₹25 per day capped at ₹1,000 from June 2021. | primary · high |
| <a id="c247"></a>[01-247][S105] | 2024-11-01 | CT 23/2024 | GSTR-7 late fee waived for nil central TDS months, retaining daily and total caps otherwise. | primary · high |
| <a id="c248"></a>[01-248][S106] | 2022-04-01 | CT 07/2023 FY scope | Annual central relief from FY 2022–23 sets ₹25 daily through ₹5 crore and ₹50 above through ₹20 crore, each capped at 0.02% State/UT turnover. | primary · high |
| <a id="c249"></a>[01-249][S107] | 2025-01-23 | CT 08/2025 | For covered prior years through 2022–23 late 9C filed by 31 March 2025 gets relief above late fee through 9 filing. No refund of fee already paid. | primary · high |
| <a id="c250"></a>[01-250][S108] | 2017-07-01 | CT 13/2017 | Original notification set §50(1) at 18% annually and §50(3) at 24%, with later retrospective revision to be applied separately. | primary · high |
| <a id="c251"></a>[01-251][S109] | 2017-07-01 | Finance Act 2022 via ICAI | Handbook reports retrospective 18% under §50(3) for wrongly availed and utilised credit. | secondary · medium |
| <a id="c252"></a>[01-252][S067] | 2017-07-01 | CT 14/2022 r88B retrospective | Ordinary same-period late 3B interest uses cash-paid tax for delay, subject to proceedings exception. Wrongly availed credit interest runs on utilisation until reversal or payment. Credit balance falling below wrong credit determines utilised portion. | primary · high |
| <a id="c253"></a>[01-253][S020] | 2024-07-10 | CT 12/2024 r88B | Cash deposited by due date and continuously available through actual return debit is excluded in the specified delayed-return calculation. | primary · high |

### Exports, SEZ, bond or LUT, evidence and realisation

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c292"></a>[01-292][S016] | — | IGST §§2(5),(6),16 | Export services require Indian supplier, foreign recipient, foreign POS, convertible FX or RBI-permitted INR and parties not merely distinct establishments. Exports and authorised SEZ operations qualify for zero-rating subject to statutory limits. | primary · medium |
| <a id="c293"></a>[01-293][S016] | — | IGST §16 | Bond/LUT path supports unutilised credit refund subject to restrictions. Paid IGST refund route depends on notified persons or supplies. Non-realised goods proceeds can require repayment with interest within 30 days of FEMA limit expiry. | primary · medium |
| <a id="c294"></a>[01-294][S006] | — | CGST rr46,89 | Use export or authorised SEZ invoice endorsement for paid IGST versus bond/LUT. Retain specified officer endorsement on goods admission or services receipt, invoices, service payment evidence and BRC/FIRC as applicable. | primary · medium |
| <a id="c295"></a>[01-295][S006] | — | CGST r96 | For goods with IGST paid, shipping bill acts as refund application subject to manifest or export report and valid 3B. Reconcile shipping bill to GSTR-1 as amended. | primary · medium |
| <a id="c296"></a>[01-296][S006] | — | CGST r96A | Furnish RFD-11 before export without tax. Goods not exported within three months from invoice or permitted extension trigger tax and interest within 15 days after expiry. | primary · medium |
| <a id="c297"></a>[01-297][S020] | 2024-07-10 | CT 12/2024 r96A | Unpaid export services use later of one year from invoice or FEMA period with RBI extensions, subject to Commissioner extension, plus 15 days for tax and interest. | primary · high |
| <a id="c390"></a>[01-390][S016] | 2023-10-01 | Finance Act 2021 §123 | Authorised operations test inserted into SEZ zero-rating and §16(3) replaced with conditional no-payment refund route. | primary · high |
| <a id="c391"></a>[01-391][S016] | 2024-11-01 | Finance No. 2 Act 2024 §153 | §16(5) excludes export-duty goods from both unutilised credit and integrated tax refund routes. | primary · high |
| <a id="c405"></a>[01-405][S163] | 2017-07-07 | CT 16/2017 per CBIC 8/8/2017 | Earlier LUT eligibility covered status holders and a prior-year foreign inward remittance test of at least 10% of export turnover and ₹1 crore. | primary · high |
| <a id="c406"></a>[01-406][S163] | 2017-10-04 | CT 37/2017 per CBIC 8/8/2017 | LUT extended to registered exporters except covered prosecutions involving tax evasion above ₹250 lakh. Valid for financial year tendered. | primary · high |
| <a id="c407"></a>[01-407][S163] | 2017-10-04 | CBIC 8/8/2017 paras b,f,g | Goods export default plus unpaid r96A amount withdraws facility until payment. Circular specifies 15% bond guarantee and running bond debits and credits with fresh cover if insufficient. | primary · high |

### Refund eligibility, calculations and orders

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c298"></a>[01-298][S020] | 2024-07-10 | CT 12/2024 r89(1B) | After r96 refund sanction, subsequent upward export goods price revision allows additional IGST refund application on RFD-01 subject to r10B and time limit. | primary · high |
| <a id="c299"></a>[01-299][S022] | 2024-10-08 | CT 20/2024 r96 | Rule 96(10) omitted in the amendment. See separate retrospective recommendation caveat. | primary · high |
| <a id="c300"></a>[01-300][S023] | — | CGST §54(1), Explanation | Ordinary refund application within two years of relevant date. Goods export triggers include ship or aircraft departure, land frontier or postal dispatch. SEZ uses §39 due date. Export services use qualifying receipt after performance or invoice after advance. | primary · medium |
| <a id="c301"></a>[01-301][S023] | — | CGST §54(7),(14),(15) | Complete claims generally ordered within 60 days. ₹1,000 minimum subject to paid-tax export goods exception. Zero-rated goods subject to export duty barred from unutilised ITC or IGST refund. | primary · medium |
| <a id="c302"></a>[01-302][S023] | 2026-11-01 | Finance Act 2026 §155 | Provisional 90% refund under §54(6) extends to eligible inverted-credit claims subject to safeguards. §54(14) carves paid-tax goods exports out of the small-claim floor. | primary · high |
| <a id="c303"></a>[01-303][S009] | 2026-11-01 | CT 05/2026 r89(3) | Debit ITC refund first against IGST, then equally central and State/UT subject to available balances. Cover local shortfall from other ledger. | primary · high |
| <a id="c304"></a>[01-304][S009] | 2026-11-01 | CT 05/2026 r89(4)(C) | Omit 1.5× domestic like-goods comparator from zero-rated goods turnover wording. | primary · high |
| <a id="c305"></a>[01-305][S009] | 2026-11-01 | CT 05/2026 r89(5) | Inverted maximum = inverted turnover × Net ITC / adjusted total turnover − tax payable on inverted supplies. Include period input credit. For input services include only credit availed from 1 November 2026. Capital component separately dated. | primary · high |
| <a id="c306"></a>[01-306][S009] | 2026-11-01 | CT 05/2026 r90 | Ten-day acknowledgement/deficiency window, deemed acknowledgement if neither RFD-02 nor RFD-03 within ten days. | primary · high |
| <a id="c307"></a>[01-307][S009] | 2026-11-01 | CT 05/2026 r91 | Risk-based portal RFD-04 order within three working days of applicable acknowledgement. | primary · high |
| <a id="c308"></a>[01-308][S009] | 2026-11-01 | CT 05/2026 r92 | Portal-generated RFD-06 for §49(6) refund states sanctioned amount, outstanding demand adjustments and refundable balance. | primary · high |
| <a id="c392"></a>[01-392][S006] | — | CGST r89(4) | Ordinary LUT maximum = (zero-rated goods turnover + zero-rated services turnover) × Net ITC / adjusted total turnover. Service component adds prior advances now earned to period receipts and removes advances for incomplete service. | primary · medium |
| <a id="c393"></a>[01-393][S022] | 2024-10-08 | CT 20/2024 r89 | Omit r89(4A) and (4B) and related formula exclusions. | primary · high |
| <a id="c394"></a>[01-394][S009] | 2026-11-01 | CT 05/2026 r89(2) | Unutilised credit claims require inward invoice and ITC statement. For those and paid zero-rated claims add five-year non-prosecution declaration for tax evasion above ₹250 lakh. | primary · high |
| <a id="c361"></a>[01-361][S009] | 2026-12-01 | CT 05/2026 RFD-01 | Replacement refund application takes effect in December. | primary · high |
| <a id="c362"></a>[01-362][S157] | 2026-11-18 | CT 05/2026 corrigenda | No revalidation of RFD-06. Revalidate RFD-05 if payment has not been disbursed in the same financial year. | primary · high |
| <a id="c363"></a>[01-363][S127] | 2026-10-08 | 57th Council recommendation | Council recommends making r96(10) omission effective from 23 October 2017. Retrospective implementation UNVERIFIED. | primary · medium |

### 2027 only · notified for 1 January

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c309"></a>[01-309][S138] | 2027-01-01 | CT 04/2026 GSR 918(E) | Covered e-invoice class extends to receipts from unregistered persons where recipient owes RCM and to import of services. Registered-buyer supplies and exports remain. | primary · high |
| <a id="c311"></a>[01-311][S138] | 2027-01-01 | CT 05/2026 INV-01 | Version 1.1 changes to 1.2. Supply codes include RCMDOM and RCMIMP, SEZWPA for authorised and SEZWPNA for non-authorised paid SEZ operations. | primary · high |
| <a id="c410"></a>[01-410][S138] | 2027-01-01 | CT 05/2026 INV-01 field 1.2 | The amended supply code sample retains B2B, B2C, SEZWP, SEZWOP, EXPWP, EXPWOP and DEXP alongside the four additions. | primary · high |
| <a id="c312"></a>[01-312][S138] | 2027-01-01 | CT 05/2026 GSTR-7A | Table 7 replacement records document number, date, value, payment liable to TDS and deductions by integrated, central and State/UT head. | primary · high |

### 2027 only · announced guidance and proposed January change

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c310"></a>[01-310][S139] | — | GSTN announcement via CGST zone | Announcement describes ₹5 crore and above for RCMDOM and RCMIMP. The amending text changes supply coverage. Read the comparator in the parent notification. | primary · low |
| <a id="c313"></a>[01-313][S140] | 2027-01-01 | GSTN 4 Nov 2026 proposal | Proposed EWB length 12→14 and consolidated 10→11. Verify production activation independently. | primary · high |

### 2027 only · notified for 1 April

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c314"></a>[01-314][S009] | 2027-04-01 | CT 05/2026 rr21A,22,23A | Revised suspension and cancellation process includes REG-17 notice, seven working days to show cause and REG-18 reply. System cancellation under r22(5) can use REG-21 within 180 days subject to fixing returns, payments or bank details. | primary · high |
| <a id="c315"></a>[01-315][S009] | 2027-04-01 | CT 05/2026 r86A | Blocked credit order DRC-26 through earlier of one year or release. DRC-27 objection and DRC-28 decision after hearing. | primary · high |
| <a id="c316"></a>[01-316][S009] | 2027-04-01 | CT 05/2026 r89(4),(5) | Attributable capital credit for zero-rated and inverted refunds uses availment from 1 April 2027, 60-month schedule, 1/60 × eligible ITC × covered months net of attributable reversals, with asset retention and use declaration. | primary · high |
| <a id="c364"></a>[01-364][S009] | 2027-04-01 | CT 05/2026 DRC-07 | Summary adds SCN number and date and renumbers existing fields. | primary · high |
| <a id="c365"></a>[01-365][S009] | 2027-04-01 | CT 05/2026 REG-34–37 | Cancellation date change uses REG-34 notice, REG-35 reply, REG-36 dropping proceedings or REG-37 order changing effective date. | primary · high |
| <a id="c404"></a>[01-404][S009] | 2027-04-01 | CT 05/2026 DRC-01 | New summary captures originating proceeding, reference, tax period, DRC-01A indicator and reference, FY, section and SCN identity. | primary · high |

### 2027 only · Council proposal for the April return

| Claim and source | Effective¹ | Instrument or guidance | Rule or observed behaviour | Evidence |
| --- | --- | --- | --- | --- |
| <a id="c317"></a>[01-317][S127] | 2027-04-01 | 57th Council §5 recommendation only | April 2027 return target for alternate corrections, proposed r60(6A) IMS, r86C reclaim, r86D RCM and r61(1B) alignment. Implementation date as law UNVERIFIED. | primary · medium |

## CHANGE HISTORY 2017 to 2026

Each row counts one software-relevant change. Separate changes in one instrument count separately. Dates follow the convention in Findings. Advisory deferrals, test releases and withdrawals describe their own scope. Counts are by documented change. Software impacts are derived recommendations.

| Date effective | Notification or advisory reference | What changed | Change type | Software impact |
| --- | --- | --- | --- | --- |
| 2017-07-01 | CT 09/2017 · [01-001][S001] | CGST commencement included §§6–9, 11–21, 31–41 and 44–50. The notification enumerates exceptions. | new-concept | Start GST posting periods and retain the earlier tax regime |
| 2017-07-01 | CT 13/2017 · [01-250][S108] | Original notification set §50(1) at 18% annually and §50(3) at 24%, with later retrospective revision to be applied separately. | rate | Store historical interest instrument |
| 2017-07-01 | CT 14/2022 r88B retrospective · [01-252][S067] | Ordinary same-period late 3B interest uses cash-paid tax for delay, subject to proceedings exception. Wrongly availed credit interest runs on utilisation until reversal or payment. Credit balance falling below wrong credit determines utilised portion. | process-or-portal | Replay daily debits against tainted balances |
| 2017-07-01 | CT 76/2018 affected months · [01-352][S153] | Central GSTR-3B daily fee limited to ₹25, nil central tax ₹10 from July 2017. | penalty | Select daily rate by central liability |
| 2017-07-01 | Finance Act 2022 via ICAI · [01-251][S109] | Handbook reports retrospective 18% under §50(3) for wrongly availed and utilised credit. | rate | Recompute historic interest under superseding rate |
| 2017-07-01 | Finance Act 2025 §124 retrospective · [01-216][S023] | Own-account immovable construction exception uses plant and machinery. Works contract construction generally blocked except further works contract supply or qualifying plant and machinery. Include qualifying capitalised renovations. | process-or-portal | Review historical capitalised project tax |
| 2017-07-07 | CT 16/2017 per CBIC 8/8/2017 · [01-405][S163] | Earlier LUT eligibility covered status holders and a prior-year foreign inward remittance test of at least 10% of export turnover and ₹1 crore. | threshold | Preserve initial LUT eligibility records |
| 2017-10-04 | CBIC 8/8/2017 paras b,f,g · [01-407][S163] | Goods export default plus unpaid r96A amount withdraws facility until payment. Circular specifies 15% bond guarantee and running bond debits and credits with fresh cover if insufficient. | process-or-portal | Maintain outstanding export cover and suspension intervals |
| 2017-10-04 | CT 37/2017 per CBIC 8/8/2017 · [01-406][S163] | LUT extended to registered exporters except covered prosecutions involving tax evasion above ₹250 lakh. Valid for financial year tendered. | threshold | Replace status or remittance test with prosecution screen and FY renewal |
| 2017-11-15 | CT 66/2017 · [01-043][S018] | Non-composition registered persons covered by this notice use §12(2)(a) for outward goods, removing the advance trigger for them including §14 situations. | process-or-portal | Route qualifying goods deposits to unapplied receipts |
| 2018-01-23 | CT 04/2018 · [01-354][S154] | GSTR-1 central daily limit ₹25 or ₹10 for nil outward supplies. | penalty | Select fee by outward supply status |
| 2018-04-01 | CT 15/2018 · [01-109][S050] | Activates selected EWB provisions of CT 12/2018 rule 2, expressly excepting clause (7) of (ii). | new-concept | Maintain separate activation dates within rule 138 |
| 2018-06-06 | West Bengal 13/2018 CT/GST · [01-137][S058] | Historical intra-State EWB threshold above ₹1 lakh where both ends in West Bengal and route never leaves State. | threshold | Index overrides by route and date |
| 2018-07-12 | West Bengal 14/2018 CT/GST · [01-138][S059] | Exempts specified intra-State movements to job workers, between job workers and back to principal other than final delivery of finished goods. | process-or-portal | Use job-work stage in the movement test |
| 2018-10-01 | CT 50/2018 · [01-181][S080] | §51 TDS commences for specified public bodies, including qualifying authorities with 51% or more participation, specified societies and PSUs. | new-concept | Add statutory deductor identity |
| 2018-10-01 | CT 51/2018 commencement note · [01-188][S017] | Section 52 TCS commences. | new-concept | Introduce marketplace collection subledger |
| 2018-10-01 | CT 52/2018 with 51/2018 · [01-189][S084] | Original central collection 0.5% on net intra-State taxable supplies through a non-agent operator collecting consideration. | rate | Apply net-of-returns operator tax basis |
| 2018-10-01 | GST TDS SOP with CT 50/2018 · [01-268][S119] | Interstate TDS 2% IGST, intra-State 1% CGST plus 1% SGST. | rate | Choose deduction heads using supply classification |
| 2018-10-22 | IT 03/2018 per GST flyer · [01-320][S141] | Interstate handicraft suppliers have relief from compulsory registration through the specified threshold, subject to instrument conditions. | threshold | Add a product-specific registration exception |
| 2018-12-22 | CT 76/2018 filing window · [01-353][S153] | Late 3B July 2017–September 2018 filed 22 December 2018–31 March 2019 qualified for waiver. | penalty | Apply filing-window relief |
| 2019-02-01 | CGST §17(5)(a)–(ab), Amendment Act 2018 §9 · [01-214][S023] | Block passenger vehicles with ≤13 approved seats including driver unless taxable resale, passenger transport or driver training. Test vessels, aircraft and associated insurance, repair and maintenance separately with use and supplier exceptions. | process-or-portal | Require seating capacity and business-use evidence |
| 2019-02-01 | CT 02/2019 §34 · [01-069][S002] | One or more original invoices can support one or more credit notes for excess value or tax, returns or deficiency. Debit notes address undercharges and are reported in issue month. | form-field | Use many-to-many adjustment allocations |
| 2019-02-01 | ICAI registration handbook · [01-204][S092] | Special-category States for registration narrowed to Manipur, Mizoram, Nagaland and Tripura. | threshold | Version special-State classification |
| 2019-03-29 | CT 16/2019 r88A · [01-235][S006] | Exhaust IGST credit first against IGST, then central and State/UT in either order, before using central or State/UT credit. | process-or-portal | Allow residual IGST credit allocation in either order |
| 2019-04-01 | CT 10/2019 · [01-004][S003] | Exclusive goods suppliers gained a conditional registration exemption through ₹40 lakh. Exclude §24 cases, voluntary or continuing registrations and listed goods including 2105 00 00, 2106 90 20 and chapter 24 in the original table. | threshold | Combine product exclusions with PAN turnover and registration overrides |
| 2019-04-01 | CT 14/2019 · [01-012][S004] | §10(1) composition election ceiling became ₹1.5 crore preceding FY, ₹75 lakh for Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Sikkim, Tripura and Uttarakhand, subject to exclusions. | threshold | Decide composition at PAN level with State overrides |
| 2019-04-01 | CTR 02/2019 · [01-013][S005] | Conditional alternative for persons outside §10(1) with prior turnover ≤₹50 lakh on first ₹50 lakh supplies, 3% central component. | rate | Track the cumulative eligible first-supply band |
| 2019-10-09 | CT 49/2019 · [01-219][S094] | Rule 36(4) capped additional unmatched invoice/debit-note ITC at 20% of eligible uploaded credit. | threshold | Compute provisional pool by eligibility |
| 2020-01-01 | CT 75/2019 · [01-220][S095] | Unmatched cap reduced from 20% to 10%. | threshold | Rebase provisional calculation |
| 2020-02-01 | CT 30/2020 period relief · [01-221][S096] | Apply r36(4) cumulatively February–August 2020, true up in September 3B. | process-or-portal | Reopen cumulative reconciliation window |
| 2020-09-30 | CT 72/2020 · [01-325][S143] | Rule 46(r) requires QR embedding IRN for e-invoices. Electronic QR may be produced for verification in lieu of physical invoice. | form-field | Render signed QR and support electronic production |
| 2020-10-01 | CT 13/2020 · [01-074][S025] | Rule 48(4) mandate starts on 1 October for registered suppliers above the turnover test supplying registered buyers. Operative comparator is exceeds. Excludes r54(2),(3),(4),(4A). Read together with CT 61 and 70. | new-concept | Gate invoice issuance on registration for covered transactions |
| 2020-10-01 | CT 61/2020 read with 13/2020 · [01-075][S026] | Opening threshold substituted to >₹500 crore. SEZ units explicitly excluded as suppliers. | threshold | Enable first turnover cohort without treating every SEZ customer as exempt |
| 2020-10-01 | CT 70/2020 read with 13/2020 · [01-076][S027] | Use any preceding FY from 2017–18 onwards. Add exports. | process-or-portal | Persist PAN history and export applicability |
| 2020-10-01 | CT 73/2020 · [01-078][S028] | Exceptional 1–31 October 2020 procedure gave 30 days from invoice to obtain IRN for qualifying nonconforming invoices or lose invoice status. | deadline | Isolate launch-month remediation |
| 2020-11-21 | NIC v1.03 release · [01-120][S054] | Direct EWB generation blocked for e-invoice-eligible B2B/export INV records dated later than 1 October 2020 per release. | api-schema | Route mandated invoices through IRN |
| 2020-12-01 | CT 14/2020 with 71/2020 · [01-086][S036] | B2C dynamic QR applies above ₹500 crore, excluding referenced r54 classes and IGST §14 registrants. A displayed code with payment cross-reference can qualify. | form-field | Build payment QR separately from the signed IRP QR |
| 2020-12-01 | CT 89/2020 · [01-088][S038] | Conditional §125 B2C QR penalty waiver initially covered December 2020 to March 2021 subject to subsequent compliance. | penalty | Track waiver window separately from applicability |
| 2021-01-01 | CT 82/2020 · [01-141][S062] | Rule 59 IFF allows registered-recipient invoices for first two months up to ₹50 lakh per month, next month days 1–13. Exclude already furnished data from quarter GSTR-1. | new-form | Deduplicate IFF and quarterly documents by GSTIN |
| 2021-01-01 | CT 82/2020 · [01-147][S062] | Rule 60 framework separates 2A recipient data including Part C TDS/TCS and Part D imports from monthly 2B credit statement. | form-field | Reconcile tax deducted, customs and purchase streams separately |
| 2021-01-01 | CT 84/2020 · [01-016][S007] | QRMP permits quarterly returns with monthly payment for opting taxpayers through ₹5 crore preceding FY. Crossing in a quarter ends eligibility from the next quarter. | new-concept | Use independent filing and payment calendars |
| 2021-01-01 | CT 85/2020 · [01-142][S063] | Fixed deposit option for first two months uses 35% of prior quarterly cash tax or prior quarter’s final monthly cash tax for monthly history. Check full prior period and balance exceptions. | process-or-portal | Offer fixed sum alongside self-assessment |
| 2021-01-01 | CT 88/2020 · [01-079][S029] | E-invoice boundary lowered from >₹500 crore to >₹100 crore. | threshold | Enroll second cohort |
| 2021-01-01 | CT 94/2020 · [01-116][S052] | Rule 138(10) replaces 100 km with 200 km for ordinary distance bands. | process-or-portal | Recalculate route expiry bands |
| 2021-01-01 | CT 94/2020 r36 · [01-222][S052] | Reduce 10% to 5% and account for IFF. | threshold | Include IFF documents in cap basis |
| 2021-01-01 | CT 94/2020 r86B · [01-236][S052] | Monthly taxable supply excluding exempt and zero-rated over ₹50 lakh caps electronic credit use at 99% of output liability unless exempt. | threshold | Evaluate monthly cash floor by GSTIN |
| 2021-03-30 | CT 06/2021 · [01-089][S039] | The waiver endpoint moved to 30 June and the compliance condition to 1 July 2021 in this amendment. | penalty | Recalculate exposure under the amended window |
| 2021-04-01 | CT 05/2021 · [01-080][S030] | Boundary lowered from >₹100 crore to >₹50 crore. | threshold | Re-evaluate annual mandate |
| 2021-04-01 | CT 21/2021 FY scope · [01-245][S103] | FY 2021–22 onward central GSTR-4 late fee capped at ₹250 nil central tax or ₹1,000 otherwise. | penalty | Use composition-specific cap |
| 2021-04-01 | CT 27/2021 affected periods · [01-223][S097] | Cumulative April–June 2021 test and adjustment in June monthly or quarterly 3B. | process-or-portal | Override monthly provisional test |
| 2021-04-01 | CT 78/2020 · [01-029][S013] | Invoice HSN minimum 4 digits through ₹5 crore preceding FY and 6 above. Through ₹5 crore the supplier may omit HSN on invoices to unregistered persons. | form-field | Validate printed codes against customer status and prior turnover |
| 2021-06-01 | CT 19/2021 · [01-243][S101] | June 2021 month or quarter onward central 3B caps ₹250 nil central tax, otherwise ₹1,000 through ₹1.5 crore prior FY or ₹2,500 above that through ₹5 crore. | penalty | Calculate nil by tax payable |
| 2021-06-01 | CT 20/2021 · [01-244][S102] | June month or quarter onward central GSTR-1 caps ₹250 nil outward, otherwise ₹1,000 through ₹1.5 crore prior FY and ₹2,500 above through ₹5 crore. | penalty | Calculate nil by outward supplies |
| 2021-06-01 | CT 22/2021 · [01-246][S104] | GSTR-7 central late fee ₹25 per day capped at ₹1,000 from June 2021. | penalty | Add deductor-specific waiver |
| 2021-06-01 | CT 23/2021 · [01-081][S031] | Government departments and local authorities added to exclusions. | process-or-portal | Add public-body supplier classifications |
| 2021-06-06 | NIC release · [01-121][S054] | Supplier must be active. Recipient may be active or suspended. Nonfiling blocks apply separately. | process-or-portal | Validate both roles independently |
| 2021-08-01 | CT 30/2021 · [01-172][S076] | Covered filers owe annual GSTR-9 by 31 December after FY. Add self-certified GSTR-9C only above ₹5 crore annual aggregate turnover. Exclusions include ISD, §51 and §52 payers, casual and non-resident persons. | new-form | Build annual bridge from financial statements to GSTIN |
| 2021-10-01 | CT 35/2021 · [01-193][S086] | ITC-04 period becomes six months starting April and October if prior FY turnover exceeds ₹5 crore, annual otherwise. | deadline | Group challans by principal turnover tier |
| 2022-01-01 | CBIC 167/23/2021 · [01-202][S090] | For restaurant services covered by §9(5) ECO pays GST in cash and issues invoice. No §52 TCS or GSTR-8 for those lines. Other supplies retain their own treatment. | process-or-portal | Split mixed orders into platform-paid and merchant-paid supplies |
| 2022-01-01 | CT 40/2021 · [01-224][S098] | Covered §37 invoices and debit notes require supplier GSTR-1/IFF and 2B communication under r36(4), replacing provisional percentage. | withdrawal | Remove provisional uplift for affected documents |
| 2022-01-01 | Finance Act 2021 §109 · [01-210][S023] | §16(2)(aa) adds supplier reporting and communication under §37. | process-or-portal | Link supplier filing to purchase eligibility |
| 2022-04-01 | CT 01/2022 · [01-082][S032] | Boundary lowered from >₹50 crore to >₹20 crore. | threshold | Recheck mid-market PANs |
| 2022-04-01 | CT 07/2023 FY scope · [01-248][S106] | Annual central relief from FY 2022–23 sets ₹25 daily through ₹5 crore and ₹50 above through ₹20 crore, each capped at 0.02% State/UT turnover. | penalty | Use relevant FY for annual cap |
| 2022-07-01 | Cess 01/2022 · [01-270][S121] | Notified compensation cess collection period runs through 31 March 2026. | deadline | Set a sunset independently of schedule rates |
| 2022-07-05 | CT 14/2022 · [01-153][S067] | GSTR-3B introduces 3.1.1 for §9(5), with separate ECO and registered supplier reporting. 3.2 extends to 3.1.1(i). | form-field | Map both marketplace roles without duplicate output liability |
| 2022-07-05 | CT 14/2022 · [01-154][S067] | 3B 4(B)(1) lists rr38,42,43 and §17(5). 4(D) becomes Other Details and includes reclaims. | form-field | Split structural reversals and temporary reversals |
| 2022-07-18 | CTR 05/2022 5AA · [01-382][S160] | Residential dwelling rental to a registered person enters reverse charge. | new-concept | Track use of residence and tenant registration |
| 2022-07-18 | CTR 05/2022 entry 1 · [01-384][S160] | GTA RCM exception requires registered GTA opting for forward tax, charging it on invoice and making Annexure III declaration. | process-or-portal | Verify forward-charge evidence |
| 2022-10-01 | CT 17/2022 · [01-083][S033] | Boundary lowered from >₹20 crore to >₹10 crore. | threshold | Enable newly covered issuers mid-year |
| 2022-10-01 | CT 18/2022 §34(2) · [01-070][S002] | Declare credit notes in issue month by earlier of 30 November following supply FY and filing relevant annual return. This is the tax adjustment cutoff. | deadline | Separate commercial credits from tax-reducing credits |
| 2022-10-01 | CT 19/2022 · [01-225][S099] | Rule 37 unpaid value plus tax after 180 days from invoice, excluding RCM, triggers adjustment with applicable interest in immediately following 3B period. Re-avail on payment. | process-or-portal | Age open invoice balances and match payments |
| 2022-10-01 | CT 26/2022 retrospective r37 · [01-226][S073] | Explicit whole or partial nonpayment, payment or reversal proportionate to amount unpaid. | process-or-portal | Allocate reversals by unpaid fraction |
| 2022-10-01 | Finance Act 2022 §100 · [01-211][S023] | §16(2)(ba) requires no restriction on credit communicated under §38. | process-or-portal | Block restricted statement rows |
| 2022-11-01 | GSTN Table 12 phase 2 · [01-030][S014] | GSTR-1 HSN phase 2 allowed manual entry with warnings and applied the 4/6 digit goods and services split. | process-or-portal | Separate return validation from invoice printing |
| 2022-12-26 | CT 26/2022 · [01-162][S073] | Rule 88C DRC-01B addresses prescribed outward liability differences. Pay differential plus interest via DRC-03 or explain within seven days. | new-form | Create response work item with payment reference |
| 2022-12-26 | CT 26/2022 r37A · [01-227][S073] | When supplier reported via GSTR-1/IFF but corresponding 3B remains unfiled through 30 September after ITC-availment FY, reverse by 30 November. Late reversal attracts interest. Re-avail on supplier filing. | process-or-portal | Monitor supplier filings independently of payment ageing |
| 2022-12-26 | CT 26/2022 r59 · [01-350][S073] | Unresolved r88C difference blocks subsequent outward statement or IFF until payment or explanation. | process-or-portal | Check DRC-01B resolution before filing |
| 2023-01-01 | CTR 15/2022 · [01-383][S161] | Exempt registered proprietor renting dwelling personally for own residence on own account outside the business. | process-or-portal | Separate personal leases |
| 2023-07-17 | CBIC 199/11/2023 · [01-051][S019] | For internally generated HO services with full branch ITC an omitted invoice may imply nil open market value. Salary need not be included even without full ITC. | process-or-portal | Document full-credit status and internal service basis |
| 2023-08-01 | CBIC 201/13/2023 · [01-336][S147] | Personal-capacity director services such as private property rent fall outside director RCM. Evaluate other entries independently. | process-or-portal | Capture capacity separately from party role |
| 2023-08-01 | CT 10/2023 · [01-084][S034] | Boundary lowered from >₹10 crore to >₹5 crore by replacing only the amount in CT 13/2020 as amended. | threshold | Use strict comparison and retain threshold evidence |
| 2023-08-01 | GSTN reclaim statement via Council · [01-238][S011] | From August monthly or July–September quarterly, track temporary reversal 4(B)(2), subsequent reclaim in 4(A)(5) and disclosure 4(D)(1). | new-concept | Keep reclaim inventory tied to original reversal |
| 2023-08-04 | CT 38/2023 · [01-163][S074] | Rule 88D DRC-01C flags prescribed excess 3B credit versus 2B. Pay with applicable interest or explain within seven days. | new-form | Route purchase discrepancies to documented response |
| 2023-08-04 | CT 38/2023 · [01-164][S074] | Rule 10A bank information deadline becomes earlier of 30 days after grant or before GSTR-1 or IFF for covered registrants. | deadline | Collect bank data before first outward submission |
| 2023-08-04 | CT 38/2023 r59 · [01-351][S074] | Unresolved r88D intimation similarly gates subsequent GSTR-1 or IFF pending payment or explanation. | process-or-portal | Check DRC-01C resolution before filing |
| 2023-08-20 | NIC MFA history · [01-122][S055] | MFA mandatory for AATO over ₹100 crore per NIC retrospective advisory. | process-or-portal | Support OTP challenge and restart |
| 2023-10-01 | Act 31 of 2023 §4, IGST §10(1)(ca) · [01-037][S017] | For unregistered buyers override (a) and (c) with recorded invoice address, State name suffices. Fall back to supplier location. The text does not override (b). | new-concept | Persist customer State even on counter sales |
| 2023-10-01 | CT 28/2023 per GSTN · [01-165][S075] | Three-year bar runs from due date under §§37,39,44,52 covering GSTR-1, 3B, 4, 5, 5A, 6, 7, 8 and 9. | deadline | Calculate statutory expiry per form and revised due date |
| 2023-10-01 | CT 34/2023 · [01-201][S089] | Conditional §52 platform goods seller exemption requires both years within local registration threshold, no interstate goods, one State or UT via ECO, PAN validation and enrolment before supply. Enrolment ends on registration. | new-concept | Onboard enrolled sellers without assuming GSTIN |
| 2023-10-01 | Finance Act 2021 §123 · [01-390][S016] | Authorised operations test inserted into SEZ zero-rating and §16(3) replaced with conditional no-payment refund route. | process-or-portal | Record SEZ authorisation distinct from GSTIN |
| 2023-10-01 | Finance Act 2023 §139 · [01-218][S023] | Block acquisitions used or intended for Companies Act §135 CSR obligations. | process-or-portal | Attach CSR purpose to purchase splits |
| 2023-10-01 | Finance Act 2023 §161 · [01-368][S016] | Proviso to §12(8) omitted. Freight including mail and courier uses registered customer location or handover point for unregistered. | process-or-portal | Re-evaluate domestic transport POS after proviso removal |
| 2023-10-01 | Finance Act 2023 §162 · [01-374][S016] | IGST §13(9) omitted. | withdrawal | Remove legacy override from cross-border place rules |
| 2023-10-26 | CT 12/2024 · [01-054][S020] | The 2024 amendment expressly backdates the India and annualisation wording of r28(2) to 26 October 2023. | process-or-portal | Recompute historical guarantee valuations separately |
| 2023-10-26 | CT 52/2023 and 12/2024 r28(2) · [01-053][S017] | Covered corporate guarantee to bank or financial institution for related recipient in India uses higher of 1% per annum of guarantee or actual consideration, subject to full-ITC invoice-value proviso. | new-concept | Keep guarantee value, term, actual charge and eligibility history |
| 2023-11-01 | Gujarat State Tax September advisory · [01-330][S144] | Earlier IRP 30-day restriction described for AATO greater than ₹100 crore. Later GSTN text differs at the boundary. | deadline | Time-limit reporting for the initial large-taxpayer cohort |
| 2024-06-26 | CBIC 211/5/2024 · [01-338][S148] | For unregistered RCM use recipient invoice FY for §16(4). Tax payment and §§16–17 remain necessary. Delay can attract interest and §122 penalty. | process-or-portal | Use separate receipt and self-billing clocks |
| 2024-06-26 | CBIC 212/06/2024 · [01-339][S148] | Later discount reversal evidence procedure used CA/CMA certificate with UDIN or recipient undertaking where annual tax including cess for that recipient ≤₹5 lakh. | process-or-portal | Record historic reversal proof thresholds |
| 2024-07-10 | CT 12/2024 · [01-149][S020] | Rule 59 permits optional same-period GSTR-1A amendments or additions before 3B. | new-form | Open an amendment batch linked to filed GSTR-1 |
| 2024-07-10 | CT 12/2024 · [01-170][S020] | Annual composition GSTR-4 due 30 June from FY 2024–25 onward. | deadline | Change annual deadline by financial year |
| 2024-07-10 | CT 12/2024 GSTR-9 · [01-344][S020] | §9(5) ECO at 4G1, supplier at 5C1. Turnover computation uses 4N + 5M − 4G − 4G1. | form-field | Prevent double counting platform liability |
| 2024-07-10 | CT 12/2024 r88B · [01-253][S020] | Cash deposited by due date and continuously available through actual return debit is excluded in the specified delayed-return calculation. | process-or-portal | Use minimum continuous balance, not closing balance |
| 2024-07-10 | CT 12/2024 r89(1B) · [01-298][S020] | After r96 refund sanction, subsequent upward export goods price revision allows additional IGST refund application on RFD-01 subject to r10B and time limit. | process-or-portal | Link amendment to original customs sanction |
| 2024-07-10 | CT 12/2024 r96A · [01-297][S020] | Unpaid export services use later of one year from invoice or FEMA period with RBI extensions, subject to Commissioner extension, plus 15 days for tax and interest. | deadline | Track realisation, currency permission and extensions separately |
| 2024-07-10 | CT 14/2024 · [01-265][S116] | Annual return exemption through ₹2 crore for FY 2023–24 specifically. | threshold | Keep historical year overrides |
| 2024-07-10 | CT 15/2024 · [01-190][S085] | Central TCS component reduced from 0.5% to 0.25%. | rate | Version settlement withholding rates |
| 2024-07-18 | NIC interoperability update · [01-123][S054] | NIC announced cross-instance services and sandbox testing for pairs of EWB and invoice systems. | api-schema | Test provider failover and duplicate prevention |
| 2024-07-18 | NIC interoperable API features · [01-139][S060] | Reuse token across NIC pairs. Get IRN, Cancel IRN and Eway bill by IRN use destination header irp = NIC1 or NIC2 for the other portal. Omission selects local data. Invalid code 3098. | api-schema | Persist originating IRP and retry with correct header |
| 2024-08-01 | CT 12/2024 · [01-151][S020] | Rule 59 B2C large interstate invoice threshold drops from above ₹2.5 lakh to above ₹1 lakh. Consolidate intra-State unregistered and interstate through ₹1 lakh by applicable dimensions. | threshold | Repartition retail output by invoice value and POS |
| 2024-08-01 | GSTN RCM statement via Council · [01-239][S011] | From August monthly or July–September quarterly reconcile RCM 3.1(d) with 4(A)(2) and (3). | new-concept | Reconcile cash-paid liability and eligible credit separately |
| 2024-10-08 | CT 20/2024 r89 · [01-393][S022] | Omit r89(4A) and (4B) and related formula exclusions. | withdrawal | Retire excluded turnover and ITC paths |
| 2024-10-08 | CT 20/2024 r96 · [01-299][S022] | Rule 96(10) omitted in the amendment. See separate retrospective recommendation caveat. | withdrawal | Preserve historical refund restriction versions |
| 2024-10-10 | CT 25/2024 · [01-183][S081] | Specified registered recipients of registered suppliers’ chapter 72–81 metal scrap enter §51. | new-concept | Screen private registered buyers by tariff |
| 2024-10-10 | CTR 06/2024 · [01-381][S159] | Metal scrap chapters 72–81 supplied by unregistered person to registered person enters RCM. | new-concept | Distinguish scrap RCM from registered-vendor TDS |
| 2024-10-10 | CTR 09/2024 entry 5AB · [01-073][S024] | As introduced, renting property other than residential dwelling by unregistered supplier to registered recipient enters RCM. Check later exclusions. | new-concept | Test landlord status and property use before posting rent |
| 2024-10-14 | GSTN IMS FAQ · [01-158][S070] | IMS enables recipient actions on received records from 14 October. No Action is deemed acceptance at 2B generation. | new-concept | Store silence separately from explicit approval |
| 2024-11-01 | CGST §39(3), Finance No. 2 Act 2024 §124 · [01-186][S002] | Monthly deductor return required even in zero deduction months. | process-or-portal | Generate nil filing work |
| 2024-11-01 | CT 20/2024 · [01-059][S022] | Rule 47A puts the §31(3)(f) self-invoice within 30 days of receipt of goods or services or both. | deadline | Queue recipient invoices independently of vendor bills |
| 2024-11-01 | CT 20/2024 r66 · [01-199][S022] | Explicit next-month tenth-day deadline inserted into rule 66 for GSTR-7. | deadline | Apply filing clock to nil deductor returns too |
| 2024-11-01 | CT 23/2024 · [01-247][S105] | GSTR-7 late fee waived for nil central TDS months, retaining daily and total caps otherwise. | penalty | Do not equate nil filing obligation with late charge |
| 2024-11-01 | Finance No. 2 Act 2024 §153 · [01-391][S016] | §16(5) excludes export-duty goods from both unutilised credit and integrated tax refund routes. | process-or-portal | Gate refund by duty status |
| 2025-01-01 | NIC EWB updates · [01-124][S055] | MFA requirement expands to AATO above ₹20 crore. | threshold | Extend assisted login to this tier |
| 2025-01-01 | NIC EWB updates · [01-125][S055] | EWB generation restricted to base documents dated within 180 days. | deadline | Check document date before requesting transport |
| 2025-01-01 | NIC EWB updates · [01-126][S055] | Extensions capped at 360 days from original generation. | deadline | Keep original generation across renewals |
| 2025-01-10 | CT 01/2025 · [01-266][S117] | December 2024 monthly GSTR-1 extended to 13 January and October–December quarterly to 15 January 2025. | deadline | Override outward due dates and dependent 1A opening |
| 2025-01-10 | CT 02/2025 · [01-267][S118] | December 2024 monthly 3B extended to 22 January 2025 and Q3 cohorts to 24 and 26 January. | deadline | Update offset and interest calendars |
| 2025-01-16 | CTR 07/2025 via Council · [01-269][S120] | Composition recipients excluded from entry 5AB. Body corporate sponsorship providers shifted to forward charge. Earlier composition rent period 10 October 2024 to 15 January 2025 regularised as-is. | process-or-portal | Add supplier legal form and recipient scheme exceptions |
| 2025-01-23 | CT 08/2025 · [01-249][S107] | For covered prior years through 2022–23 late 9C filed by 31 March 2025 gets relief above late fee through 9 filing. No refund of fee already paid. | penalty | Compare annual and reconciliation filing timestamps |
| 2025-01-27 | GSTN postponement · [01-156][S068] | GSTN deferred the proposed January liability lock. | withdrawal | Do not backdate a hard rejection to January |
| 2025-02-01 | NIC EWB updates · [01-127][S055] | Next MFA cohort above ₹5 crore. | threshold | Re-evaluate remaining taxpayers |
| 2025-02-11 | CT 12/2024 rr24,27 with CT 09/2025 · [01-207][S020] | Rule 138 enrolment via ENR-03 for required or opting unregistered generators gives a unique enrolment number. | new-form | Store enrolment as a distinct identifier |
| 2025-04-01 | CGST §20 and CT 16/2024 · [01-175][S023] | Office receiving input-service invoices for or on behalf of distinct persons must register as ISD and distribute. Includes specified CGST and IGST reverse-charge services with tax paid by same-State distinct person. | new-concept | Split third-party credit allocation from internal charge invoices |
| 2025-04-01 | CT 12/2024 amendment 37 with CT 09/2025 · [01-346][S020] | GSTR-7 Table 3 adds document number, date and value alongside deductee GSTIN, payment and deduction by tax head. | form-field | Store invoice allocation on TDS entries |
| 2025-04-01 | CT 12/2024 amendment 8 with 09/2025 · [01-176][S020] | Distribute available credit within month via GSTR-6. Cap at available amount. Direct single-beneficiary credit to it. Allocate shared pool C as C × recipient relevant turnover / relevant turnover of attributable recipients, including exempt and unregistered. | process-or-portal | Freeze denominators, tax heads and eligible/ineligible pools |
| 2025-04-01 | CT 12/2024 r39 with CT 09/2025 · [01-200][S020] | Use preceding FY turnover, else last quarter before distribution month with data for all if any lacked turnover. Separate eligible and ineligible. Local central and State heads remain separate and out-of-State share converts to IGST. | process-or-portal | Freeze allocation periods and destination heads |
| 2025-04-01 | CT 16/2024 · [01-174][S078] | Finance Act 2024 §§11 and 12 commence on 1 April 2025. | process-or-portal | Switch shared invoice routing at commencement |
| 2025-04-01 | CTR 05/2025 · [01-027][S012] | Specified-premises test uses any unit of hotel accommodation above ₹7,500 per day or equivalent in the preceding FY, by premises. | new-concept | Maintain prior-year peak supply value for each property |
| 2025-04-01 | CTR 05/2025 declarations · [01-028][S012] | Alternatively declare specified premises from 1 January through 31 March of preceding FY, or within 15 days of registration application acknowledgement for new applicants. | process-or-portal | Record signed elections and application timestamps |
| 2025-04-01 | IRIS 31 Mar release · [01-103][S048] | AATO ≥₹10 crore must report invoices, credit and debit notes within 30 days of invoice date. Later IRN generation blocked. | deadline | Alert on ageing and stop late registration attempts |
| 2025-04-01 | NIC EWB updates · [01-128][S055] | MFA extends to all remaining taxpayers and users. | process-or-portal | Remove password-only assumptions |
| 2025-05-01 | GSTN GSTR-1/1A Table 13 · [01-258][S014] | Document-issued details mandatory when B2B or B2C supplies appear. Blank Table 13 triggers error. | form-field | Reconcile issued and cancelled series to the return |
| 2025-05-01 | GSTN Table 12 phase 3 · [01-031][S014] | From May returns GSTR-1/1A splits B2B and B2C. Select HSN from the list with master description, no manual code entry. | form-field | Group lines by registration status and master code |
| 2025-05-01 | GSTN phase 3 validation · [01-032][S014] | Use amendment differentials. At launch value mismatches warned, B2B rows elsewhere required a B2B summary and B2C could be empty. | process-or-portal | Distinguish warning from missing mandatory summary |
| 2025-07-01 | GSTN advisory 7 Jun 2025 · [01-157][S069] | From July return filed in August the advisory specifies non-editable auto-populated outward liability from GSTR-1/1A/IFF and corrections via 1A. | process-or-portal | Redirect liability edits before 3B and preserve computed values |
| 2025-09-01 | GSTN GSTR-7 advisory · [01-345][S151] | GSTR-7 invoice-level portal reporting required from September period. | form-field | Stop aggregating vendor deductions for upload |
| 2025-09-12 | CBIC 251/08/2025 via Council · [01-341][S150] | Commercial credit note without reducing underlying taxable value or tax does not itself require recipient discount ITC reversal. | process-or-portal | Separate commercial rebate posting from GST adjustments |
| 2025-09-17 | CT 15/2025 · [01-173][S077] | From FY 2024–25 annual return exemption applies for a year with aggregate turnover through ₹2 crore. | threshold | Test each year separately before generating annual tasks |
| 2025-09-21 | IRIS production · [01-104][S048] | 40% entered the IRP master ahead of the goods rate commencement. | api-schema | Separate accepted API enums from tax applicability |
| 2025-09-22 | Cess Rate 02/2025 · [01-271][S122] | Substituted nil against specified serials including 2, 3, 4, 4A, 4B, 39, 40, 54 and 55. | rate | End-date applicable product cess before general sunset |
| 2025-09-22 | Government FAQ 2 Q6 and 56th transition · [01-273][S124] | Accommodation ≤₹7,500 per unit per day moves to mandatory 5%, no election to 18% with ITC. Original no-credit wording must be read with November 2026 amendment. | rate | Calculate room supply value per unit-day |
| 2025-09-22 | ITR 09/2025 · [01-022][S010] | Replacement goods schedules I, II and III set integrated rates of 5%, 18% and 40% respectively. | rate | Version the tariff lookup and override old item defaults |
| 2025-09-22 | ITR 09/2025 · [01-023][S010] | Schedules IV, V and VI prescribe 3%, 0.25% and 1.50%. The original schedule VII carried 28%. | rate | Keep fractional rates and schedule-specific rounding |
| 2025-09-22 | ITR 09/2025 Sch I · [01-024][S010] | Pharmacy examples in the 5% schedule include serial 232 vaccines, 233 heading 3003 and 234 heading 3004 medicaments. Apply the descriptions and exceptions individually. | rate | Classify each invoice line independently of seller sector |
| 2025-09-22 | ITR 10/2025 · [01-357][S156] | Exemption schedule includes Annexure I entries for gene therapy, Agalsidase Beta and Imiglucerase. | rate | Retain precise therapeutic exemptions |
| 2025-09-22 | ITR 15/2025 serial 26 · [01-355][S155] | Job work on chapter 71 diamonds 1.5%, listed categories including chapters 1–22 food products, chapter 30 goods and chapters 50–63 textiles 5%, residual job work and alcoholic liquor manufacture 18%. | rate | Classify job work by goods and process |
| 2025-10-01 | CBIC 253/10/2025 · [01-340][S149] | Circular 212 procedure withdrawn. Its prescribed evidence route ceases to be required. | withdrawal | Remove mandatory certificate gate |
| 2025-10-01 | CT 16/2025 §34(2) · [01-071][S023] | Supplier reduction is barred where registered recipient has not reversed attributable ITC actually availed, or in other cases the incidence has been passed on. | process-or-portal | Require recipient reversal or evidence of no availment before reducing tax |
| 2025-10-01 | Finance Act 2025 §127 · [01-241][S023] | §38 wording changed from auto-generated statement. The provision distinguishes potentially available credit and unavailable amounts in whole or part. | new-concept | Maintain recipient action history alongside imported 2B |
| 2025-10-01 | GST Council October bulletin · [01-161][S072] | IMS extends to goods import bills of entry including from SEZ for October period. | form-field | Add customs identifiers and a separate action matrix |
| 2025-10-01 | GSTN IMS ITC declaration · [01-261][S113] | Declare actual credit reduction on specified records. Never-availed credit needs no reversal, partial availment limits reversal, earlier reversal can be reflected. | form-field | Apply credit notes to claim lots and prevent double reversal |
| 2025-10-01 | GSTN IMS advisory 23 Sep · [01-259][S113] | Prospective for records filed after rollout. Pending for one month or one quarter according to filer, based on supplier communication. Includes credit notes, upward amendments and downward CN amendments if original rejected. | process-or-portal | Expire pending from communication period with original-action checks |
| 2025-10-01 | GSTN IMS downward amendments · [01-260][S113] | Downward invoice, debit note or ECO amendment qualifies for this pending option where original accepted and 3B filed. | form-field | Record parent acceptance and return state |
| 2025-11-01 | CT 18/2025 r9A · [01-322][S142] | Portal-selected r8, 12 and 17 applications qualify for electronic registration within three working days based on risk parameters. | process-or-portal | Track risk-based grant separately from optional registration |
| 2025-11-01 | GST Council November bulletin · [01-262][S114] | Interstate unregistered, composition and UIN reporting in 3B becomes non-editable from November, sourced from 1/1A/IFF. | process-or-portal | Freeze POS allocation after source correction |
| 2025-11-01 | GSTN update r14A · [01-263][S114] | Simplified REG-01 election where assessed monthly registered-customer output tax ≤₹2.5 lakh including cess. One such registration per PAN per State/UT. Aadhaar for primary authorised signatory and at least one promoter/partner. Three working days from ARN subject to authentication. | process-or-portal | Record election, Aadhaar status and ARN |
| 2025-12-01 | GST Council October bulletin · [01-167][S072] | Later implementation statement specifies 1 December for November 2025 tax period, including GSTR-1/1A. | process-or-portal | Separate portal block date from legal limitation |
| 2025-12-02 | NIC release · [01-129][S054] | Disallow TDS/TCS registrations as supplier in EWB generation. | process-or-portal | Reject withholding GSTIN as shipping supplier |
| 2025-12-02 | NIC release · [01-130][S054] | For rail updates prefix RR with P for PMS, F for FOIS or L for leased wagons. | form-field | Retain railway subsystem on transport reference |
| 2026-01-01 | Council January portal bulletin · [01-254][S110] | From January 3B Table 5.1 recognises minimum cash balance through offset. Delayed last 3B interest for cancelled taxpayers collected through GSTR-10. | process-or-portal | Reconcile portal interest and final-return collections |
| 2026-01-01 | Council January portal bulletin · [01-255][S110] | Table 6.1 suggests cross-use toward IGST after exhaustion of IGST ITC. | form-field | Compare proposed set-off with ledger simulation |
| 2026-02-01 | CT 20/2025 r31D · [01-105][S049] | Use declared retail sale price less applicable tax on matching descriptions under 2106 90 20, 2401, 2402, 2403, 2404 11 00 and 2404 19 00, subject to exclusions including biris and tobacco leaves. | new-concept | Retain pack RSP independently of invoice consideration |
| 2026-02-01 | CT 20/2025 r86B(f) · [01-386][S049] | Non-manufacturers get an exception only for r31D goods on which supplier paid tax on RSP basis. | process-or-portal | Scope cash-floor exclusion to qualifying goods |
| 2026-02-01 | CTR 19/2025 · [01-025][S011] | Central schedule II at 9% takes biris 2403 19 21 and 2403 19 29. Schedule III at 20% takes specified pan masala and tobacco including cigarettes. Central schedule VII at 14% is omitted. | rate | Retire the old central schedule and remap affected HSNs |
| 2026-02-01 | Cess Rate 03/2025 · [01-026][S011] | Nil compensation cess replaces the listed chapter 21 and 24 pan masala and tobacco entries. | rate | End-date affected cess codes and preserve earlier credit notes |
| 2026-02-01 | Council March portal bulletin · [01-256][S111] | Prior-period liability breakup uses document dates from 1/1A/IFF. From February after offset open tab and save or edit before EVC/DSC. Bulletin notes confirmation also appearing for current-only cases. | process-or-portal | Track post-offset confirmation |
| 2026-02-01 | IRIS production · [01-106][S048] | For at least one notified RSP HSN and document date from 1 February, IRIS suppresses checks 2194, 2234 and 2235. | api-schema | Scope arithmetic exceptions to provider and eligible document |
| 2026-02-01 | ITR 19/2025 · [01-272][S123] | Integrated schedule II 18% adds biris 2403 19 21 and 29. Schedule III 40% adds specified pan masala and tobacco. Schedule VII 28% omitted. | rate | Retire 28% goods schedule separately for IGST |
| 2026-02-01 | NIC RSP advisory · [01-131][S054] | Total invoice value validation relaxed where at least one line has a notified RSP HSN. | api-schema | Allow RSP exceptions in the EWB adapter |
| 2026-03-30 | Finance Act 2026 via Council · [01-287][S111] | Council records omission of IGST §13(8)(b) intermediary place rule on assent. Revisit §13 default and other exceptions. | withdrawal | Stop automatically assigning intermediary POS to supplier |
| 2026-04-01 | CT 18/2025 r14A(5) · [01-323][S142] | REG-32 withdrawal requires returns for at least one tax period instead of three months, all due returns and no initiated §29 proceedings. | process-or-portal | Enable earlier withdrawal after filing |
| 2026-04-20 | CT 01/2026 · [01-257][S112] | March 2026 monthly GSTR-3B extension moved the deadline to 21 April. | deadline | Override March monthly liability calendar |
| 2026-06-01 | West Bengal TC 01/2026 on 02/2026 · [01-285][S134] | Intra-State threshold now above ₹50,000. Specified dispatch, onward job-worker movement and return to principal remain exempt. | threshold | Supersede the ₹1 lakh West Bengal historical threshold |
| 2026-07-29 | GSTN hold advisory · [01-132][S056] | August rollout of June proposals put on hold until further notice. No corresponding production changes requested. | withdrawal | Leave proposed validations disabled |
| 2026-07-30 | NIC release · [01-133][S054] | Withdrawal covers voluntary closure and mandatory Ship-To GSTIN, including the May release entry. | withdrawal | Remove pending ship-to block and closure calls |
| 2026-11-01 | CT 05/2026 GSTR-4 · [01-359][S009] | Table 5 splits goods, services outside operator liability 1(a), operator-liable services 1(b) and RCM including imports. Include 1(b) in turnover but exclude it from composition liability. | form-field | Recompute composition table 5 |
| 2026-11-01 | CT 05/2026 GSTR-5 · [01-400][S009] | GSTR-5 instructions change day 20 to day 13. | form-field | Align non-resident instructions with statute |
| 2026-11-01 | CT 05/2026 GSTR-6 · [01-360][S009] | Omit Tables 7 and 11 and revise Table 8 reference and instructions. | form-field | Version ISD return validation |
| 2026-11-01 | CT 05/2026 GSTR-9 and 9C · [01-358][S009] | Instructions extend year references to FY 2025–26 onwards including 9C turnover reconciliation 5B–5F, 5H–5N and table 14. | form-field | Select annual instructions by FY |
| 2026-11-01 | CT 05/2026 r138(2A) · [01-134][S009] | Metro railway added alongside rail for goods transport. | process-or-portal | Classify metro freight and apply delivery checks |
| 2026-11-01 | CT 05/2026 r14B · [01-018][S009] | Eligible goods suppliers without local physical presence may use a consenting §52 operator warehouse as principal place in another State or UT. REG-01 identifies home GSTIN. Covered monthly B2B output liability excluding same PAN must not exceed ₹2.5 lakh. | new-concept | Model warehouse consent and monitor B2B tax per month |
| 2026-11-01 | CT 05/2026 r20 · [01-019][S009] | Cancellation via REG-16 requires due filings and corresponding 3B where GSTR-1 or IFF has been furnished. | process-or-portal | Reconcile outward submissions before closing a GSTIN |
| 2026-11-01 | CT 05/2026 r60 · [01-180][S009] | Rule 60(2) adds communication to ISD in GSTR-6A. | form-field | Reconcile inward data at ISD GSTIN |
| 2026-11-01 | CT 05/2026 r62(5) · [01-171][S009] | The separate r62(5) reference changes April to June. | deadline | Update cessation-period scheduling |
| 2026-11-01 | CT 05/2026 r89(2) · [01-394][S009] | Unutilised credit claims require inward invoice and ITC statement. For those and paid zero-rated claims add five-year non-prosecution declaration for tax evasion above ₹250 lakh. | form-field | Store declaration and supporting inward allocations |
| 2026-11-01 | CT 05/2026 r89(3) · [01-303][S009] | Debit ITC refund first against IGST, then equally central and State/UT subject to available balances. Cover local shortfall from other ledger. | process-or-portal | Implement refund debit order distinct from tax payment |
| 2026-11-01 | CT 05/2026 r89(4)(C) · [01-304][S009] | Omit 1.5× domestic like-goods comparator from zero-rated goods turnover wording. | withdrawal | Remove comparator cap from calculation version |
| 2026-11-01 | CT 05/2026 r89(5) · [01-305][S009] | Inverted maximum = inverted turnover × Net ITC / adjusted total turnover − tax payable on inverted supplies. Include period input credit. For input services include only credit availed from 1 November 2026. Capital component separately dated. | process-or-portal | Filter by availment date and input category |
| 2026-11-01 | CT 05/2026 r90 · [01-306][S009] | Ten-day acknowledgement/deficiency window, deemed acknowledgement if neither RFD-02 nor RFD-03 within ten days. | deadline | Schedule deemed acknowledgement and track deficiencies |
| 2026-11-01 | CT 05/2026 r91 · [01-307][S009] | Risk-based portal RFD-04 order within three working days of applicable acknowledgement. | process-or-portal | Monitor provisional order status |
| 2026-11-01 | CT 05/2026 r92 · [01-308][S009] | Portal-generated RFD-06 for §49(6) refund states sanctioned amount, outstanding demand adjustments and refundable balance. | form-field | Reconcile gross sanction, demand set-off and bank receipt |
| 2026-11-01 | CT 05/2026 rr36,39,54 · [01-179][S009] | ISD documentation now refers to input services attributable to one or more distinct persons. Rule 39(1A) drops common and r39(1)(i) inserts “or central tax” after “input tax credit of integrated tax”. | form-field | Remove common-only document filter and version tax-head mapping |
| 2026-11-01 | CT 06/2026 · [01-185][S083] | CT 05/2017 exemption unavailable to suppliers of the specified oil, plastics, tyre, metal and electronic waste categories. | process-or-portal | Recheck registration exception eligibility |
| 2026-11-01 | CT 07/2026 · [01-184][S082] | Registered-to-registered §51 list covers used cooking oil 1518, plastics scrap 3915, tyre waste 4004, metal scrap chapters 72–81 and electrical/electronics waste 8549. | process-or-portal | Expand TDS screening to new goods |
| 2026-11-01 | CTR 02/2026 · [01-283][S132] | Retreaded tractor tyres 4012 enter 2.5% central schedule and are carved out of the 9% entry. Entry 237 includes specified registered seaweed biostimulants. | rate | Match tariff and description, including registration qualifier |
| 2026-11-01 | CTR 03/2026 · [01-284][S133] | Adds psyllium seeds 1211 90 13 as entry 87A in CT Rate 10/2025 schedule. | form-field | Map the new schedule entry by description |
| 2026-11-01 | CTR 04/2026 · [01-282][S131] | RCM entries for supply by unregistered to registered include used cooking oil 1518, plastic waste and scrap 3915, tyre waste and scrap 4004 and electrical/electronic scrap 8549. | new-concept | Branch from registered supplier TDS path to recipient tax |
| 2026-11-01 | CTR 06/2026 · [01-280][S129] | GTA definition covers road transport of goods with a consignment note by any name. | process-or-portal | Classify freight by document evidence |
| 2026-11-01 | CTR 09/2026 · [01-281][S130] | §9(5) delivery entry excludes postal and courier services and excepts underlying providers liable for §22(1) registration. | process-or-portal | Route delivery component using provider registration liability |
| 2026-11-01 | Finance Act 2026 §153 · [01-289][S023] | §15(3)(b) now tests supplier credit note and recipient reversal of attributable ITC under §34 for a later discount. Former prior-agreement and specific-link wording is replaced. | process-or-portal | Version discount policy and retain credit-note evidence |
| 2026-11-01 | Finance Act 2026 §154 · [01-290][S023] | §34(1) expressly adds the §15(3)(b) discount as a credit-note reason. | form-field | Add discount reason to tax adjustment schema |
| 2026-11-01 | Finance Act 2026 §155 · [01-302][S023] | Provisional 90% refund under §54(6) extends to eligible inverted-credit claims subject to safeguards. §54(14) carves paid-tax goods exports out of the small-claim floor. | process-or-portal | Separate provisional receivable from final sanction |
| 2026-11-01 | ITR 06/2026 item 7(i) · [01-278][S128] | 5% accommodation condition now permits same-line hotel input service credit limited to tax at 5%. Gazette example gives ₹500 credit on ₹10,000 subcontract accommodation carrying ₹1,800 tax for a ₹7,000 onward booking. | rate | Cap eligible credit at input-line level |
| 2026-11-01 | ITR 06/2026 item 7(ii) · [01-279][S128] | Restaurant condition now carves out same-line restaurant services procured other than at specified premises from the credit prohibition. | process-or-portal | Require input service and premises classification |
| 2026-11-18 | CT 05/2026 corrigenda · [01-362][S157] | No revalidation of RFD-06. Revalidate RFD-05 if payment has not been disbursed in the same financial year. | process-or-portal | Flag undisbursed prior-year payment orders |
| 2026-11-20 | GSTN Metro status · [01-135][S057] | Web production supports Metro with mandatory transport document number. API explicitly described as sandbox at this update. | form-field | Require transport document and track provider rollout |
| 2026-11-21 | NIC sandbox update · [01-136][S054] | 14-digit EWB and 11-digit consolidated numbers available in sandbox, alongside Metro support. | api-schema | Expand string columns and test legacy and new lengths |
| 2026-12-01 | CT 05/2026 RFD-01 · [01-361][S009] | Replacement refund application takes effect in December. | new-form | Migrate pending draft refund applications |
| 2026-12-01 | CT 05/2026 r19(3) · [01-020][S009] | For continuing r14A registrants the principal-place amendment takes effect on submission and required online validation. | process-or-portal | Retain portal validation time on address versions |
| 2026-12-01 | CT 05/2026 r44 · [01-021][S009] | Rule 44(4) adds REG16 to the special credit calculation reporting provision. | form-field | Populate cancellation credit schedules |
| 2026-12-01 | CT 08/2026 r20(5),(6) · [01-291][S137] | Timely required returns and amounts paid allow electronic cancellation effective as requested and communication in REG-38. Missing prescribed statements or unpaid dues route to officer. | process-or-portal | Gate automatic closure on returns and dues |
| 2026-12-22 | IRIS release · [01-107][S048] | RCMDOM and RCMIMP support recipient self-invoices. Supplier GSTIN URP, buyer equals login, reverse charge Y. Domestic excludes supplier States 96 and 97. | api-schema | Introduce two inward supply types for adapter tests |
| 2026-12-22 | IRIS release · [01-108][S048] | RCMIMP requires supplier State 96 or 97, service Y, IGST only, buyer State POS and non-IN origin country. Domestic origin blank or IN. | form-field | Require origin and cross-border service controls |

### Frequency by change type

| Change type | Count |
| --- | --- |
| rate | 18 |
| threshold | 23 |
| new-form | 7 |
| form-field | 30 |
| deadline | 19 |
| process-or-portal | 73 |
| api-schema | 8 |
| new-concept | 22 |
| withdrawal | 10 |
| penalty | 12 |
| **Total** | 222 |

### Frequency by year

| Year | Count |
| --- | --- |
| 2017 | 10 |
| 2018 | 10 |
| 2019 | 8 |
| 2020 | 10 |
| 2021 | 20 |
| 2022 | 19 |
| 2023 | 19 |
| 2024 | 25 |
| 2025 | 47 |
| 2026 | 54 |
| **Total** | 222 |

## Conflicts and unknowns

For this specification, prefer commenced legislation and amending notifications on legal scope, a later specific GSTN instruction for filing behaviour, and the named provider’s documentation for its interface. Preserve the other version when replaying a past period. Where a portal could reject a legally supportable entry, escalate before submission.

| Decision | Resolution and limits | Claim IDs |
| --- | --- | --- |
| EWB API version differences | For 1 October 2020 the release says later than and the generation endpoint includes that date. Use the endpoint’s inclusive rule for replay checks. For interoperability prefer the portal index and matching body over the anomalous PDF header. The developer homepage omits deployment scope, so follow the environment-specific release and advisory for longer identifiers. | [01-120](#c120), [01-416](#c416), [01-424](#c424), [01-425](#c425), [01-426](#c426), [01-427](#c427), [01-135](#c135), [01-136](#c136) |
| E-invoice at exactly ₹5 crore | GSTN wording varies. CT 13 read with CT 10 replaces the amount while preserving “exceeds”. Use strict greater-than, examine every relevant prior FY and flag a conflicting enablement result for human review. The January amendment changes covered transactions. | [01-074](#c074), [01-076](#c076), [01-084](#c084), [01-085](#c085), [01-309](#c309), [01-310](#c310) |
| Earlier 30-day cohort | Gujarat describes greater than ₹100 crore, later GSTN describes ₹100 crore and above. For a disputed historical boundary retain the actual IRP response. The ₹10 crore inclusive replacement is explicit. | [01-330](#c330), [01-331](#c331), [01-103](#c103) |
| IRN expiry and PIN | Use the government FAQ’s rolling 24 hours over the provider’s next-day example. Confirm EWB cancellation eligibility first. Keep statutory PIN optionality distinct from IRIS’s starred buyer PIN and validate the provider’s export variant. | [01-093](#c093), [01-102](#c102), [01-206](#c206), [01-328](#c328), [01-333](#c333) |
| IRP scope and release dates | The older FAQ covers supplier-side RCM. The later Gazette adds the recipient path in January. December IRIS support shows readiness on that provider only. A supply code in a schema alone cannot establish a B2C mandate. | [01-086](#c086), [01-107](#c107), [01-309](#c309), [01-311](#c311), [01-327](#c327), [01-410](#c410) |
| Movement changes | The later hold and withdrawal override announced August requirements. Metro web operation, sandbox API and a proposed January number expansion are separate states. UNVERIFIED live API rollout beyond the NIC notices reviewed. | [01-132](#c132), [01-133](#c133), [01-134](#c134), [01-135](#c135), [01-136](#c136), [01-313](#c313) |
| West Bengal | The secondary date conflicts with the State’s June 2026 effective date. Use the State circular for the current threshold and job-work carve-out. UNVERIFIED uninterrupted history between the 2018 and 2026 instruments. | [01-137](#c137), [01-138](#c138), [01-285](#c285), [01-380](#c380) |
| Accommodation and restaurants | Older CBIC listing shows 12% for low rooms. Prefer the later rate notification at 5%. Read the 2025 no-credit FAQ with the November 2026 Gazette exceptions. A premises election for restaurant tax does not supply an accommodation rate election. | [01-027](#c027), [01-028](#c028), [01-034](#c034), [01-273](#c273), [01-275](#c275), [01-278](#c278), [01-279](#c279), [01-356](#c356) |
| Third-party input service credits | The 2023 circular offered a choice. The later §20 mandate controls for qualifying invoices from April 2025. Retain the circular for the separate internally generated service question. Use the November 2026 wording for single-beneficiary documents. | [01-051](#c051), [01-052](#c052), [01-174](#c174), [01-175](#c175), [01-179](#c179) |
| Discount proof | Use the amended statute for post-supply discounts from November 2026. The earlier certificate procedure was withdrawn. Commercial-only notes require a separate analysis. Keep invoice references for document traceability. | [01-047](#c047), [01-071](#c071), [01-072](#c072), [01-289](#c289), [01-290](#c290), [01-339](#c339), [01-340](#c340), [01-341](#c341) |
| GSTR-3B locks | The broad edit-warning FAQ and January postponement predate or lack the scope of the later instructions. Use July outward liability and November 3.2 instructions for the fields named there. UNVERIFIED blanket hard lock on Table 4 or every 3.1(d) entry. Reviewed GSTN FAQ, manual, advisories and statement notice. The notice’s “shortly” provides no verified go-live date. | [01-155](#c155), [01-156](#c156), [01-157](#c157), [01-240](#c240), [01-262](#c262), [01-403](#c403) |
| IMS authority and action limits | Later October 2025 guidance supersedes the initial no-pending rule for specified credit notes. §38 supports inward communication. UNVERIFIED that every IMS action or proposed r60(6A), r86C, r86D or r61(1B) has separately commenced. Compared the amended statute, GSTN instructions, CT 05/2026 and Council recommendations. | [01-158](#c158), [01-159](#c159), [01-160](#c160), [01-241](#c241), [01-259](#c259), [01-260](#c260), [01-261](#c261), [01-317](#c317), [01-349](#c349) |
| Filing bar and deductor reporting | Separate statutory commencement from July advisory and later December enforcement. Prefer the dated implementation examples. Likewise April GSTR-7 form authority and September invoice-level portal start have separate dates. | [01-165](#c165), [01-166](#c166), [01-167](#c167), [01-264](#c264), [01-345](#c345), [01-346](#c346) |
| Interest and refunds | The original §50(3) instrument shows 24%. Later retrospective 18% is supported here by a secondary handbook. Confirm the amending schedule before historical assessments. For r96(10) use the published omission and flag earlier disputes for review. UNVERIFIED operative retrospective relief from the Council text alone. | [01-250](#c250), [01-251](#c251), [01-252](#c252), [01-299](#c299), [01-363](#c363) |
| Cess and rate tables | The collection sunset and nil rates operate on different axes. The last verified term ends 31 March 2026. UNVERIFIED any subsequent compensation cess extension after checking the period instrument, rate changes and Council material. Keep prior document corrections separate. | [01-026](#c026), [01-270](#c270), [01-271](#c271), [01-272](#c272) |

### Further verification needed

- UNVERIFIED full State and UT movement matrix. Searched State notifications and government material, checked West Bengal directly and compared the remaining leads with Taxmann and BUSY. The primary text, effective periods, route exceptions and special goods lists could not all be obtained. No secondary limit is approved for automated dispatch. [01-110](#c110), [01-285](#c285), [01-286](#c286), [01-377](#c377), [01-378](#c378), [01-379](#c379), [01-380](#c380)
- UNVERIFIED exhaustive tariff, exemption and RCM catalogue or every 2017–2026 amendment. Checked replacement schedules, amendments, Council material, historical RCM consolidation and specific later entries. Do not infer a rate for an unlisted product, franchise bundle, imported royalty or sector from a business label. The franchise case documents a fee model only. [01-022](#c022), [01-023](#c023), [01-055](#c055), [01-203](#c203), [01-276](#c276), [01-337](#c337), [01-376](#c376)
- UNVERIFIED matching local notifications for every rate, TCS reduction, waiver and late-fee cap. Checked central instruments and Council minutes. A combined recommendation lacks the force of the respective integrated or local notification. Linked State instruments should be collected before automatically doubling a component. [01-190](#c190), [01-242](#c242), [01-243](#c243), [01-248](#c248), [01-387](#c387)
- UNVERIFIED complete list of temporary, district, disaster, amnesty and court extensions. Reviewed default forms, selected extensions and waiver notifications. A dash on a rule records that its current or historical text was found but the exact original commencement was not established from the opened material. [01-140](#c140), [01-144](#c144), [01-249](#c249), [01-257](#c257), [01-266](#c266), [01-267](#c267)
- UNVERIFIED current direct-access entitlement for every IRP, field dependency, token policy, throughput quota and sandbox-to-production credential path. Reviewed the six-provider matrix, NIC releases, INV-01 and IRIS documentation without authenticated tests. Confirm January cutover for old receipts, cancelled or backdated self-bills and each provider’s schema acceptance before sending. [01-091](#c091), [01-095](#c095), [01-097](#c097), [01-098](#c098), [01-139](#c139), [01-309](#c309), [01-311](#c311), [01-395](#c395), [01-396](#c396)
- UNVERIFIED full production status of annual form variants for every special class, exact FEMA realisation dates for individual contracts and every paid-IGST refund eligibility notification. Reviewed r80, IGST §16, refund amendments and r96A. Request the relevant permission or notification before deciding an exceptional route. [01-172](#c172), [01-293](#c293), [01-297](#c297), [01-301](#c301), [01-316](#c316)
- UNVERIFIED complete original wording and commencement history where the remaining source is an ICAI compilation. Checked CBIC rules, government-hosted Acts and amendment instruments first. Secondary rows identify the residual gaps. Some government PDF downloads failed certificate checks and were retried with TLS certificate verification disabled. No digital-signature validation was performed. [01-053](#c053), [01-063](#c063), [01-188](#c188), [01-204](#c204), [01-205](#c205), [01-251](#c251)


## Product requirements derived

- MUST Bind each EWB session to the authorised requester, provider and environment. Validate source documents, match the authenticated party, persist responses, and reconcile a failed or uncertain update before retrying. [01-119, 01-411, 01-412, 01-413, 01-414, 01-420, 01-421, 01-422]
- MUST Store effective-dated company, PAN, GSTIN, TAN, UIN, branch, premises, State, registration capacity and filing profile separately. Scope reads and writes to the authorised entity and registration. [01-002, 01-006, 01-007, 01-008, 01-010, 01-318]
- MUST Recompute turnover by PAN, FY, State, supply class and exclusion. Return the underlying turnover and the comparator for registration, composition, QRMP, e-invoice, HSN and annual-return tests. [01-002, 01-004, 01-012, 01-016, 01-029, 01-076, 01-084, 01-172, 01-173]
- MUST Track special registration deposits, validity, authentication, warehouse consent and cancellation eligibility. Reconcile residual credits and the final filing separately. [01-011, 01-018, 01-019, 01-021, 01-263, 01-291, 01-401, 01-402]
- MUST Version HSN, SAC, product description, tariff schedule, tax component, exemption, cess sunset and declared retail price by event date. Preserve statutory and actual sales bases. [01-022, 01-023, 01-024, 01-026, 01-105, 01-270, 01-272, 01-385]
- MUST Evaluate goods and service POS separately using bill-to instruction, delivery, movement, physical site, recipient registration, address evidence, SEZ and cross-border tests. Store the selected clause and allocation. [01-035, 01-036, 01-037, 01-039, 01-040, 01-287, 01-367, 01-372, 01-375]
- MUST Preserve independent supply, removal, receipt, invoice, posting, bank and payment dates. Calculate tax point, advance liability, adjustment, refunds and rate-change transitions from those events. [01-042, 01-043, 01-044, 01-045, 01-056, 01-057, 01-065]
- MUST Reconcile both sides of distinct-person documents. Store open-market evidence, cost basis, resale election, full-credit status and guarantee term. Import movements through accounting events without managing warehouse operations. [01-048, 01-049, 01-050, 01-053, 01-110]
- MUST Separate internal service charging from third-party input distribution. Record same-State RCM transfers to ISD, monthly eligible and blocked pools, recipients, denominators, tax conversion and residual rounding. [01-051, 01-175, 01-176, 01-179, 01-200, 01-347]
- MUST Resolve reverse charge by matched notification, date, supplier, recipient, capacity and election. Generate the self-invoice and payment voucher when required. Link cash discharge to the subsequent eligibility test. [01-055, 01-058, 01-059, 01-209, 01-233, 01-269, 01-338, 01-381, 01-384]
- MUST Enforce fiscal series uniqueness and document-specific fields. Maintain original references across notes, advances and challans, recording cancellation and unused numbers separately. [01-062, 01-064, 01-066, 01-067, 01-068, 01-069, 01-072, 01-258]
- MUST Model commercial rebates separately from tax-adjusting notes. Store credit availed, attributable reversal, confirmation and the earlier of the applicable statutory deadlines. [01-070, 01-071, 01-261, 01-289, 01-290, 01-341]
- MUST Validate INV-01 cardinalities and provider-specific fields. Commit IRN, signed payload, QR and acknowledgement together. Use idempotent retry and lookup before resubmission after timeouts. [01-091, 01-094, 01-099, 01-100, 01-101, 01-332, 01-333, 01-334, 01-397]
- MUST Maintain a separate B2C payment QR and payment reference. Distinguish ordinary IRN applicability, maximum reporting age, cancellation hours and active EWB status. [01-086, 01-090, 01-103, 01-206, 01-328, 01-331]
- MUST Version RCMDOM, RCMIMP and SEZ fields independently from the legal start. Require provider validation of buyer, supplier, service flag, origin, POS and tax head. Hold unresolved transition cases. [01-107, 01-108, 01-309, 01-311, 01-396]
- MUST Determine EWB by route, reason, document, consignment value and exceptions. Isolate unverified State limits from automatic decisions. Link Part A, vehicle history, Part B, EWB and IRN. [01-110, 01-111, 01-112, 01-113, 01-139, 01-285, 01-398, 01-415, 01-417, 01-419]
- MUST Schedule EWB expiry, extension, cancellation and MFA. Store identifiers as strings and support coexisting lengths. Keep withdrawn and sandbox-only validations disabled in production. [01-115, 01-116, 01-117, 01-125, 01-126, 01-128, 01-133, 01-135, 01-136, 01-313, 01-423]
- MUST Generate periods by filing profile and location. Exclude furnished IFF invoices from quarter upload, track monthly deposit method and allow dated deadline overrides without altering history. [01-140, 01-141, 01-142, 01-143, 01-144, 01-145, 01-146, 01-257]
- MUST Reconcile issued series, B2B and B2C classifications, HSN summaries, advance adjustments and amendments to GSTR-1. Gate one-time 1A edits on the filing window and field restrictions. [01-031, 01-032, 01-033, 01-150, 01-151, 01-258, 01-343, 01-388]
- MUST Freeze liability at the applicable source and field level. Save portal-calculated figures, adjustments, warnings, original filing snapshots and the liability period confirmation before signature. [01-152, 01-153, 01-157, 01-256, 01-262]
- MUST Ingest versioned 2A and 2B. Record IMS actor, action, deadline and reason. Recompute after changed actions, flag deemed acceptance and preserve unused and already-reversed credit evidence. [01-148, 01-158, 01-159, 01-196, 01-259, 01-261, 01-348, 01-349]
- MUST Evaluate entitlement independently from matching. Track final-lot receipt, statutory cutoffs, blocked use, depreciation, revocation relief, unpaid consideration, supplier filing and eligible reclaims. [01-209, 01-212, 01-213, 01-214, 01-215, 01-216, 01-217, 01-218, 01-224, 01-225, 01-226, 01-227, 01-342]
- MUST Produce common-credit allocations and annual true-ups. Tie capital credit to invoices, use periods, disposal, reversals and refund allocations to prevent repeated recovery. [01-228, 01-229, 01-230, 01-316]
- MUST Maintain separate cash, credit, liability, RCM and reclaim balances by registration and head. Reconcile portal balances before offset. Enforce payment ordering and evaluate cash-floor exceptions by period and goods. [01-231, 01-232, 01-233, 01-234, 01-235, 01-236, 01-237, 01-238, 01-239, 01-386]
- MUST Monitor DRC differences with payment or response evidence. Calculate statutory and portal bars independently. Prevent unauthorised filing past the bar and retain exception authority. [01-162, 01-163, 01-165, 01-168, 01-264, 01-350, 01-351]
- MUST Calculate daily fees, relief caps and interest separately by return, tax head, cash availability, utilisation and waiver window. Record statutory estimate alongside portal assessment. [01-242, 01-243, 01-244, 01-247, 01-248, 01-251, 01-252, 01-253, 01-254]
- MUST Provide annual turnover and ITC bridges, 9C reconciliation, composition statements and separate ISD, non-resident, deductor and operator calendars. [01-169, 01-170, 01-172, 01-173, 01-178, 01-191, 01-199, 01-358, 01-359, 01-360, 01-399]
- MUST Allocate deductions to contract, invoice and payment, apply the location exclusion, post deductee cash credits and reconcile GSTR-7 and certificates by version. [01-182, 01-184, 01-187, 01-268, 01-312, 01-345, 01-346]
- MUST Split marketplace settlements by liable party, returns, taxable consideration and collection head. Keep operator-paid supplies out of the merchant’s tax payable and TCS base where applicable. [01-190, 01-191, 01-202, 01-281, 01-359, 01-389]
- MUST Import job-work dispatch, handoff, receipt and return events against challans. Track due periods, permitted extensions, tool exceptions and deemed-supply review. [01-068, 01-112, 01-193, 01-194, 01-195]
- MUST Store per-premises history and elections, daily unit value and same-line credit evidence. Keep pharmacy exceptions by precise tariff or therapy, and franchise fees by contractual basis and service classification. [01-024, 01-027, 01-028, 01-203, 01-276, 01-278, 01-279, 01-357]
- MUST Keep LUT year and status, bond exposure, currency permission, shipping and SEZ evidence, receipt matching and realisation deadlines. Reconcile GST refund applications, orders, ledger debits and bank receipts. [01-292, 01-293, 01-294, 01-295, 01-296, 01-297, 01-300, 01-303, 01-306, 01-307, 01-308, 01-362, 01-406, 01-407]
- SHOULD Expose separate API and MCP tools for preview, validation, approval, transmission, lookup and reconciliation. Bind every write to entity, GSTIN, role, period, document revision, approval and idempotency key. [01-008, 01-099, 01-139, 01-150, 01-159, 01-206]
- SHOULD Return claim IDs, selected rule version, effective period, inputs, reasons and unresolved conditions from each preview. Allow human review of conflicting portal guidance before signing. [01-085, 01-102, 01-155, 01-157, 01-240, 01-310, 01-317]
- SHOULD Replay boundary, historical and future test cases across all adapters, including provider recovery after partial success. Treat changes to statutory wording, portal validation and sandbox capabilities as independent releases. [01-099, 01-123, 01-132, 01-135, 01-136, 01-311]
- COULD Provide a read-only group view of unmatched branch invoices, impending credit reversals, refund ageing and expiring documents with drill-down to the responsible GSTIN. [01-048, 01-176, 01-225, 01-227, 01-306, 01-362]


## Sources

Each source is listed once. Claim identifiers connect the URL to the exact extracts in the ledger. Government-hosted ICAI material is classified as secondary. Provider documentation describes the named provider. The links in Findings and Change History resolve to these same URLs.

**Audit sample.** Python parsed each JSONL line and checked the extract against the text collected for its URL. A seeded random sample of 22 distinct source pages was then fetched again. All 73 associated extracts matched after whitespace normalization. The sampled keys were S057, S006, S110, S044, S103, S024, S114, S080, S001, S129, S168, S133, S021, S127, S121, S053, S017, S101, S055, S051, S172 and S091. This checks textual presence only. The scope and timing qualifications above remain material.

| Key | Class | First cited as | Source URL | Claim IDs |
| --- | --- | --- | --- | --- |
| S001 | primary | CT 09/2017 | <https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-9-central-tax-english.pdf> | 01-001 |
| S002 | primary | CGST §2(6) | <https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf> | 01-002, 01-003, 01-006, 01-007, 01-008, 01-009, 01-010, 01-011, 01-015, 01-042, 01-044, 01-045, 01-046, 01-047, 01-048, 01-056, 01-057, 01-058, 01-060, 01-065, 01-069, 01-070, 01-178, 01-182, 01-186, 01-187, 01-191, 01-195, 01-242, 01-399 |
| S003 | primary | CT 10/2019 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-10-central-tax-english-2019.pdf> | 01-004, 01-005 |
| S004 | primary | CT 14/2019 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2019.pdf> | 01-012 |
| S005 | primary | CTR 02/2019 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/download_2024-05-17t161230.215.pdf> | 01-013 |
| S006 | primary | CGST r7 | <https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf> | 01-014, 01-049, 01-050, 01-061, 01-062, 01-064, 01-066, 01-067, 01-068, 01-072, 01-077, 01-110, 01-111, 01-112, 01-113, 01-114, 01-117, 01-143, 01-169, 01-194, 01-228, 01-229, 01-230, 01-231, 01-235, 01-294, 01-295, 01-296, 01-392, 01-397, 01-402 |
| S007 | primary | CT 84/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-84-central-tax-english-2020.pdf> | 01-016 |
| S008 | primary | GSTN QRMP FAQ | <https://tutorial.gst.gov.in/userguide/returns/FAQs_change_profile.htm> | 01-017 |
| S009 | primary | CT 05/2026 r14B | <https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719> | 01-018, 01-019, 01-020, 01-021, 01-134, 01-171, 01-179, 01-180, 01-303, 01-304, 01-305, 01-306, 01-307, 01-308, 01-314, 01-315, 01-316, 01-358, 01-359, 01-360, 01-361, 01-364, 01-365, 01-394, 01-400, 01-404 |
| S010 | primary | ITR 09/2025 | <https://egazette.gov.in/WriteReadData/2025/266211.pdf> | 01-022, 01-023, 01-024 |
| S011 | primary | CTR 19/2025 | <https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf> | 01-025, 01-026, 01-238, 01-239, 01-240 |
| S012 | primary | CTR 05/2025 | <https://gstcouncil.gov.in/sites/default/files/2025-01/ctr05-2025.pdf> | 01-027, 01-028 |
| S013 | primary | CT 78/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf> | 01-029 |
| S014 | primary | GSTN Table 12 phase 2 | <https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf> | 01-030, 01-031, 01-032, 01-033, 01-258 |
| S015 | primary | GST restaurant FAQ | <https://gst.karnataka.gov.in/latestupdates/GSTFAQ28325.pdf> | 01-034 |
| S016 | primary | IGST §§7–8 | <https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf> | 01-035, 01-036, 01-038, 01-039, 01-040, 01-041, 01-292, 01-293, 01-366, 01-367, 01-368, 01-369, 01-370, 01-371, 01-372, 01-373, 01-374, 01-375, 01-390, 01-391 |
| S017 | secondary | Act 31 of 2023 §4, IGST §10(1)(ca) | <https://tgct.gov.in/tgportal/Docs/Notifications/TGST/GST%20Act%28s%29%20and%20Rule%28s%29-Bare%20Law%20%28November%2C%202025%29%20with%20cover%20page%20complete.pdf> | 01-037, 01-053, 01-063, 01-188 |
| S018 | primary | CT 66/2017 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf> | 01-043 |
| S019 | primary | CBIC 199/11/2023 | <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf> | 01-051, 01-052 |
| S020 | primary | CT 12/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf> | 01-054, 01-149, 01-151, 01-170, 01-176, 01-200, 01-207, 01-253, 01-297, 01-298, 01-343, 01-344, 01-346, 01-347 |
| S021 | primary | CTR 13/2017 through April 2019 | <https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf> | 01-055, 01-337 |
| S022 | primary | CT 20/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf> | 01-059, 01-199, 01-299, 01-393 |
| S023 | primary | CT 16/2025 §34(2) | <https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content> | 01-071, 01-168, 01-175, 01-209, 01-210, 01-211, 01-212, 01-213, 01-214, 01-215, 01-216, 01-217, 01-218, 01-232, 01-234, 01-241, 01-289, 01-290, 01-300, 01-301, 01-302, 01-321, 01-324, 01-376, 01-401 |
| S024 | primary | CTR 09/2024 entry 5AB | <https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-09-2024.pdf> | 01-073 |
| S025 | primary | CT 13/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf> | 01-074 |
| S026 | primary | CT 61/2020 read with 13/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-61-central-tax-english-2020.pdf> | 01-075 |
| S027 | primary | CT 70/2020 read with 13/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf> | 01-076 |
| S028 | primary | CT 73/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-73-central-tax-english-2020.pdf> | 01-078 |
| S029 | primary | CT 88/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-88-central-tax-english-2020.pdf> | 01-079 |
| S030 | primary | CT 05/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-05-central-tax-english-2021.pdf> | 01-080 |
| S031 | primary | CT 23/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-23-central-tax-english-2021.pdf> | 01-081 |
| S032 | primary | CT 01/2022 | <https://gstcouncil.gov.in/sites/default/files/2024-05/nn_01_2022_english.pdf> | 01-082 |
| S033 | primary | CT 17/2022 | <https://gstcouncil.gov.in/sites/default/files/2024-05/17-2022-ct-eng_1_1.pdf> | 01-083 |
| S034 | primary | CT 10/2023 | <https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf> | 01-084 |
| S035 | primary | GSTN overview B | <https://tutorial.gst.gov.in/downloads/news/pamphlet_e_invoice_overview_updated_on_17_08_2023_approved_final.pdf> | 01-085, 01-100, 01-326 |
| S036 | primary | CT 14/2020 with 71/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2020.pdf> | 01-086 |
| S037 | primary | CT 71/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-71-central-tax-english-2020.pdf> | 01-087 |
| S038 | primary | CT 89/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-89-central-tax-english-2020.pdf> | 01-088 |
| S039 | primary | CT 06/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-06-central-tax-english-2021.pdf> | 01-089 |
| S040 | primary | CBIC 146/02/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-06/circular_refund_146.pdf> | 01-090 |
| S041 | primary | CT 60/2020 INV-01 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-60-central-tax-english-2020.pdf> | 01-091, 01-092, 01-093, 01-094 |
| S042 | primary | GSTN API comparison 29 Nov 2023 | <https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf> | 01-095, 01-097, 01-395 |
| S043 | primary | GSTN provider matrix | <https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf> | 01-096 |
| S044 | official-vendor | IRIS Authentication | <https://einvoice6.gst.gov.in/content/kb/authentication/> | 01-098 |
| S045 | official-vendor | IRIS Generate IRN | <https://einvoice6.gst.gov.in/content/kb/generate-irn/> | 01-099 |
| S046 | official-vendor | IRIS Get by IRN | <https://einvoice6.gst.gov.in/content/kb/get-by-irn/> | 01-101 |
| S047 | official-vendor | IRIS Cancel IRN | <https://einvoice6.gst.gov.in/content/kb/cancel-irn/> | 01-102 |
| S048 | official-vendor | IRIS 31 Mar release | <https://einvoice6.gst.gov.in/content/release-notes/> | 01-103, 01-104, 01-106, 01-107, 01-108, 01-396 |
| S049 | primary | CT 20/2025 r31D | <https://docs.ewaybillgst.gov.in/Documents/RSP.pdf> | 01-105, 01-385, 01-386 |
| S050 | primary | CT 15/2018 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notification-15-2018-central_tax-english.pdf> | 01-109 |
| S051 | primary | NIC FAQ | <https://docs.ewaybillgst.gov.in/html/faq_new.html> | 01-115, 01-118, 01-398 |
| S052 | primary | CT 94/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf> | 01-116, 01-222, 01-236, 01-237 |
| S053 | primary | NIC v1.03 Generate | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html> | 01-119, 01-414, 01-415, 01-416, 01-417, 01-418 |
| S054 | primary | NIC v1.03 release | <https://docs.ewaybillgst.gov.in/apidocs/release-notes.html> | 01-120, 01-121, 01-123, 01-129, 01-130, 01-131, 01-133, 01-136 |
| S055 | primary | NIC MFA history | <https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf> | 01-122, 01-124, 01-125, 01-126, 01-127, 01-128 |
| S056 | primary | GSTN hold advisory | <https://docs.ewaybillgst.gov.in/Documents/eWaybill_hold_Advisory.pdf> | 01-132 |
| S057 | primary | GSTN Metro status | <https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf> | 01-135 |
| S058 | primary | West Bengal 13/2018 CT/GST | <https://comtax.wb.gov.in/GST/GST_Notifications/Notification%20No.%2013_2018_C.T._.06.2018_E-way%20bill%20_Intra-State_limit%201%20lac.pdf> | 01-137 |
| S059 | primary | West Bengal 14/2018 CT/GST | <https://comtax.wb.gov.in/GST/GST_Notifications/Notification%20No.14%20_2018_C.T._12.07.2018_E-way%20bill%20_Intra-State_Job%20work.pdf> | 01-138 |
| S060 | primary | NIC interoperable API features | <https://docs.ewaybillgst.gov.in/Documents/API_features.pdf> | 01-139 |
| S061 | primary | GSTN GSTR-1 FAQ | <https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm> | 01-140, 01-150 |
| S062 | primary | CT 82/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-82-central-tax-english-2020.pdf> | 01-141, 01-147, 01-192 |
| S063 | primary | CT 85/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-85-central-tax-english-2020.pdf> | 01-142 |
| S064 | primary | GSTN 3B FAQ | <https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm> | 01-144, 01-152, 01-155, 01-388, 01-389 |
| S065 | primary | GSTN QRMP advisory | <https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf> | 01-145, 01-146 |
| S066 | primary | GSTN 2B FAQ | <https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm> | 01-148 |
| S067 | primary | CT 14/2022 | <https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf> | 01-153, 01-154, 01-198, 01-252 |
| S068 | primary | GSTN postponement | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760597577_326%20Attention%20%E2%80%93%20Hard%20-%20Locking%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf> | 01-156 |
| S069 | primary | GSTN advisory 7 Jun 2025 | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf> | 01-157 |
| S070 | primary | GSTN IMS FAQ | <https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf> | 01-158, 01-160, 01-348 |
| S071 | primary | GSTN IMS advisory | <https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf> | 01-159 |
| S072 | primary | GST Council October bulletin | <https://www.gstcouncil.gov.in/sites/default/files/2025-11/october_issue_0.pdf> | 01-161, 01-167 |
| S073 | primary | CT 26/2022 | <https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf> | 01-162, 01-226, 01-227, 01-350 |
| S074 | primary | CT 38/2023 | <https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf> | 01-163, 01-164, 01-351 |
| S075 | primary | CT 28/2023 per GSTN | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596541_353%20Barring%20of%20GST%20Return%20on%20expiry%20of%20three%20years.pdf> | 01-165, 01-166 |
| S076 | primary | CT 30/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-30-central-tax-english-2021.pdf> | 01-172 |
| S077 | primary | CT 15/2025 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN1519092025.pdf> | 01-173 |
| S078 | primary | CT 16/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-09/16-2024-ct-eng.pdf> | 01-174 |
| S079 | primary | CT 09/2025 | <https://gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf> | 01-177, 01-208 |
| S080 | primary | CT 50/2018 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-50-central-tax-english.pdf> | 01-181 |
| S081 | primary | CT 25/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-25-2024.pdf> | 01-183 |
| S082 | primary | CT 07/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0731126.pdf> | 01-184 |
| S083 | primary | CT 06/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0631126.pdf> | 01-185 |
| S084 | primary | CT 52/2018 with 51/2018 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-52-central-tax-english-new.pdf> | 01-189 |
| S085 | primary | CT 15/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf> | 01-190 |
| S086 | primary | CT 35/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-35-central-tax-english-2021.pdf> | 01-193 |
| S087 | primary | GSTN inward manual | <https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm> | 01-196 |
| S088 | primary | GSTN 3B manual | <https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm> | 01-197, 01-403 |
| S089 | primary | CT 34/2023 | <https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-34-2023.pdf> | 01-201 |
| S090 | primary | CBIC 167/23/2021 | <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-167-2021-gst.pdf> | 01-202 |
| S091 | primary | Haryana AAAR Subway case facts | <https://gstcouncil.gov.in/sites/default/files/2024-10/subway_systems_india_private_limited_03_1.pdf> | 01-203 |
| S092 | secondary | ICAI registration handbook | <https://www.tgct.gov.in/tgportal/GST/GstHandbook/Handbook_on_Registration_under_GST_November%283rd%29_2025_Edition.pdf> | 01-204, 01-205 |
| S093 | primary | Government e-invoice FAQ | <https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf> | 01-206, 01-327, 01-328, 01-329 |
| S094 | primary | CT 49/2019 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-49-central-tax-english-2019.pdf> | 01-219 |
| S095 | primary | CT 75/2019 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-75-central-tax-english-2019.pdf> | 01-220 |
| S096 | primary | CT 30/2020 period relief | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-30-central-tax-english-2020.pdf> | 01-221 |
| S097 | primary | CT 27/2021 affected periods | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-27-central-tax-english-2021.pdf> | 01-223 |
| S098 | primary | CT 40/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf> | 01-224 |
| S099 | primary | CT 19/2022 | <https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf> | 01-225, 01-342 |
| S100 | primary | CBIC 172/04/2022 | <https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf> | 01-233 |
| S101 | primary | CT 19/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-19-central-tax-english-2021.pdf> | 01-243 |
| S102 | primary | CT 20/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-20-central-tax-english-2021.pdf> | 01-244 |
| S103 | primary | CT 21/2021 FY scope | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-21-central-tax-english-2021.pdf> | 01-245 |
| S104 | primary | CT 22/2021 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-22-central-tax-english-2021.pdf> | 01-246 |
| S105 | primary | CT 23/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-23-2024.pdf> | 01-247 |
| S106 | primary | CT 07/2023 FY scope | <https://gstcouncil.gov.in/sites/default/files/2024-05/07_eng.pdf> | 01-248 |
| S107 | primary | CT 08/2025 | <https://gstcouncil.gov.in/sites/default/files/2025-01/ct-08-2025.pdf> | 01-249 |
| S108 | primary | CT 13/2017 | <https://www.gstcouncil.gov.in/sites/default/files/2024-04/notfctn-13-central-tax-english.pdf> | 01-250 |
| S109 | secondary | Finance Act 2022 via ICAI | <https://tgct.gov.in/tgportal/GST/GstHandbook/GST_Late_Fee_and_Penalties_%28Dec%2025%29.pdf> | 01-251 |
| S110 | primary | Council January portal bulletin | <https://www.gstcouncil.gov.in/sites/default/files/2026-02/newsletter_january_issue.pdf> | 01-254, 01-255 |
| S111 | primary | Council March portal bulletin | <https://www.gstcouncil.gov.in/sites/default/files/2026-04/newsletter-march-2026.pdf> | 01-256, 01-287 |
| S112 | primary | CT 01/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN01170626.pdf> | 01-257 |
| S113 | primary | GSTN IMS advisory 23 Sep | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf> | 01-259, 01-260, 01-261 |
| S114 | primary | GST Council November bulletin | <https://www.gstcouncil.gov.in/sites/default/files/2025-12/newsletter_november_2025.pdf> | 01-262, 01-263 |
| S115 | primary | GSTN implementation examples | <https://cgstcustvmzone.gov.in/returns-advisory-to-file-pending-returns-before-expiry-of-three-years-3/> | 01-264 |
| S116 | primary | CT 14/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-14-2024-11072024.pdf> | 01-265 |
| S117 | primary | CT 01/2025 | <https://gstcouncil.gov.in/sites/default/files/2025-01/01-2025-ct-eng.pdf> | 01-266 |
| S118 | primary | CT 02/2025 | <https://gstcouncil.gov.in/sites/default/files/2025-01/02-2025-ct-eng.pdf> | 01-267 |
| S119 | primary | GST TDS SOP with CT 50/2018 | <https://cbic-gst.gov.in/pdf/SOP-TDS-AS-ON-18-February-2019.pdf> | 01-268 |
| S120 | primary | CTR 07/2025 via Council | <https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf> | 01-269 |
| S121 | primary | Cess 01/2022 | <https://egazette.gov.in/WriteReadData/2022/236790.pdf> | 01-270 |
| S122 | primary | Cess Rate 02/2025 | <https://gst.karnataka.gov.in/Documents/General/CSR0218925.pdf> | 01-271 |
| S123 | primary | ITR 19/2025 | <https://egazette.gov.in/WriteReadData/2025/268978.pdf> | 01-272 |
| S124 | primary | Government FAQ 2 Q6 and 56th transition | <https://gstkarnataka.gov.in/media/pdf/notifications/public-notices/2025-09-03_FAQ_2_on_56th_GST_Council_Meeting_Reforms_20250917_091649.pdf> | 01-273 |
| S125 | primary | 56th Council FAQ | <https://gstcouncil.gov.in/sites/default/files/2025-09/faq_0.pdf> | 01-274 |
| S126 | primary | CBIC schedule 9963 | <https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html> | 01-275, 01-276 |
| S127 | primary | 57th Council release | <https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf> | 01-277, 01-317, 01-363 |
| S128 | primary | ITR 06/2026 item 7(i) | <https://egazette.gov.in/WriteReadData/2026/277456.pdf> | 01-278, 01-279 |
| S129 | primary | CTR 06/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0631126.pdf> | 01-280 |
| S130 | primary | CTR 09/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0931126.pdf> | 01-281 |
| S131 | primary | CTR 04/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0431126.pdf> | 01-282 |
| S132 | primary | CTR 02/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0231126.pdf> | 01-283 |
| S133 | primary | CTR 03/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0331126.pdf> | 01-284 |
| S134 | primary | West Bengal TC 01/2026 on 02/2026 | <https://comtax.wb.gov.in/GST/GST_Trade_Circulars/WBGST_TC_01_2026_20260525.pdf> | 01-285 |
| S135 | secondary | Taxmann 22 Dec 2026 | <https://www.taxmann.com/post/blog/e-way-bill-limit> | 01-286 |
| S136 | primary | CT 03/2026 | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf> | 01-288 |
| S137 | primary | CT 08/2026 r20(5),(6) | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN08261126.pdf> | 01-291 |
| S138 | primary | CT 04/2026 GSR 918(E) | <https://egazette.gov.in/WriteReadData/2026/277451.pdf> | 01-309, 01-311, 01-312, 01-410 |
| S139 | primary | GSTN announcement via CGST zone | <https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/> | 01-310 |
| S140 | primary | GSTN 4 Nov 2026 proposal | <https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf> | 01-313 |
| S141 | primary | GST Council registration flyer | <https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Registration_under_GST_Law_new.pdf> | 01-318, 01-319, 01-320, 01-408, 01-409 |
| S142 | primary | CT 18/2025 r9A | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN18031025.pdf> | 01-322, 01-323 |
| S143 | primary | CT 72/2020 | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-72-central-tax-english-2020.pdf> | 01-325 |
| S144 | primary | Gujarat State Tax September advisory | <https://commercialtax.gujarat.gov.in/vatwebsite/download/cir_noti/GST_Corner/GST_Menu/GST_Updates/2023/GST%20Updates%20Legal-35%2C%2012%20October%2C%202023.pdf> | 01-330 |
| S145 | primary | GSTN 5 November 2024 | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf> | 01-331 |
| S146 | official-vendor | IRIS mandatory JSON header | <https://einvoice6.gst.gov.in/content/notified-e-invoice-schema/> | 01-332, 01-333, 01-334, 01-335 |
| S147 | primary | CBIC 201/13/2023 | <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-no-13-2023.pdf> | 01-336 |
| S148 | primary | CBIC 211/5/2024 | <https://goaprintingpress.gov.in/downloads/2425/2425-17-SII-EOG-2.pdf> | 01-338, 01-339 |
| S149 | primary | CBIC 253/10/2025 | <https://gst.karnataka.gov.in/Documents/CIRCULARS/CCIRRCULAR253031025.pdf> | 01-340 |
| S150 | primary | CBIC 251/08/2025 via Council | <https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf> | 01-341 |
| S151 | primary | GSTN GSTR-7 advisory | <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760514457_373%20Invoice-wise%20Reporting%20Functionality%20in%20Form%20GSTR-7%20on%20portal-reg.pdf> | 01-345 |
| S152 | primary | GSTN IMS FAQ | <https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf> | 01-349 |
| S153 | primary | CT 76/2018 affected months | <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-76-central-tax-english-2018.pdf> | 01-352, 01-353 |
| S154 | primary | CT 04/2018 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notification-4-2018-central_tax-english.pdf> | 01-354 |
| S155 | primary | ITR 15/2025 serial 26 | <https://egazette.gov.in/WriteReadData/2025/266220.pdf> | 01-355, 01-356 |
| S156 | primary | ITR 10/2025 | <https://gst.karnataka.gov.in/Documents/General/ITR1018925.pdf> | 01-357 |
| S157 | primary | CT 05/2026 corrigenda | <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTNCORRI231126.pdf> | 01-362 |
| S158 | secondary | BUSY intra-State table | <https://busy.in/gst/state-wise-threshold-limits-for-e-way-bills/> | 01-377, 01-378, 01-379, 01-380 |
| S159 | primary | CTR 06/2024 | <https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-06-2024.pdf> | 01-381 |
| S160 | primary | CTR 05/2022 5AA | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/05_2022-ctr-eng_1.pdf> | 01-382, 01-384 |
| S161 | primary | CTR 15/2022 | <https://www.gstcouncil.gov.in/sites/default/files/2024-05/15_2022-ctr-eng.pdf> | 01-383 |
| S162 | primary | GST Council minutes, item before 3(xii) | <https://gstcouncil.gov.in/node/5511> | 01-387 |
| S163 | primary | CT 16/2017 per CBIC 8/8/2017 | <https://gstcouncil.gov.in/sites/default/files/2024-06/final_master_circular_lut_bond_04102017.pdf> | 01-405, 01-406, 01-407 |
| S164 | primary | NIC EWB API prerequisites | <https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html> | 01-411 |
| S165 | primary | NIC EWB API onboarding | <https://docs.ewaybillgst.gov.in/apidocs/on-boarding-process.html> | 01-412 |
| S166 | primary | NIC v1.03 authentication | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html> | 01-413 |
| S167 | primary | NIC master codes | <https://docs.ewaybillgst.gov.in/apidocs/master-codes-list.html> | 01-419 |
| S168 | primary | NIC v1.03 Part B | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/vehicle-number-update.html> | 01-420 |
| S169 | primary | NIC v1.03 retrieval | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/get-eway-bill-details.html> | 01-421 |
| S170 | primary | NIC v1.03 cancellation | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/cancel-eway-bill.html> | 01-422 |
| S171 | primary | NIC v1.03 extension | <https://docs.ewaybillgst.gov.in/apidocs/version1.03/extend-validity.html> | 01-423 |
| S172 | primary | NIC interoperability update | <https://docs.ewaybillgst.gov.in/Documents/Enhancement_of_Interoperable_EWB_Services.pdf> | 01-424, 01-427 |
| S173 | primary | NIC developer homepage | <https://docs.ewaybillgst.gov.in/apidocs/> | 01-425 |
| S174 | primary | NIC portal index | <https://ewaybillgst.gov.in/> | 01-426 |

[S001]: <https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-9-central-tax-english.pdf>
[S002]: <https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf>
[S003]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-10-central-tax-english-2019.pdf>
[S004]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2019.pdf>
[S005]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/download_2024-05-17t161230.215.pdf>
[S006]: <https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf>
[S007]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-84-central-tax-english-2020.pdf>
[S008]: <https://tutorial.gst.gov.in/userguide/returns/FAQs_change_profile.htm>
[S009]: <https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719>
[S010]: <https://egazette.gov.in/WriteReadData/2025/266211.pdf>
[S011]: <https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf>
[S012]: <https://gstcouncil.gov.in/sites/default/files/2025-01/ctr05-2025.pdf>
[S013]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf>
[S014]: <https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf>
[S015]: <https://gst.karnataka.gov.in/latestupdates/GSTFAQ28325.pdf>
[S016]: <https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf>
[S017]: <https://tgct.gov.in/tgportal/Docs/Notifications/TGST/GST%20Act%28s%29%20and%20Rule%28s%29-Bare%20Law%20%28November%2C%202025%29%20with%20cover%20page%20complete.pdf>
[S018]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf>
[S019]: <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf>
[S020]: <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf>
[S021]: <https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf>
[S022]: <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf>
[S023]: <https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content>
[S024]: <https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-09-2024.pdf>
[S025]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf>
[S026]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-61-central-tax-english-2020.pdf>
[S027]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf>
[S028]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-73-central-tax-english-2020.pdf>
[S029]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-88-central-tax-english-2020.pdf>
[S030]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-05-central-tax-english-2021.pdf>
[S031]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-23-central-tax-english-2021.pdf>
[S032]: <https://gstcouncil.gov.in/sites/default/files/2024-05/nn_01_2022_english.pdf>
[S033]: <https://gstcouncil.gov.in/sites/default/files/2024-05/17-2022-ct-eng_1_1.pdf>
[S034]: <https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf>
[S035]: <https://tutorial.gst.gov.in/downloads/news/pamphlet_e_invoice_overview_updated_on_17_08_2023_approved_final.pdf>
[S036]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2020.pdf>
[S037]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-71-central-tax-english-2020.pdf>
[S038]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-89-central-tax-english-2020.pdf>
[S039]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-06-central-tax-english-2021.pdf>
[S040]: <https://gstcouncil.gov.in/sites/default/files/2024-06/circular_refund_146.pdf>
[S041]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-60-central-tax-english-2020.pdf>
[S042]: <https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf>
[S043]: <https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf>
[S044]: <https://einvoice6.gst.gov.in/content/kb/authentication/>
[S045]: <https://einvoice6.gst.gov.in/content/kb/generate-irn/>
[S046]: <https://einvoice6.gst.gov.in/content/kb/get-by-irn/>
[S047]: <https://einvoice6.gst.gov.in/content/kb/cancel-irn/>
[S048]: <https://einvoice6.gst.gov.in/content/release-notes/>
[S049]: <https://docs.ewaybillgst.gov.in/Documents/RSP.pdf>
[S050]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notification-15-2018-central_tax-english.pdf>
[S051]: <https://docs.ewaybillgst.gov.in/html/faq_new.html>
[S052]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf>
[S053]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/generate-eway-bill.html>
[S054]: <https://docs.ewaybillgst.gov.in/apidocs/release-notes.html>
[S055]: <https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf>
[S056]: <https://docs.ewaybillgst.gov.in/Documents/eWaybill_hold_Advisory.pdf>
[S057]: <https://docs.ewaybillgst.gov.in/Documents/ewb_metrorail_advisory.pdf>
[S058]: <https://comtax.wb.gov.in/GST/GST_Notifications/Notification%20No.%2013_2018_C.T._.06.2018_E-way%20bill%20_Intra-State_limit%201%20lac.pdf>
[S059]: <https://comtax.wb.gov.in/GST/GST_Notifications/Notification%20No.14%20_2018_C.T._12.07.2018_E-way%20bill%20_Intra-State_Job%20work.pdf>
[S060]: <https://docs.ewaybillgst.gov.in/Documents/API_features.pdf>
[S061]: <https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm>
[S062]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-82-central-tax-english-2020.pdf>
[S063]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-85-central-tax-english-2020.pdf>
[S064]: <https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm>
[S065]: <https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf>
[S066]: <https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm>
[S067]: <https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf>
[S068]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760597577_326%20Attention%20%E2%80%93%20Hard%20-%20Locking%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf>
[S069]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf>
[S070]: <https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf>
[S071]: <https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf>
[S072]: <https://www.gstcouncil.gov.in/sites/default/files/2025-11/october_issue_0.pdf>
[S073]: <https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf>
[S074]: <https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf>
[S075]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596541_353%20Barring%20of%20GST%20Return%20on%20expiry%20of%20three%20years.pdf>
[S076]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-30-central-tax-english-2021.pdf>
[S077]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN1519092025.pdf>
[S078]: <https://gstcouncil.gov.in/sites/default/files/2024-09/16-2024-ct-eng.pdf>
[S079]: <https://gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf>
[S080]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-50-central-tax-english.pdf>
[S081]: <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-25-2024.pdf>
[S082]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0731126.pdf>
[S083]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0631126.pdf>
[S084]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-52-central-tax-english-new.pdf>
[S085]: <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf>
[S086]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-35-central-tax-english-2021.pdf>
[S087]: <https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm>
[S088]: <https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm>
[S089]: <https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-34-2023.pdf>
[S090]: <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-167-2021-gst.pdf>
[S091]: <https://gstcouncil.gov.in/sites/default/files/2024-10/subway_systems_india_private_limited_03_1.pdf>
[S092]: <https://www.tgct.gov.in/tgportal/GST/GstHandbook/Handbook_on_Registration_under_GST_November%283rd%29_2025_Edition.pdf>
[S093]: <https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf>
[S094]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-49-central-tax-english-2019.pdf>
[S095]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-75-central-tax-english-2019.pdf>
[S096]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-30-central-tax-english-2020.pdf>
[S097]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-27-central-tax-english-2021.pdf>
[S098]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf>
[S099]: <https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf>
[S100]: <https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf>
[S101]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-19-central-tax-english-2021.pdf>
[S102]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-20-central-tax-english-2021.pdf>
[S103]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-21-central-tax-english-2021.pdf>
[S104]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-22-central-tax-english-2021.pdf>
[S105]: <https://gstcouncil.gov.in/sites/default/files/2024-10/ct-23-2024.pdf>
[S106]: <https://gstcouncil.gov.in/sites/default/files/2024-05/07_eng.pdf>
[S107]: <https://gstcouncil.gov.in/sites/default/files/2025-01/ct-08-2025.pdf>
[S108]: <https://www.gstcouncil.gov.in/sites/default/files/2024-04/notfctn-13-central-tax-english.pdf>
[S109]: <https://tgct.gov.in/tgportal/GST/GstHandbook/GST_Late_Fee_and_Penalties_%28Dec%2025%29.pdf>
[S110]: <https://www.gstcouncil.gov.in/sites/default/files/2026-02/newsletter_january_issue.pdf>
[S111]: <https://www.gstcouncil.gov.in/sites/default/files/2026-04/newsletter-march-2026.pdf>
[S112]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN01170626.pdf>
[S113]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf>
[S114]: <https://www.gstcouncil.gov.in/sites/default/files/2025-12/newsletter_november_2025.pdf>
[S115]: <https://cgstcustvmzone.gov.in/returns-advisory-to-file-pending-returns-before-expiry-of-three-years-3/>
[S116]: <https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-14-2024-11072024.pdf>
[S117]: <https://gstcouncil.gov.in/sites/default/files/2025-01/01-2025-ct-eng.pdf>
[S118]: <https://gstcouncil.gov.in/sites/default/files/2025-01/02-2025-ct-eng.pdf>
[S119]: <https://cbic-gst.gov.in/pdf/SOP-TDS-AS-ON-18-February-2019.pdf>
[S120]: <https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf>
[S121]: <https://egazette.gov.in/WriteReadData/2022/236790.pdf>
[S122]: <https://gst.karnataka.gov.in/Documents/General/CSR0218925.pdf>
[S123]: <https://egazette.gov.in/WriteReadData/2025/268978.pdf>
[S124]: <https://gstkarnataka.gov.in/media/pdf/notifications/public-notices/2025-09-03_FAQ_2_on_56th_GST_Council_Meeting_Reforms_20250917_091649.pdf>
[S125]: <https://gstcouncil.gov.in/sites/default/files/2025-09/faq_0.pdf>
[S126]: <https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html>
[S127]: <https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf>
[S128]: <https://egazette.gov.in/WriteReadData/2026/277456.pdf>
[S129]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0631126.pdf>
[S130]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0931126.pdf>
[S131]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0431126.pdf>
[S132]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0231126.pdf>
[S133]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0331126.pdf>
[S134]: <https://comtax.wb.gov.in/GST/GST_Trade_Circulars/WBGST_TC_01_2026_20260525.pdf>
[S135]: <https://www.taxmann.com/post/blog/e-way-bill-limit>
[S136]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf>
[S137]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN08261126.pdf>
[S138]: <https://egazette.gov.in/WriteReadData/2026/277451.pdf>
[S139]: <https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/>
[S140]: <https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf>
[S141]: <https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Registration_under_GST_Law_new.pdf>
[S142]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN18031025.pdf>
[S143]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-72-central-tax-english-2020.pdf>
[S144]: <https://commercialtax.gujarat.gov.in/vatwebsite/download/cir_noti/GST_Corner/GST_Menu/GST_Updates/2023/GST%20Updates%20Legal-35%2C%2012%20October%2C%202023.pdf>
[S145]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf>
[S146]: <https://einvoice6.gst.gov.in/content/notified-e-invoice-schema/>
[S147]: <https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-no-13-2023.pdf>
[S148]: <https://goaprintingpress.gov.in/downloads/2425/2425-17-SII-EOG-2.pdf>
[S149]: <https://gst.karnataka.gov.in/Documents/CIRCULARS/CCIRRCULAR253031025.pdf>
[S150]: <https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf>
[S151]: <https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760514457_373%20Invoice-wise%20Reporting%20Functionality%20in%20Form%20GSTR-7%20on%20portal-reg.pdf>
[S152]: <https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf>
[S153]: <https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-76-central-tax-english-2018.pdf>
[S154]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/notification-4-2018-central_tax-english.pdf>
[S155]: <https://egazette.gov.in/WriteReadData/2025/266220.pdf>
[S156]: <https://gst.karnataka.gov.in/Documents/General/ITR1018925.pdf>
[S157]: <https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTNCORRI231126.pdf>
[S158]: <https://busy.in/gst/state-wise-threshold-limits-for-e-way-bills/>
[S159]: <https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-06-2024.pdf>
[S160]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/05_2022-ctr-eng_1.pdf>
[S161]: <https://www.gstcouncil.gov.in/sites/default/files/2024-05/15_2022-ctr-eng.pdf>
[S162]: <https://gstcouncil.gov.in/node/5511>
[S163]: <https://gstcouncil.gov.in/sites/default/files/2024-06/final_master_circular_lut_bond_04102017.pdf>
[S164]: <https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html>
[S165]: <https://docs.ewaybillgst.gov.in/apidocs/on-boarding-process.html>
[S166]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/authenticationV1.03.html>
[S167]: <https://docs.ewaybillgst.gov.in/apidocs/master-codes-list.html>
[S168]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/vehicle-number-update.html>
[S169]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/get-eway-bill-details.html>
[S170]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/cancel-eway-bill.html>
[S171]: <https://docs.ewaybillgst.gov.in/apidocs/version1.03/extend-validity.html>
[S172]: <https://docs.ewaybillgst.gov.in/Documents/Enhancement_of_Interoperable_EWB_Services.pdf>
[S173]: <https://docs.ewaybillgst.gov.in/apidocs/>
[S174]: <https://ewaybillgst.gov.in/>
