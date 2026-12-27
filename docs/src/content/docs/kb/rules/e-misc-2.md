---
title: "E-MISC: rules 121 to 243"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 2 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-121"></a>

### E-MISC-121 · Demo data removal from the desktop menu

`automation` · trigger `client` · applies to Company · confidence high

While the system default `demo_company` exists, the desktop menu offers Delete Demo Data, which after confirmation calls `erpnext.setup.demo.clear_demo_data` with the screen frozen, then clears the cache and reports success.

**Evidence** [demo.js L3–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/demo.js#L3-L31) `<module>`

---

<a id="e-misc-122"></a>

### E-MISC-122 · Quick entry variants for Item, Customer and Supplier

`defaulting` · trigger `client` · applies to Item, Customer, Supplier · confidence high

Item quick entry offers only non-group `item_group` values. Customer and Supplier quick entry both use the shared contact-and-address quick entry form.

**Evidence** [item_quick_entry.js L3–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/item_quick_entry.js#L3-L8) `<module>`; [customer_quick_entry.js L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/customer_quick_entry.js#L3-L3) `<module>`; [supplier_quick_entry.js L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/supplier_quick_entry.js#L3-L3) `<module>`

---

<a id="e-misc-123"></a>

### E-MISC-123 · Print view: prompt for missing company details

`automation` · trigger `client` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, POS Invoice, Quotation, Request for Quotation · confidence high

When a print preview opens for one of these documents and the chosen print format is one of the Bordered, Classic, Modern or Modern with Images formats of those types, or the letterhead is Company Letterhead or its Grey variant, the server is asked (`get_missing_company_details`) what company details are missing, and a dialog opens if it returns any. Each document is checked only once per browser session.

**Evidence** [print.js L1–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L1-L21) `<module>`; [print.js L23–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L23-L51) `<module>`

---

<a id="e-misc-124"></a>

### E-MISC-124 · Print view: company details dialog fields and saving

`validation` · trigger `client` · applies to Company, Address · confidence high

The dialog shows only fields whose value is missing. Logo, website and address line 2, state and postal code are optional; phone, email, address title, address type (default Billing, or Shipping), address line 1, city and country are mandatory when missing. A company address picker (addresses linked to the company) is required when an address exists but no company address is chosen. Save sends the values to `update_company_master_and_address` and reloads the page after 1000 milliseconds; Skip records the company under the user's `skipped_print_details` setting for Company.

**Refused when**

- A mandatory missing detail was not entered

**Evidence** [print.js L53–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L53-L136) `<module>`; [print.js L138–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L138-L173) `<module>`

---

<a id="e-misc-125"></a>

### E-MISC-125 · POS payment dialog: submit and payment rows

`validation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence medium

The payment dialog's Submit button walks the `payments` rows and, for each row whose amount is not zero, hides the dialog and submits the invoice; with all rows zero nothing happens. Because the loop is not stopped after the first match, the submit routine is invoked once per non-zero row. When there are no payment rows a notice says no payment mode is selected in the POS profile. A Cash row whose amount equals `paid_amount` is preselected. Adding a multi-mode payment row takes the chosen mode of payment and the current keypad value as amount (coerced to a number); when `change_amount` is above 0 the value is first replaced by the outstanding amount.

**Edge cases**

- With several non-zero rows the invoice submit is requested more than once

**Porting notes**

- A port should submit at most once

**Open questions**

- No caller of `make_payment` or `make_multimode_payment`, and no template file for the dialog, was found under sources; the dialog may be unused. The point of sale page has its own payment screen.

**Evidence** [payments.js L5–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L5-L49) `<module>`; [payments.js L51–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L51-L88) `<module>`

---

<a id="e-misc-126"></a>

### E-MISC-126 · POS payment dialog: prefill outstanding into a clicked mode

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Clicking a payment row or amount field selects it and enables only that input. When `outstanding_amount` is positive and the field reads as zero, the field is filled with the outstanding amount divided by `conversion_rate`, rounded to the outstanding amount precision, and the row is updated; a field holding a positive value keeps it as the keypad value. A keypad key appends its text to the current keypad value and the delete key drops the last character of the field's number; the result goes to the selected payment row, write-off or change field. A typed value is coerced to a number (0 when unparsable). The clear button sets its row to 0.

**Open questions**

- No caller of the dialog that hosts these controls was found under sources.

**Formula**

row amount = round(outstanding_amount / conversion_rate, precision)

**Evidence** [payments.js L90–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L90-L153) `<module>`; [payments.js L155–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L155-L199) `<module>`; [payments.js L219–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L219-L237) `<module>`

---

<a id="e-misc-127"></a>

### E-MISC-127 · POS payment dialog: write-off, change and paid amounts

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

A payment row amount is rounded to 2 decimals, after which the outstanding amount is recalculated. A write-off entry is rounded to the `write_off_amount` precision and `base_write_off_amount` is set to it times `conversion_rate`, rounded to its own precision, followed by the same recalculation. A change amount entry is rounded to its precision and the write-off is recalculated. Clicking the write-off field while its value is 0 and there is an outstanding balance prefills it with outstanding divided by conversion rate. The outstanding amount is shown in the company's default currency and write-off, paid and change amounts in the document currency.

**Open questions**

- The methods are named `write_off_amount` and `change_amount` and are inherited by the transaction controllers; some forms override them. Whether the inherited versions run on a form field change depends on framework behaviour outside the package.

**Formula**

base_write_off_amount = round(write_off_amount * conversion_rate, p)

**Evidence** [payments.js L201–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L201-L237) `<module>`; [payments.js L239–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L239-L272) `<module>`; [taxes_and_totals.js L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L11-L11) `<module>`

---

<a id="e-misc-128"></a>

### E-MISC-128 · SMS dialog: default message and recipient by document

`integration` · trigger `client` · applies to Lead, Opportunity, Quotation, Sales Order, Delivery Note, Sales Invoice, Material Request, Purchase Order, Purchase Receipt · confidence high

The SMS dialog opens with a fixed default text per document type that embeds the document name and, where present, the quotation number (Sales Order) and customer purchase order number (`po_no`); Lead has no default text. The number comes from the contact person linked to the customer or supplier through `get_contact_number`, or `mobile_no` for Lead and `contact_no` for Opportunity; Material Request and other cases start blank. A Quotation looks up the contact under type Customer with its `party_name`, whatever it was quoted to. For customer and supplier documents the number is looked up only when the document has a `contact_person`; otherwise the dialog opens with no number filled by this lookup.

**Evidence** [sms_manager.js L6–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sms_manager.js#L6-L61) `<module>`; [sms_manager.js L63–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sms_manager.js#L63-L72) `<module>`

---

<a id="e-misc-129"></a>

### E-MISC-129 · SMS dialog: sending

`integration` · trigger `client` · applies to SMS Settings · confidence high

Both mobile number and message are mandatory. Send calls `send_sms` with a single-entry receiver list; an error is shown and the dialog stays open, success closes it.

**Refused when**

- Number or message is empty
- The server reports a sending error

**Evidence** [sms_manager.js L82–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sms_manager.js#L82-L115) `<module>`

---

<a id="e-misc-130"></a>

### E-MISC-130 · Sidebar banners for CRM and Helpdesk

`integration` · trigger `client` · applies to CRM, Support · confidence high

Two sidebar entries are registered: in the CRM module for the `crm` app and in the Support module for the `helpdesk` app. Each offers to switch to the app when installed and otherwise shows a promotional message with a link to the vendor's site.

**Evidence** [sidebar_banners.js L6–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sidebar_banners.js#L6-L36) `<module>`

---

<a id="e-misc-131"></a>

### E-MISC-131 · Phone call button on phone fields

`integration` · trigger `client` · applies to all transactions · confidence high

When a telephony call handler is registered, every Data field with options Phone, including read-only ones already displayed on the form, gets a call button that passes the field value and form to the handler. Without a handler no button appears.

**Evidence** [telephony.js L1–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/telephony.js#L1-L40) `<module>`

---

<a id="e-misc-132"></a>

### E-MISC-132 · Contact and Address link choices

`data-model` · trigger `client` · applies to Contact, Address · confidence high

On Contact, the link document type choices are limited to types having a `contact_html` or `company_description` field of type HTML or Text Editor. On Address, ticking or clearing `is_your_company_address` empties the `links` table; when ticked it adds one link to Company with the user's default company and limits link types to Company.

**Edge cases**

- Toggling the company-address flag discards existing links

**Evidence** [contact.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/contact.js#L1-L14) `<module>`; [address.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/address.js#L4-L24) `<module>`

---

<a id="e-misc-133"></a>

### E-MISC-133 · Newsletter naming series and website theme import

`defaulting` · trigger `client` · applies to Newsletter, Website Theme · confidence high

Newsletter forms apply the shared naming series visibility rule. When a Website Theme is validated in the browser and its `theme_scss` imports the framework website styles but not the ERP ones, an import line for the ERP website styles is appended.

**Evidence** [newsletter.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/newsletter.js#L4-L8) `<module>`; [website_theme.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/website_theme.js#L4-L15) `<module>`

---

<a id="e-misc-134"></a>

### E-MISC-134 · Desk asset bundles

`data-model` · trigger `client` · applies to all transactions · confidence high

The main desk bundle imports the shared utilities, stock reservation, queries, SMS manager, party utilities, stock, accounts, buying, sales, transaction and tax controllers, serial and batch and item selectors, payments, quick entry dialogs, help links, sidebar banners, dimension tree filter, telephony and call popup, barcode scanner, bulk transaction processing, CRM activities, unreconcile and ledger preview helpers, landed cost and demo helpers, the visual plant floor, and the financial statement, sales trend, purchase trend and subcontracting report filters. Four further bundles are loaded on demand: the point of sale screen (item selector, cart, item details, number pad, payment, past order list and summary, controller), the item dashboard with the warehouse capacity summary templates, the bank reconciliation helpers (data table, number card, dialog manager) and the BOM creator design view, exposed as `erpnext.manufacturing.BOMCreatorView`.

**Edge cases**

- The point of sale page, the Item form, the Stock Balance page, the Warehouse Capacity Summary page and the Bank Reconciliation Tool request these bundles with `frappe.require` when they need them.

**Evidence** [erpnext.bundle.js L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/erpnext.bundle.js#L1-L41) `<module>`; [point-of-sale.bundle.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/point-of-sale.bundle.js#L1-L8) `<module>`; [item-dashboard.bundle.js L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/item-dashboard.bundle.js#L1-L5) `<module>`; [bank-reconciliation-tool.bundle.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank-reconciliation-tool.bundle.js#L1-L3) `<module>`; [bom_creator.bundle.js L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_creator.bundle.js#L1-L5) `<module>`; [point_of_sale.js L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.js#L11-L11) `<module>`; [item.js L689–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L689-L689) `<module>`; [stock_balance.js L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L76-L76) `<module>`; [warehouse_capacity_summary.js L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.js#L82-L82) `<module>`; [bank_reconciliation_tool.js L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L46-L46) `<module>`

---

<a id="e-misc-135"></a>

### E-MISC-135 · Incoming call popup: opening and status titles

`integration` · trigger `client` · applies to Call Log · confidence high

On the realtime event `show_call_popup`, if the open popup belongs to the same call log (by `name`), its data is replaced and it is shown again; otherwise a new minimisable popup is created with an incoming-call sound, and a previous popup is not closed. The title and indicator follow the call status: Ringing or blank shows an incoming call from the linked contact's title or name, else the caller number (blinking blue); In Progress shows connected (green); No Answer or Missed shows missed (yellow); Completed, Busy or Failed shows ended (red); any other status is shown as is (blue). The linked contact is the first link of the call log whose type is Contact.

**Evidence** [call_popup.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L1-L23) `<module>`; [call_popup.js L25–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L25-L59) `<module>`; [call_popup.js L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L77-L86) `<module>`; [call_popup.js L228–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L228-L237) `<module>`

---

<a id="e-misc-136"></a>

### E-MISC-136 · Incoming call popup: actions and summary

`integration` · trigger `client` · applies to Call Log, Contact, Customer, Lead · confidence high

The popup shows the linked contact's name (or Unknown Caller) and the caller number, both read-only. A known caller gets an Open Contact button; an unknown one gets buttons that open a new unsaved Contact (number as a phone row flagged `is_primary_mobile_no`), a new Customer form with `mobile_no` filled, or a new Lead with `mobile_no`. Call type choices are submitted `Telephony Call Type` records. Save does nothing without a summary; otherwise `add_call_summary_and_call_type` receives the call log name, the summary and the optional call type, after which the popup closes and a saved alert links to the call log.

**Conditions**

- A call summary is required to save

**Evidence** [call_popup.js L103–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L103-L205) `<module>`; [call_popup.js L207–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L207-L226) `<module>`

---

<a id="e-misc-137"></a>

### E-MISC-137 · Incoming call popup: ending

`state` · trigger `client` · applies to Call Log · confidence medium

While a popup is open it listens for the ended and missed events of its call, keyed by the call log `id`. On either event a disconnect sound plays, the status is refreshed from the event's call log (the missed event shows it as Missed), a 60000 millisecond timer is started and the listeners are removed. When the timer fires, the popup is closed unless the dialog reports a `call_summary` value. Closing hides the popup and discards the reference to the current popup.

**Edge cases**

- The summary field belongs to the embedded field group while the timer asks the dialog, which is created without fields, so a typed but unsaved summary does not appear to prevent the close
- The timer of an older popup removes the reference even if a newer popup has replaced it

**Evidence** [call_popup.js L2–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L2-L23) `<module>`; [call_popup.js L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L61-L75) `<module>`; [call_popup.js L88–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L88-L101) `<module>`; [call_popup.js L164–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L164-L170) `<module>`

---

<a id="e-misc-138"></a>

### E-MISC-138 · Create Issue, Lead or Opportunity from an email

`automation` · trigger `client` · applies to Communication, Issue, Lead, Opportunity · confidence high

On email Communications, Create Issue is offered when the email is not already referenced to an Issue; Create Lead and Create Opportunity only for received emails not already referenced to a Lead or Opportunity. Each asks for confirmation, then calls the matching `make_..._from_communication` method and reloads. Opportunity creation also requires a company (default the user's) and links the created record.

**Conditions**

- `communication_medium` is Email

**Evidence** [communication.js L2–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/communication.js#L2-L62) `<module>`; [communication.js L64–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/communication.js#L64-L117) `<module>`

---

<a id="e-misc-139"></a>

### E-MISC-139 · Event participants

`data-model` · trigger `client` · applies to Event · confidence high

Event participant types are limited to Contact, Lead, Customer, Supplier, Employee and Sales Partner, and buttons add participants in bulk for Leads, Customers, Suppliers, Employees and Sales Partners.

**Evidence** [event.js L5–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/event.js#L5-L54) `<module>`

---

<a id="e-misc-140"></a>

### E-MISC-140 · Bulk creation of documents from a list view

`automation` · trigger `client` · applies to all transactions · confidence high

Bulk create confirms with the number of checked rows, then collects the checked rows whose `docstatus` is 0 into a list. Only when that list is empty (no checked row is a draft) does it call `transaction_processing` with all checked rows; a background notice is shown when more than 10 rows are checked. If any checked row is a draft, it refuses with a message that the selected document must be submitted. Rows whose `docstatus` is not 0, including cancelled ones, do not trigger the refusal and are sent. The confirmation prompt is shown before the draft check, and the refusal appears only after the user confirms.

**Refused when**

- Any selected row is still a draft

**Evidence** [bulk_transaction_processing.js L3–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bulk_transaction_processing.js#L3-L37) `<module>`

---

<a id="e-misc-141"></a>

### E-MISC-141 · CRM activities panel

`automation` · trigger `client` · applies to Lead, Opportunity, Prospect · confidence high

For a saved CRM record (nothing is loaded for a new one) the activities tab calls `get_open_activities` with the document type and name and renders open tasks, open events and the histories of both. The first time, the form footer is moved into the all-activities area, its new event button and comment box are hidden and the communications tab is selected. Ticking a task's completion box sets the `ToDo` status to Closed, and ticking an event's sets the `Event` status to Closed, then the tab reloads; unticking changes nothing. New Task and New Event open the interaction composer with the type preset to ToDo or Event and the type choice hidden (for a task the summary section is hidden too).

**Evidence** [crm_activities.js L6–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L6-L66) `<module>`; [crm_activities.js L68–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L68-L109) `<module>`

---

<a id="e-misc-142"></a>

### E-MISC-142 · CRM notes panel

`data-model` · trigger `client` · applies to Lead, Opportunity, Prospect · confidence high

Notes are sorted newest first by `added_on`, reordering the document's `notes` list itself. Adding opens a dialog with a mandatory rich text field with mentions and calls the document method `add_note`; the dialog closes whether or not the call succeeds. Editing opens a dialog pre-filled with the note's content (nothing opens when the content is empty; the field is not mandatory) and calls `edit_note` with the row id, closing only on success. Deleting calls `delete_note` with the row id at once, without a confirmation. The list is redrawn after each successful call.

**Evidence** [crm_activities.js L116–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L116-L181) `<module>`; [crm_activities.js L183–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L183-L240) `<module>`

---

<a id="e-misc-143"></a>

### E-MISC-143 · Trend and subcontracting report filters

`report` · trigger `client` · applies to Sales Order, Purchase Order, Subcontracting Inward Order · confidence high

Purchase trend reports require `company`, and offer `period` (Monthly default, Quarterly, Half-Yearly, Yearly), `fiscal_year` (current), `based_on` (Item default, Item Group, Supplier, Supplier Group, Project), `group_by` (blank, Item or Supplier) and items. Sales trend reports offer the same filters, except that their `company` filter is not marked mandatory, with based-on Item, Item Group, Customer, Customer Group, Territory or Project and group-by Item or Customer. Subcontracting inward reports require company, `from_date` (default one month ago) and `to_date` (today), with optional customer.

**Evidence** [purchase_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L66) `<module>`; [sales_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L66) `<module>`; [subcontracting_inward_report_filters.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/subcontracting_inward_report_filters.js#L1-L32) `<module>`

---

<a id="e-misc-144"></a>

### E-MISC-144 · Legacy stock grid valuation: receipts

`calculation` · trigger `client` · applies to Stock Ledger Entry · confidence high

The client-side stock grid keeps a quantity, a value and a list of FIFO layers per item and warehouse, all starting empty. For an entry with `qty` above 0, the added value is `incoming_rate` times the quantity. If the balance quantity is negative, only the part that lifts the balance above 0 is valued. A serialised receipt instead adds the sum of the stored rates of its serial numbers. A layer of the valued quantity at `incoming_rate` is added when that quantity is not 0. Balance quantity and value are then updated.

**Open questions**

- No script in the repository was found that includes or instantiates this legacy grid, so it appears unused.

**Formula**

valued quantity = qty when the balance quantity is 0 or more, else max(balance quantity + qty, 0); value change = incoming_rate * valued quantity (non-serialised)

**Evidence** [stock_grid_report.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L5-L14) `<module>`; [stock_grid_report.js L16–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L16-L40) `<module>`; [stock_grid_report.js L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L60-L63) `<module>`

---

<a id="e-misc-145"></a>

### E-MISC-145 · Legacy stock analytics grid: filters and columns

`report` · trigger `client` · applies to Stock Ledger Entry, Item · confidence high

The legacy stock analytics grid lists items in the item group tree with filters for Value or Quantity, brand, warehouse, from date, to date and range (Daily, Weekly, Monthly, Quarterly or Yearly; initially Monthly). Columns are item, brand, UOM, a hidden opening column and one column per period. Changing value or quantity, brand, warehouse or range refreshes the grid. The brand filter keeps items of the chosen brand, plus rows flagged to be shown. Clicking a leaf item opens the Stock Ledger report for that item and the chosen dates.

**Open questions**

- No script in the repository was found that instantiates `erpnext.StockAnalytics`, so it appears unused.

**Evidence** [stock_analytics.js L4–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L4-L88) `<module>`; [stock_analytics.js L90–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L90-L119) `<module>`; [stock_analytics.js L233–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L233-L240) `<module>`

---

<a id="e-misc-146"></a>

### E-MISC-146 · Legacy stock analytics grid: period movements

`calculation` · trigger `client` · applies to Stock Ledger Entry · confidence high

Stock ledger entries are processed in the order supplied, keeping only the chosen warehouse if one is selected. In value mode each entry's change comes from the grid valuation rules, using the item's valuation method, else the system default; FIFO applies only when that method is FIFO. A Stock Reconciliation instead changes the item by `qty_after_transaction` times `valuation_rate` minus the item's running figure, and resets that warehouse's layers, quantity and value. In quantity mode the change is the entry's `qty`, or for a reconciliation `qty_after_transaction` minus the running figure. A change dated before the from date goes to opening, one up to the to date goes to its period column, and processing stops at the first later entry.

**Edge cases**

- The running figure is kept per item across warehouses, so with all warehouses a reconciliation compares one warehouse's balance with the item total.
- Entry date and time are compared with the to date parsed as a date only, so entries later in the day on the to date may be left out.

**Open questions**

- Whether the parsed to date is midnight depends on framework date parsing outside the repository.

**Evidence** [stock_analytics.js L153–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L153-L206) `<module>`

---

<a id="e-misc-147"></a>

### E-MISC-147 · Stock balance report filter definitions

`report` · trigger `client` · applies to Stock Ledger Entry · confidence high

The shared stock balance settings define these filters: company (default company); from date (default one month before today) and to date (default today), both mandatory; item group; items, restricted to stock items and the chosen item group, showing the first 10 matches; warehouses, restricted by the chosen warehouse type and company; warehouse type; valuation field type (Currency by default, or Float); include UOM; show alternate UOM balance (default 0); show variant attributes; show stock ageing data; ignore closing balance (default 0); include zero stock items (default 1); and show dimension wise stock (default 0).

**Open questions**

- No file in the repository calls `erpnext.get_stock_balance_report_settings` or imports this file, so whether these settings are in use is not established.

**Evidence** [stock_balance_report.js L3–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L3-L72) `<module>`; [stock_balance_report.js L73–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L73-L146) `<module>`

---

<a id="e-misc-148"></a>

### E-MISC-148 · Stock balance report formatting and ledger link

`report` · trigger `client` · applies to Stock Ledger Entry · confidence high

In the same shared settings, an `out_qty` above 0 is shown in red and an `in_qty` above 0 in green. A View Stock Ledger button opens the Stock Ledger report, passing the current report filter values.

**Open questions**

- No file in the repository calls these settings, so whether they are in use is not established.

**Evidence** [stock_balance_report.js L148–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L148-L166) `<module>`

---

<a id="e-misc-149"></a>

### E-MISC-149 · Financial statement filters and defaults

`report` · trigger `client` · applies to GL Entry · confidence high

Financial statement filters are `company` (default the user's default company, mandatory), optional `finance_book`, `filter_based_on` (Fiscal Year by default, or Date Range, mandatory), `periodicity` (Monthly, Quarterly, Half-Yearly or Yearly, default Yearly, mandatory), `presentation_currency` (hidden when a report template is set) and multi-select cost centres and projects of the company. Date Range shows and requires `period_start_date` and `period_end_date` and hides the fiscal years; Fiscal Year shows and requires `from_fiscal_year` and `to_fiscal_year` and hides the dates. Changing the mode refreshes the report unless refreshing is suppressed. Both fiscal year filters default to the fiscal year of today when one is found.

**Edge cases**

- The fiscal year lookup returns nothing before setup is complete, and for today it only reads the current fiscal year held by the session, so no default is set if today falls outside it.

**Evidence** [financial_statements.js L418–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L418-L515) `<module>`; [financial_statements.js L517–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L517-L551) `<module>`; [utils.js L546–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L546-L581) `<module>`

---

<a id="e-misc-150"></a>

### E-MISC-150 · Financial statement cell formatting: standard view

`report` · trigger `client` · applies to GL Entry · confidence high

A row is shown blank when it has no segment values and none of `account`, `accounts`, `child_accounts`, `account_name` or `section_name`. Without a report template and outside growth or margin cells, the name column (`account`) shows the section name, else account name, else the value, as a tree column, and links to the ledger when the row has `account` or `accounts`. Every cell of a row is bold when the row has neither `parent_account` nor `parent_section`, or is a group; such a cell is also red when `warn_if_negative` is set and its value is below 0. The tree opens to depth 3, using `parent_account` as the parent field.

**Edge cases**

- With a contains-type text filter, a name cell that does not contain the filter text is returned as plain text, with no link or formatting.
- The red warning is applied only inside rows that are bold.

**Evidence** [financial_statements.js L17–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L17-L39) `<module>`; [financial_statements.js L252–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L252-L286) `<module>`; [financial_statements.js L328–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L328-L331) `<module>`

---

<a id="e-misc-151"></a>

### E-MISC-151 · Financial statement cell formatting: report templates

`report` · trigger `client` · applies to GL Entry, Financial Report Template · confidence high

With a report template, a column named with a `seg_N_` prefix takes its formatting from that segment's values, otherwise from the row. The account column shows the section name, else account name, else the segment's account name, else the value, and is empty if none exists. It links to the ledger for detail rows, or rows built from account filters that have child accounts, passing the child accounts (else the account), the row's from and to dates or period dates, account type and company. Detail rows, or rows with a configured prefix, are prefixed with that prefix or a bullet. With exactly one segment the column is a tree; otherwise it is indented 4 spaces per indent level. Value columns are empty on blank lines, use the row's field type if set, and apply bold, italic, the configured colour, or red for a negative number when `warn_if_negative` is set. Choosing a template also disables the report's custom PDF format.

**Evidence** [financial_statements.js L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L12-L15) `<module>`; [financial_statements.js L72–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L72-L120) `<module>`; [financial_statements.js L122–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L122-L183) `<module>`; [financial_statements.js L185–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L185-L220) `<module>`

---

<a id="e-misc-152"></a>

### E-MISC-152 · Financial statement drill-down to ledger or ageing

`report` · trigger `client` · applies to GL Entry, Account · confidence high

Clicking a linked account does nothing unless the row has `account` or `accounts`. Otherwise it opens General Ledger with that account, the company, the row's from and to dates (falling back to its year start and end dates), the selected project and cost centre, and every other non-empty multi-select filter. If the account type is Payable or Receivable, Accounts Payable or Accounts Receivable is opened instead, with `party_account` set to the row's `account` and `report_date` to its year end date.

**Edge cases**

- Rows from a report template pass no year end date, so the payable or receivable report gets no report date from the link.

**Evidence** [financial_statements.js L287–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L287-L327) `<module>`; [financial_statements.js L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L138-L147) `<module>`

---

<a id="e-misc-153"></a>

### E-MISC-153 · Accounting dimension choices for statements

`report` · trigger `client` · applies to Accounting Dimension · confidence high

The dimension selector of the Balance Sheet, Profit and Loss and Cash Flow reports starts with blank, Cost Center and Project. The document type of every dimension returned by `get_dimensions_for_user` is appended to the same list when the call comes back.

**Edge cases**

- The list is returned before the server answers, so user-defined dimensions appear only after the call completes.

**Evidence** [financial_statements.js L401–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L401-L415) `<module>`; [balance_sheet.js L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L15-L15) `<module>`; [profit_and_loss_statement.js L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.js#L15-L15) `<module>`; [cash_flow.js L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L24-L24) `<module>`

---

<a id="e-misc-154"></a>

### E-MISC-154 · Setup wizard: slides and when they are added

`automation` · trigger `client` · applies to Company · confidence high

Opening the setup wizard page redirects to the desk when a default company already exists. Before the wizard loads, no ERP slides are added if the ERP app is already listed among the apps that completed setup. Otherwise the persona and organization slides are added, but the persona slide is left out in an HR-only setup (`hr_only_setup`).

**Evidence** [setup_wizard.js L3–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L3-L24) `<module>`; [setup_wizard.js L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L26-L29) `<module>`; [setup_wizard.js L122–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L122-L122) `<module>`

---

<a id="e-misc-155"></a>

### E-MISC-155 · Setup wizard: persona questions and module preselection

`defaulting` · trigger `client` · applies to Company · confidence high

The persona slide requires the industry and optionally asks who the system is for, team size and current system, with module checkboxes for accounting, stock, manufacturing and projects. Each change of industry sets all four checkboxes, overwriting manual choices. Manufacturing and Food &amp; Beverage tick accounting, stock and manufacturing; Retail, Wholesale / Distribution, E-commerce, Healthcare and Agriculture tick accounting and stock; Services / Consulting, Technology / Software, Education and Non Profit tick accounting and projects; Construction / Real Estate ticks accounting, stock and projects; Other or a blank choice ticks accounting only.

**Evidence** [setup_wizard.js L29–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L29-L119) `<module>`; [setup_wizard.js L344–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L344-L357) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-156"></a>

### E-MISC-156 · Setup wizard: company name and abbreviation checks

`validation` · trigger `client` · applies to Company · confidence high

The organization slide will not advance when the company name equals the word company in any letter case, when the abbreviation is empty, or when it is longer than 10 characters. Typing a company name proposes an abbreviation from the first character of each space-separated word, cut to 10 characters and upper-cased. Changing the abbreviation to more than 10 characters shows a warning and truncates it. The name and abbreviation are prefilled from the system defaults when present.

**Conditions**

- The financial year date check passes first

**Refused when**

- The company name is the word Company (any case): the user is asked to pick another name.
- The abbreviation is empty: the slide does not advance, without a message.
- The abbreviation is longer than 10 characters at validation: the slide does not advance, without a message.

**Edge cases**

- A manually typed abbreviation is not upper-cased.

**Evidence** [setup_wizard.js L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L126-L138) `<module>`; [setup_wizard.js L162–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L162-L179) `<module>`; [setup_wizard.js L249–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L249-L275) `<module>`

---

<a id="e-misc-157"></a>

### E-MISC-157 · Setup wizard: financial year dates

`defaulting` · trigger `client` · applies to Fiscal Year · confidence high

Each time the organization slide is shown, and only if a country is known (wizard value, else system default), the financial year dates are reset from the country's start and end month and day; an unlisted country uses 01-01 to 12-31 of the current year. For a listed country the end falls in the following year. If the start date built with the current year is after today, the start moves to the previous year and the end to the current year. When the user changes the start date, the end date becomes 12 months later minus 1 day. The end date field is hidden but required, and an invalid date or a start after the end blocks the slide.

**Refused when**

- The start or end date is invalid, or the start is after the end: the user is asked to enter a valid financial year start.

**Edge cases**

- Because the dates are reset whenever the slide is shown, a manually chosen date is overwritten on returning to the slide.

**Formula**

fy_end = add_days(add_months(fy_start, 12), -1)

**Evidence** [setup_wizard.js L148–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L148-L160) `<module>`; [setup_wizard.js L181–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L181-L215) `<module>`; [setup_wizard.js L236–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L236-L240) `<module>`

---

<a id="e-misc-158"></a>

### E-MISC-158 · Setup wizard: chart of accounts choice and preview

`integration` · trigger `client` · applies to Account · confidence high

When the organization slide is shown and a country is known, the chart of accounts choices are replaced with the answer of `get_charts_for_country`, asked with standard charts included. View Chart of Accounts does nothing unless a chart is selected; otherwise it opens a read-only account tree served by `get_coa` for that chart, expanded fully on opening, with Expand All and Collapse All buttons.

**Evidence** [setup_wizard.js L217–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L217-L232) `<module>`; [setup_wizard.js L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L242-L247) `<module>`; [setup_wizard.js L277–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L277-L340) `<module>`

---

<a id="e-misc-159"></a>

### E-MISC-159 · Visual plant floor: data, filters and refresh

`report` · trigger `client` · applies to Workstation, Plant Floor · confidence high

The plant floor view shows the workstations returned by `get_workstations`. The page version has a mandatory `plant_floor` filter and optional machine type, machine (choices limited to the selected type) and status (blank, Production, Off, Idle, Problem, Maintenance, Setup). Changing any filter, or choosing Refresh from the menu, fetches again with all four values, but only when a plant floor is selected. The embedded version on a Plant Floor form has no filters or menu and loads once for that floor. Clicking a workstation image opens the Workstation form.

**Edge cases**

- Clearing the plant floor leaves the previously drawn workstations on screen.
- The server method also requires read permission on Workstation, returns nothing without a plant floor and excludes disabled workstations.

**Evidence** [visual_plant.js L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L1-L13) `<module>`; [visual_plant.js L38–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L38-L133) `<module>`; [visual_plant.js L135–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L135-L175) `<module>`; [plant_floor.js L58–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L58-L62) `<module>`; [workstation.py L475–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L475-L488) `get_workstations`

---

<a id="e-misc-160"></a>

### E-MISC-160 · Visual plant floor: live updates

`automation` · trigger `client` · applies to Workstation · confidence high

Each time the Visual Plant Floor page is shown, it subscribes to Workstation list updates and fetches the workstations again. A list update for Workstation redraws the view only while the current route is `visual-plant-floor`. Any earlier handler is removed first, so only one is registered.

**Evidence** [visual_plant.js L15–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L15-L26) `<module>`; [visual_plant_floor.js L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/visual_plant_floor/visual_plant_floor.js#L14-L17) `<module>`

---

<a id="e-misc-161"></a>

### E-MISC-161 · Timesheet timer: starting a time log

`automation` · trigger `client` · applies to Timesheet · confidence high

The timer dialog requires an activity type and takes project, task and expected hours; for an existing row they are pre-filled from the row, otherwise project defaults to the parent project. Pressing Start without an existing row does nothing if the mandatory value is missing; otherwise it empties the table when its only row has neither activity type nor `from_time`, adds a `Timesheet Detail` row with system time as `from_time` and `completed` 0, sets `to_time` that many hours later when expected hours are given, saves the timesheet and starts counting. Opening the timer for an existing row hides Start, shows Complete and counts on at once from the elapsed seconds the caller supplies (default 0).

**Evidence** [timer.js L3–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L3-L50) `<module>`; [timer.js L53–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L53-L113) `<module>`

---

<a id="e-misc-162"></a>

### E-MISC-162 · Timesheet timer: completion, alerts and reset

`calculation` · trigger `client` · applies to Timesheet · confidence high

The stopwatch adds 1 second on each one-second tick and shows hours, minutes and seconds padded to two digits. When the dialog's expected hours are above 0 and the elapsed seconds reach that value times 3600, a sound plays and a message is shown, once per dialog. Complete writes to the timer's row `completed` 1, the dialog's activity type, project, task and expected hours, and `to_time` equal to the current system time (replacing any planned end), saves the timesheet, resets the counter and closes the dialog. The counter is also reset, without completing the row, when no modal dialog is visible any more or hours exceed 99999; a reset returns the Start button, which would then add another row.

**Formula**

alert when elapsed &gt;= expected_hours * 3600

**Evidence** [timer.js L115–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L115-L129) `<module>`; [timer.js L131–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L131-L174) `<module>`; [timer.js L74–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L74-L113) `<module>`

---

<a id="e-misc-163"></a>

### E-MISC-163 · Party items tab: visibility and frequently bought list

`permission` · trigger `client` · applies to Customer, Supplier, Item, Sales Order, Purchase Order · confidence high

On a party form's items tab, the frequently bought list is shown only if the user can read both Item and the party's order type (Sales Order for a customer, Purchase Order for a supplier), and the restriction section only if the user can read `Party Specific Item`; the tab is hidden when neither holds. Lists load only while `items_tab` is active. The frequently bought list takes `get_frequently_ordered_items` for the party, 5 per page without search, with item code, name (flagged when disabled), order count and last ordered date. A non-zero order count opens the submitted orders of this party containing the item. The last ordered date shows a dash when empty, Today, the formatted date when in the future, else a relative time.

**Evidence** [party_items.js L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L8-L52) `<module>`; [party_items.js L212–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L212-L261) `<module>`; [customer.js L259–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L259-L261) `<module>`; [supplier.js L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L191-L193) `<module>`

---

<a id="e-misc-164"></a>

### E-MISC-164 · Party items tab: adding and removing restrictions

`data-model` · trigger `client` · applies to Party Specific Item · confidence high

Adding a restriction (offered only with create permission on `Party Specific Item`) asks for a base of Item (default), Item Group (covering sub-groups) or Brand and a mandatory value; changing the base clears the value. The item picker uses `party_item_query` with the party type and party. The record is inserted as a `Party Specific Item` for this party and the list refreshed. When the party has no rule yet, the dialog first warns that only listed items will be selectable afterwards. Removal is offered only with delete permission and only for rules that are not inherited; it asks for confirmation, deletes the record and refreshes the list.

**Conditions**

- Create permission on `Party Specific Item` to add
- Delete permission on `Party Specific Item` to remove
- The rule row has no `party` value, i.e. it is not inherited, to remove

**Evidence** [party_items.js L8–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L8-L13) `<module>`; [party_items.js L71–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L71-L75) `<module>`; [party_items.js L109–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L109-L111) `<module>`; [party_items.js L129–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L129-L202) `<module>`; [party_items.js L263–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L263-L297) `<module>`

---

<a id="e-misc-165"></a>

### E-MISC-165 · Party items tab: drill-down from a rule's item count

`report` · trigger `client` · applies to Party Specific Item, Item · confidence high

Clicking the item count of an Item Group or Brand rule with a non-zero count opens the Item list limited to items with `disabled` 0, either of that brand or of that item group including its descendants. Clicking the count of an item rule does nothing.

**Evidence** [party_items.js L92–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L92-L105) `<module>`; [party_items.js L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L204-L210) `<module>`

---

<a id="e-misc-166"></a>

### E-MISC-166 · Party overview tab: activation, permissions and saved choices

`report` · trigger `client` · applies to Customer, Supplier · confidence high

An overview is set up only for a saved Customer or Supplier whose form has the `overview_html` field, and is refreshed on each form refresh and shown on tab change. The overview tab of a party form loads only while `overview_tab` is the active tab and a refresh is pending. The page is rebuilt when the shown party changes; a refresh of the same party only reloads the company list. A rebuild takes the company from the saved choice, else the user default `Company`, and the period from the saved choice if it is one of Current Fiscal Year, Last 12 Months, This Quarter and Last Fiscal Year, else Current Fiscal Year; the document type filter starts at All. Company and period choices are saved in browser storage per party type. The period control, the balances, the position cards and the trend require read permission on both the party's invoice type and `GL Entry`.

**Conditions**

- The form's active tab is `overview_tab`
- A refresh is pending

**Edge cases**

- The company control is hidden when only one company exists, and the whole header is hidden when in addition the user lacks the accounting read permissions.
- Changing the company saves it and reloads both the overview and the balances and the recent list; changing the period saves it and reloads only the overview. Choosing the current value again does nothing, and company changes are ignored until the company list has arrived.
- Errors from browser storage are swallowed, so choices are then not remembered.

**Evidence** [party_overview.js L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L3-L4) `<module>`; [party_overview.js L24–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L24-L60) `<module>`; [party_overview.js L62–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L62-L125) `<module>`; [party_overview.js L298–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L298-L305) `<module>`; [party_overview.js L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L274-L281) `<module>`; [customer_overview.js L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L13-L22) `<module>`; [supplier_overview.js L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L13-L22) `<module>`

---

<a id="e-misc-167"></a>

### E-MISC-167 · Party overview: recent transactions list

`report` · trigger `client` · applies to Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

Recent transactions come from `get_<party type>_transactions` for the party, the selected company and the selected document type, limited to 10. The type filter offers All Document Types plus Sales Invoice, Sales Order and Payment Entry for a customer, or Purchase Invoice, Purchase Order, Purchase Receipt and Payment Entry for a supplier; changing it reloads the list. Columns are the document (linked), type, date, status badge, amount and an outstanding column labelled Receivable or Payable. The outstanding cell shows a dash when the value is missing or not above 0, and is red when the status is Overdue. Badge colours are: Paid and Completed green; Submitted and To Bill blue; Unpaid, Partly Paid, Partly Billed, To Deliver, To Deliver and Bill, To Receive, To Receive and Bill and To Pay orange; Overdue red; Return, Closed and any other status gray.

**Conditions**

- With no company selected the list is empty and no request is sent

**Evidence** [party_overview.js L5–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L5-L22) `<module>`; [party_overview.js L464–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L464-L547) `<module>`; [customer_overview.js L33–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L33-L34) `<module>`; [supplier_overview.js L33–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L33-L34) `<module>`

---

<a id="e-misc-168"></a>

### E-MISC-168 · Party overview: open pipeline cards

`report` · trigger `client` · applies to Customer, Supplier · confidence high

The Open Pipeline section shows loading cards while the overview loads. After that it shows only the cards for which the answer carries data. Each card shows the value rounded to 0 decimals, and as caption the card's own count text when the count is non-zero, else its empty text or None open. Clicking a card opens the list of the matching documents with the card's filters. When no card has data, the overview error text is shown instead, followed by nothing else.

**Edge cases**

- The error text also appears when the request succeeded but no card has data.

**Evidence** [party_overview.js L413–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L413-L438) `<module>`; [party_overview.js L590–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L590-L593) `<module>`

---

<a id="e-misc-169"></a>

### E-MISC-169 · Customer overview: Net Sales, Receivable and Overdue cards

`report` · trigger `client` · applies to Customer, Sales Invoice · confidence high

Net Sales shows the value for the chosen period at 0 decimals, the change since last year and the invoice count, or a note that there are no invoices in the period; clicking it opens Sales Analytics. Receivable shows the outstanding amount with the unpaid invoice count and days to pay, or Nothing unpaid. Overdue shows the overdue amount with the change since last month, and Nothing overdue when it is zero. The change indicator is omitted when the server returns no change value.

**Conditions**

- The user can read Sales Invoice and `GL Entry` (the permission is decided on the shared overview tab)

**Edge cases**

- If the overview call fails or reports an error for its `position` section, Net Sales shows a dash with a could-not-load caption; if the figure is missing it shows no value.
- A not-available balance answer removes the Receivable, Overdue and Advances cards. A failed balance call shows them as dashes with a could-not-load caption.

**Evidence** [customer_overview.js L44–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L44-L89) `<module>`; [customer_overview.js L111–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L111-L116) `<module>`; [party_overview.js L24–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L24-L30) `<module>`; [party_overview.js L283–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L283-L290) `<module>`

---

<a id="e-misc-170"></a>

### E-MISC-170 · Customer overview: credit limit panel

`calculation` · trigger `client` · applies to Customer · confidence high

The credit panel reads the limit and used credit from the balance answer, with used credit floored at 0. When a limit exists and usage is known it states used of limit in short amounts, and users with write permission on the customer get an edit button. If usage is missing the panel says it is unavailable with the user's permissions. With no limit (zero) it shows a No credit limit state for the selected company, with a set button only for users with write permission. Otherwise a donut shows Overdue, Not due, Unbilled orders and Available, drawing only slices above 0; its centre reads used when used exceeds the limit, and a note then states the excess.

**Formula**

used = max(returned used, 0); receivable = min(max(outstanding, 0), used); overdue = min(max(returned overdue, 0), receivable); not due = receivable - overdue; unbilled = used - receivable; available = limit - used; excess = used - limit when used &gt; limit

**Evidence** [customer_overview.js L152–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L152-L207) `<module>`; [customer_overview.js L209–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L209-L222) `<module>`

---

<a id="e-misc-171"></a>

### E-MISC-171 · Customer overview: editing the credit limit

`state` · trigger `client` · applies to Customer · confidence high

Editing the credit limit is refused while the customer form has unsaved changes; this is checked when the prompt is opened and again when the value is saved. The prompt defaults to the current `credit_limits` row of the selected company, or 0. Saving writes the entered value into that row, adding a row for the company if there is none, and saves the whole customer. A value of 0 is described to the user as falling back to the Customer Group or Company limit. If the save fails, an added row is removed or the previous value restored, the form is marked unchanged and redrawn. A success message is shown only when the save returns no exception and the form is clean.

**Refused when**

- The form has unsaved changes when the user starts editing: they are told to save or discard those changes first.
- The form has unsaved changes when the prompted value is submitted: the same message is shown and nothing is saved.

**Evidence** [customer_overview.js L224–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L224-L248) `<module>`; [customer_overview.js L250–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L250-L277) `<module>`

---

<a id="e-misc-172"></a>

### E-MISC-172 · Customer overview: pipeline cards and their drill-down filters

`report` · trigger `client` · applies to Customer, Quotation, Sales Order, Sales Invoice · confidence high

Each pipeline card appears only if the user may read its document type, and Unpaid Invoices only with the accounting permissions. Open Quotations lists quotations to this customer in the company with status Open. Pending Delivery and Pending Billing list submitted sales orders whose status is not Closed, Completed or On Hold, with `per_delivered` below 100 and `skip_delivery_note` 0 for delivery, or `per_billed` below 100 for billing. Unpaid Invoices lists submitted non-return invoices with `outstanding_amount` above 0. Captions show the count, plus orders past their promised date for delivery and the overdue count for invoices; the empty texts say nothing to deliver, bill or pay. When both delivery and billing have a non-zero count, a note warns that one order may appear in both.

**Edge cases**

- The card values and counts are computed by the server; these filters only drive the list opened on click and may be checked against the server method.

**Evidence** [customer_overview.js L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L1-L11) `<module>`; [customer_overview.js L280–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L280-L346) `<module>`

---

<a id="e-misc-173"></a>

### E-MISC-173 · Supplier overview: Net Purchases, Payable and Overdue cards

`report` · trigger `client` · applies to Supplier, Purchase Invoice · confidence high

Net Purchases shows the value for the chosen period at 0 decimals, the change since last year and the bill count, or a note that there are no bills in the period; clicking it opens Purchase Analytics for this supplier, company and period, by value. Payable shows the outstanding amount with the unpaid count and days to pay, or Nothing unpaid. Overdue shows the overdue amount, the change since last month, and Nothing overdue when zero.

**Edge cases**

- A failed overview or an error in its `position` section shows Net Purchases as a dash; a missing figure shows no value.
- A not-available balance answer removes all three balance cards, and a failed call shows them as dashes with a could-not-load caption.

**Evidence** [supplier_overview.js L48–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L48-L94) `<module>`; [supplier_overview.js L264–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L264-L276) `<module>`

---

<a id="e-misc-174"></a>

### E-MISC-174 · BOM designer tree: structure and selection

`report` · trigger `client` · applies to BOM Creator · confidence high

The design tree lists the finished good as node 0 and, under each node, its parts in the order of the `items` table. The finished good row shows `design_name` (else `item_name`), its item, its quantity and `raw_material_cost` as the amount. A part row shows `part_name` (else `part_number`), item, quantity, UOM and `amount`, with amounts formatted in the document `currency` and blank values counted as 0. A part that has children or uses an existing BOM is shown bold and, unless excluded, can be collapsed. An excluded part (`exclude_from_bom`) is struck through and faded; it still shows its quantity and UOM as plain text but no item, amount or descendants.

**Conditions**

- The design view is showing the tree, that is, semi-finished goods are not tracked ([E-MISC-182](/kb/rules/e-misc-2/#e-misc-182)).

**Edge cases**

- A part is shown as an assembly when it has any child row, including children that are all excluded.
- A green dot marks a part whose `change_type` is Added and an orange dot one whose `change_type` is Quantity Changed; other values have no dot.
- Clicking anywhere on a row except an input or button highlights that node. The finished good row is never given the selected background.

**Porting notes**

- Which nodes are collapsed is kept only in the browser and is not saved with the document.

**Evidence** [bom_tree.js L44–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L44-L101) `<module>`; [bom_tree.js L118–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L118-L149) `<module>`; [bom_tree.js L696–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L696-L701) `<module>`; [bom_tree.js L14–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L14-L28) `<module>`; [bom_tree.js L299–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L299-L304) `<module>`; [bom_tree.js L397–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L397-L399) `<module>`; [bom_tree.js L683–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L683-L689) `<module>`

---

<a id="e-misc-175"></a>

### E-MISC-175 · BOM designer tree: quantity edits

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

Editing a part's quantity stores the typed number in the part's `qty` and marks the document unsaved. Editing the finished good quantity sets `qty` on the document, and an entry that reads as 0 or blank is replaced by 1. Choosing a UOM for a part sets `uom` and resets `conversion_factor` to 0, so that it can be recomputed when the document is saved. Inputs and the UOM picker exist only while the view is editable ([E-MISC-182](/kb/rules/e-misc-2/#e-misc-182)); otherwise the values are plain text.

**Conditions**

- The view is editable.
- The UOM picker is offered only for a part that has an `item_code` and is not excluded.

**Edge cases**

- The browser does not refuse a zero or negative quantity on a part, or a negative finished good quantity.
- The UOM choices come from `get_item_uom_query` filtered by the part's item.
- A part that did not come from manual entry (`source` is not Manual), has a non-zero `design_quantity` and has a different `qty` shows an orange marker and a tooltip with the design file quantity.
- A blank finished good `qty` is displayed as 1.

**Porting notes**

- That the server recomputes the conversion factor on save is behaviour of the BOM Creator controller, outside this file.

**Evidence** [bom_tree.js L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L29-L37) `<module>`; [bom_tree.js L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L95-L101) `<module>`; [bom_tree.js L268–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L268-L292) `<module>`; [bom_tree.js L472–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L472-L485) `<module>`; [bom_tree.js L643–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L643-L647) `<module>`

---

<a id="e-misc-176"></a>

### E-MISC-176 · BOM designer tree: parts supplied by an existing BOM

`state` · trigger `client` · applies to BOM Creator, BOM · confidence high

A part is supplied by an existing BOM in the tree when it has a `bom_no`, is neither marked `do_not_explode` nor `exclude_from_bom`, and has no child part that is not excluded. The materials of that BOM are then fetched with `get_bom_tree` and listed read-only under the part with locked quantity, add and remove controls, and adding a material under the part itself is also locked. Only the direct lines of the BOM are listed, because sub-assembly expansion is not requested.

**Conditions**

- The part is not excluded and not collapsed.

**Steps**

1. The fetched lines are cached per BOM number for as long as the view lives.
2. The server checks read permission on the BOM and returns each line's quantity divided by the BOM `quantity` (a blank BOM quantity counts as 1), so the figures are per one unit of that BOM.
3. After loading, images of items not yet cached are loaded, which redraws the view; otherwise the view is redrawn directly.

**Refused when**

- The server refuses `get_bom_tree` when the user has no read permission on the BOM.

**Edge cases**

- The quantities shown are not multiplied by the part's own quantity.
- While a fetch is pending, or after it fails, no lines are shown; the empty cache entry stops a second request for the same BOM.
- A part that uses an existing BOM lists the BOM lines in place of its child rows, so excluded children under it are not shown and cannot be added back until the BOM is removed.

**Formula**

shown quantity = BOM line qty / (BOM quantity or 1)

**Evidence** [bom_tree.js L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L63-L77) `<module>`; [bom_tree.js L156–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L156-L171) `<module>`; [bom_tree.js L183–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L183-L229) `<module>`; [bom_creator.py L532–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L532-L535) `get_bom_tree`; [bom_creator.py L538–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L538-L562) `get_bom_rows`

---

<a id="e-misc-177"></a>

### E-MISC-177 · BOM designer tree: removing, excluding and restoring parts

`state` · trigger `client` · applies to BOM Creator · confidence high

A manually added part (`source` is Manual) is removed by deleting its row together with every descendant row. A part from any other source gets a Remove from BOM action instead, which sets `exclude_from_bom` to 1; an excluded part offers only Add Back to BOM, which sets it to 0. Each of these marks the document unsaved.

**Conditions**

- The view is editable.

**Edge cases**

- Deleting a manual part deletes all its descendants whatever their source, so design-file rows placed under a manual part are permanently removed with it.
- Excluding a part does not set the flag on its descendants; they are hidden in the tree and treated as excluded because an ancestor is excluded ([E-MISC-183](/kb/rules/e-misc-2/#e-misc-183)).
- No confirmation is asked before any of these actions.

**Evidence** [bom_tree.js L151–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L151-L165) `<module>`; [bom_tree.js L649–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L649-L670) `<module>`; [bom_tree.js L677–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L677-L681) `<module>`; [bom_tree.js L643–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L643-L647) `<module>`

---

<a id="e-misc-178"></a>

### E-MISC-178 · BOM designer tree: adding materials

`defaulting` · trigger `client` · applies to BOM Creator, Item · confidence high

Adding a material under a node appends a `BOM Creator Item` row whose `node_id` is one above the highest existing id, with that `parent_node_id`, the item code as `part_number` and `item_code`, the item name (else the code) as `part_name`, the item name, the item's stock UOM, `qty` 1 and `source` Manual. The document is marked unsaved and the add field stays open for the next material. Assigning an item to an existing part sets `item_code`, `item_name` and `uom` (the item's stock UOM) and clears `bom_no`; assigning at the finished good node sets the document `item_code`.

**Edge cases**

- Assigning a different item to a part leaves its `qty`, `part_name`, `part_number` and conversion factor unchanged.
- The plus button of a row opens the add field under it, and choosing it again closes it. Escape or the Close button also closes it. Opening it expands the node.

**Formula**

node_id = max(existing node_id, 0) + 1

**Evidence** [bom_tree.js L505–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L505-L522) `<module>`; [bom_tree.js L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L618-L641) `<module>`; [bom_tree.js L672–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L672-L675) `<module>`; [bom_tree.js L24–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L24-L28) `<module>`

---

<a id="e-misc-179"></a>

### E-MISC-179 · BOM designer tree: get items from a BOM

`automation` · trigger `client` · applies to BOM Creator, BOM · confidence high

Get Items from BOM asks for a submitted BOM of the node's item (defaulting to the item's `default_bom`) and whether to include the items of sub-assemblies. The lines returned by `get_bom_tree` are appended under the node, recursively for any children, as new manual rows: `part_number` is the item code, `part_name` the item name else the code, and the other values are those returned by the server. The node is expanded, the document is marked unsaved and the total number of rows added, descendants included, is reported.

**Conditions**

- The view is editable.
- The node has an item, is not excluded and does not already use an existing BOM ([E-MISC-604](/kb/rules/e-misc-5/#e-misc-604)).

**Steps**

1. The server divides each quantity by the BOM `quantity` (blank as 1).
2. With sub-assemblies requested, a line with a `bom_no` not already on the current path is expanded into children, loses its `bom_no` and gets `do_not_explode` 1; a line without a BOM also gets `do_not_explode` 1; other lines keep their BOM and flag.
3. Each returned line also carries `description`, `uom`, `conversion_factor`, `is_phantom_item` and `sourced_by_supplier`.

**Refused when**

- The server refuses when the user lacks read permission on the BOM or on a sub-assembly BOM being expanded.

**Edge cases**

- Existing parts under the node are neither removed nor merged, so repeating the action duplicates the lines.
- The BOM field is mandatory.

**Evidence** [bom_tree.js L524–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L524-L562) `<module>`; [bom_tree.js L601–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L601-L616) `<module>`; [bom_creator.py L532–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L532-L535) `get_bom_tree`; [bom_creator.py L538–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L538-L562) `get_bom_rows`

---

<a id="e-misc-180"></a>

### E-MISC-180 · BOM designer tree: include an existing BOM

`state` · trigger `client` · applies to BOM Creator, BOM · confidence high

Include Existing BOM (or Change Existing BOM) asks for a submitted and active BOM of the part's item, defaulting to the part's current `bom_no` and otherwise the item's `default_bom`, and warns when the part still has included children. On confirmation each included direct child is removed: a manual child is deleted with all its descendants, and any other child is marked `exclude_from_bom`. The part is then expanded and gets the chosen `bom_no` with `do_not_explode` 0. Remove Existing BOM does the reverse: it clears `bom_no` and sets `do_not_explode` to 1.

**Conditions**

- The view is editable.
- The action is offered on a part, not on the finished good.

**Edge cases**

- Children excluded this way are hidden while the part uses the existing BOM and stay excluded after the BOM is removed.

**Evidence** [bom_tree.js L564–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L564-L599) `<module>`; [bom_tree.js L322–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L322-L340) `<module>`; [bom_tree.js L677–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L677-L681) `<module>`; [bom_tree.js L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L63-L77) `<module>`

---

<a id="e-misc-181"></a>

### E-MISC-181 · BOM designer tree: item images and 3D model upload

`integration` · trigger `client` · applies to BOM Creator, Item · confidence high

A node with an item can set the item's image. When the node has 3D geometry ([E-MISC-186](/kb/rules/e-misc-2/#e-misc-186)) a picture is captured from the model and saved on the item, and an update message is shown; otherwise the user uploads an image file that is attached to the Item's `image` field. A manual part can be given its own 3D model (`.step`, `.stp`, `.stl` or `.glb`), whose file address is stored in `model_file`; once it has one, the menu entry starts placement ([E-MISC-196](/kb/rules/e-misc-2/#e-misc-196)) and shows how many placements exist out of the part's `qty`.

**Conditions**

- The 3D model entries appear only for a part whose `source` is Manual while a 3D viewer exists, that is, the document has a STEP `design_file`.

**Edge cases**

- The image button on a row thumbnail is drawn whether or not the view is editable.
- A model uploaded on an unsaved document is not attached to any record.
- A thumbnail shows the item image if there is one, else a camera icon when geometry exists, else an upload icon; a node without an item has an empty thumbnail.

**Evidence** [bom_tree.js L342–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L342-L362) `<module>`; [bom_tree.js L429–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L429-L453) `<module>`; [bom_tree.js L416–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L416-L427) `<module>`; [design_view.js L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L31-L31) `<module>`

---

<a id="e-misc-182"></a>

### E-MISC-182 · BOM designer view: layout and tabs

`report` · trigger `client` · applies to BOM Creator · confidence high

The design view resets its tab to Operations, its BOM to the finished good and its list of added sub-assembly BOMs whenever the document name or `design_file` changes. A 3D model pane is shown only when `design_file` ends in .step or .stp (any letter case). When `track_semi_finished_goods` is set it offers Operations and Parts tabs, labelled with the number of `operations` and `items` rows; otherwise it shows only the part tree. The view is editable while the document is a draft, or whenever its `status` is Submitted or Failed.

**Edge cases**

- Each redraw rebuilds the node index from `items`, loads missing item images, resynchronises placed 3D models and reopens the item cell that was being edited without opening its list.

**Evidence** [design_view.js L29–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L29-L44) `<module>`; [design_view.js L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L113-L129) `<module>`; [design_view.js L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L184-L208) `<module>`; [design_view.js L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L269-L271) `<module>`

---

<a id="e-misc-183"></a>

### E-MISC-183 · BOM designer view: summary counts

`calculation` · trigger `client` · applies to BOM Creator · confidence high

A summary line under the design view is recomputed on each redraw. With semi-finished goods it shows the number of `operations`, the sum of their `time_in_mins` formatted without decimals, the number of unused parts when not zero ([E-MISC-184](/kb/rules/e-misc-2/#e-misc-184)), the number of BOMs to be created (the finished good plus each distinct `bom_node_id` found on operations and materials) and the total cost. Otherwise it shows the number of parts not excluded by themselves or an ancestor, the number of rows with their own `exclude_from_bom` flag when not zero, the number of included parts without an item on a submitted document, the number of BOMs to be created and the total cost. Total cost is `raw_material_cost` in the document `currency` and is omitted when zero.

**Edge cases**

- In the tree view two sub-assemblies with the same item count once.
- Parts supplied by an existing BOM do not add to the tree view's count unless they have included children.

**Formula**

operations view: boms = |&#123;0&#125; ∪ bom_node_id of operations and materials|; tree view: boms = |distinct (item_code, else node_id) of included parts that have included children| + 1

**Evidence** [design_view.js L210–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L210-L258) `<module>`; [design_view.js L287–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L287-L290) `<module>`

---

<a id="e-misc-184"></a>

### E-MISC-184 · BOM designer view: unused parts and default quantity

`calculation` · trigger `client` · applies to BOM Creator · confidence high

A part counts as unused when it is not expandable (`is_expandable`), is not referenced by `bom_node_id`, a material's `part_node_id` or an operation's `output_node_id`, is not excluded by itself or an ancestor, and is not inside a used part. To decide the last point, the nearest ancestor that is referenced is taken: the part is inside a used part when that ancestor does not head a BOM of its own. The default quantity of a part placed in a BOM is the product of the quantities (blank or 0 counted as 1) of the part and of its ancestors, stopping before the node that heads that BOM.

**Formula**

default quantity = product(part.qty or 1) over part and ancestors below the BOM node

**Evidence** [design_view.js L253–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L253-L258) `<module>`; [design_view.js L287–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L287-L332) `<module>`

---

<a id="e-misc-185"></a>

### E-MISC-185 · BOM designer view: matching model geometry to parts

`integration` · trigger `client` · applies to BOM Creator · confidence high

A geometry path (the assembly names of a mesh) is matched to a part by name, where a row's names are its `part_name` and `part_number`. Matching starts after the first path segment equal to the document's `design_name` or `part_number`, or at the first non-empty segment if neither occurs. The segment there must name the part's top ancestor (the part itself if it has none). Each further ancestor is then looked for in a later segment and skipped if not found. Finally some segment from that position (after it, when the part has ancestors) must name the part or one of its descendants.

**Edge cases**

- Selecting rows highlights every mesh matched by any selected part; node 0 matches nothing.
- Picking a mesh selects the first part in table order that is not expandable and matches, even if it is excluded. Clicking empty space clears the selection.
- Parts with the same names under the same top ancestor cannot be told apart.

**Evidence** [design_view.js L334–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L334-L396) `<module>`

---

<a id="e-misc-186"></a>

### E-MISC-186 · BOM designer view: item images and new item defaults

`automation` · trigger `client` · applies to BOM Creator, Item · confidence high

Item images are read from the `image` field of each item used in the design and cached; an item without one is cached as blank. When a new item is created from a cell, the form is pre-filled with the part's `part_number` as item code, its `part_name` (else the number) as name and its `description` (else the name); for the finished good the document's `part_number` (else `design_name`) and `design_name` are used. The document's `item_group` is added when set. After that item has been assigned, if it has no image and its node has geometry, a picture is captured and uploaded as `<item_code>.png`, a public file on the item's `image`.

**Refused when**

- The image upload is refused or fails: the user is told the item image could not be uploaded.

**Edge cases**

- A node has geometry only when the viewer holds meshes and the node is the finished good, has its own `model_file`, or some mesh matches it ([E-MISC-185](/kb/rules/e-misc-2/#e-misc-185)).
- The picture is of the part's own model when it has one; otherwise of the matching meshes, only the first of them for a part that is not expandable, and the whole model for the finished good.
- When several parts carry the same new item, only the first such row in `items` is used for the picture; the finished good is used instead when the item is the document's own `item_code`.

**Evidence** [design_view.js L398–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L398-L429) `<module>`; [design_view.js L431–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L431-L489) `<module>`; [design_view.js L139–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L139-L143) `<module>`

---

<a id="e-misc-187"></a>

### E-MISC-187 · BOM designer view: item mapping cells and keyboard moves

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

Clicking an item cell opens an item search field holding the current item. Choosing a different, non-blank item assigns it to the node ([E-MISC-178](/kb/rules/e-misc-2/#e-misc-178)). With the result list closed, the arrow keys move to the next or previous item cell in display order and scroll it into view; with the list open, Escape only closes the list. Leaving all item cells ends the editing state, otherwise the same cell is reopened after a redraw with its list closed until the user types.

**Edge cases**

- Clearing a link field changes nothing, in the item cells as well as the other link fields of the designer that use the same helper.
- The result list is positioned on screen, opening upward when there is less than 280 pixels below and more above, and closes when the page scrolls.

**Evidence** [design_view.js L131–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L131-L182) `<module>`; [link_field.js L9–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/link_field.js#L9-L47) `<module>`; [link_field.js L49–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/link_field.js#L49-L78) `<module>`

---

<a id="e-misc-188"></a>

### E-MISC-188 · 3D model file loading

`integration` · trigger `client` · applies to BOM Creator · confidence high

A 3D file is downloaded and read according to the extension of its address (query string ignored, any letter case): stl becomes a single mesh, glb keeps each mesh's name, colour and position in the scene, and anything else is read as STEP, keeping for every mesh its assembly path of trimmed node names followed by the mesh name. A mesh without a colour of its own gets one default grey. The STEP reader is loaded from the application's assets once and reused.

**Refused when**

- The file download fails.
- The STEP file cannot be read.
- The STEP reader script is missing; the next attempt tries to load it again.

**Evidence** [model_loaders.js L9–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_loaders.js#L9-L59) `<module>`; [model_loaders.js L73–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_loaders.js#L73-L111) `<module>`

---

<a id="e-misc-189"></a>

### E-MISC-189 · BOM operations editor: BOM selection and quantities

`calculation` · trigger `client` · applies to BOM Creator · confidence high

With semi-finished goods tracked, the Operations tab shows the operations and materials of one BOM node at a time, chosen with tabs: the finished good (node 0) or a sub-assembly. The BOM quantity is 1 for a sub-assembly and the document `qty` (blank or 0 as 1) for the finished good. Stored material and output quantities are per unit of that BOM: they are displayed multiplied by the BOM quantity and rounded to the `qty` precision, and a typed value is divided by the BOM quantity without rounding before it is stored. A typed output quantity that comes to 0 is stored as 1; material quantity and operation minutes are stored as typed, with no lower limit.

**Edge cases**

- The tabs list the finished good, every `bom_node_id` used by operations or materials and every sub-assembly added in this session.

**Formula**

shown = flt(stored * BOM quantity, qty precision); stored = typed / BOM quantity

**Evidence** [operations_editor.js L31–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L31-L51) `<module>`; [operations_editor.js L425–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L425-L438) `<module>`; [operations_editor.js L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L458-L460) `<module>`; [operation_panels.js L5–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operation_panels.js#L5-L21) `<module>`

---

<a id="e-misc-190"></a>

### E-MISC-190 · BOM operations editor: operation cards and material rows

`report` · trigger `client` · applies to BOM Creator · confidence high

A card for materials with no operation (`operation_id` 0) is shown when the BOM has such materials or has no operations. Each operation is a numbered card with its operation, workstation type, minutes and materials. A material row shows where it comes from (the output of an earlier step, a design part, or a plain item), the item behind that source, the quantity ([E-MISC-189](/kb/rules/e-misc-2/#e-misc-189)) and the UOM (the row's, else the part's). A row without an item shows Not Mapped on a submitted document and the part number otherwise.

**Edge cases**

- The inputs, remove buttons and add rows appear only while the view is editable.
- A minutes value of 0 is shown as an empty input.

**Evidence** [operations_editor.js L53–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L53-L102) `<module>`; [operations_editor.js L104–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L104-L152) `<module>`; [operations_editor.js L154–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L154-L189) `<module>`; [operations_editor.js L285–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L285-L300) `<module>`

---

<a id="e-misc-191"></a>

### E-MISC-191 · BOM operations editor: choosing operation, output and materials

`defaulting` · trigger `client` · applies to BOM Creator, Operation, Workstation · confidence high

Choosing an operation fills `workstation_type`, keeping a value already on the row and otherwise taking the type of the operation's default workstation, and `time_in_mins`, keeping a non-zero value and otherwise taking `total_operation_time`. Choosing an output or material item links the first design part with that item that is not yet used, else stores the item code; a linked output clears `output_item` and an unlinked one sets `output_node_id` to 0. A new material records the current BOM node, the operation and one of `part_node_id`, `item_code` or `from_operation_id`. Its default quantity is the part chain quantity ([E-MISC-184](/kb/rules/e-misc-2/#e-misc-184)), the source step's `output_quantity` (blank or 0 as 1), or 1 for a plain item.

**Edge cases**

- The search for an unused part does not skip excluded or expandable parts.
- The stored default is per unit of the BOM, so for a finished good quantity above 1 the displayed figure is that many times larger.
- The workstation type field can also be chosen directly.

**Evidence** [operations_editor.js L308–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L308-L349) `<module>`; [operations_editor.js L363–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L363-L423) `<module>`

---

<a id="e-misc-192"></a>

### E-MISC-192 · BOM operations editor: adding and removing rows and sub-assemblies

`state` · trigger `client` · applies to BOM Creator · confidence high

Add Operation appends an operation with the next `operation_id` across the whole document, the current `bom_node_id` and `output_quantity` 1. Removing an operation deletes it and, in the same BOM, its materials and every material that consumes its output. A material can be removed on its own. Add Sub-Assembly BOM offers items that do not already head a BOM; it takes the first design part with that item that does not head one, or else adds a manual part under the finished good with quantity 1, and switches to that node's tab.

**Edge cases**

- The added sub-assembly tab is remembered only in the browser until an operation or material is recorded for it.
- Deleting the highest operation frees its number for reuse.
- Clicking a card outside its inputs outlines it and highlights the parts of its materials and its output part.

**Formula**

operation_id = max(existing operation_id, 0) + 1

**Evidence** [operations_editor.js L440–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L440-L517) `<module>`; [operations_editor.js L11–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L11-L21) `<module>`; [operations_editor.js L341–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L341-L346) `<module>`; [bom_tree.js L625–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L625-L640) `<module>`

---

<a id="e-misc-193"></a>

### E-MISC-193 · BOM operations editor: unused parts tray

`report` · trigger `client` · applies to BOM Creator · confidence high

On the Operations tab, all unused parts of the document ([E-MISC-184](/kb/rules/e-misc-2/#e-misc-184)) are listed with their quantity and a count, whichever BOM is shown. While editable, each can be added to one of the current BOM's operations, or to its raw materials when it has no operations; the new material is linked to the part with its default quantity ([E-MISC-191](/kb/rules/e-misc-2/#e-misc-191)).

**Edge cases**

- The list is not shown when every part is used.
- A BOM that has operations offers no choice for unlinked raw materials.

**Evidence** [operation_panels.js L40–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operation_panels.js#L40-L70) `<module>`; [operations_editor.js L435–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L435-L437) `<module>`

---

<a id="e-misc-194"></a>

### E-MISC-194 · BOM creator parts table

`report` · trigger `client` · applies to BOM Creator · confidence high

The Parts tab lists all parts, excluded ones included, hierarchically in table order with part name, item, usage and quantity. The usage shown is the first that applies: the part heads a BOM; it is the output of an operation; it is used as a material; it is inside a used assembly ([E-MISC-184](/kb/rules/e-misc-2/#e-misc-184)); it is expandable, so its parts are used directly; otherwise Not Used. A material usage names the operation (or raw material) for the finished good BOM, and the sub-assembly with the operation, if any, for a sub-assembly BOM. When one part has several materials or outputs, the last row wins.

**Edge cases**

- The item is an editable item cell while the view is editable; read-only it shows the code, a Not Mapped badge on a submitted document, or nothing.
- An excluded part that is not referenced anywhere can show Not Used, unlike in the unused parts count.
- Expandable parts are bold, added and quantity-changed parts carry a coloured dot, and clicking a row highlights it.

**Evidence** [parts_table.js L10–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/parts_table.js#L10-L14) `<module>`; [parts_table.js L20–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/parts_table.js#L20-L71) `<module>`; [parts_table.js L73–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/parts_table.js#L73-L112) `<module>`

---

<a id="e-misc-195"></a>

### E-MISC-195 · 3D viewer: highlighting, picking and image capture

`report` · trigger `client` · applies to BOM Creator · confidence high

The viewer colours matched meshes blue and, only when at least one mesh matches, draws the others at opacity 0.25. A pointer release within 4 pixels of the press counts as a pick and is ignored while a placement handle is under the pointer. While placing, the hit on an opaque mesh or a placed model becomes the drop point; otherwise a placed model is selected first, then the nearest opaque mesh, and a miss clears the selection. The camera is fitted to the model's bounding box after loading.

**Evidence** [model_viewer.js L32–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L32-L59) `<module>`; [model_viewer.js L93–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L93-L129) `<module>`

---

<a id="e-misc-196"></a>

### E-MISC-196 · 3D placement of manual part models

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

A manual part with a model file is placed by choosing its menu entry and clicking the design model; without a loaded design model a message asks to open a design with a STEP file. The part's model is dropped so that its bounding box centre sits half its depth out from the clicked point along the surface normal (straight up when the hit has no face), with no rotation. The placement is appended to the part's `placements` and selected.

**Conditions**

- The design view has a 3D viewer with loaded meshes.

**Refused when**

- Placement cannot start when no model is loaded.

**Edge cases**

- The number of placements is not limited by the part's `qty`.
- Cancel or Escape before clicking abandons placing.

**Formula**

position = hit point - box centre + normal * depth / 2; depth = |size.x * normal.x| + |size.y * normal.y| + |size.z * normal.z|

**Evidence** [placement_panel.js L42–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L42-L61) `<module>`; [placement_layer.js L82–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_layer.js#L82-L94) `<module>`; [placement_panel.js L7–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L7-L9) `<module>`

---

<a id="e-misc-197"></a>

### E-MISC-197 · BOM designer view: selection and input focus

`report` · trigger `client` · applies to BOM Creator · confidence high

Selecting rows stores their node ids, marks them in the tree and parts table and highlights the matching meshes in the 3D viewer. Focusing a quantity, output quantity or minutes input selects its whole content. Destroying the view disposes the 3D viewer.

**Evidence** [design_view.js L334–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L334-L343) `<module>`; [design_view.js L19–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L19-L27) `<module>`; [design_view.js L491–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L491-L493) `<module>`

---

<a id="e-misc-198"></a>

### E-MISC-198 · Appointment booking page: date, timezone and slots

`validation` · trigger `client` · applies to Appointment · confidence high

The public booking page loads booking settings and time zones, preselects the visitor's guessed time zone and limits the date from today to today plus `advance_booking_days`. An empty date clears the slots and asks for one. Slots come from `get_appointment_slots` for date and zone (stale responses ignored); none gives a no-slots message. Unavailable slots cannot be picked, the first available is preselected, each shows start and end (`appointment_duration` minutes later) in the chosen zone, and Next is disabled until a slot is chosen.

**Refused when**

- No date selected
- Next pressed without a date and time

**Edge cases**

- Both date limits are taken from the ISO (UTC) form of the current time (`toISOString`), so near midnight they can differ by a day from the visitor's local date.

**Evidence** [index.js L13–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.js#L13-L49) `<module>`; [index.js L51–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.js#L51-L115) `<module>`; [index.js L117–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.js#L117-L169) `<module>`

---

<a id="e-misc-199"></a>

### E-MISC-199 · Appointment booking page: details and submission

`automation` · trigger `client` · applies to Appointment · confidence high

On the details page, `name`, `email` and `details` from the URL prefill and lock the name, email and notes fields. Submit requires the form to be valid and sends date, time, time zone and contact (name, skype, number, notes, email) to `create_appointment`. An Unverified result asks the visitor to confirm by email; otherwise success is shown. After 5000 milliseconds the browser goes to `success_redirect_url` when set, else back to the booking page. Errors re-enable the button.

**Refused when**

- The form is incomplete
- The server call fails

**Evidence** [index.js L188–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.js#L188-L216) `<module>`; [index.js L218–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.js#L218-L261) `<module>`

---

<a id="e-misc-200"></a>

### E-MISC-200 · App installation and lifecycle hooks

`automation` · trigger `app install, migrate, boot and session` · applies to ERPNext app · confidence high

The app registers handlers for after its installation, after another app is installed or uninstalled, and after every migration (restricting customer territory permissions). It marks the patch `update_serial_batch_entries` as never skippable. It also registers the setup wizard script and stages, the welcome email, the session boot, extra boot information (service-level document types and company data), the notification, help message, list filter and print setting providers, and a session creation handler that creates a portal Customer or Supplier.

**Edge cases**

- A failure of the never-skip patch stops migration even when skipping failing patches is requested

**Evidence** [hooks.py L100–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L100-L121) `<module>`; [hooks.py L785–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L785-L789) `<module>`

---

<a id="e-misc-201"></a>

### E-MISC-201 · Module placement in the navigation

`data-model` · trigger `desk navigation` · applies to ERPNext app · confidence high

The app appears on the apps screen with home route `/desk/home`, gated by `check_app_permission`. Some modules have no place of their own and are shown inside other sidebars: ERPNext Integrations, Utilities, Telephony, Communication, EDI and Bulk Transaction under Setup, Subcontracting under Manufacturing, Regional under Accounts and Maintenance under Quality Management.

**Evidence** [hooks.py L11–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L11-L46) `<module>`

---

<a id="e-misc-202"></a>

### E-MISC-202 · Treeviews, calendars, website generators and print hooks

`data-model` · trigger `metadata registration` · applies to ERPNext app · confidence high

Account, Cost Center, Warehouse, Item Group, Customer Group, Supplier Group, Sales Person, Territory and Department are trees; Task, Work Order, Sales Order, Holiday List and ToDo have calendars; BOM and Sales Partner generate web pages. The demo master types are declared as item group, item, customer group, supplier group, customer and supplier. A Delete Demo Data action, which calls `erpnext.demo.clear_demo`, appears only when a demo company is set. Templates can call `get_serial_or_batch_nos`.

**Evidence** [hooks.py L123–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L123-L160) `<module>`; [hooks.py L263–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L263-L272) `<module>`

---

<a id="e-misc-203"></a>

### E-MISC-203 · Portal routes, menu and website permission

`permission` · trigger `portal routing` · applies to Website Portal · confidence high

Portal routes map orders, invoices, quotations, shipments, supplier quotations, purchase orders, purchase invoices, request for quotation, addresses and material requests to list and detail pages, and also expose BOMs, timesheets, projects, tasks and the banking application. The portal menu shows Projects, Quotations, Orders, Invoices, Shipments, Issues, Addresses, Timesheets and Material Request to customers, and request for quotation, supplier quotation, purchase orders and purchase invoices to suppliers; Newsletter and Appointment Booking have no role. Website access to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note and Timesheet uses the contact-based check, and Issue uses its own.

**Edge cases**

- Sales, purchase, quotation and shipment detail addresses share the `order` page; request for quotation, address and material request have their own pages.
- The purchase order detail route is declared twice with the same target.

**Evidence** [hooks.py L163–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L163-L261) `<module>`; [hooks.py L274–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L274-L340) `<module>`; [hooks.py L392–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L403) `<module>`

---

<a id="e-misc-204"></a>

### E-MISC-204 · Record-level permission hooks

`permission` · trigger `list queries and document access` · applies to Call Log, Contract, Voice Call Settings, Item, Customer, Supplier, Asset Activity, Activity Cost · confidence high

List filtering and record permission functions are attached to Asset Activity, Call Log, Contract and Voice Call Settings. Item, Customer and Supplier are limited by company restriction, and an inherited company restriction is applied to every document type (`*`). A linked-company check covers Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription and Project Update. Employee has its own upload permission check.

**Evidence** [hooks.py L348–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L348-L390) `<module>`

---

<a id="e-misc-205"></a>

### E-MISC-205 · Validations applied to every document and by document type

`validation` · trigger `validate, submit, cancel, trash, rename and insert events` · applies to All documents · confidence high

Every document validation applies service level agreements, refuses work while a transaction deletion job is running and validates the transaction company. Sales Invoice, Purchase Invoice, Journal Entry, Bank Clearance, Stock Entry, Dunning, Invoice Discounting, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Asset, Asset Capitalization, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Reconciliation and Subcontracting Receipt also check the accounting period on validation. Item, Customer and Supplier validate their allowed companies, Item updates and renames reindex item search, and submitting or cancelling a Stock Entry refreshes material request quantities.

**Evidence** [hooks.py L406–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L450) `<module>`

---

<a id="e-misc-206"></a>

### E-MISC-206 · Terms, naming series variables and cancel exemptions

`defaulting` · trigger `validate and naming` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Purchase Order, Material Request · confidence high

Validation of Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request and Request for Quotation fills terms and conditions, after the document's own validation. The naming series variables FY, TFY, ABBR, MM, DD, YY, YYYY, JJJ and WW are resolved by the accounts parser. Payment Entry and Asset Depreciation Schedule are exempt from automatic cancellation of linked documents.

**Evidence** [hooks.py L513–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L513-L541) `<module>`

---

<a id="e-misc-207"></a>

### E-MISC-207 · Scheduled jobs: every 15 minutes and hourly

`automation` · trigger `scheduler` · applies to Scheduler · confidence high

Every 15 minutes paused BOM cost update jobs resume and parallel stock reposting runs. The hourly jobs send project reminders and fail overdue service level agreements. The hourly maintenance jobs handle expired unverified appointments, repost stock entries, retry failed bulk transactions, collect project status, send project status update reminders, synchronise Plaid automatically, update YouTube video data and evaluate bank transaction rules.

**Evidence** [hooks.py L543–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L543-L566) `<module>`

---

<a id="e-misc-208"></a>

### E-MISC-208 · Regional method overrides by company country

`automation` · trigger `regional override resolution` · applies to Sales Invoice, Purchase Invoice · confidence high

Generic functions are replaced by country versions: for the United Arab Emirates the itemised tax data update and the Purchase Invoice regional GL entries; for Saudi Arabia the itemised tax data update, using the United Arab Emirates implementation; for Italy the itemised tax data update and the regional validation, which becomes the Italian sales invoice validation. France overrides only a test method. The override is resolved by the company's country ([E-MISC-228](/kb/rules/e-misc-2/#e-misc-228)).

**Edge cases**

- No override for India exists in this app

**Evidence** [hooks.py L718–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L730) `<module>`

---

<a id="e-misc-209"></a>

### E-MISC-209 · Document type lists used by accounting features

`data-model` · trigger `feature configuration` · applies to GL Entry, Payment Ledger Entry · confidence high

The app declares document type lists that accounting features use: invoices are Sales Invoice and Purchase Invoice; advances are taken against Sales Order (receivable) and Purchase Order (payable); bank reconciliation sources are Payment Entry, Journal Entry, Purchase Invoice and Sales Invoice; subscriptions cover Sales Invoice, Purchase Invoice, Payment Request and POS Invoice; reposting is allowed for Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry and Purchase Receipt; communication features apply to Customer and Supplier. It also names the providers for bank matching, bank clearance and bank reconciliation statement queries and the payment gateway account creation.

**Evidence** [hooks.py L629–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L643) `<module>`; [hooks.py L702–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L702-L716) `<module>`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`

---

<a id="e-misc-210"></a>

### E-MISC-210 · Privacy, search, log retention and import providers

`integration` · trigger `platform services` · applies to Lead, Opportunity, Customer, Supplier · confidence high

A personal data deletion request redacts `phone`, `mobile_no`, `fax`, `website` and `lead_name` on Lead records found by `email_id`, and `contact_mobile`, `contact_display` and `customer_name` on Opportunity records found by `contact_email`. Global search indexes, in this order, Customer, Supplier, Item, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Delivery Note, Purchase Receipt, Payment Entry, Journal Entry, Lead, Opportunity, Supplier Quotation, Material Request, Stock Entry, Work Order, BOM, Project, Task, Issue, Asset, Serial No, Batch and Employee. Repost Item Valuation logs are kept 60 days by default. Customer and Supplier data imports use the party import provider, and no custom financial report template methods are registered.

**Settings**

- `default_log_clearing_doctypes` retention of 60 days

**Evidence** [hooks.py L732–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L732-L776) `<module>`; [hooks.py L792–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L792-L794) `<module>`; [hooks.py L816–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L816-L827) `<module>`

---

<a id="e-misc-211"></a>

### E-MISC-211 · Method overrides and client asset wiring

`integration` · trigger `request handling and desk assets` · applies to Website, Address, Customer, Supplier · confidence high

The website contact form message and accounting dimension lookup are overridden (dimensions filtered per user), and Address is extended with a company-aware class. Extra client scripts attach to Address, Customer, Supplier, Sales Order, Communication, Event, Newsletter and Contact, and to the Code List and Common Code lists and the print page.

**Evidence** [hooks.py L64–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L64-L100) `<module>`

---

<a id="e-misc-212"></a>

### E-MISC-212 · Business domain presets

`defaulting` · trigger `domain activation` · applies to Domain Settings, Stock Settings, Item · confidence high

Four business domain presets set desktop icons, the default portal role Customer and the Stock Settings flag `show_barcode_field`: Distribution, Manufacturing and Retail set it to 1 and Services to 0. Distribution shows Item, Customer, Supplier, Lead, Sales Order, Purchase Order, Task, Sales Invoice, CRM and ToDo. Manufacturing shows Item, BOM, Customer, Supplier, Sales Order, Purchase Order, Work Order, Task, Accounts, HR and ToDo, and makes the Item manufacturing section's collapse depend on `is_stock_item`. Retail shows POS, Item, Customer, Sales Invoice, Purchase Order, Accounts, Task and ToDo. Services shows Project, Timesheet, Customer, Sales Order, Sales Invoice, CRM, Task, Expense Claim, Employee, HR and ToDo.

**Evidence** [distribution.py L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/distribution.py#L1-L16) `<module>`; [manufacturing.py L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/manufacturing.py#L1-L25) `<module>`; [services.py L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/services.py#L1-L17) `<module>`; [retail.py L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/retail.py#L1-L14) `<module>`

---

<a id="e-misc-214"></a>

### E-MISC-214 · Italy electronic invoicing code tables

`data-model` · trigger `selection values` · applies to Company, Sales Invoice, Mode of Payment · confidence high

Fixed lists give the choices for Italian electronic invoicing: fiscal regimes RF01, RF02 and RF04 to RF19 (there is no RF03), tax exemption reasons N1 to N7, payment mode codes MP01 to MP22, VAT collectability (I immediate, D deferred, S split payment) and a map from province name to its two or three letter code, which includes Vatican City and the Republic of San Marino.

**Evidence** [__init__.py L1–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L1-L57) `<module>`; [__init__.py L59–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L59-L172) `<module>`

---

<a id="e-misc-215"></a>

### E-MISC-215 · Boot company fields and user defaults

`permission` · trigger `desk boot` · applies to Company · confidence high

Boot data carries, for every company, its name, default currency, country, default letter head and perpetual inventory flag. Users with read permission on Company also receive, for the companies they can list, the cost center, default selling and buying terms, default bank account and exchange gain or loss account. The user defaults Company and Territory map to the fields `company` and `territory`.

**Evidence** [boot.py L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L12-L26) `<module>`; [boot.py L90–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L90-L107) `get_readable_company_defaults`; [__init__.py L19–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/__init__.py#L19-L20) `<module>`

---

<a id="e-misc-217"></a>

### E-MISC-217 · Fields by which activity logs refer to a record

`data-model` · trigger `called-by:clear_logs_with_references` · applies to Comment, Version, ToDo, DocShare, View Log, Document Follow, Notification Log · confidence high

A fixed map says which two fields of each activity log hold the referenced document type and name: Comment and View Log use `reference_doctype` and `reference_name`; Version uses `ref_doctype` and `docname`; ToDo uses `reference_type` and `reference_name`; DocShare uses `share_doctype` and `share_name`; Document Follow uses `ref_doctype` and `ref_docname`; Notification Log uses `document_type` and `document_name`. It drives the removal of these entries when logs are cleared ([E-MISC-475](/kb/rules/e-misc-4/#e-misc-475)).

**Evidence** [__init__.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L11-L19) `<module>`; [__init__.py L33–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L33-L34) `clear_logs_with_references`

---

<a id="e-misc-218"></a>

### E-MISC-218 · Default company of a user

`defaulting` · trigger `called-by:get_default_company` · applies to all transactions · confidence high

The default company for a user is the first entry of the list of `company` user defaults of that user. When the caller names no user, the session user is used. When the user has no company default, the value of `default_company` in the single settings record Global Defaults is returned, which may be empty.

**Settings**

- Global Defaults `default_company` is the fallback when the user has no company default.

**Evidence** [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`

---

<a id="e-misc-219"></a>

### E-MISC-219 · Currency of the default company

`defaulting` · trigger `called-by:get_default_currency` · applies to all transactions · confidence high

The default currency is the `default_currency` field of the Company returned as the default company of the session user. When there is no default company, no currency is returned.

**Evidence** [__init__.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L29-L33) `get_default_currency`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`

---

<a id="e-misc-220"></a>

### E-MISC-220 · Default cost center of a company

`defaulting` · trigger `called-by:get_default_cost_center` · applies to Company · confidence high

The default cost center is the `cost_center` field of the named Company. Without a company nothing is returned. The value is remembered in `company_cost_center` for the rest of the request.

**Porting notes**

- A change to the Company cost center during the same request is not seen.

**Evidence** [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

---

<a id="e-misc-221"></a>

### E-MISC-221 · Company currency lookup

`defaulting` · trigger `called-by:get_company_currency` · applies to Company · confidence high

The company currency is the `default_currency` of the named Company, read from the database with caching and remembered in `company_currency` for the rest of the request.

**Evidence** [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="e-misc-222"></a>

### E-MISC-222 · Switching perpetual inventory on a company

`state` · trigger `called-by:set_perpetual_inventory` · applies to Company · confidence medium

The routine sets `enable_perpetual_inventory` on a Company to the value passed by the caller (1 when none is passed) and saves the Company, so all Company save checks run. Without a company it uses the default company, or the fixed test company when running tests. No caller was found in the application code.

**Open questions**

- Only tests appear to use this routine.

**Evidence** [__init__.py L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L59-L65) `set_perpetual_inventory`

---

<a id="e-misc-223"></a>

### E-MISC-223 · Appending the company abbreviation to a name

`naming` · trigger `called-by:encode_company_abbr` · applies to all company-scoped records · confidence high

A record name is suffixed with the company abbreviation. The abbreviation is the `abbr` passed by the caller, otherwise the `abbr` field of the Company. The name is split at its last separator consisting of a space, a hyphen and a space; when the last part does not equal the abbreviation ignoring letter case, the abbreviation is added with the same separator. A name that already ends with the abbreviation is returned unchanged.

**Evidence** [__init__.py L68–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L68-L76) `encode_company_abbr`

**Tests cited** `TestInit.test_encode_company_abbr`

---

<a id="e-misc-224"></a>

### E-MISC-224 · Whether perpetual inventory is on

`calculation` · trigger `called-by:is_perpetual_inventory_enabled` · applies to Company, stock transactions · confidence high

Perpetual inventory is on for a company when its `enable_perpetual_inventory` field is set; a missing value counts as 0. Without a company the default company is used (the fixed test company during tests). The answer is remembered for the rest of the request.

**Settings**

- Company `enable_perpetual_inventory`.

**Porting notes**

- The per request cache is not cleared if the Company is changed within the request.

**Evidence** [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`

---

<a id="e-misc-225"></a>

### E-MISC-225 · Default finance book of a company

`defaulting` · trigger `called-by:get_default_finance_book` · applies to Company · confidence high

The default finance book is the `default_finance_book` field of the Company, using the default company when none is given. The answer, including an empty one, is remembered for the request.

**Evidence** [__init__.py L94–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L94-L106) `get_default_finance_book`

---

<a id="e-misc-226"></a>

### E-MISC-226 · Account type of a party type

`defaulting` · trigger `called-by:get_party_account_type` · applies to Party Type · confidence high

The account type that belongs to a party type is the `account_type` field of the Party Type record; a missing value becomes an empty string. It is remembered for the request. Payment reconciliation and party account routines use it to tell receivable parties from payable ones.

**Evidence** [__init__.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L109-L118) `get_party_account_type`

---

<a id="e-misc-227"></a>

### E-MISC-227 · Region of a company

`defaulting` · trigger `called-by:get_region` · applies to all transactions · confidence high

The region that drives localisation is a country name. It is the `country` of the company passed by the caller, or else of the company placed in the request flag `company`. When neither exists it is the request flag `country`, or else the `country` of the system settings. When a company is known but has no country, the result is empty and no fallback is tried.

**Evidence** [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="e-misc-228"></a>

### E-MISC-228 · Regional override of a function

`automation` · trigger `called-by:allow_regional` · applies to all transactions · confidence high

A function marked with `allow_regional` can be replaced per country. At each call the application looks up the `regional_overrides` hook for the current region and the key made of the module name and function name. When there is no entry the original function runs. When there are several entries the last one, from the app installed last, runs instead of the original. The application itself registers overrides for France, the United Arab Emirates, Saudi Arabia and Italy.

**Porting notes**

- A new implementation needs a strategy table keyed by country and operation; the override replaces the base function entirely rather than extending it.

**Evidence** [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional.caller`; [hooks.py L718–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L731) `<module>`

---

<a id="e-misc-229"></a>

### E-MISC-229 · Who may open the application from the app screen

`permission` · trigger `called-by:has_permission hook of the apps screen` · applies to all desk users · confidence high

The application tile is offered to the Administrator and to every signed in user who is not a website user. Website users are denied.

**Evidence** [__init__.py L158–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L158-L165) `check_app_permission`; [hooks.py L16–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L16-L22) `<module>`

---

<a id="e-misc-230"></a>

### E-MISC-230 · Normalising the context argument of item lookups

`automation` · trigger `called-by:normalize_ctx_input` · applies to item detail APIs · confidence high

Functions decorated with `normalize_ctx_input` accept their first argument as a saved document, a mapping or a JSON string. A document is turned into a mapping of its fields, a mapping is used as is and any other value is parsed as JSON; the result is converted to the context type named by the decorator before the function runs. The other arguments pass through unchanged.

**Porting notes**

- The decorator is used on item detail and asset capitalisation lookups; an empty or non mapping value is not handled.

**Evidence** [__init__.py L171–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L171-L201) `normalize_ctx_input`; [__init__.py L179–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L179-L199) `normalize_ctx_input.decorator`; [__init__.py L187–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L187-L195) `normalize_ctx_input.decorator.wrapper`

---

<a id="e-misc-231"></a>

### E-MISC-231 · Permission to use a party named by the client

`permission` · trigger `called-by:require_party_permission` · applies to Party Type, bank reconciliation, Tax Rule · confidence high

When a client passes a party, the caller must be allowed to see it. An empty party passes without any check. The party type must be an existing Party Type record, otherwise the request is refused. The caller needs select permission on that record when the role grants only select on the party type, and read permission otherwise. It is used by the bank reconciliation tool and the Tax Rule party lookup.

**Refused when**

- Refused with a generic permission error when the party type is not a Party Type.
- Refused with a generic permission error when the user may not select or read the party.

**Evidence** [__init__.py L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L204-L213) `require_party_permission`; [bank_reconciliation_tool.py L185–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L185-L190) `create_journal_entry_bts`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestInit.test_require_party_permission_refuses_bad_types_missing_and_forbidden_parties`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-232"></a>

### E-MISC-232 · Quiet document permission test

`permission` · trigger `called-by:require_permission` · applies to all transactions · confidence high

The test of whether the user may act on a named document answers no for an empty name and for a document that does not exist. Otherwise it applies the framework permission check for the requested permission type on that document. Messages raised during the check are discarded so that nothing about the document leaks to the client.

**Evidence** [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`

**Tests cited** `TestInit.test_is_permitted_is_silent_and_refuses_missing_and_malformed_names`

---

<a id="e-misc-233"></a>

### E-MISC-233 · Requiring a permission on a document

`permission` · trigger `called-by:require_permission` · applies to all transactions · confidence high

Server code that receives a document name from a client refuses the request unless the user holds the given permission type, read by default, on that document. The refusal is a generic permission error without a traceback and does not reveal whether the document exists.

**Refused when**

- Refused when the user lacks the permission or the document does not exist.

**Evidence** [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestInit.test_require_permission_and_require_user_permission_refuse_with_the_constant`

---

<a id="e-misc-234"></a>

### E-MISC-234 · Requiring that a document is inside the user permissions

`permission` · trigger `called-by:require_user_permission` · applies to all transactions · confidence high

Some lookups check only the user permission restrictions, not role permissions. The named document is loaded and tested against the user permissions of the session user. An empty name, a missing document or a document outside the restrictions is refused with a generic permission error, and messages raised during the test are discarded.

**Refused when**

- Refused when the document is missing, the name is empty or the user permissions exclude it.

**Evidence** [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestInit.test_is_within_user_permissions_is_silent_and_follows_the_fence`

---

<a id="e-misc-235"></a>

### E-MISC-235 · Bulk Transaction Log is a computed daily summary

`data-model` · trigger `load of a Bulk Transaction Log` · applies to Bulk Transaction Log · confidence high

Bulk Transaction Log has no stored rows of its own. One log exists per date for which at least one Bulk Transaction Log Detail row has that `date`; its name is the date. Loading a date without detail rows reports that the document does not exist. Inserting, updating and deleting the summary do nothing.

**Refused when**

- Loading a date that has no detail rows fails as a missing document.

**Evidence** [bulk_transaction_log.py L33–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L33-L61) `BulkTransactionLog.load_from_db`; [bulk_transaction_log.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L30-L31) `BulkTransactionLog.db_insert`; [bulk_transaction_log.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L96-L100) `BulkTransactionLog.db_update`; [bulk_transaction_log.py L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L103-L110) `serialize_transaction_log`

**Tests cited** `TestBulkTransactionLog.test_load_raises_when_no_detail_rows`

---

<a id="e-misc-236"></a>

### E-MISC-236 · Counts of one daily bulk log

`calculation` · trigger `load of a Bulk Transaction Log` · applies to Bulk Transaction Log · confidence high

For the loaded date the number of detail rows with `transaction_status` Success is `succeeded` and the number with status Failed is `failed`. The number of entries (`log_entries`) is the sum of these two, so rows with any other status are not counted on the single record.

**Porting notes**

- The list view counts every row of the date, so the two views can disagree if a row has another status.

**Formula**

log_entries = succeeded + failed

**Evidence** [bulk_transaction_log.py L40–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L40-L61) `BulkTransactionLog.load_from_db`; [bulk_transaction_log.py L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L103-L110) `serialize_transaction_log`

**Tests cited** `TestBulkTransactionLog.test_load_succeeds_and_aggregates_after_detail_inserted`

---

<a id="e-misc-237"></a>

### E-MISC-237 · Bulk log list

`report` · trigger `api: virtual doctype list` · applies to Bulk Transaction Log · confidence high

The list requires read permission on Bulk Transaction Log. It groups detail rows by date, newest date first, skips `start` groups and returns at most `page_length` groups, 20 when not given. Each row shows the number of detail rows of the date and how many are Success and Failed. Only date filters are applied.

**Refused when**

- Refused when the user may not read Bulk Transaction Log.

**Evidence** [bulk_transaction_log.py L64–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L64-L82) `BulkTransactionLog.get_list`; [bulk_transaction_log.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L113-L114) `count_with_status`

**Tests cited** `TestBulkTransactionLog.test_list_pages_through_dates_with_status_counts`, `TestBulkTransactionLog.test_list_requires_read_permission`

---

<a id="e-misc-239"></a>

### E-MISC-239 · Bulk log filters: only date conditions

`validation` · trigger `api: virtual doctype list and count` · applies to Bulk Transaction Log · confidence high

List filters arrive as a mapping or as condition lists with 2, 3 or 4 items. A mapping entry becomes a condition with the field and its value or operator pair, and a two item condition means equality. Only conditions on the field `date` are kept, with the operator lowercased; every other condition is silently ignored.

**Evidence** [bulk_transaction_log.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L125-L136) `parse_list_filters`; [bulk_transaction_log.py L139–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L139-L141) `with_operator`; [bulk_transaction_log.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L144-L145) `is_list`

**Tests cited** `TestBulkTransactionLog.test_list_accepts_each_filter_shape`

---

<a id="e-misc-240"></a>

### E-MISC-240 · Bulk log filters: supported operators

`validation` · trigger `api: virtual doctype list and count` · applies to Bulk Transaction Log · confidence high

Each kept date condition is added to the query with the framework operator of the same name. An operator the framework does not know refuses the whole request.

**Refused when**

- Refused when a date filter uses an unsupported operator.

**Evidence** [bulk_transaction_log.py L117–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L117-L122) `filter_by_date`

---

<a id="e-misc-241"></a>

### E-MISC-241 · How deprecation severity follows the removal version

`automation` · trigger `called-by:deprecated and deprecation_warning` · applies to deprecated code paths · confidence high

A deprecated function names the version in which it will be removed. That text is upper cased, unsafe characters are replaced by underscores and the matching warning class of the module is used; an unknown version maps to the framework pending deprecation warning. A call marked for version 15 raises an error, one marked for version 16 issues a visible warning, and one marked for version 17 issues a warning that is ignored by default.

**Porting notes**

- The deprecation messages are developer facing and carry no business behaviour.

**Evidence** [deprecation_dumpster.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L65-L74) `__get_deprecation_class`; [deprecation_dumpster.py L49–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L49-L62) `<module>`; [deprecation_dumpster.py L77–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L77-L99) `deprecated`; [deprecation_dumpster.py L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L87-L97) `deprecated.decorator`

---

<a id="e-misc-242"></a>

### E-MISC-242 · Deprecated itemised taxable amount

`calculation` · trigger `called-by:get_itemised_taxable_amount alias in taxes_and_totals` · applies to transaction items · confidence high

The legacy helper totals the `net_amount` of item rows per `item_code`, or per `item_name` when a row has no code, and returns the map. It is kept only for backward compatibility; the current tax breakup takes the taxable amount from the item-wise tax details.

**Evidence** [deprecation_dumpster.py L130–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L130-L139) `taxes_and_totals_get_itemised_taxable_amount`; [taxes_and_totals.py L1557–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1557-L1559) `<module>`

---

<a id="e-misc-243"></a>

### E-MISC-243 · Projects module menu definition

`data-model` · trigger `desk module configuration` · applies to Project, Task, Timesheet · confidence high

The Projects module lists Project, Task, a Gantt chart of tasks, Project Template, Project Type and Project Update; a time tracking group with Timesheet, Activity Type and Activity Cost; and the reports Daily Timesheet Summary, Project wise Stock Tracking and Project Billing Summary. It is navigation only.

**Evidence** [projects.py L4–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/config/projects.py#L4-L100) `get_data`

---
