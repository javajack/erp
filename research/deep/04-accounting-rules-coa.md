# Indian SME accounting rules and chart of accounts

## Summary

- Research cut-off **26 December 2026**. Select an entity, reporting framework and tax period before choosing a template. Apply a separate registration and branch dimension to each transaction. [04-001, 04-013, 04-142, 04-240–256]
- Companies use accrual and double entry under §128. LLPs can keep cash or accrual double-entry books under §34. The regular method under income-tax §276 is a separate computation decision. [04-001, 04-013, 04-122–124]
- ICAI’s phase II covers all entities in scope of its two guidance notes for periods starting from 1 April 2026. Preserve separate contribution, remuneration, interest, withdrawal and profit movements. [04-018–019, 04-151–154, 04-204–208, 04-298–299]
- Separate deed entitlement, book expense, profit distribution, tax deduction limit and withholding. Applying one test to all five risks misstatement. [04-008–012, 04-125–137]
- Use the November 2026 CGST text for post-sale discounts. Require a credit note and evidence of attributable credit reversal before reducing taxable value. [04-257–264]
- Preserve invoice, payment, performance and tax dates independently. A customer advance can precede revenue and a contract asset can precede a receivable. [04-108–114, 04-273–279, 04-302]
- **2027** requires a separate reporting version for Ind AS 118 with retrospective presentation. [04-044–050, 04-293–294]
- The proposed library below has **322 ledger rows, 22 industry overlays and 163 event patterns**. Enable only applicable subsets. External stock, payroll and operating systems supply accounting events.

## Findings

### Reading the evidence

[Machine ledger](claims/04-accounting-rules-coa.jsonl) contains the claim, value or textual evidence anchor, date, URL, source class, verbatim extract and confidence. Ranges inherit the 04 prefix. The source register below indexes the claims. A null date means **UNVERIFIED** commencement or no dated rule on the cited page. A consolidation date, web update and effective date have different meanings. High confidence means direct textual support for the scoped claim. Medium indicates explanatory, historical, extracted or version-sensitive evidence. No assertion of exhaustive legal currency beyond the cited texts.

The company compilation is dated 1 September 2026 and the CGST consolidation 1 November 2026. [04-295, 04-257] The standards below use ICAI’s linked 2025–26 collections. Where December amendments could not be independently excluded, validate the applicable version before release. Links beside rules document the basis for design. **All proposed account names, routing, normal balances, journals, examples, product controls and industry choices are design decisions.** A cited standard supports a principle, without prescribing these ledger names or entries.

### Entity selection and method of accounting

| Profile | Evidence and boundary | Proposed book and close policy |
|---|---|---|
| Sole proprietor | ICAI includes proprietorships and owner movement disclosures. [04-149, 04-151–154] | One owner capital account, separate drawings and business-funded personal amounts. Transfer annual surplus to capital. Keep personal tax outside operating expense. |
| HUF | HUF appears separately in the ICAI scope. [04-150, 04-201] | Separate family book, family capital, withdrawal approvals, member loan schedule and Karta authorisation. No automatic division into partner shares. |
| Partnership firm | Partnership Act §13 contractual defaults and ICAI partner P&L rows. [04-008–012, 04-204–205] | Fixed capital plus current per partner or a fluctuating capital with equivalent movement detail. Accrue deed-based charges before distributing residual result. |
| LLP | §23 and First Schedule default rules if agreement silent. §34 permits cash or accrual double entry. Prepare Statement of Account and Solvency within six months of financial year end. [04-013–017, 04-206–208] | Store agreed versus introduced contribution, current account per partner, withdrawals, interest, remuneration, allocations and signature workflow. Never infer the filing deadline from the preparation window. |
| Private limited | Company books, share premium and reporting rules. [04-001–003, 04-007, 04-025–028] | Capital by class, applications awaiting allotment, premium, reserves, retained earnings. Review founder loans and related-party balances separately. |
| One Person Company | §2(40) permits omission of cash flow statement for an OPC. Accrual still applies. [04-001, 04-004] | Enable the company capital model even with one holder. No owner drawings shortcut. |
| Public limited | Same §128 baseline. MCA roadmap considers listing and group status. [04-001, 04-251–256] | Maintain security classes, movements, options, dividend and consolidation identifiers. Select framework independently of the public label. |
| Section 8 company | §8 includes use of profits for objects and prohibition of member dividends. [04-005–006] | Company book plus restricted programme, object and grant dimensions. Block shareholder distributions. |
| Trust | Private and public trusts appear in guidance subject to specific prescribed formats. [04-201, 04-203] | Corpus, general, designated and donor-restricted funds, with restriction, spend approval, permitted investment and unspent balances per instrument. |
| Society | Registered societies are listed subject to overrides. Teaching material distinguishes receipts and payments from income and expenditure. [04-155–157, 04-201–202] | Membership dues, subscription advances, project funds, arrears, cash summary and accrual statements from shared references. |
| Co-operative society | Multi-state §63 and amendment evidence below. State-specific application **UNVERIFIED**. [04-020–022, 04-283–286] | Branch on governing statute. Separate member shares, deposits, patronage accounts, reserves and education contribution. Require legal review of redeemability. |
| Foreign company branch | §§381 and 384(3) cover financial statements and specified India books at principal place. RBI lists software development among BO activities. [04-024, 04-209–210] | India sub-book, head-office current, allocation evidence, permitted revenue, remittance clearing, base-currency translation. |
| Foreign liaison office | RBI lists communication role and older direction disallows income in India. Multiple BOs or LOs use combined AAC. [04-023, 04-287–288] | Default to head-office funding and expenses only, block customer billing, keep approval, funding and annual certificate evidence. |

**Cash decision.** Apply three gates in order. First enforce the governing statute or regulator. Then choose the financial reporting rules including accrual assumptions. Finally compute the tax bridge. The 2025 Income-tax Act generally commenced on 1 April 2026. Under §276(1) the business/profession and other-sources heads follow a regularly used cash or mercantile method subject to §276(2) notified standards. [04-051, 04-122–124, 04-300] Do not infer that every proprietor, HUF, partnership, nonprofit, co-operative or foreign office may publish cash statements. The specific method permission for each outside the company and LLP evidence is **UNVERIFIED**. Capture authority and period before enabling cash books. For an approved cash view, hold unpaid invoices in an open-item register, release eligible income and expense proportionally on settlement, and record a bridge to accrual. Preserve separate tax clocks, asset treatment, transfers and advance classification.

**Partner calculation sequence**

1. Version the agreement and partner roster. Absent contractual variation, §13 defaults to no remuneration, equal profits and losses, capital interest only from profits where entitled, and 6% annual interest on qualifying business advances beyond agreed capital. LLP defaults include equal capital and profit participation and no remuneration for management. [04-008–012, 04-015–017]
2. Reconcile opening + introductions + remuneration + interest + signed share of result − withdrawals = closing. Report profit share in both percent and amount. Keep capital interest in finance costs and partner remuneration separate before tax in the relevant ICAI presentation. [04-151–154, 04-204–208, 04-298–299]
3. Compute tax add-backs separately under §35(e). Test working status, applicable deed, authorisation dates and exceptions. Aggregate working-partner remuneration limit for book profit B is max(₹300,000, 90% × min(max(B,0),₹600,000)) + 60% × max(B−₹600,000,0). Partner interest deduction ceiling is 12% simple annually subject to statutory qualifications. [04-125–130] Example for supplied tax book profit ₹1,000,000 gives ₹540,000 + ₹240,000 = ₹780,000. A loss gives ₹300,000 before eligibility and actual expense limits. Compute B from Chapter IV-D profit and add back deducted partner remuneration. Record evidence that each working partner is an individual actively conducting the business or profession. [04-368–369]
4. §393(3) table 7 covers salary, remuneration, commission, bonus and interest including capital credits. Department guidance applies 10% to the whole covered aggregate once above ₹20,000 per partner in the tax year and gives 20% without PAN. Examples assuming ordinary rate and no further covered amounts yield ₹0 on ₹20,000 and ₹2,500 on ₹25,000. See timing conflict below. [04-131–137]
5. For multi-state co-operatives maintain distinct bases for minimum 25% reserve, minimum 10% unforeseen-loss reserve and 1% education credit. Amended §63A describes an annual amount for three preceding profitable financial years of min(₹1 crore, 1% of net profits). Keep activation pending commencement and jurisdiction checks. [04-020–022, 04-283–286]

### Framework gates and reporting formats

| Question | Evidence | Proposed control |
|---|---|---|
| General Ind AS roadmap | MCA roadmap outside specialist sectors places ₹500 crore net worth and above in the 2016 phase and includes otherwise uncovered listed/listing and unlisted ₹250 crore to below ₹500 crore cases in 2017. Group links, SME exchange exception and continuing election matter. [04-251–256] | Pre-screen only. Obtain current notified applicability, previous elections, group graph and industry clearance before choosing Division II. |
| SMC company using AS | ICAI appendix summarises Rules 2021 clause 2(e). Check unlisted status and no listing process, excluded financial businesses, preceding turnover excluding other income ≤₹250 crore, peak borrowing including deposits ≤₹50 crore and holding/subsidiary exclusion. [04-240–245] | Capture previous-year maximum inclusive of public deposits and explicit eligibility. No relaxation by turnover alone. |
| Non-company accounting MSME | Similar preceding-year ₹250 crore and ₹50 crore limits plus exclusions and group conditions. Two consecutive years before relief on entering from outside. AS 18/28 relief has additional ₹50 crore turnover, ₹10 crore borrowing and linkage tests. AS 22 relief retains current tax requirements. [04-240–242, 04-244, 04-246–250] | Keep a dated relief election per standard. Keep vendor micro/small classification and format rollout independent. |
| ICAI guidance scope | 31 March 2026 announcement phases in turnover **above** ₹5 crore for periods beginning from 1 April 2025 and all covered from 1 April 2026. Specific authority formats take priority. [04-018–019, 04-199–203] | At exactly ₹5 crore phase I turnover test fails. Select the LLP or non-corporate format independently of relief. |

**Schedule III presentation crosswalk.** This is a build checklist for ordinary company accounts, with mappings subject to legal form, measurement, materiality and maturity. Use the consolidated [Schedule III in the Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) for face and notes. [04-025–043, 04-212–227, 04-291–292]

| Section | Division I / AS | Division II / Ind AS |
|---|---|---|
| Capital | Share capital, reserves and surplus, warrants, applications pending allotment | Equity share capital, other equity, movements in equity, instrument classification review |
| Non-current assets | PPE, intangible assets, CWIP, intangibles under development, investments, net DTA, long-term loans and advances, other | Separate investment property, goodwill and applicable biological assets. Financial asset split for investments, receivables, loans and other. Keep development, PPE, deferred tax and residual assets distinct. |
| Current assets | Investments, inventories, trade debtors, cash equivalents, short advances and other | Inventory, financial assets with separate bank balances beyond cash equivalents, loans, investments, receivables and other, net current tax and other current assets |
| Liabilities | Long and short borrowing, deferred tax, long-term other liabilities, trade payables, short and long provisions, other current | Current and non-current financial liabilities including lease debt, borrowing, trade and other financial dues. Provisions and other liabilities, deferred and current tax separately. |
| Performance | Operations, other income, materials consumed, stock purchases, changes in finished goods, trading goods and WIP, employees, finance, depreciation and amortisation, other costs, tax and net result | Preserve same nature analysis plus OCI and equity movement bridge. Split discontinued results and tax, separate reclassifiable OCI, calculate total comprehensive income and basic/diluted EPS. [04-389–392] |
| Owner format outside company schedule | Owners’ contribution and current balances, reserve detail, partner remuneration and interest [04-151–154, 04-204–205] | Separate LLP agreed contribution and current note [04-206–208]. Do not force either owner format into company share capital. |

For reporting, compute current status using the operating cycle and other tests including 12-month realisation. Use 12 months if cycle cannot be identified. Store due and transaction dates, disputed status, risk classification, micro/small supplier status at transaction, billing status, project ageing and note links. Preserve transaction-date fallback and separate unbilled dues. [04-028–033, 04-215–221] Suggested receivable buckets are under six months, six to twelve months, one to two, two to three and over three years. Combine first two for payable and CWIP views, preserving exact dates for boundary review. Round display only. Below ₹100 crore total income use hundreds, thousands, lakhs or millions, at or above use lakhs, millions or crores, including decimal presentations. [04-212–214]

### Accounting standards that change journal generation

| Issue | AS book | Ind AS book | Design consequence |
|---|---|---|---|
| Sale, service and agency | AS 9 significant risks and rewards, collection expectation, proportionate completion or completed service and net agency commission [04-058–060, 04-085, 04-301] | Ind AS 115 transfer per obligation, normally relative standalone price allocation, agent fee [04-108–109, 04-115] | Separate acceptance from invoicing. Require principal/agent assessment for each channel. |
| Projects and subscriptions | AS 7 reliable construction outcome by stage, expected loss immediately, retentions tracked [04-055–057] | Ind AS 115 ¶35 over time when simultaneous consumption, creation or enhancement of customer-controlled asset, or no alternative use plus enforceable payment right. Reassess progress. [04-110–114, 04-236, 04-302–303] | Require documented test and progress denominator. If ¶35 fails, use point-in-time assessment. For AS 7 unreliable estimates, limit revenue to probable cost recovery and expense incurred costs. Progress payments need not measure performance. [04-372–374, 04-382] |
| Leases | AS 19 finance versus operating. Finance asset and debt at lower fair value or PV minimum payments in ordinary case. Operating generally straight line. [04-072–074, 04-290] | Ind AS 116 ROU and liability at commencement, unpaid payments discounted, interest accretes. Review low-value and short-term election, ≤12 months without purchase option. [04-116–121, 04-306] | Use readily determinable implicit rate or fallback incremental borrowing rate. Retain dates and elections. [04-383–384] |
| PPE | AS 10 directly attributable cost, component depreciation at readiness, derecognise on disposal with proceeds versus carrying amount [04-061–064, 04-289] | Ind AS 16 corresponding component and readiness rules [04-092–093] | Gate on probable benefits and reliable cost. Store component readiness independently of invoice. [04-370–371] |
| Inventory | AS 2 lower cost/NRV, normal capacity, eligible conversion, FIFO or weighted average where applicable, exclude abnormal waste and selling costs [04-052–054, 04-231–232, 04-305] | Ind AS 2 lower cost/NRV, FIFO or weighted average, reversal on NRV recovery [04-086–088] | Record normal capacity and expense unallocated AS 2 overheads. Retain original write-down and quantity. [04-378–379] |
| FX | AS 11 transaction date then generally monetary closing translation [04-065–066] | Ind AS 21 functional currency and monetary closing rate [04-095–096] | Store foreign quantity, rate provenance and base carrying value. Ordinary monetary differences generally go to profit or loss. [04-376–377] |
| Borrowing | AS 16 qualifying costs capitalise until substantially ready and suspend on extended interruption [04-070–071, 04-235] | Ind AS 23 directly attributable capitalisation and extended pauses [04-097–098] | Use project-specific active intervals. |
| Provisions | AS 29 past obligation, probable outflow, reliable best estimate. Generally undiscounted except specified restoration and similar items. [04-080–084, 04-304] | Ind AS 37 legal or constructive obligation, discount material time effects [04-099–101] | Separate estimate revision and discount unwind. AS 29 contingent liability stays outside recognition. [04-375] |
| Taxes | AS 22 timing differences, reasonable certainty, stricter virtual certainty supported by convincing evidence for tax loss cases [04-075–077] | Ind AS 12 temporary differences and probable taxable profit test [04-090–091] | Parallel tax bases and evidence for recoverability. Route tax with underlying item, review exceptions. |
| Development | AS 26 research excluded, technical feasibility one development test [04-078–079] | Ind AS 38 similar phase gate [04-102–103] | Require evidence of feasibility, intent, ability to use or sell, probable benefits, adequate resources and reliably measurable expenditure. [04-393–402] |
| Grants | AS 12 assurance, deferred income option on depreciable asset [04-067–068] | Ind AS 20 assurance [04-094] | Require conditions, timing and approved presentation policy. |
| People | AS 15 short-term undiscounted costs and immediate actuarial result in P&L [04-069, 04-233] | Ind AS 19 defined benefit remeasurements in OCI. Ind AS 102 equity-settled service expense or qualifying asset against equity through vesting [04-104–105, 04-234, 04-307] | Separate payroll, benefit valuation and option tranches. Capture employee grant-date fair value. [04-380] |
| Credit | AS bad-debt model details **UNVERIFIED** | Ind AS 109 ¶5.5.15 lifetime expected losses for covered receivables and ¶5.4.1 effective interest for applicable assets [04-106–107] | Include Ind AS 115 trade receivables without significant financing in lifetime test. [04-381] |

### Tax dates and documents

| Trigger | Verified guard | Proposed evidence fields |
|---|---|---|
| Input GST | §16 invoice or qualifying document, supplier communication, receipt including last instalment, unrestricted credit, tax payment and return conditions. No double benefit on qualifying tax depreciation. [04-139, 04-141, 04-230, 04-265–268] | supplier GSTIN, invoice key, receipt complete date, supplier filing, restriction, payment evidence, return, claimed depreciation |
| Input apportionment | §17 limits mixed use to eligible business and taxable shares including zero-rated supplies. Check personal use, losses, destruction, write-offs, gifts and free samples. [04-385–388] | use split, supply class, quantity, loss cause, original ITC link and blocked-credit reason |
| Non-payment | 180 days from invoice for covered purchases excluding reverse charge, applicable §50 interest, reclaim on payment. §16(4) ordinary credit cut-off earlier of next 30 November and annual return subject to overrides. [04-140, 04-269–272] | eligible share, unpaid amount, due alarm, reversal link, actual supplier payment, reclaim decision |
| Credit and debit | §15(3) recorded invoice discount, revised qualifying later discount, §34 goods returns and undercharge debit notes. Credit note declaration month of issue, capped by earlier of following 30 November and annual return. Check recipient reversal or passed incidence. [04-144, 04-258–264, 04-308] | source invoice list, commercial adjustment, tax delta, return evidence, recipient status, attributable reversal |
| RCM goods | §12(3) earliest receipt, payment or day after 30 days from supplier invoice/equivalent. Payment compares book payment and bank debit. [04-138, 04-273–275] | receipt, document, book payment, bank debit, trigger reason, fallback review |
| RCM services | §13(3) compare payment and applicable invoice test, day after 60 days for supplier issue or actual recipient-issue date where required. Book fallback and foreign associated enterprise earlier entry/payment rule. [04-274, 04-276–279] | issuer role, required invoice, related party, foreign supplier, book entry and payment dates |
| Stock interface | §143 conditional job-work windows of one year for inputs, three years for capital goods with exceptions and possible Commissioner extensions of up to one and two years. Principal keeps accounts. Distinct registrations can create taxable supplies without consideration. [04-142–143, 04-228–229, 04-280, 04-310] | ownership, dispatch and return IDs, exception class, extension order, GSTIN pair, valuation evidence |
| Offset and operator | Exhaust IGST credit first, block central credit to state/UT. §52 operator mechanism uses covered net taxable supplies with notified rate capped at 1%. [04-145, 04-281–282, 04-309] | jurisdiction, tax head, utilisation order, operator receipt responsibility, notified rate version. Ceiling must never seed actual rate. |
| Income tax | Resident table ordinary TDS earlier of credit/payment subject to exceptions. Remitted TDS/TCS is payment on behalf. §394(1) generally takes earlier debit or receipt. Table examples include qualifying scrap at 2% and motor vehicle or notified goods consideration above ₹10 lakh at 1%. [04-361–367] | tax year, rule row, payee identity, amount to date, certificate status, payment evidence, relief approval |

### Announced for 2027

