---
title: "Insurance and financial-product agents"
description: "What the platform must do for insurance agents, point of sales persons and brokers, mutual fund distributors, loan selling agents and stock-broker authorised persons in India."
sidebar:
  order: 22
---

[pack] SEC-FIN requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Principal | The insurer, mutual fund company (AMC), lender or stock broker that pays the commission |
| POSP | Point of sales person, a trained seller of simple insurance products |
| ARN | AMFI Registration Number of a mutual fund distributor |
| EUIN | Employee unique identification number of a mutual fund salesperson |
| Trail commission | Commission paid periodically on assets or business that stays |
| DSA | Direct selling agent, who sources loans for a lender |
| AP | Authorised person of a stock broker |
| Clawback | Recovery of commission already paid |
| RCM | Reverse charge: the recipient pays the GST instead of the supplier |
| TDS | Tax deducted at source |

## Who this covers

The structure, books and visit columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Individual insurance agent, POSP | One person | Self or a clerk | At return time |
| Insurance broker or corporate agent | Company or LLP with branches | Finance team | Continuous |
| Mutual fund distributor | Individual, firm or company, sometimes with sub-distributors | Owner or clerk | Monthly or quarterly |
| Loan DSA | Individual, or firm with sub-agents | Back-office staff | Monthly |
| Stock broker's authorised person | Individual, firm, LLP or company | Owner or clerk | Quarterly |

Many sellers hold several of these at once. One legal entity, one PAN, several principals and several tax treatments: that mix is what the [core] party and tax services handle.

An individual insurance agent may hold agency with at most one life, one general and one health insurer and one of each single-line insurer (`S-FIN-011`). An AP can be appointed by only one broker on the same exchange and needs the exchange's approval (`S-FIN-037`).

## How money moves

