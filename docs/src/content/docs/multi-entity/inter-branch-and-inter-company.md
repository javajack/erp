---
title: "Inter-branch and inter-company"
description: "Transactions between units of one entity and between entities of one group: automatic balancing, mirrored documents, tax and reconciliation."
sidebar:
  order: 2
---

Two different things are often confused:

| | Inter-branch | Inter-company |
|---|---|---|
| Between | Branches of **one** legal entity | **Different** legal entities under common control |
| Books | One set of books; optional self-balancing per branch | Two sets of books |
| Legal document needed | Distinct registrations may require invoices. Even within one registration check for a challan or e-way bill (`01-068`, `01-110`) | Platform expects a supporting document such as an invoice, debit note or loan agreement. Without one the entry still posts and an exception asks for it [decision SWEEP-CMP-38] |
| Eliminated when | Producing the entity's own statements (always nets to nil) | Consolidating the group |
| Typical items | Stock transfers, cash transfers, head-office expense allocation, central payments | Sales and purchases, management fees, royalty, loans and interest, shared staff, asset transfers |

## Inter-branch

### Automatic balancing

With `branch_balancing = full` the posting engine keeps every branch in balance. Any journal whose lines touch two branches receives a pair of lines on **inter-branch accounts**.

Example: head office pays a ₹50,000 electricity bill for the Mysuru store.

| Branch | Account | Dr | Cr |
|---|---|---|---|
| Mysuru | Electricity expense | 50,000 | |
| Mysuru | Due to head office | | 50,000 |
| Head office | Due from Mysuru | 50,000 | |
| Head office | Bank | | 50,000 |

The user entered one payment with the store as the expense branch. The middle two lines were added by the engine.

Design choices:

| Choice | Options | Default |
|---|---|---|
| Account structure | One inter-branch account with the counter-branch as a dimension; or one account per branch pair | Single account with counter-branch dimension |
| Routing | Direct between any two branches; or always through head office (hub and spoke) | Direct |
| Settlement | Balances stand until settled by cash transfer; or auto-net monthly | Stand until settled |

Branch is the only level that can be balanced automatically. Cost centre, project and custom dimensions are tags: the platform does not produce a self-balancing balance sheet for them, no setting turns on automatic balancing for them, and a journal whose lines differ on one receives no extra lines for it. [gap GL-A-010] [gap GL-A-051]

### Taxable transfers between registrations

Where two branches sit under different tax registrations, moving goods or providing services between them is a supply in tax law even though it is internal in accounting.

| Step | Sending branch | Receiving branch |
|---|---|---|
| Document | Tax invoice for the transfer, valued by the pack's rule for distinct persons | Purchase-side record created automatically as a mirror |
| Tax | Output tax under the sender's registration | Receiver checks documents, use and eligibility. Post credit, pending or cost (`01-209`, `01-214`) |
| Revenue and cost | **None**: the transfer value goes to a branch-transfer clearing account that nets to nil in the entity | Same clearing account |
| Movement compliance | Movement document where required | Receipt confirmation closes goods in transit |

The transfer invoice is a real statutory document (numbered and reported in returns, registered on an IRP only for covered issuers, turnover and documents (`01-074` to `01-077`, `01-084`)) with no profit-and-loss effect.

### Cross-charges and shared-cost allocation

Head-office costs (management, IT, marketing) are spread to branches by [allocation rules](/core/dimensions-and-books/#cost-allocation). From April 2025 an office receiving qualifying third-party service invoices for distinct persons must distribute credit through ISD (`01-175`, `05-071`). For internally generated services apply cross-charge valuation separately. With full branch credit and no invoice, the value may be deemed nil (`05-074`, `05-075`).

### Reconciliation

Under automatic balancing the inter-branch accounts always net to zero across the entity. What can still go wrong is **timing**: goods or cash sent but not yet acknowledged. An in-transit view lists transfers awaiting the other side's confirmation, by age.

## Inter-company

### Mirrored documents

One action creates both sides.

~~~mermaid
sequenceDiagram
  participant A as Entity A (seller)
  participant P as Platform
  participant B as Entity B (buyer)
  A->>P: Post inter-company sales invoice
  P->>P: Assign shared inter-company reference
  P->>B: Create proposed purchase bill (mirror), coded by B's rules
  B->>P: Approve and post (or auto-post by policy)
  P-->>A: Both sides linked, status matched
~~~

| Property | Detail |
|---|---|
| Shared reference | Both documents carry the same inter-company id, used for matching and elimination |
| Independent coding | Each side is coded by its own entity's rules (A's revenue is B's expense or asset) |
| Tax | Test taxability in A and credit eligibility in B separately. In the cited loan case interest is exempt. Test fees separately (`05-207`, `01-209`, `01-214`) |
| Withholding | Computed in B where the payment type attracts it; A sees the receivable for the credit |
| Pricing policy | A decision table per transaction type: cost, cost plus a percentage, price list, or a fixed fee. Stored on the document for transfer-pricing support |
| Currency | Each side in its functional currency; the document currency is shared |
| Auto-posting | Per pair and type: fully automatic, automatic under an amount, or manual approval |

### Common inter-company transactions

| Transaction | Seller or lender side | Buyer or borrower side |
|---|---|---|
| Sale of goods or services | Sales invoice | Purchase bill |
| Management or shared-service fee | Recurring invoice from an allocation run | Expense bill |
| Royalty and franchise fee | Invoice computed from the other party's sales | Expense bill |
| Reimbursement of costs paid on behalf | Debit note without margin | Expense in the right category |
| Loan | Loan given; interest accrual and invoice | Borrowing; interest expense with withholding only for covered payers, recipients and amounts (`02-037`) |
| Payment on behalf (central treasury) | Payment from A's bank against B's supplier bill | Supplier cleared; payable to A created |
| Staff secondment | Invoice for salary cost plus margin | Employee cost |
| Asset transfer | Asset sale | Asset purchase |
| Capital contribution, dividend | Investment; dividend income | Equity; dividend paid with withholding |

### Central payments

A group often pays from one entity's bank for everyone. The payment document names the paying entity and the beneficiary entity; the engine clears the supplier in the beneficiary's books and creates the inter-company payable and receivable in both.

### Related-party controls

| Control | Behaviour |
|---|---|
| Related-party flag | Derived from group structure and maintained on parties outside the group (directors, relatives, their firms) |
| Approval | Transactions with related parties can require a specific approver or reference to a board or shareholder approval record |
| Statutory limits | Loans to directors and related entities, and limits on loans and investments, are checked by the country pack at level warn, with the consequence shown; the entity may raise them [decision SWEEP-CMP-17] |
| Disclosure register | Related-party transactions and balances by nature, ready for the notes to accounts and the tax audit |

### Reconciliation

| View | Shows |
|---|---|
| Inter-company matrix | For each pair of entities: receivable in one versus payable in the other, with the difference |
| Unmatched items | Documents posted on one side only, or with different amounts or dates |
| Ageing of differences | How long a mismatch has stood |

Mirroring prevents most mismatches. The remainder come from documents created outside the mirror flow, timing across period ends, and currency. The close checklist asks for the matrix to be clean or explained before consolidation. Consolidating without that is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7].