G.S.R. 1068(E) of 16 December 2026 commences **1 April 2027**. Ind AS 118 C1 addresses annual periods beginning then or later and C2 requires retrospective application under Ind AS 8 with relief. Preserve the former presentation and replay comparatives using the new classification. ¶47 categories are operating, investing, financing, income taxes and discontinued operations. Prepare operating result and result before financing and income taxes subject to ¶73. [04-044–050, 04-293–294] Maintain a versioned classification per activity and transaction. Do not rewrite 2026 source journals. Other 2027 changes **UNVERIFIED** beyond the sources checked.

### Product configurations and default structures

TallyPrime supplies Cash and Profit and Loss, with 28 groups split 15 primary and 13 subordinate. The statement and subgroup columns below are independent lists. The last named column identifies actual parentage. [04-158–164]

| Primary | Statement | Subgroup | Parent of subgroup | Evidence |
| --- | --- | --- | --- | --- |
| Branch/Divisions | Balance Sheet | Bank Accounts | Current Assets | 04-311 / 04-312 |
| Capital Account | Balance Sheet | Bank OD A/c | Loans (Liability) | 04-313 / 04-314 |
| Current Assets | Balance Sheet | Cash-in-hand | Current Assets | 04-315 / 04-316 |
| Current Liabilities | Balance Sheet | Deposits (Asset) | Current Assets | 04-317 / 04-318 |
| Direct Expenses | Profit & Loss A/c | Duties & Taxes | Current Liabilities | 04-319 / 04-320 |
| Direct Incomes | Profit & Loss A/c | Loans & Advances (Asset) | Current Assets | 04-321 / 04-322 |
| Fixed Assets | Balance Sheet | Provisions | Current Liabilities | 04-323 / 04-324 |
| Indirect Expenses | Profit & Loss A/c | Reserves & Surplus | Capital Account | 04-325 / 04-326 |
| Indirect Incomes | Profit & Loss A/c | Secured Loans | Loans (Liability) | 04-327 / 04-328 |
| Investments | Balance Sheet | Stock-in-hand | Current Assets | 04-329 / 04-330 |
| Loans (Liability) | Balance Sheet | Sundry Creditors | Current Liabilities | 04-331 / 04-332 |
| Misc. Expenses (ASSET) | Balance Sheet | Sundry Debtors | Current Assets | 04-333 / 04-334 |
| Purchase Accounts | Profit & Loss A/c | Unsecured Loans | Loans (Liability) | 04-335 / 04-336 |
| Sales Accounts | Profit & Loss A/c | — | — | 04-337 |
| Suspense A/c | Balance Sheet | — | — | 04-338 |

| Product | Verified slice | Import policy |
|---|---|---|
| Zoho Books India | Asset types cover other asset, other current, cash, bank, fixed, stock, payment clearing, receivables and deferred tax. Liabilities include other current, credit card, long-term, other liability, overseas tax, AP and deferred tax. Equity, income, other income and expense complete the type list. [04-176–177, 04-341–343] | Preserve type separately from name and settlement status. |
| BUSY | Predefined Sundry Debtors, Sundry Creditors, Expenses and pre-created sale/purchase accounts. [04-178, 04-195–196] | Obtain hierarchy export and retain party relations. |
| Marg ERP | Predefined list, field staff debtor, expenses payable, manufacturer and supplier creditor labels. Default group copy utility. [04-179–184] | Keep purchase, expense and commission roles. Verify manufacturer parent in export. |
| Vyapar | Debtors, Creditors and Bank Accounts are examples already created. [04-185] | Preserve imported cash and party balances separately. |
| ERPNext India | Develop branch India JSON labels asset and liability roots Application/Source of Funds. Includes Receivable debtors, direct and indirect income, stock costs, sales, services, reserves, capital and temporary accounts. [04-186–189, 04-344–353] | Ingest tree, group flags and account category independently. Pin version per import. |
| Odoo India | 20.0 CSV counts **113** base and **285** Schedule III data records by CSV parsing after header, including parents. Separate PoS debtor, SGST and TDS receivable examples. Schedule III has parent links and share capital tag. [04-190–194, 04-339–340] | Use external ID, parent ID, type, tags, reconciliation and non-trade flags. Do not add variant counts together. |

| Setting | Observed behaviour | Proposed control |
|---|---|---|
| Open items | Tally New Ref, Against Ref, On Account [04-171–172] | Allocate multiple references, residuals, advances and ageing with reversible matches. |
| Management reporting | Cost categories support parallel allocations. Budgets by ledger, group and cost centre. Scenarios include optional payments. [04-167, 04-169–170, 04-197] | Each category totals 100% independently. Keep scenario lines out of actuals. |
| Currency and interest | Dated rates, transaction interest tied to bill-wise details and advanced varying rates [04-166, 04-168, 04-198] | Store rates, day count, grace, overdue base and versioned changes. |
| Numbering | Tally automatic, automatic with manual override, manual and multi-user auto [04-165] | Allocate atomically by organisation, registration, period and series, record gaps and overrides. |
| Lock and close | Zoho module locks. Tally changes period with automatic balances, splits retaining copy or imports openings to new company. Split excludes sales/purchase order carry. [04-174–175, 04-356–358] | Freeze dates per book, tax and module. Reopen with reason. For cutover reconcile GL, ageing, advances, stock, instruments and tax controls. |
| Bank | Exact automatic and potential matching including instrument date, party and amount, partial reconciliation. Tally post-dated impact waits for last entry date to reach voucher date. [04-173, 04-354–355, 04-359–360] | Separate maturity, presentation, settlement and bounce. Auto-link only unique approved matches. Keep unmatched bank rows outside GL until approved. |
### Proposed API and MCP contract

| Stage | Required input or result | Failure behaviour |
|---|---|---|
| Resolve | `entity_id`, `book_id`, `framework_version`, `registration_id`, `branch_id`, `source_document_id`, `source_revision`, `event_kind`, `supply_at`, `recognised_at`, `payment_at`, `effective_at` | Return missing evidence or conflicting rule IDs before generating lines. No implicit country, currency, GSTIN or date fallback. |
| Preview | `rule_version`, `account_role`, `account_id`, `counterparty_id`, `open_item_id`, `currency`, `rate_id`, `base_debit`, `base_credit`, `tax_component`, `allocation_set`, `claim_ids`, `evidence_refs` | Show each predicate result, blocked tax amount and unresolved mapping. A proposed AI match has no posting authority. |
| Approve and post | `preview_hash`, `approval_id`, `idempotency_key`, `lock_version`, `series_id`, `period_id` | Recompute on changed master data. Same key and payload return the original voucher. Same key and different payload fail. Allocate number and commit all lines atomically. |
| Correct | `original_voucher_id`, `reason`, `reversal_date`, `replacement_key`, `tax_adjustment_ref` | Reject duplicate reversal or adjustment above remaining balance. Reopen original outstanding only to the amount reversed. |
| Reconcile | `statement_row_id`, `match_group`, `cleared_amount`, `cleared_at`, `settlement_id`, `residual` | Enforce conservation of the statement amount across matches. Route residual and unmatched items for decision. |

Resolve rule precedence explicitly. Apply the jurisdiction and entity guard, choose the reporting and tax versions independently, test document facts, calculate, validate both books and subledgers, then present exceptions. A local template can select an approved analytical child. It cannot override a blocked tax credit, failed performance gate or closed period. [04-108, 04-139, 04-175, 04-201, 04-265–268]

## Master chart of accounts

Proposed starter library. Each row is one selectable posting role. The code identifies the role independent of translated display name. Group accounts are non-posting. Dr and Cr describe normal direction, with contra roles explicitly marked. Do not manufacture assets from debit exceptions or suppress negative balances.

The two right columns are **suggested report destinations** using the crosswalk above. Apply the entity and current/non-current tests at report date and separate unrelated offsets. NC means non-current. Local only means outside the corporate template. The right-of-use (ROU), share, deferred tax, fund, refundable and related-party mappings require instrument and policy review. Never activate both allowance alternatives for one exposure. Use separate cash, bank, party and tax subledgers under the applicable controls. [04-025–043, 04-052, 04-075, 04-090, 04-106, 04-116, 04-204–208, 04-219–227]

For inventory, select either periodic purchases and changes or perpetual cost postings with a reviewed nature bridge to purchases, consumption and changes. Eliminate management recovery lines in that bridge. Do not sum both routes. [04-034–035, 04-219, 04-231]

