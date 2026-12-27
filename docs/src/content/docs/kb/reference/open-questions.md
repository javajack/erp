---
title: "Open questions in the rules"
description: "Every question a rule author left open, by package, with a link to the rule."
sidebar:
  order: 9
pagefind: true
---

Each rule can carry open questions: points its author could not settle from the code alone, or behaviour of the source that looks unintended. They are listed here so that a decision is taken on each before it is built. There are **688 questions in 62 packages**.

## Accounts controller and tax totals

| Rule | Subject | Open question |
|---|---|---|
| [E-CTL-ACC-066](/kb/rules/e-ctl-acc-1/#e-ctl-acc-066) | Context built for each item lookup | Which defaults does the external item lookup return for each context? |
| [E-CTL-ACC-118](/kb/rules/e-ctl-acc-1/#e-ctl-acc-118) | Tax amounts grouped by account | No use of this method was found, so whether any external app depends on it is unknown. |
| [E-CTL-ACC-165](/kb/rules/e-ctl-acc-2/#e-ctl-acc-165) | Asset book choice | No caller was found; a custom application could still call it. |
| [E-CTL-ACC-195](/kb/rules/e-ctl-acc-2/#e-ctl-acc-195) | Inclusive prerequisites | Whether the reference row is always converted to a number before this check for the previous-total case. |
| [E-CTL-ACC-204](/kb/rules/e-ctl-acc-2/#e-ctl-acc-204) | Mark overdue invoices | The SQL that the query library renders for the point of sale condition could not be checked, because the library is not in the source tree. |
| [E-CTL-ACC-212](/kb/rules/e-ctl-acc-2/#e-ctl-acc-212) | Supplier hold snapshot | No caller of this helper was found in the installed applications. |
| [E-CTL-ACC-223](/kb/rules/e-ctl-acc-2/#e-ctl-acc-223) | Other deletion barriers | Whether another check, such as the framework link check on deletion, stops removal of an ordered Supplier Quotation row was not established. |
| [E-CTL-ACC-256](/kb/rules/e-ctl-acc-3/#e-ctl-acc-256) | Revalidate edited totals | The thresholds applied by the approval, discount and rate validators belong to their own modules and were not traced here. |
| [E-CTL-ACC-257](/kb/rules/e-ctl-acc-3/#e-ctl-acc-257) | Save edited parent | The limits applied by the budget and credit checks belong to their own modules. |
| [E-CTL-ACC-299](/kb/rules/e-ctl-acc-3/#e-ctl-acc-299) | Rebuild detail buffers | How stored details of a non-recomputed row survive a later recalculation, when no temporary buffer exists, is not visible in these lines. |
| [E-CTL-ACC-328](/kb/rules/e-ctl-acc-3/#e-ctl-acc-328) | Additional discount basis | Whether the sign behaviour for returns is intended. |
| [E-CTL-ACC-351](/kb/rules/e-ctl-acc-3/#e-ctl-acc-351) | Persist item tax detail | Which subclasses override `on_update` without calling the base handler was not traced. |
| [E-CTL-ACC-361](/kb/rules/e-ctl-acc-3/#e-ctl-acc-361) | Cash or bank account lookup for a mode of payment | Whether any customisation adds a parent `mode_of_payment` field that would make the parent-level handler fire. |
| [E-CTL-ACC-468](/kb/rules/e-ctl-acc-4/#e-ctl-acc-468) | Which forms get the shared tax, advance and payment behaviours | Whether another loaded script supplies these filters on Quotation and POS Invoice forms. |
| [E-CTL-ACC-499](/kb/rules/e-ctl-acc-4/#e-ctl-acc-499) | No document status gate on item edit | Whether the framework itself rejects the child or parent writes for a cancelled or draft parent was not traced. |
| [E-CTL-ACC-505](/kb/rules/e-ctl-acc-4/#e-ctl-acc-505) | Zero-rate Actual details skip reconciliation | The value an empty Actual rate takes when the map is built depends on how the row was loaded or validated on an earlier pass. |

## Buying, selling, returns and status tracking controllers

| Rule | Subject | Open question |
|---|---|---|
| [E-CTL-TRADE-132](/kb/rules/e-ctl-trade-2/#e-ctl-trade-132) | Return from rejection location | The lines do not show whether a later step replaces the accepted-side serial numbers on a rejection-only return with the rejected ones. |
| [E-CTL-TRADE-172](/kb/rules/e-ctl-trade-2/#e-ctl-trade-172) | Remove one shipping charge | No caller of this method was found in the sources, so it is unclear what still invokes it. |
| [E-CTL-TRADE-188](/kb/rules/e-ctl-trade-2/#e-ctl-trade-188) | Delivered order quantity | No caller of this method was found in the sources. |
| [E-CTL-TRADE-189](/kb/rules/e-ctl-trade-2/#e-ctl-trade-189) | Submitted order details | No caller of this method was found in the sources. |
| [E-CTL-TRADE-221](/kb/rules/e-ctl-trade-2/#e-ctl-trade-221) | Duplicate pick allocation | The code saves the copied bundle even if every entry was removed as already delivered. What the bundle validation then does was not established. |
| [E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288) | Partner, campaign and list repricing | Whether a customisation adds a field named `campaign` cannot be told from the code. |
| [E-CTL-TRADE-306](/kb/rules/e-ctl-trade-3/#e-ctl-trade-306) | Schedule startup and blanket lookup | No assignment of a `docstatus` property on the form object was found in the framework form code, so the startup trigger of the payment terms template may never fire; this was not confirmed by running it. |
| [E-CTL-TRADE-374](/kb/rules/e-ctl-trade-4/#e-ctl-trade-374) | Base coupon change reset | No form was found on which this base handler is reached; a customisation could add one. |
| [E-CTL-TRADE-449](/kb/rules/e-ctl-trade-4/#e-ctl-trade-449) | Update selected units and weight | Whether a custom field supplies a row price list in deployed systems cannot be established from the code. |
| [E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467) | Resolve pegged currencies and provider rates | Whether the orientation of the direct-peg branches is intended cannot be told from the cited functions. |

## Stock and subcontracting controllers

| Rule | Subject | Open question |
|---|---|---|
| [E-CTL-STOCK-096](/kb/rules/e-ctl-stock-1/#e-ctl-stock-096) | Serialized main items | No caller of this method was found by searching the source tree. It may be unused or called dynamically. |
| [E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308) | Map the order header to the stock entry | The absence of a `to_warehouse` field on the two order types was established by searching their JSON definitions; custom fields could change that. |
| [E-CTL-STOCK-326](/kb/rules/e-ctl-stock-3/#e-ctl-stock-326) | Return detail identity | Whether returning delivered secondary items from a customer is meant to be blocked; the delivery and return totals do have a secondary item branch. |
| [E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363) | Create secondary rows | The order row requires a secondary item type, while the stock rows are selected by secondary item type or valuation type; whether a row can carry only a valuation type, which would make the insert fail, was not established. |
| [E-CTL-STOCK-384](/kb/rules/e-ctl-stock-4/#e-ctl-stock-384) | Stock reversal and balance refresh | How do the external valuation engines adjust queues during revaluation? |
| [E-CTL-STOCK-385](/kb/rules/e-ctl-stock-4/#e-ctl-stock-385) | Reverse stock voucher accounts | Which payment rows and closing checks are selected by downstream accounting services? |
| [E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387) | Incoming rate selection for materials | How do the independent serial, batch and queue valuation engines calculate their returned rates? |
| [E-CTL-STOCK-408](/kb/rules/e-ctl-stock-4/#e-ctl-stock-408) | Return pool balances | Whether batch returns against a POS Invoice rely on another path to obtain positive balances was not established. |
| [E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449) | When the order forms offer a return of components | Whether the Purchase Order button fails at run time was not executed; it is read from the method signature and the framework argument handling. |

## Budgets, subscriptions, dunning, statements and report templates

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-BUDGET-070](/kb/rules/e-acc-budget-1/#e-acc-budget-070) | Measure discrepancy | A report returns nothing when no period can be built, or a different shape when a report template filter is used; neither case is handled here (the filters set here include no template). |
| [E-ACC-BUDGET-103](/kb/rules/e-acc-budget-1/#e-acc-budget-103) | Limit budget pickers | Which site-specific dimension restrictions are installed by the shared form helper? |
| [E-ACC-BUDGET-183](/kb/rules/e-acc-budget-2/#e-acc-budget-183) | Refresh customer details | Which address and contact wins when multiple defaults exist on a site? |
| [E-ACC-BUDGET-184](/kb/rules/e-acc-budget-2/#e-acc-budget-184) | Cancel the notice | Which installed regional overrides add electronic invoice requirements? |
| [E-ACC-BUDGET-201](/kb/rules/e-acc-budget-2/#e-acc-budget-201) | Quote a list price | Which applicable rule wins when multiple external pricing rules compete? |
| [E-ACC-BUDGET-206](/kb/rules/e-acc-budget-2/#e-acc-budget-206) | Detect missing payments integration | Whether anything triggers this event. |
| [E-ACC-BUDGET-233](/kb/rules/e-acc-budget-2/#e-acc-budget-233) | Add invoice dimensions and taxes | Which additional taxes and defaults do the external invoice controllers supply on save? |
| [E-ACC-BUDGET-236](/kb/rules/e-acc-budget-2/#e-acc-budget-236) | Persist the generated invoice | Which ledger rows and validations does the downstream invoice pipeline produce for each item and tax configuration? |
| [E-ACC-BUDGET-258](/kb/rules/e-acc-budget-3/#e-acc-budget-258) | Construct statement inputs | How do all external account-selection overrides choose the customer account? |
| [E-ACC-BUDGET-265](/kb/rules/e-acc-budget-3/#e-acc-budget-265) | Calculate statement receivables | How do external report filters allocate exceptional advances and payment terms across voucher rows? |
| [E-ACC-BUDGET-316](/kb/rules/e-acc-budget-3/#e-acc-budget-316) | Letter text refresh changes the open notice only | Which permission check the framework applies when a method is called on a document. |
| [E-ACC-BUDGET-391](/kb/rules/e-acc-budget-4/#e-acc-budget-391) | Which stored filters a category rename can rewrite | That the parser rejects the JSON words true, false and null rests on the behaviour of the language literal parser, which was not run here. |
| [E-ACC-BUDGET-395](/kb/rules/e-acc-budget-4/#e-acc-budget-395) | A group budget is compared node by node | Is per-node comparison for group budgets intended? It was read from the code and not run. |
| [E-ACC-BUDGET-396](/kb/rules/e-acc-budget-4/#e-acc-budget-396) | Spend of one fiscal year is compared with a budget amount for the whole range | Is `budget_amount` meant as a total for the range or as a yearly figure? The distribution code treats it as a total. |
| [E-ACC-BUDGET-397](/kb/rules/e-acc-budget-4/#e-acc-budget-397) | Cancellation during processing can raise a further invoice | Derived from reading the code; the case of period-end billing with an end date and period-end cancellation was not run and no test covering it was found. |
| [E-ACC-BUDGET-398](/kb/rules/e-acc-budget-4/#e-acc-budget-398) | A restart after the end date builds a period that ends before it starts | Whether another validation blocks such a save was not run; the end date validation reads the start date of the subscription, not the new period. |

## Link queries, trends, item variants and other shared controllers

| Rule | Subject | Open question |
|---|---|---|
| [E-CTL-MISC-006](/kb/rules/e-ctl-misc-1/#e-ctl-misc-006) | Additional print settings hook names a missing function | The print settings hook appears to be left over; not verified at run time. |
| [E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011) | Lookup request: manufacturer path or attribute path | That the dialog sends an unticked check box as 0 was read from the client code and not run. |
| [E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042) | Quick-entry variant document | No client call of this method was found in the sources. |
| [E-CTL-MISC-085](/kb/rules/e-ctl-misc-1/#e-ctl-misc-085) | Blanket order picker party | How the framework treats an equality filter against an empty party (match blank values or match nothing) was not checked. |
| [E-CTL-MISC-090](/kb/rules/e-ctl-misc-1/#e-ctl-misc-090) | Dimension values allowed for an account | The effect of an entry whose value list is empty (an Allow filter with no values, or a restriction of nothing) depends on how the framework renders an empty in-list, which was not checked. |
| [E-CTL-MISC-092](/kb/rules/e-ctl-misc-1/#e-ctl-misc-092) | Warehouse picker | Whether a title returned in place of the name is mapped back to the record by the framework was not established. |
| [E-CTL-MISC-095](/kb/rules/e-ctl-misc-1/#e-ctl-misc-095) | Batch name picker | No caller of this picker was found in the application sources. |
| [E-CTL-MISC-120](/kb/rules/e-ctl-misc-1/#e-ctl-misc-120) | Date used to place a transaction in a period | Whether the Sales Invoice table has a `bill_date` column in this version was not checked. |
| [E-CTL-MISC-127](/kb/rules/e-ctl-misc-2/#e-ctl-misc-127) | Trend grouped detail rows | A basis key or breakdown value that is empty is compared by equality; whether such rows yield detail lines depends on how the query builder renders a comparison with null. |
| [E-CTL-MISC-129](/kb/rules/e-ctl-misc-2/#e-ctl-misc-129) | Trend record permission condition | The permission condition string is produced with percent signs doubled for hand-written SQL; its behaviour inside the query builder for conditions containing a percent sign was not checked. |
| [E-CTL-MISC-130](/kb/rules/e-ctl-misc-2/#e-ctl-misc-130) | Trend total row | Why the label is quoted depends on the report grid, which is outside this code. |
| [E-CTL-MISC-137](/kb/rules/e-ctl-misc-2/#e-ctl-misc-137) | Month names per period | No caller was found in the application sources searched. |
| [E-CTL-MISC-155](/kb/rules/e-ctl-misc-2/#e-ctl-misc-155) | Portal search by item name | Whether the portal list types define search fields was not checked type by type. |

## General ledger, payment ledger, party and deferred accounting

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-GL-174](/kb/rules/e-acc-gl-2/#e-acc-gl-174) | Advance population | How does the deployed query engine interpret a single-name list as document filters for the Party Type lookup? The membership filter and the single classification lookup share that input. |
| [E-ACC-GL-251](/kb/rules/e-acc-gl-3/#e-acc-gl-251) | Replace stock accounting | Which voucher-specific or installed regional extensions change the regenerated posting amounts at a given site? The comparison runs on the resulting entries. |
| [E-ACC-GL-255](/kb/rules/e-acc-gl-3/#e-acc-gl-255) | Report icon cleanup | Does a surviving icon get removed in practice when the delete call receives a mapping instead of the icon name? See the parser and mapping caveat in the chunk notes. |
| [E-ACC-GL-270](/kb/rules/e-acc-gl-3/#e-acc-gl-270) | Propagate payment residual | No Fees controller was found in the pinned sources. Which status and schedule behavior does the installed provider supply? |
| [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308) | Provider and exchange cache | The provider response and precision are external inputs. |
| [E-ACC-GL-314](/kb/rules/e-acc-gl-3/#e-acc-gl-314) | Delete linked accounting history | How does the query builder resolve the comparison attached to the combined opposing-voucher and delinking criterion? |

## Accounts, periods, cost centres, dimensions, closing and reposting

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-STRUCT-217](/kb/rules/e-acc-struct-2/#e-acc-struct-217) | Claim a follow-on date | What automatically recovers a row committed as Running before registration if the worker dies during that interval? |
| [E-ACC-STRUCT-410](/kb/rules/e-acc-struct-4/#e-acc-struct-410) | Refuse changes to set-once fields | The claim that the alternative routine is never called rests on a search of the framework and application sources at the pinned commit. |
| [E-ACC-STRUCT-450](/kb/rules/e-acc-struct-4/#e-acc-struct-450) | A lone zero destination row makes parallel closing fail | This follows from reading the code; no test exercising it in the parallel path was found. |
| [E-ACC-STRUCT-452](/kb/rules/e-acc-struct-4/#e-acc-struct-452) | Payment and journal reversals on repost come from the current document | The effect on an edited voucher is deduced from the code; no test asserting the reversal amounts was found. |

## Sales invoice and point of sale

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-SINV-066](/kb/rules/e-acc-sinv-1/#e-acc-sinv-066) | Find original consolidated lines | Which of several matching rows wins depends on database return order; the code does not fix it. |
| [E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176) | Start of sales invoice validation: consolidation flag and preparation order | The inherited validation and tax withholding services belong to other packages. |
| [E-ACC-SINV-192](/kb/rules/e-acc-sinv-2/#e-acc-sinv-192) | Stock submission order | How are inventory layers revalued by downstream reposting after a backdated movement? |
| [E-ACC-SINV-265](/kb/rules/e-acc-sinv-3/#e-acc-sinv-265) | Warehouse fallback | No server or client call of this method was found, and it is not exposed to the browser; an implementation may not need it. |
| [E-ACC-SINV-734](/kb/rules/e-acc-sinv-6/#e-acc-sinv-734) | Search eligible link items | Which candidate index and party-specific restrictions are available on the target installation? |
| [E-ACC-SINV-909](/kb/rules/e-acc-sinv-8/#e-acc-sinv-909) | Detach bundles from cancelled stock ledger rows | Whether the expression is accepted by other database engines, where a boolean cannot be combined with an integer column, is not established from this code. |
| [E-ACC-SINV-927](/kb/rules/e-acc-sinv-8/#e-acc-sinv-927) | Item cost center must belong to the invoice company | The check also runs for a row without a cost center; whether that lookup yields an empty company (and therefore a refusal) depends on the framework. |

## Purchase invoice, journal entry, revaluation and related

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-PINV-JE-008](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-008) | Company register | Can concurrent validation insert duplicate company holders? |
| [E-ACC-PINV-JE-009](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-009) | Repurchase requirements | What does the framework load for this empty recipient? |
| [E-ACC-PINV-JE-050](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-050) | Import interaction | Whether the framework ever marks this single-record form as new cannot be shown from the cited code. |
| [E-ACC-PINV-JE-060](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-060) | Balance snapshot | The account selection excludes the type Stock with a not-equal test. Whether accounts whose type is stored as null rather than empty text are also excluded depends on the database. |
| [E-ACC-PINV-JE-061](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-061) | Tolerance normalization | Does the request framework normalize an omitted allowance before the preview receives it? |
| [E-ACC-PINV-JE-194](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-194) | Invoice sequence | Which inherited price, stock and tax validations run inside the parent call? |
| [E-ACC-PINV-JE-343](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-343) | Purchase withholding gate | How are applicable categories, thresholds and adjustments calculated in the shared withholding engine? |
| [E-ACC-PINV-JE-351](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-351) | Receipt tax merge | A matching row that is percentage based may be recomputed by the later total calculation, discarding the added amount; this depends on the tax calculator. |
| [E-ACC-PINV-JE-358](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-358) | Source quantity | The standard Purchase Invoice Item definition appears to declare neither of the two transit link fields that select the capped branch, so whether the cap is ever reached for this document without site customisation was not established. |
| [E-ACC-PINV-JE-760](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-760) | Purchase Invoice inbound email and upload-first entry | What the framework does for upload-first entry and inbound email is outside this package. |
| [E-ACC-PINV-JE-761](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-761) | Journal Entry upload-first entry and bank transaction connection | How the framework renders upload-first entry is outside this package. |
| [E-ACC-PINV-JE-773](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-773) | Currency limits of the discounting ledger entries | That the outstanding of such an invoice is held in company currency is established by the schedule synchronisation routine; no test discounts a foreign-currency invoice. |
| [E-ACC-PINV-JE-773](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-773) | Currency limits of the discounting ledger entries | Whether a site adds a custom field named currency to Account cannot be established from the code. |
| [E-ACC-PINV-JE-774](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-774) | Manual withholding entries and entry status on journals | A journal that passes the gate but has no customer or supplier row has no party direction fields. Whether the calculation then fails or yields nothing was not established by running it. |
| [E-ACC-PINV-JE-786](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-786) | Cancelling a disposal journal leaves the asset marks | The asset keeps a link field to the journal, so the framework linked-document check may refuse a direct cancellation of a submitted asset journal; this is outside the code read here. |
| [E-ACC-PINV-JE-795](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-795) | Billing status of zero-value orders and receipts | The behaviour of the framework helper `safe_div` for a zero divisor was taken to be a zero result. |

## Payments, reconciliation, payment requests and terms

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-PAY-121](/kb/rules/e-acc-pay-2/#e-acc-pay-121) | Regional advances | Which regional extensions alter the advance query? |
| [E-ACC-PAY-172](/kb/rules/e-acc-pay-2/#e-acc-pay-172) | Subscription comparison | How does the subscription provider price quantities? |
| [E-ACC-PAY-176](/kb/rules/e-acc-pay-2/#e-acc-pay-176) | Phone collection | Which currencies and provider failures does each external controller accept? |
| [E-ACC-PAY-181](/kb/rules/e-acc-pay-2/#e-acc-pay-181) | Gateway URL | What does the provider do with a missing payer name? |
| [E-ACC-PAY-231](/kb/rules/e-acc-pay-2/#e-acc-pay-231) | Selected total | No button, field or other script in this repository was found to fire the `calculate_total_amount_by_selected_rows` form event, so the handler may only be reachable from customisations. |
| [E-ACC-PAY-257](/kb/rules/e-acc-pay-3/#e-acc-pay-257) | Settled voucher | Whether another installed application posts ledger rows under a Dunning name was not established. |
| [E-ACC-PAY-326](/kb/rules/e-acc-pay-3/#e-acc-pay-326) | Unused payment transaction conversion | No other caller was found in the installed apps. Custom code could call it. |
| [E-ACC-PAY-328](/kb/rules/e-acc-pay-3/#e-acc-pay-328) | Tax deduction suggestion | No caller was found in the installed apps. |
| [E-ACC-PAY-329](/kb/rules/e-acc-pay-3/#e-acc-pay-329) | Append difference | No caller was found in the installed apps. |
| [E-ACC-PAY-345](/kb/rules/e-acc-pay-3/#e-acc-pay-345) | Allocation balance keys | Confirm with data that the schedule outstanding is held in invoice currency. |
| [E-ACC-PAY-399](/kb/rules/e-acc-pay-4/#e-acc-pay-399) | Realized reference exchange | Whether the case-insensitive match holds on every supported database. |
| [E-ACC-PAY-470](/kb/rules/e-acc-pay-4/#e-acc-pay-470) | Ledger dispatch | Which additional budget policies and site-specific validators affect the generated ledger rows? |
| [E-ACC-PAY-483](/kb/rules/e-acc-pay-4/#e-acc-pay-483) | Request navigation | The dashboard declares internal links through a `references` table, which this part of the code does not show on Payment Request itself; whether the counts ever appear could not be established. |
| [E-ACC-PAY-487](/kb/rules/e-acc-pay-5/#e-acc-pay-487) | Dimension offsets | Verify at runtime that immutable cancellation leaves the offsetting entries unreversed. |
| [E-ACC-PAY-513](/kb/rules/e-acc-pay-5/#e-acc-pay-513) | Subscription price list contribution | Which external pricing rules win for a particular catalog? The product formatter also reads the original price outside its conditional assignment when no pricing result is returned. |
| [E-ACC-PAY-552](/kb/rules/e-acc-pay-5/#e-acc-pay-552) | Payment Entry rows fail the party check | A custom field added by a site or another application with the party type name would change the outcome. |
| [E-ACC-PAY-553](/kb/rules/e-acc-pay-5/#e-acc-pay-553) | Withholding overwrites paid amount after tax | No test was found that asserts the after-tax totals of a payment with withholding. |
| [E-ACC-PAY-557](/kb/rules/e-acc-pay-5/#e-acc-pay-557) | Draft when no bank or cash account is found | Saving such a draft depends on mandatory-field checks outside this function; no test exercises the case. |
| [E-ACC-PAY-560](/kb/rules/e-acc-pay-5/#e-acc-pay-560) | India: add pending GST to payment amounts offered for reconciliation | The override looks up the company by passing the list of party ledgers to a single-value lookup on Account; how the framework resolves that list was not established from the code. |
| [E-ACC-PAY-561](/kb/rules/e-acc-pay-5/#e-acc-pay-561) | India: reduce allocations of GST-bearing advances to the taxable share | A rewritten `unreconciled_amount` is later compared with the reference row amount for payments linked to an order (E-ACC-PAY-455); whether such rows then fail that check was not established. |

## Banking, statement import and bank reconciliation

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-BANK-098](/kb/rules/e-acc-bank-1/#e-acc-bank-098) | Default account scope | It was not established whether unset party fields can be stored as empty text, which the null filter would not match. |
| [E-ACC-BANK-167](/kb/rules/e-acc-bank-2/#e-acc-bank-167) | Disambiguate names | How closely can a new scorer reproduce preprocessing and tie ordering of the external RapidFuzz dependency? |
| [E-ACC-BANK-182](/kb/rules/e-acc-bank-2/#e-acc-bank-182) | Rule account company | The exact refusal for an empty account depends on the framework lookup of a missing name and was not run. |
| [E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194) | Estimated cleared balance | Which additional adjustment hooks will be installed? |
| [E-ACC-BANK-239](/kb/rules/e-acc-bank-2/#e-acc-bank-239) | Payment candidates | How does the query builder handle absent endpoints in a between predicate? |
| [E-ACC-BANK-240](/kb/rules/e-acc-bank-2/#e-acc-bank-240) | Journal candidates | As for payment candidates, it is not established how the date range condition behaves when an endpoint is absent. |
| [E-ACC-BANK-263](/kb/rules/e-acc-bank-3/#e-acc-bank-263) | Authorize and parse MT940 | How does the external parser decode nonstandard transaction tags or encodings? |
| [E-ACC-BANK-268](/kb/rules/e-acc-bank-3/#e-acc-bank-268) | Rewrite original attachment | Whether the importer can read back a rewritten `.xls` file depends on the external spreadsheet reader. |
| [E-ACC-BANK-273](/kb/rules/e-acc-bank-3/#e-acc-bank-273) | Import transaction boundaries | Which additional providers or custom update policies are installed at the target site? |
| [E-ACC-BANK-292](/kb/rules/e-acc-bank-3/#e-acc-bank-292) | Read tabular bytes | The row detector accepts only text or datetime date cells. The XLS reader is external; if it returns date cells as serial numbers, no row of such a file would be accepted. |
| [E-ACC-BANK-385](/kb/rules/e-acc-bank-4/#e-acc-bank-385) | Voucher handoff to shared ledger | Which regional, advance and payment ledger extensions apply to the submitted vouchers beyond the bank-side instructions? |
| [E-ACC-BANK-389](/kb/rules/e-acc-bank-4/#e-acc-bank-389) | Stale grid template mapping on Bank Clearance | Is the grid template still used by any installed extension? |
| [E-ACC-BANK-408](/kb/rules/e-acc-bank-4/#e-acc-bank-408) | Statement log reads any file by URL | Whether the framework restricts which URL may be saved in an attach field before `before_insert` runs was not established. |
| [E-ACC-BANK-423](/kb/rules/e-acc-bank-4/#e-acc-bank-423) | Direct upload dates and failed rows | That the inserted draft is committed at the end of the request follows from framework transaction handling and was not run. |
| [E-ACC-BANK-429](/kb/rules/e-acc-bank-4/#e-acc-bank-429) | Example address saved after a passing test | The presence of the access key in the stored address follows from HTTP library behaviour and was not run. |
| [E-ACC-BANK-430](/kb/rules/e-acc-bank-4/#e-acc-bank-430) | Who can ask for a provider endpoint and how the arguments are read | The exact conversion of text values by the argument checking library was not run. |

## Pricing rules, promotions, tax rules, tax templates and tax withholding

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-PRICE-TAX-180](/kb/rules/e-acc-price-tax-2/#e-acc-price-tax-180) | Sales template missing rate | No code that invokes this method on a template was found; whether the framework calls it elsewhere was not established. |
| [E-ACC-PRICE-TAX-300](/kb/rules/e-acc-price-tax-3/#e-acc-price-tax-300) | Unit suggestions for a pricing scope | Whether the framework escapes wildcard characters before this function receives the text was not established. |
| [E-ACC-PRICE-TAX-304](/kb/rules/e-acc-price-tax-3/#e-acc-price-tax-304) | Expression eligibility | Which additional constructs does the installed restricted compiler reject beyond the explicit checks in E-ACC-PRICE-TAX-498? |
| [E-ACC-PRICE-TAX-315](/kb/rules/e-acc-price-tax-3/#e-acc-price-tax-315) | Final price conflict | The self-tie follows from the query and this check; it was not executed or found in a test. |
| [E-ACC-PRICE-TAX-413](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-413) | Clear stale withholding | Whether a later step of the same save recalculates totals after an ineligible voucher had its withholding rows zeroed was not established. |
| [E-ACC-PRICE-TAX-426](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-426) | Journal party discovery | If no Customer or Supplier row qualifies after E-ACC-PRICE-TAX-499, which error reaches the user first when the calculation lacks party and direction data? |
| [E-ACC-PRICE-TAX-522](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-522) | Split withholding rows are not marked submitted | No database hook or later save that sets `docstatus` on these rows was found in the cited code; confirm against a running system. |
| [E-ACC-PRICE-TAX-523](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-523) | Status after cancellation is not written back | A save of the child rows later in the same request by a caller outside this module was not searched exhaustively. |
| [E-ACC-PRICE-TAX-524](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-524) | Payment amounts after tax are not refreshed by withholding | Whether a browser or later server step refreshes these fields before they are used was not established. |

## Financial statements, ledgers and receivable or payable reports (part 1)

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-RPT-CORE-1-298](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-298) | Item gross margin of an invoice | No caller of this function was found. |

## Financial statements, ledgers and receivable or payable reports (part 2)

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015) | Financial Ratios: heading rows | The effect of the lasting column type change on numeric rows formatted afterwards was not run. |
| [E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061) | Deferred report: defaults when no filters are given and recognition method | The default branch passes the result of the fiscal year lookup as the record name; whether it works was not run. |
| [E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073) | Deferred report: period totals of a line | The marker of database rows comes from a bare column object named posted in the select list; that it yields the constant text is inferred from the tests expecting actual figures, not from running the query. |
| [E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088) | Financial Ratios: passed period dates and the closing balance shortcut | This follows from reading the code; it was not run, and no test for it was found. |
| [E-ACC-RPT-CORE-2-099](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-099) | Financial Ratios: balance read for an account type | With no account of the type the account list is empty; the resulting query was not run. |

## Registers, margin, tax and other accounting reports

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-RPT-OTHER-109](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-109) | Netting a return into its original line | Whether returns are meant to net only once across sales person or payment term copies of a line is not stated in the code. |
| [E-ACC-RPT-OTHER-215](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-215) | Outstanding in company currency | Without a company filter the company currency lookup may return nothing, so every outstanding would be multiplied by the conversion rate; the lookup behaviour was not checked. |

## Remaining accounting documents and helpers

| Rule | Subject | Open question |
|---|---|---|
| [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056) | Calculate direct and cross-base peg rates | Is the reversed orientation of the single-peg cases intended? The code gives no explanation. |
| [E-ACC-REST-067](/kb/rules/e-acc-rest-1/#e-acc-rest-067) | Resolve refreshed subscription dates | Is the fixed start after a trial intended for later billing cycles? No test in the cited files follows a trial subscription into a second paid cycle. |
| [E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070) | Prepare the invoice for an eligible cycle | Which additional invoice defaults and postings will apply under the separate sales and purchase controllers and any installed extensions? |
| [E-ACC-REST-072](/kb/rules/e-acc-rest-1/#e-acc-rest-072) | Price monthly and price-list plans | Which pricing rule wins when multiple configured selling rules match the same item? The external pricing engine owns that selection. |
| [E-ACC-REST-076](/kb/rules/e-acc-rest-1/#e-acc-rest-076) | Filter invoice types and eligible accounts | Does a site customization supply the document type field targeted by the otherwise unused query? |

## Stock ledger, valuation, bins, reposting and stock closing

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-LEDGER-001](/kb/rules/e-stk-ledger-1/#e-stk-ledger-001) | Declare stock roles and item groups | No code that reads the stock module `install_docs` list was found in erpnext or frappe (the framework installer uses a list of its own), so whether this declaration is still applied at installation is not established. |
| [E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028) | Insert manual count corrections | The record is only inserted, never submitted, and validation is bypassed; `posting_datetime` is normally set by validation, so whether it is filled for this record depends on framework behaviour not visible here. |
| [E-STK-LEDGER-030](/kb/rules/e-stk-ledger-1/#e-stk-ledger-030) | Widen short execution windows | What instant does the date parser supply for an empty start or end time when a server caller skips the form requirement? |
| [E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031) | Convert queued work to item scope | If one replacement request is refused during submission, does the request transaction undo the replacements already submitted? |
| [E-STK-LEDGER-034](/kb/rules/e-stk-ledger-1/#e-stk-ledger-034) | Sequence ledger validation | Does the document framework always supply a posting time before validation, so that the failing combination cannot occur in practice? |
| [E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126) | Route accounting replay | Which account roles and amounts does the external voucher posting routine regenerate? |
| [E-STK-LEDGER-138](/kb/rules/e-stk-ledger-2/#e-stk-ledger-138) | Sum live bin values | A custom app could call this function. |
| [E-STK-LEDGER-155](/kb/rules/e-stk-ledger-2/#e-stk-ledger-155) | Average serial purchase prices | A custom app could call this function. |
| [E-STK-LEDGER-155](/kb/rules/e-stk-ledger-2/#e-stk-ledger-155) | Average serial purchase prices | An empty parsed serial list would build an empty membership list in the query; how the database treats that was not tested. |
| [E-STK-LEDGER-220](/kb/rules/e-stk-ledger-2/#e-stk-ledger-220) | Compare complete count contents | The mixed batch and unbatched case was traced from the code and not run; no test reviewed covers it. |
| [E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226) | Post each reset leg separately | What bundle creation does with a batch key passed as a serial number was not traced. |
| [E-STK-LEDGER-231](/kb/rules/e-stk-ledger-2/#e-stk-ledger-231) | Offset inventory value changes | How does the downstream accounting builder convert differing account currencies and merge legs? |
| [E-STK-LEDGER-250](/kb/rules/e-stk-ledger-3/#e-stk-ledger-250) | Submit the ledger record | No code in the application was found that supplies `creation_time`. |
| [E-STK-LEDGER-303](/kb/rules/e-stk-ledger-3/#e-stk-ledger-303) | Compute a batch exit average | A search of the application sources found no caller; a custom app could still call it on the class instance. |
| [E-STK-LEDGER-312](/kb/rules/e-stk-ledger-3/#e-stk-ledger-312) | Price nonreturn details | Whether the supplied-item component branch is ever reached with these filters could not be established from the code. |
| [E-STK-LEDGER-319](/kb/rules/e-stk-ledger-3/#e-stk-ledger-319) | Value serials across companies | A search of the application sources found no caller of the replay engine method; a custom app could still call it. |
| [E-STK-LEDGER-326](/kb/rules/e-stk-ledger-3/#e-stk-ledger-326) | Unused single predecessor and successor reads | A custom app could call these methods. |
| [E-STK-LEDGER-357](/kb/rules/e-stk-ledger-3/#e-stk-ledger-357) | Protect reserved serials | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-358](/kb/rules/e-stk-ledger-3/#e-stk-ledger-358) | Protect reserved batches | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-404](/kb/rules/e-stk-ledger-4/#e-stk-ledger-404) | Serialize closing age state | How does the external ageing report transfer individual dates between warehouse slots? |
| [E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407) | Price missing legacy serials | A positive quantity on this path asks for the total of a bundle that is not supplied; the value returned by the framework for a missing name was not established. |
| [E-STK-LEDGER-408](/kb/rules/e-stk-ledger-4/#e-stk-ledger-408) | Partition bundle batches | A positive quantity on the direct batch path without a bundle still asks for the total of a bundle that is not supplied; the value returned by the framework for a missing name was not established. |
| [E-STK-LEDGER-429](/kb/rules/e-stk-ledger-4/#e-stk-ledger-429) | Choose automatic tracking inputs | Which identities will automatic bundle creation choose when stock is available in several serial or batch lots and the voucher supplies no identities? |
| [E-STK-LEDGER-462](/kb/rules/e-stk-ledger-4/#e-stk-ledger-462) | Aggregate outstanding batch reservations | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-463](/kb/rules/e-stk-ledger-4/#e-stk-ledger-463) | Deduct point-of-sale and reservation quantities in automatic availability | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-464](/kb/rules/e-stk-ledger-4/#e-stk-ledger-464) | Cap usable batches at the later balance | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-466](/kb/rules/e-stk-ledger-4/#e-stk-ledger-466) | Combine bundled and direct stock for batch reservation checks | No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them. |
| [E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471) | Convert Stock Entry additional costs before allocating them | Which exchange provider supplies a missing foreign expense rate for a particular posting date? |
| [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489) | Locate original bundle rows for tracked returns | POS Invoice is recognised as a linked return but has no entry in the original-row field map, so what the lookup with no field name returns depends on framework behaviour. |
| [E-STK-LEDGER-510](/kb/rules/e-stk-ledger-5/#e-stk-ledger-510) | Unused direct bin write from one ledger entry | A custom app could call this method. |
| [E-STK-LEDGER-513](/kb/rules/e-stk-ledger-5/#e-stk-ledger-513) | Unused map of bin stock values | A custom app could call this function. |

## Serial numbers, batches and serial-batch bundles

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-SERIAL-069](/kb/rules/e-stk-serial-1/#e-stk-serial-069) | Attach automatic bundle to ledger and voucher | What the framework write does when no unlinked Packed Item row matches, so that the target name is empty, is not established from these lines. |
| [E-STK-SERIAL-103](/kb/rules/e-stk-serial-1/#e-stk-serial-103) | Copy a serial and batch bundle for reuse | Whether another application passes `returned_serial_nos`. |
| [E-STK-SERIAL-126](/kb/rules/e-stk-serial-2/#e-stk-serial-126) | Check draft outward serial location | Whether the inequality filter of the framework also returns masters with an empty warehouse was not established from the query builder. |
| [E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143) | Locate the original return detail | The result of filtering original bundles on an empty detail reference depends on the database framework and was not established. |
| [E-STK-SERIAL-150](/kb/rules/e-stk-serial-2/#e-stk-serial-150) | Apply a common valuation rate | No caller of this bundle method was found in the searched sources; the voucher documents have methods with the same name that are unrelated. |
| [E-STK-SERIAL-160](/kb/rules/e-stk-serial-2/#e-stk-serial-160) | Synchronize voucher references | Whether a midnight `posting_time` arrives here as a falsy value depends on how the framework loads the parent and was not established. |
| [E-STK-SERIAL-179](/kb/rules/e-stk-serial-2/#e-stk-serial-179) | Determine outgoing rate eligibility | No caller of this method was found in the searched sources. |
| [E-STK-SERIAL-193](/kb/rules/e-stk-serial-2/#e-stk-serial-193) | Remove voucher row links | For a Job Card bundle the table resolver returns nothing and the effect on this query was not established. |
| [E-STK-SERIAL-211](/kb/rules/e-stk-serial-2/#e-stk-serial-211) | Delete bundle children directly | No caller of this method was found in the searched sources. |
| [E-STK-SERIAL-231](/kb/rules/e-stk-serial-2/#e-stk-serial-231) | Join incoming allocation history | No caller of this function was found in the searched sources. |
| [E-STK-SERIAL-255](/kb/rules/e-stk-serial-3/#e-stk-serial-255) | Merge stock sources and holds | Whether a ledger row can carry both a direct batch and a bundle for the same quantity, which would count it twice here, is not established from these lines. |
| [E-STK-SERIAL-272](/kb/rules/e-stk-serial-3/#e-stk-serial-272) | Recalculate expiry in the browser | Which date the framework date helper `add_days` assumes for a missing value depends on the bundled date library, whose code was not read. |
| [E-STK-SERIAL-289](/kb/rules/e-stk-serial-3/#e-stk-serial-289) | Create from manual serial text | Whether serial text made only of blank space or commas reaches the handler as a filled value depends on the form framework. |
| [E-STK-SERIAL-320](/kb/rules/e-stk-serial-3/#e-stk-serial-320) | Expand tracking name components | What site-specific naming variable parsers are installed beyond the pinned application? |
| [E-STK-SERIAL-324](/kb/rules/e-stk-serial-3/#e-stk-serial-324) | Resolve an unmapped point of sale return field | Is the difference between the POS valuation lookup and the selector intentional? The pinned code resolves the two references differently. |
| [E-STK-SERIAL-325](/kb/rules/e-stk-serial-3/#e-stk-serial-325) | Default a company for an individually created serial | Which company is selected for a particular site and session? The effective permission and default records are runtime data. |
| [E-STK-SERIAL-341](/kb/rules/e-stk-serial-3/#e-stk-serial-341) | Series without a number placeholder repeats one serial name | No test was found that generates serial numbers from a series without a placeholder; the repetition is read from the code. |

## Stock entry

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-ENTRY-074](/kb/rules/e-stk-entry-1/#e-stk-entry-074) | Duplicate production ceiling | Does the deployed database driver really merge the adjacent placeholders, disabling the check once two other entries exist? |
| [E-STK-ENTRY-079](/kb/rules/e-stk-entry-1/#e-stk-entry-079) | Posting time shortage | Whether a user interface can invoke the refresh on a submitted entry was not established. |
| [E-STK-ENTRY-096](/kb/rules/e-stk-entry-1/#e-stk-entry-096) | Select outgoing valuation method | How do the external serial and batch valuation engines resolve incomplete history? |
| [E-STK-ENTRY-140](/kb/rules/e-stk-entry-2/#e-stk-entry-140) | Ledger persistence and inverse quantities | How does the separate stock ledger engine reconcile future negative balances across all dimensions and reservation states during a full historical replay? |
| [E-STK-ENTRY-173](/kb/rules/e-stk-entry-2/#e-stk-entry-173) | Original production row query | When several production details of one item disagree on units or warehouses, which representative nonaggregated values will the target database return for the order-wide grouping? |
| [E-STK-ENTRY-192](/kb/rules/e-stk-entry-2/#e-stk-entry-192) | Bill material warehouses | Which value does the framework return for the order alternative permission when the entry names no work order? |
| [E-STK-ENTRY-452](/kb/rules/e-stk-entry-4/#e-stk-entry-452) | Nested secondary output collection | Are the secondary rows of the root bill meant to be left out on this route? |
| [E-STK-ENTRY-457](/kb/rules/e-stk-entry-4/#e-stk-entry-457) | Purchase-order dispatch consumption lookup | Whether the older purchase-order flow is meant to be protected against cancelling consumed dispatches elsewhere is not visible in these lines. |

## Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-RCPT-DLV-022](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-022) | Shipment · duplicate delivery note check and declared value accumulation | The row `grand_total` is read-only with no fetch expression, so which action sets it in the browser and fires this handler is not shown here. |
| [E-STK-RCPT-DLV-140](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-140) | Landed Cost Voucher · total charges and recalculation triggers | The voucher handler for `amount` and the row handler that refreshes `base_amount` react to the same change; their order is decided by the framework, so the total may be computed before the new base amount is written. |
| [E-STK-RCPT-DLV-174](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-174) | Component pricing | Which price-list record wins competing external pricing rules? |
| [E-STK-RCPT-DLV-177](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-177) | Expand bundle request | Which additional fields are populated by the shared item detail service? |
| [E-STK-RCPT-DLV-188](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-188) | Delivery checks | Which additional constraints do inherited selling, reservation and capacity handlers impose? |
| [E-STK-RCPT-DLV-198](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-198) | Delivery posting order | How do shared stock and selling controllers allocate valuation differences and negative stock? |
| [E-STK-RCPT-DLV-287](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-287) | Previously received | Whether an application outside the repository calls these two methods. |
| [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289) | Receipt posting sequence | How do inherited stock routines apportion serial and batch movements on backdating? |
| [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310) | Rejected inward posting | Whether a row with accepted quantity, no accepted value and a valued rejection can occur and leave the voucher unbalanced. |
| [E-STK-RCPT-DLV-311](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-311) | Landed presence | Whether an application outside the repository calls this method. |
| [E-STK-RCPT-DLV-325](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-325) | Recalculate eligible stock | If rows without a rejected warehouse store a database null, a NOT IN list containing null would match no rows in standard SQL; whether empty values are stored as null or empty text, and how the query builder renders them, was not established. |
| [E-STK-RCPT-DLV-387](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-387) | Purchase Receipt · rate lock for rows linked to a purchase order | Whether the framework applies this grid property per row or per column beyond what this call shows is not established from these sources. |
| [E-STK-RCPT-DLV-489](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-489) | Delivery Note · collapsible_depends_on for currency_and_price_list | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-490](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-490) | Delivery Note · collapsible_depends_on for packing_list | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-491](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-491) | Delivery Note · collapsible_depends_on for transporter_info | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-492](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-492) | Delivery Note · collapsible_depends_on for sales_team_section_break | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-493](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-493) | Delivery Note · collapsible_depends_on for section_break1 | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-537](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-537) | Delivery Note Item · collapsible_depends_on for discount_and_margin | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-751](/kb/rules/e-stk-rcpt-dlv-7/#e-stk-rcpt-dlv-751) | Purchase Receipt · collapsible_depends_on for currency_and_price_list | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-752](/kb/rules/e-stk-rcpt-dlv-7/#e-stk-rcpt-dlv-752) | Purchase Receipt · collapsible_depends_on for raw_material_details | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-753](/kb/rules/e-stk-rcpt-dlv-7/#e-stk-rcpt-dlv-753) | Purchase Receipt · collapsible_depends_on for transporter_info | How the framework applies a true or false collapsible-section expression is not part of these sources. |
| [E-STK-RCPT-DLV-803](/kb/rules/e-stk-rcpt-dlv-8/#e-stk-rcpt-dlv-803) | Purchase Receipt Item · collapsible_depends_on for discount_and_margin_section | How the framework applies a true or false collapsible-section expression is not part of these sources. |

## Items, item details lookup, prices, warehouses and stock settings

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037) | Seed a selling price | That the insert applies permission checks follows from no ignore flag being set; the framework behaviour was not re-read. |
| [E-STK-ITEM-050](/kb/rules/e-stk-item-1/#e-stk-item-050) | Nonstock tracking | That a new record counts every field as changed comes from the framework method `has_value_changed`, which was not re-read. |
| [E-STK-ITEM-056](/kb/rules/e-stk-item-1/#e-stk-item-056) | Barcode check-digit verification and type mapping | Whether the external checksum library recognises the plain name EAN was not established. |
| [E-STK-ITEM-092](/kb/rules/e-stk-item-1/#e-stk-item-092) | Helper that creates an Item Price | No production caller of this module function was found. |
| [E-STK-ITEM-185](/kb/rules/e-stk-item-2/#e-stk-item-185) | Forms can read the three stock-quantity editing switches | The stock entry form script also calls this method; its use of the result was not examined here. |
| [E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276) | Select the blanket order for an item | How the query builder compares the customer column when no customer is resolved depends on framework behaviour outside this repository. |
| [E-STK-ITEM-503](/kb/rules/e-stk-item-5/#e-stk-item-503) | Candidate pricing rules are filtered and applied in a fixed order | The candidate search and the free item calculation are outside these lines. |
| [E-STK-ITEM-521](/kb/rules/e-stk-item-5/#e-stk-item-521) | Price list application: row overrides, document mode and dropped rows | Whether any custom code reaches the server-side caller with a price list field on the row cannot be established here. |

## Pick lists, reservation, reconciliation, material requests and putaway

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-PLAN-054](/kb/rules/e-stk-plan-1/#e-stk-plan-054) | Buying document finalization | Which prices and tax rows are supplied by each external target controller? |
| [E-STK-PLAN-058](/kb/rules/e-stk-plan-1/#e-stk-plan-058) | Purchase mapping eligibility | Whether the ignored purpose list is intended. |
| [E-STK-PLAN-064](/kb/rules/e-stk-plan-1/#e-stk-plan-064) | Supplier-specific mapping | No form script call to this method was found, so it appears to be reachable only through the API. |
| [E-STK-PLAN-069](/kb/rules/e-stk-plan-1/#e-stk-plan-069) | Stock movement mapping | Whether the ignored purpose list is intended. |
| [E-STK-PLAN-072](/kb/rules/e-stk-plan-1/#e-stk-plan-072) | Save production drafts | Confirm that the request-level rollback discards the already saved work orders and their success message. |
| [E-STK-PLAN-098](/kb/rules/e-stk-plan-1/#e-stk-plan-098) | Reserve picked stock | Whether a draft list can reserve through a direct call depends on validation inside Stock Reservation Entry, which was not examined here. |
| [E-STK-PLAN-103](/kb/rules/e-stk-plan-1/#e-stk-plan-103) | Merge location results | The ineffective restore is read from the code and was not run. |
| [E-STK-PLAN-131](/kb/rules/e-stk-plan-2/#e-stk-plan-131) | Find existing drafts | `against_pick_list` is a field of the item rows, not of the parent document; whether the framework resolves this filter through the child table, and how many names it returns without a page length, is framework behaviour not visible here. The browser ignores a failing lookup. |
| [E-STK-PLAN-145](/kb/rules/e-stk-plan-2/#e-stk-plan-145) | Finish outbound target | Which prices or defaults the framework-level missing value routine of each target type changes is not covered here. |
| [E-STK-PLAN-154](/kb/rules/e-stk-plan-2/#e-stk-plan-154) | Report-only reset | Which historical valuation exceptions in the external replay engine affect the input holdings for E-STK-PLAN-397 through E-STK-PLAN-400? |
| [E-STK-PLAN-168](/kb/rules/e-stk-plan-2/#e-stk-plan-168) | Persist snapshot | A save-mode row without a new bundle still reads a creation time for an empty name. What time does the framework return then? No caller passing `save` was found in the shipped source. |
| [E-STK-PLAN-200](/kb/rules/e-stk-plan-2/#e-stk-plan-200) | Ledger balance just before the voucher entry of a row | The query for the voucher's own entry states no ordering, so which entry is chosen for a row with two entries (tracked items) depends on the framework default. |
| [E-STK-PLAN-210](/kb/rules/e-stk-plan-2/#e-stk-plan-210) | Balance lookup: quantity and serial numbers | The batch quantity call passes no item code; the reservation deduction it would otherwise apply filters on that missing code and so is read as deducting nothing. |
| [E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250) | Serial numbers free to reserve | When no reservation is named, the exclusion list passed to the underlying fetch holds a missing value; how the query builder renders that was not established. |
| [E-STK-PLAN-287](/kb/rules/e-stk-plan-3/#e-stk-plan-287) | Supplement batches | Expiry without a posting date is taken to be judged as of today, following the description of `get_expiry_from`; the date helper it calls is framework code. |
| [E-STK-PLAN-324](/kb/rules/e-stk-plan-3/#e-stk-plan-324) | Submit selected reservations | Do any custom clients rely on the Sales Order dialogue branch? The in-tree calls identified in E-STK-PLAN-405 and E-STK-PLAN-406 use manufacturing documents. |
| [E-STK-PLAN-382](/kb/rules/e-stk-plan-4/#e-stk-plan-382) | Purchase budget routing | Which fiscal and cumulative limits apply in the external budget controller? |
| [E-STK-PLAN-432](/kb/rules/e-stk-plan-4/#e-stk-plan-432) | Request date must fall in a fiscal year | The exact lookup and message are in the fiscal year utility, which was not read. |
| [E-STK-PLAN-436](/kb/rules/e-stk-plan-4/#e-stk-plan-436) | Company restrictions and running deletions | A Service Level Agreement hook also runs on save; its effect on requests was not examined. |
| [E-STK-PLAN-441](/kb/rules/e-stk-plan-4/#e-stk-plan-441) | Selecting the same request twice repeats rows | Whether any client code removes the repeated rows was not checked. |
| [E-STK-PLAN-442](/kb/rules/e-stk-plan-4/#e-stk-plan-442) | Work order creation picks the item default BOM | The crash for disabled items is inferred from the code and was not run. |
| [E-STK-PLAN-445](/kb/rules/e-stk-plan-4/#e-stk-plan-445) | Batch quantity offered to a pick | Today as the expiry reference relies on the framework date parser returning today for a missing value. |
| [E-STK-PLAN-446](/kb/rules/e-stk-plan-4/#e-stk-plan-446) | No header compatibility check when pulling into a Delivery Note | Whether later Delivery Note validation rejects a mix of customers is outside this code path. |
| [E-STK-PLAN-451](/kb/rules/e-stk-plan-4/#e-stk-plan-451) | Rate of an issued batch during the balance lookup | The refusal itself lives in the general valuation-rate function, which was not opened for this rule. |
| [E-STK-PLAN-461](/kb/rules/e-stk-plan-4/#e-stk-plan-461) | Caller row lists narrow a transfer; receipt-triggered transfer matches nothing | Whether the receipt path is meant to move reservations to submitted work orders cannot be told from the code; as written its filters compare row names of different document types. |

## Stock reports (part 1)

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-RPT-1-008](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-008) | Batch-Wise Balance History filters | What the framework's batch search returns when the item condition has no value. |
| [E-STK-RPT-1-011](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-011) | COGS By Item Group filters | Whether the framework enforces the `mandatory` property in the filter form; the other reports of this package use a different property. |
| [E-STK-RPT-1-041](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-041) | Reports that add a total row | Which column types the framework includes in the total row. |
| [E-STK-RPT-1-042](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-042) | Negative Batch Report runs as a prepared report | Whether a site can switch this flag off on the report record. |
| [E-STK-RPT-1-046](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-046) | Batch balance from serial and batch bundles is added to the direct balance | Whether a ledger row can carry both a batch number and a bundle for the same quantity, which would count it twice. |
| [E-STK-RPT-1-068](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-068) | Batch movements recorded directly on ledger entries | Whether the apparent double count of the closing date for direct-batch rows is intended. |
| [E-STK-RPT-1-078](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-078) | Vouchers considered for COGS come from the general ledger | How row matching against an empty account behaves when the company has no default expense account. |
| [E-STK-RPT-1-084](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-084) | COGS roll-up to parent item groups | The root total is correct, but intermediate totals on uneven trees look wrong; a re-implementation should confirm whether to reproduce this or to sum true subtrees. |
| [E-STK-RPT-1-181](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-181) | Order of variant rows within a template | That an unordered permission-aware list uses the document type sort settings is framework behaviour not cited here. |
| [E-STK-RPT-1-241](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-241) | Finding the sources of a component | When tracing serial numbers, a batch component is looked up in the Serial No master and therefore falls back to its bundle history. |

## Stock reports (part 2)

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-RPT-2-021](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-021) | Invariant check filters | The form property used is `mandatory`, not the usual required flag, so whether the form enforces it is decided by the framework. |
| [E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038) | Total Stock Summary filters | The company filter is both required and hidden when grouping by Company; how the form treats that is decided by the framework. |
| [E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-125) | Transaction reposting for purchase vouchers | A code comment speaks of a silent weekly job calling this helper, but no scheduled caller was found in the application sources. |
| [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) | Draft Adjustment Entry from the comparison | How the adjustment plans and their rows are computed belongs to the adjustment module and is not described here. |

## Remaining stock documents, pages and helpers

| Rule | Subject | Open question |
|---|---|---|
| [E-STK-REST-070](/kb/rules/e-stk-rest-1/#e-stk-rest-070) | Balance and occupancy of each putaway rule | The rounding method used for the whole-number percentage is the framework system setting, not fixed by this code. |
| [E-STK-REST-157](/kb/rules/e-stk-rest-2/#e-stk-rest-157) | Framework cache wrapper around the two stock chart sources | The wrapper and result builder read the cache but the cited code never writes it; whether anything stores a value under that key was not established. |

## Work orders and job cards

| Rule | Subject | Open question |
|---|---|---|
| [E-MFG-WO-030](/kb/rules/e-mfg-wo-1/#e-mfg-wo-030) | Work order document settings | Where the tree parent field named in the definition is stored was not established from this file. |
| [E-MFG-WO-131](/kb/rules/e-mfg-wo-2/#e-mfg-wo-131) | Moving past a clashing log | The fallback for a card with no workstation type is read from the filter on an empty type; whether such a card can reach planning was not established. |
| [E-MFG-WO-169](/kb/rules/e-mfg-wo-2/#e-mfg-wo-169) | Work order transferred quantity from cards | The stored value is derived from operation completion rather than from stock entry quantities; whether that is intended was not established. |
| [E-MFG-WO-171](/kb/rules/e-mfg-wo-2/#e-mfg-wo-171) | Base card status by document state | Whether the stored status of a cancelled card is set to Cancelled by some other means was not established; the cancel path read here computes it without writing it. |
| [E-MFG-WO-190](/kb/rules/e-mfg-wo-2/#e-mfg-wo-190) | Setting a workstation status | No caller was found; it may be kept for external code. |
| [E-MFG-WO-204](/kb/rules/e-mfg-wo-2/#e-mfg-wo-204) | Booking the cycle quantity on time logs | The behaviour when neither a completed quantity nor an End Time is supplied was not established; the client dialog always sends a completed quantity. |
| [E-MFG-WO-212](/kb/rules/e-mfg-wo-2/#e-mfg-wo-212) | Subcontracting purchase order from a job card | What happens when no active Subcontracting BOM exists for the finished good was not established; the lookup then returns an empty record. |
| [E-MFG-WO-227](/kb/rules/e-mfg-wo-2/#e-mfg-wo-227) | Job card calendar events | That remarks never reach the title follows from the unnamed query column and was not confirmed by running. |
| [E-MFG-WO-243](/kb/rules/e-mfg-wo-2/#e-mfg-wo-243) | When a timer row offers no action | Whether the difference from the form's remaining quantity test is intended was not established. |
| [E-MFG-WO-333](/kb/rules/e-mfg-wo-3/#e-mfg-wo-333) | Work order quantity written to a sales order line | The double escaping of the bundle name was established by reading the code, not by running it; decide whether a re-implementation should divide by the bundle component total as evidently intended. |
| [E-MFG-WO-334](/kb/rules/e-mfg-wo-3/#e-mfg-wo-334) | Allocating work order quantity over combined sales order references | Whether the bundle divisor is ever other than 1 depends on the double escaping described in E-MFG-WO-333. |
| [E-MFG-WO-343](/kb/rules/e-mfg-wo-3/#e-mfg-wo-343) | Holiday dates of a workstation | Capacity scheduling uses its own holiday lookup on the workstation; this method appears unused. |
| [E-MFG-WO-397](/kb/rules/e-mfg-wo-4/#e-mfg-wo-397) | Voucher line references of a work order | The method appears unused in the application. |
| [E-MFG-WO-407](/kb/rules/e-mfg-wo-4/#e-mfg-wo-407) | Consumed quantity of one item for a work order | The function appears unused. |
| [E-MFG-WO-411](/kb/rules/e-mfg-wo-4/#e-mfg-wo-411) | Choosing the default BOM of an item | The outcome of that missing BOM read was not established; it depends on the framework lookup with an empty name. |
| [E-MFG-WO-417](/kb/rules/e-mfg-wo-4/#e-mfg-wo-417) | Reloading operations of a saved work order | No caller was found in the application. |
| [E-MFG-WO-426](/kb/rules/e-mfg-wo-4/#e-mfg-wo-426) | Consumed quantity by item for work orders | The exclusion of returns relies on the purpose list; is_return is not filtered. |
| [E-MFG-WO-439](/kb/rules/e-mfg-wo-4/#e-mfg-wo-439) | Creating job cards on request | The pending quantity checked is the one sent by the client; the server does not recompute it here. |
| [E-MFG-WO-451](/kb/rules/e-mfg-wo-4/#e-mfg-wo-451) | Operation row lookup by operation and workstation | Appears unused. |
| [E-MFG-WO-491](/kb/rules/e-mfg-wo-4/#e-mfg-wo-491) | Reservation warehouse of an order that consumes from work in progress without transfer | Whether overriding the finished goods warehouse is intended is not stated in the code. |

## Bills of material, production planning and scheduling

| Rule | Subject | Open question |
|---|---|---|
| [E-MFG-BOM-PLAN-093](/kb/rules/e-mfg-bom-plan-1/#e-mfg-bom-plan-093) | Operation defaults from operation, workstation and type | A precision of 2 is passed to the field update call rather than to the number conversion, so rounding is left to the field. |
| [E-MFG-BOM-PLAN-148](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-148) | BOM name pattern | The equality reading of the first name filter follows the framework convention that a plain value in a filter mapping means equality; it was not traced through the query builder. |
| [E-MFG-BOM-PLAN-185](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-185) | Writing sub assembly unit cost to parent rows | No Python caller was found. |
| [E-MFG-BOM-PLAN-280](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-280) | Creating a variant BOM from a template BOM | The mapping code excludes `bom_no` from copying, but the framework mapper in this checkout appears to back-fill an empty excluded link to BOM with the source document name; which value the returned rows actually carry was not established. |
| [E-MFG-BOM-PLAN-282](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-282) | Values of an appended variant raw material row | The rate is converted to company currency before being stored on a BOM row; whether the BOM's later validation replaces it was not established here. |
| [E-MFG-BOM-PLAN-288](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-288) | When sub-assembly secondary items are used on a Manufacture entry | In the sub-assembly branch this function does not fetch the top BOM's own secondary rows; no other step on this path that adds them was found. |
| [E-MFG-BOM-PLAN-380](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-380) | Retention of cost-update logs | This application's hooks do not register BOM Update Log among the default log clearing types, so the schedule depends on site configuration. |
| [E-MFG-BOM-PLAN-409](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-409) | Requesting a BOM cost update by hand | Access control rests on the framework's permission checks when the log is inserted and submitted; the function itself has none. |
| [E-MFG-BOM-PLAN-430](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-430) | Reading Sales Order delivery schedule entries | What the query builder makes of a filter on an empty list was not established from the code. |
| [E-MFG-BOM-PLAN-459](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-459) | Pending quantity of draft assembly rows | The function's description speaks of rows from neither source, but the condition as written is an or, not an and. |
| [E-MFG-BOM-PLAN-471](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-471) | Get items into the plan | The consolidation references table is not emptied by this method; the form clears it before calling, so direct callers may accumulate references. |
| [E-MFG-BOM-PLAN-483](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-483) | Recording produced quantity from Work Orders | The sum over no submitted Work Orders would be empty, for example after the only one is cancelled; how that empty value becomes a number before the subtraction was not established from the code. |
| [E-MFG-BOM-PLAN-493](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-493) | Effects of cancelling a Production Plan | Submitted Work Orders, Material Requests and Purchase Orders are not handled here; whether cancellation is blocked by them depends on the framework's link checks. |
| [E-MFG-BOM-PLAN-510](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-510) | Creating Work Orders and subcontract orders from a plan | The method does not itself test that the plan is submitted; the form offers the button only for submitted plans. |
| [E-MFG-BOM-PLAN-518](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-518) | Service item and quantity on subcontract Purchase Order lines | The standard buying defaults (`set_missing_values`: supplier details, price list currency, item details) then run; they belong to the buying package. |
| [E-MFG-BOM-PLAN-520](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-520) | Creating a Work Order from plan data | With validation switched off it is unclear from the code which step of the insert could still raise `OverProductionError`; the handler may be unreachable. |
| [E-MFG-BOM-PLAN-521](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-521) | Operations and materials of a plan-created Work Order | Operation timing and the remaining defaults are owned by the Work Order package. |
| [E-MFG-BOM-PLAN-606](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-606) | Sharing the gross BOM quantity over split rows | A purchase row quantity is in the request unit while the BOM quantity is in stock units; the cap compares them directly. |
| [E-MFG-BOM-PLAN-632](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-632) | Manual reserve and unreserve require write access to the plan | Whether the framework can deliver the plan argument to these methods as an object rather than text was not established. |
| [E-MFG-BOM-PLAN-635](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-635) | Content of a plan reservation entry and the row it is keyed to | Keying sub-assembly reservations to the finished-good row looks unintended; no test asserts the key, and it should be confirmed against a running system. |
| [E-MFG-BOM-PLAN-636](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-636) | Allowed quantity check and write-back when a plan reservation is submitted | The effect of the finished-good-row key on `stock_reserved_qty` was derived from the code and was not demonstrated by a test. |
| [E-MFG-BOM-PLAN-655](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-655) | BOM form exchange rates on currency changes | The date passed for the rate is the transaction date or posting date, neither of which is a BOM field; which date the rate service then uses was not traced. |

## Remaining manufacturing documents and reports

| Rule | Subject | Open question |
|---|---|---|
| [E-MFG-REST-075](/kb/rules/e-mfg-rest-1/#e-mfg-rest-075) | Which job card buttons are shown on the dashboard | No style that hides these buttons was found in the application stylesheets searched. |
| [E-MFG-REST-087](/kb/rules/e-mfg-rest-1/#e-mfg-rest-087) | BOM Operations Time filters | Whether the multi-select control still applies those conditions through its query setting is framework behaviour not present in the repository. |
| [E-MFG-REST-097](/kb/rules/e-mfg-rest-1/#e-mfg-rest-097) | Process Loss Report filters | Whether the form enforces the `mandatory` property. |
| [E-MFG-REST-100](/kb/rules/e-mfg-rest-1/#e-mfg-rest-100) | Production Planning Report filters | Which of the two the multi-select control applies is framework behaviour not present in the repository. |
| [E-MFG-REST-114](/kb/rules/e-mfg-rest-1/#e-mfg-rest-114) | Manufacturing dashboard data bundle | No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established. |
| [E-MFG-REST-115](/kb/rules/e-mfg-rest-1/#e-mfg-rest-115) | Quantity and operation trend charts | No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established. |
| [E-MFG-REST-116](/kb/rules/e-mfg-rest-1/#e-mfg-rest-116) | Report based dashboard charts and their company | No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established. |
| [E-MFG-REST-117](/kb/rules/e-mfg-rest-1/#e-mfg-rest-117) | Manufacturing number cards | No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established. |
| [E-MFG-REST-139](/kb/rules/e-mfg-rest-2/#e-mfg-rest-139) | Which item price is chosen | With a party-specific price and an empty batch context the batch filter matches only prices without a batch. |
| [E-MFG-REST-201](/kb/rules/e-mfg-rest-2/#e-mfg-rest-201) | Operating window checks for a scheduled operation | No production caller of this check was found in the checkout; only tests call it. |
| [E-MFG-REST-202](/kb/rules/e-mfg-rest-2/#e-mfg-rest-202) | Operation must fit into one working slot | No production caller of this check was found in the checkout; only tests call it. |
| [E-MFG-REST-203](/kb/rules/e-mfg-rest-2/#e-mfg-rest-203) | Operations may not span holidays | No production caller of this check was found in the checkout; only tests call it. |
| [E-MFG-REST-253](/kb/rules/e-mfg-rest-3/#e-mfg-rest-253) | Downtime Analysis selection and hours | Which of the two dashboard chart definitions is in force on a given installation. |
| [E-MFG-REST-304](/kb/rules/e-mfg-rest-3/#e-mfg-rest-304) | MRP: component tree of a BOM and quantity per unit | The order of components is the framework default for this query and was not established. |
| [E-MFG-REST-333](/kb/rules/e-mfg-rest-3/#e-mfg-rest-333) | Process Loss Report: which work orders and figures | The finished goods value is the total incoming value of the entries, which may include value of other incoming lines than the finished item. |
| [E-MFG-REST-363](/kb/rules/e-mfg-rest-3/#e-mfg-rest-363) | Quality Inspection Summary: rows and filters | A dashboard chart runs this report with no filters; how the framework treats the then empty date range was not established. |
| [E-MFG-REST-380](/kb/rules/e-mfg-rest-4/#e-mfg-rest-380) | Work Order Summary: run and filters | The dashboard chart settings pass no dates; how the framework supplies them was not established. |
| [E-MFG-REST-381](/kb/rules/e-mfg-rest-4/#e-mfg-rest-381) | Work Order Summary: selection by filters | Whether orders lacking an end date are excluded under the Planned Date or Actual Date basis depends on the framework handling of empty values and was not established. |
| [E-MFG-REST-394](/kb/rules/e-mfg-rest-4/#e-mfg-rest-394) | Operation search without a routing filters by parent name only | No client script that calls this search was found in the checkout. |

## Subcontracting

| Rule | Subject | Open question |
|---|---|---|
| [E-SUBCON-019](/kb/rules/e-subcon-1/#e-subcon-019) | Subcontracting Inward Order Service Item fields from item_code to uom | Which currency the framework resolves for rate and amount when the row has no field named currency (the parent has a hidden currency field) is not shown by this code. |
| [E-SUBCON-034](/kb/rules/e-subcon-1/#e-subcon-034) | Subcontracting Order Service Item fields from item_code to material_request_item | That the framework takes supplier_currency from the parent order is not shown by the definition. |
| [E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175) | Order submit and cancel effects | What the framework or the shared controller does with reservation entries still linked to a cancelled subcontracting order is not shown by these methods. |
| [E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262) | Return rate of a secondary item comes from the returned stock ledger | The lookup sets no explicit ordering among several matching entries. |
| [E-SUBCON-290](/kb/rules/e-subcon-3/#e-subcon-290) | Fallback service lines when no row was mapped | Receipt rows without a purchase order, for example secondary rows, would be looked up as an order with an empty name; the outcome was not established. |
| [E-SUBCON-300](/kb/rules/e-subcon-3/#e-subcon-300) | Additional cost rows on subcontracting order and receipt forms | The order form has no posting_date field in its definition; what date the rate lookup then uses is not shown here. |
| [E-SUBCON-313](/kb/rules/e-subcon-3/#e-subcon-313) | Raw material reset: further effects | The wider rebuild of the raw material rows belongs to the shared controller and is not restated here. |

## Buying

| Rule | Subject | Open question |
|---|---|---|
| [E-BUY-026](/kb/rules/e-buy-1/#e-buy-026) | Order validation sequence | Which additional inherited controller or installed app validations run at this site? |
| [E-BUY-038](/kb/rules/e-buy-1/#e-buy-038) | Legacy material prerequisites | How do site-specific BOM explosion and backflush choices affect generated legacy rows? |
| [E-BUY-052](/kb/rules/e-buy-1/#e-buy-052) | Submission order | What limits and approval combinations are installed in the external budget and authorization controllers? |
| [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079) | Mapped receipt and invoice defaults | Which exchange quote providers and tax templates will the target site configure? |
| [E-BUY-082](/kb/rules/e-buy-1/#e-buy-082) | Invoice postprocessing | How does the external invoice controller distribute each advance and schedule remainder? |
| [E-BUY-230](/kb/rules/e-buy-2/#e-buy-230) | RFQ submit and cancel state | Whether the in-memory reset of rows that are not mailed is persisted. |
| [E-BUY-240](/kb/rules/e-buy-2/#e-buy-240) | RFQ supplier quote status | No caller of this method was found in the source; the quotation controller has its own method of the same name that drives status on submit and cancel. |
| [E-BUY-243](/kb/rules/e-buy-3/#e-buy-243) | Desk quotation from RFQ | Which company's currency the lookup without a company returns on a multi-company site. |
| [E-BUY-261](/kb/rules/e-buy-3/#e-buy-261) | Supplier role helper | No caller of this helper was found in the source; validation uses the shared portal role function. |
| [E-BUY-291](/kb/rules/e-buy-3/#e-buy-291) | Journal entries counted as supplier payments | That only the lines of this supplier (not other lines of the same entry) are returned depends on how the framework joins the child table for both filter and selected fields; the code relies on it. |
| [E-BUY-316](/kb/rules/e-buy-3/#e-buy-316) | Declared material request consistency check is inert | Whether a site adds custom fields with the two looked-up names cannot be established from the code. |
| [E-BUY-427](/kb/rules/e-buy-4/#e-buy-427) | Quotation comparison: chart for a single item | Whether a currency with no symbol returns a null value (failure) or empty text (no failure) depends on how the record was stored. |

## Sales orders, quotations and related selling documents

| Rule | Subject | Open question |
|---|---|---|
| [E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081) | Serial membership | Only the `serial_no` text is compared; serial and batch bundles of the delivery row are not read. |
| [E-SELL-ORDER-213](/kb/rules/e-sell-order-2/#e-sell-order-213) | Manufacture dialog from the order | Whether the framework form object ever exposes a `project` property; if not, work orders created from this dialog have no project. |
| [E-SELL-ORDER-275](/kb/rules/e-sell-order-3/#e-sell-order-275) | Company restrictions on customers | The exact restriction rules belong to the company restriction module and are not described here. |
| [E-SELL-ORDER-308](/kb/rules/e-sell-order-3/#e-sell-order-308) | Charge list helper for printing a quotation | It may be used from print formats or custom scripts outside the repository. |
| [E-SELL-ORDER-309](/kb/rules/e-sell-order-3/#e-sell-order-309) | Recurring copy of a quotation drops the validity date | Whether the framework validates the copy after clearing the date was not traced here. |
| [E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321) | Daily expiry of overdue quotations | The behaviour of the PostgreSQL statement was not verified. |
| [E-SELL-ORDER-343](/kb/rules/e-sell-order-3/#e-sell-order-343) | Unused helper that writes the opportunity status of a quotation | Custom apps outside the repository may call it. |
| [E-SELL-ORDER-370](/kb/rules/e-sell-order-4/#e-sell-order-370) | Delivery dates of an auto repeated order | The schedule date routine belongs to the framework and was not inspected. |
| [E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402) | Quantity and amounts of invoice rows made from an order | How the later totals calculation treats a row with zero quantity and non-zero amount is decided outside this mapping. |
| [E-SELL-ORDER-415](/kb/rules/e-sell-order-4/#e-sell-order-415) | Product bundle test used by the order routines | Whether Product Bundle records can have a name different from `new_item_code` was not established here. |
| [E-SELL-ORDER-457](/kb/rules/e-sell-order-4/#e-sell-order-457) | Permission handling and request arguments of the invoice mapping | Whether the framework strips `ignore_permissions` from remote requests before the method runs was not established. |

## Remaining selling documents and reports

| Rule | Subject | Open question |
|---|---|---|
| [E-SELL-REST-014](/kb/rules/e-sell-rest-1/#e-sell-rest-014) | Supplier Number At Customer child row | Which parent document embeds this table is not stated in these files. |
| [E-SELL-REST-046](/kb/rules/e-sell-rest-1/#e-sell-rest-046) | Quotation Trends and Sales Order Trends report filters | The content of the shared trend filter set is defined outside this package. |
| [E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117) | Price lists consulted and rows of customer-wise item price | Whether a disabled default price list is filtered elsewhere before its prices are read was not found: the price query shown does not test the price list's enabled flag. |
| [E-SELL-REST-141](/kb/rules/e-sell-rest-2/#e-sell-rest-141) | Lost quotations report execution | The boundaries of each time span are computed by a framework helper outside the repository. |
| [E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147) | Customer and item lookup for the payment terms filters | When no group is selected the script may send a null value rather than a blank; the server only skips blank strings. |
| [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248) | Request handling of the payment terms customer and item lookup | Whether the client sends null or an empty string when no group is chosen depends on framework code that was not checked. |

## Fixed assets

| Rule | Subject | Open question |
|---|---|---|
| [E-ASSETS-004](/kb/rules/e-assets-1/#e-assets-004) | Category restriction | The fetch behaviour comes from the field definition of `asset_category` (fetched from the item, read only) and the framework link check. |
| [E-ASSETS-016](/kb/rules/e-assets-1/#e-assets-016) | Missing ownership and books | The statement that child rows are not saved relies on `db_insert` writing only the parent row, which was not traced into the framework here. |
| [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053) | Written down annual rate | Whether the double deduction of opening periods is intended cannot be established from the code. |
| [E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058) | Sale draft | Which further defaults does the invoice controller apply. |
| [E-ASSETS-097](/kb/rules/e-assets-1/#e-assets-097) | Disposal cutoff | Booking on disposal passes the result list of the schedule name lookup, not a name, to the booking function; how the framework loads a document from that list, or from an empty list when a book has no Active schedule, was not traced. |
| [E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112) | Capitalization validation | What additional restrictions apply through inherited time and bundle handling. |
| [E-ASSETS-143](/kb/rules/e-assets-2/#e-assets-143) | Stock balance | How do stock valuation modes and timestamp ties determine previous balance and incoming rate. |
| [E-ASSETS-161](/kb/rules/e-assets-2/#e-assets-161) | Draft helper | The absence of callers rests on a text search of the application. |
| [E-ASSETS-191](/kb/rules/e-assets-2/#e-assets-191) | Declining-balance charge per fiscal year | Can the same schedule object be regenerated twice in one request, so that the remembered fiscal year suppresses the recalculation for its first row? |
| [E-ASSETS-199](/kb/rules/e-assets-2/#e-assets-199) | Cancel open logs of removed or cancelled tasks | When a plan has no active task, does the not-in filter with an empty list select all open logs on every supported database? |
| [E-ASSETS-205](/kb/rules/e-assets-2/#e-assets-205) | Submitting a maintenance log | The comparison of the stored date with the log value is not type-converted; does a text value from the form always count as different? |
| [E-ASSETS-402](/kb/rules/e-assets-4/#e-assets-402) | Repair form: clearing consumed rows | The Asset Repair definition has no `stock_consumption` field, although it also appears in the mandatory expression of `stock_items`, so this handler and that expression appear never to take effect. |
| [E-ASSETS-414](/kb/rules/e-assets-4/#e-assets-414) | Permissions and caller values of the immediate movement | Whether any external client still calls this endpoint cannot be established; the last sentence rests on a search of the application, not on these lines. |
| [E-ASSETS-431](/kb/rules/e-assets-4/#e-assets-431) | Capitalized service cost appears in the register, spare parts do not | Whether omitting spare parts from the register value is intended. |
| [E-ASSETS-434](/kb/rules/e-assets-4/#e-assets-434) | Accounting dimension lookup is requested when the adjustment asset changes | Whether the framework applies the returned mapping to the form by itself; the form script shows no such step. |
| [E-ASSETS-437](/kb/rules/e-assets-4/#e-assets-437) | Register roles and the dashboard charts that call it | Whether the dashboard filter on asset type is meant to work. |

## Projects and timesheets

| Rule | Subject | Open question |
|---|---|---|
| [E-PROJECTS-069](/kb/rules/e-projects-1/#e-projects-069) | Project Update browser defaults | Whether the series set by the browser or the definition option wins for documents created by other means was not established. |
| [E-PROJECTS-095](/kb/rules/e-projects-1/#e-projects-095) | Ledger entry page for a project | Whether a `page_length` of 0 returns nothing or every entry depends on the framework list query. |
| [E-PROJECTS-150](/kb/rules/e-projects-2/#e-projects-150) | Project activity summary on load and print | No consumer of `activity_summary` was found in this application's scripts; a print format could use it. |
| [E-PROJECTS-153](/kb/rules/e-projects-2/#e-projects-153) | Creating tasks from a project template | The defaulted `expected_start_date` and `project_type` appear not to be persisted unless the caller saves the project again; no later write was found. |
| [E-PROJECTS-162](/kb/rules/e-projects-2/#e-projects-162) | Renaming a duplicated project | No code that fills `copied_from` was found in the package. |
| [E-PROJECTS-179](/kb/rules/e-projects-2/#e-projects-179) | Hourly progress request | How an empty `from_time` or `to_time` is read depends on the framework's time conversion. |
| [E-PROJECTS-194](/kb/rules/e-projects-2/#e-projects-194) | Task order for bulk status changes | The cycle error comes from the standard library sorter and is not turned into a user message here. |
| [E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195) | Default holiday list of a company | No caller of this function was found. |
| [E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227) | Project update reminder email: who may run it and what it gathers | No scheduler entry or caller for this method was found in the pinned sources. |
| [E-PROJECTS-232](/kb/rules/e-projects-2/#e-projects-232) | Customer name lookup for a task | The Task definition has no customer field and no caller was established. |
| [E-PROJECTS-249](/kb/rules/e-projects-3/#e-projects-249) | Detecting a changed project task row | A search of the erpnext and hrms sources found no caller of this helper. |
| [E-PROJECTS-271](/kb/rules/e-projects-3/#e-projects-271) | Project search callable of the task module | No caller of `get_project` was found in the pinned sources. |
| [E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311) | Billable figures of a timesheet | The project branch reads `billing_amt`, which the log query does not select. |
| [E-PROJECTS-315](/kb/rules/e-projects-3/#e-projects-315) | Timesheet calendar events | The calendar view offers a project filter although the query conditions are built for Timesheet; how a project filter is resolved was not traced. |
| [E-PROJECTS-316](/kb/rules/e-projects-3/#e-projects-316) | Portal timesheet list: rows | What value the database returns for the combined `sales_invoice` column was not established; a re-implementation probably wants the header invoice, else the row invoice. |
| [E-PROJECTS-333](/kb/rules/e-projects-3/#e-projects-333) | Task web form definition | How a save with the status Closed is treated was not traced. |

## Company, masters, authorisation and setup

| Rule | Subject | Open question |
|---|---|---|
| [E-SETUP-142](/kb/rules/e-setup-2/#e-setup-142) | Authorization Rule: lookup restrictions | Whether the approving role picker ends up filtered could depend on form framework behaviour outside this script; the order of the two assignments indicates it does not. |
| [E-SETUP-200](/kb/rules/e-setup-2/#e-setup-200) | Preview of a digest | Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested. |
| [E-SETUP-212](/kb/rules/e-setup-2/#e-setup-212) | Employee form: related bank account and naming series display | What the two shared routines do is defined outside this package. |
| [E-SETUP-220](/kb/rules/e-setup-2/#e-setup-220) | Only a listed approver may pass a reached threshold | Whether accepting approvers of rules with thresholds above the document value from a different company scope is intended cannot be told from the code. |
| [E-SETUP-221](/kb/rules/e-setup-2/#e-setup-221) | Employee-based authorisation rule lookup | No caller was found in the sources; whether another application uses this method is unknown. |
| [E-SETUP-234](/kb/rules/e-setup-2/#e-setup-234) | Company abbreviation is derived, mandatory and unique | Whether the uniqueness comparison ignores letter case depends on the database collation. |
| [E-SETUP-255](/kb/rules/e-setup-2/#e-setup-255) | Named default accounts for a new company | With several matching income accounts the one chosen depends on the default list ordering. |
| [E-SETUP-288](/kb/rules/e-setup-3/#e-setup-288) | Department rename keeps the company suffix | For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup. |
| [E-SETUP-309](/kb/rules/e-setup-3/#e-setup-309) | Card caching attempt | Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping. |
| [E-SETUP-519](/kb/rules/e-setup-5/#e-setup-519) | Rate when only one side is pegged to the other | The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency. |

## CRM

| Rule | Subject | Open question |
|---|---|---|
| [E-CRM-005](/kb/rules/e-crm-1/#e-crm-005) | Booking settings: portal fields | No framework code enforcing the declared minimum and maximum was found; see the controller rules for any server check. |
| [E-CRM-135](/kb/rules/e-crm-2/#e-crm-135) | Assignee of the latest opportunity | Guest permissions on Opportunity are configuration dependent. |
| [E-CRM-222](/kb/rules/e-crm-2/#e-crm-222) | Matching an existing contact | What a lookup with a missing e-mail or mobile number matches depends on the database layer and was not established. |
| [E-CRM-223](/kb/rules/e-crm-2/#e-crm-223) | Address created for a CRM party | What the lookup returns when the data has no address name depends on the database layer and was not established. |
| [E-CRM-351](/kb/rules/e-crm-3/#e-crm-351) | Conversion figures of a lead | An opportunity without a contact e-mail is not skipped explicitly; what the lookups then match depends on the database layer. |

## Support, maintenance, quality and telephony

| Rule | Subject | Open question |
|---|---|---|
| [E-SUPPORT-ETC-184](/kb/rules/e-support-etc-2/#e-support-etc-184) | Spacing of visit dates | The treatment of a fractional number of days inside the third-party `relativedelta` class, whose source is not in the repository. |

## Regional, utilities, integrations, portal and root modules

| Rule | Subject | Open question |
|---|---|---|
| [E-MISC-061](/kb/rules/e-misc-1/#e-misc-061) | Project portal page: load more and file sizes | Whether these script handlers match elements of the current page template was not established. |
| [E-MISC-062](/kb/rules/e-misc-1/#e-misc-062) | Project portal page: unused close-item helper | Whether a template calls this helper is not visible here; it is declared inside a closure, so markup cannot reach it |
| [E-MISC-125](/kb/rules/e-misc-2/#e-misc-125) | POS payment dialog: submit and payment rows | No caller of `make_payment` or `make_multimode_payment`, and no template file for the dialog, was found under sources; the dialog may be unused. The point of sale page has its own payment screen. |
| [E-MISC-126](/kb/rules/e-misc-2/#e-misc-126) | POS payment dialog: prefill outstanding into a clicked mode | No caller of the dialog that hosts these controls was found under sources. |
| [E-MISC-127](/kb/rules/e-misc-2/#e-misc-127) | POS payment dialog: write-off, change and paid amounts | The methods are named `write_off_amount` and `change_amount` and are inherited by the transaction controllers; some forms override them. Whether the inherited versions run on a form field change depends on framework behaviour outside the package. |
| [E-MISC-144](/kb/rules/e-misc-2/#e-misc-144) | Legacy stock grid valuation: receipts | No script in the repository was found that includes or instantiates this legacy grid, so it appears unused. |
| [E-MISC-145](/kb/rules/e-misc-2/#e-misc-145) | Legacy stock analytics grid: filters and columns | No script in the repository was found that instantiates `erpnext.StockAnalytics`, so it appears unused. |
| [E-MISC-146](/kb/rules/e-misc-2/#e-misc-146) | Legacy stock analytics grid: period movements | Whether the parsed to date is midnight depends on framework date parsing outside the repository. |
| [E-MISC-147](/kb/rules/e-misc-2/#e-misc-147) | Stock balance report filter definitions | No file in the repository calls `erpnext.get_stock_balance_report_settings` or imports this file, so whether these settings are in use is not established. |
| [E-MISC-148](/kb/rules/e-misc-2/#e-misc-148) | Stock balance report formatting and ledger link | No file in the repository calls these settings, so whether they are in use is not established. |
| [E-MISC-222](/kb/rules/e-misc-2/#e-misc-222) | Switching perpetual inventory on a company | Only tests appear to use this routine. |
| [E-MISC-448](/kb/rules/e-misc-4/#e-misc-448) | Public attachments of a portal document | Which template calls this helper is not established. |
| [E-MISC-470](/kb/rules/e-misc-4/#e-misc-470) | Portal time log page | No Time Log document type was found in the sources (only Job Card Time Log), so the page appears to be obsolete. |
| [E-MISC-543](/kb/rules/e-misc-5/#e-misc-543) | Source document filters for linking | No document in this package tree sets `prev_link_mapper` and no caller of the method was found. |
| [E-MISC-577](/kb/rules/e-misc-5/#e-misc-577) | Certification history and renewal page | The referenced document types belong to another application and may be absent. |
| [E-MISC-587](/kb/rules/e-misc-5/#e-misc-587) | POS payment dialog: clicking the change field | The dialog template that decides which inputs carry the clickable class was not found under sources. |
| [E-MISC-603](/kb/rules/e-misc-5/#e-misc-603) | Legacy stock analytics grid: cumulative balances and group totals | No script in the repository was found that instantiates this grid, so it appears unused. |
| [E-MISC-607](/kb/rules/e-misc-5/#e-misc-607) | 3D viewer: capturing a picture of parts | The image saving step does not check for a missing picture before uploading it. |
| [E-MISC-618](/kb/rules/e-misc-6/#e-misc-618) | Link token for a new bank link | Whether the framework requires read permission on the document for this form method is decided outside this code. |
| [E-MISC-622](/kb/rules/e-misc-6/#e-misc-622) | Refresh Plaid Link button on the Bank form | The form requests the link token with the GET method while the server method accepts only POST, so the request appears to be refused; this was not run. |

## Leave management and holidays

| Rule | Subject | Open question |
|---|---|---|
| [H-LEAVE-009](/kb/rules/h-leave-1/#h-leave-009) | Create an allocation for compensatory days | Whether the later submit call also skips permission checks depends on the framework keeping the flag set by the insert. |
| [H-LEAVE-010](/kb/rules/h-leave-1/#h-leave-010) | Cancel compensatory days | Whether the framework blocks cancelling an allocation still linked from a submitted request was not established here. |
| [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029) | Department blocks and date retrieval | A department without a block list still passes an empty name to these lookups; what the single-value lookup returns for an empty name was not established. |
| [H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046) | Identify related expiry | Whether removing an expiry row when a non-allocation transaction is cancelled is intended cannot be established from the code. |
| [H-LEAVE-083](/kb/rules/h-leave-1/#h-leave-083) | Grant form initialization | The Leave Allocation definition has no `status` field, so it could not be established that the Expired list indicator ever appears. |
| [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171) | Persist policy grant | Whether the blank `leave_period` is intended cannot be established from the code. |
| [H-LEAVE-180](/kb/rules/h-leave-2/#h-leave-180) | Schedule iteration | Whether the scheduler then grants the same period a second time depends on the run order of the daily job and on the annual cap (H-LEAVE-182). |
| [H-LEAVE-196](/kb/rules/h-leave-2/#h-leave-196) | Confirm bulk action | The browser failure in the response handler is inferred from the code and was not observed by running it. |
| [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212) | Expiry drafts | The draft is built without `currency`, a required field; whether the framework fills it from defaults depends on site settings. |
| [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212) | Expiry drafts | The effect of a blank leave period on the automatic job is inferred from the field definition and was not observed in a test. |
| [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223) | Payroll settlement | A customisation could fill `additional_salary`; no code in the application does. |
| [H-LEAVE-230](/kb/rules/h-leave-2/#h-leave-230) | Payout accounting context | The absence of a `conversion_rate` field was established from the standard Leave Encashment definition; custom fields could change it. |
| [H-LEAVE-232](/kb/rules/h-leave-2/#h-leave-232) | Accounting handoff | Which site-specific budget, dimension, merge and payment ledger adjustments affect the final stored entries? |
| [H-LEAVE-237](/kb/rules/h-leave-2/#h-leave-237) | Payment draft values | How do installed payment defaults and exchange-rate providers change the final draft? |
| [H-LEAVE-257](/kb/rules/h-leave-3/#h-leave-257) | Work history deletion | The effect of the stale in-memory rows was derived from framework code and not observed in a test. |
| [H-LEAVE-271](/kb/rules/h-leave-3/#h-leave-271) | Flexible benefits paid | No caller was found in hrms, erpnext or lending; whether anything outside calls it cannot be established. |
| [H-LEAVE-272](/kb/rules/h-leave-3/#h-leave-272) | Benefits claimed | No caller was found in hrms, erpnext or lending; whether anything outside calls it cannot be established. |
| [H-LEAVE-281](/kb/rules/h-leave-3/#h-leave-281) | Bulk status feedback | No Python caller was found in hrms, erpnext or lending. |
| [H-LEAVE-292](/kb/rules/h-leave-3/#h-leave-292) | India annual salary base | How do salary structure formulas and rounding determine preview earnings for a particular employee? |
| [H-LEAVE-401](/kb/rules/h-leave-4/#h-leave-401) | Access check for allocation document methods | Whether deployment-level controls restrict the call further was not established. |
| [H-LEAVE-401](/kb/rules/h-leave-4/#h-leave-401) | Access check for allocation document methods | The ledger helper setting that ignores permissions is stated by H-LEAVE-045. |
| [H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403) | Allocations with several credits escape automatic expiry | Whether this is intended, and whether another process covers it, cannot be established from the scan itself. |
| [H-LEAVE-404](/kb/rules/h-leave-4/#h-leave-404) | Joining based draft gets today as end date | Whether callers are expected always to send the end date for this basis cannot be established here. |

## Attendance, shifts, check-ins and overtime

| Rule | Subject | Open question |
|---|---|---|
| [H-ATTEND-065](/kb/rules/h-attend-1/#h-attend-065) | Duplicate punch identity | Whether a direction left blank is stored as null or as an empty string on the deployed database, which decides whether two blank punches from different entry paths match each other. |
| [H-ATTEND-094](/kb/rules/h-attend-1/#h-attend-094) | Read one overtime policy | No caller of this method was found in the application source; the payroll calculation uses the bulk loader of H-ATTEND-093. |
| [H-ATTEND-096](/kb/rules/h-attend-1/#h-attend-096) | Cache the payroll basis | How do downstream payroll policies change the generated earnings and payment days for a particular employee? |
| [H-ATTEND-107](/kb/rules/h-attend-1/#h-attend-107) | Submit employee overtime slips | The partial-commit outcome follows from the control flow and was not executed. |
| [H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110) | Protect assignment check-ins | The effect of the null upper bound follows from the query construction and SQL comparison with null; it was not executed. |
| [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111) | Protect marked shifts and deactivate | The effect of the null upper bound follows from the query construction and SQL comparison with null; it was not executed. |
| [H-ATTEND-344](/kb/rules/h-attend-3/#h-attend-344) | Payment-day adjustments for the overtime denominator | Which payroll-specific partial-pay leave calculations supply the unpaid leave amount for a given payroll setup? |
| [H-ATTEND-346](/kb/rules/h-attend-3/#h-attend-346) | Additional Salary component and currency constraints | Which permitted or site default supplies currency where the employee and company use different currencies? |
| [H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348) | Check-in time is protected by permission level | Sites can change role grants; the statement about roles reflects the shipped document definition. No test demonstrating the reset was found or looked for. |
| [H-ATTEND-354](/kb/rules/h-attend-3/#h-attend-354) | Roster choice between a plain assignment and a recurrence | The empty end date case relies on how the date library compares an invalid date; this was read from the code, not executed. |
| [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359) | A failed batch approval can leave the request decided | Does any deployment hook or database setting roll back the request despite the trapped exception? |

## Expense claims, advances, full and final settlement and employee lifecycle

| Rule | Subject | Open question |
|---|---|---|
| [H-CLAIMS-LIFECYCLE-007](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-007) | Remove project on cancellation | The code does not guard a blank `project` before querying tasks, and it fixes no order between parent and child tasks. |
| [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) | Separate activity mixin from active onboarding | No revision of the source that wires this class is available, so its trigger points (validate, submit, cancel) are unknown. |
| [H-CLAIMS-LIFECYCLE-073](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-073) | Default checklist rows | The implementation supplying template activities is absent. |
| [H-CLAIMS-LIFECYCLE-077](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-077) | Recognize configured access | The candidate role literal is unavailable. |
| [H-CLAIMS-LIFECYCLE-124](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-124) | Delete history rows on reversal | Was the missing parent restriction intended? It is read from the code and was not run. |
| [H-CLAIMS-LIFECYCLE-136](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-136) | Undo a transfer | Deleting the replacement Employee while the submitted transfer still links to it may be refused by the framework link check; how `new_employee_id` gets cleared was not established. |
| [H-CLAIMS-LIFECYCLE-143](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-143) | Summarize exit email | Whether queued mails and `questionnaire_email_sent` flags roll back on this error depends on framework transaction and mail queue behaviour; not run. |
| [H-CLAIMS-LIFECYCLE-185](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-185) | Dispatch posting batch | How should the separate budget controller and its policies be implemented for the chosen company? |
| [H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197) | Consume legacy claims oldest first | Whether deducting the full return amount from every payment of one advance is intended. |
| [H-CLAIMS-LIFECYCLE-241](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-241) | Attempt loan accrual | Which Lending version supports this single-object call? |
| [H-CLAIMS-LIFECYCLE-243](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-243) | Attempt normal loan repayment | Which loan demand and journal rules apply in a compatible Lending release? |
| [H-CLAIMS-LIFECYCLE-295](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-295) | Merge recent transactions | How the list query treats a negative limit was not established. |
| [H-CLAIMS-LIFECYCLE-613](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-613) | Price other standard references | What account will the separate party accounting service select for sales and purchase orders under site-specific defaults? |
| [H-CLAIMS-LIFECYCLE-652](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-652) | Advance rate write-back is not wired to events | No caller of this method was found in the HRMS or ERPNext sources; external clients may call it. |

## HR reports and pages

| Rule | Subject | Open question |
|---|---|---|
| [H-HR-RPT-157](/kb/rules/h-hr-rpt-1/#h-hr-rpt-157) | Leave Ledger browser filters, default dates and View Ledger entry point | The button does not set the employee status filter; whether its Active default still applies (hiding entries of non-active employees) depends on the framework's report page. |
| [H-HR-RPT-208](/kb/rules/h-hr-rpt-2/#h-hr-rpt-208) | Base attendance selection | Whether the report page omits unticked checkboxes and empty fields from the filters depends on the framework. |
| [H-HR-RPT-233](/kb/rules/h-hr-rpt-2/#h-hr-rpt-233) | Public job application form creates Job Applicants | How the framework enforces the single-submission and edit settings for guests was not traced. |
| [H-HR-RPT-234](/kb/rules/h-hr-rpt-2/#h-hr-rpt-234) | Resume link check on the application form | Whether the Job Applicant document type validates the link on save is outside this chunk. |

## Recruitment, appraisal, training and remaining HR documents

| Rule | Subject | Open question |
|---|---|---|
| [H-RECRUIT-PERF-052](/kb/rules/h-recruit-perf-1/#h-recruit-perf-052) | Employee Referral: fields first_name to department | How `department` of a referral gets a value: the field is read-only and its fetch source field does not exist. |
| [H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168) | Appraisal: manual goal score may not exceed five | After the reset the previously earned score of the row may stay unchanged until another edit. |
| [H-RECRUIT-PERF-246](/kb/rules/h-recruit-perf-3/#h-recruit-perf-246) | Job Opening: web route when published | The server builds the route with hyphens in the title part, so the two routes can differ. |
| [H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289) | Appraisal: no second appraisal for a cycle or overlapping period | Neither date is filled by the code of this package, so the period test may rarely apply. |

## Salary structures, components and salary slip calculation

| Rule | Subject | Open question |
|---|---|---|
| [H-PAY-SLIP-072](/kb/rules/h-pay-slip-1/#h-pay-slip-072) | Competing replacements | What an equality against an empty `payroll_date` matches depends on the query builder and database, which were not traced. |
| [H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096) | Accrue retroactive benefits | Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it. |
| [H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107) | Correct benefit balance | Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it. |
| [H-PAY-SLIP-170](/kb/rules/h-pay-slip-2/#h-pay-slip-170) | Browser date helper | No caller of the helper was found in the structure script; whether another script relies on this global name was not established. |
| [H-PAY-SLIP-208](/kb/rules/h-pay-slip-2/#h-pay-slip-208) | Withholding status | Whether a framework layer outside this controller rewrites the status field on cancel was not traced. |
| [H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209) | Withholding end | The month-end drift follows from calendar month addition in the date library and was not executed. |
| [H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255) | Benefit posting | Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it. |
| [H-PAY-SLIP-267](/kb/rules/h-pay-slip-3/#h-pay-slip-267) | Populate loan deductions | How does the external lending engine allocate arrears, charges and interest across demands? |
| [H-PAY-SLIP-269](/kb/rules/h-pay-slip-3/#h-pay-slip-269) | Loan demand compatibility | Does the installed lending version provide the legacy routine on sites without Loan Demand? |
| [H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271) | Submit loan repayments | Which further general ledger splits apply for penalty or charge allocations of a lending product? |
| [H-PAY-SLIP-385](/kb/rules/h-pay-slip-4/#h-pay-slip-385) | Expression suggestions for conditions and formulas | The component list request sets no page length; whether the framework therefore returns only a first page of components was not established. |

## Payroll runs, income tax, benefits, gratuity and payroll reports

| Rule | Subject | Open question |
|---|---|---|
| [H-PAY-RUN-TAX-025](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-025) | Claim salary supplement | Whether the framework refuses to cancel a claim while its submitted Additional Salary still refers to it was not traced. |
| [H-PAY-RUN-TAX-041](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-041) | Increase existing bonus | The controller writes `additional_salary` but the Retention Bonus definition has no such field. Does the target installation add it? |
| [H-PAY-RUN-TAX-049](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-049) | Cap exemption amounts | Which independent validation causes the proof test to expect rejection above the category maximum when this helper caps the amount? |
| [H-PAY-RUN-TAX-095](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-095) | Gratuity through payroll | Which `currency` the new Additional Salary receives by framework default was not established from this code. |
| [H-PAY-RUN-TAX-186](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-186) | Cost preview context | Are the report multipliers for Fortnightly and Bimonthly a defect? The assignment module uses 26 and 24. |
| [H-PAY-RUN-TAX-371](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-371) | Gratuity roles | Which deployment permissions allow submission and cancellation when the shipped HR role grants omit both? |
| [H-PAY-RUN-TAX-571](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-571) | Deduction report amounts have no row currency | Which currency the client formats these cells with is not established from the report code. |
| [H-PAY-RUN-TAX-617](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-617) | Gratuity cancellation writes reversal rows from rebuilt entries | The failure of cancellation with blank accounts and the writing of unmatched reversal rows were read from the code and not executed. |
| [H-PAY-RUN-TAX-617](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-617) | Gratuity cancellation writes reversal rows from rebuilt entries | Whether a submitted Additional Salary referring to the gratuity blocks its cancellation through the framework link check was not traced. |
| [H-PAY-RUN-TAX-618](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-618) | Slip creation has no run state guard | Whether framework layers above the method restrict calls by document status was not traced. |
| [H-PAY-RUN-TAX-632](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-632) | Projected pay is not prorated | Whether individual components still prorate by joining or relieving date inside amount calculation was not traced beyond the day counts. |
| [H-PAY-RUN-TAX-633](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-633) | Projection for employees without slips starts at period opening | No test demonstrates the mid-period joiner case, and the outcome rests on the slip processing raising for a period before the assignment. |
| [H-PAY-RUN-TAX-635](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-635) | Non-taxable earnings are deducted twice from the report taxable amount | This follows from reading both code paths; the report tests seen use no non-taxable earning, so it is not demonstrated by a test. Decide whether to reproduce it or treat it as a defect. |
| [H-PAY-RUN-TAX-636](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-636) | Report rows are filtered by user permissions after the query | The exact match conditions produced for each doctype come from the framework permission builder and were not traced further. |

## India payroll rules, APIs, setup and hooks

| Rule | Subject | Open question |
|---|---|---|
| [H-REST-015](/kb/rules/h-rest-1/#h-rest-015) | Read earnings from a preview | The component amounts follow the Salary Slip computation of the assignment base, formulas and rounding, which belongs to the payroll package and is not restated here. |
| [H-REST-092](/kb/rules/h-rest-1/#h-rest-092) | Apply ordered data patches | What legacy data transformations are required inside each external patch for a particular upgrade history? |
| [H-REST-101](/kb/rules/h-rest-1/#h-rest-101) | Refresh select permissions after migration | No Python code under the sources sets `update_select_perm_after_migrate`; unless something outside them does, the after-migration hook does nothing. |
| [H-REST-120](/kb/rules/h-rest-1/#h-rest-120) | Parse jobs parameters | The code does not show how the database layer treats a negative offset. |
| [H-REST-122](/kb/rules/h-rest-2/#h-rest-122) | Count vacancy pages | Whether the text match ignores letter case depends on the database collation, which the code does not set. |
| [H-REST-213](/kb/rules/h-rest-2/#h-rest-213) | Mobile login hides the password form by default | What the client resource library keeps as the value after a failed request was not established. |
| [H-REST-220](/kb/rules/h-rest-2/#h-rest-220) | Caching of the roster page HTML | The built roster template is not in the source tree, so it was inferred from the front-end entry page that the rendered HTML contains the token. Whether another layer of a deployment prevents caching of `/roster` could not be established. |

## GST on transactions: validation, tax determination, ineligible credit and overrides

| Rule | Subject | Open question |
|---|---|---|
| [I-TXN-006](/kb/rules/i-txn-1/#i-txn-006) | Offer related records after a registration change | Whether a missing read permission on Company (or another of the four types) really interrupts an ordinary party save was inferred from the query engine and not demonstrated by a test. |
| [I-TXN-169](/kb/rules/i-txn-2/#i-txn-169) | Repair a delinked advance adjustment | Which integration guarantees prevent simultaneous attempts from recreating the same payment link? |
| [I-TXN-172](/kb/rules/i-txn-2/#i-txn-172) | Summarize booked and reversed advance tax | How should a replacement distinguish deduction-only GST postings when unrelated taxes make the payment total nonzero? |
| [I-TXN-240](/kb/rules/i-txn-2/#i-txn-240) | Adjust refunds in electronic totals | On a return the refund rows may carry the opposite sign from an ordinary invoice while the payload total is positive; whether that yields the intended total could not be established from this code. |
| [I-TXN-265](/kb/rules/i-txn-3/#i-txn-265) | Invalidate filing data and audit exceptions | Which roles may create a GST Return Log at this step was not checked. |
| [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270) | Cancel a taxed advance payment | Can an already recorded regional row withheld by the duplicate check survive a payment cancellation in a customized posting flow? |
| [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277) | Retain the party lookup field | What the framework returns for a value query with an empty record key was not established. |
| [I-TXN-310](/kb/rules/i-txn-3/#i-txn-310) | Check GSTIN and PAN as typed on party forms | The effect of the browser script reading characters from the emptied GSTIN on forms with a PAN field was not run. |

## E-invoice, e-way bill, GSTIN and PAN checks and the government API clients

| Rule | Subject | Open question |
|---|---|---|
| [I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014) | Access denial | The client initialises the support address to empty and no code in this application was found to set it. |
| [I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032) | Invoice portal distance | For the standard client the list is read from the outer reply, not from the decrypted result that duplicate handling reads; whether the portal puts it there is not shown by the code. |
| [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057) | Authenticated request routing | After OTP success, does the caller issue another request to pick up the new token before a protected operation? |
| [I-EINV-EWB-062](/kb/rules/i-einv-ewb-1/#i-einv-ewb-062) | Retrieve taxpayer files | Whether the portal can return such a classification to a file-detail call is not shown by the code. |
| [I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079) | Certificate encryption | The comparison mixes the certificate clock and the site clock; whether the offset is intended is not stated in the code. |
| [I-EINV-EWB-080](/kb/rules/i-einv-ewb-1/#i-einv-ewb-080) | Print refresh | Whether printing an Asset Movement e-waybill log that needs a refresh can fail for lack of the company GSTIN. |
| [I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195) | Invoice log upsert | The cancellation path with a missing log was traced through naming code but not run. |
| [I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196) | Self-invoice party | Whether self-invoice e-invoicing should be limited to documents from the legal effective date is not decided by this code. |
| [I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252) | Export particulars | Which external master revision should replace the pinned currency and port membership lists when they change? |
| [I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280) | Consume scheduled extensions | How should an operator recover a missed or failed scheduled extension after the scheduling flag has been cleared? |
| [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296) | Record completed extension | Does the deployed document schema persist the additional update timestamp that is absent from the log definition? |
| [I-EINV-EWB-370](/kb/rules/i-einv-ewb-3/#i-einv-ewb-370) | GSTIN identity | The effect of `in_create` is framework behaviour that was not traced. |
| [I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479) | Server generation does not require a submitted invoice | Whether drafts are meant to be accepted by the endpoint is not stated. |

## GSTR-1: data, sections, books mapping, filing and logs

| Rule | Subject | Open question |
|---|---|---|
| [I-GSTR1-020](/kb/rules/i-gstr1-1/#i-gstr1-020) | Date the split of HSN sections | How a quarter label such as a three-month range would parse in this date construction was not established. |
| [I-GSTR1-053](/kb/rules/i-gstr1-1/#i-gstr1-053) | Partition quarter-end invoice rows | Whether setting aside the records not found in earlier filings is intended; no test of this path was found. |
| [I-GSTR1-116](/kb/rules/i-gstr1-1/#i-gstr1-116) | Select distinct filed sections | Which values can the portal send for a non-nil summary? |
| [I-GSTR1-143](/kb/rules/i-gstr1-2/#i-gstr1-143) | Resolve missing filing preference | Whether a later check prevents the login response from being used as a preference was not established; the code shows none in this method. |
| [I-GSTR1-184](/kb/rules/i-gstr1-2/#i-gstr1-184) | Suggest reverse-charge journal amounts | What result should a strict database return for mixed signs in an account group? |
| [I-GSTR1-277](/kb/rules/i-gstr1-3/#i-gstr1-277) | Filters carried into a category that has no filter fields | This follows from reading the code and was not run; whether the split HSN categories are meant to inherit filters is not stated. |
| [I-GSTR1-282](/kb/rules/i-gstr1-3/#i-gstr1-282) | A change in an earlier month of a quarter invalidates only that month | This follows from reading the code and was not run; no other invalidation of the closing month's log was found among the callers searched. |
| [I-GSTR1-295](/kb/rules/i-gstr1-3/#i-gstr1-295) | Section preference is stored unvalidated for the user | What the framework's JSON parser does with an empty string is outside the sources read. |
| [I-GSTR1-300](/kb/rules/i-gstr1-3/#i-gstr1-300) | Reconciliation styling persists in the running process | Not observed at run time; inferred from the class-level dictionaries. |
| [I-GSTR1-303](/kb/rules/i-gstr1-3/#i-gstr1-303) | Advance rows of one supply place share the first row header | Is losing a later row's delete marker intended? |
| [I-GSTR1-310](/kb/rules/i-gstr1-3/#i-gstr1-310) | File request for Invoice Management System downloads | Can the portal answer an IMS file request with a no-documents code? |
| [I-GSTR1-311](/kb/rules/i-gstr1-3/#i-gstr1-311) | A queued download that fails is polled again | Would any commit made during a failing download make the deletion persist? None was found in the API request path. |

## Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management

| Rule | Subject | Open question |
|---|---|---|
| [I-GSTR2-RECO-010](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-010) | Refresh or create an inward record | Which record the framework returns when the identity filters match several records is not established from the application code. |
| [I-GSTR2-RECO-016](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-016) | Find the predecessor of an amendment | Which record is returned when several predecessors qualify is not established from the application code. |
| [I-GSTR2-RECO-019](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-019) | Invalidate a changed recipient | Whether the warning is visible to anyone when the save runs in a background import is not established from the code. |
| [I-GSTR2-RECO-049](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-049) | Persist the 2B snapshot | Does every accepted empty statement include a document map, even if it has no categories? |
| [I-GSTR2-RECO-087](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-087) | Exclude failed invoices from acknowledgement | The shape of the portal error report for credit and debit notes is not shown in the code or tests read. |
| [I-GSTR2-RECO-119](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-119) | Install a manual match | Checks made by the callers before this routine are limited to those described in their own rules (see I-GSTR2-RECO-104 for the invoice management path). |
| [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146) | Consume the first qualifying pair | Which candidate wins when the database returns more than one valid match in an unspecified order? |
| [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146) | Consume the first qualifying pair | Whether a statement row without supplier GSTIN is stored as null or as empty text, which decides if it can meet a Bill of Entry candidate, is not established from the code. |
| [I-GSTR2-RECO-150](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-150) | Score approximate bill matches | Which installed RapidFuzz version and default scorer must a replacement emulate for borderline inputs? |
| [I-GSTR2-RECO-196](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-196) | Choose automatic company and date scope | Whether the settings form validates the month count elsewhere was not found in the lines cited. |
| [I-GSTR2-RECO-202](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-202) | Use supplied workbook summaries | This follows from the server copying the browser count into a percentage-formatted cell; it was not run. |
| [I-GSTR2-RECO-230](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-230) | Initialize interactive reduction review | How should different browsers present inconsistent numeric input limits on signed credit notes? |
| [I-GSTR2-RECO-269](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-269) | Lay out the side-by-side comparison | The template name collision was read from the code and not observed in a browser. |
| [I-GSTR2-RECO-270](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-270) | Credit note reductions entered with negative values are declared as nil | This follows from reading the browser and server code and was not observed by running it; whether zero is the intended outcome for credit notes is not stated. |
| [I-GSTR2-RECO-288](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-288) | Amended distributions from 2A keep no original document | Whether the portal sends original document fields for amended distributions in 2A is not shown in the code read. |
| [I-GSTR2-RECO-290](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-290) | Bulk recalculation does not filter out out-of-scope or unsubmitted books | Whether an out-of-scope document can be matched or linked in practice depends on the reconciliation queries, which this rule does not establish. |

## GSTR-3B, input service distribution, ITC-04, bill of entry and return export

| Rule | Subject | Open question |
|---|---|---|
| [I-GSTR3B-ISD-142](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-142) | Scope purchase detail matching | Can a purchase line with no item code ever be distributed? A database membership test against a null value matches nothing. |
| [I-GSTR3B-ISD-259](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-259) | Group receipts by both challans | Is the constant nature of work intended for every job? |
| [I-GSTR3B-ISD-375](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-375) | Style generated GST spreadsheets | The colour palette is applied by callers outside this module; which export uses which colour is not established here. |
| [I-GSTR3B-ISD-388](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-388) | Fill every duplicate tax row with the full head amount | It is not established whether this is intended. |

## GST reports

| Rule | Subject | Open question |
|---|---|---|
| [I-RPT-034](/kb/rules/i-rpt-1/#i-rpt-034) | Convert allocated advances | Which reference amount survives a multi-reference payment on the target database, and will strict grouping reject the query? |
| [I-RPT-060](/kb/rules/i-rpt-1/#i-rpt-060) | Offer job work export with omission warning | No document type called GST Job Work Stock Movement was found in the application sources, and the behaviour for a non-Administrator user was not executed or covered by a test that was read. |
| [I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108) | Sum HSN quantities and tax | Is ignoring inward cess intended, or should the inward query supply the combined cess key expected by the mapper? |
| [I-RPT-119](/kb/rules/i-rpt-1/#i-rpt-119) | Union master and address registrations | Should address registrations really require a name in both party masters when either uses naming series? |

## GST constants, custom fields, setup and shared utilities

| Rule | Subject | Open question |
|---|---|---|
| [I-CONST-SETUP-056](/kb/rules/i-const-setup-1/#i-const-setup-056) | Preserve tax abbreviations | Which other words does the external title library transform? |
| [I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099) | Group printed lines | What happens when a Stock Entry is passed to the breakup: the lookup of a type named Stock Entry Item was not run. |
| [I-CONST-SETUP-475](/kb/rules/i-const-setup-4/#i-const-setup-475) | Require registration for GST accounts | The Expense Claim handler is named `accounts_head_remove` although the rows it inspects are in taxes; removal events are named after the table field, so this handler may never fire on row removal. |
| [I-CONST-SETUP-505](/kb/rules/i-const-setup-5/#i-const-setup-505) | IRN cancellation details | How does the target dialog engine reconcile static and conditional remark requirements? |

## Income tax, audit trail, VAT and remaining India compliance modules

| Rule | Subject | Open question |
|---|---|---|
| [I-REST-037](/kb/rules/i-rest-1/#i-rest-037) | Base C-Form rights | Which deployed roles or overrides supply submission and cancellation rights? |
| [I-REST-039](/kb/rules/i-rest-1/#i-rest-039) | Constrain invoice choices | Does the state data control actually consume a link query? |
| [I-REST-042](/kb/rules/i-rest-1/#i-rest-042) | Check submitted invoice eligibility | Where are the required Sales Invoice columns `c_form_applicable` and `c_form_no` provisioned in this deployment? |
| [I-REST-045](/kb/rules/i-rest-1/#i-rest-045) | Sum child grand totals | The controller calls the database method `set`. Is it available at runtime in this framework version? |
| [I-REST-195](/kb/rules/i-rest-2/#i-rest-195) | Fetch and apply transaction tax fields | Which site-specific address priorities and category templates will the target GST service provide? |
| [I-REST-215](/kb/rules/i-rest-2/#i-rest-215) | Resolve party and provisional defaults | Which ERP party-account fallback wins with conflicting party and group defaults? |
| [I-REST-231](/kb/rules/i-rest-2/#i-rest-231) | Choose missing reconciliation document | What time window does each external tool apply to omitted dates? |
| [I-REST-251](/kb/rules/i-rest-3/#i-rest-251) | Consume and verify a payment order | How does the external provider settle the payment and ensure credits are applied once? |
| [I-REST-259](/kb/rules/i-rest-3/#i-rest-259) | Custom default rate removes the negative sign on sales reverse charge rows | Whether a later step corrects the sign of already created templates was not found in the creation path. |

## Framework document model: lifecycle, naming, mapping, rename and delete

| Rule | Subject | Open question |
|---|---|---|
| [F-MODEL-026](/kb/rules/f-model-1/#f-model-026) | Default fetched from a linked record | What the database lookup returns when no record name is found is not established by these lines. |
| [F-MODEL-027](/kb/rules/f-model-1/#f-model-027) | The legacy query builder is deprecated | Whether each behaviour here is identical in the newer query builder is not established by this chunk. |
| [F-MODEL-098](/kb/rules/f-model-1/#f-model-098) | Reload deletion of a type definition | If a reload finds that the definition cannot be loaded although the existence check passed, the later cache clearing is called on no document and would fail; whether this can occur was not established. |
| [F-MODEL-100](/kb/rules/f-model-1/#f-model-100) | Type definitions skip the document delete lifecycle | The DocType class defines an `after_delete` method, which this path does not call; no other caller was established. |
| [F-MODEL-116](/kb/rules/f-model-1/#f-model-116) | Dynamic links held in single settings records | The status is read from the single record's stored `docstatus` value; behaviour when no such value is stored could not be established. |
| [F-MODEL-148](/kb/rules/f-model-2/#f-model-148) | Files attached to an unsaved document are moved to its real name | The relinking helper relink_files was not examined line by line here. |
| [F-MODEL-290](/kb/rules/f-model-3/#f-model-290) | Stand-alone check of set-once fields against the database | No caller exists in the framework application; the set-once enforcement used on save is a separate rule. |
| [F-MODEL-294](/kb/rules/f-model-3/#f-model-294) | Python code fields must compile | Acceptance of incomplete code rests on standard-library behaviour not contained in the repository. |
| [F-MODEL-303](/kb/rules/f-model-3/#f-model-303) | Fields covered by a custom print layout | Whether ignoring the map for top-level documents is intended. |
| [F-MODEL-422](/kb/rules/f-model-4/#f-model-422) | Updating saved list settings on rename | Whether the missing wildcards are intended. |
| [F-MODEL-448](/kb/rules/f-model-4/#f-model-448) | Masking plucked query values | If one expression references several masked fields, which pattern is used depends on the iteration order of the references returned by `fields_`. |
| [F-MODEL-450](/kb/rules/f-model-4/#f-model-450) | Propagating a changed master value to linked records | Whether the database layer updates the modification timestamp of these rows depends on the `set_value` defaults outside the cited lines. |
| [F-MODEL-461](/kb/rules/f-model-4/#f-model-461) | Persisting cached user settings | Whether the data column accepts the empty value in the case above depends on the database schema. |

## Framework permissions, workflow, numeric helpers, trees and recurrence

| Rule | Subject | Open question |
|---|---|---|
| [F-PERM-FLOW-048](/kb/rules/f-perm-flow-1/#f-perm-flow-048) | Workflow Action: desk users may read and delete | The list filtering of actions per user is implemented in the controller, not in the definition. |
| [F-PERM-FLOW-098](/kb/rules/f-perm-flow-1/#f-perm-flow-098) | Workflow form: orphaned state table and navigation | The second removal handler is registered on the transition child type under the name `states_remove`; whether it ever fires for transition rows is not established from this file. |
| [F-PERM-FLOW-123](/kb/rules/f-perm-flow-2/#f-perm-flow-123) | Standard roles that are protected | How the list is applied is described by the rules for the `Role` controller, not by this constant. |
| [F-PERM-FLOW-170](/kb/rules/f-perm-flow-2/#f-perm-flow-170) | Role permission dialog: which rights are offered | Whether the form framework returns the value of a hidden check on save was not traced. |
| [F-PERM-FLOW-193](/kb/rules/f-perm-flow-2/#f-perm-flow-193) | List of document types that have enabled rules | No caller of this helper was found in the framework. |
| [F-PERM-FLOW-230](/kb/rules/f-perm-flow-2/#f-perm-flow-230) | Purging old deleted documents | Deleted Document is not in the default retention list, so it is purged only if an administrator registers it. |
| [F-PERM-FLOW-372](/kb/rules/f-perm-flow-4/#f-perm-flow-372) | Right to import records of a type | No server caller of this function was found in the searched sources; the client has its own list-based test. |
| [F-PERM-FLOW-395](/kb/rules/f-perm-flow-4/#f-perm-flow-395) | Removing a share | Whether passing an empty user would match the share with everyone depends on the database filter layer and was not established. |
| [F-PERM-FLOW-430](/kb/rules/f-perm-flow-4/#f-perm-flow-430) | Formatting a date for display | A zero date converts to nothing before formatting; what the formatting library then prints was not established. |
| [F-PERM-FLOW-497](/kb/rules/f-perm-flow-5/#f-perm-flow-497) | Markdown conversion | The exception class caught by the HTML to markdown helper is not known to exist on the current parser. |
| [F-PERM-FLOW-565](/kb/rules/f-perm-flow-5/#f-perm-flow-565) | Excluding the creator and collecting each user actions | Whether leaving `send_email_to_creator` out of the queried transition fields is intended. |

## Loan repayment, schedules and repayment reposting

| Rule | Subject | Open question |
|---|---|---|
| [L-REPAY-049](/kb/rules/l-repay-1/#l-repay-049) | Repayment form: applying calculated amounts | The `pending_charges` table is not among the fields of the repayment definition, so charge rows appear to be discarded. |
| [L-REPAY-138](/kb/rules/l-repay-2/#l-repay-138) | Writing off the small principal remainder | The saved value adds the remainder to the already increased amount, which looks like double counting. |
| [L-REPAY-187](/kb/rules/l-repay-2/#l-repay-187) | Previewing dues of a demand loan for a later date books an interest accrual | Whether the write is intended cannot be told from the code. |
| [L-REPAY-214](/kb/rules/l-repay-2/#l-repay-214) | Bulk batch: date window used for follow-up processing of a loan | Whether taking the minimum for the last date is intended. |
| [L-REPAY-218](/kb/rules/l-repay-2/#l-repay-218) | Repost document: fields, submitters and what it covers | No use of the ignore on-cancel amount update switch was found in the repost code. |
| [L-REPAY-255](/kb/rules/l-repay-3/#l-repay-255) | Row count assigned after an early-payment schedule is submitted | Whether anything later saves this in-memory value. |
| [L-REPAY-301](/kb/rules/l-repay-3/#l-repay-301) | Flat-rate installment amount | The code shown does not prevent a flat-rate schedule with a non-monthly frequency; whether that combination is intended is not established. |

## Loans, products, applications, disbursement and partners

| Rule | Subject | Open question |
|---|---|---|
| [L-LOAN-183](/kb/rules/l-loan-2/#l-loan-183) | Releasing the securities of one assignment | With neither a loan nor an assignment the code would fail on an undefined release. |
| [L-LOAN-188](/kb/rules/l-loan-2/#l-loan-188) | Refund journal entry | The construction of the journal entry is in the ERP payment helper and was not examined. |
| [L-LOAN-248](/kb/rules/l-loan-3/#l-loan-248) | Sandbox valuation of proposed pledges | A security without a current price would fail on the division or multiplication. |
| [L-LOAN-290](/kb/rules/l-loan-3/#l-loan-290) | Sales invoice for loan charges | Whether apply_charge with accounting enabled works at all. |
| [L-LOAN-309](/kb/rules/l-loan-3/#l-loan-309) | Default accounts of a charge type | Without an Item Default row for the company the call would fail. |

## Interest accrual, demands, restructuring, write-off and classification

| Rule | Subject | Open question |
|---|---|---|
| [L-ACCRUAL-001](/kb/rules/l-accrual-1/#l-accrual-001) | Days Past Due Log: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default, which is not shown in this package. |
| [L-ACCRUAL-004](/kb/rules/l-accrual-1/#l-accrual-004) | Loan Accrual Repost: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-009](/kb/rules/l-accrual-1/#l-accrual-009) | Loan Adjustment: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-026](/kb/rules/l-accrual-1/#l-accrual-026) | Loan Demand: loan, party and company links | The effect of the fetch path consisting of a single dot on the disbursement field depends on the framework and was not established. |
| [L-ACCRUAL-036](/kb/rules/l-accrual-1/#l-accrual-036) | Loan Interest Accrual: period, rate and amounts | The effect of a fetch path with no linked field on the rate field depends on the framework and was not established. |
| [L-ACCRUAL-038](/kb/rules/l-accrual-1/#l-accrual-038) | Loan NPA Log: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-052](/kb/rules/l-accrual-1/#l-accrual-052) | Loan Restructure Limit Log: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-065](/kb/rules/l-accrual-1/#l-accrual-065) | Process Loan Accounting: scope and dates | The choice of posting date is made by the server code; this definition only states the intent in the field description. |
| [L-ACCRUAL-072](/kb/rules/l-accrual-1/#l-accrual-072) | Process Loan Demand: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-078](/kb/rules/l-accrual-1/#l-accrual-078) | Process Loan Restructure Limit: record type, naming and lifecycle flags | The definition sets no naming rule, so record names follow the framework default. |
| [L-ACCRUAL-079](/kb/rules/l-accrual-1/#l-accrual-079) | Process Loan Restructure Limit: permissions by role | Whether a site adds the submit permission through customisation cannot be seen from this definition. |
| [L-ACCRUAL-102](/kb/rules/l-accrual-1/#l-accrual-102) | Process run forms: disbursement picker and loan back-fill | Which value the lookup returns when the disbursement is cleared was not established from this code. |
| [L-ACCRUAL-103](/kb/rules/l-accrual-1/#l-accrual-103) | Security shortfall run: update time defaults to now | Whether the framework marks a submitted record as changed by this assignment was not established. |
| [L-ACCRUAL-116](/kb/rules/l-accrual-1/#l-accrual-116) | Accounting dimensions on accrual and demand records | How the dimension values are then copied to ledger entries is decided outside this list. |
| [L-ACCRUAL-117](/kb/rules/l-accrual-1/#l-accrual-117) | Audit trail requirement for ledger-posting loan documents | What the audit trail records and how it is enforced is decided by the ERP outside this repository. |
| [L-ACCRUAL-121](/kb/rules/l-accrual-2/#l-accrual-121) | Repost repairs unbalanced ledger of cancelled accruals on written-off or settled loans | How the debit and credit comparison behaves when the account has no rows depends on the framework returning two empty sums, which compare as equal. |
| [L-ACCRUAL-129](/kb/rules/l-accrual-2/#l-accrual-129) | No balance adjustment while a restructure is pending | When `reference_name` is empty, the result of the not-equal filter against an empty value is decided by the framework query builder; the intent appears to be that any initiated restructure blocks. |
| [L-ACCRUAL-140](/kb/rules/l-accrual-2/#l-accrual-140) | Demands that produce no ledger lines | Whether skipping reversal for written-off loans is intended cannot be established from the code. |
| [L-ACCRUAL-161](/kb/rules/l-accrual-2/#l-accrual-161) | Overlapping normal interest accruals are refused | When the new entry has no `loan_disbursement`, the equality filter against an empty value is rendered by the query builder library; if it becomes an equals-null comparison the check never matches such entries. The demand loan path starts each period on the previous posting date, which would otherwise always overlap, so the check appears to be inactive for them. |
| [L-ACCRUAL-172](/kb/rules/l-accrual-2/#l-accrual-172) | Projecting interest of a demand loan books a real accrual | Whether writing an accrual from a read-style amounts enquiry is intended cannot be established; the code has no guard against it. |
| [L-ACCRUAL-173](/kb/rules/l-accrual-2/#l-accrual-173) | Accrual period end dates by frequency | Which weekday starts a week comes from the framework setting used by the week helper. |
| [L-ACCRUAL-193](/kb/rules/l-accrual-2/#l-accrual-193) | Last accrual date without a schedule: disbursement and moratorium adjustments | When no qualifying disbursement exists, the day arithmetic is applied to an empty date and its result depends on the framework date helper. |
| [L-ACCRUAL-207](/kb/rules/l-accrual-2/#l-accrual-207) | Period end dates from installments, maturity, daily start and freeze date | A schedule without a maturity date is compared with an empty date here; the outcome depends on the framework date helper. |
| [L-ACCRUAL-216](/kb/rules/l-accrual-2/#l-accrual-216) | Security deposit set off against overdues in a Normal Restructure | Whether the penalty part of the deposit should reduce the penalty balance is not settled by the code. |
| [L-ACCRUAL-238](/kb/rules/l-accrual-2/#l-accrual-238) | Effects of approving a restructure | Whether the gate on unaccrued interest is intentional is not evident. |
| [L-ACCRUAL-249](/kb/rules/l-accrual-3/#l-accrual-249) | Restoring the previous schedule after cancel | The status of the chosen schedule is not checked, so a Rejected schedule with a later posting date would be picked. |
| [L-ACCRUAL-251](/kb/rules/l-accrual-3/#l-accrual-251) | Restructure approval gate for waivers, capitalisation and adjustments | Whether skipping all the waivers when there is no unaccrued interest is intended. |
| [L-ACCRUAL-258](/kb/rules/l-accrual-3/#l-accrual-258) | Default principal adjustment from overdue principal | Whether the assigned value is persisted depends on later code outside these lines. |
| [L-ACCRUAL-260](/kb/rules/l-accrual-3/#l-accrual-260) | Sales invoice for post restructure charges and their capitalisation | A non-customer applicant leaves the invoice without a customer; whether the invoice then fails validation is decided by the framework. |
| [L-ACCRUAL-264](/kb/rules/l-accrual-3/#l-accrual-264) | Cancelling a restructure cancels its linked repayments | Cancelling a draft or cancelled repayment would be refused by the framework; whether such rows can exist was not established. |
| [L-ACCRUAL-290](/kb/rules/l-accrual-3/#l-accrual-290) | Cancel path for salary-repaid employee loan | What the framework does when the record name passed is empty was not established. |
| [L-ACCRUAL-320](/kb/rules/l-accrual-3/#l-accrual-320) | Default period start of a consolidation voucher | A later run detects pending documents from the company start date but the voucher gathers from this period start; documents between the two would stay pending. |
| [L-ACCRUAL-349](/kb/rules/l-accrual-3/#l-accrual-349) | Demand run generates term and demand loan dues | The selection and calculation inside the two generators belong to the Loan Demand rules. |
| [L-ACCRUAL-357](/kb/rules/l-accrual-3/#l-accrual-357) | Bulk interest rate change | No DocType definition file for Process Loan Interest Change exists in this version, so whether the handler is reachable could not be established. |
| [L-ACCRUAL-367](/kb/rules/l-accrual-4/#l-accrual-367) | Submitting a shortfall run checks all secured loans | Whether the loan and borrower fields are meant to restrict the check. |

## Loan security, collateral, origination, integrations and reports (part 1)

| Rule | Subject | Open question |
|---|---|---|
| [L-REST-1-305](/kb/rules/l-rest-1-3/#l-rest-1-305) | Booking capability for a sanctioned loan | The loan maximum amount is increased again by the available value on each such update. |

## Loan security, collateral, origination, integrations and reports (part 2)

| Rule | Subject | Open question |
|---|---|---|
| [L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232) | Partner share of loan charges | How these rows are reversed on invoice cancel depends on the Sales Invoice cancellation code outside this function. |

## Payment gateway integrations

| Rule | Subject | Open question |
|---|---|---|
| [P-GATEWAYS-063](/kb/rules/p-gateways-1/#p-gateways-063) | Manual account balance enquiry | Which record attributes end up in the logged `doc_details` depends on the framework object. |
| [P-GATEWAYS-109](/kb/rules/p-gateways-1/#p-gateways-109) | Webhook secrets are gathered from all accounts and cached | No automatic caller of the cache clearing function was found in the package, so a changed secret may not take effect until the cache is cleared. |
| [P-GATEWAYS-110](/kb/rules/p-gateways-1/#p-gateways-110) | Webhook secret cache clearing | No caller was found in the package. |
| [P-GATEWAYS-117](/kb/rules/p-gateways-1/#p-gateways-117) | A valid existing mandate is charged instead of sending a payment link | The stored type of the transaction date at the moment of submission decides whether the date comparison succeeds. |
| [P-GATEWAYS-157](/kb/rules/p-gateways-2/#p-gateways-157) | Paymob payment key and iframe address | The order identifier sent here is the caller value; no Paymob order is created by this path and no Integration Request is written, so the callback may not find a record. |
| [P-GATEWAYS-159](/kb/rules/p-gateways-2/#p-gateways-159) | Paymob order request is logged and prepared | Who calls this method in an installation is not shown by the package. |
| [P-GATEWAYS-177](/kb/rules/p-gateways-2/#p-gateways-177) | The Paymob controller has no currency check and registers no Payment Gateway | Whether an application outside these sources adds the missing method or gateway record. |
| [P-GATEWAYS-212](/kb/rules/p-gateways-2/#p-gateways-212) | PayPal notification is handed to apps | No app in the available sources was seen registering this hook. |
| [P-GATEWAYS-262](/kb/rules/p-gateways-3/#p-gateways-262) | Stripe checkout page context | No `payment_plan` field on ERPNext Payment Request and no Payment Plan document type was found in the available sources, so for an ERPNext subscription reference this lookup appears likely to fail. |
| [P-GATEWAYS-268](/kb/rules/p-gateways-3/#p-gateways-268) | Generic checkout URL endpoint | No caller was found in the available sources. |
