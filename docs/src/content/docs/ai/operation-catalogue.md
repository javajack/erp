---
title: "Operation and event catalogue"
description: "The single list of operations, HTTP routes, MCP tools and events, with owner, permission, retry rule and the names that were replaced."
sidebar:
  order: 7
---

[core] Every action in the product has one operation. A person's screen, a customer's program and an agent all use it. This page is the single source for its names. Where another page uses a different name, this page wins. What an operation does is described on its owner page.

The catalogue holds 185 operations and 32 events. No sector pack owns one. A [pack](/product/layer-map/) selects operations, names the fields and sets checks. It adds no route, tool, permission or event.

## How names are formed

| Name | Rule | Example |
|---|---|---|
| Operation | A record in lower case, then a verb where the record has more than one action. Words inside a part use an underscore. For a write, `.preview` is the dry run and `.commit` is the write | `bank_line.match`, `order.preview`, `order.commit` |
| HTTP route | A plural noun with hyphens. A state change is `:verb` on one record. Paths follow `/v1/entities/{entity}/` unless they start with `/v1` | `POST bank-lines/{id}:match` |
| MCP tool | One of the nine [toolsets](/ai/mcp-server/#toolsets), a dot, a verb and a noun. The toolset shows the side effect: a `draft` tool never posts | `post.match_bank_line` |
| Event | A record and a past tense verb. One name for one fact. The kind of document, feed or dispatch is in the payload and never in the name | `document.posted` |

A tool that saves a document is always a draft tool. `post.post_document` posts the saved document, for every type and every module. This keeps consent to draft apart from consent to post. Counter operations are the exception, because a counter bill is [created and posted in one step](/modules/point-of-sale/#documents).

Many reads share `analyse.run_report`. The operation name is then the report id. Where one operation covers several cases, the input carries a `kind` or an `action`, and the owner page lists them.

## How to read the tables

| Column | Meaning |
|---|---|
| Kind | `read` changes nothing. `draft` saves something that is not yet in the books. `post` changes the books, stock, custody or settings. `external` leaves the platform. These map to the [side-effect classes](/ai/principles/#5-side-effects-are-classified). An operation marked for a person is in the administrative class or is a human decision |
| Permission | The least scope. The caller also needs the grant for the entity, branch, record and field, and an agent needs its delegator's grant too |
| Dry run | `Yes` means `dry_run` and `:preview` return the full effect and change nothing, as in [preview, then commit](/ai/api-design/#preview-then-commit) |
| Event | Emitted after commit. A draft shows `document.proposed`. The same save by a person emits `document.drafted` |

The idempotency and concurrency column uses these letters. The words after the letter say what identifies the business event. The rules themselves are in [idempotency](/ai/api-design/#idempotency) and [concurrency](/ai/api-design/#concurrency).

| Letter | Rule |
|---|---|
| R | Read. No key. Lists use a cursor and `as_known_on` |
| S | Save. `Idempotency-Key` for the attempt, and the named origin is claimed once for ever. A new version of a saved record carries `If-Match` |
| C | Change of state. `Idempotency-Key` and `If-Match` on the named version |
| L | As C, with the named balances or records locked in the fixed order and checked again before the commit |
| F | Feed. The session and each row are claimed once for ever. A repeat returns the first result, and a changed row is a linked correction |
| X | External. The frozen request and its reference are stored before sending. An unknown outcome is looked up by that reference before any retry |

## Guardrails

- A person accepts a proposal. An agent never accepts a proposal, its own or another's. It may withdraw one it made.
- A person approves a document, and never one that they made where the entity separates the two duties.
- A person releases a payment and files a statutory return. No tool exists for either.
- No tool changes a role, a supplier's bank details or a locked period.
- An agent may post only inside its [level and policy](/ai/agent-model/#autonomy-levels), through the `post` and `feeds` tools in these tables.
- Other sends need a person, or a recorded standing grant with limits, as [side effects](/ai/principles/#5-side-effects-are-classified) state.

## Core operations

### Reading and explaining

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `caller.get` | `GET /v1/me` | `context.whoami` | read | `books.read` | R | Not needed | None | [MCP server](/ai/mcp-server/) |
| `entity.list` | `GET /v1/entities` | `context.list_entities` | read | `books.read` | R | Not needed | None | [Organisation](/core/organisation-model/) |
| `branch.list` | `GET branches` | `context.list_branches` | read | `books.read` | R | Not needed | None | [Organisation](/core/organisation-model/) |
| `period.status` | `GET periods` | `context.get_period_status` | read | `books.read` | R | Not needed | None | [Period close](/workflows/period-close/) |
| `document.allowed_actions` | `GET documents/{id}/allowed-actions` | `context.list_allowed_actions` | read | `books.read` | R | Not needed | None | [API design](/ai/api-design/) |
| `record.search` | `GET search` | `find.search` | read | `books.read` | R | Not needed | None | [API design](/ai/api-design/) |
| `document.get` | `GET documents/{id}` | `find.get_document` | read | `books.read` | R | Not needed | None | [Documents](/core/documents/) |
| `party.get` | `GET parties/{id}` | `find.get_party` | read | `books.read` | R | Not needed | None | [Master data](/core/master-data/) |
| `open_item.list` | `GET open-items` | `find.list_open_items` | read | `books.read` | R | Not needed | None | [Open items](/core/open-items/) |
| `bank_line.list` | `GET bank-lines` | `find.list_bank_lines` | read | `books.read` and the account | R | Not needed | None | [Banking](/workflows/banking-and-cash/) |
| `task.list` | `GET exceptions` | `find.list_tasks` | read | `books.read` | R | Not needed | None | [MCP server](/ai/mcp-server/) |
| `job.get` | `GET jobs/{id}` | `find.get_job` | read | The grant of the command that started the job | R | Not needed | None | [API design](/ai/api-design/) |
| `operation.result` | `GET operations/{operation}/result` | `find.get_operation_result` | read | The grant of the original command | R, with the original key in the header | Not needed | None | [API design](/ai/api-design/) |
| `report.run` | `GET reports/{report}` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Reporting](/workflows/reporting/) |
| `measure.query` | `POST measures:query` | `analyse.query_measures` | read | `books.read` | R | Not needed | None | [MCP server](/ai/mcp-server/) |
| `balance.explain` | `GET balances/{account}/explain` | `analyse.explain_balance` | read | `books.read` | R | Not needed | None | [AI-first principles](/ai/principles/) |
| `document.explain` | `GET documents/{id}/explain` | `analyse.explain_journal` | read | `books.read` | R | Not needed | None | [API design](/ai/api-design/) |
| `tax.explain` | `GET documents/{id}/tax-trace` | `analyse.explain_tax` | read | `books.read` | R | Not needed | None | [Tax engine](/core/tax-engine/) |
| `setting.explain` | `GET settings/{key}/explain` | `analyse.explain_setting` | read | `books.read` | R | Not needed | None | [Configuration](/core/configuration-model/) |
| `settlement.explain` | `GET settlements/{id}/bridge` | `analyse.explain_settlement` | read | `books.read` | R | Not needed | None | [External sub-ledgers](/core/external-subledgers/) |
| `setting.get` | `GET settings/{key}` | `setup.get_setting` | read | `admin.config` | R | Not needed | None | [Configuration](/core/configuration-model/) |
| `capability.list` | `GET capabilities` | `setup.list_capabilities` | read | `admin.config` | R | Not needed | None | [Configuration](/core/configuration-model/) |
| `compliance_task.list` | `GET compliance-tasks` | `comply.list_compliance_tasks` | read | `compliance.prepare` | R | Not needed | None | [Compliance calendar](/compliance/calendar/) |
| `party_registration.check` | `GET parties/{id}/registration-check` | `comply.check_party_registration` | read | `compliance.prepare` | R | Not needed | None | [Master data](/core/master-data/) |
| `document.preview` | `POST documents/{id}:preview` | `draft.preview_posting` | read | `books.draft` | C: document version. Saves nothing | Not needed | None | [API design](/ai/api-design/) |

### Document life

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `document.edit` | `PATCH documents/{id}` | None | draft | `books.draft` | C: document version | Yes | `document.updated` | [Documents](/core/documents/) |
| `document.accept` | `POST documents/{id}:accept` | None | draft | `books.draft`, a person | C: proposal and decision | Yes | `document.drafted` | [Documents](/core/documents/) |
| `document.reject` | `POST documents/{id}:reject` | `draft.reject_proposal` | draft | `books.draft` | C: proposal and decision | Yes | `document.rejected` | [Documents](/core/documents/) |
| `document.submit` | `POST documents/{id}:submit` | `draft.submit_for_review` | draft | `books.draft` | C: document version and preview | Yes | `approval.requested` | [Documents](/core/documents/) |
| `document.approve` | `POST documents/{id}:approve` | None | draft | Approver grant, a person other than the maker | C: document version, policy step and preview digest | Yes | `document.approved` | [Access](/multi-entity/access-and-approvals/) |
| `document.post` | `POST documents/{id}:post` | `post.post_document` | post | `books.post` and the grant for the document type | L: document version and preview | Yes | `document.posted`, `stock.moved`, `allocation.recorded` | [Documents](/core/documents/) |
| `document.cancel` | `POST documents/{id}:cancel` | `post.reverse_document` | post | `books.post` and the reversal grant | L: document, shares and reason | Yes | `document.reversed`, `document.cancelled`, `stock.moved`, `allocation.reversed` | [Documents](/core/documents/) |
| `document.amend` | `POST documents/{id}:amend` | `draft.prepare_amendment` | draft | `books.draft` | S: original document, cause and shares | Yes | `document.proposed` | [Documents](/core/documents/) |

### Finance records

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `sales_invoice` | `POST sales-invoices` | `draft.prepare_sales_invoice` | draft | `books.draft` | S: sale origin | Yes | `document.proposed` | [Sales](/workflows/sales-and-receivables/) |
| `purchase_bill` | `POST purchase-bills` | `draft.prepare_purchase_bill` | draft | `books.draft` | S: supplier registration, bill number and year | Yes | `document.proposed` | [Documents](/core/documents/) |
| `note` | `POST notes` | `draft.prepare_note` | draft | `books.draft` | S: original document, cause and shares | Yes | `document.proposed` | [Documents](/core/documents/) |
| `receipt` | `POST receipts` | `draft.prepare_receipt` | draft | `books.draft` | S: bank line, tender reference, or device epoch and sequence | Yes | `document.proposed` | [Open items](/core/open-items/) |
| `payment` | `POST payments` | `pay.prepare_payment` | draft | `payments.prepare` | S: payment intent and payee version | Yes | `document.proposed` | [Purchases](/workflows/purchases-and-payables/) |
| `payment_batch` | `POST payment-batches` | `pay.prepare_payment_batch` | draft | `payments.prepare` | S: batch intent. Reserves each amount once | Yes | `document.proposed` | [Purchases](/workflows/purchases-and-payables/) |
| `journal` | `POST journals` | `draft.prepare_journal` | draft | `books.draft` | S: cause of the adjustment | Yes | `document.proposed` | [Journals](/workflows/journals-and-adjustments/) |
| `expense_claim` | `POST expense-claims` | `draft.prepare_expense_claim` | draft | `books.draft` | S: voucher origin | Yes | `document.proposed` | [Expenses](/workflows/expenses-and-reimbursements/) |
| `agreement` | `POST agreements` | `draft.prepare_agreement` | draft | `books.draft` and the accounting configuration permission | S: party, agreement and effective date | Yes | `document.proposed` | [Recurring agreements](/core/documents/#recurring-agreements) |
| `evidence.attach` | `POST evidence` | `draft.attach_evidence` | draft | `books.draft` | S: file digest and parent record | Yes | `evidence.attached` | [Documents](/core/documents/) |
| `evidence.link` | `POST evidence-links` | `draft.link_evidence` | draft | `books.draft` | S: observation, target line and role | Yes | `document.proposed` | [Evidence and mandates](/core/documents/#evidence-and-mandates) |
| `claim` | `POST claims` | `draft.prepare_claim` | draft | `books.draft` | S: incident and original line shares | Yes | `document.proposed` | [Claim desk](/core/documents/#principal-and-supplier-claims) |
| `claim.record` | `POST claims/{id}:record` | `post.record_claim_event` | post | `books.post` and the claims grant | L: response origin and claim version | Yes | `claim.updated` | [Claim desk](/core/documents/#principal-and-supplier-claims) |
| `right` | `POST rights` | `draft.prepare_right` | draft | `books.draft` | S: right, milestone and action | Yes | `document.proposed` | [Rights and deductions](/core/open-items/#rights-and-deductions) |
| `security` | `POST securities` | `draft.prepare_security` | draft | `books.draft` | S: instrument, issuer reference and action | Yes | `document.proposed` | [Rights and deductions](/core/open-items/#rights-and-deductions) |
| `advice` | `POST advices` | `draft.prepare_advice` | draft | `books.draft` | S: payer, advice reference and row | Yes | `document.proposed` | [Rights and deductions](/core/open-items/#rights-and-deductions) |
| `follow_up` | `POST follow-ups` | `draft.prepare_follow_up` | draft | `books.draft` | S: subject, stage and recipient | Yes | `document.proposed` | [Rights and deductions](/core/open-items/#rights-and-deductions) |
| `custody` | `POST custody-vouchers` | `draft.prepare_custody` | draft | `books.draft` | S: transfer or slip origin | Yes | `document.proposed` | [Cash and field custody](/core/open-items/#cash-and-field-custody) |
| `handover` | `POST handovers` | `draft.prepare_handover` | draft | `books.draft` | S: session and transfer leg | Yes | `document.proposed` | [Cash and field custody](/core/open-items/#cash-and-field-custody) |
| `handover.record` | `POST handovers/{id}:record` | `post.record_handover` | post | `books.post` and the custody grant | L: custody step and handover version | Yes | `handover.recorded` | [Cash and field custody](/core/open-items/#cash-and-field-custody) |
| `bank_line.match` | `POST bank-lines/{id}:match` | `post.match_bank_line` | post | `books.post` | L: bank line, outcome and shares | Yes | `bank_line.matched`, `bank_line.unmatched` | [Banking](/workflows/banking-and-cash/) |
| `settlement.allocate` | `POST settlements`, `POST settlements/{id}:allocate` | `post.settle_open_items` | post | `books.post` | L: receipt, credit or clearing share and each open item | Yes | `allocation.recorded`, `allocation.reversed` | [Open items](/core/open-items/) |
| `resource_assignment` | `POST resource-assignments` | `draft.prepare_assignment` | draft | `books.draft` | S: resource, interval and prior version | Yes | `document.proposed` | [Resources and assignments](/core/master-data/#resources-and-assignments) |
| `task.review` | `POST exceptions/{id}:review` | `draft.review_task` | draft | `books.draft` and the review grant | C: task version | Yes | `exception.reviewed` | [Finance routines](/workflows/finance-routines/) |
| `tax_return` | `POST returns` | `comply.prepare_return` | draft | `compliance.prepare` | S: registration, period, form and source snapshot | Yes | `document.proposed` | [Pack architecture](/compliance/pack-architecture/) |
| `tax_statement.reconcile` | `POST tax-comparisons` | `comply.reconcile_tax_statement` | draft | `compliance.prepare` | S: registration, period, statement kind and digest | Yes | `document.proposed` | [Pack architecture](/compliance/pack-architecture/) |
| `statutory_document` | `POST statutory-documents` | `comply.prepare_statutory_document` | draft | `compliance.prepare` | S: document or movement leg, kind and action | Yes | `document.proposed` | [Pack architecture](/compliance/pack-architecture/) |
| `configuration_change` | `POST configuration-changes` | `setup.propose_configuration_change` | draft | `admin.config` | S: setting or master, scope and effective date | Yes | `configuration.proposed` | [Configuration](/core/configuration-model/) |

### Feeds

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `feed.daily_sales` | `POST feeds/daily-sales` | `feeds.submit_daily_sales` | post | `feeds.sales` | F: source, branch and session | Yes | `feed.received`, `document.posted` | [External sub-ledgers](/core/external-subledgers/) |
| `feed.settlement` | `POST feeds/settlements` | `feeds.submit_settlement` | post | `feeds.settlement`, and `books.post` to apply | F: provider account, session and row | Yes | `feed.received`, `document.posted`, `allocation.recorded` | [External sub-ledgers](/core/external-subledgers/) |
| `feed.stock_valuation` | `POST feeds/stock-valuations` | `feeds.submit_stock_valuation` | post | `feeds.stock` | F: source, branch and period | Yes | `feed.received`, `document.posted` | [External sub-ledgers](/core/external-subledgers/) |
| `feed.payroll_register` | `POST feeds/payroll-registers` | `feeds.submit_payroll_register` | post | `feeds.payroll` | F: source and pay period | Yes | `feed.received`, `document.posted` | [External sub-ledgers](/core/external-subledgers/) |
| `feed.statement` | `POST feeds/statements` | `feeds.submit_statement` | draft | `feeds.bank` or `feeds.evidence` | F: account or issuer, session and row | Yes | `feed.received` | [External sub-ledgers](/core/external-subledgers/) |

### For people only

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `payment.release` | `POST payment-batches/{id}:release` | None | external | Payment releaser, a person with a second factor | X: batch and frozen preview | Yes | `dispatch.sent` | [Access](/multi-entity/access-and-approvals/) |
| `tax_return.file` | `POST returns/{id}:file` | None | external | Authorised signatory, a person | X: return version and packet digest | Yes | `dispatch.sent` | [Pack architecture](/compliance/pack-architecture/) |
| `statutory_document.send` | `POST statutory-documents/{id}:send` | None | external | A person, or a recorded standing grant with limits | X: document, kind and action | Yes | `dispatch.sent` | [Integrations](/platform/integrations/) |
| `message.send` | `POST messages/{id}:send` | None | external | A person, or a recorded standing grant with limits | X: message version and recipient | Yes | `dispatch.sent` | [Finance routines](/workflows/finance-routines/) |
| `configuration_change.activate` | `POST configuration-changes/{id}:activate` | None | post | `admin.config`, a person | C: change version and effective date | Yes | `configuration.activated` | [Configuration](/core/configuration-model/) |
| `period.lock` | `POST periods/{id}:lock` | None | post | Period grant, a person | L: period version | Yes | `period.locked` | [Period close](/workflows/period-close/) |
| `period.reopen` | `POST periods/{id}:reopen` | None | post | Period grant, a person | L: period version | Yes | `period.reopened` | [Period close](/workflows/period-close/) |
| `access.change` | `POST grants` | None | post | Access administrator, a person | C: grant version | Yes | `access.changed` | [Access](/multi-entity/access-and-approvals/) |
| `party.bank_detail.change` | `POST parties/{id}/bank-details` | None | post | Bank detail maker and a separate verifier, both people | C: party version | Yes | `master.updated` | [Access](/multi-entity/access-and-approvals/) |

## Module operations

A module operation exists only while the [module](/modules/module-contract/#enabling-and-disabling) is on. A document of any module is cancelled with `document.cancel`.

### Inventory

[module: inventory]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `stock.balance` | `GET stock/balances` | `find.get_stock_balance` | read | `books.read` | R | Not needed | None | [Inventory](/modules/inventory/) |
| `stock.ledger` | `GET stock/ledger` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Inventory](/modules/inventory/) |
| `stock.explain_cost` | `GET stock/movements/{id}/cost` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Inventory](/modules/inventory/) |
| `stock.availability` | `GET stock/availability` | `find.get_stock_availability` | read | `books.read` | R | Not needed | None | [Inventory](/modules/inventory/) |
| `stock.reconcile` | `GET stock/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Inventory](/modules/inventory/) |
| `stock.movement` | `POST stock/movements` | `draft.prepare_stock_movement` | draft | `books.draft` and the stock grant | S: source line, leg and unit | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.count` | `POST stock/counts` | `draft.prepare_stock_count` | draft | `books.draft` and the stock grant | S: count session and bucket | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.opening` | `POST stock/openings` | `draft.prepare_opening_stock` | draft | `books.draft` and the stock grant | S: entity, location and cut-over date | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.standard_cost` | `POST stock/standard-costs` | `draft.prepare_standard_cost` | draft | `books.draft` and the stock grant | S: item and effective date | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.request` | `POST stock/requests` | `draft.prepare_stock_request` | draft | `books.draft` and the stock grant | S: demand origin | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.pick` | `POST stock/picks` | `draft.prepare_pick_list` | draft | `books.draft` and the stock grant | S: order lines | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.reservation` | `POST stock/reservations` | `draft.prepare_stock_reservation` | draft | `books.draft` and the stock grant | S: demand line and action | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.inspection` | `POST stock/inspections` | `draft.prepare_inspection` | draft | `books.draft` and the stock grant | S: inspected line and scan | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.item` | `POST stock/items` | `draft.prepare_stock_item` | draft | `books.draft` and the item grant | C: item version | Yes | `document.proposed` | [Inventory](/modules/inventory/) |
| `stock.location.lock` | `POST stock/locations/{id}:lock` | None | post | `admin.config`, a person | L: location version | Yes | `configuration.activated` | [Inventory](/modules/inventory/) |

### Selling and buying

[module: trade]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `price.quote` | `GET price-quotes` | `find.get_price_quote` | read | `books.read` | R | Not needed | None | [Selling and buying](/modules/trade/) |
| `order.progress` | `GET orders/{id}/progress` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Selling and buying](/modules/trade/) |
| `trade.open_lines` | `GET orders/open-lines` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Selling and buying](/modules/trade/) |
| `trade.reconcile` | `GET trade/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Selling and buying](/modules/trade/) |
| `credit.exposure` | `GET credit-exposure` | `find.get_credit_exposure` | read | `books.read` | R | Not needed | None | [Selling and buying](/modules/trade/) |
| `quotation` | `POST quotations` | `draft.prepare_quotation` | draft | `books.draft` and the sales grant | S: enquiry or notice origin and version | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `order` | `POST orders` | `draft.prepare_order` | draft | `books.draft` and the order grant | S: order origin and version | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `sourcing` | `POST sourcing` | `draft.prepare_sourcing` | draft | `books.draft` and the purchase grant | S: request origin and supplier | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `delivery` | `POST deliveries` | `draft.prepare_delivery` | draft | `books.draft` and the stock grant | S: dispatch origin | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `acceptance` | `POST acceptances` | `draft.prepare_acceptance` | draft | `books.draft` and the order grant | S: certificate, proof or report row | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `goods_receipt` | `POST goods-receipts` | `draft.prepare_goods_receipt` | draft | `books.draft` and the stock grant | S: receiving origin | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `goods_return` | `POST goods-returns` | `draft.prepare_goods_return` | draft | `books.draft` and the stock grant | S: return occurrence and direction | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `landed_cost` | `POST landed-costs` | `draft.prepare_landed_cost` | draft | `books.draft` and the stock grant | S: charge line and version | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `bill_match` | `POST bill-matches` | `draft.prepare_bill_match` | draft | `books.draft` | S: bill line and receipt or order line | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `order.to_invoice` | `POST orders/{id}:bill` | `draft.prepare_order_billing` | draft | `books.draft` | S: order, fulfilment shares and billing intent | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `accrual.unbilled` | `POST unbilled-accruals` | `draft.prepare_unbilled_accrual` | draft | `books.draft` | S: entity and period | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `pricing_rule` | `POST pricing-rules` | `draft.prepare_pricing_rule` | draft | `books.draft` and the pricing grant | S: rule and effective date | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `load` | `POST loads` | `draft.prepare_load` | draft | `books.draft` and the dispatch grant | S: load, leg and action | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `service_cost` | `POST service-costs` | `draft.prepare_service_cost` | draft | `books.draft` and the dispatch grant | S: slip or hire origin and version | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `route_session` | `POST route-sessions` | `draft.prepare_route_session` | draft | `books.draft` and the route grant | S: run, visit and action | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |
| `partner_statement` | `POST partner-statements` | `draft.prepare_partner_statement` | draft | `books.draft` | S: partner, terms version and period | Yes | `document.proposed` | [Selling and buying](/modules/trade/) |

### Manufacturing

[module: manufacturing]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `bom.get` | `GET boms/{id}` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `bom.compare` | `GET boms:compare` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `production.cost.explain` | `GET production-receipts/{id}/cost` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `production.wip` | `GET production-orders/wip` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `production.margin` | `GET production-orders/margin` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `jobwork.statement` | `GET jobwork-statements` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `manufacturing.reconcile` | `GET manufacturing/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Manufacturing](/modules/manufacturing/) |
| `bom` | `POST boms` | `draft.prepare_bom` | draft | `books.draft` and the production grant | S: product and version | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `bom.cost_update` | `POST bom-cost-updates` | `draft.prepare_bom_cost_update` | draft | `books.draft` and the production grant | S: cost cut and affected bills | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.plan` | `POST production-plans` | `draft.prepare_production_plan` | draft | `books.draft` and the production grant | S: demand cut | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.order` | `POST production-orders` | `draft.prepare_production_order` | draft | `books.draft` and the production grant | S: order origin and action | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.card.log` | `POST job-card-logs` | `draft.prepare_job_card_log` | draft | `books.draft` and the production grant | S: card, operation and action | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.issue` | `POST production-issues` | `draft.prepare_production_issue` | draft | `books.draft` and the production grant | S: order and issue origin | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.receive` | `POST production-receipts` | `draft.prepare_production_receipt` | draft | `books.draft` and the production grant | S: order and output origin | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `production.disassemble` | `POST disassemblies` | `draft.prepare_disassembly` | draft | `books.draft` and the production grant | S: source entry and share | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `jobwork.order` | `POST jobwork-orders` | `draft.prepare_jobwork_order` | draft | `books.draft` and the production grant | S: order origin | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `jobwork.move` | `POST jobwork-moves` | `draft.prepare_jobwork_move` | draft | `books.draft` and the production grant | S: challan or ticket origin and leg | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |
| `jobwork.receipt` | `POST jobwork-receipts` | `draft.prepare_jobwork_receipt` | draft | `books.draft` and the production grant | S: return origin and share | Yes | `document.proposed` | [Manufacturing](/modules/manufacturing/) |

### Point of sale

[module: point of sale]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `pos.shift.status` | `GET shifts` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.shift.expected` | `GET shifts/{id}/expected` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.bill.search` | `GET counter-bills` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.returnable` | `GET counter-bills/{id}/returnable` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.sync.status` | `GET devices/sync-status` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `loyalty.balance` | `GET loyalty-balances` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `voucher.balance` | `GET voucher-balances` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.reconcile` | `GET pos/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.shift.open` | `POST shifts:open` | `post.open_shift` | post | `books.post` and the counter grant | L: device, counter and opening | Yes | `document.posted` | [Point of sale](/modules/point-of-sale/) |
| `pos.bill` | `POST counter-bills` | `post.record_counter_bill` | post | `books.post` and the counter grant | L: device bill origin | Yes | `document.posted`, `stock.moved` | [Point of sale](/modules/point-of-sale/) |
| `pos.return` | `POST counter-returns` | `post.record_counter_return` | post | `books.post` and the refund grant | L: return occurrence | Yes | `document.posted`, `stock.moved` | [Point of sale](/modules/point-of-sale/) |
| `pos.till_movement` | `POST till-movements` | `post.record_till_movement` | post | `books.post` and the counter grant | L: voucher origin | Yes | `document.posted` | [Point of sale](/modules/point-of-sale/) |
| `pos.shift.close` | `POST shifts/{id}:close` | `post.close_shift` | post | `books.post` and the shift close grant | L: shift cut-off | Yes | `document.posted` | [Point of sale](/modules/point-of-sale/) |
| `pos.sync` | `POST devices/{id}:sync` | `feeds.sync_counter` | post | `feeds.counter` and the grant for each event | F: device epoch, sequence and manifest | Yes | `feed.received`, `document.posted` | [Point of sale](/modules/point-of-sale/) |
| `pos.ticket` | `POST tickets` | `draft.prepare_ticket` | draft | `books.draft` and the counter grant | S: ticket origin, line and revision | Yes | `ticket.recorded` | [Point of sale](/modules/point-of-sale/#station-tickets) |
| `voucher.issue` | `POST vouchers` | `draft.prepare_voucher` | draft | `books.draft` and the counter grant | S: voucher number | Yes | `document.proposed` | [Point of sale](/modules/point-of-sale/) |
| `loyalty.expire` | `POST loyalty-expiries` | `draft.prepare_loyalty_expiry` | draft | `books.draft` | S: programme and expiry date | Yes | `document.proposed` | [Point of sale](/modules/point-of-sale/) |
| `pos.ticket.search` | `GET tickets` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Point of sale](/modules/point-of-sale/) |
| `pos.ticket.action` | `POST tickets/{id}:act` | `draft.record_ticket_action` | draft | `books.draft` and the counter grant | C: ticket revision, line and action | Yes | `ticket.recorded` | [Point of sale](/modules/point-of-sale/#station-tickets) |

### Payroll and HR

[module: payroll and HR]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `leave.balance` | `GET leave-balances` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Payroll and HR](/modules/payroll-and-hr/) |
| `attendance.view` | `GET attendance` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.slip.explain` | `GET payroll-slips/{id}/explain` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.reconcile` | `GET payroll/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.dues` | `GET payroll/dues` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Payroll and HR](/modules/payroll-and-hr/) |
| `employee` | `POST employees` | `draft.prepare_employee` | draft | `books.draft` and the HR grant | S: employee and effective date | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `leave.apply` | `POST leave-applications` | `draft.prepare_leave_application` | draft | `books.draft` and the HR grant | S: employee and dates | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `leave.decide` | `POST leave-applications/{id}:decide` | None | draft | Leave approver, a person | C: application version | Yes | `document.approved` | [Payroll and HR](/modules/payroll-and-hr/) |
| `attendance.record` | `POST attendance` | `draft.prepare_attendance` | draft | `books.draft` and the HR grant | S: person, shift and punch origin | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `attendance.correct` | `POST attendance-corrections` | `draft.prepare_attendance_correction` | draft | `books.draft` and the HR grant | S: original mark and cause | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.run` | `POST payroll-runs` | `draft.prepare_payroll_run` | draft | `books.draft` and the payroll grant | S: entity, pay group and period | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.payment.propose` | `POST payroll-runs/{id}:propose-payment` | `pay.prepare_payment_batch` | draft | `payments.prepare` and the payroll grant | S: run and payment intent | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.provision` | `POST payroll-provisions` | `draft.prepare_payroll_provision` | draft | `books.draft` and the payroll grant | S: entity, benefit and period | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `final_settlement` | `POST final-settlements` | `draft.prepare_final_settlement` | draft | `books.draft` and the payroll grant | S: employee and exit | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `payroll.site_pack` | `POST payroll-site-packs` | `draft.prepare_site_pack` | draft | `books.draft` and the payroll grant | S: site, month and source cut | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |
| `hr.record` | `POST hr-records` | `draft.prepare_hr_record` | draft | `books.draft` and the HR grant | S: record type and origin | Yes | `document.proposed` | [Payroll and HR](/modules/payroll-and-hr/) |

### Fixed assets and projects

[module: assets and projects]

| Operation | Route | MCP tool | Kind | Permission | Idempotency and concurrency | Dry run | Event | Owner page |
|---|---|---|---|---|---|---|---|---|
| `asset.register` | `GET assets` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.explain` | `GET assets/{id}/explain` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.reconcile` | `GET assets/reconciliation` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project.cost` | `GET project-costs` | `analyse.run_report` | read | `books.read` | R | Not needed | None | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset` | `POST assets` | `draft.prepare_asset` | draft | `books.draft` and the asset grant | S: asset origin | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.capitalise` | `POST asset-capitalisations` | `draft.prepare_capitalisation` | draft | `books.draft` and the asset grant | S: asset and consumed lines | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.depreciation` | `POST depreciation-runs` | `draft.prepare_depreciation_run` | draft | `books.draft` and the asset grant | S: layer and date | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.revalue` | `POST asset-revaluations` | `draft.prepare_asset_revaluation` | draft | `books.draft` and the asset grant | S: asset and valuation | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.impair` | `POST asset-impairments` | `draft.prepare_asset_impairment` | draft | `books.draft` and the asset grant | S: asset and assessment | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.transfer` | `POST asset-transfers` | `draft.prepare_asset_transfer` | draft | `books.draft` and the asset grant | S: asset and movement | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.split` | `POST asset-splits` | `draft.prepare_asset_split` | draft | `books.draft` and the asset grant | S: asset and share | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.repair` | `POST asset-repairs` | `draft.prepare_asset_repair` | draft | `books.draft` and the asset grant | S: asset and repair origin | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.dispose` | `POST asset-disposals` | `draft.prepare_asset_disposal` | draft | `books.draft` and the asset grant | S: asset and disposal | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.restore` | `POST asset-restorations` | `draft.prepare_asset_restoration` | draft | `books.draft` and the asset grant | S: disposal reversed | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `asset.maintenance.log` | `POST asset-maintenance` | `draft.prepare_maintenance_log` | draft | `books.draft` and the asset grant | S: asset and task | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project` | `POST projects` | `draft.prepare_project` | draft | `books.draft` and the project grant | S: contract, unit or variation origin and version | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project.task` | `POST project-tasks` | `draft.prepare_project_task` | draft | `books.draft` and the project grant | S: project and task version | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project.measurement` | `POST measurements` | `draft.prepare_measurement` | draft | `books.draft` and the project grant | S: sheet or certificate origin and line | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `timesheet` | `POST timesheets` | `draft.prepare_timesheet` | draft | `books.draft` and the project grant | S: person, date and entry | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project.bill.propose` | `POST project-bills` | `draft.prepare_project_bill` | draft | `books.draft` and the project grant | S: contract version and bill intent | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |
| `project.recognise` | `POST recognition-runs` | `draft.prepare_recognition_run` | draft | `books.draft` and the project grant | S: contract, layer and through date | Yes | `document.proposed` | [Fixed assets and projects](/modules/assets-and-projects/) |

## Events

All events share one envelope: event id, event name, time recorded, tenant, entity, branch where it applies, object type, object id, object version and trace id. The last column lists the keys added for that event. Amounts and personal data stay out of the payload. The receiver reads the object under its own grants.

Delivery, signing, order, retry and replay follow [events and webhooks](/ai/api-design/#events-and-webhooks). In short, delivery is at least once and order is not guaranteed, so a receiver removes repeats by event id and compares the object version. Events of one commit carry the same trace id.

| Event | The fact | Keys added |
|---|---|---|
| `document.drafted` | A person saves a draft, or accepts a proposal into one | document type, version |
| `document.proposed` | An agent, import or schedule saves a proposal | document type, version, evidence ids |
| `document.updated` | A draft is edited | document type, version |
| `document.rejected` | A proposal is rejected or withdrawn by its maker | document type, version |
| `approval.requested` | A document is submitted and waits for an approver | document type, version, policy step |
| `document.approved` | An approver signs a version | document type, version, policy step |
| `document.posted` | A document takes effect. This covers financial, stock and non-financial documents of every type | document type, version, journal ids, business date |
| `document.reversed` | A posted document is cancelled by a linked reversal | document type, version, reversal id |
| `document.cancelled` | A document that was never posted is withdrawn | document type, version |
| `stock.moved` | Stock ledger entries are written, by any document or adjustment | document id, entry ids |
| `allocation.recorded` | A receipt, payment, credit or clearing balance is applied to open items. This is the only event for it | allocation id, source id, open item ids |
| `allocation.reversed` | An allocation is undone | allocation id, original allocation id |
| `bank_line.matched` | A bank line is matched, with outcome cleared or returned | bank line id, match id, outcome |
| `bank_line.unmatched` | A match is undone | bank line id, match id |
| `feed.received` | A feed session, statement or device batch is accepted | stream, session, job id |
| `evidence.attached` | A file is bound to a record | evidence id, record id |
| `claim.updated` | A decision, reply or realised amount is recorded on a claim | claim id, version, claim event |
| `handover.recorded` | A custody step is counted, signed or disputed | handover id, version, action |
| `ticket.recorded` | A station ticket is created, routed or acted on | ticket id, revision, action |
| `exception.raised` | A check, a missing set-up or an unmatched item needs a person | exception id, rule, level |
| `exception.reviewed` | An exception is assigned or closed | exception id, disposition |
| `configuration.proposed` | A settings change is saved for review | change id, version |
| `configuration.activated` | A person activates a settings change | change id, effective date |
| `pack.version.activated` | A rule pack version takes effect | pack id, version |
| `master.updated` | A party, item, resource or other master changes | master type, id, version |
| `access.changed` | A grant or role changes | grant id, version |
| `period.locked` | A period is locked | period id, lock level |
| `period.reopened` | A period is reopened | period id |
| `return.due_soon` | A filing or payment is near its due date | obligation id, due date |
| `dispatch.sent` | A payment, filing, statutory document or message leaves the platform | dispatch id, kind, attempt |
| `dispatch.outcome_recorded` | The outside system gives its own answer to a dispatch | dispatch id, kind, outcome, evidence id |
| `job.finished` | A background job ends | job id, state |

A posted document is never cancelled in place. Its cancellation posts a reversal and emits `document.reversed`. The record then shows the state Cancelled, as the [lifecycle](/core/documents/#lifecycle) states.

One commit can emit several events, because it can establish several facts. Posting a receipt with its allocations emits `document.posted` and `allocation.recorded`. Posting a delivery of stocked goods emits `document.posted` and `stock.moved`.

## General operations added for the sectors

The [ten deep dives](/sectors/#ranked-deep-dives) asked for actions that no page had. Each one below serves more than one kind of business and belongs to the core or a module. The sectors named are the deep dives that use it now.

| Operation | Why it is general | Used by |
|---|---|---|
| `note` | Credit and debit notes were raised by several sectors and had no operation | e-commerce, wholesale |
| `document.amend` | A correction after posting needs one way to propose a replacement or a difference | e-commerce, wholesale |
| `agreement` | Platform terms and recurring agreements are the same kind of dated record | restaurants |
| `evidence.link` | Bank, customs, tax and buyer evidence is matched to lines in the same way | exporters, importers |
| `task.review` | Overrides must be reviewed under rule F3 | e-commerce, wholesale |
| `feed.statement` | Bank statements and issuer files are staged alike | e-commerce, exporters, wholesale |
| `statutory_document` | Invoice registration and movement documents are prepared alike | transport |
| `document.reject` | A proposal needs a recorded refusal | construction, manufacturing |
| `acceptance` | Certificates, delivery proof, attendance and store reports all say what was accepted | government supply, textile, transport |
| `partner_statement` | Commission and royalty are both a rate on proven sales | restaurants, textile |
| `project.measurement` | Private and public works both bill the difference between measurements | construction, government supply |
| `pos.ticket` | Preparation tickets. The owner page defines the behaviour [decision OPUS-4] | restaurants |

## Names replaced on 28 December 2026

Earlier drafts of the deep dives and module pages used the names on the left. Do not build them.

| Old tool or operation | Now |
|---|---|
| `prepare_field_advance` | `custody` |
| `prepare_muster` | `attendance.record` |
| `prepare_retention_release`, `prepare_restricted_working` | `right` |
| `prepare_instrument`, `prepare_facility` | `security` |
| `prepare_outlay`, `prepare_dispute` | `advice` |
| `prepare_reminder`, `prepare_ticket` (e-commerce service request) | `follow_up` |
| `prepare_return_case`, `prepare_service_claim`, `prepare_price_claim`, `trade.claim` | `claim` |
| `prepare_claim_movement` | `claim.record` |
| `prepare_claim` (tax refund run) | `tax_return` |
| `reconcile_supplier_filings`, `reconcile_withholding` | `tax_statement.reconcile` |
| `prepare_movement` (transport) | `statutory_document` |
| `prepare_assessment`, `trade.capture` | `purchase_bill` |
| `import_evidence`, `submit_bank_statement` | `feed.statement` |
| `submit_wallet_statement` | `feed.settlement` |
| `match_statement_row` | `settlement.allocate` |
| `record_instrument` | `bank_line.match` |
| `attribute_application`, `prepare_case_match` | `evidence.link` |
| `prepare_adjustment` | `document.amend` |
| `record_review` | `task.review` |
| `prepare_contract` (platform terms) | `agreement` |
| `prepare_tool_placement` | `resource_assignment` |
| `prepare_pack`, `prepare_movement` (importers) | `stock.movement` |
| `prepare_bid` | `quotation` |
| `prepare_dispatch` | `delivery` |
| `prepare_delivery_proof`, `prepare_service_link`, `prepare_store_report` | `acceptance` |
| `prepare_shipment`, `prepare_consignment`, `prepare_trip`, `prepare_handoff` | `load` |
| `prepare_usage`, `prepare_hire` | `service_cost` |
| `allocate_cost` | `landed_cost` |
| `prepare_subcontract_match`, `prepare_receipt_match` | `bill_match` |
| `prepare_route` (selling run), `record_visit`, `close_route` | `route_session` |
| `prepare_route` (tariff) | `pricing_rule` |
| `prepare_royalty`, `prepare_commission` | `partner_statement` |
| `prepare_job_movement` | `jobwork.move` |
| `prepare_production_entry` | `production.issue`, `production.card.log`, `production.receive` |
| `prepare_ticket` (restaurants), `route_ticket` | `pos.ticket` |
| `log_copy` | `pos.ticket.action` |
| `prepare_ticket` (textile) | `pos.bill` |
| `prepare_shift` | `pos.shift.open`, `pos.shift.close` |
| `prepare_ticket_sync` | `pos.sync` |
| `prepare_recovery` | `payroll.run` |
| `prepare_project_contract`, `prepare_unit_event` | `project` |
| `prepare_progress_claim` | `project.bill.propose` |
| `get_project_cost`, `get_jobwork_statement`, `get_production_margin` | `report.run` |
| `accept_proposal` | `document.accept`, by a person, with no tool |
| `stock.document.cancel`, `trade.document.cancel`, `pos.bill.cancel`, `payroll.run.cancel` | `document.cancel` |
| `receipt` (goods), `return` (goods), `settlement` (employee exit) | `goods_receipt`, `goods_return`, `final_settlement` |

| Old event | Now |
|---|---|
| `settlement.allocated`, `allocation.recorded`, `items.settled`, `settlement.posted`, `settlement.applied`, `receipt.applied`, `statement.matched` | `allocation.recorded` |
| `settlement.undone` | `allocation.reversed` |
| `document.cancelled` for a posted document | `document.reversed` |
| `bill.drafted`, `purchase_bill.drafted`, `bill.proposed`, `invoice.drafted`, `working.prepared`, `return.prepared`, `payment.proposed` and every other name of the form type.drafted or type.proposed | `document.proposed` or `document.drafted`, with the document type in the payload |
| `delivery.recorded`, `order.recorded`, `goods.received`, `stock.counted`, `production.issued`, `shift.closed`, `bill.issued` and similar | `document.posted`, with the document type in the payload |
| `settlement.received`, `advice.received`, `sales.received`, `wallet.imported`, `counter.synced`, `bank_statement.received`, `evidence.received` | `feed.received`, with the stream in the payload |
| `claim.changed` | `claim.updated` |
| `handover.changed`, `custody.changed` | `handover.recorded` |
| `document.submitted` | `approval.requested` |

## Adding an operation

1. Look for an existing operation whose record is the same. Add a `kind` or an `action` to it if the case differs only in its inputs.
2. If only a filter or a layout differs, it is a report or a setting. Add no operation.
3. Otherwise add one operation to the core or to the module that owns the record, on its owner page and here in the same change.
4. Reuse an event from the list above. Add one only for a fact that no event states.

This page implements API-12 in [API design](/ai/api-design/#requirements), MCP-01 in [MCP server](/ai/mcp-server/#requirements) and MOD-CTR-R-024 in the [module contract](/modules/module-contract/#requirements).