| Code | Group | Sub-group | Typical ledger | Type | Normal | Schedule III I | Schedule III II |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A001 | Asset | Liquidity | Main till | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A002 | Asset | Liquidity | Petty cash | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A003 | Asset | Liquidity | Undeposited cash | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A004 | Asset | Liquidity | Current bank | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A005 | Asset | Liquidity | Foreign currency demand bank | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A006 | Asset | Liquidity | Qualifying cash equivalent | Asset | Dr | Cash & equivalents | Cash & equivalents |
| A007 | Asset | Restricted deposits | Dividend bank | Asset | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| A008 | Asset | Restricted deposits | Margin deposit | Asset | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| A009 | Asset | Restricted deposits | Restricted term deposit | Asset | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| A010 | Asset | Clearing | Card settlement | Asset | Dr | Other current assets | Other financial assets |
| A011 | Asset | Clearing | UPI settlement | Asset | Dr | Other current assets | Other financial assets |
| A012 | Asset | Clearing | Marketplace settlement | Asset | Dr | Other current assets | Other financial assets |
| A013 | Asset | Clearing | Aggregator settlement | Asset | Dr | Other current assets | Other financial assets |
| A014 | Asset | Clearing | Payment gateway reserve | Asset | Dr | Other current assets | Other financial assets |
| A015 | Asset | Clearing | Cheque in collection | Asset | Dr | Other current assets | Other financial assets |
| A016 | Asset | Clearing | Cash in transit | Asset | Dr | Other current assets | Other financial assets |
| A017 | Asset | Trade | Domestic customers | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A018 | Asset | Trade | Export customers | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A019 | Asset | Trade | Group trade receivables | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A020 | Asset | Trade | Government customers | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A021 | Asset | Trade | Insurer claims billed | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A022 | Asset | Trade | Unconditional retention | Asset | Dr | Trade receivables | Financial assets → trade receivables |
| A023 | Asset | Trade | Doubtful debt allowance | Contra asset | Cr | Trade receivables | Financial assets → trade receivables |
| A024 | Asset | Trade | Expected credit loss allowance | Contra asset | Cr | Trade receivables | Financial assets → trade receivables |
| A025 | Asset | Contract | Unbilled conditional rights | Asset | Dr | Other current assets | Other current assets / separate contract line |
| A026 | Asset | Contract | Conditional retention | Asset | Dr | Other current assets | Other current assets / separate contract line |
| A027 | Asset | Contract | Accrued service revenue | Asset | Dr | Other current assets | Other current assets / separate contract line |
| A028 | Asset | Advances | Stock advances | Asset | Dr | Short-term loans & advances | Other current assets |
| A029 | Asset | Advances | Service advances | Asset | Dr | Short-term loans & advances | Other current assets |
| A030 | Asset | Advances | Travel float | Asset | Dr | Short-term loans & advances | Other current assets |
| A031 | Asset | Advances | Expense advances | Asset | Dr | Short-term loans & advances | Other current assets |
| A032 | Asset | Prepayments | Prepaid insurance | Asset | Dr | Other current assets | Other current assets |
| A033 | Asset | Prepayments | Prepaid rent | Asset | Dr | Other current assets | Other current assets |
| A034 | Asset | Prepayments | Prepaid software | Asset | Dr | Other current assets | Other current assets |
| A035 | Asset | Prepayments | Deferred service costs | Asset | Dr | Other current assets | Other current assets |
| A036 | Asset | Lending | Staff loans | Asset | Dr | Short-term loans & advances | Financial assets → loans |
| A037 | Asset | Lending | Group loans current | Asset | Dr | Short-term loans & advances | Financial assets → loans |
| A038 | Asset | Deposits | Rental security | Asset | Dr | Long-term loans & advances | Other financial assets NC |
| A039 | Asset | Deposits | Utility security | Asset | Dr | Long-term loans & advances | Other financial assets NC |
| A040 | Asset | Deposits | Tender deposit | Asset | Dr | Long-term loans & advances | Other financial assets NC |
| A041 | Asset | Group | Due from affiliates | Asset | Dr | Other current assets | Other financial assets |
| A042 | Asset | Group | Recharge receivable | Asset | Dr | Other current assets | Other financial assets |
| A043 | Asset | Tax credits | Input CGST | Asset | Dr | Other current assets | Other current assets |
| A044 | Asset | Tax credits | Input SGST | Asset | Dr | Other current assets | Other current assets |
| A045 | Asset | Tax credits | Input UTGST | Asset | Dr | Other current assets | Other current assets |
| A046 | Asset | Tax credits | Input IGST | Asset | Dr | Other current assets | Other current assets |
| A047 | Asset | Tax credits | Input cess | Asset | Dr | Other current assets | Other current assets |
| A048 | Asset | Tax credits | Invoice credit pending | Asset | Dr | Other current assets | Other current assets |
| A049 | Asset | Tax credits | RCM tax pending | Asset | Dr | Other current assets | Other current assets |
| A050 | Asset | Tax credits | Reclaimable ITC reversal | Asset | Dr | Other current assets | Other current assets |
| A051 | Asset | Tax credits | GST cash balance | Asset | Dr | Other current assets | Other current assets |
| A052 | Asset | Tax credits | GST refund claim | Asset | Dr | Other current assets | Other current assets |
| A053 | Asset | Tax credits | GST operator TCS receivable | Asset | Dr | Other current assets | Other current assets |
| A054 | Asset | Income tax | TDS suffered | Asset | Dr | Short-term loans & advances / net tax | Current tax assets net |
| A055 | Asset | Income tax | Income tax TCS suffered | Asset | Dr | Short-term loans & advances / net tax | Current tax assets net |
| A056 | Asset | Income tax | Advance tax | Asset | Dr | Short-term loans & advances / net tax | Current tax assets net |
| A057 | Asset | Income tax | Current tax refund | Asset | Dr | Short-term loans & advances / net tax | Current tax assets net |
| A058 | Asset | Deferred tax | Deductible differences | Asset | Dr | Deferred tax assets net | Deferred tax assets net |
| A059 | Asset | Deferred tax | Recognised loss DTA | Asset | Dr | Deferred tax assets net | Deferred tax assets net |
| A060 | Asset | Goods | Trading stock | Asset | Dr | Inventories | Inventories |
| A061 | Asset | Goods | Goods in transit owned | Asset | Dr | Inventories | Inventories |
| A062 | Asset | Goods | Consignment stock owned | Asset | Dr | Inventories | Inventories |
| A063 | Asset | Goods | Stock at job worker | Asset | Dr | Inventories | Inventories |
| A064 | Asset | Goods | Raw materials | Asset | Dr | Inventories | Inventories |
| A065 | Asset | Goods | Packaging | Asset | Dr | Inventories | Inventories |
| A066 | Asset | Goods | Stores and spares | Asset | Dr | Inventories | Inventories |
| A067 | Asset | Goods | Fuel stock | Asset | Dr | Inventories | Inventories |
| A068 | Asset | Goods | Components | Asset | Dr | Inventories | Inventories |
| A069 | Asset | Goods | Production WIP | Asset | Dr | Inventories | Inventories |
| A070 | Asset | Goods | Finished goods | Asset | Dr | Inventories | Inventories |
| A071 | Asset | Goods | By-products | Asset | Dr | Inventories | Inventories |
| A072 | Asset | Goods | Scrap held for sale | Asset | Dr | Inventories | Inventories |
| A073 | Asset | Goods | Project stock | Asset | Dr | Inventories | Inventories |
| A074 | Asset | Goods | Kitchen supplies | Asset | Dr | Inventories | Inventories |
| A075 | Asset | Goods | Pharmacy stock | Asset | Dr | Inventories | Inventories |
| A076 | Asset | Goods | Bullion | Asset | Dr | Inventories | Inventories |
| A077 | Asset | Goods | Finished jewellery | Asset | Dr | Inventories | Inventories |
| A078 | Asset | Goods | NRV allowance | Contra asset | Cr | Inventories | Inventories |
| A079 | Asset | Goods | Obsolescence allowance | Contra asset | Cr | Inventories | Inventories |
| A080 | Asset | PPE | Freehold land | Asset | Dr | PPE | PPE |
| A081 | Asset | PPE | Buildings | Asset | Dr | PPE | PPE |
| A082 | Asset | PPE | Plant | Asset | Dr | PPE | PPE |
| A083 | Asset | PPE | Equipment | Asset | Dr | PPE | PPE |
| A084 | Asset | PPE | Tools | Asset | Dr | PPE | PPE |
| A085 | Asset | PPE | Furniture | Asset | Dr | PPE | PPE |
| A086 | Asset | PPE | Computers | Asset | Dr | PPE | PPE |
| A087 | Asset | PPE | Electrical installations | Asset | Dr | PPE | PPE |
| A088 | Asset | PPE | Vehicles | Asset | Dr | PPE | PPE |
| A089 | Asset | PPE | Medical equipment | Asset | Dr | PPE | PPE |
| A090 | Asset | PPE | Leasehold improvements | Asset | Dr | PPE | PPE |
| A091 | Asset | PPE | Component replacements | Asset | Dr | PPE | PPE |
| A092 | Asset | PPE | Accumulated depreciation buildings | Contra asset | Cr | PPE | PPE |
| A093 | Asset | PPE | Accumulated depreciation plant | Contra asset | Cr | PPE | PPE |
| A094 | Asset | PPE | Accumulated depreciation equipment | Contra asset | Cr | PPE | PPE |
| A095 | Asset | PPE | Accumulated depreciation vehicles | Contra asset | Cr | PPE | PPE |
| A096 | Asset | PPE | Accumulated impairment PPE | Contra asset | Cr | PPE | PPE |
| A097 | Asset | Build | Factory construction | Asset | Dr | Capital work-in-progress | Capital work-in-progress |
| A098 | Asset | Build | Plant installation | Asset | Dr | Capital work-in-progress | Capital work-in-progress |
| A099 | Asset | Build | Capitalised borrowing under construction | Asset | Dr | Capital work-in-progress | Capital work-in-progress |
| A100 | Asset | Build | Fit-out pending use | Asset | Dr | Capital work-in-progress | Capital work-in-progress |
| A101 | Asset | Build | Capital advances | Asset | Dr | Long-term loans & advances | Other NC assets |
| A102 | Asset | Right of use | Building ROU | Asset | Dr | Finance lease class if applicable | Relevant PPE / ROU note |
| A103 | Asset | Right of use | Equipment ROU | Asset | Dr | Finance lease class if applicable | Relevant PPE / ROU note |
| A104 | Asset | Right of use | Accumulated ROU depreciation | Contra asset | Cr | Finance lease class if applicable | Relevant PPE / ROU note |
| A105 | Asset | Intangible | Purchased software | Asset | Dr | Intangible assets | Other intangible assets |
| A106 | Asset | Intangible | Patents | Asset | Dr | Intangible assets | Other intangible assets |
| A107 | Asset | Intangible | Franchise rights | Asset | Dr | Intangible assets | Other intangible assets |
| A108 | Asset | Intangible | Capitalised development | Asset | Dr | Intangible assets | Other intangible assets |
| A109 | Asset | Intangible | Licences | Asset | Dr | Intangible assets | Other intangible assets |
| A110 | Asset | Intangible | Accumulated amortisation | Contra asset | Cr | Intangible assets | Other intangible assets |
| A111 | Asset | Intangible | Intangible impairment | Contra asset | Cr | Intangible assets | Other intangible assets |
| A112 | Asset | Intangible | Acquired goodwill | Asset | Dr | Intangible assets | Goodwill |
| A113 | Asset | Build | Eligible software development in progress | Asset | Dr | Intangibles under development | Intangibles under development |
| A114 | Asset | Investing | Investment building | Asset | Dr | Non-current investments | Investment property |
| A115 | Asset | Investing | Subsidiary shares | Asset | Dr | Non-current investments | Financial assets → investments NC |
| A116 | Asset | Investing | Associate shares | Asset | Dr | Non-current investments | Financial assets → investments NC |
| A117 | Asset | Investing | Long bonds | Asset | Dr | Non-current investments | Financial assets → investments NC |
| A118 | Asset | Investing | Liquid investments | Asset | Dr | Current investments | Financial assets → investments current |
| A119 | Asset | Investing | Treasury investments | Asset | Dr | Current investments | Financial assets → investments current |
| A120 | Asset | Lending | Loans to subsidiaries | Asset | Dr | Long-term loans & advances | Financial assets → loans NC |
| A121 | Asset | Lending | Other long-term loans | Asset | Dr | Long-term loans & advances | Financial assets → loans NC |
| L122 | Liability | Trade | Micro suppliers | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L123 | Liability | Trade | Small suppliers | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L124 | Liability | Trade | Other suppliers | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L125 | Liability | Trade | Import creditors | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L126 | Liability | Trade | Group trade payables | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L127 | Liability | Trade | Subcontract retention payable | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L128 | Liability | Trade | Unbilled trade goods received | Liability | Cr | Trade payables | Financial liabilities → trade payables |
| L129 | Liability | Settlement | Staff claims payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L130 | Liability | Settlement | Salary payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L131 | Liability | Settlement | Bonus payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L132 | Liability | Settlement | Interest payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L133 | Liability | Settlement | Capital creditors | Liability | Cr | Other current liabilities | Other financial liabilities |
| L134 | Liability | Settlement | Card payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L135 | Liability | Settlement | Dividend payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L136 | Liability | Settlement | Agent principal payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L137 | Liability | Settlement | Group recharge payable | Liability | Cr | Other current liabilities | Other financial liabilities |
| L138 | Liability | Settlement | Refundable cash deposits | Liability | Cr | Other current liabilities | Other financial liabilities |
| L139 | Liability | Contract | Customer advances | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L140 | Liability | Contract | Deferred subscriptions | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L141 | Liability | Contract | Deferred support | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L142 | Liability | Contract | Room deposits against stay | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L143 | Liability | Contract | Unperformed training | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L144 | Liability | Contract | Advance franchise services | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L145 | Liability | Contract | Refund liability | Liability | Cr | Other current liabilities | Other current liabilities / contract line |
| L146 | Liability | Tax output | Output CGST | Liability | Cr | Other current liabilities | Other current liabilities |
| L147 | Liability | Tax output | Output SGST | Liability | Cr | Other current liabilities | Other current liabilities |
| L148 | Liability | Tax output | Output UTGST | Liability | Cr | Other current liabilities | Other current liabilities |
| L149 | Liability | Tax output | Output IGST | Liability | Cr | Other current liabilities | Other current liabilities |
| L150 | Liability | Tax output | Output cess | Liability | Cr | Other current liabilities | Other current liabilities |
| L151 | Liability | Tax output | RCM CGST due | Liability | Cr | Other current liabilities | Other current liabilities |
| L152 | Liability | Tax output | RCM SGST due | Liability | Cr | Other current liabilities | Other current liabilities |
| L153 | Liability | Tax output | RCM IGST due | Liability | Cr | Other current liabilities | Other current liabilities |
| L154 | Liability | Tax output | GST net payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L155 | Liability | Statutory | Vendor TDS payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L156 | Liability | Statutory | Partner TDS payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L157 | Liability | Statutory | Salary TDS payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L158 | Liability | Statutory | Income tax TCS payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L159 | Liability | Statutory | Operator GST TCS payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L160 | Liability | Statutory | PF payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L161 | Liability | Statutory | ESI payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L162 | Liability | Statutory | Professional tax payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L163 | Liability | Statutory | Other deductions payable | Liability | Cr | Other current liabilities | Other current liabilities |
| L164 | Liability | Tax | Current income tax payable | Liability | Cr | Short-term provisions | Current tax liabilities net |
| L165 | Liability | Tax | Taxable differences | Liability | Cr | Deferred tax liabilities net | Deferred tax liabilities net |
| L166 | Liability | Finance | Bank OD | Liability | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| L167 | Liability | Finance | Cash credit | Liability | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| L168 | Liability | Finance | Working capital loan | Liability | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| L169 | Liability | Finance | Term debt current maturity | Liability | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| L170 | Liability | Finance | Short-term related party debt | Liability | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| L171 | Liability | Finance | Bank term debt | Liability | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| L172 | Liability | Finance | Vehicle finance | Liability | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| L173 | Liability | Finance | Director loan long-term | Liability | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| L174 | Liability | Finance | Debentures | Liability | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| L175 | Liability | Finance | Partner loan if debt | Liability | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| L176 | Liability | Finance | Lease current maturity | Liability | Cr | Other current liabilities | Lease liabilities current |
| L177 | Liability | Finance | Lease obligation long-term | Liability | Cr | Long-term borrowings | Lease liabilities NC |
| L178 | Liability | Provisions | Warranty provision | Liability | Cr | Short-term provisions | Provisions current |
| L179 | Liability | Provisions | Short leave provision | Liability | Cr | Short-term provisions | Provisions current |
| L180 | Liability | Provisions | Loss contract provision | Liability | Cr | Short-term provisions | Provisions current |
| L181 | Liability | Provisions | Claims provision | Liability | Cr | Short-term provisions | Provisions current |
| L182 | Liability | Provisions | Gratuity provision | Liability | Cr | Long-term provisions | Provisions NC |
| L183 | Liability | Provisions | Restoration provision | Liability | Cr | Long-term provisions | Provisions NC |
| L184 | Liability | Provisions | Long leave provision | Liability | Cr | Long-term provisions | Provisions NC |
| L185 | Liability | Deferred | Deferred asset grant | Liability | Cr | Other long-term liabilities | Other NC liabilities |
| L186 | Liability | Deferred | Long-term deferred income | Liability | Cr | Other long-term liabilities | Other NC liabilities |
| E187 | Equity / fund | Issued | Paid equity capital | Equity / fund | Cr | Share capital | Equity share capital |
| E188 | Equity / fund | Issued | Calls unpaid | Contra equity | Dr | Share capital | Equity share capital |
| E189 | Equity / fund | Pending | Non-refundable qualifying applications | Equity / fund | Cr | Share application pending allotment | Other equity if qualified |
| E190 | Equity / fund | Reserves | Securities premium | Equity / fund | Cr | Reserves & surplus | Other equity |
| E191 | Equity / fund | Reserves | Capital reserve | Equity / fund | Cr | Reserves & surplus | Other equity |
| E192 | Equity / fund | Reserves | General reserve | Equity / fund | Cr | Reserves & surplus | Other equity |
| E193 | Equity / fund | Reserves | Capital redemption reserve | Equity / fund | Cr | Reserves & surplus | Other equity |
| E194 | Equity / fund | Reserves | Option reserve | Equity / fund | Cr | Reserves & surplus | Other equity |
| E195 | Equity / fund | Reserves | Revaluation surplus | Equity / fund | Cr | Reserves & surplus | Other equity |
| E196 | Equity / fund | Reserves | Retained earnings | Equity / fund | Cr | Reserves & surplus | Other equity |
| E197 | Equity / fund | Reserves | Foreign translation reserve | Equity / fund | Cr | Reserves & surplus | Other equity |
| E198 | Equity / fund | OCI | Defined benefit remeasurement reserve | Equity / fund | Cr | Review under AS | Other equity |
| E199 | Equity / fund | OCI | FVOCI reserve | Equity / fund | Cr | Review under AS | Other equity |
| E200 | Equity / fund | Owners | Proprietor capital | Equity / fund | Cr | Local only | Local only |
| E201 | Equity / fund | Owners | HUF capital | Equity / fund | Cr | Local only | Local only |
| E202 | Equity / fund | Owners | Partner fixed capital | Equity / fund | Cr | Local only | Local only |
| E203 | Equity / fund | Owners | Partner current credit | Equity / fund | Cr | Local only | Local only |
| E204 | Equity / fund | Owners | LLP contribution | Equity / fund | Cr | Local only | Local only |
| E205 | Equity / fund | Owners | Member capital | Equity / fund | Cr | Local only | Local only |
| E206 | Equity / fund | Owners | Head office funding | Equity / fund | Cr | Local only | Local only |
| E207 | Equity / fund | Owners | Proprietor drawings | Contra equity | Dr | Local only | Local only |
| E208 | Equity / fund | Owners | HUF withdrawals | Contra equity | Dr | Local only | Local only |
| E209 | Equity / fund | Owners | Partner drawings | Contra equity | Dr | Local only | Local only |
| E210 | Equity / fund | Funds | Corpus | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| E211 | Equity / fund | Funds | General fund | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| E212 | Equity / fund | Funds | Designated fund | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| E213 | Equity / fund | Funds | Restricted programme fund | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| E214 | Equity / fund | Funds | Cooperative reserve | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| E215 | Equity / fund | Funds | Unforeseen loss reserve | Equity / fund | Cr | Local / restricted use note | Local / restricted use note |
| R216 | Income | Goods | Wholesale sales | Income | Cr | Revenue from operations | Revenue from operations |
| R217 | Income | Goods | Retail sales | Income | Cr | Revenue from operations | Revenue from operations |
| R218 | Income | Goods | Exports | Income | Cr | Revenue from operations | Revenue from operations |
| R219 | Income | Goods | Manufactured sales | Income | Cr | Revenue from operations | Revenue from operations |
| R220 | Income | Goods | Medicine sales | Income | Cr | Revenue from operations | Revenue from operations |
| R221 | Income | Goods | Jewellery sales | Income | Cr | Revenue from operations | Revenue from operations |
| R222 | Income | Services | Consulting fees | Income | Cr | Revenue from operations | Revenue from operations |
| R223 | Income | Services | Subscription revenue | Income | Cr | Revenue from operations | Revenue from operations |
| R224 | Income | Services | Implementation fees | Income | Cr | Revenue from operations | Revenue from operations |
| R225 | Income | Services | Royalty income | Income | Cr | Revenue from operations | Revenue from operations |
| R226 | Income | Services | Room income | Income | Cr | Revenue from operations | Revenue from operations |
| R227 | Income | Services | Food and beverage income | Income | Cr | Revenue from operations | Revenue from operations |
| R228 | Income | Services | Other hotel operations | Income | Cr | Revenue from operations | Revenue from operations |
| R229 | Income | Services | Contract revenue | Income | Cr | Revenue from operations | Revenue from operations |
| R230 | Income | Services | Job work fees | Income | Cr | Revenue from operations | Revenue from operations |
| R231 | Income | Services | Freight revenue | Income | Cr | Revenue from operations | Revenue from operations |
| R232 | Income | Services | Clinical income | Income | Cr | Revenue from operations | Revenue from operations |
| R233 | Income | Services | Tuition income | Income | Cr | Revenue from operations | Revenue from operations |
| R234 | Income | Services | Agency commission | Income | Cr | Revenue from operations | Revenue from operations |
| R235 | Income | Deductions | Sales returns | Contra income | Dr | Revenue from operations | Revenue from operations |
| R236 | Income | Deductions | Trade discounts | Contra income | Dr | Revenue from operations | Revenue from operations |
| R237 | Income | Deductions | Rebates | Contra income | Dr | Revenue from operations | Revenue from operations |
| R238 | Income | Incidental | Interest income | Income | Cr | Other income | Other income |
| R239 | Income | Incidental | Dividend income | Income | Cr | Other income | Other income |
| R240 | Income | Incidental | Disposal gain | Income | Cr | Other income | Other income |
| R241 | Income | Incidental | FX gain | Income | Cr | Other income | Other income |
| R242 | Income | Incidental | Grant release | Income | Cr | Other income | Other income |
| R243 | Income | Incidental | Miscellaneous income | Income | Cr | Other income | Other income |
| R244 | Income | Incidental | Bad debt recovery | Income | Cr | Other income | Other income |
| R245 | Income | Incidental | Round-off gain | Income | Cr | Other income | Other income |
| R246 | Income | Support | Unrestricted donations | Income | Cr | Local income & expenditure | Local income & expenditure |
| R247 | Income | Support | Programme grant release | Income | Cr | Local income & expenditure | Local income & expenditure |
| X248 | Expense | Production | Raw materials used | Expense | Dr | Materials consumed | Materials consumed |
| X249 | Expense | Production | Components consumed | Expense | Dr | Materials consumed | Materials consumed |
| X250 | Expense | Production | Packing consumed | Expense | Dr | Materials consumed | Materials consumed |
| X251 | Expense | Trading | Goods purchases | Expense | Dr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| X252 | Expense | Trading | Inward trading freight | Expense | Dr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| X253 | Expense | Trading | Purchase returns | Contra expense | Cr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| X254 | Expense | Trading | Vendor rebates | Contra expense | Cr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| X255 | Expense | Inventory | WIP change | Expense | Dr | Changes in inventories | Changes in inventories |
| X256 | Expense | Inventory | Finished goods change | Expense | Dr | Changes in inventories | Changes in inventories |
| X257 | Expense | Inventory | Trading inventory change | Expense | Dr | Changes in inventories | Changes in inventories |
| X258 | Expense | Workforce | Basic pay | Expense | Dr | Employee benefits | Employee benefits |
| X259 | Expense | Workforce | Allowances | Expense | Dr | Employee benefits | Employee benefits |
| X260 | Expense | Workforce | Employer PF | Expense | Dr | Employee benefits | Employee benefits |
| X261 | Expense | Workforce | Employer ESI | Expense | Dr | Employee benefits | Employee benefits |
| X262 | Expense | Workforce | Bonus | Expense | Dr | Employee benefits | Employee benefits |
| X263 | Expense | Workforce | Leave cost | Expense | Dr | Employee benefits | Employee benefits |
| X264 | Expense | Workforce | Gratuity cost | Expense | Dr | Employee benefits | Employee benefits |
| X265 | Expense | Workforce | Equity-settled compensation | Expense | Dr | Employee benefits | Employee benefits |
| X266 | Expense | Workforce | Staff welfare | Expense | Dr | Employee benefits | Employee benefits |
| X267 | Expense | Borrowing | Term loan interest | Expense | Dr | Finance costs | Finance costs |
| X268 | Expense | Borrowing | OD interest | Expense | Dr | Finance costs | Finance costs |
| X269 | Expense | Borrowing | Lease interest | Expense | Dr | Finance costs | Finance costs |
| X270 | Expense | Borrowing | Other borrowing costs | Expense | Dr | Finance costs | Finance costs |
| X271 | Expense | Consumption | Plant depreciation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X272 | Expense | Consumption | Computer depreciation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X273 | Expense | Consumption | Vehicle depreciation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X274 | Expense | Consumption | Building depreciation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X275 | Expense | Consumption | ROU depreciation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X276 | Expense | Consumption | Software amortisation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X277 | Expense | Consumption | Rights amortisation | Expense | Dr | Depreciation & amortisation | Depreciation & amortisation |
| X278 | Expense | Operations | Subcontract costs | Expense | Dr | Other expenses | Other expenses |
| X279 | Expense | Operations | Job work charges | Expense | Dr | Other expenses | Other expenses |
| X280 | Expense | Operations | Factory power | Expense | Dr | Other expenses | Other expenses |
| X281 | Expense | Operations | Repairs | Expense | Dr | Other expenses | Other expenses |
| X282 | Expense | Operations | Unabsorbed overhead | Expense | Dr | Other expenses | Other expenses |
| X283 | Expense | Operations | Abnormal waste | Expense | Dr | Other expenses | Other expenses |
| X284 | Expense | Operations | Stock write-down | Expense | Dr | Other expenses | Other expenses |
| X285 | Expense | Operations | Expiry loss | Expense | Dr | Other expenses | Other expenses |
| X286 | Expense | Operations | Freight outward | Expense | Dr | Other expenses | Other expenses |
| X287 | Expense | Operations | Delivery expense | Expense | Dr | Other expenses | Other expenses |
| X288 | Expense | Operations | Aggregator commission | Expense | Dr | Other expenses | Other expenses |
| X289 | Expense | Operations | Gateway fees | Expense | Dr | Other expenses | Other expenses |
| X290 | Expense | Operations | Marketplace commission | Expense | Dr | Other expenses | Other expenses |
| X291 | Expense | Operations | Franchise royalty | Expense | Dr | Other expenses | Other expenses |
| X292 | Expense | Operations | Rent | Expense | Dr | Other expenses | Other expenses |
| X293 | Expense | Operations | Lease exemptions expense | Expense | Dr | Other expenses | Other expenses |
| X294 | Expense | Operations | Insurance | Expense | Dr | Other expenses | Other expenses |
| X295 | Expense | Operations | Advertising | Expense | Dr | Other expenses | Other expenses |
| X296 | Expense | Operations | Audit fees | Expense | Dr | Other expenses | Other expenses |
| X297 | Expense | Operations | Professional fees | Expense | Dr | Other expenses | Other expenses |
| X298 | Expense | Operations | Research expense | Expense | Dr | Other expenses | Other expenses |
| X299 | Expense | Operations | Cloud hosting | Expense | Dr | Other expenses | Other expenses |
| X300 | Expense | Operations | Travel | Expense | Dr | Other expenses | Other expenses |
| X301 | Expense | Operations | Office supplies | Expense | Dr | Other expenses | Other expenses |
| X302 | Expense | Operations | Bank fees | Expense | Dr | Other expenses | Other expenses |
| X303 | Expense | Operations | FX loss | Expense | Dr | Other expenses | Other expenses |
| X304 | Expense | Operations | Asset disposal loss | Expense | Dr | Other expenses | Other expenses |
| X305 | Expense | Operations | Impairment | Expense | Dr | Other expenses | Other expenses |
| X306 | Expense | Operations | Debt write-off | Expense | Dr | Other expenses | Other expenses |
| X307 | Expense | Operations | Credit loss expense | Expense | Dr | Other expenses | Other expenses |
| X308 | Expense | Operations | Provision expense | Expense | Dr | Other expenses | Other expenses |
| X309 | Expense | Operations | Irrecoverable GST | Expense | Dr | Other expenses | Other expenses |
| X310 | Expense | Operations | Round-off loss | Expense | Dr | Other expenses | Other expenses |
| X311 | Expense | Operations | Programme costs | Expense | Dr | Other expenses | Other expenses |
| X312 | Expense | Tax | Current tax charge | Expense | Dr | Tax expense current | Tax expense current |
| X313 | Expense | Tax | Deferred tax charge | Expense | Dr | Tax expense deferred | Tax expense deferred |
| X314 | Expense | Owners | Partner capital interest | Expense | Dr | Local finance costs | Local finance costs |
| X315 | Expense | Owners | Partner remuneration | Expense | Dr | Local pre-tax line | Local pre-tax line |
| A316 | Asset | Internal | Due from branch | Asset | Dr | Eliminate | Eliminate |
| A317 | Asset | Internal | Stock transfer bridge | Asset | Dr | Eliminate | Eliminate |
| L318 | Liability | Internal | Due to branch | Liability | Cr | Eliminate | Eliminate |
| X319 | Expense | Management | COGS control | Expense | Dr | Recast by nature | Recast by nature |
| X320 | Expense | Management | Inventory reconciliation | Expense | Dr | Recast by nature | Recast by nature |
| X321 | Expense | Management | Labour recovery | Contra expense | Cr | Recast by nature | Recast by nature |
| X322 | Expense | Management | Factory overhead recovery | Contra expense | Cr | Recast by nature | Recast by nature |

## Industry overlay table

Suggested presets. Sector names express design scope. Evidence IDs refer to the underlying accounting principle or report model. Only the cited USALI schedules are asserted as external department names. External systems remain responsible for operations, stock detail and clinical or student records.

