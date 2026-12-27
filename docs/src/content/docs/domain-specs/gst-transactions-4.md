---
title: "GST on transactions (part 4: further requirements for setup, movements, payments and portal hand-off)"
description: "Further requirements for master data defaults, form-side derivations, goods movements, imports, advance matching and e-document hand-off."
sidebar:
  order: 83
---

This part completes the earlier parts for gst on transactions: validation, tax determination, ineligible credit and overrides. It continues [part 1](/domain-specs/gst-transactions/), [part 2](/domain-specs/gst-transactions-2/) and [part 3](/domain-specs/gst-transactions-3/); terms, records and lifecycles are in part 1. All requirements here are [India]. Where a behaviour lives only in a screen of the source, the requirement says so, so that the new system can decide whether the server must do it too.

## 4. Requirements (further)

### Master data and setup

#### GST-R-201 Primary address created with a new party [India]
When a new party is saved with a first address line, the system must create an address linked to the party, titled with the party name, and record it as the party's primary address. Without a first line no address is created. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))

- Copy both address lines, city, state, postal code, country, GSTIN, GST category and the primary and shipping flags. Store the new address and its rendered text on the party. The text is rendered with the country's address template, else the default template. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))
- The quick-entry form passes its first address line under this trigger before saving the party. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))
- Refusals: no address template at all; a template syntax error; any address check of GST-R-005; missing permission to create addresses. Any of these stops creation of the party. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))
- The source writes the two primary-address values straight to the stored party after insert, without validating the party again. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))
- Architecture-neutral requirement: party and address must be created in one atomic step, because an address failure stops the party. ([I-TXN-008](/kb/rules/i-txn-1/#i-txn-008))

#### GST-R-202 Classification code carried into item creation [India]
When an item is created from a source record that holds a classification code, the system must give the new item that code before the classification check runs. ([I-TXN-028](/kb/rules/i-txn-1/#i-txn-028), [I-TXN-029](/kb/rules/i-txn-1/#i-txn-029))

- A blank or absent code on the source changes nothing. ([I-TXN-028](/kb/rules/i-txn-1/#i-txn-028))
- A pending code overwrites the item's own code and is then discarded. With no pending code the item keeps its value. ([I-TXN-029](/kb/rules/i-txn-1/#i-txn-029))
- Design decision: tie the pending code to the one item being created from that source. The source keeps it for the whole request, so the next item validated receives it, whether or not it came from that record. ([I-TXN-028](/kb/rules/i-txn-1/#i-txn-028), [I-TXN-029](/kb/rules/i-txn-1/#i-txn-029))

#### GST-R-203 Filling item tax template rates on the form [India]
When the user changes the GST rate of a tax template, the form must recompute every account row. ([I-TXN-305](/kb/rules/i-txn-3/#i-txn-305), [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472))

| Case | Row rate ([I-TXN-305](/kb/rules/i-txn-3/#i-txn-305)) |
|---|---|
| New rate is 0 | 0 on every row, including non-GST accounts |
| Intrastate account | half the rate, not rounded |
| Interstate account | the full rate |
| Any other account | unchanged |

- For an account in the negative-rate list the rate is negated first and then halved or kept as above, so an intrastate reverse charge account gets minus half the rate. ([I-TXN-305](/kb/rules/i-txn-3/#i-txn-305), [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472))

- For a saved template whose treatment is not Non-GST, the form lists the company GST accounts that have no row. A fill action removes rows without an account and adds one row per missing account with its computed rate. A missing account that is neither intrastate nor interstate (a cess account) is added with an empty rate when the template rate is not 0. ([I-TXN-305](/kb/rules/i-txn-3/#i-txn-305))
- The save-time check of GST-R-012 still applies. ([I-TXN-033](/kb/rules/i-txn-1/#i-txn-033))

#### GST-R-204 Copying classification tax rows to an item on the form [India]
When the classification code of an item with an empty tax table is changed, the system must add one item tax row per tax row of the code. The item quick entry also takes the code from the chosen item group. ([I-TXN-306](/kb/rules/i-txn-3/#i-txn-306))

- The source form copies only template, tax category and valid-from date. It drops the minimum and maximum net rates, and the server default then skips the item because its table is no longer empty. ([I-TXN-306](/kb/rules/i-txn-3/#i-txn-306), [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031))
- Design decision: copy the rate ranges too, so that an item filled on a form and an item filled by the server behave the same. ([I-TXN-306](/kb/rules/i-txn-3/#i-txn-306), [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031))

#### GST-R-205 Keeping saved company and template selections valid [India]
The system must not leave saved selections pointing at a removed or renamed record. ([I-TXN-016](/kb/rules/i-txn-1/#i-txn-016), [I-TXN-035](/kb/rules/i-txn-1/#i-txn-035))

- Deleting an Indian company must blank the company and company GSTIN saved on the invoice management, GST return export, GSTR-1 and purchase reconciliation tools where they hold that company. Other saved selections stay. ([I-TXN-016](/kb/rules/i-txn-1/#i-txn-016))
- Renaming the email template that is the default of the purchase reconciliation tool must change the stored default to the new name; deleting it must clear the default. ([I-TXN-035](/kb/rules/i-txn-1/#i-txn-035))

#### GST-R-206 Prefilling the transporter identifier [India]
On the supplier form, for a supplier marked as a transporter with an empty transporter identifier, the system must copy the GSTIN into the identifier once the GSTIN has at least 15 characters. A changed identifier is checked on the server when it has exactly 15 characters. The save rules of GST-R-006 still apply. ([I-TXN-329](/kb/rules/i-txn-3/#i-txn-329), [I-TXN-013](/kb/rules/i-txn-1/#i-txn-013), [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014))

#### GST-R-207 Filling a new party from a GSTIN in quick entry [India]
The quick-entry dialog for a party must use a typed GSTIN to fill the dialog. ([I-TXN-312](/kb/rules/i-txn-3/#i-txn-312))

1. For a customer or supplier, set the party type from the sixth GSTIN character: F is Partnership, C is Company, anything else Individual. ([I-TXN-312](/kb/rules/i-txn-3/#i-txn-312))
2. When API access and party autofill are on, sandbox mode is off and the GSTIN has 15 characters, look it up and fill category, business name (as party name or address title) and permanent address. Other addresses can be picked by postal code. ([I-TXN-312](/kb/rules/i-txn-3/#i-txn-312))
3. Otherwise derive the state from the GSTIN and infer the category locally. ([I-TXN-312](/kb/rules/i-txn-3/#i-txn-312))

- The sixth GSTIN character is the fourth PAN character used in GST-R-004. ([I-TXN-312](/kb/rules/i-txn-3/#i-txn-312), [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461))

#### GST-R-208 Party category from registration data [India]
When autofill conditions hold (GST-R-003), the system must take the category for a GSTIN from registration data in this order. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300), [I-TXN-002](/kb/rules/i-txn-1/#i-txn-002))

1. Reuse the stored result of a completed public lookup for that GSTIN whose record was modified strictly after the archive cutoff (archive days, default 7; a false value turns reuse off). The source sets no order among several such records. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300))
2. If there is no record, or its output is missing or unreadable, fetch fresh data unless a server failure is cached. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300))
3. After a successful fresh fetch, queue a background update of the registration record with GSTIN, status, legal and trade names (empty text when absent) and registration and cancellation dates, read day first; an unreadable date is not an error. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300))
4. A failed request is logged and not shown; a server error is cached for 60 seconds; the category is inferred locally. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300))

| Portal taxpayer type ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300)) | Category |
|---|---|
| Regular | Registered Regular |
| Composition | Registered Composition |
| Input service distributor, deductor, electronic collector | the category of the same kind |
| Both SEZ variants | SEZ |
| UN bodies and foreign missions | UIN Holders |
| Non-resident online service provider | Overseas |
| URP | Unregistered |
| Unknown | inferred locally (GST-R-003) |

- A looked-up `URP` gives Unregistered, which the compatibility check of GST-R-003 then refuses on save because a GSTIN is present. ([I-TXN-002](/kb/rules/i-txn-1/#i-txn-002))
- Part 2 says an unknown portal type gives a blank category in the general party lookup (GST-R-063). This category path falls back to local inference instead. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300), [I-EINV-EWB-159](/kb/rules/i-einv-ewb-2/#i-einv-ewb-159))

#### GST-R-209 Saving a refreshed registration status [India]
A queued registration refresh (not run during data import) must fetch the data, store it and then run the status check of GST-R-007. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))

1. Check the GSTIN format first. During a cached server failure, skip the fetch. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))
2. With e-invoicing enabled, use the registration of the first combined e-way bill and e-invoice credential and request the e-invoice registration status, including blocking information. With no such credential use the public lookup. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))
3. A missing reply changes nothing. Otherwise update the record of that GSTIN, or create it, without a user permission check. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))
4. Run the validation for the transaction date, else the posting date, without raising errors. Dates returned by the invoice portal are not read day first. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))

- A fetch failure is logged, its message cleared, and a server error cached for 60 seconds. ([I-TXN-267](/kb/rules/i-txn-3/#i-txn-267))

#### GST-R-210 Content of the default tax templates [India]
The default setup of GST-R-009 must create the following. The content shown is that before the rate adjustment of GST-R-009, which is applied before import. ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258), [I-TXN-259](/kb/rules/i-txn-3/#i-txn-259))

| Set | Content |
|---|---|
| Tax categories | In-State and Out-State, each ordinary and Reverse Charge (four); Registered Composition as a separate category that is not a default ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258)) |
| Local transaction templates | output: state then central tax; input: central then state tax; 9 percent each ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258)) |
| Interstate transaction templates | integrated tax at 18 percent ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258)) |
| Reverse charge templates | the same rows plus matching reverse charge rows in the same order: negative on sales, positive with Deduct on purchases ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258)) |
| Item tax templates | Taxable at 18, 5, 12 and 28 percent; Nil-Rated, Exempted and Non-GST at 0 ([I-TXN-259](/kb/rules/i-txn-3/#i-txn-259)) |

- Each item tax template holds state, central and integrated accounts, in that order, for output, output reverse charge, output refund, input and input reverse charge. Local accounts carry half the rate and integrated the full rate; output reverse charge and output refund are negated. ([I-TXN-259](/kb/rules/i-txn-3/#i-txn-259))
- The company's chosen rate adjusts sales and purchase templates only, not item tax templates. ([I-TXN-259](/kb/rules/i-txn-3/#i-txn-259))
- Ordinary input accounts and output refund accounts are assets; all other groups are liabilities. ([I-TXN-258](/kb/rules/i-txn-3/#i-txn-258), [I-TXN-259](/kb/rules/i-txn-3/#i-txn-259))

#### GST-R-211 Importing the default records and resolving accounts [India]
The setup must add only what is missing and resolve each account named in a template. ([I-TXN-260](/kb/rules/i-txn-3/#i-txn-260), [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288))

- Use the setup data of the company's chart of accounts, or of the source company's chart, with a generic fallback. Create missing tax categories by title, then sales, purchase and item tax templates. A template is skipped when the company already has one with the same title and type, disabled ones included. ([I-TXN-260](/kb/rules/i-txn-3/#i-txn-260))
- Transaction rows default to category Total, On Net Total, the company cost centre and Add on purchases. A row with an embedded account and no description gets one from the label and rate. Only absent row values are filled. An embedded account's rate applies unless the row states one. ([I-TXN-260](/kb/rules/i-txn-3/#i-txn-260))
- Account resolution: root defaults to Liability; reuse the first account of the company and root with the same name or number. Otherwise find a company group of type Tax under the root, else Duties and Taxes (liabilities) or Tax Assets; else create a Tax group under the first top-level balance sheet group of that root. Then create a ledger account of type Tax under it. ([I-TXN-261](/kb/rules/i-txn-3/#i-txn-261))
- Company account registration looks up accounts by company and twelve labels, with no filter for disabled or group accounts. When a label repeats, the last record returned wins; the default order is creation ascending. ([I-TXN-288](/kb/rules/i-txn-3/#i-txn-288))
- The template and account inserts skip validation, permission, link and duplicate checks; sales and purchase templates and new ledger accounts also skip mandatory-field checks. Design decision: reuse only an enabled ledger account, and fail with a message when the root has no group; the source may reuse a group or disabled account and can fail on a missing root. ([I-TXN-261](/kb/rules/i-txn-3/#i-txn-261), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288))

### Transaction validation and derivation

#### GST-R-212 Missing mandatory GST values [India]
Where the system requires one or several GST values, it must check them in the given order and stop at the first empty one. ([I-TXN-053](/kb/rules/i-txn-1/#i-txn-053))

- Refusal: a mandatory-value error naming the field and the caller's reason, or saying that GST requires it. ([I-TXN-053](/kb/rules/i-txn-1/#i-txn-053))
- When the document is saved with mandatory checks ignored, or the caller turns errors off, the check returns a failure result instead of refusing, and the caller stops further checks. ([I-TXN-053](/kb/rules/i-txn-1/#i-txn-053), [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))

#### GST-R-213 Which fields are the company side and the party side [India]
The system must pick the company registration, party registration, party address and party category by document type and direction. ([I-TXN-079](/kb/rules/i-txn-1/#i-txn-079))

| Document | Company GSTIN | Party GSTIN, address, category |
|---|---|---|
| Sales documents, payment entry | company GSTIN | billing address GSTIN, customer address, category |
| Purchases, subcontracting order and receipt | company GSTIN | supplier GSTIN, supplier address, category |
| Return stock entry; asset movement for Receipt | bill-to GSTIN | bill-from GSTIN, address, category |
| Every other stock entry and asset movement, and a request with no party details | bill-from GSTIN | bill-to GSTIN, address, category |

#### GST-R-214 Accepted place of supply values [India]
A place of supply must equal, character for character, one code-and-name label of the state list in GST-R-005, leading zero included, plus 96-Other Countries and 97-Other Territory. ([I-TXN-290](/kb/rules/i-txn-3/#i-txn-290))

- Checked on an active transaction that already has a value, and again on a submitted document when its party address or place changes. Refusal: unknown value. ([I-TXN-290](/kb/rules/i-txn-3/#i-txn-290))
- An empty value on a new validation is not refused; it is derived. On the after-submit check an empty value is refused. ([I-TXN-290](/kb/rules/i-txn-3/#i-txn-290))

#### GST-R-215 Order of sales invoice checks [India]
After the shared checks succeed, a sales invoice must be checked in this order: document number and note flags; e-invoice fields and status; distinct classification code and unit combinations; port details; advance allocation; e-way bill status. A stop in the shared checks skips all of these. ([I-TXN-181](/kb/rules/i-txn-2/#i-txn-181))

- Refusal: an invoice marked both as a return and as a debit note. The user must choose one. ([I-TXN-181](/kb/rules/i-txn-2/#i-txn-181))

#### GST-R-216 Export port on delivery notes and sales [India]
An overseas delivery or sale that passed the shared checks, needs an e-way bill and has no port address must get a notice that the port is needed. The notice does not block saving. ([I-TXN-184](/kb/rules/i-txn-2/#i-txn-184))

- No notice when the linked shipping address is in India. ([I-TXN-184](/kb/rules/i-txn-2/#i-txn-184))
- A delivery note runs the shared checks and, only if GST handling applies, the port notice; the invoice-only checks of GST-R-215 are not run. ([I-TXN-304](/kb/rules/i-txn-3/#i-txn-304))
- The delivery form offers only Indian addresses as port, and warns after saving when an e-way bill applies and there is no customer address. ([I-TXN-304](/kb/rules/i-txn-3/#i-txn-304))
- The sales form also offers only Indian addresses as port, and limits the e-way bill status choice to Pending, Not Applicable and the value the invoice already holds. ([I-TXN-323](/kb/rules/i-txn-3/#i-txn-323))
- Design decision: enforce the Indian-port and status limits on the server; the rules show them as form limits. ([I-TXN-304](/kb/rules/i-txn-3/#i-txn-304), [I-TXN-323](/kb/rules/i-txn-3/#i-txn-323))

#### GST-R-217 Re-deriving GST details while editing [India]
When a GST-relevant input changes, the system must re-derive the GST details and apply them to the draft. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))

| Trigger ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328)) | Documents |
|---|---|
| tax category, company GSTIN, place of supply, reverse charge, out-of-scope flag | all |
| customer address, shipping address, export-with-tax | sales |
| bill-from and bill-to address | stock entry |
| bill-from, bill-to, ship-to address and purpose | asset movement |
| supplier GSTIN | subcontracting order and receipt |
| supplier address | other types |

- Run only when a company is set and, except on asset movements and non-return material transfer or issue, a party is selected. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))
- Ask for a new place of supply when the change was to company GSTIN, bill-to, ship-to, customer, shipping or supplier address. A change of place of supply, bill-from, bill-to or ship-to address that the system's own reply caused does not trigger again. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))
- Changes made while a request is pending are combined into one. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))
- On a submitted document apply only category, place of supply, billing GSTIN and supplier GSTIN. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))
- Design decision: the server must receive the bill-from and bill-to categories for movements. The source form sends only the general category, although the server reads the other two to decide interstate status and source state. ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328))

#### GST-R-218 Customer details and addresses on a payment [India]
On a payment from or to a customer the system must refresh GST details when the party or customer address changes. ([I-TXN-314](/kb/rules/i-txn-3/#i-txn-314), [I-TXN-315](/kb/rules/i-txn-3/#i-txn-315))

- A party change sets the address to the customer's default and forces a new place of supply. A later address change also derives the place of supply again, because no existing value is passed. ([I-TXN-314](/kb/rules/i-txn-3/#i-txn-314))
- A payment is treated as a sales lookup that returns before any tax template or tax row is chosen. Nothing is returned when no company registration is passed and the company is not GST-registered in India. ([I-TXN-314](/kb/rules/i-txn-3/#i-txn-314))
- On a submitted payment only the fields that may change after submission are written. ([I-TXN-314](/kb/rules/i-txn-3/#i-txn-314))
- Changing the company sets the company address to its default. The customer address choice holds only addresses of the chosen party; opening it without a party is refused. ([I-TXN-315](/kb/rules/i-txn-3/#i-txn-315))

#### GST-R-219 Company GSTIN on a journal entry [India]
The journal entry form must require a company GSTIN exactly when some row uses a company GST account. ([I-TXN-308](/kb/rules/i-txn-3/#i-txn-308))

- Choices are the company's GSTINs, on a draft and on a submitted entry where the field may still be edited. On a new record and on a company change keep a current value that is among the choices; else take the only choice; else clear it. ([I-TXN-308](/kb/rules/i-txn-3/#i-txn-308))
- The server rules for this are in GST-R-008. ([I-TXN-308](/kb/rules/i-txn-3/#i-txn-308))

### Tax calculation support

#### GST-R-220 Rebuilding taxable values [India]
The system must rebuild line taxable values (GST-R-027) only for supplier quotation, purchase order, purchase receipt, purchase invoice, quotation, sales order, delivery note, sales invoice and POS invoice. Other types keep their line values. ([I-TXN-275](/kb/rules/i-txn-3/#i-txn-275))

- Start with charges, allocations and withholding at zero and equal weighting off, even when there are no taxes. ([I-TXN-275](/kb/rules/i-txn-3/#i-txn-275))
- During validation the rebuild runs before the fixed-amount check of GST-R-027; on a submitted order or quotation line update it runs afterwards. ([I-TXN-275](/kb/rules/i-txn-3/#i-txn-275))
- Previous-total reference: convert the reference of the selected GST row to a whole number (truncating a decimal toward zero; 0 if missing or unreadable) and subtract one. This is the list position. Position -1 (reference 0) therefore selects the last row, and other negative positions count from the end. ([I-TXN-276](/kb/rules/i-txn-3/#i-txn-276))
- A position outside the list fails with no business message. Having no qualifying row is different: with GST rows, charges stay zero. ([I-TXN-276](/kb/rules/i-txn-3/#i-txn-276))
- Design decision: refuse a missing, zero or out-of-range reference with a message naming the row. ([I-TXN-276](/kb/rules/i-txn-3/#i-txn-276))

#### GST-R-221 Numeric conversion and the other rounding methods [India]
Besides the legacy banker method of part 3, the system must apply the configured commercial or banker method as follows. Zero is returned unchanged in both. ([I-TXN-237](/kb/rules/i-txn-2/#i-txn-237), [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289))

| Method | Procedure ([I-TXN-237](/kb/rules/i-txn-2/#i-txn-237)) |
|---|---|
| Commercial | move the value by one floating-point step away from zero, then round natively. For finite values whose step is at least a quarter of the rounding step, round the exact value half up in decimal arithmetic instead |
| Banker | scale the magnitude, round to 12 places, take the even neighbour for near halves (within epsilon, when epsilon is below one half), else the nearest integer; rescale and restore the sign. Epsilon = 2 to the power (binary logarithm of the scaled magnitude minus 52) |

- Ordinary number conversion removes commas, turns empty or unreadable values into 0, rounds only when a precision is given and raises an error for an unknown method. ([I-TXN-289](/kb/rules/i-txn-3/#i-txn-289))
- Architecture-neutral requirement: use exact decimal arithmetic with a defined half rule and keep these results for amounts that must match. ([I-TXN-237](/kb/rules/i-txn-2/#i-txn-237))

#### GST-R-222 Rates from item tax templates, per account [India]
When rates are refreshed, the system must take each line's account rate from its item tax template. ([I-TXN-227](/kb/rules/i-txn-2/#i-txn-227))

1. Collect the distinct templates and tax accounts. With no account, stop and change nothing; with no template, the override set is empty. ([I-TXN-227](/kb/rules/i-txn-2/#i-txn-227))
2. Read the template detail rows that match both sets and index them by template and account. A later duplicate wins. The source default order is creation descending. ([I-TXN-227](/kb/rules/i-txn-2/#i-txn-227), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301))

- This runs on movement validation (even when GST checks are bypassed), on a bill of entry before validation after its template check, and on an explicit refresh. ([I-TXN-227](/kb/rules/i-txn-2/#i-txn-227))
- An explicit refresh works on assets (asset movement) or items, optionally narrowed to one line or one tax row, changes the document in the reply and saves nothing. A tax row name that matches nothing changes nothing. ([I-TXN-226](/kb/rules/i-txn-2/#i-txn-226))
- The form asks for it only when tax rows exist: for one line when its template is set, for one tax row when its account changes or its charge type changes to other than Actual, and for all after a tax template is loaded. ([I-TXN-226](/kb/rules/i-txn-2/#i-txn-226))
- Design decision: the refresh must check permission and use stored records. The source trusts the document sent by the browser and lets any signed-in user read a template's rates. ([I-TXN-226](/kb/rules/i-txn-2/#i-txn-226))

#### GST-R-223 Expanding per-line rate maps on movement and import documents [India]
Movement documents and bills of entry hold, on each tax row, a map of rates per item. The system must expand the map into one record per item, tax row and rate before computing amounts. ([I-TXN-233](/kb/rules/i-txn-2/#i-txn-233), [I-TXN-234](/kb/rules/i-txn-2/#i-txn-234))

- Live calculation: set line treatments first; clear the earlier temporary details; expand every typed row, finding the line by item name with no fallback and skipping names not found; where names repeat, the last line is used. Then compute treatment and amounts as in GST-R-025 to GST-R-028, using the tax row's own tax amount as the row total. On a bill of entry this runs after its invoice and tax checks and the reconciliation reset. ([I-TXN-233](/kb/rules/i-txn-2/#i-txn-233))
- Bulk reconstruction: keep unresolved names (the later join discards them), use the same tax amount and the allocation of GST-R-029. ([I-TXN-234](/kb/rules/i-txn-2/#i-txn-234))

#### GST-R-224 Order of totals on movement documents [India]
On movement and subcontracting documents the system must refresh, in this order: rates, additional values, taxable values, tax amounts, base grand total. ([I-TXN-225](/kb/rules/i-txn-2/#i-txn-225), [I-TXN-222](/kb/rules/i-txn-2/#i-txn-222))

- The line amount of an asset movement is read from taxable value. A default applies only when a mapped field is absent; a present but empty value stays empty. ([I-TXN-225](/kb/rules/i-txn-2/#i-txn-225))
- On a stock entry set the additional taxable value of every line to 0 first. Recompute it only for Subcontracting Delivery (GST-R-225) and Return Raw Material to Customer (GST-R-226). This runs on every validation, even when GST checks are bypassed or e-way bills are off. ([I-TXN-222](/kb/rules/i-txn-2/#i-txn-222))
- The source never reads the mapped total taxable field in this step. ([I-TXN-225](/kb/rules/i-txn-2/#i-txn-225))

#### GST-R-225 Customer-supplied material consumed in delivered goods [India]
On a stock entry for Subcontracting Delivery the system must add the value of customer-supplied materials consumed to each delivered line's additional taxable value. Taxable value is amount plus this addition. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))

1. Take the distinct inward-order line links of the entry lines; stop if none. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
2. From the customer-supplied received-material rows of the inward order for those links, sum rate x consumed quantity per link; stop if there are no rows. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
3. Read the produced quantity of each order line. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
4. Addition = round(material cost / produced quantity x the line's transfer quantity), at the field's precision. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))

- Lines without a link, secondary items with no customer material and zero consumption get 0 silently. A non-zero cost with nothing produced gives 0 and one warning listing those rows. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
- Several delivery lines of one finished good each get a share in proportion to their quantity. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
- Example: material cost 1,000.00, produced 8, delivered 2 gives an addition of 250.00. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))
- The source does not filter the reads by document status. Design decision: count only posted records. ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223))

#### GST-R-226 Declared value of returned customer material [India]
On a stock entry for Return Raw Material to Customer the system must value each line linked to a customer-supplied received-material row at the order row's declared rate. ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224))

- Addition = round(rate x transfer quantity - line amount), at the field's precision. It may be negative. Taxable value then equals the declared value. ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224))
- Example: rate 50, quantity 4, amount 230.00 gives an addition of -30.00 and a taxable value of 200.00. ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224))
- Runs on every validation, even when GST checks are bypassed. Skipped when no line has a link or no linked customer-supplied row exists. Self-procured material lines get 0. ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224))
- A matching row with an empty or zero rate gives minus the amount, so taxable value becomes 0. Design decision: warn or refuse in that case instead of silently declaring zero. ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224))

#### GST-R-227 Values and addresses of an asset movement [India]
On an asset movement the system must set each linked asset line to quantity 1 and taxable value equal to the asset's current depreciated value, overwriting any typed value. ([I-TXN-208](/kb/rules/i-txn-2/#i-txn-208), [I-TXN-309](/kb/rules/i-txn-3/#i-txn-309))

- Value: the asset header's value when depreciation is off; otherwise the first finance book's value, rounded at the precision of net purchase amount. The result is rounded at taxable value precision. Unlinked lines are skipped. A depreciating asset must have a first finance book. ([I-TXN-208](/kb/rules/i-txn-2/#i-txn-208))
- Runs only when the movement is not bypassed and e-way bill handling applies (GST-R-229). A movement is bypassed by the common test, or when it has no tax rows, no bill-from address and no bill-to address. ([I-TXN-208](/kb/rules/i-txn-2/#i-txn-208))
- Refusals: no write access to any of asset value adjustment, asset capitalisation or asset repair; no access to the asset. ([I-TXN-208](/kb/rules/i-txn-2/#i-txn-208))
- Form: for an Indian registered company, picking an asset fills the value and clearing it sets 0. When company or purpose changes and e-way bills apply to asset movements, both addresses are cleared and the company default goes to bill-to for a Receipt, else to bill-from. Only enabled Indian addresses are offered. A missing party address raises an alert after saving. ([I-TXN-309](/kb/rules/i-txn-3/#i-txn-309))

#### GST-R-228 Missing item tax template on movement lines [India]
An asset line with an asset, or a mapped subcontracting line, that has an item and no template must get one from the item, then from each item group up to the root. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))

1. At each level keep enabled templates of the company that are effective on the context date (an undated one counts as earliest) for the tax category, compared exactly. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))
2. With a non-zero maximum net rate, require the base rate within minimum and maximum, both inclusive. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))
3. Prefer the newest effective date, then a positive maximum; equal priorities keep their order. Take the first matching category and stop at the first level that succeeds. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))

- These callers pass no date and no rate, so the date is today and the rate 0. The line value is assigned even when nothing matches, leaving it empty. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))
- Design decision: use the document date, not today, so that back-dated documents pick the template then in force. ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209))

### Goods movement documents

#### GST-R-229 When e-way bill handling applies to a movement [India]
The system must treat a movement document as subject to GST movement handling only as follows. ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198))

| Document | Required switches (API and e-way bill switches always) |
|---|---|
| Subcontracting receipt, subcontracting order | subcontracting e-way bill switch |
| Stock entry | subcontracting switch, and purpose Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer |
| Asset movement | asset movement switch |

- API access and the two document switches default to off; e-way bill to on. This test does not look for an API secret. ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198))
- Design decision: decide whether tax validation applies separately from whether a portal connection is configured, so that turning API access off does not turn GST checks on movements off. ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198))

#### GST-R-230 Detail checks on movement documents [India]
Full validation of a movement document must run, after the repeated-item check of GST-R-026: ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))

1. Validate a supplied place of supply (GST-R-214), else derive it (GST-R-019). ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))
2. Require the company address, company GSTIN and place of supply, then the party category when the address exists. If a missing value is suppressed (GST-R-212), stop. A category still empty on the other branch becomes Unregistered; the required address normally prevents reaching it. ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))
3. Check party registration status, transporter identifier, category against GSTIN and custom accounts in sales mode (GST-R-007, GST-R-001, GST-R-003, GST-R-231). ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))

- Refusals: missing company address; missing GSTIN or place of supply; missing category (directs to party or address set-up). ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205))

#### GST-R-231 Account and charge checks on movement documents [India]
On movement documents the system must apply to tax rows with a GST type and non-zero amount, in this order: account direction, same-registration restriction, local against interstate accounts. It then applies only the per-quantity cess charge checks. No other sales, purchase or item template check of part 1 runs. The account checks use the sales-side account defaults, on every movement document. ([I-TXN-206](/kb/rules/i-txn-2/#i-txn-206))

- The geography check uses the sales-side company address choice even on subcontracting orders and receipts. ([I-TXN-206](/kb/rules/i-txn-2/#i-txn-206))
- Equal company and party GSTIN are allowed on asset movements and on non-return material transfer and material issue. Otherwise the two are compared only when the party value is filled, and equality blocks GST at the first GST row. ([I-TXN-207](/kb/rules/i-txn-2/#i-txn-207))
- On stock entry, asset movement and subcontracting order and receipt, when GST validation is not ignored and e-way bill handling applies, any row with a non-zero amount must use a configured company GST account. ([I-TXN-232](/kb/rules/i-txn-2/#i-txn-232))
- The test runs after tax types are set and on the computed amounts, so a row that rounds to zero passes. ([I-TXN-232](/kb/rules/i-txn-2/#i-txn-232))
- Refusals: unconfigured account (names row and document type); missing company. ([I-TXN-232](/kb/rules/i-txn-2/#i-txn-232))

#### GST-R-232 References to original movements [India]
The system must require original document references for job-work returns. ([I-TXN-217](/kb/rules/i-txn-2/#i-txn-217))

| Document and moment | No references |
|---|---|
| Return stock entry with purpose Material Transfer, before submission | refused: select an original document for ITC-04 |
| Non-return subcontracting receipt, before save | yellow reminder only |
| Other purposes and combinations | not checked |

- The check applies whenever GST validation is not bypassed (GST-R-013), independent of e-way bill settings and movement addresses. ([I-TXN-217](/kb/rules/i-txn-2/#i-txn-217), [I-TXN-218](/kb/rules/i-txn-2/#i-txn-218))
- When a (document type, name) pair appears more than once, rebuild the list with one row per pair in first-occurrence order, keeping only those two values. A list without duplicates is untouched. ([I-TXN-218](/kb/rules/i-txn-2/#i-txn-218))

#### GST-R-233 Suggesting original movements [India]
On request the system must propose the original movements for ITC-04 from the supplier, supplied items, received items and subcontracting orders of the document. ([I-TXN-219](/kb/rules/i-txn-2/#i-txn-219), [I-TXN-326](/kb/rules/i-txn-3/#i-txn-326))

| Source | Criteria |
|---|---|
| Return receipts | submitted returns of the supplier with receipt items among the received items and the subcontracting orders of the document; optional name contains ([I-TXN-220](/kb/rules/i-txn-2/#i-txn-220)) |
| Dispatches | submitted stock entries for Send to Subcontractor of the supplier with any supplied item; optional name part; for the proposal, only those linked to one of the given orders, otherwise entries with no order are also accepted ([I-TXN-221](/kb/rules/i-txn-2/#i-txn-221)) |

- Results respect the user's read permission. Paging arguments are ignored; the order is the document type's default sort, newest creation first if it has none, with no row limit. ([I-TXN-219](/kb/rules/i-txn-2/#i-txn-219), [I-TXN-221](/kb/rules/i-txn-2/#i-txn-221), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301))
- On the receipt search, a search field name with characters other than letters, digits and underscore is refused, and an unknown document type returns an empty list. ([I-TXN-281](/kb/rules/i-txn-3/#i-txn-281))
- Add to the document only type and name pairs not already listed. ([I-TXN-219](/kb/rules/i-txn-2/#i-txn-219), [I-TXN-326](/kb/rules/i-txn-3/#i-txn-326))
- On a stock entry the fetch action instead adds every submitted Send to Subcontractor entry of the same order that shares an item; it does not filter by supplier, although the manual picker does. The picker allows stock entries only on a stock entry, and stock entries or subcontracting receipts on a receipt. ([I-TXN-326](/kb/rules/i-txn-3/#i-txn-326))
- Design decision: apply the supplier filter in every path, because a reference to another supplier's dispatch would be wrong in ITC-04. ([I-TXN-326](/kb/rules/i-txn-3/#i-txn-326))

#### GST-R-234 Addresses and tax templates on movement forms [India]
On a draft stock entry the system must fill movement addresses from party and warehouse addresses. A filled role becomes read only; a blank source makes it editable again. ([I-TXN-325](/kb/rules/i-txn-3/#i-txn-325))

| Role | Source ([I-TXN-325](/kb/rules/i-txn-3/#i-txn-325)) |
|---|---|
| Bill-from | supplier address on a returning material transfer; the company default on a company change for Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer (not a returning material transfer) |
| Bill-to | supplier address otherwise |
| Ship-from, ship-to | source and target warehouse addresses; only enabled Indian addresses are offered |

- A missing bill-from on a non-return material transfer or issue, or bill-to on any return stock entry, makes the source server skip GST validation altogether. Design decision: refuse or warn instead of skipping. ([I-TXN-199](/kb/rules/i-txn-2/#i-txn-199), [I-TXN-325](/kb/rules/i-txn-3/#i-txn-325))
- Tax templates offered on subcontracting and stock forms are enabled ones of the document company; choosing one rebuilds the tax rows. The total taxable field is total on orders and receipts and total taxable value on stock entries. ([I-TXN-327](/kb/rules/i-txn-3/#i-txn-327))
- When e-way bill handling is off, the server clears template and tax rows before saving every subcontracting document other than a receipt. ([I-TXN-327](/kb/rules/i-txn-3/#i-txn-327))

### Purchases, imports, payments and matching

#### GST-R-235 Claim period follows the posting date only on the form [India]
On a draft, a change of posting date must set the claim period to that date's month and year and tell the user. Deferred is kept and an unchanged period is not written. ([I-TXN-316](/kb/rules/i-txn-3/#i-txn-316))

- The server check alone keeps an existing period, so documents saved without the form keep theirs. A hand-chosen later period is lost when the date is edited. ([I-TXN-316](/kb/rules/i-txn-3/#i-txn-316))
- Design decision: decide once whether the server does this, and keep a period the user chose explicitly. ([I-TXN-316](/kb/rules/i-txn-3/#i-txn-316))

#### GST-R-236 Import checks while editing a purchase [India]
For an import supplier category the form must apply the following. ([I-TXN-317](/kb/rules/i-txn-3/#i-txn-317), [I-TXN-318](/kb/rules/i-txn-3/#i-txn-318))

- Lock the reverse charge flag, clearing it on a draft, when any coded item is outside service code prefix 99. ([I-TXN-317](/kb/rules/i-txn-3/#i-txn-317))
- Also lock it when the invoice is out of scope for a reason other than Opening Entry. Otherwise it stays editable. ([I-TXN-317](/kb/rules/i-txn-3/#i-txn-317))
- For an Indian registered company, refuse as soon as a named item row has no classification code. This form check ignores the out-of-scope flag and does not test the code length, unlike the server check of GST-R-011. ([I-TXN-318](/kb/rules/i-txn-3/#i-txn-318))
- Design decision: the server check of GST-R-011 is authoritative; the editing check must not refuse what the server accepts. ([I-TXN-318](/kb/rules/i-txn-3/#i-txn-318))

#### GST-R-237 Linking a purchase created from reconciliation [India]
A purchase created from an inward supply record must carry that record when saved, so that the server comparison of GST-R-041 runs, and must be linked to it after submission. ([I-TXN-320](/kb/rules/i-txn-3/#i-txn-320))

- The source form copies the record before each save and, two seconds after submit, returns to the reconciliation screen and makes the link from the browser. A document submitted elsewhere is not linked. ([I-TXN-320](/kb/rules/i-txn-3/#i-txn-320))
- Design decision: make the link on the server as part of submission. ([I-TXN-320](/kb/rules/i-txn-3/#i-txn-320))

#### GST-R-238 Outstanding references for a payment, with reconciliation status [India]
The outstanding lookup for a payment must assemble references and add the purchase reconciliation status. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302), [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159))

1. Refuse without create access to payments and access to any supplied company. Check read access to the party when the party type and party are both given and the party type is not Member. ([I-TXN-159](/kb/rules/i-txn-2/#i-txn-159))
2. With neither invoices nor orders asked for, fetch invoices. A supplier on hold for Payments or All gets an empty list until the release date, or indefinitely without one. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302))
3. Assemble negative balances first, then outstanding invoices, then requested orders. Apply company, cost centre, dimension, posting and due date bounds; outstanding bounds and voucher list apply to positive balances, and an exact voucher type and number replace the list. With separate advance accounts, search on the primary party account. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302))
4. Split qualifying invoices and orders by payment terms. For invoices the exchange rate is 1 unless the party account currency differs, then the voucher's conversion rate (journal rate for journal entries). Purchase invoices carry the supplier bill number. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302))
5. Negative balances are also requested with invoices, except for an employee. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302))
6. An empty list gives a notice (not in validation mode). Then keep only vouchers the user may read. ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302), [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159))
7. When there are purchase invoices, give every returned voucher a reconciliation status by number, empty by default. ([I-TXN-159](/kb/rules/i-txn-2/#i-txn-159))

- On loading a payment, expose the status of its referenced purchase invoices that the user may read. ([I-TXN-160](/kb/rules/i-txn-2/#i-txn-160))
- Design decision: key the status by voucher type and number; the source keys by number only and can show a purchase status on another type. For party type Member the source returns no collection, which can fail; return an empty list. ([I-TXN-159](/kb/rules/i-txn-2/#i-txn-159), [I-TXN-302](/kb/rules/i-txn-3/#i-txn-302))

#### GST-R-239 Advance payments offered for allocation [India]
The list of advances for a party must hold submitted payments of exactly that party type and party. ([I-TXN-291](/kb/rules/i-txn-3/#i-txn-291))

| Point | Rule ([I-TXN-291](/kb/rules/i-txn-3/#i-txn-291)) |
|---|---|
| Direction | receivable party: Receive, paid-from account, source rate; others: Pay, paid-to account, target rate |
| Accounts | the supplied party accounts, or the default advance account when separate advance booking is on |
| Order references | with an order list or all orders, join reference rows of that order type; restrict to listed names; return allocated amount, row and order; append positive unallocated balances separately when enabled |
| Filters | with a condition: company required, optional name part and inclusive posting dates; only for the payment-list request: cost centre, dimensions and inclusive minimum and maximum unallocated amount |
| Dimensions | exact match for single values, membership for lists; blank values allowed for lists only when strict user permissions are off |
| Order and limit | posting date ascending; limit applied to each query separately |

- The tax-inclusive presentation of these amounts is GST-R-049. ([I-TXN-291](/kb/rules/i-txn-3/#i-txn-291), [I-TXN-174](/kb/rules/i-txn-2/#i-txn-174))

#### GST-R-240 Removing embedded GST from reconciliation allocations [India]
When advances are allocated in payment reconciliation, the system must work with the amount net of the GST included in the payment. ([I-TXN-173](/kb/rules/i-txn-2/#i-txn-173), [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278))

- Embedded GST of a payment = sum of the base tax amounts of its tax rows on configured GST heads marked as included in the paid amount, without add or deduct sign, 0 when none. Summary taxable amount = base paid amount - embedded GST. Neither conversion is rounded. ([I-TXN-173](/kb/rules/i-txn-2/#i-txn-173))
- With an empty allocation table do nothing. Otherwise build the summaries for the reconciliation's company over the whole table (only payment references; GST-R-049); with none, change no row. ([I-TXN-278](/kb/rules/i-txn-3/#i-txn-278), [I-TXN-279](/kb/rules/i-txn-3/#i-txn-279))
- The source looks up each row by reference name alone, so a reference of another type with the same name is adjusted too. Design decision: match on type and name. ([I-TXN-279](/kb/rules/i-txn-3/#i-txn-279))

#### GST-R-241 Customs duty carried into landed cost [India]
When a landed cost voucher is made from a bill of entry, the system must attach each duty amount to the receiving line. ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))

1. Group purchase invoice lines by invoice from the bill of entry's links; index duty and bill of entry line by invoice line (the last match wins). ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))
2. Pick receiving lines: the invoice lines for a stock-updating invoice; else, when the first invoice line has a receipt, the submitted receipt lines by linked line; else the submitted receipt lines found by invoice. ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))
3. For receipts made from an invoice, duty share = invoice line duty x receipt line quantity / invoice line quantity, not rounded. Every split keeps the same bill of entry line link. ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))
4. Date the voucher today with manual distribution, add each distinct parent once, fetch its lines and assign duty and link. ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))
5. Append the total duty as a charge on the customs duty expense account, warn when it differs from the bill's duty, then add the restricted credit (GST-R-044). ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296), [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158))

- Refusal: no receiving lines. A zero invoice quantity is unguarded in the source. Design decision: refuse it with a message. ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296))

### E-invoice and e-way bill on transactions

#### GST-R-242 E-way bill applicability test used by transactions [India]
A transaction needs an e-way bill when e-way bills are enabled, it is in scope, it has no bill yet, some line with non-zero quantity has a code outside prefix 99, and the absolute base grand total is at least the applicable threshold (equality included). ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183))

- The general threshold (default 50,000) applies to interstate supplies and to origins with no state override. A state override that is disabled or has no threshold means not applicable. Among several overrides of one state the last wins. ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183))
- Interstate and source state follow GST-R-020, even when the destination is missing. ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183))
- The test also serves the overseas hints on loading a document and then does not require API access. ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183), [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185))
- GST-R-081 sets the initial status of a sales invoice from the same threshold. ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183), [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340))

#### GST-R-243 Starting portal work after submission [India]
After a submission the system must start at most one automatic generation. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))

1. Stop when GST checks are bypassed. Apply the filed-period lock (GST-R-053). Repeat the shared validation and stop if it returns false. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))
2. Require API access with a secret. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))
3. If automatic e-invoicing is on and the status is Pending, defer e-invoice generation in non-strict mode and stop, whether it was scheduled or queued. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))
4. Otherwise, if automatic e-way bill is on and that status is Pending, defer e-way bill generation, but not for a return or debit note. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))

- Both automatic switches default to on. ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187))

#### GST-R-244 Deferring portal work until after commit [India]
Deferred generation or cancellation must start only after the business transaction commits. ([I-TXN-196](/kb/rules/i-txn-2/#i-txn-196))

| Case | Where it runs ([I-TXN-196](/kb/rules/i-txn-2/#i-txn-196)) |
|---|---|
| Not a waiting interactive request, or the portal is flagged slow, or a slow call is in flight | background queue (the GST queue when configured, else the short one); a waiting user is told |
| Otherwise | after the response is sent |

- A failure is logged against the document, the user is notified, and the work is then committed (not in tests). ([I-TXN-196](/kb/rules/i-txn-2/#i-txn-196))
- A slow call in flight is one of this installation at least 5 seconds old; records at least 60 seconds old are dropped. If that store fails, assume there is none. The slow flag lasts 600 seconds. ([I-TXN-196](/kb/rules/i-txn-2/#i-txn-196))
- Architecture-neutral requirement: a request to do portal work must not be lost or run when the transaction rolls back. ([I-TXN-196](/kb/rules/i-txn-2/#i-txn-196))

#### GST-R-245 Which start date governs e-invoice eligibility [India]
The system must resolve the start date before comparing the posting date. ([I-TXN-262](/kb/rules/i-txn-3/#i-txn-262))

- General start date, or, when restricted to selected companies (default off), the date of the company's first row. A missing date or an unlisted company means not applicable. ([I-TXN-262](/kb/rules/i-txn-3/#i-txn-262))
- A purchase also needs the purchase start date; the later of the two applies. A missing one means not applicable. ([I-TXN-262](/kb/rules/i-txn-3/#i-txn-262))
- Only a sandbox purchase skips the posting date comparison, after a date is resolved. ([I-TXN-262](/kb/rules/i-txn-3/#i-txn-262))

#### GST-R-246 Names and lines taken into a portal payload [India]
The payload builder must capture settings and sandbox mode once when it is created, use the posting date, else the transaction date, and take lines from assets for an asset movement and items otherwise. ([I-TXN-235](/kb/rules/i-txn-2/#i-txn-235))

- Party name: customer name; supplier name on purchase invoice, purchase receipt, subcontracting receipt and stock entry. A stock entry without one but with a subcontracting inward order takes that order's customer name. ([I-TXN-235](/kb/rules/i-txn-2/#i-txn-235), [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277))
- The source then queries with an empty key when the name is still empty; what that returns is not known. Design decision: refuse an upload whose party name is empty. ([I-TXN-277](/kb/rules/i-txn-3/#i-txn-277))

#### GST-R-247 Stored registration required for e-invoice addresses [India]
For an e-invoice the company address must carry a stored GSTIN, and so must the party address, except on a self-invoice or for an Overseas category. An e-way bill never requires it. ([I-TXN-284](/kb/rules/i-txn-3/#i-txn-284))

- The check runs after the other required address fields and before the transaction's own GSTIN is applied, so the transaction value cannot stand in for a missing stored one. ([I-TXN-284](/kb/rules/i-txn-3/#i-txn-284))
- Refusal: names the first missing field and the address. ([I-TXN-284](/kb/rules/i-txn-3/#i-txn-284))

#### GST-R-248 Address checks and text limits at upload [India]
The system must check each upload address for completeness (GST-R-070), then the postal code, then the text limits. ([I-TXN-285](/kb/rules/i-txn-3/#i-txn-285), [I-TXN-286](/kb/rules/i-txn-3/#i-txn-286))

- Indian postal codes must be six digits with a non-zero first digit; foreign ones are not checked. The source loads the state number but not the state name, so the state prefix interval of GST-R-005 is not applied here. ([I-TXN-285](/kb/rules/i-txn-3/#i-txn-285))
- Title uses text profile 2; city and both lines profile 3. Lengths are checked before and after filtering: at least 3, except the first line at least 1. City is cut at 50, the others at 100. ([I-TXN-286](/kb/rules/i-txn-3/#i-txn-286))
- Refusals for title, city and first line: too short (states the minimum and links the record); too short after filtering non-ASCII text (asks for ASCII); too short after filtering other text (lists the removed characters). A short second line becomes empty without refusal. ([I-TXN-286](/kb/rules/i-txn-3/#i-txn-286))
- A missing address record must give the same kind of missing-data refusal. The source can fail with a technical error first. Design decision: report it by document and address link. ([I-TXN-287](/kb/rules/i-txn-3/#i-txn-287))

#### GST-R-249 Which transport fields each mode needs [India]
A transport mode is required, with the fields below. ([I-TXN-242](/kb/rules/i-txn-3/#i-txn-242))

| Mode | Required ([I-TXN-242](/kb/rules/i-txn-3/#i-txn-242)) |
|---|---|
| none | refused: give a transporter ID or a mode |
| Road | vehicle number |
| Ship | vehicle number and receipt number |
| Rail, Air | receipt number |
| In Transit and any other value | nothing further |

- Strict callers refuse: e-way bill validation without transporter registration, vehicle update, validity extension and the check before scheduling one. Payload preparation only tests silently. ([I-TXN-242](/kb/rules/i-txn-3/#i-txn-242))

#### GST-R-250 Recording an IRN cancellation [India]
After the portal accepts a cancellation the system must find the log by IRN, creating it when missing, and record the cancelled flag, the chosen reason, the remark (the reason when blank) and the cancellation time. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))

- A linked e-way bill cancellation must succeed before the IRN cancellation. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))

- Reason codes are the strings 1 to 4 of GST-R-078. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))
- On portal code 9999 use the current time; else read the portal time (not day first), convert Indian time to system time and drop the zone. A missing value stores none; an invalid one raises an error. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))
- On the document clear the IRN, set the returned status or Cancelled, keep a version entry, refresh the loaded evidence and confirm to the user. The log is saved without a permission check. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))
- Design decision: an unreadable date in an accepted reply must not stop the cancellation being recorded. ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273))

#### GST-R-251 Choosing what to cancel automatically [India]
When a document with portal records is cancelled and API access is available, the system must select each candidate separately. ([I-TXN-264](/kb/rules/i-txn-3/#i-txn-264))

| Candidate | Condition ([I-TXN-264](/kb/rules/i-txn-3/#i-txn-264)) |
|---|---|
| IRN | e-invoicing and automatic e-invoice cancellation on (the latter default off) and acknowledgement not more than one day old ([I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214)) |
| E-way bill | e-way bills and automatic e-way bill cancellation on (the latter default off) and creation not more than one day old ([I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336)) |

- The boundary is included and a missing time is rejected. Either candidate schedules the joint handling; each cancellation checks its eligibility again and uses the configured reason (default Data Entry Mistake) with a blank remark. ([I-TXN-264](/kb/rules/i-txn-3/#i-txn-264))
- Only the age limit is tested, so a future time qualifies. ([I-TXN-264](/kb/rules/i-txn-3/#i-txn-264))
- Cancelling an IRN automatically first cancels its linked e-way bill, even when automatic e-way bill cancellation is off; if that fails, the IRN request is not sent. The e-way bill cancellation is committed before the IRN request, so it stands even if the IRN request then fails. ([I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214))

#### GST-R-252 E-way bill cancellation and removal of its print [India]
Before sending a cancellation the system must require a bill number and that the bill's time plus one day is not before now. It then records the cancellation in the log, creating it when missing, and defers the cleanup until after commit. ([I-TXN-299](/kb/rules/i-txn-3/#i-txn-299))

- Cleanup, only for a cancelled log: permanently delete every file attached to the document whose name starts with the bill's print name (e-Waybill, underscore, number) and ends in PDF, then refresh the document and tell open screens. ([I-TXN-299](/kb/rules/i-txn-3/#i-txn-299))
- Refusals: no bill; bill older than one day. ([I-TXN-299](/kb/rules/i-txn-3/#i-txn-299))
- This strict check treats a missing creation time as now, unlike the automatic selection of GST-R-251 (part 3 lists this as a defect). ([I-TXN-299](/kb/rules/i-txn-3/#i-txn-299), [I-TXN-264](/kb/rules/i-txn-3/#i-txn-264))

### Reading documents, addresses and evidence

#### GST-R-253 What loading a document must show [India]
Loading a document must show its portal evidence and rendered addresses under these conditions. Nothing here changes stored data. ([I-TXN-185](/kb/rules/i-txn-2/#i-txn-185), [I-TXN-191](/kb/rules/i-txn-2/#i-txn-191), [I-TXN-192](/kb/rules/i-txn-2/#i-txn-192), [I-TXN-203](/kb/rules/i-txn-2/#i-txn-203), [I-TXN-303](/kb/rules/i-txn-3/#i-txn-303))

| Document | Condition to attach evidence |
|---|---|
| Sales invoice | API active and the feature on and a reference present; log fields: creation, validity, sandbox and extension for bills; sandbox and acknowledgement for IRNs ([I-TXN-185](/kb/rules/i-txn-2/#i-txn-185)) |
| Delivery note with a bill | API on, e-way bills on, and generation from delivery notes or automatic cancellation on ([I-TXN-303](/kb/rules/i-txn-3/#i-txn-303)) |
| Purchase invoice | API active; IRN log with e-invoicing on; bill log with e-way bills on and purchase generation or automatic cancellation on ([I-TXN-191](/kb/rules/i-txn-2/#i-txn-191)) |
| Purchase receipt | API active; passes GST checks, has company GSTIN, place of supply, category and a bill; e-way bills on and receipt generation or automatic cancellation on ([I-TXN-192](/kb/rules/i-txn-2/#i-txn-192)) |
| Movement documents with a bill | the type is eligible (GST-R-229), or API active with e-way bills and automatic cancellation on ([I-TXN-203](/kb/rules/i-txn-2/#i-txn-203)) |

- A missing log adds nothing. ([I-TXN-191](/kb/rules/i-txn-2/#i-txn-191), [I-TXN-203](/kb/rules/i-txn-2/#i-txn-203))
- An overseas delivery or sale without a bill that would need one, with an Indian shipping address, is marked as shipping in India. A delivery note stops there; a sales invoice goes on only if it has an IRN or a bill. ([I-TXN-185](/kb/rules/i-txn-2/#i-txn-185), [I-TXN-303](/kb/rules/i-txn-3/#i-txn-303))
- Stock entries and asset movements show the four address roles (bill-from, bill-to, ship-from, ship-to), null when not linked. Each address is permission-checked and rendered with the country template, else the default. Refusals: no access to the address; faulty template; no template at all. ([I-TXN-126](/kb/rules/i-txn-2/#i-txn-126))
- A purchase receipt shows the ineligibility reason computed as for a purchase invoice (GST-R-043). ([I-TXN-127](/kb/rules/i-txn-2/#i-txn-127))

#### GST-R-254 Deterministic choice among equal records [India]
Where the source picks one of several records, it takes the framework order: the record type's own sort, else creation descending, with no second key to break ties, and no row limit unless one is given. This applies where the lookup asks for no order or limit of its own. Unrestricted reads skip permission checks; reference searches for subcontracting and reconciliation keep them. ([I-TXN-301](/kb/rules/i-txn-3/#i-txn-301))

- On one of the source's databases grouped results lose this ordering. ([I-TXN-301](/kb/rules/i-txn-3/#i-txn-301), [I-TXN-283](/kb/rules/i-txn-3/#i-txn-283))
- Architecture-neutral requirement: every "first" or "last wins" choice in this specification needs a stated, total order. ([I-TXN-301](/kb/rules/i-txn-3/#i-txn-301), [I-TXN-227](/kb/rules/i-txn-2/#i-txn-227), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288))

## Do not copy without a decision

| What the source does | Why doubtful | Rules |
|---|---|---|
| Keeps a pending classification code for the whole request | An unrelated item can receive it | ([I-TXN-028](/kb/rules/i-txn-1/#i-txn-028), [I-TXN-029](/kb/rules/i-txn-1/#i-txn-029)) |
| Form copy of classification taxes drops the net rate ranges | Form and server give different items | ([I-TXN-306](/kb/rules/i-txn-3/#i-txn-306)) |
| Setup reuses group or disabled accounts and lets the last repeated label win | Wrong account registered | ([I-TXN-261](/kb/rules/i-txn-3/#i-txn-261), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288)) |
| Previous-total reference 0 or negative selects from the end of the list | Silent wrong base | ([I-TXN-276](/kb/rules/i-txn-3/#i-txn-276)) |
| Rate refresh trusts the browser document and has no permission check | Data exposure | ([I-TXN-226](/kb/rules/i-txn-2/#i-txn-226)) |
| Movement forms send only the general category | Interstate test may use wrong inputs | ([I-TXN-328](/kb/rules/i-txn-3/#i-txn-328)) |
| Missing bill-from or bill-to silently skips movement GST validation | Unvalidated movement | ([I-TXN-325](/kb/rules/i-txn-3/#i-txn-325)) |
| Movement GST handling depends on portal switches | Turning off the API turns off checks | ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198)) |
| Missing item template lookup uses today and rate 0 | Wrong template on back-dated documents | ([I-TXN-209](/kb/rules/i-txn-2/#i-txn-209)) |
| Customer material reads ignore document status | Unposted rows change taxable value | ([I-TXN-223](/kb/rules/i-txn-2/#i-txn-223)) |
| Zero declared rate gives a zero taxable value silently | Under-declared value | ([I-TXN-224](/kb/rules/i-txn-2/#i-txn-224)) |
| Stock fetch of original movements ignores the supplier | Wrong ITC-04 reference | ([I-TXN-326](/kb/rules/i-txn-3/#i-txn-326)) |
| Form import code check differs from the server check | Refuses what the server accepts | ([I-TXN-318](/kb/rules/i-txn-3/#i-txn-318)) |
| Claim period follows posting date only on the form | Result depends on the entry path | ([I-TXN-316](/kb/rules/i-txn-3/#i-txn-316)) |
| Inward record link made by the browser after submit | Link lost on other paths | ([I-TXN-320](/kb/rules/i-txn-3/#i-txn-320)) |
| Reconciliation status and allocation adjustment matched by name only | Another document type affected | ([I-TXN-159](/kb/rules/i-txn-2/#i-txn-159), [I-TXN-279](/kb/rules/i-txn-3/#i-txn-279)) |
| Outstanding lookup returns no collection for party type Member | Later step can fail | ([I-TXN-302](/kb/rules/i-txn-3/#i-txn-302)) |
| Splitting duty divides by invoice quantity unguarded | Crash | ([I-TXN-296](/kb/rules/i-txn-3/#i-txn-296)) |
| Empty party name leads to a query with an empty key | Unknown result in payload | ([I-TXN-277](/kb/rules/i-txn-3/#i-txn-277)) |
| Missing address gives a technical error | No usable message | ([I-TXN-287](/kb/rules/i-txn-3/#i-txn-287)) |
| State prefix postal check never applies at upload | Bad address reaches the portal | ([I-TXN-285](/kb/rules/i-txn-3/#i-txn-285)) |
| Unreadable cancellation date can fail after the portal cancelled | Books and portal diverge | ([I-TXN-273](/kb/rules/i-txn-3/#i-txn-273)) |

## Open questions

1. What does the party name query return when the stock entry has no name and no inward order? Not established. ([I-TXN-277](/kb/rules/i-txn-3/#i-txn-277))
2. An unknown portal taxpayer type gives a blank category in one lookup and local inference in the other. Which is intended? ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300), [I-EINV-EWB-159](/kb/rules/i-einv-ewb-2/#i-einv-ewb-159))
3. Should a state override with a zero threshold make every value qualify? The rules treat only a disabled or empty threshold as not applicable. ([I-TXN-183](/kb/rules/i-txn-2/#i-txn-183), [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339))
4. Should movement GST checks run when e-way bill handling is off? ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198), [I-TXN-327](/kb/rules/i-txn-3/#i-txn-327))
5. Which order should decide between several archived lookups for one GSTIN? The source sets none. ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300))

## Traceability

Test hints are short scenarios derived from the rules; they are not verified tests.

| Requirement | Rules | Test hint |
|---|---|---|
| GST-R-201 | [I-TXN-008](/kb/rules/i-txn-1/#i-txn-008) | save a party with and without a first address line |
| GST-R-202 | [I-TXN-028](/kb/rules/i-txn-1/#i-txn-028), [I-TXN-029](/kb/rules/i-txn-1/#i-txn-029) | create an item from a record with a code |
| GST-R-203 | [I-TXN-033](/kb/rules/i-txn-1/#i-txn-033), [I-TXN-305](/kb/rules/i-txn-3/#i-txn-305) | change template rate to 18 and to 0 |
| GST-R-204 | [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031), [I-TXN-306](/kb/rules/i-txn-3/#i-txn-306) | pick a code on an item with no tax rows |
| GST-R-205 | [I-TXN-016](/kb/rules/i-txn-1/#i-txn-016), [I-TXN-035](/kb/rules/i-txn-1/#i-txn-035) | delete a company saved on a tool |
| GST-R-206 | [I-TXN-013](/kb/rules/i-txn-1/#i-txn-013), [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014), [I-TXN-329](/kb/rules/i-txn-3/#i-txn-329) | transporter supplier gets identifier from GSTIN |
| GST-R-207 | [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461), [I-TXN-312](/kb/rules/i-txn-3/#i-txn-312) | quick entry with autofill off |
| GST-R-208 | [I-EINV-EWB-159](/kb/rules/i-einv-ewb-2/#i-einv-ewb-159), [I-TXN-002](/kb/rules/i-txn-1/#i-txn-002), [I-TXN-300](/kb/rules/i-txn-3/#i-txn-300) | archived lookup reused; unknown type |
| GST-R-209 | [I-TXN-267](/kb/rules/i-txn-3/#i-txn-267) | queued refresh with and without credentials |
| GST-R-210 | [I-TXN-258](/kb/rules/i-txn-3/#i-txn-258), [I-TXN-259](/kb/rules/i-txn-3/#i-txn-259) | default setup for an 18 percent company |
| GST-R-211 | [I-TXN-260](/kb/rules/i-txn-3/#i-txn-260), [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288) | run setup twice; no duplicates |
| GST-R-212 | [I-TXN-053](/kb/rules/i-txn-1/#i-txn-053), [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205) | empty value with mandatory checks ignored |
| GST-R-213 | [I-TXN-079](/kb/rules/i-txn-1/#i-txn-079) | return stock entry picks bill-to as company |
| GST-R-214 | [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290) | unpadded code is refused |
| GST-R-215 | [I-TXN-181](/kb/rules/i-txn-2/#i-txn-181) | return and debit note both set |
| GST-R-216 | [I-TXN-184](/kb/rules/i-txn-2/#i-txn-184), [I-TXN-304](/kb/rules/i-txn-3/#i-txn-304), [I-TXN-323](/kb/rules/i-txn-3/#i-txn-323) | overseas delivery without port |
| GST-R-217 | [I-TXN-328](/kb/rules/i-txn-3/#i-txn-328) | change company GSTIN on a draft |
| GST-R-218 | [I-TXN-314](/kb/rules/i-txn-3/#i-txn-314), [I-TXN-315](/kb/rules/i-txn-3/#i-txn-315) | change party on a payment |
| GST-R-219 | [I-TXN-308](/kb/rules/i-txn-3/#i-txn-308) | journal with a GST account row |
| GST-R-220 | [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275), [I-TXN-276](/kb/rules/i-txn-3/#i-txn-276) | reference 0 on a previous-total row |
| GST-R-221 | [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237) | halves under each method |
| GST-R-222 | [I-TXN-226](/kb/rules/i-txn-2/#i-txn-226), [I-TXN-227](/kb/rules/i-txn-2/#i-txn-227), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) | duplicate template detail; last wins |
| GST-R-223 | [I-TXN-233](/kb/rules/i-txn-2/#i-txn-233), [I-TXN-234](/kb/rules/i-txn-2/#i-txn-234) | duplicate item names on a movement |
| GST-R-224 | [I-TXN-222](/kb/rules/i-txn-2/#i-txn-222), [I-TXN-225](/kb/rules/i-txn-2/#i-txn-225) | delivery then other purpose resets additions |
| GST-R-225 | [I-TXN-223](/kb/rules/i-txn-2/#i-txn-223) | cost 1000, produced 8, delivered 2 |
| GST-R-226 | [I-TXN-224](/kb/rules/i-txn-2/#i-txn-224) | rate 50, quantity 4, amount 230 |
| GST-R-227 | [I-TXN-208](/kb/rules/i-txn-2/#i-txn-208), [I-TXN-309](/kb/rules/i-txn-3/#i-txn-309) | depreciating asset value on movement |
| GST-R-228 | [I-TXN-209](/kb/rules/i-txn-2/#i-txn-209) | template found on parent item group |
| GST-R-229 | [I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) | stock entry with a purpose outside the list |
| GST-R-230 | [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205) | movement without company address |
| GST-R-231 | [I-TXN-206](/kb/rules/i-txn-2/#i-txn-206), [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207), [I-TXN-232](/kb/rules/i-txn-2/#i-txn-232) | same GSTIN transfer and send to subcontractor |
| GST-R-232 | [I-TXN-217](/kb/rules/i-txn-2/#i-txn-217), [I-TXN-218](/kb/rules/i-txn-2/#i-txn-218) | return transfer without references |
| GST-R-233 | [I-TXN-219](/kb/rules/i-txn-2/#i-txn-219), [I-TXN-220](/kb/rules/i-txn-2/#i-txn-220), [I-TXN-221](/kb/rules/i-txn-2/#i-txn-221), [I-TXN-281](/kb/rules/i-txn-3/#i-txn-281), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301), [I-TXN-326](/kb/rules/i-txn-3/#i-txn-326) | suggest receipts and dispatches |
| GST-R-234 | [I-TXN-199](/kb/rules/i-txn-2/#i-txn-199), [I-TXN-325](/kb/rules/i-txn-3/#i-txn-325), [I-TXN-327](/kb/rules/i-txn-3/#i-txn-327) | company change on send to subcontractor |
| GST-R-235 | [I-TXN-316](/kb/rules/i-txn-3/#i-txn-316) | change posting date; Deferred kept |
| GST-R-236 | [I-TXN-317](/kb/rules/i-txn-3/#i-txn-317), [I-TXN-318](/kb/rules/i-txn-3/#i-txn-318) | import goods locks reverse charge |
| GST-R-237 | [I-TXN-320](/kb/rules/i-txn-3/#i-txn-320) | submit purchase made from reconciliation |
| GST-R-238 | [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159), [I-TXN-160](/kb/rules/i-txn-2/#i-txn-160), [I-TXN-302](/kb/rules/i-txn-3/#i-txn-302) | supplier on hold; purchase status shown |
| GST-R-239 | [I-TXN-174](/kb/rules/i-txn-2/#i-txn-174), [I-TXN-291](/kb/rules/i-txn-3/#i-txn-291) | advances filtered by dates and amount |
| GST-R-240 | [I-TXN-173](/kb/rules/i-txn-2/#i-txn-173), [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278), [I-TXN-279](/kb/rules/i-txn-3/#i-txn-279) | inclusive tax advance in reconciliation |
| GST-R-241 | [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158), [I-TXN-296](/kb/rules/i-txn-3/#i-txn-296) | duty split over two receipts |
| GST-R-242 | [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340), [I-TXN-183](/kb/rules/i-txn-2/#i-txn-183), [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185) | value equal to threshold; no goods lines |
| GST-R-243 | [I-TXN-187](/kb/rules/i-txn-2/#i-txn-187) | e-invoice takes priority over e-way bill |
| GST-R-244 | [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196) | slow portal queues the job |
| GST-R-245 | [I-TXN-262](/kb/rules/i-txn-3/#i-txn-262) | purchase dated between the two start dates |
| GST-R-246 | [I-TXN-235](/kb/rules/i-txn-2/#i-txn-235), [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277) | stock entry for an inward order |
| GST-R-247 | [I-TXN-284](/kb/rules/i-txn-3/#i-txn-284) | party address without GSTIN |
| GST-R-248 | [I-TXN-285](/kb/rules/i-txn-3/#i-txn-285), [I-TXN-286](/kb/rules/i-txn-3/#i-txn-286), [I-TXN-287](/kb/rules/i-txn-3/#i-txn-287) | non-ASCII city text |
| GST-R-249 | [I-TXN-242](/kb/rules/i-txn-3/#i-txn-242) | each mode with a field missing |
| GST-R-250 | [I-TXN-273](/kb/rules/i-txn-3/#i-txn-273) | code 9999 and a normal reply |
| GST-R-251 | [I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336), [I-TXN-264](/kb/rules/i-txn-3/#i-txn-264) | exactly one day old; no time |
| GST-R-252 | [I-TXN-264](/kb/rules/i-txn-3/#i-txn-264), [I-TXN-299](/kb/rules/i-txn-3/#i-txn-299) | attached prints removed |
| GST-R-253 | [I-TXN-126](/kb/rules/i-txn-2/#i-txn-126), [I-TXN-127](/kb/rules/i-txn-2/#i-txn-127), [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185), [I-TXN-191](/kb/rules/i-txn-2/#i-txn-191), [I-TXN-192](/kb/rules/i-txn-2/#i-txn-192), [I-TXN-203](/kb/rules/i-txn-2/#i-txn-203), [I-TXN-303](/kb/rules/i-txn-3/#i-txn-303) | load each type with features off |
| GST-R-254 | [I-TXN-227](/kb/rules/i-txn-2/#i-txn-227), [I-TXN-283](/kb/rules/i-txn-3/#i-txn-283), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) | two records with equal priority |
