---
title: "Organisation patterns"
description: "Twenty-two ways small and mid-size Indian businesses are actually structured, from a single shop to a franchised chain, and how each is configured."
sidebar:
  order: 1
---

[core] Shared entity controls. [Module events](/modules/module-contract/) retain their original entity and branch.

The [organisation model](/core/organisation-model/) is deliberately general. This page shows that it covers the structures found in the field. Each pattern is a configuration, not a different product.

## The three views

Every structure needs three views kept apart:

| View | Unit | Answers |
|---|---|---|
| Posting | Legal entity (with optional self-balancing branches) | Whose books is this in? |
| Tax | Registration | Whose return is this in? Is a transfer a supply? |
| Reporting | Any grouping: branch, brand, region, owner's group, statutory group | How is the business doing? |

Common ownership alone does not make a consolidation, and a branch boundary alone does not make a supply.

## Patterns

| # | Structure | Entities | Registrations | Configuration |
|---|---|---|---|---|
| 1 | Owner-run shop | 1 | 0 or 1 | Defaults only: one book, one cash drawer, one bank |
| 2 | One state, dependent stores | 1 | 1 shared | Stores as branches (tags); head office books everything; store-wise P&L |
| 3 | Independent regional branch | 1 | 1 or more | Branch balancing on: own trial balance, inter-branch current accounts, transfer cut-off |
| 4 | Two registered places in one state | 1 | 2 in the same state | Evaluate distinct-person supply and invoice treatment per movement [review S1-108] |
| 5 | Services firm with offices in several states | 1 | 1 per state where liable | Supplying office determined per invoice; state-wise returns; shared staff |
| 6 | Head office buying shared services | 1 | Regular registrations plus a distributor registration | Third-party service credit distributed by rule; assess internal services separately for cross-charge and valuation [review S1-108] |
| 7 | Group service company | 2 or more [review S1-108] | Each its own | Service invoices between companies; related-party review; reciprocal matching |
| 8 | Sibling companies under one owner | 2 or more | Each its own | Separate books and banks; an owner's combined view labelled as a combination, not a statutory consolidation |
| 9 | LLP and private company together | 2 | Each its own | Different entity profiles and calendars; inter-entity rent and fees |
| 10 | Parent with partly-held subsidiary | 2 or more | Each its own | Statutory consolidation with minority interest |
| 11 | Intermediate parent with a foreign subsidiary | 3 | Local registrations | Translation of the foreign entity; sub-consolidation without double counting |
| 12 | Joint venture | 3 | Venture's own | For joint control, equity under Ind AS or proportionate consolidation for a jointly controlled entity under AS, subject to exemptions (`12-010`, `12-025`) |
| 13 | Mixed company-owned and franchised chain | Brand company and each franchisee (linked tenants) | Each its own | Own stores consolidated; franchisees report through a network link; royalty engine |
| 14 | Company-owned outlet run by a franchisee | 2 | By actual supplier | Principal-or-agent decision per contract drives who books the sale |
| 15 | Franchisee-owned outlet run by the company | 2 | By actual supplier | Management fee; investor's capital and waterfall |
| 16 | Hotel with an external manager | Owner and manager | Owner for rooms; manager for its fee | Night-audit feed posts to the owner; manager's fee from the agreed base |
| 17 | Hotel on a revenue-share lease | Lessor and lessee | Lessee for guest supplies | Lessee's trading P&L; variable lease payment schedule |
| 18 | Retail chain with a distribution centre | 1 | 1 or several | Warehouse-to-store movement is a location transfer or a taxable transfer, by registration |
| 19 | Pharmacy chain with central purchasing | 1 or several | By purchaser and each seller | Central buying, branch receipts, expiry returns and supplier credits by owner |
| 20 | Factory, depot and outside job worker | 1 plus the job worker as a party | Plant and depot registrations | Own transfers separated from goods in a job worker's custody; return-deadline register |
| 21 | Branch carved out into a subsidiary | 1 becomes 2 | Old until cancelled; new for the subsidiary | Dated cut-over: open items bridged; historical seller preserved on refunds |
| 22 | Subsidiary absorbed into the parent | 2 become 1 | Successor mapping | Balances transferred with proof; old books archived read-only |

## Franchise formats

The four common formats differ in who owns the outlet and who operates it. The accounting follows a prior question: **who is the principal for the sale to the customer?**

~~~mermaid
quadrantChart
  title Franchise formats
  x-axis Company operates --> Franchisee operates
  y-axis Franchisee owns --> Company owns
  quadrant-1 COFO
  quadrant-2 COCO
  quadrant-3 FOCO
  quadrant-4 FOFO
~~~