| Industry | Enable or add | Interface and dimensions | Rule or reconciliation | Basis |
| --- | --- | --- | --- | --- |
| Trading and wholesale | Trading stock, inbound freight, rebates, goods in transit | Supplier bill, freight allocation and title evidence by lot. Match receipt accrual before posting AP. | Reconcile owned stock to valued feed. Split rebates between sold and held units. | 04-052, 04-054, 04-231 |
| Retail chain | Till by outlet, cash in transit, card and UPI clearing, returns | POS close by branch, GSTIN, terminal, shift and tender. One event per source batch. | Match clearing to payouts and shortages. Never book sales again at deposit. | 04-142, 04-173, 04-176 |
| Pharmacy | Medicine inventory, expiry allowance, vendor returns, patient AR | External lot valuation, recall ID, rebate note and expiry certificate | Review destruction for ITC separately. Keep claim against vendor separate from write-down. | 04-052, 04-088, 04-144 |
| Manufacturing | Materials, WIP, finished goods, by-products, absorbed and idle overhead | Valuation by cost centre, production batch, normal capacity and equivalent completion | Reconcile opening WIP + inputs + conversion − output − approved losses to closing. Expense abnormal waste. | 04-053, 04-219, 04-231, 04-232 |
| Job work | Principal stock at processor, conversion charges, service fee income | Dispatch, returns, sub-processor chain and extension record by owner and challan | Exclude third-party custody from worker assets. Track exceptions and principal responsibility. | 04-228, 04-229, 04-280 |
| Consulting and services | Service AR, retainers, unbilled rights, staff costs | Engagement, timesheet acceptance, deliverable and billing right | Decide milestone versus progress before releasing fees. Keep refundable deposits separate. | 04-060, 04-085, 04-108, 04-114 |
| IT and SaaS | Annual plans deferred, support, implementation, development WIP, option reserve | Subscription term, obligations, standalone prices, vest dates and development approval | Allocate bundle once. Track churn credits, unvested awards and research separately. | 04-078, 04-102, 04-104, 04-105, 04-109 |
| Hotels | USALI Rooms S1, Food and Beverage S2, Other Operated Departments S3. Add deposits and OTA clearing. | Night audit by property, outlet, stay, folio and channel. Map departmental revenue and payroll in parallel. | Reconcile folio to deposit, billed and tender balances. Keep shared costs in a separate allocation pool. | 04-237, 04-238, 04-239, 04-197 |
| Restaurants and cloud kitchens | Food revenue, packaging, delivery, aggregator fees, loyalty clearing | Order ID, cancellation feed, payout, outlet and platform | Test principal and responsible tax party. Gross sales and commissions reconcile to net cash. | 04-108, 04-115, 04-145 |
| Franchisor | Joining fee liability, royalties, advertising fund, franchise AR | Agreement version, promised training, brand and continuing service, royalty statement | Assess distinct performance and restrictions before releasing joining fees. | 04-108, 04-109, 04-113 |
| Franchisee | Franchise rights, service prepayments, royalty expense, store clearing | Contract term, royalty base, store close and fit-out commissioning | Require intangible review. Eliminate reciprocal charges only in applicable group view. | 04-061, 04-103, 04-253 |
| Construction | WIP, contract asset, progress bills, retention, expected losses | Certificate, variation, approved cost forecast, stage and right to payment | Choose AS 7 scope or Ind AS 115 test. Report cumulative approved revenue less prior releases. | 04-055, 04-056, 04-057, 04-112 |
| Real estate | Project stock, land cost, capitalised interest, buyer advances | Unit, project, legal transfer evidence, progress and cancellations | No default percentage of completion. Require framework and contract review before moving advances to revenue. | 04-070, 04-097, 04-110, 04-111, 04-112 |
| Transport and logistics | Freight income, trip float, fuel, toll clearing, vehicle finance | Trip ID, delivery confirmation, subcontractor bill and driver settlement | Reconcile expense advances, terminal cash and billed weight. Flag RCM determination. | 04-061, 04-108, 04-138 |
| Healthcare and hospitals | Patient deposits, insurer AR, pharmacy stock, consultant payable | Encounter ID, settlement approval, insurer adjustment and department | Separate own-service income and pass-through doctor collections. Avoid clinical detail in GL. | 04-059, 04-114, 04-115 |
| Education | Fees in advance, tuition receivable, scholarships, refundable deposits, designated funds | Learner reference, term dates, refund and grant conditions | Separate fee concessions from funded aid. Select appropriate regulatory statement first. | 04-113, 04-157, 04-201 |
| NGO | Corpus, donor-restricted fund, project cost, unrestricted fund, grant liability | Donor, restriction, geography, programme, approved budget, utilisation certificate | Reconcile opening + receipts + authorised transfers − eligible utilisation = closing per fund. Hold conditional receipts for review. | 04-155, 04-156, 04-157, 04-201 |
| Agri-trading and agents | Owned crop inventory, grower payable, auction clearing, commission | Lot, ownership, auction slip, gross proceeds and deductions | Separate own trade from agency. Reconcile grower proceeds net of authorised deductions. | 04-052, 04-059, 04-115 |
| Jewellery | Bullion, stones, conversion WIP, customer metal custody memorandum, making fees | Metal weight and purity reference, owner, job-work challan, valued output | Keep custody outside owned stock. Reconcile cost independently from weight movements. | 04-052, 04-228, 04-231 |
| E-commerce sellers | Marketplace AR, reserves, returns, shipping fees, TDS and GST TCS assets | Order line, refund ID, payout, fee tax invoice and withholding evidence | Match gross orders minus refunds, deductions and reserves to actual cash by tax regime. | 04-145, 04-176, 04-309, 04-363 |
| Professionals | CA fees, legal retainers, client funds payable, doctor fees, reimbursements | Matter or visit ID, billing right, client authority and cash-method election | Ring-fence client money and segregate fee income. Professional client-money rules require separate review. | 04-059, 04-123, 04-201 |
| Multi-company groups | Due to and from branches, intercompany AR/AP, recharge income, eliminations | Entity, establishment, GSTIN pair, transfer key, matched counter-entry and period | Eliminate paired internal balances once. Keep registration tax and entity books intact. | 04-002, 04-142, 04-143, 04-253 |

## Posting-rule catalogue

Proposed patterns for individual events. Apply an event only when its condition and profile match. Debit and credit columns describe grouped lines, with + meaning distinct legs. Amounts balance in functional currency. Use exact chart roles or create an approved analytic child or clearing role before posting. No implicit suspense plug. Every row references a design input, not authority for the entire journal.

| Symbol | Execution convention |
|---|---|
| AR / AP | Receivable / payable control with party, currency and bill allocation. Gross includes approved invoice taxes. |
| F / O | Forward charge / output liability. Generate component lines from the approved tax determination, for example CGST plus SGST or UTGST, or IGST, plus separately determined cess. O is zero if no amount is due. |
| P / I | Purchase check / eligible input components. Use pending for unresolved evidence and cost or expense for denied amounts. Net plus recoverable and pending components equals invoice total. |
| R | Reverse charge due from recipient. Separate liability and eligibility clocks. Pending is a temporary review balance requiring resolution. |
| W | Withholding check on the appropriate base, beneficiary, timing, cumulative amount and rate. Use a linked leg unless already shown. |
| – | No incremental tax leg assumed in this example. Run the jurisdiction checks independently before approval. |

A single source can trigger multiple numbered events. Use a unique key of entity, source system, document, version, event, line and book. Persist tax calculation, amount, currency, effective rule, branch, registration, references, approval and reversal link. Credit note and refund routes must share remaining reversible quantity and tax. A reclassification, scenario, PDC memo or snapshot must never generate a second supply.

| ID | Voucher or event | Timing and gate | Debit | Credit | Tax handling | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| J001 | Goods invoice | Delivery meets recognition test | AR gross | Sales net + O | F | 04-058, 04-108 |
| J002 | Service invoice | Performance and billing coincide | AR gross | Service fees + O | F | 04-060, 04-085, 04-108 |
| J003 | Cash retail ticket | Completed taxable sale | Till gross | Retail revenue + O | F | 04-058 |
| J004 | Card or UPI sale | Accepted tender after sale | Settlement clearing gross | Sales + O | F | 04-058, 04-176 |
| J005 | Card payout | Bank file matched | Bank net + gateway fees + I | Settlement clearing gross | P on fee | 04-173, 04-176 |
| J006 | Invoice discount | Supply with recorded deduction | AR net invoice total | Sales after discount + O on reduced base | F | 04-258 |
| J007 | Commercial rebate | Approved after sale, no tax relief yet | Rebates | AR or refund payable | Hold tax | 04-259, 04-262 |
| J008 | Tax credit note | Rebate conditions satisfied later | Output GST relief | AR or refund payable | Reverse O once | 04-259, 04-260, 04-264 |
| J009 | Goods return | Accepted return with approved tax adjustment | Sales returns + reversed O | AR gross | Credit note | 04-144, 04-262 |
| J010 | Return stock | External receipt at recoverable cost | Goods | COGS control | – | 04-052, 04-086 |
| J011 | Price increase | Underbilling confirmed | AR incremental | Revenue delta + O | Debit note | 04-308 |
| J012 | Advance receipt | Cash before performance | Bank | Customer advance | Test advance tax separately | 04-113 |
| J013 | Advance GST | If tax due before invoice on net advance plus tax received | Advance liability tax portion | O | F on tax portion | 04-113 |
| J014 | Apply taxed advance | Final gross invoice already posted | Advance remaining + previously posted O | AR applied gross | Offset prior O only | 04-113 |
| J015 | Refund advance | Cancellation without tax balance | Advance liability | Bank | Review prior O | 04-113 |
| J016 | Annual plan billed | Unconditional due before service | AR | Deferred subscriptions + O | F if due | 04-113, 04-114 |
| J017 | Allocate bundle | At billing, obligations not satisfied | AR | Deferred licence + deferred support + O | F, split net by policy | 04-109 |
| J018 | Subscription release | Each fulfilled interval | Deferred subscriptions | Subscription income | – | 04-108, 04-236 |
| J019 | Over-time contract | Period-end progress delta exceeds bills | Contract asset | Contract revenue | Separate time of supply | 04-110, 04-111, 04-112 |
| J020 | Progress bill | Existing contract asset becomes due, retention unconditional | AR collectible + retention receivable | Contract asset + O | F | 04-057, 04-114 |
| J021 | Conditional holdback | Right becomes unconditional | Retention receivable | Contract asset | Test unbilled tax | 04-057, 04-114 |
| J022 | Expected contract loss | Approved AS 7 estimate | Loss expense | Loss provision | – | 04-056 |
| J023 | Commission agent | Collect principal proceeds excluding own fee | Bank | Principal payable | Review principal tax outside books | 04-059, 04-115 |
| J024 | Agent fee retained | Contractually earned | Principal payable | Commission income + O | F | 04-059, 04-115 |
| J025 | Principal remittance | Pay residual | Principal payable | Bank | – | 04-059 |
| J026 | Marketplace order | Seller controls sale and receivable moves to platform | Marketplace settlement | Sales + O | F | 04-108, 04-115 |
| J027 | Platform fee bill | Approved deduction | Commission expense + I | Settlement clearing | P | 04-139, 04-176 |
| J028 | Seller settlement | Payout statement | Bank net + GST TCS receivable + TDS suffered + reserve held | Settlement clearing | Only evidenced deductions | 04-145, 04-309 |
| J029 | Reserve release | Hold expires | Bank | Reserve held | – | 04-176 |
| J030 | Kitchen aggregator | Fulfilled order, restaurant owes tax | Aggregator clearing | Food sales + O | F if restaurant liable | 04-108, 04-115 |
| J031 | Hotel folio | Night service delivered against advance | Room advance + AR excess | Room income + O | F net of tax already posted | 04-113, 04-237 |
| J032 | Stock supplier bill | Accepted and no separate receipt accrual | Inventory + I | AP gross | P | 04-052, 04-139 |
| J033 | Goods receipt unbilled | External receipt before bill | Inventory | Unbilled trade accrual | No I yet | 04-216, 04-231 |
| J034 | Match goods bill | Receipt amount agrees | Unbilled trade accrual + I | AP | P | 04-139, 04-216 |
| J035 | Expense bill | Service consumed | Expense + I | AP | P | 04-051, 04-265 |
| J036 | Purchase return | Supplier credit confirmed | AP | Stock or expense + reversed I | Reverse prior I only | 04-262 |
| J037 | Supplier discount | Qualifying note for stock still held | AP | Inventory + reversed I | Review §15 and §34 | 04-259, 04-260 |
| J038 | Advance to vendor | Disbursement | Supplier advance | Bank | Withholding test | 04-051 |
| J039 | Advance application | Invoice recorded | AP | Supplier advance | No duplicate I | 04-139 |
| J040 | Reverse charge bill | Service accepted, recipient liable | Expense net | Supplier AP net | RCM separate | 04-138 |
| J041 | RCM accrual | Statutory trigger, recoverable candidate | RCM pending | RCM due | R | 04-273, 04-276, 04-277 |
| J042 | RCM payment | Cash settlement confirmed | RCM due | GST cash balance | R | 04-138 |
| J043 | RCM eligibility | Paid and credit gates pass | Input tax eligible | RCM pending | R release | 04-139, 04-267 |
| J044 | RCM denied | Permanent denial | Expense or asset cost | RCM pending | No I | 04-141 |
| J045 | ITC suspense | Vendor invoice awaiting validation | Expense + pending ITC | AP | P pending | 04-265, 04-266 |
| J046 | ITC unlock | All conditions pass | I | Pending ITC | P release | 04-267, 04-268 |
| J047 | Nonpayment reversal | Approved 180-day computation | Reclaimable reversal + interest expense | GST payable + interest payable | Exclude RCM | 04-140, 04-269, 04-270 |
| J048 | ITC reclaim | Vendor paid and eligibility reconfirmed | I | Reclaimable reversal | Reference reversal | 04-271 |
| J049 | Permanent ITC block | Final determination after prior claim | Irrecoverable GST or asset | I or payable if consumed | No reclaim | 04-141 |
| J050 | GST utilisation | Approved offset by registration | Output tax | I permitted by matrix | Exhaust IGST first | 04-281, 04-282 |
| J051 | GST deposit | Bank confirms challan | GST cash balance | Bank | No tax expense | 04-138 |
| J052 | GST cash offset | Return liability discharged | GST payable or outstanding O | GST cash balance | Reconcile portal | 04-281 |
| J053 | Vendor TDS | Approved withholding trigger on accrued invoice | AP | Vendor TDS payable | W | 04-361, 04-362 |
| J054 | Vendor remittance | Pay balance after withholding | AP | Bank net | Do not re-withhold | 04-361 |
| J055 | TDS suffered | Customer settles with evidence | Bank net + TDS suffered | AR gross | W | 04-363 |
| J056 | TDS deposit | Challan confirmed | TDS payable by section | Bank | W | 04-131 |
| J057 | Income tax TCS billed | Approved collection event | AR incremental | TCS payable | Separate from GST TCS | 04-364, 04-365, 04-366, 04-367 |
| J058 | TCS suffered on purchase | Collection documented | Income tax TCS suffered | AP | Tax asset review | 04-363 |
| J059 | Tax collection deposit | Challan posted | TCS payable | Bank | Match collection kind | 04-364 |
| J060 | Positive round-off | Invoice rounded up | AR delta | Round-off gain | Do not infer GST change | 04-212 |
| J061 | Negative round-off | Invoice rounded down | Round-off loss | AR delta | Do not infer GST change | 04-212 |
| J062 | Loss allowance | Reporting date eligible portfolio | Credit loss expense | ECL allowance | – | 04-106 |
| J063 | Debt written off | Approved, partly provided | Allowance + uncovered loss | AR | No automatic GST relief | 04-106, 04-262 |
| J064 | Recovery | Previously written off | Bank | Recovery income | Review tax independently | 04-106 |
| J065 | Cash deposit | Till handed over | Cash in transit | Till | – | 04-173 |
| J066 | Bank confirms deposit | Statement match | Bank | Cash in transit | – | 04-173 |
| J067 | Cash withdrawal | Cash received | Petty cash | Bank | – | 04-173 |
| J068 | Petty expense | Approved receipt | Supplies + I | Petty cash | P if eligible | 04-139 |
| J069 | Bank transfer | Both legs settled | Destination bank | Source bank | – | 04-173 |
| J070 | Bank fee | New unmatched debit approved | Bank fees + I | Bank | P if documented | 04-139, 04-173 |
| J071 | Cheque received | Accepted under collection policy | Cheque in collection | AR | – | 04-171 |
| J072 | Cheque cleared | Bank value date | Bank | Cheque in collection | – | 04-173 |
| J073 | Cheque bounced | Return unpaid before clearance | AR restored | Cheque in collection | Reopen same bill | 04-171 |
| J074 | PDC logged | Future-dated instrument received | Memo only | No GL | No settlement | 04-354, 04-355 |
| J075 | PDC presented | Maturity and acceptance | Cheque in collection | AR | – | 04-354, 04-355 |
| J076 | Cheque issued | Approved book-date release | AP | Bank | Reconcile as outstanding | 04-173 |
| J077 | Bank reconciliation | Existing voucher matched | No new debit | No new credit | Match only | 04-173, 04-359, 04-360 |
| J078 | Loan draw | Funds received at par | Bank | Term debt | – | 04-223 |
| J079 | Interest cut-off | Period elapsed | Finance costs | Accrued interest | W check | 04-036 |
| J080 | EMI | Approved schedule, previously accrued | Debt principal + accrued interest | Bank | Separate fees and W | 04-036, 04-223 |
| J081 | Current maturity | Reporting date classification | Long-term debt | Current maturity | Presentation reclass | 04-223 |
| J082 | Interest earned | Accrual on eligible instrument | Interest receivable | Interest income | W on settlement as applicable | 04-107 |
| J083 | PPE invoice | Ready for use | PPE net + I | Capital creditor | P, block double benefit | 04-061, 04-141 |
| J084 | Asset build bill | Construction underway | CWIP + I | Capital creditor | P | 04-061, 04-225 |
| J085 | Direct installation | Qualifies before readiness | CWIP + I | AP | P | 04-061 |
| J086 | Qualifying interest | During active development | CWIP | Accrued interest | W check | 04-070, 04-097 |
| J087 | Suspended development | Extended interruption | Finance costs | Accrued interest | W check | 04-098, 04-235 |
| J088 | Commissioning | Available for intended use | PPE by component | CWIP | – | 04-062, 04-063, 04-092 |
| J089 | Depreciation | Period schedule | Depreciation expense | Accumulated depreciation | – | 04-063, 04-093 |
| J090 | Asset sale gain | Control transferred | AR gross + accumulated depreciation | PPE gross cost + O + gain | F on approved base | 04-064, 04-289 |
| J091 | Asset sale loss | Control transferred | AR gross + accumulated depreciation + loss | PPE gross cost + O | F | 04-064, 04-289 |
| J092 | Asset scrapped | No remaining benefit or proceeds | Accumulated depreciation + residual loss | PPE cost | Review disposal GST | 04-064 |
| J093 | Research | Research services consumed | Research expense + I | AP | P | 04-078, 04-102 |
| J094 | Eligible development | After all recognition gates | Intangible under development | Payroll allocation or AP | Review I separately | 04-079, 04-103 |
| J095 | Software release | Available under approved policy | Software asset | Intangible under development | – | 04-103 |
| J096 | Amortisation | Approved period schedule | Amortisation | Accumulated amortisation | – | 04-227 |
| J097 | Prepayment | Insurance paid upfront | Prepayment + I | Bank | P | 04-051 |
| J098 | Prepaid release | Coverage period elapsed | Insurance expense | Prepayment | – | 04-051 |
| J099 | Expense accrual | Service received before bill | Expense | Accrual | No unsupported I | 04-051, 04-139 |
| J100 | Accrual unwind | Next period if bill will post in full | Accrual | Expense | – | 04-051 |
| J101 | Warranty provision | Recognition criteria met | Warranty cost | Warranty provision | – | 04-080, 04-082, 04-084 |
| J102 | Warranty settlement | Claim satisfied | Provision + excess cost | Bank | P separately | 04-082 |
| J103 | Provision release | Approved excess re-estimate | Provision | Original expense | – | 04-082 |
| J104 | Payroll | Service period approved | Gross employee cost | Net pay + employee PF + employee ESI + salary TDS + professional tax due | W per payroll file | 04-069, 04-226 |
| J105 | Employer dues | Payroll accrual | Employer PF + employer ESI | PF due + ESI due | Approved file | 04-226 |
| J106 | Salary payment | Bank run | Salary payable | Bank | No repeat W | 04-069 |
| J107 | Statutory settlement | Challan accepted | PF + ESI + payroll tax liabilities | Bank | Trace by authority | 04-226 |
| J108 | Employee advance | Cash released | Staff advance | Bank | – | 04-051 |
| J109 | Expense claim | Approved claim exceeds advance | Travel expense + I | Advance applied + staff payable | P per receipt | 04-139 |
| J110 | Reimbursement | Employee paid | Staff payable | Bank | – | 04-051 |
| J111 | Benefit remeasurement loss | Actuarial report, Ind AS | OCI remeasurement | Benefit obligation | Tax effect separately | 04-234, 04-307 |
| J112 | FX invoice | Sale translated at transaction rate | Foreign AR in base | Sales + O | F with separate tax rate source | 04-065, 04-095 |
| J113 | FX close loss | Payable strengthens | FX loss | Foreign AP base adjustment | No foreign units | 04-066, 04-096 |
| J114 | FX settlement gain | AR received above carrying amount | Bank | AR carrying + FX gain | No new O | 04-096, 04-166, 04-377 |
| J115 | Branch dispatch | Same entity, internal cost transfer | Due from branch | Goods | Check registration | 04-002, 04-142 |
| J116 | Branch receipt | Destination accepts at same cost | Goods | Due to branch | Pair transfer | 04-002 |
| J117 | Distinct registration tax | Taxable transfer, origin | Due from branch tax portion | O | F on approved value | 04-143, 04-310 |
| J118 | Destination tax | Distinct registration, matching evidence | I or pending | Due to branch tax portion | P | 04-142, 04-265 |
| J119 | Intercompany recharge | Provider earns | Group AR | Revenue + O | F | 04-108, 04-143 |
| J120 | Intercompany acceptance | Recipient accepts | Expense + I | Group AP | P | 04-139 |
| J121 | Consolidation match | Elimination book only | Group AP + intra-group income | Group AR + intra-group expense | Keep statutory tax on source books | 04-253 |
| J122 | Owner contribution | Cash introduced | Bank | Owner capital | – | 04-152 |
| J123 | Drawings | Authorised withdrawal | Owner drawings | Bank | – | 04-153 |
| J124 | Partner remuneration | Earned under deed | Partner remuneration | Partner current | Check W separately | 04-009, 04-125, 04-204 |
| J125 | Capital interest | Entitlement and profit checks pass | Partner finance cost | Partner current | Check W separately | 04-011, 04-130, 04-205 |
| J126 | Partner withholding | Approved trigger | Partner current | Partner TDS payable | W on covered amount | 04-131, 04-134, 04-137 |
| J127 | Partner profit allocation | Approved distributable balance | Unallocated surplus | Partner current by share | No inferred W | 04-010, 04-154 |
| J128 | LLP contribution | Receipt under agreement | Bank | Partner contribution | – | 04-206 |
| J129 | Share application | Qualifying funds received | Bank | Application pending | Refund terms gate classification | 04-025 |
| J130 | Share issue | Allotment authorised | Application pending | Nominal capital + premium | – | 04-007 |
| J131 | ESOP vesting | Employee service received | Compensation expense | Option reserve | Payroll review | 04-104, 04-105, 04-380 |
| J132 | ESOP exercise | Approved equity issue | Bank strike + option reserve applied | Capital + premium residual | Review employee tax | 04-007, 04-104 |
| J133 | Dividend declared | Valid obligation arises | Retained earnings | Dividend payable | W check, block §8 | 04-006, 04-089 |
| J134 | Dividend funding | Separate bank deposit | Dividend bank | Bank | – | 04-211 |
| J135 | Dividend paid | Beneficiary settlement | Dividend payable | Dividend bank net + TDS payable | W | 04-211 |
| J136 | Grant receipt | Assured depreciable asset grant, deferral policy | Bank | Deferred grant | Taxability review | 04-067, 04-068 |
| J137 | Grant release | Matched eligible expense period | Deferred grant | Grant income | – | 04-068 |
| J138 | Fund receipt | Qualifying non-refundable capital donation | Bank with fund tag | Special purpose fund | Donor terms required | 04-157 |
| J139 | Fund spend | Approved programme service | Programme cost with fund tag | AP | P if eligible | 04-156 |
| J140 | Operating lease AS | Straight-line service period | Rent expense | Rent payable | P and W separately | 04-074 |
| J141 | Finance lease AS | Inception, simple case | Leased asset | Finance lease liability | P separately | 04-073, 04-290 |
| J142 | Ind AS lease | Commencement, no prepayments or incentives | ROU asset | Lease liability | Separate I review | 04-116, 04-120 |
| J143 | Lease interest | Accrual per schedule | Lease interest | Lease liability | – | 04-121, 04-383, 04-384 |
| J144 | Lease payment | Post-accrual payment | Lease liability + I | Bank net + withholding | P and W if applicable | 04-121 |
| J145 | ROU depreciation | Approved usage schedule | ROU depreciation | Accumulated ROU depreciation | – | 04-116, 04-227 |
| J146 | Raw material issue | Valued external consumption | Production WIP | Raw materials | No second purchase | 04-231 |
| J147 | Labour application | Validated production allocation | Production WIP | Labour recovery contra expense | No duplicate wages | 04-231 |
| J148 | Overhead absorption | Normal capacity allocation | Production WIP | Factory overhead recovery | – | 04-053 |
| J149 | Production receipt | Completed cost accepted | Finished goods | Production WIP | – | 04-231 |
| J150 | Stock sold | External issue linked to sale | COGS control | Stock | No sales tax replay | 04-052, 04-219 |
| J151 | Abnormal spoilage | External loss approved | Abnormal waste | Stock | ITC review | 04-232, 04-388 |
| J152 | NRV adjustment | Close below cost | Stock write-down | NRV allowance | – | 04-052, 04-086 |
| J153 | NRV restoration | Approved capped recovery | NRV allowance | Stock write-down reduction | – | 04-088 |
| J154 | Job work dispatch | Principal tracking cost | Stock at job worker | Materials | §143 eligibility check | 04-228, 04-229 |
| J155 | Job work receipt | Return plus qualifying conversion bill | Processed inventory + I | Stock at worker + AP gross | P | 04-228, 04-231 |
| J156 | Current tax | Approved computation | Current tax charge | Current tax payable | Separate tax book | 04-248 |
| J157 | Deferred liability increase | Taxable difference through earnings | Deferred tax charge | DTL | Respect origin | 04-075, 04-090 |
| J158 | Deferred asset increase | Recognition threshold met | DTA | Deferred tax credit | Respect origin | 04-076, 04-091 |
| J159 | Year-end income sweep | Optional physical close | Income accounts | Closing result | Net contra separately | 04-163 |
| J160 | Year-end cost sweep | Same close batch | Closing result | Expense accounts | Net contra separately | 04-163 |
| J161 | Year-end profit | Final approved result | Closing result | Retained earnings or owner surplus | Reverse for loss | 04-042, 04-163 |
| J162 | Opening import | Cutover trial balance | All debit balances including contra equity | All credit balances including contra assets | Bring open taxes by reference | 04-164, 04-358 |
| J163 | Continuous opening | Already carried in live book | No journal | No journal | Snapshot controls only | 04-356 |