## Franchise and other cross-tenant relationships

A franchisee is a separate business and usually a separate tenant. The same mirrored-document mechanism works across a [network link](/core/organisation-model/#networks-links-across-tenants), with the data shared limited to what the link grants.

| Flow | Franchisor | Franchisee |
|---|---|---|
| Royalty | Invoice computed from the franchisee's posted net sales for the period | Proposed expense bill |
| Marketing fund | Collections held in a liability, spent on campaigns, reported back | Contribution expense |
| Supplies from franchisor | Sales invoice | Purchase bill |
| Initial franchise fee | Recognised over the term or on fulfilment of obligations per the applicable standard | Intangible or expense per policy |
| Sales reporting | Sees agreed figures only | Controls what is shared |

Ownership models and who books revenue, cost and assets in each are in [Organisation patterns](/multi-entity/patterns/).

## Detailed rules

### Mirrored documents

The finance administrator of the buying entity changes the settings below; each change is dated and audited.

- The party on each side must be the one that stands for the other entity: the customer on the sales document represents the buying entity, and the supplier on the purchase document represents the selling entity. Any other party or entity is a check at level warn, naming both, and the pair shows as unmatched. The entity may raise the checks in this section. [decision SWEEP-CMP-39] Every override of a check is recorded and shown on the exception list. [gap GD-A-014]
- The two documents link to each other in both directions. An inter-company purchase bill or goods receipt that is not a return is expected to name its counterpart, with every line linked to a counterpart line. A missing link does not stop it: it posts, shows as unmatched, and an exception names the first line without a link [decision SWEEP-CMP-40]. [gap GL-A-107]
- Both documents are expected to use the same document currency. A different currency is a check at level warn, naming the counterpart and the expected currency, and the difference shows in the inter-company matrix [decision SWEEP-CMP-41]. [gap GL-A-107]
- A rate check on linked lines is a setting (off by default). A line mismatches when the absolute difference of the two unit rates, rounded to the rate's precision, is at least the tolerance (configurable default 0.01). The setting chooses warn or stop. Under stop, all mismatched lines are refused together with both rates, unless the user holds the override role. Lines with no link are not compared. [gap GL-A-107]
- Cancelling either document must clear the other side's link to it and return the pair to unmatched. Both keep the shared reference. The surviving document is not cancelled; a task asks its entity to correct it, and a mirror proposal not yet posted is withdrawn. If another posted document still points to the survivor, the link moves to the newest one. [gap GD-A-014]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| IC-01 | Automatic inter-branch lines under branch balancing, with counter-branch dimension | P0 |
| IC-02 | Taxable branch-transfer documents with nil profit effect and automatic mirror | P0 |
| IC-03 | In-transit view for goods and cash between branches | P1 |
| IC-04 | Cross-charge and input-distribution runs from allocation rules | P1 |
| IC-05 | Mirrored inter-company documents with shared reference and per-pair auto-post policy | P1 |
| IC-06 | Pricing policy table stored on inter-company documents | P2 |
| IC-07 | Central payment on behalf of another entity or branch | P1 |
| IC-08 | Inter-company matrix and unmatched-items report | P1 |
| IC-09 | Related-party flag, approvals, statutory checks and disclosure register | P1 |
| IC-10 | Cross-tenant mirrored documents and royalty computation over franchise links | P2 |