| Format | Sale to the customer booked by | Costs | Assets | Settlement between the two |
|---|---|---|---|---|
| **COCO** company owned, company operated | Company | Company | Company | None; an ordinary branch |
| **COFO** company owned, franchisee operated | Franchisee if it resells as principal; company if the franchisee is an agent | As the contract assigns | Company owns premises and fit-out; stock per transfer terms | Buy-sell margin, or commission, plus any royalty |
| **FOCO** franchisee owned, company operated | Whichever party controls the supply under the contract | By obligor, with recharge | Franchisee funds assets | Management fee, minimum guarantee or revenue share |
| **FOFO** franchisee owned, franchisee operated | Franchisee | Franchisee | Franchisee | Royalty on a defined sales base; upfront fee; marketing fund; supply of goods |

[review S1-109] These are presets. Record control assessment, seller, merchant collecting payment, stock owner and refund obligation per contract version, outlet and channel. Flag conflicting evidence. Default unclear collections to a payable or unassigned with review. Link the agent collection and principal sale by transaction share. Report the agent's own earned fee separately. Authorise network sharing independently.

### Royalty engine

| Element | Detail |
|---|---|
| Contract as data | Version, parties, outlets, channels included, effective dates |
| Base | Net sales definition: which channels, refunds, discounts, taxes excluded |
| Rate | Flat, tiered, with minimums; different rates for different product groups |
| Source | The franchisee's daily sales summaries, shared through the network link |
| Statement | Period statement with the base, the tiers and the amount, visible to both sides |
| Invoice | Royalty invoice from franchisor to franchisee with tax; proposed bill on the other side pending local acceptance [review S1-109] |
| Late changes | A late refund recomputes the affected statement and raises a traceable adjustment |
| Upfront fees | Allocate to promised services and release as each is delivered under the accounting policy [review S1-109] |
| Marketing fund | Collected and spent through a separate fund account with its own reporting |

A collector acting for another principal books a **payable** to that principal until settlement, never revenue. Network sales reports never add a principal's gross sales and an agent's collection of the same sales.

[review S1-110] Store currency, time zone, statement period, included sale IDs and revisions, tax basis, minimum and rounding. Default to marginal tiers with each breakpoint included in the lower tier. For 5% on the first 100 and 8% above, sales of 150 yield 9 before minimum and tax. A retroactive tier on the full base is an option. Key a statement by contract, scope and period. On a late refund recompute under the original policy, compare with cumulative invoiced royalty and propose only the difference. Show disputed lines and both parties' acknowledgements.

## Industry examples

| Business | Typical structure | Key configuration |
|---|---|---|
| Hotel group, 12 properties | One company per property or one company with property branches; a management company | Property as branch with departmental dimensions (rooms, food and beverage, other); night-audit feed; management-fee contract |
| Quick-service restaurant franchise | Brand company with own outlets plus 80 franchisees | Daily sales feeds; aggregator settlements; royalty engine; network dashboard |
| Pharmacy chain, 40 stores in three states | One company, three registrations | Store branches; central purchase; inter-state transfers as supplies; expiry-return credits |
| Manufacturer with plant, two depots, job workers | One company, three registrations | Branch balancing; stock transfers; job-work register; stock valuation from the inventory module or an external feed |
| Family business with trading, property and services | Three entities under one family | Owner's combined view; inter-entity loans and rent with related-party flags |
| Start-up with a foreign parent | Indian subsidiary | Transfer-pricing documentation flags; foreign-currency inter-company; investor reporting |

## Changing structure over time

Structures change: a second store, a second state, incorporation of a proprietorship, a franchise roll-out, a demerger. Each is a dated configuration change with a guided flow and a balance proof. Historical documents keep the identity they were issued under.

## Evidence

Patterns, franchise formats and the configuration matrix are from the multi-entity research (claims 05-064 to 05-094 and 05-118 to 05-124 for registrations and transfers; 05-095 to 05-102 for branch accounting; 05-107 to 05-117, 05-216, 05-217 for franchise and principal-or-agent tests; 05-022 to 05-042, 05-236 to 05-245 for consolidation). Posting consequences shown are design proposals that assume the stated principal; real contracts must be reviewed before automatic treatment is enabled.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PTN-01 | Configuration templates for patterns 1 to 8 selectable at onboarding | P0 |
| PTN-02 | Guided transitions: add branch, add registration, add entity, with balance proof | P0 |
| PTN-03 | Principal-or-agent setting per contract and channel driving gross or net booking | P1 |
| PTN-04 | Royalty engine with contract versions, statements and invoices | P1 |
| PTN-05 | Network link for franchisee reporting with consent and scope | P1 |
| PTN-06 | Owner's combined view labelled distinctly from statutory consolidation | P1 |
| PTN-07 | Carve-out and absorption flows preserving historical issuer identity | P2 |