### Worked posting tests

All amounts below are synthetic INR test inputs. Tax values are supplied by the test fixture and imply no statutory rate. D and C denote debit and credit.

| Scenario | Balanced fixture | Assertions |
|---|---|---|
| Marketplace [04-145, 04-176, 04-363] | D clearing 1,180 / C sales 1,000 and O 180. D fee 100 and I 18 / C clearing 118. D bank 997, GST TCS asset 5, TDS asset 10 and reserve 50 / C clearing 1,062. | Clearing ends at zero. Trade revenue remains 1,000. Reserve is still due. The two tax assets have different match keys. |
| Advance [04-113] | D bank 118 / C advance 118. If tax due, D advance 18 / C O 18. Final D AR 590 / C service 500 and O 90. D advance 100 and O 18 / C AR 118. | Outstanding 472, net O 90, deferred balance zero. No duplicate tax. |
| Component disposal [04-064, 04-289] | Cost 900, accumulated 600. D AR 413 and accumulated 600 / C PPE 900, O 63 and gain 50. | Both sides 1,013. Carrying amount 300 and net proceeds 350. |
| Accrual and partial collection [04-051, 04-123] | D AR 1,000 / C earned fees 1,000. D bank 400 / C AR 400. | Accrual fee 1,000. Under approved simple cash illustration release 400, outstanding 600. No second GL income line. |
| WIP [04-053, 04-231–232] | Opening 300, D WIP 800 / C raw 500, labour recovery 200 and overhead recovery 100. D finished goods 950 / C WIP 950. D waste expense 20 / C raw 20. | WIP 150. Abnormal waste stays outside conversion. Reject replay of the same external batch. |
| Progress [04-055, 04-057, 04-112] | Reviewed cumulative earned 700, previously posted 450. D contract asset 250 / C revenue 250. D due AR 180 and unconditional retention 20 / C contract asset 200. | Net new conditional asset 50. If 20 still conditional, reclassify only 180. |
| FX [04-065–066, 04-096] | Foreign payable 100 at 80. D expense 8,000 / C AP 8,000. At 82 D FX loss 200 / C AP 200. At 81 D AP 8,200 / C bank 8,100 and gain 100. | Foreign balance zero and cumulative loss 100. Do not use original amount twice. |
| Year-end close [04-163–164, 04-356] | D income 800 / C result 800. D result 600 / C costs 600. D result 200 / C surplus 200. | Nominal balances zero. Opening equity already includes 200. Replaying a carry-forward cannot credit another 200. |

## Conflicts and unknowns