~~~mermaid
flowchart TD
  S["Policy, investment, loan or trade sourced"] --> P["Principal records it under the agent code"]
  P --> C["Monthly commission statement"]
  C --> M["Match statement with own register"]
  M --> R["Bank receipt net of TDS and recoveries"]
  M --> G["Tax invoice where forward charge"]
  R --> SUB["Sub-agent payouts"]
  C --> K["Clawback or cancellation"]
  R --> T["TDS matched with annual statement"]
  G --> RET["GSTR-1 and GSTR-3B"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Business log | Proposal, folio, loan file, client code | As sold | Sales |
| Commission statement | Insurer, AMC or registrar, lender, broker statement | Monthly (`S-FIN-017` for brokers' reinsurance accounts) | Principal |
| Expected against received check | Own register against statement (`S-FIN-040`) | Monthly | Accounts |
| GST invoice to the principal | Forward-charge invoice | Monthly | Accounts |
| Receipt | Bank statement | Monthly | Accounts |
| Clawback | Statement deduction or demand | As it arises | Accounts |
| Sub-agent payout | Payout statement or sub-agent invoice | Monthly | Owner approves |
| Annual statement match | Form 168 and Form 131 (`02-009`, `02-100`) | Quarterly | Accountant |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Entity registrations | Type (agency code, IRDAI, POSP, ARN, DSA code, AP number), number, principal, segment, validity | Printing and lapse control |
| Principal | GSTIN and State, TDS section, statement format, payout cycle, clawback terms, GST treatment (reverse or forward charge) | Tax and matching |
| Product line | Insurance, mutual fund, loan, securities; income account; service code; rate | Posting |
| Business record | Policy, folio, loan or client reference; client; date of commencement or disbursement; premium, amount or assets; EUIN; sub-agent | Matching and clawback |
| Sub-agent | PAN, GSTIN, own registration (ARN where needed), share rule | Payout |
| Employee | EUIN, POSP identity | Attribution |

### Documents and what they must print

| Document | Who issues | Points |
|---|---|---|
| Commission statement | Principal | Imported and kept as received |
| Tax invoice | Agent under forward charge | GSTIN, service code, place of supply, tax split (`01-064`), PAN (`02-313`), registration number |
| Invoice under reverse charge | Registered agent | Says tax is payable by the recipient; charges none (`S-FIN-001`, `01-064`) |
| Insurance broker correspondence | Broker | Registered name, office addresses, IRDAI number and category; validity is no longer required (`S-FIN-016`) |
| Policy sold by a broker or corporate agent, from 1 January 2027 | Insurer and intermediary | Salesperson's name and functional identity, branch phone and email (`S-FIN-046`) |
| Mutual fund printed material | Distributor | Name, ARN and "AMFI-registered Mutual Fund Distributor" in at least font size 12 (`S-FIN-024`) |
| POSP proposal and policy | Insurer or intermediary | Aadhaar or PAN of the POSP (`S-FIN-015`) |
| Sub-agent statement | Agent | Business, share, TDS, recoveries, net |

An individual insurance agent gets an agency code from the insurer (`S-FIN-012`), must identify himself and the insurer and disclose commission scales if asked (`S-FIN-013`), and may not take a share of policy proceeds from a beneficiary (`S-FIN-014`).

## Accounting treatment

### Chart-of-accounts overlay

Start from agency commission (`R234`) and agent principal payable (`L136`) in the [chart of accounts library](/core/chart-of-accounts/).

| Account to enable or add | Core group | Note |
|---|---|---|
| Commission: insurance first year, renewal; trail; upfront loan payout; securities share | Revenue from operations | One per product line |
| Rewards and incentives | Revenue from operations | Cash and kind |
| Commission reversals and clawback | Revenue from operations (contra) | |
| Commission earned, not yet paid | Contract assets or trade receivables | By principal |
| Clawback payable to principals | Other current liabilities | Netted against later payouts |
| Clawback provision | Provisions | Only under the entity's policy |
| Sub-agent commission | Expenses | |
| Sub-agent payable | Trade payables | |
| Unclaimable input GST | Expenses | From the reversal for reverse-charge turnover |
| TDS suffered by tax year and section | Income tax | |

By default no client-money account is opened for premiums, investments or securities; recording such a receipt is a check at level ask for a reason by default. See [client money](#client-money). [decision SWEEP-SEC5-29]

### Revenue timing

Under AS 9 an insurance agency commission is recognised on the effective commencement or renewal date of the policy (`S-FIN-010`). An agent's revenue is the commission (`04-059`). Design decision: trail is recognised for the month it relates to; a loan payout on disbursement unless the agreement makes it conditional; an AP share on the broker's statement. A clawback that is likely and material is provided for under the entity's accounting policy.

Dimensions: principal, product line, registration, sub-agent, branch.

### Worked journals

Figures are illustrations. GST is 18% (`S-FIN-041`). TDS on commission is 2% for a non-company payee (`02-023`, `02-025`).

**1. Insurance commission recognised at policy commencement**

| Account | Debit | Credit |
|---|---|---|
| Commission receivable | ₹50,000 | |
| Insurance commission | | ₹50,000 |

**2. Insurer pays net of TDS; the insurer pays GST under reverse charge itself**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹49,000 | |
| TDS suffered | ₹1,000 | |
| Commission receivable | | ₹50,000 |

**3. A policy is cancelled and ₹8,000 is to be recovered**

| Account | Debit | Credit |
|---|---|---|
| Commission reversals | ₹8,000 | |
| Clawback payable | | ₹8,000 |

**4. Next statement: ₹30,000 earned (already booked), ₹8,000 recovered, TDS shown as ₹440**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹21,560 | |
| TDS suffered | ₹440 | |
| Clawback payable | ₹8,000 | |
| Commission receivable | | ₹30,000 |

**5. Registered distributor bills trail of ₹1,00,000 plus GST**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, AMC | ₹1,18,000 | |
| Trail commission | | ₹1,00,000 |
| Output CGST | | ₹9,000 |
| Output SGST | | ₹9,000 |

**6. Base trail is paid first, then the GST after the invoice is accepted**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹98,000 | |
| TDS suffered | ₹2,000 | |
| Trade receivables, AMC | | ₹1,00,000 |
| Bank | ₹18,000 | |
| Trade receivables, AMC | | ₹18,000 |

**7. Unregistered distributor receives base commission only**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹98,000 | |
| TDS suffered | ₹2,000 | |
| Trail commission | | ₹1,00,000 |

The base is the same ₹1,00,000 as in journal 5, because AMC rates are exclusive of GST (`S-FIN-032`). Only the GST add-on is not paid (`S-FIN-044`).

**8. Trail from an AMC registered in another State**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, AMC | ₹59,000 | |
| Trail commission | | ₹50,000 |
| Output IGST | | ₹9,000 |

**9. Individual DSA, loan payout of ₹1,50,000 under reverse charge**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,47,000 | |
| TDS suffered | ₹3,000 | |
| Loan sourcing commission | | ₹1,50,000 |

**10. DSA partnership firm, forward charge**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, lender | ₹2,36,000 | |
| Loan sourcing commission | | ₹2,00,000 |
| Output CGST | | ₹18,000 |
| Output SGST | | ₹18,000 |

**11. The firm pays an unregistered sub-DSA 40% and deducts TDS**

| Account | Debit | Credit |
|---|---|---|
| Sub-agent commission | ₹80,000 | |
| Sub-agent payable | | ₹78,400 |
| TDS payable | | ₹1,600 |

**12. Registered authorised person's share of brokerage**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, stock broker | ₹47,200 | |
| Securities commission share | | ₹40,000 |
| Output CGST | | ₹3,600 |
| Output SGST | | ₹3,600 |

**13. An insurer gives a trip worth ₹60,000 for business procured and collects the TDS in cash**

| Account | Debit | Credit |
|---|---|---|
| Drawings or travel cost, by who travels | ₹60,000 | |
| Rewards and incentives | | ₹60,000 |
| TDS suffered | ₹1,200 | |
| Bank | | ₹1,200 |

A reward for procuring insurance business is on the insurance commission row, at 2% for a non-company agent (`S-FIN-051`, `02-023`). The same trip from another principal, given as a benefit and not as commission, is on the benefit row at 10%, so ₹6,000 (`02-045`). Until 28 December 2026 this journal used 10% for every principal.

**14. Common input credit of ₹9,000, of which the computed reverse-charge share is ₹5,400**

| Account | Debit | Credit |
|---|---|---|
| Unclaimable input GST | ₹5,400 | |
| Input CGST | | ₹2,700 |
| Input SGST | | ₹2,700 |

## GST

### Who pays

| Supply | Who pays | Basis |
|---|---|---|
| Insurance agent to insurer | Insurer (reverse charge) | `S-FIN-001` |
| Individual DSA to bank or NBFC | Bank or NBFC (reverse charge) | `S-FIN-002` |
| DSA that is a company, firm or LLP | DSA (forward charge) | `S-FIN-002` |
| Insurance broker, corporate agent not covered above | Supplier (forward charge) | No reverse charge entry found; `S-FIN-001` |
| Mutual fund distributor to AMC | Distributor (forward charge) | No reverse charge entry found |
| Authorised person to stock broker | Authorised person (forward charge) | No reverse charge entry found |

"Insurance agent" takes its meaning from the Insurance Act (`S-FIN-003`). Whether a POSP falls within it was not confirmed. The pack holds it as a parameter for the accountant to set. An unset value never stops a document.

### Registration

- The threshold is aggregate turnover of ₹20 lakh, or ₹10 lakh in special category States (`S-FIN-043`).
- Aggregate turnover counts all taxable and exempt supplies under one PAN (`S-FIN-005`), so reverse-charge commission counts.
- A person who makes only reverse-charge supplies need not register (`S-FIN-006`). One rupee of other taxable supply, such as trail, removes that relief and the threshold test then applies to the total.
- Inter-State service suppliers up to ₹20 lakh, or ₹10 lakh in Manipur, Mizoram, Nagaland and Tripura, are relieved of compulsory registration (`01-319`).

### Rates, place of supply and returns

The rate comes from parameter gst.rate by service code and date; on 27 December 2026 it is 18% (`S-FIN-041`). Codes include 997152 for brokerage and related securities services and 997161 for services auxiliary to insurance (`S-FIN-008`). For a registered principal the place of supply is the principal's location (`S-FIN-042`), so an AMC in another State means integrated tax.

A registered supplier shows reverse-charge invoices in GSTR-1 with the indicator, pays no tax on them and does not report them as exempt in GSTR-3B (`S-FIN-007`).

### Individual life and health policies

Since 22 September 2025 life and health insurance is exempt from GST where the insured is an individual or an individual with family (`S-LGS-089`, `S-FIN-048`). Group cover, employer cover included, is taxed at 18%. This exempts the premium, not the commission: the agent or broker's service is still taxed, and the insurer cannot take credit of it (`S-FIN-048`). [core] The tax engine must not treat commission on an exempt policy as exempt.

### Input credit

For reversal, supplies on which the recipient pays under reverse charge count as exempt supplies (`S-FIN-004`). An agent with both kinds of income can therefore claim only part of its common credit. The core tax engine's apportionment must treat them so. The yearly recalculation is due before the return for the September after the year (`S-LGS-099`). Passenger vehicle, food and life or health insurance credits are generally blocked (`01-214`, `01-215`).

### Mutual fund commission from April 2026

AMC rates are exclusive of GST for new assets from 1 April 2026 and for assets already live on 31 March 2026 (`S-FIN-032`). GST is paid on top only against the distributor's tax invoice; one AMC requires upload by the 15th of the month in which the base commission arrives (`S-FIN-033`). An unregistered distributor receives the base only (`S-FIN-044`). E-invoicing and the 30-day reporting limit apply by turnover (`07-130`, `01-331`).

### Schemes and composition

The 6% service scheme needs turnover of ₹50 lakh or less (`01-013`). A scheme supplier cannot issue a tax invoice with 18% and so would not receive the GST add-on from an AMC (reading of `S-FIN-032` and `01-015`).

## Income tax and other levies

### Tax deducted by principals

| Commission | Provision | Rate and threshold |
|---|---|---|
| Insurance commission, including a cash or kind reward for procuring insurance business (`S-FIN-051`) | Section 393(1) (old 194D) | 2% non-company, 10% domestic company (`02-023`); above ₹20,000 (`02-024`) |
| Other commission or brokerage | Section 393(1) (old 194H) | 2%, above ₹20,000 (`02-025`) |
| Other rewards and benefits | Section 393(1) (old 194R) | 10%, above ₹20,000 (`02-045`) |
| No valid PAN | Section 397(2) | Higher rate (`02-113`) |

The definition of commission in the Act excludes securities in one of its three limbs (`S-FIN-009`). The exclusion sits in the limb on assets, not in the limb on services, so whether tax applies to an AP's brokerage share can be argued both ways and is a point for the accountant. The default expects no deduction and posts whatever the broker's statement shows; [core] the [feed inbox](/core/external-subledgers/) keeps the principal's statement as received, and the settlement matcher computes no expected amount unless the entity sets one [decision OPUS-17].

A resident individual may file a nil-deduction declaration covering insurance commission in Form 121 (`02-105`, `02-285`). A lower-deduction certificate is applied until it expires (`02-112`).

### Tax the agent deducts

Tax is worked on the amount without GST where the GST is shown separately (`S-LIT-004`, `S-LIT-002`); otherwise the whole amount is the base. The payment that takes the year's total above ₹20,000 carries the tax on the earlier payments too.

On sub-agent payouts, where the agent is a specified person: any person other than a small individual or HUF, and an individual or HUF whose previous year business exceeded ₹1 crore or profession ₹50 lakh (`02-021`). Deposit is due within seven days of month end, March by 30 April (`02-096`).

### Own return

Agency business and commission are excluded from presumptive business taxation (`02-126`). Audit is triggered above ₹1 crore of business receipts, or ₹10 crore with cash within 5% (`02-130`). Advance tax applies (`02-124`). Professional tax and local trade licences are not specific to this sector.

## Licences, registers and regulators

| Regulator | What changes the software | Basis |
|---|---|---|
| IRDAI | Agency code, one insurer per line, conduct rules | `S-FIN-011`, `S-FIN-012`, `S-FIN-013` |
| IRDAI | Broker: letterhead fields; broker remuneration and agency commission never on the same insurance | `S-FIN-016`, `S-FIN-018` |
| IRDAI | Brokers and corporate agents: registration continues on an annual fee; three-year certificates to be replaced before 31 January 2027 (late by 31 March 2027). The yearly fee is reported as the higher of ₹10,000 and 0.04% of the previous year's commission and other receipts from insurers; it is a parameter until the gazette is loaded | `S-FIN-047`, `S-FIN-052` |
| IRDAI | Salesperson tagging on proposals, policies and certificates from 1 January 2027 | `S-FIN-046` |
| Insurance Act | No rebate of commission or premium to the customer; penalty up to ₹10 lakh | `S-FIN-045` |
| RBI, through the lender | From 1 January 2027 direct selling agents are listed by the lender and follow its code of conduct, including contact hours. The start date is from the RBI press release; the duties are a checklist from a summary | `S-LIT-050`, `S-FIN-049` |
| IRDAI | Commission now includes remuneration and reward (`S-FIN-019`); power to set limits restored by the 2025 Act (`S-FIN-020`), in force from 5 February 2026 (`S-FIN-021`) | |
| AMFI and SEBI | ARN and EUIN; trail only; own investments excluded; tagline | `S-FIN-022` to `S-FIN-025` |
| AMFI | Annual self-certification by 30 June, else commission withheld and after 30 September forfeited | `S-FIN-026` |
| AMFI | Trail withheld when ARN lapses; released if renewed within three months, forfeited if later | `S-FIN-027` |
| SEBI and exchanges | AP approval; agreement; broker answerable | `S-FIN-037` |

### Client money

- Mutual fund money and units move directly between investor and fund; distributors must not pool them (`S-FIN-034`).
- An AP may not receive or pay money or securities in its own name (`S-FIN-035`), is paid only by the broker and must not charge clients (`S-FIN-036`).
- Distributors must not rebate commission (`S-FIN-028`).
- An insurance agent who collects a premium must pass it to the insurer in full, without deducting commission, within 24 hours, excluding bank and postal holidays (`S-FIN-050`). The receipt shows that deadline.
- For DSAs no rule on handling borrower money was confirmed from a primary source. Design decision for agents and DSAs: by default [core] the posting engine books no client money for them either; recording such a receipt is a check at level ask for a reason by default. [decision SWEEP-SEC5-29]

### Mutual fund specifics

A distributor code change at the investor's request may move trail to the new distributor after 12 months (`S-FIN-030`). Clawed-back amounts are refunded or set off (`S-FIN-029`). Apart from trail, an additional 1% capped at ₹2,000 per investor applies to specified new investors from 1 March 2026 (`S-FIN-031`); the January 2026 circular's "trail only" wording (`S-FIN-022`) must be read with it.

## Branches, chains and franchises

Branches and sub-agent networks are the usual shape. A registration per State carries its own GSTIN and invoice series. Sub-distributors need their own ARN and the principal distributor collects their self-certification; an AP network is approved person by person. Where a franchise model routes all commission to one entity, that entity books the gross and the others are sub-agents or royalty payers. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Expected against received commission, by principal | What has not been paid | Monthly |
| Clawback watchlist | Which payouts can still be taken back | Monthly |
| Renewal and persistency register | What renewal income is due or lost | Monthly |
| Assets and trail by AMC | Is trail in line with assets | Monthly |
| Loan pipeline and payout | What is due on disbursals | Weekly |
| Sub-agent statement | What each earned and was paid | Monthly |
| GST position: reverse against forward turnover | Must we register; how much credit is lost | Monthly |
| Unbilled GST add-on | Which AMC invoices are pending before the cut-off | Monthly |
| TDS reconciliation | Deductions missing from the annual statement | Quarterly |
| Registration calendar | What expires or falls due | Monthly |

## Pain points and tools in use today

Context only.

- Statements arrive in different formats and matching is done by hand, so money goes missing (`S-FIN-040`, a vendor's claim).
- Loan clawback windows run from disbursement and are set agreement by agreement (`S-FIN-038`); sub-DSA splits are recalculated per lender and product (`S-FIN-039`).
- Insurance brokers and corporate agents face the registration changeover and salesperson tagging in early 2027 (`S-FIN-046`, `S-FIN-047`).
- IRDAI consulted on new commission limits in September 2026; no final regulation was found, so the proposed limits are held switched off (`S-AUT-033`). Treat commission rates as data, not code.
- Auditor judgement on 28 December 2026, not researched: a mutual fund distributor must raise a GST invoice on every AMC each month before its cut-off or lose the add-on, and does it by hand from the registrar's statement (SEC-FIN-R-049).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Commission, reversal and clawback accounts | [core] · sector configuration | Chart overlay | Day one |
| Registrations, principals, business records | [core] · sector configuration | Field definitions | Day one |
| Statement import and matching | [core] · sector configuration | File map, register | Day one |
| Reverse and forward charge by principal and entity type | [core] · India statutory pack, sector configuration | Rule-pack parameter, account bindings | Day one |
| ITC apportionment counting reverse-charge turnover | [core] · India statutory pack | Account bindings | Day one |
| TDS receivable and match | [core] | Report | Day one |
| Sub-agent payouts | [core] · sector configuration | Account bindings, document template | Day one |
| Invoices with registration numbers | [core] · sector configuration | Document template | Day one |
| Compliance calendar | [core] · sector configuration | Register | Next |
| Insurer, registrar and lender feeds | [core] · sector configuration | File map | Next |
| Agent that explains short payments | [core] | Job template | Later |

## Requirements

Rates and limits come from rule-pack parameters. Tax payable is rounded to the nearest rupee, 50 paise upward (`11-014`, `11-015`).

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Registrations and masters

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-001 | [India] Each registration must be stored with type, number, principal and validity, and printed on documents that require it. | `S-FIN-012`, `S-FIN-016`, `S-FIN-024` |
| SEC-FIN-R-002 | [India] Business sourced under a lapsed registration must be flagged; expected commission on it must be shown as withheld. | `S-FIN-027` |
| SEC-FIN-R-003 | [India] A second life, general or health agency for one individual must raise a warning. | `S-FIN-011` |
| SEC-FIN-R-004 | [India] A second broker for an AP on the same exchange is a check at level warn that says the exchange would not approve it. [decision SWEEP-SEC5-18] | `S-FIN-037` |
| SEC-FIN-R-005 | [India] Mutual fund records expect ARN and EUIN. A record without one saves, marked "not recorded", with an exception until completed. [decision SWEEP-SEC5-19] | `S-FIN-025` |
| SEC-FIN-R-006 | [India] A POSP sale record expects the POSP's PAN or Aadhaar reference, stored masked. A record without it saves with an exception until completed. [decision SWEEP-SEC5-19] | `S-FIN-015`; Design decision: protect identity numbers |
| SEC-FIN-R-007 | [India] Printed mutual fund material from the platform must carry the tagline with name and ARN at no less than the font size in parameter fin.arn_tagline_min_font. | `S-FIN-024` |

### Commission statements and matching

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-008 | Principal statements must be imported without edit, with file, date and totals retained. The same statement, identified by principal, period and file or statement reference, must not post twice (firm point: an event is counted once); a different file for a period already imported is a check at level ask for a reason. | Design decision: evidence |
| SEC-FIN-R-009 | Each line must match a business record; unmatched lines must stay visible and must not be dropped. | `S-FIN-040` |
| SEC-FIN-R-010 | The system must show expected, received and difference by principal, product and reference. | `S-FIN-040` |
| SEC-FIN-R-011 | Gross commission, recoveries, TDS, GST and net are posted separately by default. Booking income net is a check at level warn. [decision SWEEP-SEC5-20] | Design decision: reconciliation and tax |
| SEC-FIN-R-012 | [India] Insurance commission must be dated to policy commencement or renewal. | `S-FIN-010` |
| SEC-FIN-R-013 | Trail must carry the period it relates to; unpaid trail at month end must be accrued where the amount is known. | Design decision: period accuracy |
| SEC-FIN-R-014 | [India] Commission on the distributor's own investments must be excluded from expectations and flagged if received. | `S-FIN-023` |
| SEC-FIN-R-015 | [India] Upfront mutual fund commission is not offered as an income type after the trail-only rule; setting one up is a check at level warn. The new-investor incentive must be a separate type. [decision SWEEP-SEC5-21] | `S-FIN-022`, `S-FIN-031` |

### Clawback

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-016 | Each principal and product must store a clawback window, trigger and method with effective dates. | `S-FIN-038` |
| SEC-FIN-R-017 | A recovery links to the original payout and its sub-agent share. One whose payout cannot be found saves unlinked, with an exception until linked. [decision SWEEP-SEC5-22] | `S-FIN-029`; Design decision: traceability |
| SEC-FIN-R-018 | Recovery of sub-agent share is proposed only where the sub-agent's terms allow. Entering one the terms do not allow is a check at level warn. [decision SWEEP-SEC5-23] | Design decision: contract |
| SEC-FIN-R-019 | A provision for likely clawback must be optional and reversible. | Design decision: accounting policy |
| SEC-FIN-R-020 | A forward-charge clawback issues a tax credit note within the tax time limit, and a credit note reduces output tax only within that limit (`01-070`). After it, the default is no reduction of output tax; a tax-reducing note is a check at level warn that shows the consequence before sending. [decision SWEEP-SEC5-24] | `01-070` |

### GST

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-021 | [India] Charge mechanism is derived by default from supply type, supplier's constitution and recipient type. Changing it by hand is a check at level warn. [decision SWEEP-SEC5-25] | `S-FIN-001`, `S-FIN-002` |
| SEC-FIN-R-022 | [India] By default an individual DSA's supply to a bank or NBFC adds no output tax, and the same supply by a firm, LLP or company does. Changing either by hand is a check at level warn. [decision SWEEP-SEC5-25] | `S-FIN-002` |
| SEC-FIN-R-023 | [India] POSP treatment must be an explicit setting with no silent default. A document raised while it is unset saves, marked "tax undetermined", with an exception. [decision SWEEP-SEC5-26] | `S-FIN-003`; Design decision: unconfirmed law |
| SEC-FIN-R-024 | [India] Aggregate turnover must include reverse-charge commission and warn before the registration threshold. | `S-FIN-005`, `S-FIN-043` |
| SEC-FIN-R-025 | [India] An entity marked exempt as reverse-charge only must be warned on the first other taxable supply. | `S-FIN-006` |
| SEC-FIN-R-026 | [India] Place of supply must default to the principal's registered location, giving integrated tax across States. | `S-FIN-042` |
| SEC-FIN-R-027 | [India] Reverse-charge invoices must go to GSTR-1 with the indicator and not to exempt rows of GSTR-3B. | `S-FIN-007` |
| SEC-FIN-R-028 | [India] ITC apportionment must include reverse-charge turnover in exempt value. | `S-FIN-004` |
| SEC-FIN-R-029 | [India] AMC GST add-on must be tracked as invoiced, accepted and paid, with a due reminder before the AMC's upload date. | `S-FIN-033` |
| SEC-FIN-R-030 | [India] For an unregistered or scheme distributor, expected commission must exclude the GST add-on. | `S-FIN-032`, `01-015` |
| SEC-FIN-R-049 | [India] From an imported AMC or registrar brokerage statement the system must draft one tax invoice per AMC registration and period for the commission that carries the GST add-on, with place of supply and tax split worked out, and a credit note where the statement shows a net recovery. The drafts are listed against each AMC's upload date, and a statement line is invoiced once. | `S-FIN-032`, `S-FIN-033`, `S-FIN-042`; Design decision: auditor judgement, not researched; a distributor bills many AMCs every month |

### Income tax

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-031 | [India] Expected TDS must be computed from section, payee type, PAN and certificate, on the value excluding GST shown separately. | `02-023`, `02-025`, `02-113`; `S-LIT-004`; if GST is not shown separately the whole value is the base |
| SEC-FIN-R-032 | [India] Threshold tests must use the year's total per principal and section, and the crossing payment carries the tax on earlier payments. | `02-024`, `02-025` |
| SEC-FIN-R-033 | [India] A Form 121 declaration must be recorded with principal and tax year. | `02-105`, `02-285` |
| SEC-FIN-R-034 | [India] TDS suffered must reconcile with the annual statement by tax year. | `02-009` |
| SEC-FIN-R-035 | [India] Non-cash rewards must be captured at value with any TDS. An insurer's reward for procuring business is tested on the insurance commission row, any other on the benefit row. | `S-FIN-051`, `02-045` |
| SEC-FIN-R-036 | [India] Presumptive business computation is not applied to commission income by default; choosing it is a check at level warn. [decision SWEEP-SEC5-21] | `02-126` |

### Sub-agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-037 | A share rule must vary by principal, product and sub-agent with effective dates. | `S-FIN-039` |
| SEC-FIN-R-038 | A payout is by default released only after the principal has paid. Releasing it earlier is a check at level warn. [decision SWEEP-SEC5-27] | Design decision: cash protection |
| SEC-FIN-R-039 | [India] Paying a mutual fund sub-distributor without a valid ARN is a check at level warn. [decision SWEEP-SEC5-28] | Design decision from the AMFI code: principal must not engage one |
| SEC-FIN-R-040 | [India] TDS on sub-agent payouts must apply only for a specified-person payer above the threshold. | `02-021`, `02-025` |

### Money handling and compliance

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-041 | [India] A receipt from a client towards an investment, premium, loan or trade is a check at level ask for a reason by default, unless the accountant records the authority that permits it. The screen states in plain words that the money is owed to the principal and is not income, and shows the rule under [client money](#client-money) where one applies. If the user goes on, it posts as money owed to the principal, never as income. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-29] | `S-FIN-034`, `S-FIN-035`, `S-FIN-050`; Design decision for DSAs |
| SEC-FIN-R-042 | [India] A charge billed by an AP to a client for broking is a check at level warn that shows what the rule forbids. [decision SWEEP-SEC5-30] | `S-FIN-036` |
| SEC-FIN-R-043 | [India] A commission rebate to an investor is a check at level warn that shows what the code forbids. [decision SWEEP-SEC5-30] | `S-FIN-028` |
| SEC-FIN-R-044 | [India] The calendar must raise the self-certification before the due date in parameter fin.dsc_due_date and show withheld and forfeiture dates. | `S-FIN-026` |
| SEC-FIN-R-045 | [India] In a broker's insurance records, remuneration where agency commission is payable on the same insurance is a check at level warn. [decision SWEEP-SEC5-31] | `S-FIN-018` |
| SEC-FIN-R-046 | Commission limits must be rule-pack data with effective dates so that new limits need no code change. | `S-FIN-020` |

### Changes from 2027

| Id | Requirement | Basis |
|---|---|---|
| SEC-FIN-R-047 | [India] For a broker or corporate agent, each policy record from the date in parameter fin.irdai_tagging_from expects the salesperson's name and functional identity and the branch phone and email. A record without them saves with an exception until completed. [decision SWEEP-SEC5-19] | `S-FIN-046` |
| SEC-FIN-R-048 | [India] The calendar must raise the fresh-registration application and the annual registration fee for brokers and corporate agents, with dates held as rule-pack parameters. | `S-FIN-047` |

## Edge cases and scenarios

1. **Agent with ₹19 lakh insurance commission and ₹2 lakh trail.** Aggregate is ₹21 lakh and not all reverse charge, so registration is needed. Tax applies to the trail; insurance stays with the insurer.
2. **Agent with ₹30 lakh insurance commission only.** No registration. No output journal.
3. **Free-look cancellation after month end.** Journal 3 in the month of recovery; the earlier month is not reopened.
4. **Clawback larger than the month's payout.** The excess stays in clawback payable; no negative income receipt is created.
5. **TDS deducted on the net after recovery, or on the gross.** Post what the statement shows; the annual statement decides. List differences.
6. **AMC pays base but rejects the GST invoice.** The receivable for GST stays open. If it lapses, a write-off asks for a reason (approval is an option the entity may set); remember output tax was already declared. [decision SWEEP-SEC5-32]
7. **ARN renewed four months late.** Trail withheld for the lapsed period is forfeited, and trail resumes only from the renewal date (`S-FIN-027`); reverse any accrual for it. Renewal within three months would have allowed release.
8. **Self-certification missed.** Show withheld commission as receivable until 30 September, then reverse it.
9. **Investor shifts distributor.** Stop expectation from the code change; the new distributor expects nothing for 12 months (`S-FIN-030`).
10. **Loan foreclosed in month five.** Recovery per the lender's window; sub-DSA already paid: recover if the terms say so; a recovery the terms do not allow warns. [decision SWEEP-SEC5-23]
11. **Client hands a premium cheque in the agent's name.** Ask for a reason, showing that the premium belongs to the insurer. If it is recorded, it posts as money owed to the insurer, not as income. [decision SWEEP-SEC5-29] The amount is due to the insurer in full within 24 hours (`S-FIN-050`).
12. **Distributor dies.** Trail on eligible assets may pass to a nominee or heir; by default the pack does not post it to the closed entity's income after the date of death, and doing so by hand warns. [decision SWEEP-SEC5-33] The accountant opens the successor's receivable.
13. **Insurer in another State.** Reverse charge is the insurer's matter; record the insurer's State for the turnover statement and invoice.
14. **Reward trip below the threshold.** No TDS, still income; capture the value.

## Not verified and open questions

- Whether a POSP is an insurance agent for reverse charge was not answered by any official text found, so it is an explicit setting that marks documents undetermined and never stops them (needs adviser).
- Whether tax is deducted on an authorised person's share of securities brokerage can be argued both ways, so nothing is expected and the broker's statement is posted as received (unsettled law).
- The rule on selling agents handling a borrower's money was not read in an official text, so such a receipt asks for a reason and posts as money owed (needs live access).
- The duties of selling agents under the RBI directions from 1 January 2027 were read only in summaries, so they are a checklist (needs live access).
- The annual registration fee for brokers and corporate agents was read in a report of the 2026 amendment, so the formula is a dated parameter (needs live access).
- Whether salesperson tagging will also apply to individual agents was not found, so it is on only for brokers and corporate agents (needs live access).

## Verification

Independent check on 27 December 2026. 36 statutory claims were re-opened: 32 confirmed, 4 corrected, 0 unconfirmed. Five claims were added (`S-FIN-045` to `S-FIN-049`), and the practice claim `S-FIN-017` was narrowed to reinsurance. Claims reused from the core research were not re-opened.

Corrections:

- `S-FIN-032`: GST-exclusive commission covers existing assets as well as new ones.
- `S-FIN-027`: withheld trail is released if the ARN is renewed within three months and forfeited only if later.
- `S-FIN-016`: the validity period is no longer a required broker correspondence field.
- `S-FIN-041`: the rate entry is now serial 15(vii); the 18% rate is unchanged.

Further check on 28 December 2026:

- Journal 13: an insurer's reward for business procured carries 2%, not 10% (`S-FIN-051`).
- The GST rate and reverse charge notifications of 2025 and 2026 were read in the official list. None found changes the entries for insurance agents or individual selling agents. The base notification was read in a consolidated copy.
- The AMFI circular on GST-exclusive commission was read through AMC and distributor documents that cite it. The new-investor incentive is from a news report. Sections 41 and 64VB of the Insurance Act were read in hosted copies. The disclosure change in the 2026 intermediary amendment was seen in reports.
- The figures in journal 14 are illustrations.

## Sources

### Primary

- [IRDAI (Insurance Intermediaries) (Amendment) Regulations, 2026](https://irdai.gov.in/documents/37343/366405/IRDAI+%28Insurance+Intermediaries%29+%28Amendment%29+Regulations%2C+2026.pdf/4961106d-b7f4-c117-a302-4bf3ef9356c5?version=1.0&t=1785736027526&download=true)
- [CGST Act, 2017](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf)
- [IGST Act, 2017](https://cbic-gst.gov.in/aces/Documents/IGST-bill.pdf)
- [Notification 11/2017-Central Tax (Rate)](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification11-CGST.pdf)
- [Classification of services annexure](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification11-CGST-Annexure.pdf)
- [IRDAI (Appointment of Insurance Agents) Regulations, 2016](https://licindia.in/documents/d/guest/irdai-appointment-of-insurance-agents-regulations-2016)
- [IRDAI (Insurance Brokers) Regulations, 2018](https://irdai.gov.in/documents/37343/366405/IRDAI+(Insurance+Broker)+Regulations,+2018.pdf/8109366e-5c60-38f4-98aa-555d512a402d?version=1.2&t=1665122370801&download=true)
- [IRDAI Point of Sales Person guidelines](https://irdai.gov.in/documents/37343/366029/Guidelines+on+Point+of+Sales+Person+-+Non-Life+&+Health+Insurers.pdf/826d7d56-3ae5-2909-94e5-860b87d223fc?version=1.1&t=1665039141719&download=true)
- [Sabka Bima Sabki Raksha Act, 2025](https://prsindia.org/files/bills_acts/acts_parliament/2025/Sabka_Bima_Sabki_Raksha_(Amendment_of_Insurance_Laws)_Act_2025.pdf)
- [AMFI Master Circular for Mutual Fund Distributors](https://www.amfiindia.com/uploads/AMFI_Master_Cicular_for_MF_Ds_3c7f5ee44f.pdf)
- [SEBI Master Circular for Stock Brokers](https://www.cse-india.com/upload/upload/1750158789381.pdf)
- [AS 9 Revenue Recognition](https://resource.cdn.icai.org/251as9new.pdf)

### Product documentation

- [AMC brokerage structure](https://mypfservices.in/backendassets/uploads/brokerage-structure/09_nippon_brokerage_structure_june_to_sep_2026_2.pdf)
- [DSA commission guide](https://tatvacrm.com/resources/dsa-commission-structure-guide)
- [Insurance commission management](https://deployit.in/platform/commission-management)

### Secondary

- [Insurance Act, section 41, hosted copy](https://indiankanoon.org/doc/1332998/)
- [No ITC on commission for individual life and health policies](https://www.dailyexcelsior.com/no-itc-benefit-towards-gst-paid-on-commission-on-individual-health-life-policies-from-sep-22/)
- [RBI sales conduct amendments, summary](https://www.policycentral.ai/compliance/rules/rbc-advertising-misselling-2026/)
- [Notification 11/2017, consolidated copy](https://indiagst.com/admin/uploads/Consolidated%20notification%2011-2017-CT(R).pdf)
- [Reverse charge notification, consolidated](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2013_2017-CENTRAL%20TAX%20(RATE)1724408472.pdf)
- [Notification 5/2017](https://www.simpliance.in/India/FCC/govt_notification/Central/seeks-to-exempt-persons-only-engaged-in-making-taxable-supplies-total-tax-on-which-is-liable-to-be-paid-on-reverse-charge-basis)
- [Outward reverse-charge reporting](https://taxguru.in/goods-and-service-tax/reporting-outward-supplies-rcm-form-gstr-3b-faqs.html)
- [Section 402 text](https://shahiandco.in/income-tax-act-2025/section-402.html)
- [Commission structures citing the AMFI GST circular](https://www.goldenmeanfinserv.com/assets/images/scheme-wise-commission-disclosure.pdf)
- [New-investor incentive](https://upstox.com/news/business-news/financial-regulations/sebi-defers-rollout-of-new-mutual-fund-distributor-incentive-regime-to-march-1/article-187395/)
- [Pool account circular summary](https://www.argus-p.com/updates/updates/discontinuation-of-usage-of-pool-accounts-by-entities-for-transactions-in-the-units-of-mutual-funds/)
- [Commission regulations 2023](https://www.tuli.co.in/pdf/2023/AM1.pdf)
- [Amendment Act effective date](https://www.taxmann.com/post/blog/sabka-bima-sabki-raksha-amendment-of-insurance-laws-act-effective/)