| Issue | Evidence and resolution |
|---|---|
| ICAI commencement | Original non-corporate text gives 1 April 2024. September 2025 relaxation allows voluntary 2024–25 use. The later Council announcement specifically addresses both notes for 2025–26 onwards. Use that phased decision for the periods it covers. [04-199–200, 04-018–019] |
| Schedule III rounding | The [standalone schedule](https://indiacode.gov.in/server/api/core/bitstreams/136f58e9-1215-4416-83e8-55ad6eb7e8f7/content) shows turnover. Prefer the later consolidated Act with G.S.R. 207(E) substitution and total income. [04-296, 04-212–214, 04-295] |
| GST dates | The older Council-hosted Act uses September in §34. The consolidated amendment replaces that with November and adds qualifying discounts in 2026. Prefer the amended law. The older ITC flyer is explanatory only. [04-297, 04-257–264, 04-146–148, 04-269–271] |
| Cooperative fund custodian | Original Ministry text §63(1)(b) names the National Cooperative Union. Amendment §23 substitutes central maintenance. Prefer the amending provision once commenced. Commencement notification, 2026 changes and state-specific appropriations **UNVERIFIED** after checking both Ministry PDFs. [04-021, 04-283–286] |
| Withholding on credit | Department partner guide covers credits including capital. Statutory §393(3)(c) refers to payment or as specified, while row 7 includes credited amounts. **UNVERIFIED** exact deduction instant for a credit-only posting after checking the amended Act table and notes and the department guide. Statute governs. Flag credit immediately for review and never auto-defer until bank settlement. [04-131–137] |
| Framework thresholds | The PIB roadmap is an announcement. The MCA rules PDF retrieval failed. The ICAI appendix supports SMC and non-company tests. **UNVERIFIED** current mandatory Ind AS coverage for every listing, sector, conversion or group edge. Obtain notified-rule review before enabling automatic transitions. [04-240–256] |
| Scope and basis | **UNVERIFIED** state trust and society formats, restrictions on professional client funds, entity-specific cash permission beyond §§128 and 34, applicable ICDS exceptions, special income heads and all presumptive interactions. Checked ICAI notes and §276. Do not turn method choice into a per-invoice toggle. [04-001, 04-013, 04-123–124, 04-201–203] |
| Product coverage | **UNVERIFIED** exhaustive release-specific factory ledgers for Zoho, BUSY, Marg and Vyapar. Reviewed India type lists, FAQ, group and journal pages. Marg’s manufacturers heading and field-staff wording differ on the same page. Verify the live hierarchy. Repository counts describe source snapshots only. [04-176–196, 04-339–343] |
| Accounting boundaries | **UNVERIFIED** specific real-estate recognition by developer contract, non-Ind AS ESOP valuation, detailed fund restrictions, lease modifications, low-value monetary ceiling and financial-instrument exceptions. Reviewed the cited accounting texts. Do not infer these from general recognition rules. [04-055–057, 04-104–121, 04-155–157] |
| Tax and payroll scope | **UNVERIFIED** current GST notification rates, forward-charge timings by product, RCM notified population, tax valuation for transfers, Rule 37 arithmetic and filing forms, ESOP tax, payroll contribution rates and statutory filing dates. The Act and flyer establish only the scoped guards cited above. Source these from separately approved tax and payroll rules. [04-138–148, 04-257–282, 04-309] |
| Currency and source access | **UNVERIFIED** later amendments beyond opened consolidations and additional 2027 changes. In the full verification pass, the two Income Tax Department PDFs and HFTP slides returned HTTP 403 to the command-line client. Those 28 claims use browser-extracted text. The remaining 374 quotes matched across 70 URLs with the workspace verifier’s whitespace and punctuation normalisation. Some government PDFs required a certificate-verification fallback, so document authenticity has not been independently authenticated. Preserve review prior to statutory deployment. |

## Product requirements derived

- MUST keep legal entity, books, branch, GSTIN, functional currency, tax year and reporting framework as separate keys. Reject an event with unresolved ownership. [04-001, 04-013, 04-095, 04-142]

- MUST version every rule by jurisdiction, period, authority URL, evidence ID, election and approval. Refuse automatic activation on missing effective date or conflicting coverage. [04-018, 04-019, 04-044, 04-259]

- MUST expose equivalent API and MCP operations for preview, approve, commit, reverse, match and explain. Require reviewed permissions and the same idempotency key for retries. Preserve immutable source documents, rule snapshot and before/after balances. [04-002, 04-003, 04-221]

- MUST validate balanced base-currency debits and credits within each book and retain instrument currency amounts. Link cross-book events with a shared identifier. [04-001, 04-013, 04-096]

- MUST generate effects from explicit predicates on supply, performance, settlement and approval dates. An AI suggestion may propose a classification. Only a validated rule and authorised actor may commit. [04-108, 04-113, 04-273, 04-277]

- MUST maintain per-owner movement schedules, contribution commitments and deed versions. Isolate tax disallowances from partner profit sharing. [04-008, 04-125, 04-130, 04-151, 04-206]

- MUST preserve open-item lineage through part payments, returns, withholding, receipt, bounce, write-off, new-year import and reversal. [04-171, 04-172, 04-215, 04-354, 04-363]

- MUST gate ITC by document, supplier, receipt, tax, return and restriction evidence. Block duplicate claims and incompatible depreciation. Link reversal and reclaim to the same original tax lines. [04-139, 04-141, 04-230, 04-265, 04-271]

- MUST maintain separate tax components and registration balances. Link each reimbursement, platform deduction and return to its originating obligation. [04-142, 04-145, 04-281, 04-282]

- MUST keep the financial subledger interface independent of stock operations. Accept externally valued movements with ownership, valuation date, cost layer, control totals and reconciliation hash. Reject missing or duplicated transfers. [04-052, 04-053, 04-228, 04-231]

- MUST provide versioned Division I, Division II, non-corporate and LLP views with comparatives, note drill-down, ageing and presentation-only rounding. Retain historical restatement capability for Ind AS 118. [04-047, 04-151, 04-207, 04-212, 04-220, 04-221]

- MUST prevent duplicate releases of performance obligations, depreciation, options, prepaid balances and lease schedules. Version each amendment and reverse only affected deltas. [04-063, 04-105, 04-108, 04-120]

- MUST keep closed periods locked against imports, MCP and UI writes. Require reason, approval and downstream return impact assessment for reopening. Reconcile next opening to signed prior close. [04-175, 04-356, 04-358]

- SHOULD preserve original vendor IDs, hierarchy, account names, category flags and mapping history. Require manual decisions for suspense, miscellaneous assets and unmatched parents. [04-158, 04-178, 04-193, 04-311]

- SHOULD match statements by account, currency, amount, instrument, date and party. Route ambiguity, splits and partial settlements to a review queue. [04-173, 04-359, 04-360]

- SHOULD support parallel cost allocations, budget variance, bill-level interest, controlled voucher numbering and scenario-only projections. [04-165, 04-167, 04-168, 04-169, 04-170]

- SHOULD add fund balances, grant evidence, permitted-use tests, departmental results and refundable-deposit ageing as independent reporting dimensions. [04-067, 04-157, 04-237, 04-238, 04-239]

- COULD compare a proposed policy version against posted history in a read-only simulation and show changed lines, tax timing and disclosure effects. [04-047, 04-170, 04-259]

## Sources

The following index links every source to the [JSONL evidence ledger](claims/04-accounting-rules-coa.jsonl). Source keys are local to this study. The claim register after it gives the exact supporting extracts, applicability dates if established and confidence. Where a quote is just a label or number, read it in its surrounding table, clause or standard. Counts on CSV sources are calculated from opened data records, with the header as a locator.

**Verification.** Python parsed all 402 objects. Using seed 26122026 on the sorted unique URL list, 18 distinct URLs were randomly reopened. All 101 associated quotes matched the retrieved text after correction. HTML uses visible text separated by spaces, PDF uses extracted text and repository files use raw text. In a separate earlier sample the hotel PDF required a browser recheck and two corrected double spaces.

| Key | Source | Class | Claim IDs |
| --- | --- | --- | --- |
| S01 | [Companies Act 2013 including Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) | primary | 04-001–007, 04-025–043, 04-209–227, 04-291–292, 04-295, 04-389–392 |
| S02 | [Partnership Act 1932](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) | primary | 04-008–012 |
| S03 | [LLP Act 2008](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) | primary | 04-013–017 |
| S04 | [ICAI applicability decision](https://www.icai.org/post/23950) | primary | 04-018–019 |
| S05 | [Multi-State Cooperative Societies Act](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf) | primary | 04-020–022 |
| S06 | [RBI earlier foreign office direction](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=10195) | primary | 04-023 |
| S07 | [RBI updated BO/LO direction](https://www.rbi.org.in/scriptS/BS_ViewMasDirections.aspx?id=10404) | primary | 04-024, 04-287–288 |
| S08 | [Gazette G.S.R. 1068(E)](https://egazette.gov.in/WriteReadData/2026/278961.pdf) | primary | 04-044–050, 04-293–294 |
| S09 | [ICAI AS 1](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=104) | primary | 04-051, 04-300 |
| S10 | [ICAI AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) | primary | 04-052–054, 04-231–232, 04-305, 04-378 |
| S11 | [ICAI AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) | primary | 04-055–057, 04-372–374 |
| S12 | [ICAI AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) | primary | 04-058–060, 04-085, 04-301 |
| S13 | [ICAI AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) | primary | 04-061–064, 04-289, 04-370 |
| S14 | [ICAI AS 11](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112) | primary | 04-065–066, 04-376 |
| S15 | [ICAI AS 12](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=113) | primary | 04-067–068 |
| S16 | [ICAI AS 15](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=116) | primary | 04-069, 04-233 |
| S17 | [ICAI AS 16](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=117) | primary | 04-070–071, 04-235 |
| S18 | [ICAI AS 19](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=120) | primary | 04-072–074, 04-290 |
| S19 | [ICAI AS 22](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=123) | primary | 04-075–077 |
| S20 | [ICAI AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127) | primary | 04-078–079, 04-393–397 |
| S21 | [ICAI AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) | primary | 04-080–084, 04-304, 04-375 |
| S22 | [ICAI Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18) | primary | 04-086–088, 04-379 |
| S23 | [ICAI Ind AS 10](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=21) | primary | 04-089 |
| S24 | [ICAI Ind AS 12](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=22) | primary | 04-090–091 |
| S25 | [ICAI Ind AS 16](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=23) | primary | 04-092–093, 04-371 |
| S26 | [ICAI Ind AS 20](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=25) | primary | 04-094 |
| S27 | [ICAI Ind AS 21](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=26) | primary | 04-095–096, 04-377 |
| S28 | [ICAI Ind AS 23](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=27) | primary | 04-097–098 |
| S29 | [ICAI Ind AS 37](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=36) | primary | 04-099–101 |
| S30 | [ICAI Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37) | primary | 04-102–103, 04-398–402 |
| S31 | [ICAI Ind AS 102](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=2) | primary | 04-104–105, 04-380 |
| S32 | [ICAI Ind AS 109](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=9) | primary | 04-106–107, 04-381 |
| S33 | [ICAI Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) | primary | 04-108–115, 04-236, 04-302–303, 04-382 |
| S34 | [ICAI Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) | primary | 04-116–121, 04-306, 04-383–384 |
| S35 | [Income-tax Act 2025 amended by Finance Act 2026](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) | primary | 04-122–130, 04-137, 04-361–369 |
| S36 | [Income Tax Department TDS and TCS guide](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) | primary | 04-131–136 |
| S37 | [CGST Act consolidated](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) | primary | 04-138–145, 04-228–230, 04-257–282, 04-308–310, 04-385–388 |
| S38 | [GST Council ITC flyer](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Input%20Tax%20Credit%20Mechanism-050819.pdf) | primary | 04-146–148 |
| S39 | [ICAI non-corporate guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) | primary | 04-149–154, 04-199, 04-201–205, 04-298–299 |
| S40 | [ICAI NPO teaching material](https://live.icai.org/bos/vcc/pdf/9_Financial_Statements_of_Not_For_Profit_Organisations.pdf) | primary | 04-155–157 |
| S41 | [Tally ledgers and groups](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) | official-vendor | 04-158–164, 04-311–338 |
| S42 | [Tally voucher types](https://help.tallysolutions.com/voucher-types-tally-2/) | official-vendor | 04-165 |
| S43 | [Tally multi-currency](https://help.tallysolutions.com/multi-currency-accounting-made-simple-with-tallyprime/) | official-vendor | 04-166 |
| S44 | [Tally cost centres](https://help.tallysolutions.com/cost-centre/) | official-vendor | 04-167, 04-197 |
| S45 | [Tally interest](https://help.tallysolutions.com/interest-calculation-tally/) | official-vendor | 04-168, 04-198 |
| S46 | [Tally budgets](https://help.tallysolutions.com/budgets/) | official-vendor | 04-169 |
| S47 | [Tally scenarios](https://help.tallysolutions.com/scenarios/) | official-vendor | 04-170 |
| S48 | [Tally outstanding references](https://help.tallysolutions.com/receivables-payables-tracking-methods/) | official-vendor | 04-171–172 |
| S49 | [Tally bank setup](https://help.tallysolutions.com/bank-recon-setup/) | official-vendor | 04-173 |
| S50 | [Tally split FAQ](https://help.tallysolutions.com/split-company-data-in-tallyprime-faq/) | official-vendor | 04-174 |
| S51 | [Zoho Books India locks](https://www.zoho.com/in/books/help/accountant/transaction-lock.html) | official-vendor | 04-175 |
| S52 | [Zoho Books India chart](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) | official-vendor | 04-176–177, 04-341–343 |
| S53 | [BUSY chart FAQ](https://busy.in/faqs/configurations/master-configuration/142) | official-vendor | 04-178 |
| S54 | [Marg ERP account groups](https://care.margcompusoft.com/margerp/account-groups/10982/1/null) | official-vendor | 04-179–183 |
| S55 | [Marg default groups](https://care.margcompusoft.com/margerp/copy/2780/1/if-all-account-groups-does-not-display-while-creating-ledger-then-how-to-resolve-it-in-marg-software) | official-vendor | 04-184 |
| S56 | [Vyapar journal](https://vyaparapp.in/videos/how-to-do-journal-entry) | official-vendor | 04-185 |
| S57 | [ERPNext India JSON](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) | official-vendor | 04-186–189, 04-344–353 |
| S58 | [Odoo India basic CSV](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in.csv) | official-vendor | 04-190–192, 04-339 |
| S59 | [Odoo India Schedule III CSV](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv) | official-vendor | 04-193–194, 04-340 |
| S60 | [BUSY group FAQ](https://busy.in/faqs/configurations/master-configuration/184/) | official-vendor | 04-195 |
| S61 | [BUSY sale and purchase FAQ](https://busy.in/faqs/configurations/master-configuration/190/) | official-vendor | 04-196 |
| S62 | [ICAI 2024–25 relaxation](https://www.icai.org/post/asb-announ-190925) | primary | 04-200 |
| S63 | [ICAI LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) | primary | 04-206–208 |
| S64 | [ICAI Ind AS 19](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=24) | primary | 04-234, 04-307 |
| S65 | [HFTP USALI 12 presentation](https://hftp.org/downloads/documents/usali/usali12_presentation.pdf) | primary | 04-237–239 |
| S66 | [ICAI compendium appendix I](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) | primary | 04-240–250 |
| S67 | [PIB corporate Ind AS roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) | primary | 04-251–256 |
| S68 | [MSCS amendment 2023](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf) | primary | 04-283–286 |
| S69 | [Standalone older Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/136f58e9-1215-4416-83e8-55ad6eb7e8f7/content) | primary | 04-296 |
| S70 | [CGST Act original](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf) | primary | 04-297 |
| S71 | [Tally post-dated vouchers](https://help.tallysolutions.com/accounting-entry-tally/) | official-vendor | 04-354–355 |
| S72 | [Tally year transition](https://help.tallysolutions.com/moving-to-the-next-financial-year-india-change-current-period/) | official-vendor | 04-356–358 |
| S73 | [Tally auto reconciliation](https://help.tallysolutions.com/auto-bank-reconciliation/) | official-vendor | 04-359–360 |

### Claim register

#### Entity and basis

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-001 | Companies Act §128(1) requires accrual and double entry. | S01 | — | high | “accrual basis and according to the double entry system” |
| 04-002 | §128(2) permits branch books with periodic summaries to the company. | S01 | — | high | “proper summarized returns periodically” |
| 04-003 | §128(5) general company books retention baseline is eight financial years, subject to the section's exceptions. | S01 | — | high | “not less than eight financial years” |
| 04-004 | §2(40) cash-flow omission option includes OPCs, small and dormant companies. | S01 | — | high | “may not include the cash flow statement” |
| 04-005 | §8 objects test includes application of profits to objects. | S01 | — | high | “apply its profits” |
| 04-006 | §8 includes intent to prohibit dividends to members. | S01 | — | high | “prohibit the payment of any dividend” |
| 04-007 | §52(1) routes issue premium to the securities premium account. | S01 | — | high | “transferred to a “securities premium account”” |
| 04-008 | Partnership Act §13 defaults yield to the partners' contract. | S02 | — | high | “Subject to contract between the partners” |
| 04-009 | §13(a) defaults to no remuneration for participation. | S02 | — | high | “not entitled to receive remuneration” |
| 04-010 | §13(b) defaults to equal profit and loss shares. | S02 | — | high | “share equally in the profits” |
| 04-011 | §13(c) where capital interest is due it defaults to payment only from profits. | S02 | — | high | “payable only out of profits” |
| 04-012 | §13(d) default on business payments or advances beyond agreed capital is 6% p.a. | S02 | — | high | “rate of six per cent.” |
| 04-013 | LLP Act §34 allows cash or accrual with double entry. | S03 | — | high | “cash basis or accrual basis and according to double entry” |
| 04-014 | §34(2) gives six months from financial year end to prepare the Statement of Account and Solvency. | S03 | — | high | “within a period of six months” |
| 04-015 | §23 refers uncovered matters to the First Schedule. | S03 | — | high | “as are set-out in the First Schedule” |
| 04-016 | LLP First Schedule item 2 defaults to equal capital and profit shares. | S03 | — | high | “share equally in the capital, profits” |
| 04-017 | LLP First Schedule item 6 defaults to no remuneration for acting in management or the business. | S03 | — | high | “No partner shall be entitled to remuneration” |
| 04-018 | ICAI non-corporate and LLP guidance phase I covers turnover over ₹5 crore for periods beginning from April 2025. | S04 | 2025-04-01 | high | “Entities whose turnover exceeds Rs. 5 crores” |
| 04-019 | ICAI phase II covers all entities in the announcement's scope for periods starting from April 2026. | S04 | 2026-04-01 | high | “April 1, 2026. All entities” |
| 04-020 | Ministry compilation §63(1)(a) specifies minimum 25% of multi-state cooperative net profits to reserve. | S05 | — | medium | “not less than twenty-five per cent” |
| 04-021 | Same compilation §63(1)(b) specifies 1% for cooperative education. | S05 | — | medium | “credit one per cent, to cooperative education fund” |
| 04-022 | Same compilation §63(1)(c) specifies at least 10% to reserve for unforeseen losses. | S05 | — | medium | “not less than ten per cent” |
| 04-023 | RBI direction B.1 bars liaison office income in India. | S06 | — | medium | “cannot earn any income in India” |
| 04-024 | RBI direction lists software development in India for branches subject to permission conditions. | S07 | — | medium | “development of software in India” |

#### Schedule III

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-025 | Division I presents share application money pending allotment separately. | S01 | — | high | “Share application money pending” |
| 04-026 | Division I reserves include an options account. | S01 | — | high | “Share Options Outstanding Account” |
| 04-027 | Division I contains short-term loans and advances. | S01 | — | high | “Short-term loans and advances” |
| 04-028 | Division I differentiates dues to micro and small suppliers in trade payables. | S01 | — | high | “micro enterprises and small” |
| 04-029 | Schedule III calls for ageing of trade receivables. | S01 | — | high | “Trade Receivables ageing schedule” |
| 04-030 | Division II includes a separate trade payable ageing schedule. | S01 | — | high | “For trade payables due for payment” |
| 04-031 | Schedule III includes ageing of capital work in progress. | S01 | — | high | “For Capital-work-in progress” |
| 04-032 | Current classification tests include realisation within 12 months after reporting. | S01 | — | high | “realised within twelve months” |
| 04-033 | Default operating cycle if unidentifiable is twelve months. | S01 | — | high | “assumed to have a duration of twelve” |
| 04-034 | Division I expense presentation includes materials consumed. | S01 | — | high | “Cost of materials consumed” |
| 04-035 | Division I presents purchases of trading stock. | S01 | — | high | “Purchases of Stock-in-Trade” |
| 04-036 | Schedule III expense headings include finance costs. | S01 | — | high | “Finance costs” |
| 04-037 | Division II presents financial assets. | S01 | — | high | “Financial Assets” |
| 04-038 | Division II identifies investment property. | S01 | — | high | “Investment Property” |
| 04-039 | Division II identifies current tax assets net. | S01 | — | high | “Current Tax Assets (Net)” |
| 04-040 | Division II explicitly presents lease liabilities. | S01 | — | high | “Lease liabilities” |
| 04-041 | Division II calls for changes in equity. | S01 | — | high | “STATEMENT OF CHANGES IN EQUITY” |
| 04-042 | Division II classifies retained earnings within other equity. | S01 | — | high | “negative balance of retained earnings” |
| 04-043 | Division II includes OCI in performance reporting. | S01 | — | high | “Other Comprehensive Income” |
| 04-044 | G.S.R. 1068(E) notification dated 16 December 2026 issues the Ind AS second amendment. | S08 | 2027-04-01 | high | “G.S.R. 1068(E)” |
| 04-045 | Second Amendment Rules commence 1 April 2027. | S08 | 2027-04-01 | high | “come into force on the 1st day of April, 2027” |
| 04-046 | Ind AS 118 C1 applies for annual periods starting from April 2027. | S08 | 2027-04-01 | high | “annual reporting periods beginning on or after 1” |
| 04-047 | Ind AS 118 C2 mandates retrospective application under Ind AS 8 with specified relief. | S08 | 2027-04-01 | high | “apply this Standard retrospectively applying Ind AS 8” |
| 04-048 | Ind AS 118 ¶47 uses five profit or loss categories. | S08 | 2027-04-01 | high | “one of five categories” |
| 04-049 | Ind AS 118 ¶69 includes operating profit or loss. | S08 | 2027-04-01 | high | “operating profit or loss (see paragraph 70)” |
| 04-050 | ¶69(b) includes profit or loss before financing and income taxes subject to ¶73. | S08 | 2027-04-01 | high | “profit or loss before financing and income taxes” |

#### AS

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-051 | Accrual records revenue and cost when earned or incurred. | S09 | — | high | “recognised as they are earned or incurred” |
| 04-052 | AS 2 ¶5 values inventory at lower of cost and NRV. | S10 | — | high | “lower of cost and net realisable value” |
| 04-053 | Fixed production overhead allocation uses normal capacity. | S10 | — | high | “normal capacity of the production facilities” |
| 04-054 | AS 2 permits FIFO or weighted average for inventory outside specific identification. | S10 | — | high | “first-in, first-out (FIFO), or weighted average” |
| 04-055 | Reliable construction outcomes use stage of completion. | S11 | — | high | “stage of completion of the contract activity” |
| 04-056 | Expected construction loss goes to expense immediately. | S11 | — | high | “recognised as an expense immediately” |
| 04-057 | Retentions represent withheld progress bill amounts. | S11 | — | high | “Retentions are amounts of progress billings” |
| 04-058 | AS 9 goods sale recognition considers significant ownership risks and rewards. | S12 | — | high | “transfer of significant risks and rewards” |
| 04-059 | AS 9 agency revenue is commission. | S12 | — | high | “revenue is the amount of commission” |
| 04-060 | AS 9 services generally follow performance. | S12 | — | high | “as the service is performed” |
| 04-061 | PPE cost includes directly attributable preparation costs. | S13 | — | high | “directly attributable to bringing the asset” |
| 04-062 | Significant components depreciate separately. | S13 | — | high | “should be depreciated separately” |
| 04-063 | AS 10 ¶57 starts depreciation on availability for use. | S13 | — | high | “Depreciation of an asset begins when it is available for use” |
| 04-064 | AS 10 derecognises PPE on disposal. | S13 | — | high | “derecognised (a) on disposal” |
| 04-065 | Initial FX translation looks to transaction date. | S14 | — | high | “at the date of the transaction” |
| 04-066 | AS 11 monetary items generally use closing rate. | S14 | — | high | “monetary items should be reported using the closing rate” |
| 04-067 | Grant recognition tests reasonable assurance of compliance. | S15 | — | high | “reasonable assurance that the enterprise will comply” |
| 04-068 | AS 12 allows deferred income treatment for depreciable asset grants. | S15 | — | high | “depreciable assets are treated as deferred income” |
| 04-069 | Short-term employee obligation measurement uses undiscounted benefits. | S16 | — | high | “undiscounted amount of short-term employee benefits” |
| 04-070 | Qualifying directly attributable borrowing costs enter asset cost. | S17 | — | high | “capitalised as part of the cost of that asset” |
| 04-071 | Stop capitalisation when substantially all preparation is complete. | S17 | — | high | “should cease when substantially all” |
| 04-072 | Finance lease classification turns on substantial transfer of risks and rewards. | S18 | — | high | “transfers substantially all the risks and rewards” |
| 04-073 | Lessee recognises finance lease asset and liability. | S18 | — | high | “an asset and a liability should be” |
| 04-074 | Operating lessee expense generally uses a straight line over term. | S18 | — | high | “straight line basis over the lease term” |
| 04-075 | Deferred tax is based on timing differences. | S19 | — | high | “tax effect of timing differences” |
| 04-076 | Ordinary DTA test uses reasonable certainty of future taxable income. | S19 | — | high | “reasonable certainty of their realisation” |
| 04-077 | Unabsorbed depreciation or carryforward tax losses invoke virtual certainty backed by convincing evidence. | S19 | — | high | “virtual certainty, supported by convincing evidence” |
| 04-078 | Research phase cannot generate a recognised internally created intangible. | S20 | — | high | “No intangible asset arising from research” |
| 04-079 | Development recognition requires demonstration of technical feasibility among other tests. | S20 | — | high | “technical feasibility of completing the intangible asset” |
| 04-080 | Provision recognition requires present obligation from past event. | S21 | — | high | “a present obligation that arises from past events” |
| 04-081 | Recognition also requires reliable estimation. | S21 | — | high | “a reliable estimate can be made” |
| 04-082 | Provision measured at best estimate. | S21 | — | high | “provision should be the best estimate” |
| 04-083 | Generally no discounting except specified decommissioning and similar liabilities. | S21 | — | high | “not be discounted to its present value except” |
| 04-084 | ¶14 also requires probable outflow. | S21 | — | high | “it is probable that an outflow” |
| 04-085 | Service methods include proportionate completion and completed service contract. | S12 | — | high | “completion method or by the completed service contract method” |

#### Ind AS

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-086 | Ind AS 2 ¶9 uses lower of cost and NRV. | S22 | — | high | “lower of cost and net realisable value” |
| 04-087 | FIFO and weighted average are cost formula options for applicable items. | S22 | — | high | “first-in, first-out (FIFO) or weighted average” |
| 04-088 | Ind AS 2 contemplates write-down reversal on increased NRV. | S22 | — | high | “reversal of any write-down of inventories” |
| 04-089 | Post-period declaration does not establish dividend liability at reporting date. | S23 | — | high | “shall not recognise those dividends as a liability” |
| 04-090 | Temporary differences start from balance sheet carrying amounts versus tax bases. | S24 | — | high | “Temporary differences are differences between the carrying amount” |
| 04-091 | Deductible temporary difference DTA generally requires probable taxable profit. | S24 | — | high | “probable that taxable profit will be available” |
| 04-092 | Depreciation begins at availability for use. | S25 | — | high | “Depreciation of an asset begins when it is available for use” |
| 04-093 | Significant PPE parts depreciate separately. | S25 | — | high | “shall be depreciated separately” |
| 04-094 | Recognition requires reasonable assurance of compliance and receipt. | S26 | — | high | “shall not be recognised until there is reasonable assurance” |
| 04-095 | Functional currency reflects the primary economic environment. | S27 | — | high | “currency of the primary economic environment” |
| 04-096 | Monetary FX balances translate at closing rate. | S27 | — | high | “monetary items shall be translated using the closing rate” |
| 04-097 | Directly attributable qualifying borrowing costs capitalise. | S28 | — | high | “shall capitalise borrowing costs that are directly attributable” |
| 04-098 | Extended suspension of active development generally suspends capitalisation. | S28 | — | high | “suspend capitalisation of borrowing costs during extended periods” |
| 04-099 | Present obligation can be legal or constructive. | S29 | — | high | “present obligation (legal or constructive)” |
| 04-100 | ¶45 discounts provisions when time value matters materially. | S29 | — | high | “time value of money is material” |
| 04-101 | ¶45 uses expected settlement spending at present value. | S29 | — | high | “present value of the expenditures” |
| 04-102 | No intangible recognised from research. | S30 | — | high | “No intangible asset arising from research” |
| 04-103 | Development tests include feasibility. | S30 | — | high | “technical feasibility of completing the intangible asset” |
| 04-104 | Equity-settled services generate a corresponding equity increase. | S31 | — | high | “corresponding increase in equity” |
| 04-105 | Service vesting requires recognition over service delivery. | S31 | — | high | “as they are rendered by the counterparty during the vesting period” |
| 04-106 | Under ¶5.5.15 specified receivables use lifetime ECL. | S32 | — | high | “shall always measure the loss allowance at an amount equal to lifetime expected credit losses” |
| 04-107 | ¶5.4.1 calculates interest revenue using effective interest subject to exceptions. | S32 | — | high | “using the effective interest method” |
| 04-108 | Revenue follows promised transfer satisfying performance obligations. | S33 | — | high | “performance obligation by transferring” |
| 04-109 | General allocation uses relative standalone selling prices. | S33 | — | high | “relative stand-alone selling price basis” |
| 04-110 | ¶35(a) considers simultaneous receipt and consumption. | S33 | — | high | “simultaneously receives and consumes” |
| 04-111 | ¶35(b) considers customer control of created or enhanced asset. | S33 | — | high | “that the customer controls as the asset is created” |
| 04-112 | ¶35(c) combines lack of alternative use with enforceable payment right. | S33 | — | high | “enforceable right to payment for performance completed to date” |
| 04-113 | Advance due or paid before transfer may generate contract liability at earlier trigger. | S33 | — | high | “contract liability when the payment is made” |
| 04-114 | Unconditional consideration rights present as receivables. | S33 | — | high | “rights to consideration separately as a receivable” |
| 04-115 | Agent recognises expected fee or commission for arranging supply. | S33 | — | high | “fee or commission to which it expects to be entitled” |
| 04-116 | ¶22 general lessee model recognises ROU and lease liability at commencement. | S34 | — | high | “shall recognise a right-of- use asset and a lease liability” |
| 04-117 | Short-term definition caps term at 12 months at commencement. | S34 | — | high | “12 months or less” |
| 04-118 | Purchase option excludes short-term status. | S34 | — | high | “purchase option is not a short-term lease” |
| 04-119 | Low-value underlying asset leases are eligible for election. | S34 | — | high | “underlying asset is of low value” |
| 04-120 | Initial liability uses PV of unpaid lease payments. | S34 | — | high | “present value of the lease payments” |
| 04-121 | Subsequent liability increases for interest. | S34 | — | high | “increasing the carrying amount to reflect interest” |

#### Tax

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-122 | Income-tax Act 2025 §1 general commencement 1 April 2026 subject to exceptions. | S35 | 2026-04-01 | high | “come into force on the 1st April,” |
| 04-123 | §276(1) business or professional and other-source income generally uses regular cash or mercantile method. | S35 | 2026-04-01 | high | “cash or mercantile system” |
| 04-124 | §276(2) authorises notified computation and disclosure standards. | S35 | 2026-04-01 | high | “may notify income computation” |
| 04-125 | §35(e)(i) excludes non-working partner remuneration from deduction. | S35 | 2026-04-01 | high | “not a working partner” |
| 04-126 | §35(e)(ii) tests period-specific partnership deed authority for remuneration and interest. | S35 | 2026-04-01 | high | “not authorised by the partnership deed” |
| 04-127 | §35(e)(iii) working partner aggregate first slab is ₹600,000 book profit or loss case. | S35 | 2026-04-01 | high | “600000 of the book profit” |
| 04-128 | First slab deduction ceiling uses greater of ₹300,000 and 90% of applicable book profit. | S35 | 2026-04-01 | high | “300000 or at the rate of 90%” |
| 04-129 | Remaining book profit uses 60%. | S35 | 2026-04-01 | high | “balance of the book profit, at the rate of 60%” |
| 04-130 | §35(e)(iv) applies 12% simple annual partner interest limit with representative-capacity qualifications. | S35 | 2026-04-01 | high | “12% simple interest per annum” |
| 04-131 | Department maps former 194T to §393(3) table item 7. | S36 | 2026-04-01 | high | “SECTION 393(3) [Table Sl. No. 7]” |
| 04-132 | Partner payment coverage includes salary, remuneration, commission, bonus and interest. | S36 | 2026-04-01 | high | “salary, remuneration, commission,” |
| 04-133 | Department explicitly includes capital account credits. | S36 | 2026-04-01 | high | “including capital account” |
| 04-134 | Partner TDS ordinary rate 10% on aggregate. | S36 | 2026-04-01 | high | “10% of the aggregate” |
| 04-135 | Threshold is ₹20,000 per partner for the tax year and crossing brings full covered amount in. | S36 | 2026-04-01 | high | “prescribed threshold of ₹20,000 is exceeded” |
| 04-136 | Department gives 20% if PAN not furnished. | S36 | 2026-04-01 | high | “deducted at the rate of 20%” |
| 04-137 | §393(3)(c) uses payment timing subject to specified alternatives. | S35 | 2026-04-01 | high | “at the time of payment thereof” |
| 04-138 | CGST §2(98) reverse charge places liability on recipient. | S37 | — | high | “liability to pay tax by the recipient” |
| 04-139 | §16(2) tests possession of qualifying documents. | S37 | — | high | “possession of a tax invoice or debit note” |
| 04-140 | §16 excludes specified reverse-charge supplies from supplier-payment proviso. | S37 | — | high | “the supplies on which tax is payable on reverse charge” |
| 04-141 | §16(3) disallows ITC on qualifying tax component claimed in depreciation. | S37 | — | high | “tax credit on the said tax component shall not be allowed” |
| 04-142 | §25 treats multiple registrations as distinct. | S37 | — | high | “registration, be treated as distinct persons” |
| 04-143 | Schedule I item 2 covers business supplies between distinct persons without consideration. | S37 | — | high | “between related persons or between distinct” |
| 04-144 | §34(1) includes goods returns among credit note grounds. | S37 | — | high | “where the goods supplied are returned” |
| 04-145 | §52 operator collection considers net taxable supplies where operator collects consideration. | S37 | — | high | “net value of taxable supplies made” |
| 04-146 | Council flyer illustrates 180-day supplier payment test. | S38 | — | medium | “within 180 days from the date of issue” |
| 04-147 | Flyer describes credit re-availment on payment. | S38 | — | medium | “amount is paid, the recipient will be entitled to avail” |
| 04-148 | Flyer disallows CGST credit against SGST or UTGST. | S38 | — | medium | “Credit of CGST cannot be used for payment of SGST/UTGST” |
| 04-361 | Resident table ordinary TDS trigger includes payee credit. | S35 | 2026-04-01 | high | “time of credit of such income or sum” |
| 04-362 | Payment and credit use earlier trigger subject to exceptions. | S35 | 2026-04-01 | high | “by any other mode, whichever is earlier” |
| 04-363 | Tax deducted or collected and remitted is treated as payment on behalf of the person covered. | S35 | 2026-04-01 | high | “as payment of tax on behalf of the person” |
| 04-364 | §394(1) collection generally compares account debit with receipt, earlier first. | S35 | 2026-04-01 | high | “at the time of debiting of the amount payable” |
| 04-365 | §394(1) table item 4 scrap sale seller rate is 2% where applicable. | S35 | 2026-04-01 | high | “Sale of scrap. Seller. 88[2%]” |
| 04-366 | §394(1) item 6 covers motor vehicles and notified goods when consideration exceeds ₹10 lakh. | S35 | 2026-04-01 | high | “Sale consideration exceeding ten lakh” |
| 04-367 | Item 6 seller rate is 1%. | S35 | 2026-04-01 | high | “Seller. 1%” |

#### Templates and reporting

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-149 | ICAI final guidance lists sole proprietorships. | S39 | — | medium | “Sole proprietorship firms” |
| 04-150 | Guidance includes HUF. | S39 | — | medium | “Hindu Undivided Family” |
| 04-151 | Guidance includes owner capital and current account information. | S39 | — | medium | “For each owner capital/current account” |
| 04-152 | Guidance owner movement note includes contributions. | S39 | — | medium | “capital Introduced/Contributed during the year” |
| 04-153 | Guidance asks for withdrawal movement. | S39 | — | medium | “withdrawals during the year” |
| 04-154 | Guidance includes owner profit or loss shares in percent and amount. | S39 | — | medium | “share of profit or loss for the year” |
| 04-155 | ICAI teaching material describes receipts and payments as classified cash summary. | S40 | — | medium | “classified summary of cash receipts and payments” |
| 04-156 | Income and expenditure account adjusts for outstanding items. | S40 | — | medium | “outstanding items of income and expenditure” |
| 04-157 | Teaching illustration separates capital and special purpose funds. | S40 | — | medium | “Capital Fund / Special Purpose Fund” |

#### Vendor

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-158 | TallyPrime provides two predefined ledgers. | S41 | — | high | “two predefined ledgers” |
| 04-159 | Their names are Cash and Profit and Loss. | S41 | — | high | “Cash & Profit and Loss” |
| 04-160 | TallyPrime provides 28 default groups. | S41 | — | high | “28 predefined groups” |
| 04-161 | Fifteen are primary. | S41 | — | high | “15 are primary groups” |
| 04-162 | Thirteen are subgroups. | S41 | — | high | “13 are subgroups” |
| 04-163 | P&L carries previous result as opening balance. | S41 | — | high | “profit or loss from the previous year is carried forward” |
| 04-164 | Ledger opening balance can be entered at books start. | S41 | — | high | “opening balance as on the books beginning day” |
| 04-165 | Voucher numbering choices include automatic with override, manual and multi-user auto. | S42 | — | high | “Automatic (Manual Override) , Manual , or Multi-user Auto” |
| 04-166 | Exchange rates can be dated. | S43 | — | high | “exchange rates for specific dates” |
| 04-167 | Cost centres support parallel allocation. | S44 | — | high | “parallel allocation” |
| 04-168 | Transaction-wise interest relies on bill-wise details. | S45 | — | high | “Bill-wise Details if you want to calculate interest transaction-wise” |
| 04-169 | Budgets support three target classes. | S46 | — | high | “budgets for ledgers, groups, and cost centres” |
| 04-170 | Scenarios can compare optional payments with actuals. | S47 | — | high | “Scenario for Optional Payments” |
| 04-171 | New Ref creates and Against Ref adjusts an outstanding reference. | S48 | — | high | “New Ref : Create a new reference. Against Ref” |
| 04-172 | On Account need not link to a bill. | S48 | — | high | “without linking it to a specific invoice” |
| 04-173 | Bank setup supports automatic exact match reconciliation. | S49 | — | high | “Automatically Reconcile Exact Matches” |
| 04-174 | Data split does not carry forward sales or purchase orders. | S50 | — | high | “cannot carry forward your Sales Order or Purchase Order” |
| 04-175 | Zoho Books supports per-module transaction locking. | S51 | — | high | “lock transactions by individual modules” |
| 04-176 | Zoho India asset types include clearing, AR and DTA. | S52 | — | high | “Payment Clearing , Accounts Receivable and Deferred Tax Asset” |
| 04-177 | Liability types include overseas tax, AP and DTL. | S52 | — | high | “Overseas Tax Payable , Accounts Payable and Deferred Tax Liability” |
| 04-178 | BUSY FAQ describes grouping in chart view. | S53 | — | high | “under account groups in chart of account” |
| 04-179 | Marg ERP documents a predefined group list. | S54 | — | high | “A predefined 'Groups' list” |
| 04-180 | Marg includes sales-side field staff. | S54 | — | high | “Sundry Debtors (Field Staff)” |
| 04-181 | Marg identifies an expenses payable subgroup. | S54 | — | high | “Sundry Creditors (Expenses Payable)” |
| 04-182 | Marg references manufacturer creditors. | S54 | — | high | “Sundry Creditors (Manufacturers A/C)” |
| 04-183 | Marg references supplier creditors. | S54 | — | high | “Sundry Creditors (Suppliers)” |
| 04-184 | Marg documents a utility to copy default groups. | S55 | — | high | “Copy > Default Account Groups” |
| 04-185 | Vyapar journal help names pre-created debtor, creditor and bank accounts. | S56 | — | high | “already created — like Debtors, Creditors, and Bank Accounts” |
| 04-186 | ERPNext develop includes an India-specific chart. | S57 | — | high | “India - Chart of Accounts” |
| 04-187 | ERPNext labels the asset root Application of Funds. | S57 | — | high | “Application of Funds (Assets)” |
| 04-188 | ERPNext liability root is Source of Funds. | S57 | — | high | “Source of Funds (Liabilities)” |
| 04-189 | Debtors carry Receivable type. | S57 | — | high | “"account_type": "Receivable"” |
| 04-190 | Odoo 20 India CSV includes separate PoS debtors with reconciliation enabled. | S58 | — | high | “"Debtors (PoS)","asset_receivable","","True"” |
| 04-191 | Odoo uses a current asset for SGST receivable. | S58 | — | high | “"SGST Receivable","asset_current"” |
| 04-192 | Odoo uses current asset for TDS receivable. | S58 | — | high | “"TDS Receivable","asset_current"” |
| 04-193 | Odoo India Schedule III variant includes parent references. | S59 | — | high | “"parent_id","name","account_type"” |
| 04-194 | Odoo Schedule III template tags share capital. | S59 | — | high | “l10n_in.account_tag_share_capital” |
| 04-195 | BUSY confirms predefined debtor, creditor and expense groups. | S60 | — | high | “predefined account groups such as Sundry Debtors, Sundry Creditors, Expenses” |
| 04-196 | BUSY pre-creates sale and purchase accounts per company. | S61 | — | high | “default accounts for sale and purchase are already created” |
| 04-197 | Tally cost categories support allocation across multiple centres. | S44 | — | high | “Use Cost Categories in TallyPrime” |
| 04-198 | Advanced interest parameters support changing rates. | S45 | — | high | “when the interest rate changes periodically” |
| 04-311 | TallyPrime primary group Branch/Divisions appears in Balance Sheet. | S41 | — | high | “Branch/Divisions Balance Sheet” |
| 04-312 | TallyPrime places Bank Accounts under Current Assets. | S41 | — | high | “Bank Accounts Current Assets” |
| 04-313 | TallyPrime primary group Capital Account appears in Balance Sheet. | S41 | — | high | “Capital Account Balance Sheet” |
| 04-314 | TallyPrime places Bank OD A/c under Loans (Liability). | S41 | — | high | “Bank OD A/c Loans (Liability)” |
| 04-315 | TallyPrime primary group Current Assets appears in Balance Sheet. | S41 | — | high | “Current Assets Balance Sheet” |
| 04-316 | TallyPrime places Cash-in-hand under Current Assets. | S41 | — | high | “Cash-in-hand Current Assets” |
| 04-317 | TallyPrime primary group Current Liabilities appears in Balance Sheet. | S41 | — | high | “Current Liabilities Balance Sheet” |
| 04-318 | TallyPrime places Deposits (Asset) under Current Assets. | S41 | — | high | “Deposits (Asset) Current Assets” |
| 04-319 | TallyPrime primary group Direct Expenses appears in Profit & Loss A/c. | S41 | — | high | “Direct Expenses Profit & Loss A/c” |
| 04-320 | TallyPrime places Duties & Taxes under Current Liabilities. | S41 | — | high | “Duties & Taxes Current Liabilities” |
| 04-321 | TallyPrime primary group Direct Incomes appears in Profit & Loss A/c. | S41 | — | high | “Direct Incomes Profit & Loss A/c” |
| 04-322 | TallyPrime places Loans & Advances (Asset) under Current Assets. | S41 | — | high | “Loans & Advances (Asset) Current Assets” |
| 04-323 | TallyPrime primary group Fixed Assets appears in Balance Sheet. | S41 | — | high | “Fixed Assets Balance Sheet” |
| 04-324 | TallyPrime places Provisions under Current Liabilities. | S41 | — | high | “Provisions Current Liabilities” |
| 04-325 | TallyPrime primary group Indirect Expenses appears in Profit & Loss A/c. | S41 | — | high | “Indirect Expenses Profit & Loss A/c” |
| 04-326 | TallyPrime places Reserves & Surplus under Capital Account. | S41 | — | high | “Reserves & Surplus Capital Account” |
| 04-327 | TallyPrime primary group Indirect Incomes appears in Profit & Loss A/c. | S41 | — | high | “Indirect Incomes Profit & Loss A/c” |
| 04-328 | TallyPrime places Secured Loans under Loans (Liability). | S41 | — | high | “Secured Loans Loans (Liability)” |
| 04-329 | TallyPrime primary group Investments appears in Balance Sheet. | S41 | — | high | “Investments Balance Sheet” |
| 04-330 | TallyPrime places Stock-in-hand under Current Assets. | S41 | — | high | “Stock-in-hand Current Assets” |
| 04-331 | TallyPrime primary group Loans (Liability) appears in Balance Sheet. | S41 | — | high | “Loans (Liability) Balance Sheet” |
| 04-332 | TallyPrime places Sundry Creditors under Current Liabilities. | S41 | — | high | “Sundry Creditors Current Liabilities” |
| 04-333 | TallyPrime primary group Misc. Expenses (ASSET) appears in Balance Sheet. | S41 | — | high | “Misc. Expenses (ASSET) Balance Sheet” |
| 04-334 | TallyPrime places Sundry Debtors under Current Assets. | S41 | — | high | “Sundry Debtors Current Assets” |
| 04-335 | TallyPrime primary group Purchase Accounts appears in Profit & Loss A/c. | S41 | — | high | “Purchase Accounts Profit & Loss A/c” |
| 04-336 | TallyPrime places Unsecured Loans under Loans (Liability). | S41 | — | high | “Unsecured Loans Loans (Liability)” |
| 04-337 | TallyPrime primary group Sales Accounts appears in Profit & Loss A/c. | S41 | — | high | “Sales Accounts Profit & Loss A/c” |
| 04-338 | TallyPrime primary group Suspense A/c appears in Balance Sheet. | S41 | — | high | “Suspense A/c Balance Sheet” |
| 04-339 | Odoo 20 India base template has 113 CSV records excluding header, counting parent rows where present. | S58 | — | medium | “"id","name","account_type","tag_ids","reconcile","non_trade"” |
| 04-340 | Odoo 20 India Schedule III template has 285 CSV records excluding header, counting parent rows where present. | S59 | — | medium | “"id","parent_id","name","account_type","tag_ids","reconcile","non_trade"” |
| 04-341 | Zoho default type list includes Other Asset , Other Current Assets , Cash , Bank , Fixed Asset , Stock. | S52 | — | high | “Other Asset , Other Current Assets , Cash , Bank , Fixed Asset , Stock” |
| 04-342 | Zoho default type list includes Other Current Liability , Credit Card , Long Term Liability , Other Liability. | S52 | — | high | “Other Current Liability , Credit Card , Long Term Liability , Other Liability” |
| 04-343 | Zoho default type list includes Equity Equity Income Income and Other Income Expense Expense. | S52 | — | high | “Equity Equity Income Income and Other Income Expense Expense” |
| 04-344 | ERPNext India chart includes Direct Income. | S57 | — | high | “"Direct Income"” |
| 04-345 | ERPNext India chart includes Indirect Income. | S57 | — | high | “"Indirect Income"” |
| 04-346 | ERPNext India chart includes Stock Expenses. | S57 | — | high | “"Stock Expenses"” |
| 04-347 | ERPNext India chart includes Cost of Goods Sold. | S57 | — | high | “"Cost of Goods Sold"” |
| 04-348 | ERPNext India chart includes Reserves and Surplus. | S57 | — | high | “"Reserves and Surplus"” |
| 04-349 | ERPNext India chart includes Capital Account. | S57 | — | high | “"Capital Account"” |
| 04-350 | ERPNext India chart includes Current Liabilities. | S57 | — | high | “"Current Liabilities"” |
| 04-351 | ERPNext India chart includes Sales. | S57 | — | high | “"Sales"” |
| 04-352 | ERPNext India chart includes Service. | S57 | — | high | “"Service"” |
| 04-353 | ERPNext India chart includes Temporary Accounts. | S57 | — | high | “"Temporary Accounts"” |
| 04-354 | TallyPrime post-dated vouchers defer ledger impact. | S71 | — | high | “without affecting your regular books of accounts immediately” |
| 04-355 | The last entry date reaching the voucher date triggers ledger update. | S71 | — | high | “date of the last entry reaches or passes the voucher date” |
| 04-356 | Changing TallyPrime current period automatically carries balances. | S72 | — | high | “balances from the previous financial year are carried forward automatically” |
| 04-357 | Split retains a copy and produces child companies. | S72 | — | high | “original Company data is retained as a copy” |
| 04-358 | New-company workflow allows importing openings. | S72 | — | high | “Import Opening Balances from Old Company” |
| 04-359 | TallyPrime potential match analysis uses instrument date, amount and party. | S73 | — | high | “Instrument Date, Amount, and Party” |
| 04-360 | Bank reconciliation can be partial. | S73 | — | high | “transactions will be partially reconciled” |

#### Additional reporting

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-199 | Original ICAI note states periods from April 2024, subsequently relaxed. | S39 | 2024-04-01 | high | “or after April 1, 2024” |
| 04-200 | ICAI subsequently permits voluntary use in 2024–25. | S62 | 2024-04-01 | high | “applied voluntarily for annual reporting period 2024-25” |
| 04-201 | Note defers to specifically prescribed formats or principles. | S39 | — | high | “specifically prescribed by the relevant Statute or Regulator” |
| 04-202 | Society included subject to scope conditions. | S39 | — | high | “Society registered under any law” |
| 04-203 | Public and private trusts appear in scope list subject to exceptions. | S39 | — | high | “Trust (private or public)” |
| 04-204 | Non-corporate statement deducts partner remuneration before profit before tax. | S39 | — | high | “Profit before tax (IX- X)” |
| 04-205 | Finance costs break out partner or member capital interest. | S39 | — | high | “Interest on partners’/members’ capital” |
| 04-206 | LLP guidance discloses agreed contribution. | S63 | — | high | “the agreed contribution shall also be” |
| 04-207 | LLP note distinguishes contribution and current account by partner. | S63 | — | high | “each partner’s contribution account/current account” |
| 04-208 | LLP finance cost detail includes capital interest. | S63 | — | high | “Interest on partners’ capital” |
| 04-209 | §381 requires foreign company balance sheet and P&L subject to exceptions. | S01 | — | high | “make out a balance sheet and profit and loss account” |
| 04-210 | §384(3) applies §128 to specified India books kept at principal Indian business location. | S01 | — | high | “at its principal place of business in India, the books of account” |
| 04-211 | §123(4) dividend including interim requires separate scheduled bank deposit within five days of declaration. | S01 | — | high | “a separate account within five days” |
| 04-212 | Division I rounding basis changed to total income. | S01 | 2021-04-01 | high | “Depending upon the 2[Total Income]” |
| 04-213 | Below ₹100 crore display choices include hundreds through millions. | S01 | 2021-04-01 | high | “nearest hundreds, thousands, lakhs” |
| 04-214 | ₹100 crore and up display choices include lakhs, millions and crores. | S01 | 2021-04-01 | high | “lakhs, millions or crores” |
| 04-215 | Age by transaction if due date absent. | S01 | — | high | “from the date of the transaction.” |
| 04-216 | Separate unbilled dues in ageing. | S01 | — | high | “Unbilled dues shall be disclosed separately” |
| 04-217 | Receivable ageing begins below six months. | S01 | — | high | “Less than 6” |
| 04-218 | Payable ageing distinguishes disputes. | S01 | — | high | “Disputed dues” |
| 04-219 | Schedule III distinguishes inventory changes from purchases. | S01 | — | high | “Changes in inventories of finished goods” |
| 04-220 | Comparative amounts normally cover preceding period. | S01 | — | high | “comparatives) for the immediately preceding reporting period” |
| 04-221 | Note links are required for related statement items. | S01 | — | high | “shall be cross-referenced” |
| 04-222 | Division I shareholders' funds distinguish reserves. | S01 | — | high | “Reserves and surplus” |
| 04-223 | Division I includes long-term debt. | S01 | — | high | “Long-term borrowings” |
| 04-224 | Inventory is a current asset heading. | S01 | — | high | “(b) Inventories” |
| 04-225 | PPE includes work in progress presentation. | S01 | — | high | “Capital work-in-progress” |
| 04-226 | Employee benefits separate on income statement. | S01 | — | high | “Employee benefits expense” |
| 04-227 | Division II presents depreciation and amortisation expenses. | S01 | — | high | “Depreciation and amortization expense” |
| 04-228 | CGST §143(2) leaves job work accounts with principal. | S37 | — | high | “responsibility for keeping proper accounts for the inputs or capital goods” |
| 04-229 | §143(1) contains conditional one and three year windows with equipment exceptions. | S37 | — | high | “within one year and three years” |
| 04-230 | §16 receipt test includes last lot rule. | S37 | — | high | “last lot or instalment” |
| 04-231 | AS 2 includes conversion costs. | S10 | — | high | “costs of purchase, costs of conversion” |
| 04-232 | Abnormal waste excluded from inventory cost. | S10 | — | high | “abnormal amounts of wasted materials” |
| 04-233 | AS 15 ¶92 recognises actuarial gains and losses immediately in profit or loss. | S16 | — | high | “recognised immediately in the statement of profit and loss” |
| 04-234 | Ind AS 19 defined benefit remeasurements go to OCI. | S64 | — | high | “to be recognised in other comprehensive income” |
| 04-235 | Extended interruption ordinarily suspends capitalisation. | S17 | — | high | “suspended during extended periods” |
| 04-236 | Remeasure progress at reporting dates for over-time performance. | S33 | — | high | “progress towards complete satisfaction” |
| 04-237 | USALI 12 Rooms is Schedule 1. | S65 | — | medium | “Rooms – Schedule 1” |
| 04-238 | USALI 12 Food and Beverage is Schedule 2. | S65 | — | medium | “Food and Beverage – Schedule 2” |
| 04-239 | USALI 12 Other Operated Departments is Schedule 3. | S65 | — | medium | “Other Operated Departments – Schedule 3” |

#### Framework

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-240 | ICAI appendix screens SMCs and non-company MSMEs for listing and listing in progress. | S66 | — | high | “equity or debt securities are not listed” |
| 04-241 | Financial institution, bank and insurer exclusion applies. | S66 | — | high | “not a bank, financial institution or an insurance company” |
| 04-242 | Both tests cap previous-year turnover excluding other income at ₹250 crore. | S66 | — | high | “hundred and fifty crore rupees in the immediately preceding” |
| 04-243 | SMC prior-year peak borrowings including public deposits capped at ₹50 crore. | S66 | — | high | “borrowings (including public deposits)” |
| 04-244 | Non-company test uses ₹50 crore peak borrowings cap. | S66 | — | high | “borrowings in excess of fifty crore” |
| 04-245 | Company test checks holding and subsidiary links to non-SMCs. | S66 | — | high | “holding or subsidiary company of a company” |
| 04-246 | Non-company test checks group linkage to non-MSMEs. | S66 | — | high | “holding or subsidiary of an entity” |
| 04-247 | Non-company entrants from outside MSME category need two consecutive years before relief. | S66 | — | high | “MSME for two consecutive years” |
| 04-248 | Non-company MSME AS 22 relief retains current tax requirements. | S66 | — | high | “for Current tax defined” |
| 04-249 | Additional AS 18 and 28 non-company relief includes ₹50 crore turnover sublimit. | S66 | — | high | “exceed rupees fifty crore” |
| 04-250 | Same relief includes ₹10 crore borrowings sublimit and group condition. | S66 | — | high | “ten crore at any time” |
| 04-251 | MCA general corporate roadmap included ₹500 crore and above in mandatory first phase. | S67 | 2016-04-01 | medium | “net worth of Rs. 500 Crore or more” |
| 04-252 | Next phase included otherwise uncovered unlisted ₹250 crore to below ₹500 crore. | S67 | 2017-04-01 | medium | “250 crore or more but less than rupees 500 Crore” |
| 04-253 | Roadmap includes holding, subsidiary, JV and associate links. | S67 | — | medium | “Holding, subsidiary, joint venture or associate” |
| 04-254 | Roadmap carves out SME exchange listings. | S67 | — | medium | “SME exchanges shall not be required” |
| 04-255 | Roadmap provides continuing adoption once elected. | S67 | — | medium | “for all the subsequent financial statements” |
| 04-256 | Second phase includes listed or listing-in-process companies below ₹500 crore subject to exceptions. | S67 | 2017-04-01 | medium | “having net worth of less than rupees 500 Crore” |

#### GST

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-257 | CGST consolidated text is dated 1 November 2026. | S37 | — | high | “As on the 1st November, 2026” |
| 04-258 | §15(3)(a) supply-time discount exclusion requires invoice recording. | S37 | — | high | “discount has been duly recorded in the invoice” |
| 04-259 | Revised §15(3)(b) post-supply discount exclusion requires supplier credit note. | S37 | 2026-11-01 | high | “for such discount, a credit note has been issued” |
| 04-260 | Same test requires attributable ITC reversal under §34. | S37 | 2026-11-01 | high | “attributable to such discount has been reversed” |
| 04-261 | §34(1) adds qualifying §15(3)(b) discounts. | S37 | 2026-11-01 | high | “clause (b) of sub-section (3) of section 15” |
| 04-262 | §34(2) bars reduction for registered recipient's unreversed attributable availed ITC. | S37 | — | high | “if availed, has not been reversed” |
| 04-263 | §34(2) otherwise tests passed incidence. | S37 | — | high | “incidence of tax on such supply has been passed on” |
| 04-264 | §34(2) declaration month of issue capped by earlier of next 30 November and relevant annual return filing. | S37 | 2022-10-01 | high | “the thirtieth day of November” |
| 04-265 | §16(2)(aa) requires supplier reporting and communication. | S37 | 2022-01-01 | high | “such details have been communicated” |
| 04-266 | §16(2)(ba) requires unrestricted communicated credit. | S37 | 2022-10-01 | high | “under section 38 has not been restricted” |
| 04-267 | §16(2)(c) tests tax actually paid subject to §41. | S37 | — | high | “actually paid to the Government” |
| 04-268 | §16(2)(d) requires return. | S37 | — | high | “furnished the return under section 39” |
| 04-269 | §16 supplier payment window runs 180 days from invoice. | S37 | — | high | “one hundred and eighty days from the date of issue” |
| 04-270 | Failure under payment proviso requires payment of availed amount and applicable §50 interest. | S37 | 2023-10-01 | high | “along with interest payable under section 50” |
| 04-271 | Recipient may reclaim on paying value plus tax. | S37 | — | high | “avail of the credit of input tax on payment” |
| 04-272 | §16(4) general deadline is earlier of following 30 November and annual return filing subject to overrides. | S37 | 2022-10-01 | high | “thirtieth day of November] following the end of financial” |
| 04-273 | §12(3) goods RCM earliest test includes receipt. | S37 | — | high | “the date of the receipt of goods” |
| 04-274 | §§12 and 13 RCM payment test compares recipient book payment with bank debit. | S37 | — | high | “payment is debited in his bank account, whichever is earlier” |
| 04-275 | Goods RCM includes day following 30 days from supplier invoice or equivalent. | S37 | — | high | “immediately following thirty days” |
| 04-276 | §13(3) services RCM supplier invoice branch tests day following 60 days. | S37 | — | high | “immediately following sixty days” |
| 04-277 | Services RCM recipient invoice branch uses recipient issue date. | S37 | 2024-11-01 | high | “date of issue of invoice by the recipient” |
| 04-278 | Services RCM non-determinability falls back to recipient book entry. | S37 | — | high | “date of entry in the books of account of the recipient” |
| 04-279 | Services from foreign associated enterprise use earlier book entry or payment. | S37 | — | high | “of supply or the date of payment, whichever is earlier” |
| 04-280 | §143 allows Commissioner extensions for cause capped at one and two additional years respectively. | S37 | — | high | “not exceeding one year and two years respectively” |
| 04-281 | §49 bars central credit against state and UT tax. | S37 | — | high | “central tax shall not be utilised towards payment of State tax” |
| 04-282 | §49A requires exhausting IGST ITC first. | S37 | — | high | “integrated tax has first been utilised fully” |

#### Additional anchors

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-283 | Amendment §23 replaces §63(1)(b) with annual 1% of net profit. | S68 | — | high | “credit annually one per cent. of net profit” |
| 04-284 | Amended education fund maintained centrally. | S68 | — | high | “maintained by the Central Government” |
| 04-285 | §63A annual fund targets multi-state cooperatives profitable for preceding three financial years. | S68 | — | high | “preceding three financial years” |
| 04-286 | §63A contribution is lower of ₹1 crore and 1% of net profits. | S68 | — | high | “one crore rupees or one per cent.” |
| 04-287 | RBI lists LO communication role. | S07 | — | high | “Acting as a communication channel” |
| 04-288 | Multiple BOs or LOs use combined annual activity certificate. | S07 | — | high | “a combined AAC in respect of all the offices” |
| 04-289 | PPE disposal result compares net proceeds with carrying amount. | S13 | — | high | “net disposal proceeds, if any,” |
| 04-290 | Where fair value exceeds PV of minimum payments finance lessee uses lower PV. | S18 | — | high | “present value of the minimum lease payments” |
| 04-291 | Division II references Ind AS rules. | S01 | — | high | “Companies (Indian Accounting Standards) Rules, 2015” |
| 04-292 | Division I references AS rules. | S01 | — | high | “COMPANIES (ACCOUNTING STANDARDS) RULES, 2006” |
| 04-293 | Amending text names Ind AS 118 Presentation and Disclosure in Financial Statements. | S08 | 2027-04-01 | high | “Ind AS 118, Presentation and Disclosure” |
| 04-294 | Ind AS 118 categories cover operating, investing, financing, income taxes and discontinued operations. | S08 | 2027-04-01 | high | “operating, investing, financing, income taxes and discontinued operations” |
| 04-295 | Company text checked as consolidated on 1 September 2026. | S01 | — | high | “As on the 1st September, 2026” |
| 04-296 | Separate Schedule III copy shows older turnover basis. | S69 | — | medium | “Depending upon the turnover of the company” |
| 04-297 | Original CGST §34 copy uses September cutoff, since amended. | S70 | — | medium | “not later than September” |
| 04-298 | Guidance owner reconciliation includes remuneration. | S39 | — | high | “remuneration for the year” |
| 04-299 | Guidance owner reconciliation includes interest. | S39 | — | high | “interest for the year” |
| 04-300 | Accrual differs from recognising on money movement. | S09 | — | high | “as money is received” |
| 04-301 | Collection expectation matters to revenue. | S12 | — | high | “expect ultimate collection” |
| 04-302 | Balance sheet distinguishes contract asset and liability. | S33 | — | high | “as a contract asset or a contract liability” |
| 04-303 | Over-time recognition requires one of the ¶35 tests. | S33 | — | high | “over time if one of the following criteria is met” |
| 04-304 | Discounting exception covers decommissioning and restoration. | S21 | — | high | “decommissioning, restoration and similar” |
| 04-305 | Selling and distribution costs excluded from inventory. | S10 | — | high | “selling and distribution costs” |
| 04-306 | Lessee election also covers short-term leases. | S34 | — | high | “short-term leases” |
| 04-307 | Defined benefit remeasurement includes actuarial gains and losses. | S64 | — | high | “actuarial gains and losses” |
| 04-308 | §34(3) covers undercharges via debit notes. | S37 | — | high | “one or more debit notes for supplies made” |
| 04-309 | §52(1) operator collection rate is notified subject to a 1% ceiling. | S37 | — | high | “such rate not exceeding one per cent.” |
| 04-310 | Schedule I recognises some supplies without consideration. | S37 | — | high | “EVEN IF MADE WITHOUT CONSIDERATION” |

#### Recognition and disclosure details

| ID | Finding | Key | Effective | Confidence | Exact extract¹ |
| --- | --- | --- | --- | --- | --- |
| 04-368 | §35(e)(v) book profit uses Chapter IV-D net profit increased for deducted partner remuneration. | S35 | 2026-04-01 | high | “Chapter IV-D as increased by the aggregate amount” |
| 04-369 | Working partner means an individual actively conducting the firm's business or profession. | S35 | 2026-04-01 | high | “an individual who is actively engaged” |
| 04-370 | AS 10 recognition requires probable benefits and reliably measured cost. | S13 | — | high | “cost of the item can be measured reliably” |
| 04-371 | Ind AS 16 recognition requires probable benefits and reliable cost. | S25 | — | high | “probable that future economic benefits” |
| 04-372 | Progress payments and advances can differ from work performed. | S11 | — | high | “may not necessarily reflect the work performed” |
| 04-373 | ¶31 unreliable outcome restricts revenue to costs with probable recovery. | S11 | — | high | “contract costs incurred of which recovery is probable” |
| 04-374 | In that case expense contract costs as incurred. | S11 | — | high | “contract costs should be recognised as an expense” |
| 04-375 | ¶26 prohibits recognition of contingent liability. | S21 | — | high | “should not recognise a contingent liability” |
| 04-376 | Ordinary monetary exchange differences generally flow to income or expense in period. | S14 | — | high | “income or as expenses in the period” |
| 04-377 | Monetary exchange differences generally go to profit or loss subject to exceptions. | S27 | — | high | “in profit or loss in the period in which they arise” |
| 04-378 | Unallocated overhead charged to current expense. | S10 | — | high | “Unallocated overheads are recognised as an expense” |
| 04-379 | Fixed overhead allocation uses normal capacity. | S22 | — | high | “normal capacity of the production facilities” |
| 04-380 | Employee equity award measurement uses grant-date equity fair value. | S31 | — | high | “shall be measured at grant date” |
| 04-381 | Lifetime loss requirement includes Ind AS 115 trade receivables without significant financing. | S32 | — | high | “do not contain a significant financing component” |
| 04-382 | ¶38 directs point-in-time performance where over-time test fails. | S33 | — | high | “obligation is not satisfied over time” |
| 04-383 | Prefer implicit lease rate if readily determinable. | S34 | — | high | “discounted using the interest rate implicit” |
| 04-384 | Otherwise lessee uses incremental borrowing rate. | S34 | — | high | “lessee’s incremental borrowing rate” |
| 04-385 | §17(1) mixed business and other use restricts ITC to business portion. | S37 | — | high | “attributable to the purposes of his business” |
| 04-386 | §17(2) taxable share includes zero-rated supplies. | S37 | — | high | “taxable supplies including zero-rated supplies” |
| 04-387 | §17(5)(g) blocks personal consumption. | S37 | — | high | “used for personal consumption” |
| 04-388 | §17(5)(h) blocks credit on specified loss, destruction, write-offs, gifts and samples. | S37 | — | high | “lost, stolen, destroyed, written off” |
| 04-389 | Division II separates discontinued operation taxes. | S01 | — | high | “Tax expense of discontinued operations” |
| 04-390 | OCI splits reclassifiable and non-reclassifiable items. | S01 | — | high | “Items that will not be reclassified” |
| 04-391 | Division II adds total comprehensive income. | S01 | — | high | “Total Comprehensive Income for the period” |
| 04-392 | Division II shows continuing-operation basic and diluted EPS. | S01 | — | high | “Earnings per equity share (for continuing” |
| 04-393 | AS 26 development tests include completion intention. | S20 | — | high | “intention to complete the intangible asset” |
| 04-394 | AS 26 development requires ability to use or sell. | S20 | — | high | “ability to use or sell the intangible asset” |
| 04-395 | AS 26 development needs probable benefits evidence. | S20 | — | high | “generate probable future economic benefits” |
| 04-396 | AS 26 development requires adequate resources. | S20 | — | high | “availability of adequate technical, financial” |
| 04-397 | AS 26 development requires reliably measurable attributable expenditure. | S20 | — | high | “expenditure attributable to the intangible asset” |
| 04-398 | Ind AS 38 development requires intent to complete. | S30 | — | high | “intention to complete the intangible asset” |
| 04-399 | Ind AS 38 requires ability to use or sell. | S30 | — | high | “ability to use or sell the intangible asset” |
| 04-400 | Ind AS 38 requires evidence of probable benefits. | S30 | — | high | “generate probable future economic benefits” |
| 04-401 | Ind AS 38 requires adequate resources for development. | S30 | — | high | “availability of adequate technical, financial” |
| 04-402 | Ind AS 38 requires reliable measurement of development cost. | S30 | — | high | “ability to measure reliably the expenditure” |

¹ The display table collapses whitespace. Use the JSONL string for exact matching. A dash means commencement was not established or the source describes a product snapshot.
