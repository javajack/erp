---
title: "E-MISC: rules 121 to 240"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

`validation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

The payment dialog submits the invoice only if at least one row in `payments` has a non-zero amount; with all rows zero, Submit does nothing. When the profile offers no payment mode a notice says so. A Cash row whose amount equals `paid_amount` is preselected. Adding a multi-mode payment row takes the chosen mode of payment and the current payment value; when `change_amount` is above 0 the value is taken from the outstanding amount.

**Refused when**

- No payment amount entered: submit silently does not happen

**Evidence** [payments.js L27–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L27-L40) `<module>`; [payments.js L51–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L51-L88) `<module>`

---

<a id="e-misc-126"></a>

### E-MISC-126 · POS payment dialog: prefill outstanding into a clicked mode

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Clicking a payment mode whose field is zero while `outstanding_amount` is positive fills it with the outstanding amount divided by `conversion_rate`, rounded to the outstanding amount precision. Only the selected row's input is enabled. Digit keys append to the value and the delete key removes its last character; a typed value is coerced to a number (0 when unparsable); Clear sets the row to 0.

**Formula**

row amount = round(outstanding_amount / conversion_rate, precision)

**Evidence** [payments.js L90–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L90-L153) `<module>`; [payments.js L155–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L155-L199) `<module>`

---

<a id="e-misc-127"></a>

### E-MISC-127 · POS payment dialog: write-off, change and paid amounts

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

A payment row amount is rounded to 2 decimals and outstanding amounts are recalculated. Entering a write-off rounds it to its precision and sets `base_write_off_amount` to the write-off times `conversion_rate`, rounded; if the field is clicked while 0 and there is an outstanding balance, the write-off is prefilled with outstanding divided by conversion rate. Entering a change amount rounds it and recalculates the write-off. The dialog shows the outstanding amount in company currency and the other amounts in document currency.

**Formula**

base_write_off_amount = round(write_off_amount * conversion_rate, p)

**Evidence** [payments.js L201–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L201-L237) `<module>`; [payments.js L239–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L239-L272) `<module>`

---

<a id="e-misc-128"></a>

### E-MISC-128 · SMS dialog: default message and recipient by document

`integration` · trigger `client` · applies to Lead, Opportunity, Quotation, Sales Order, Delivery Note, Sales Invoice, Material Request, Purchase Order, Purchase Receipt · confidence high

The SMS dialog opens with a fixed default text per document type that embeds the document name and, where present, the quotation number (Sales Order) and customer purchase order number (`po_no`); Lead has no default text. The number comes from the contact person linked to the customer or supplier through `get_contact_number`, or `mobile_no` for Lead and `contact_no` for Opportunity; Material Request and other cases start blank.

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

The desk loads one main bundle that imports the shared utilities, queries, party, stock and payment controllers, transaction and tax controllers, dialogs, telephony, call popup, barcode scanner, financial statement and report filter helpers. Separate bundles load the point of sale screens, the item dashboard, the bank reconciliation tool and the BOM designer view, which is exposed as `erpnext.manufacturing.BOMCreatorView`.

**Evidence** [erpnext.bundle.js L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/erpnext.bundle.js#L1-L41) `<module>`; [point-of-sale.bundle.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/point-of-sale.bundle.js#L1-L8) `<module>`; [item-dashboard.bundle.js L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/item-dashboard.bundle.js#L1-L5) `<module>`; [bank-reconciliation-tool.bundle.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank-reconciliation-tool.bundle.js#L1-L3) `<module>`; [bom_creator.bundle.js L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_creator.bundle.js#L1-L5) `<module>`

---

<a id="e-misc-135"></a>

### E-MISC-135 · Incoming call popup: opening and status titles

`integration` · trigger `client` · applies to Call Log · confidence high

On the realtime event `show_call_popup` the desk opens a minimisable popup with an incoming-call sound, or updates and re-shows the existing one for the same call log. The title and indicator follow the call status: Ringing or blank shows an incoming call from the linked contact's name or the caller number (blinking blue), In Progress shows connected (green), No Answer or Missed shows missed (yellow), Completed, Busy or Failed shows ended (red), and any other status is shown as is.

**Evidence** [call_popup.js L228–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L228-L238) `<module>`; [call_popup.js L9–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L9-L54) `<module>`

---

<a id="e-misc-136"></a>

### E-MISC-136 · Incoming call popup: actions and summary

`integration` · trigger `client` · applies to Call Log, Contact, Customer, Lead · confidence high

The popup shows the linked contact (or Unknown Caller) and number. A known caller can open the contact; an unknown one can create a Contact (number as primary mobile), a Customer (`mobile_no`) or a Lead. Call type choices are submitted `Telephony Call Type` records. Save does nothing without a summary; otherwise `add_call_summary_and_call_type` stores summary and type, the popup closes and a link to the call log is shown.

**Conditions**

- A call summary is required to save

**Evidence** [call_popup.js L103–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L103-L205) `<module>`; [call_popup.js L207–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L207-L226) `<module>`

---

<a id="e-misc-137"></a>

### E-MISC-137 · Incoming call popup: ending

`state` · trigger `client` · applies to Call Log · confidence high

On the call's ended or missed realtime event a disconnect sound plays, the status is updated (missed shown as Missed), listeners are removed and, after 60000 milliseconds, the popup closes unless a call summary has been typed. Closing the popup discards it.

**Edge cases**

- The auto-close reads the summary from the dialog while the field lives in the embedded field group, so a typed summary may not prevent closing

**Evidence** [call_popup.js L56–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L56-L101) `<module>`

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

Bulk create confirms with the number of checked rows, then collects the checked rows whose `docstatus` is 0 into a list. Only when that list is empty (no checked row is a draft) does it call `transaction_processing` with all checked rows; a background notice is shown when more than 10 rows are checked. If any checked row is a draft, it refuses with a message that the selected document must be submitted.

**Refused when**

- Any selected row is still a draft

**Evidence** [bulk_transaction_processing.js L3–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bulk_transaction_processing.js#L3-L37) `<module>`

---

<a id="e-misc-141"></a>

### E-MISC-141 · CRM activities panel

`automation` · trigger `client` · applies to Lead, Opportunity, Prospect · confidence high

On a saved CRM record the activities tab loads open tasks and events and their history with `get_open_activities`, offers new task and new event composers, and ticking an item's completion box sets its status to Closed and reloads; unticking changes nothing.

**Evidence** [crm_activities.js L6–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L6-L66) `<module>`; [crm_activities.js L68–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L68-L109) `<module>`

---

<a id="e-misc-142"></a>

### E-MISC-142 · CRM notes panel

`data-model` · trigger `client` · applies to Lead, Opportunity, Prospect · confidence high

Notes are listed newest first by `added_on`. A dialog with a mandatory rich text field with mentions adds a note through the document method `add_note`; editing calls `edit_note` with the row id and deleting calls `delete_note`, each refreshing the list.

**Evidence** [crm_activities.js L116–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L116-L181) `<module>`; [crm_activities.js L183–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/crm_activities.js#L183-L240) `<module>`

---

<a id="e-misc-143"></a>

### E-MISC-143 · Trend and subcontracting report filters

`report` · trigger `client` · applies to Sales Order, Purchase Order, Subcontracting Inward Order · confidence high

Purchase trend reports require `company`, and offer `period` (Monthly default, Quarterly, Half-Yearly, Yearly), `fiscal_year` (current), `based_on` (Item default, Item Group, Supplier, Supplier Group, Project), `group_by` (blank, Item or Supplier) and items. Sales trend reports offer the same with based-on Item, Item Group, Customer, Customer Group, Territory or Project and group-by Item or Customer. Subcontracting inward reports require company, `from_date` (default one month ago) and `to_date` (today), with optional customer.

**Evidence** [purchase_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L66) `<module>`; [sales_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L66) `<module>`; [subcontracting_inward_report_filters.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/subcontracting_inward_report_filters.js#L1-L32) `<module>`

---

<a id="e-misc-144"></a>

### E-MISC-144 · Legacy stock grid report valuation

`calculation` · trigger `client` · applies to Stock Ledger Entry · confidence high

The client-side stock grid keeps per item and warehouse a quantity, value and FIFO stack. A receipt adds `incoming_rate` times quantity (only the part above any negative balance) or the serial numbers' stored rates, and pushes a FIFO layer. An issue takes value by FIFO from the oldest layers, by serial rates, or at average rate (value divided by quantity, 0 when quantity rounds to 0 at 2 decimals); if the average method would take quantity below zero, the whole balance value is removed.

**Formula**

average rate = balance value / balance quantity

**Evidence** [stock_grid_report.js L16–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L16-L63) `<module>`; [stock_grid_report.js L65–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L65-L94) `<module>`; [stock_grid_report.js L96–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L96-L121) `<module>`

---

<a id="e-misc-145"></a>

### E-MISC-145 · Legacy stock analytics grid: filters and columns

`report` · trigger `client` · applies to Stock Ledger Entry, Item · confidence high

The legacy stock analytics grid shows items in the item group tree with filters for value or quantity, brand, warehouse, from and to date and range (Daily, Weekly, Monthly, Quarterly, Yearly; default Monthly), a hidden opening column and one column per period. Leaf item names link to the Stock Ledger report for the chosen dates.

**Evidence** [stock_analytics.js L4–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L4-L88) `<module>`; [stock_analytics.js L90–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L90-L151) `<module>`; [stock_analytics.js L233–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L233-L240) `<module>`

---

<a id="e-misc-146"></a>

### E-MISC-146 · Legacy stock analytics grid: balances and group totals

`calculation` · trigger `client` · applies to Stock Ledger Entry · confidence high

Entries of the chosen warehouse (or all) are processed in order. By value, each entry's change comes from the grid valuation method (item's method, else the system default), except a Stock Reconciliation which replaces the balance with `qty_after_transaction` times `valuation_rate`. By quantity, the change is the entry quantity, or for a reconciliation the new quantity minus the running closing figure. Changes before the from date go to opening, within range to the period column, and processing stops at the first later entry. Period columns are then made cumulative from the opening, and leaf values are added into every ancestor group.

**Edge cases**

- The running closing figure is kept per item across warehouses, so a reconciliation with all warehouses compares one warehouse balance against the item total

**Evidence** [stock_analytics.js L153–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L153-L205) `<module>`; [stock_analytics.js L207–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L207-L231) `<module>`

---

<a id="e-misc-147"></a>

### E-MISC-147 · Stock balance report filters shared settings

`report` · trigger `client` · applies to Stock Ledger Entry · confidence high

Stock balance filters are: company (default company), mandatory from date (one month ago) and to date (today), item group, items (stock items only, filtered by group, first 10 matches), warehouses (filtered by type and company), warehouse type, valuation field type (Currency default, or Float), include UOM, show alternate UOM balance (0), show variant attributes, show stock ageing data, ignore closing balance (0), include zero stock items (1) and show dimension wise stock (0).

**Evidence** [stock_balance_report.js L3–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L3-L72) `<module>`; [stock_balance_report.js L73–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L73-L146) `<module>`

---

<a id="e-misc-148"></a>

### E-MISC-148 · Stock balance report formatting and ledger link

`report` · trigger `client` · applies to Stock Ledger Entry · confidence high

Positive outgoing quantities are shown in red and positive incoming quantities in green. A button opens the Stock Ledger report with the same filter values.

**Evidence** [stock_balance_report.js L148–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_balance_report.js#L148-L166) `<module>`

---

<a id="e-misc-149"></a>

### E-MISC-149 · Financial statement filters and defaults

`report` · trigger `client` · applies to GL Entry · confidence high

Financial statement reports require `company`, `filter_based_on` (Fiscal Year default, or Date Range) and `periodicity` (Monthly, Quarterly, Half-Yearly or Yearly, default Yearly). A date range shows and requires start and end dates; the fiscal year mode shows and requires start and end fiscal years, both defaulting to the current fiscal year. Optional finance book, presentation currency (hidden when a report template is chosen), cost centres and projects of the company complete the list. On load, missing period dates are filled from the current fiscal year. A View menu switches to Balance Sheet, Profit and Loss or Cash Flow carrying the filters (Cash Flow does not carry presentation currency).

**Evidence** [financial_statements.js L418–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L418-L515) `<module>`; [financial_statements.js L517–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L517-L551) `<module>`; [financial_statements.js L332–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L332-L399) `<module>`

---

<a id="e-misc-150"></a>

### E-MISC-150 · Financial statement cell formatting: standard and growth or margin views

`report` · trigger `client` · applies to GL Entry · confidence high

Rows with no account or section information are blank. In Growth view (from the fourth column, never the first of a dimension) and Margin view (from the third column) cells show percentages: a missing value shows NA; growth is signed (plus for zero or more) and coloured green or red, the total column shows the raw figure, and margin is green or red by sign. In the standard view the account column links to the general ledger when the row has accounts and is a tree column; top-level and group rows are bold, red when `warn_if_negative` and negative.

**Evidence** [financial_statements.js L17–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L17-L70) `<module>`; [financial_statements.js L222–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L222-L285) `<module>`

---

<a id="e-misc-151"></a>

### E-MISC-151 · Financial statement cell formatting: report templates

`report` · trigger `client` · applies to GL Entry, Financial Report Template · confidence high

With a report template, columns may be prefixed `seg_N_` to take per-segment formatting. The account column shows the section or account name, links to the ledger for detail rows or rows built from account filters, prefixes detail rows with a bullet or the configured prefix, and indents by 4 spaces per level (tree when there is one segment). Value columns are empty on blank lines, use the row's field type, and apply bold, italic, colour and red for negative values when configured. No PDF custom format is used with a template. Growth view skips the first period and margin applies to period columns only.

**Evidence** [financial_statements.js L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L12-L15) `<module>`; [financial_statements.js L72–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L72-L183) `<module>`; [financial_statements.js L185–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L185-L220) `<module>`; [financial_statements.js L52–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L52-L67) `<module>`

---

<a id="e-misc-152"></a>

### E-MISC-152 · Financial statement drill-down to ledger or ageing

`report` · trigger `client` · applies to GL Entry, Account · confidence high

Clicking an account opens General Ledger for it with company, the row's from and to dates (falling back to the fiscal year dates), project, cost centre and any selected multi-select filters. Payable and Receivable accounts instead open Accounts Payable or Accounts Receivable for that party account as of the year end date.

**Evidence** [financial_statements.js L287–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L287-L327) `<module>`

---

<a id="e-misc-153"></a>

### E-MISC-153 · Accounting dimension choices for statements

`report` · trigger `client` · applies to Accounting Dimension · confidence high

The dimension selector of financial statements offers blank, Cost Center, Project and every dimension returned by `get_dimensions_for_user`, appended when the call returns.

**Evidence** [financial_statements.js L401–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L401-L416) `<module>`

---

<a id="e-misc-154"></a>

### E-MISC-154 · Setup wizard: slides and when they are added

`automation` · trigger `client` · applies to Company · confidence high

Opening the setup wizard when a default company already exists redirects to the desk. The ERP slides (persona and organization) are not added when the ERP app already completed its setup wizard; in an HR-only setup the persona slide is left out.

**Evidence** [setup_wizard.js L3–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L3-L24) `<module>`

---

<a id="e-misc-155"></a>

### E-MISC-155 · Setup wizard: persona questions and module preselection

`defaulting` · trigger `client` · applies to Company · confidence high

The persona slide requires the industry and optionally asks who the setup is for, team size and current system, plus module checkboxes for accounting, stock, manufacturing and projects. Changing the industry ticks modules: Manufacturing and Food &amp; Beverage get accounting, stock and manufacturing; Retail, Wholesale / Distribution, E-commerce, Healthcare and Agriculture get accounting and stock; Services / Consulting, Technology / Software, Education and Non Profit get accounting and projects; Construction / Real Estate gets accounting, stock and projects; Other or unknown gets accounting only.

**Evidence** [setup_wizard.js L29–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L29-L119) `<module>`; [setup_wizard.js L344–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L344-L357) `<module>`

---

<a id="e-misc-156"></a>

### E-MISC-156 · Setup wizard: company name and abbreviation checks

`validation` · trigger `client` · applies to Company · confidence high

The organization slide refuses a company name equal to `company` in any letter case, an empty abbreviation or one longer than 10 characters. Typing the name proposes an abbreviation from the first letters of its words, cut to 10 characters and upper-cased; a longer manual entry is truncated with a warning.

**Refused when**

- Company name is literally Company
- Abbreviation is empty
- Abbreviation exceeds 10 characters

**Evidence** [setup_wizard.js L121–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L121-L179) `<module>`; [setup_wizard.js L249–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L249-L275) `<module>`

---

<a id="e-misc-157"></a>

### E-MISC-157 · Setup wizard: financial year dates and country table

`defaulting` · trigger `client` · applies to Fiscal Year · confidence high

Start and end dates are prefilled from a per-country table (for example India 04-01 to 03-31, Australia 07-01 to 06-30, South Africa 03-01 to 02-28). A country not listed uses the calendar year. If this year's start date is after today, the previous year is used. Editing the start sets the end to 12 months later minus one day. Invalid dates or a start after the end block the slide. The end date field is hidden.

**Refused when**

- A financial year date is invalid
- Start date is after end date

**Formula**

fy_end = add_months(fy_start, 12) - 1 day

**Evidence** [setup_wizard.js L181–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L181-L215) `<module>`; [setup_wizard.js L234–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L234-L240) `<module>`; [setup_wizard.js L363–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L363-L381) `<module>`

---

<a id="e-misc-158"></a>

### E-MISC-158 · Setup wizard: chart of accounts choice and preview

`integration` · trigger `client` · applies to Account · confidence high

The chart of accounts choices for the chosen country, including standard ones, come from `get_charts_for_country`. View Chart of Accounts opens a fully expanded tree preview from `get_coa` with expand and collapse buttons; nothing happens without a chosen chart.

**Evidence** [setup_wizard.js L217–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L217-L232) `<module>`; [setup_wizard.js L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L242-L247) `<module>`; [setup_wizard.js L277–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L277-L340) `<module>`

---

<a id="e-misc-159"></a>

### E-MISC-159 · Visual plant floor: data, filters and refresh

`report` · trigger `client` · applies to Workstation, Plant Floor · confidence high

The plant floor view lists workstations from `get_workstations` for a plant floor. The page version has a mandatory plant floor filter and optional machine type, machine (limited to the chosen type) and status (Production, Off, Idle, Problem, Maintenance, Setup); nothing is fetched until a plant floor is chosen. Clicking a workstation image opens it and a Refresh menu item reloads. The embedded version loads once for the given floor without filters.

**Evidence** [visual_plant.js L47–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L47-L133) `<module>`; [visual_plant.js L135–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L135-L175) `<module>`

---

<a id="e-misc-160"></a>

### E-MISC-160 · Visual plant floor: live updates

`automation` · trigger `client` · applies to Workstation · confidence high

The view subscribes to Workstation list updates and redraws when one arrives while the current route is the visual plant floor, replacing any earlier handler so only one is registered.

**Evidence** [visual_plant.js L15–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/plant_floor_visual/visual_plant.js#L15-L26) `<module>`

---

<a id="e-misc-161"></a>

### E-MISC-161 · Timesheet timer: starting a time log

`automation` · trigger `client` · applies to Timesheet · confidence high

The timer dialog requires an activity type and takes project (default the parent project), task and expected hours. Starting without an existing row removes a single blank first row, adds a `Timesheet Detail` row with system time as `from_time`, `completed` 0, and when expected hours are given a `to_time` that many hours later, then saves the timesheet. Opening the timer for an existing row resumes counting from the supplied elapsed seconds.

**Evidence** [timer.js L3–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L3-L50) `<module>`; [timer.js L53–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L53-L113) `<module>`

---

<a id="e-misc-162"></a>

### E-MISC-162 · Timesheet timer: completion, alerts and reset

`calculation` · trigger `client` · applies to Timesheet · confidence high

The stopwatch advances 1 second per tick and shows hours, minutes and seconds padded to two digits. Complete sets the row `completed` 1, copies activity type, project, task and expected hours, sets `to_time` to the current system time and saves. An alert sounds once when elapsed seconds reach expected hours times 3600. The counter resets when the dialog is no longer visible or hours exceed 99999.

**Formula**

alert when elapsed &gt;= expected_hours * 3600

**Evidence** [timer.js L115–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L115-L129) `<module>`; [timer.js L131–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L131-L174) `<module>`

---

<a id="e-misc-163"></a>

### E-MISC-163 · Party items tab: visibility and lists

`permission` · trigger `client` · applies to Customer, Supplier, Item, Party Specific Item · confidence high

On the party form's items tab, frequently bought items are shown only if the user can read Item and the order type; the restriction rules only if the user can read `Party Specific Item`; the tab is hidden when neither holds. Lists load only when the tab is active. Frequently ordered items come from `get_frequently_ordered_items` (5 per page) with order count and last-ordered date (Today, a date for the future, else relative); rules from `get_party_specific_items` (10 per page, searchable beyond that).

**Evidence** [party_items.js L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L8-L77) `<module>`; [party_items.js L212–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L212-L261) `<module>`

---

<a id="e-misc-164"></a>

### E-MISC-164 · Party items tab: adding and removing restrictions

`data-model` · trigger `client` · applies to Party Specific Item · confidence high

A restriction is created on an Item (default), Item Group (covering sub-groups) or Brand, with a mandatory value, as a `Party Specific Item` for this party; the item picker uses `party_item_query`. Removal asks for confirmation and is offered only with delete permission and only for rules not inherited (a rule with `party` set on the row is inherited from a group and cannot be removed here). Adding needs create permission.

**Conditions**

- Create or delete permission on `Party Specific Item`

**Evidence** [party_items.js L109–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L109-L127) `<module>`; [party_items.js L129–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L129-L202) `<module>`; [party_items.js L263–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L263-L297) `<module>`

---

<a id="e-misc-165"></a>

### E-MISC-165 · Party items tab: coverage counts and drill-down

`report` · trigger `client` · applies to Party Specific Item, Item · confidence high

Each rule shows how many items it covers. A count on an Item Group or Brand rule opens the Item list filtered to enabled items of the brand, or of the group including its descendants.

**Evidence** [party_items.js L79–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L79-L107) `<module>`; [party_items.js L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L204-L210) `<module>`

---

<a id="e-misc-166"></a>

### E-MISC-166 · Party overview tab: state, preferences and loading

`report` · trigger `client` · applies to Customer, Supplier · confidence high

The overview tab loads only when active. Company (saved choice, else user default) and period (Current Fiscal Year default, Last 12 Months, This Quarter, Last Fiscal Year) are remembered in browser storage per party type. Companies with activity come from `get_..._companies`; an unknown saved company is replaced by the first, and with none a No activity state offers creating the first documents the user may create. The period control and balances need read access to the party's invoice type and `GL Entry`. Stale responses are ignored.

**Evidence** [party_overview.js L3–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L3-L45) `<module>`; [party_overview.js L62–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L62-L125) `<module>`; [party_overview.js L144–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L144-L216) `<module>`; [party_overview.js L228–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L228-L249) `<module>`

---

<a id="e-misc-167"></a>

### E-MISC-167 · Party overview: recent transactions list

`report` · trigger `client` · applies to Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

Recent transactions come from `get_..._transactions` for the party, company and chosen document type (All or one of the party's types), limited to 10. Each shows document, type, date, status badge (red for Overdue, orange for unpaid or pending states, blue for Submitted or To Bill, green for Paid or Completed, gray otherwise), amount and outstanding only when above 0 (red if Overdue).

**Evidence** [party_overview.js L464–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L464-L547) `<module>`; [party_overview.js L5–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L5-L22) `<module>`

---

<a id="e-misc-168"></a>

### E-MISC-168 · Party overview: trend, pipeline and error states

`report` · trigger `client` · applies to Customer, Supplier · confidence high

Each section shows a loading placeholder, Not available when the server returns nothing, or a section error when the response lists one. Open pipeline cards show only those with data, with value rounded to whole currency, a count caption and a link to the filtered list. Money on cards has 0 decimals; short amounts use lakh-style grouping when the number format contains `,##,`. Report links open the party ledger (Accounts Receivable or Payable) or Payment Reconciliation for the company.

**Evidence** [party_overview.js L251–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L251-L272) `<module>`; [party_overview.js L413–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L413-L458) `<module>`; [party_overview.js L574–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L574-L593) `<module>`

---

<a id="e-misc-169"></a>

### E-MISC-169 · Customer overview: position cards

`report` · trigger `client` · applies to Customer, Sales Invoice · confidence high

Cards show Net Sales for the period (change since last year, invoice count), Receivable (unpaid count and days to pay), Overdue (change since last month) and Advances. Advances show as unavailable without permission; with a balance but no unpaid invoice it is called a credit balance; with unpaid invoices it offers reconciliation when the user may write `Payment Reconciliation`, else states it is not applied. Pending receivables data missing hides the three cards.

**Evidence** [customer_overview.js L48–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L48-L116) `<module>`

---

<a id="e-misc-170"></a>

### E-MISC-170 · Customer overview: ageing and credit limit panel

`calculation` · trigger `client` · applies to Customer · confidence high

Charts show receivables ageing by due date (removed when total is not above 0; note states overdue amount and share to 1 decimal, or nothing overdue) and a credit limit donut: overdue is capped at receivable, receivable is outstanding capped at used credit (both not below 0), unbilled orders are used minus receivable and available is limit minus used, only positive slices drawn. Exceeding the limit shows the excess. No limit offers setting one to users with write permission; unavailable usage is stated.

**Formula**

receivable = min(max(outstanding,0),used); overdue = min(max(overdue,0),receivable); unbilled = used - receivable; available = limit - used

**Evidence** [customer_overview.js L138–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L138-L208) `<module>`; [party_overview.js L383–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L383-L411) `<module>`

---

<a id="e-misc-171"></a>

### E-MISC-171 · Customer overview: editing the credit limit

`defaulting` · trigger `client` · applies to Customer · confidence high

Editing is refused while the form has unsaved changes. The prompted value replaces or adds the `credit_limits` row for the chosen company and the customer is saved; 0 means the group or company limit applies. If saving fails, the added row is removed or the old value restored and the form is marked unchanged.

**Refused when**

- The form has other unsaved changes

**Evidence** [customer_overview.js L224–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L224-L277) `<module>`

---

<a id="e-misc-172"></a>

### E-MISC-172 · Customer overview: pipeline and trend definitions

`report` · trigger `client` · applies to Customer, Quotation, Sales Order, Sales Invoice · confidence high

Pipeline cards: open quotations to the customer; Pending Delivery and Pending Billing link to submitted orders not Closed, Completed or On Hold, with `per_delivered` below 100 (excluding orders that skip delivery notes) or `per_billed` below 100; Unpaid Invoices to submitted non-return invoices with positive `outstanding_amount`. A note warns an order may be under both delivery and billing. The monthly trend is net of returns, with average and a month-to-date note, and links to Sales Analytics by value.

**Evidence** [customer_overview.js L280–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L280-L360) `<module>`; [customer_overview.js L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L1-L2) `<module>`; [customer_overview.js L118–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L118-L136) `<module>`

---

<a id="e-misc-173"></a>

### E-MISC-173 · Supplier overview: cards, delivery and pipeline

`report` · trigger `client` · applies to Supplier, Purchase Order, Purchase Invoice, Supplier Quotation · confidence high

Cards show Net Purchases, Payable, Overdue and Advances Paid like the customer view. A purchases versus payments chart notes paid as a percentage of invoiced, rounded to a whole number, when purchases are positive. Delivery performance is a donut of order lines on time, received late and overdue, with a scorecard link when one exists, hidden with no lines. Pipeline: submitted supplier quotations in Submitted or Partially Ordered status (with expiring count), pending receipt, pending billing and overdue deliveries, linking to the listed orders.

**Formula**

percent paid = round(paid / purchased * 100)

**Evidence** [supplier_overview.js L48–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L48-L109) `<module>`; [supplier_overview.js L111–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L111-L196) `<module>`; [supplier_overview.js L199–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L199-L263) `<module>`

---

<a id="e-misc-174"></a>

### E-MISC-174 · BOM designer tree: structure and selection

`report` · trigger `client` · applies to BOM Creator · confidence high

The design tree lists the finished good and, under each node, its parts with part name, item, quantity, UOM and amount (material cost for the finished good). Parts with children or an existing BOM are bold and collapsible; excluded parts are struck through, faded and show no item, amount or children. A dot marks parts whose `change_type` is Added or Quantity Changed. Clicking a row highlights that node.

**Evidence** [bom_tree.js L44–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L44-L101) `<module>`; [bom_tree.js L118–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L118-L149) `<module>`; [bom_tree.js L692–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L692-L700) `<module>`; [bom_tree.js L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L14-L23) `<module>`

---

<a id="e-misc-175"></a>

### E-MISC-175 · BOM designer tree: quantity edits

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

Editing a part's quantity writes it to the part's `qty`; editing the finished good quantity writes `qty` on the document, with 1 used when the entry is 0. A quantity input for a non-manual part with a `design_quantity` different from `qty` shows a marker with the design file quantity. Choosing a UOM (limited to the item's UOMs) sets it and resets `conversion_factor` to 0 so the server recomputes it. Inputs appear only when the view is editable.

**Evidence** [bom_tree.js L29–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L29-L38) `<module>`; [bom_tree.js L472–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L472-L485) `<module>`; [bom_tree.js L280–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L280-L292) `<module>`; [bom_tree.js L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L95-L101) `<module>`

---

<a id="e-misc-176"></a>

### E-MISC-176 · BOM designer tree: parts supplied by an existing BOM

`state` · trigger `client` · applies to BOM Creator, BOM · confidence high

A part uses its existing BOM when it has `bom_no`, is not marked `do_not_explode` or `exclude_from_bom` and has no included child parts. Then its materials are shown read-only from `get_bom_tree`, adding under it is locked, and the menu offers to change or remove that BOM; removing clears `bom_no` and sets `do_not_explode`.

**Evidence** [bom_tree.js L167–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L167-L171) `<module>`; [bom_tree.js L183–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L183-L229) `<module>`; [bom_tree.js L312–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L312-L329) `<module>`

---

<a id="e-misc-177"></a>

### E-MISC-177 · BOM designer tree: removing, excluding and restoring parts

`state` · trigger `client` · applies to BOM Creator · confidence high

A manually added part is deleted together with all its descendants. A part that came from a design file cannot be deleted; it is instead marked `exclude_from_bom` and can be added back. Each change marks the document unsaved.

**Evidence** [bom_tree.js L151–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L151-L165) `<module>`; [bom_tree.js L649–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L649-L681) `<module>`

---

<a id="e-misc-178"></a>

### E-MISC-178 · BOM designer tree: adding materials

`defaulting` · trigger `client` · applies to BOM Creator, Item · confidence high

Adding an item under a node creates a `BOM Creator Item` row with node id one above the highest existing, that parent node, part number and name from the item, the item's stock UOM, quantity 1 and source Manual. Assigning an item to an existing node sets item code, name and stock UOM and clears `bom_no`; assigning at the root sets the document `item_code`.

**Formula**

node_id = max(existing node_id, 0) + 1

**Evidence** [bom_tree.js L505–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L505-L522) `<module>`; [bom_tree.js L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L618-L641) `<module>`

---

<a id="e-misc-179"></a>

### E-MISC-179 · BOM designer tree: get items from a BOM

`automation` · trigger `client` · applies to BOM Creator, BOM · confidence high

Get Items from BOM asks for a submitted BOM of the node's item (default the item's `default_bom`) and whether to include sub-assembly items. The returned tree is added recursively as manual rows with new node ids; the number added is reported.

**Evidence** [bom_tree.js L524–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L524-L562) `<module>`; [bom_tree.js L601–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L601-L616) `<module>`

---

<a id="e-misc-180"></a>

### E-MISC-180 · BOM designer tree: include an existing BOM

`state` · trigger `client` · applies to BOM Creator, BOM · confidence high

Include Existing BOM asks for a submitted active BOM of the part's item (default its current or the item's default BOM), warning that included parts under it will be removed. Manual children are deleted, others are marked excluded, then the part gets `bom_no` with `do_not_explode` 0.

**Evidence** [bom_tree.js L564–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L564-L599) `<module>`

---

<a id="e-misc-181"></a>

### E-MISC-181 · BOM designer tree: images, 3D models and placement menu

`integration` · trigger `client` · applies to BOM Creator, Item · confidence high

A node with an item can set the item image: from the 3D geometry capture when the node has geometry, else by uploading an image to the item's `image`. Manual parts can upload a `.step`, `.stp`, `.stl` or `.glb` model into `model_file`; once uploaded the menu shows how many of the quantity are placed and starts placement. Groups offer expand and collapse all.

**Evidence** [bom_tree.js L342–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L342-L360) `<module>`; [bom_tree.js L429–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L429-L453) `<module>`; [bom_tree.js L312–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L312-L321) `<module>`

---

<a id="e-misc-182"></a>

### E-MISC-182 · BOM designer view: layout and tabs

`report` · trigger `client` · applies to BOM Creator · confidence high

The design view shows a 3D model pane only when `design_file` ends in .step or .stp, and reloads its state when the document or design file changes (Operations tab, finished good BOM). When `track_semi_finished_goods` is set it offers Operations and Parts tabs with counts; otherwise it shows the part tree. A node is editable while the document is draft or its `status` is Submitted or Failed.

**Evidence** [design_view.js L29–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L29-L44) `<module>`; [design_view.js L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L113-L129) `<module>`; [design_view.js L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L184-L208) `<module>`; [design_view.js L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L269-L271) `<module>`

---

<a id="e-misc-183"></a>

### E-MISC-183 · BOM designer view: summary counts

`calculation` · trigger `client` · applies to BOM Creator · confidence high

With semi-finished goods the summary shows the number of operations, total `time_in_mins`, unused parts, BOMs to be created (finished good plus each distinct `bom_node_id` of operations and materials) and total cost. Otherwise it shows parts not excluded (by themselves or an ancestor), removed parts, unmapped parts on submitted documents, BOMs to be created (distinct sub-assemblies by item or node, plus 1) and `raw_material_cost` when non-zero.

**Formula**

boms = |distinct assemblies| + 1

**Evidence** [design_view.js L215–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L215-L257) `<module>`; [design_view.js L287–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L287-L290) `<module>`

---

<a id="e-misc-184"></a>

### E-MISC-184 · BOM designer view: unused parts and default quantity

`calculation` · trigger `client` · applies to BOM Creator · confidence high

A part is unused when it is not expandable, not referenced as a BOM node, material part or operation output, not excluded, and not inside a used part that is not itself a BOM node. The default quantity of a part inside a BOM node is the product of the quantities (blank as 1) along the chain from the part up to, excluding, that node.

**Formula**

default quantity = product(part.qty or 1) over part and ancestors below the BOM node

**Evidence** [design_view.js L292–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L292-L332) `<module>`

---

<a id="e-misc-185"></a>

### E-MISC-185 · BOM designer view: matching model geometry to parts

`integration` · trigger `client` · applies to BOM Creator · confidence high

A mesh path belongs to a part when, after the root named by `design_name` or `part_number`, its top ancestor and the further ancestors appear in order by part name or number and a later segment names the part or one of its descendants. Selecting rows highlights matching meshes; picking a mesh selects the first non-expandable part that matches.

**Evidence** [design_view.js L334–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L334-L396) `<module>`

---

<a id="e-misc-186"></a>

### E-MISC-186 · BOM designer view: item images and new item defaults

`automation` · trigger `client` · applies to BOM Creator, Item · confidence high

Item images are loaded for all items in the design. Creating an item from a node proposes the part number and name (design values for the finished good), description from the part or name, and the document's `item_group`. After a new item is created, if it has no image and the node has geometry, a picture is captured and uploaded as a public file on the item's `image`; a failed upload is reported.

**Refused when**

- The item image upload fails

**Evidence** [design_view.js L398–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L398-L429) `<module>`; [design_view.js L431–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L431-L489) `<module>`

---

<a id="e-misc-187"></a>

### E-MISC-187 · BOM designer view: item mapping cells and keyboard moves

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

Clicking an item cell opens an item link field; choosing a different item assigns it to the node. Arrow up and down move to the neighbouring cell when the list is closed, and Escape closes an open list. Link lists stay closed until typing when reopened after redraw and are positioned to stay on screen, closing on scroll.

**Evidence** [design_view.js L131–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L131-L182) `<module>`; [link_field.js L1–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/link_field.js#L1-L47) `<module>`; [link_field.js L49–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/link_field.js#L49-L78) `<module>`

---

<a id="e-misc-188"></a>

### E-MISC-188 · 3D model file loading

`integration` · trigger `client` · applies to BOM Creator · confidence high

Model files are read by extension: stl as one mesh, glb preserving mesh names and colours, anything else as STEP through a reader loaded once from the application's assets, keeping the assembly path of each mesh. A missing reader, unreadable STEP or failed download raises an error message.

**Refused when**

- The 3D viewer assets are missing
- The STEP file cannot be read
- The model file cannot be downloaded

**Evidence** [model_loaders.js L9–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_loaders.js#L9-L59) `<module>`; [model_loaders.js L79–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_loaders.js#L79-L111) `<module>`

---

<a id="e-misc-189"></a>

### E-MISC-189 · BOM operations editor: BOM selection and quantities

`calculation` · trigger `client` · applies to BOM Creator · confidence high

The editor shows the operations and raw materials of one BOM node at a time, the finished good BOM (node 0) or a sub-assembly BOM, chosen with tabs. A sub-assembly BOM is for 1 unit; the finished good BOM is for the document `qty` (blank as 1). Material and output quantities are shown as stored value times BOM quantity at the `qty` precision, and typed values are divided back before storing (an output that becomes 0 is stored as 1).

**Formula**

shown = round(stored quantity * BOM quantity, precision); stored = typed / BOM quantity

**Evidence** [operations_editor.js L31–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L31-L51) `<module>`; [operations_editor.js L425–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L425-L438) `<module>`; [operation_panels.js L5–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operation_panels.js#L5-L38) `<module>`

---

<a id="e-misc-190"></a>

### E-MISC-190 · BOM operations editor: cards, outputs and materials

`report` · trigger `client` · applies to BOM Creator · confidence high

Materials not linked to an operation appear in a separate card (also when there are no operations). Each operation card has operation, workstation type, minutes, materials, an add row, and an output row for the last step (finished good or sub-assembly) or for any step when semi-finished goods are tracked (semi-finished item). A later step may consume an earlier step's output once, via a button. A connector says the output is used later or then. On submitted documents a material without an item shows Not Mapped.

**Evidence** [operations_editor.js L53–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L53-L102) `<module>`; [operations_editor.js L154–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L154-L222) `<module>`; [operations_editor.js L224–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L224-L306) `<module>`

---

<a id="e-misc-191"></a>

### E-MISC-191 · BOM operations editor: choosing operation, output and materials

`defaulting` · trigger `client` · applies to BOM Creator, Operation, Workstation · confidence high

Choosing an operation fills `workstation_type` (keeping an existing one, else the type of the operation's default workstation) and `time_in_mins` (keeping an existing value, else `total_operation_time`). Choosing an output or material item links an unused design part with that item if one exists, else stores the item code. A new material row records node, operation, part, item or source step, with default quantity from the part chain, the source step's output quantity (blank 1) or 1.

**Evidence** [operations_editor.js L308–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L308-L349) `<module>`; [operations_editor.js L363–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L363-L423) `<module>`

---

<a id="e-misc-192"></a>

### E-MISC-192 · BOM operations editor: adding and removing rows and sub-assemblies

`state` · trigger `client` · applies to BOM Creator · confidence high

A new operation gets the next `operation_id`, the current BOM node and output quantity 1. Removing an operation also removes this BOM's materials under it and materials consuming its output. Adding a sub-assembly picks an unused BOM node part with the item (or creates a manual part under the root) and switches to it; items already heading a BOM are not offered. Clicking a step highlights its parts.

**Formula**

operation_id = max(existing, 0) + 1

**Evidence** [operations_editor.js L440–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L440-L517) `<module>`; [operations_editor.js L11–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L11-L21) `<module>`

---

<a id="e-misc-193"></a>

### E-MISC-193 · BOM operations editor: unused parts tray

`report` · trigger `client` · applies to BOM Creator · confidence high

Parts not used in any BOM are listed with their quantity and a count; an editable document lets each be added to an operation step of the current BOM (or its raw materials when it has no operations).

**Evidence** [operation_panels.js L40–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operation_panels.js#L40-L70) `<module>`

---

<a id="e-misc-194"></a>

### E-MISC-194 · BOM creator parts table

`report` · trigger `client` · applies to BOM Creator · confidence high

The Parts tab lists all parts hierarchically with item, usage and quantity. Usage is shown in this priority: Own BOM (the part heads a BOM), Output of an operation, used as material (with BOM and operation), inside a used assembly, parts used directly (expandable), else Not Used. Rows highlight on click; change type is marked.

**Evidence** [parts_table.js L20–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/parts_table.js#L20-L71) `<module>`; [parts_table.js L73–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/parts_table.js#L73-L112) `<module>`

---

<a id="e-misc-195"></a>

### E-MISC-195 · 3D viewer: highlighting, picking and image capture

`report` · trigger `client` · applies to BOM Creator · confidence high

Selected meshes turn blue and others become opaque at 0.25. A click that moves less than 4 pixels picks a part (placed objects first, then the nearest opaque mesh). Captures render matching meshes (one only for a single part) on white at 512 pixels and centre the drawing with a margin, ignoring pixels brighter than 245 on every channel. The camera fits the bounding box.

**Evidence** [model_viewer.js L41–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L41-L59) `<module>`; [model_viewer.js L61–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L61-L129) `<module>`; [model_viewer.js L178–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L178-L219) `<module>`

---

<a id="e-misc-196"></a>

### E-MISC-196 · 3D placement of manual part models

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

Placing needs a loaded design model, else a message asks to open a STEP design. A click on the model drops the part model offset by half its depth along the surface normal with no rotation. Placements are stored as a JSON list in the part's `placements`; a placement can be moved, rotated or removed while editable, and excluded parts are not drawn. Escape, Done or Cancel finish.

**Refused when**

- No model is loaded

**Evidence** [placement_panel.js L27–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L27-L103) `<module>`; [placement_panel.js L105–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L105-L153) `<module>`; [placement_layer.js L48–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_layer.js#L48-L110) `<module>`

---

<a id="e-misc-197"></a>

### E-MISC-197 · BOM designer view: event wiring and selection

`report` · trigger `client` · applies to BOM Creator · confidence high

Selecting rows stores their node ids, marks them in the tree and parts table and highlights the matching meshes. Leaving the view disposes the 3D viewer. Focusing quantity or time inputs selects their content.

**Evidence** [design_view.js L334–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L334-L343) `<module>`; [design_view.js L19–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L19-L27) `<module>`; [design_view.js L491–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L491-L493) `<module>`

---

<a id="e-misc-198"></a>

### E-MISC-198 · Appointment booking page: date, timezone and slots

`validation` · trigger `client` · applies to Appointment · confidence high

The public booking page loads booking settings and time zones, preselects the visitor's guessed time zone and limits the date from today to today plus `advance_booking_days`. An empty date clears the slots and asks for one. Slots come from `get_appointment_slots` for date and zone (stale responses ignored); none gives a no-slots message. Unavailable slots cannot be picked, the first available is preselected, each shows start and end (`appointment_duration` minutes later) in the chosen zone, and Next is disabled until a slot is chosen.

**Refused when**

- No date selected
- Next pressed without a date and time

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

The app registers `after_install`, `after_app_install` and `after_app_uninstall` handlers, restricts customer territory permissions after every migration, marks the patch `update_serial_batch_entries` as never skippable, runs a setup wizard stage provider, extends boot information with company data and service-level document types, and creates a portal Customer or Supplier on session creation.

**Edge cases**

- A failure of the never-skip patch stops migration even when skipping failing patches is requested

**Evidence** [hooks.py L100–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L100-L121) `<module>`; [hooks.py L783–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L783-L791) `<module>`

---

<a id="e-misc-201"></a>

### E-MISC-201 · Module placement in the navigation

`data-model` · trigger `desk navigation` · applies to ERPNext app · confidence high

Some modules are reachable only through code and are shown inside another sidebar: integrations, utilities, telephony, communication, EDI and bulk transaction under Setup; subcontracting under Manufacturing; regional under Accounts; maintenance under Quality Management. The app is offered on the apps screen with a permission check and a home route.

**Evidence** [hooks.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L13-L46) `<module>`

---

<a id="e-misc-202"></a>

### E-MISC-202 · Treeviews, calendars, website generators and print hooks

`data-model` · trigger `metadata registration` · applies to ERPNext app · confidence high

Account, Cost Center, Warehouse, Item Group, Customer Group, Supplier Group, Sales Person, Territory and Department are trees; Task, Work Order, Sales Order, Holiday List and ToDo have calendars; BOM and Sales Partner generate web pages. Demo data deletion applies to the listed master types, and the Delete Demo Data menu action appears only when a demo company exists. Jinja exposes a serial or batch lookup method.

**Evidence** [hooks.py L123–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L123-L160) `<module>`; [hooks.py L263–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L263-L272) `<module>`

---

<a id="e-misc-203"></a>

### E-MISC-203 · Portal routes, menu and website permission

`permission` · trigger `portal routing` · applies to Website Portal · confidence high

Portal routes map orders, invoices, quotations, shipments, supplier quotations, purchase orders and invoices, request for quotation, addresses and material requests to list and detail pages. The menu shows Projects, Quotations, Orders, Invoices, Shipments, Issues, Addresses, Timesheets and Material Request to customers, and request for quotation, supplier quotation and purchase documents to suppliers; Newsletter and Appointment Booking have no role. Website permission for these documents is delegated to the contact-based check (Issue has its own).

**Evidence** [hooks.py L163–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L163-L261) `<module>`; [hooks.py L274–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L274-L340) `<module>`; [hooks.py L392–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L403) `<module>`

---

<a id="e-misc-204"></a>

### E-MISC-204 · Record-level permission hooks

`permission` · trigger `list queries and document access` · applies to Call Log, Contract, Voice Call Settings, Item, Customer, Supplier, Asset Activity, Activity Cost · confidence high

Query and document permission functions are attached to Asset Activity, Call Log, Contract and Voice Call Settings; company restriction controls Item, Customer and Supplier, plus an inherited restriction applied to every document type; a linked-company check covers documents such as Activity Cost, asset logs, Bank Guarantee, Packing Slip and Project Update. Employee has an upload permission check.

**Evidence** [hooks.py L348–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L348-L390) `<module>`

---

<a id="e-misc-205"></a>

### E-MISC-205 · Validations applied to every document and by document type

`validation` · trigger `validate, submit, cancel, trash, rename and insert events` · applies to All documents · confidence high

Every document validation applies service level agreements, refuses work while a deletion record job is running and validates the transaction company. Period-closing document types also check the accounting period on save. Item, Customer and Supplier validate allowed companies; Item updates and renames reindex item search. Stock Entry submit and cancel refresh material request quantities. User events maintain contacts, employee role and portal role. Sales Invoice submit and cancel run Italy handlers and deletion is permission checked; Purchase Invoice validation runs UAE reverse-charge total and return checks.

**Evidence** [hooks.py L429–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L480) `<module>`; [hooks.py L482–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L482-L512) `<module>`; [hooks.py L406–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L425) `<module>`

---

<a id="e-misc-206"></a>

### E-MISC-206 · Terms, naming series variables and cancel exemptions

`defaulting` · trigger `validate and naming` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Purchase Order, Material Request · confidence high

Sales and purchase documents from quotation to request for quotation fill terms and conditions after their own validation. Naming series variables FY, TFY, ABBR, MM, DD, YY, YYYY, JJJ and WW are resolved by the accounts parser. Payment Entry and Asset Depreciation Schedule are not cancelled automatically when a linked document is cancelled.

**Evidence** [hooks.py L513–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L513-L541) `<module>`

---

<a id="e-misc-207"></a>

### E-MISC-207 · Scheduled background jobs

`automation` · trigger `scheduler` · applies to Scheduler · confidence high

Every 15 minutes BOM cost update jobs resume and parallel reposting runs. Hourly maintenance covers expiring unverified appointments, stock reposting, bulk transaction retry, project status collection and reminders, Plaid synchronization, video statistics and bank transaction rules; hourly jobs include project reminders and failing overdue service agreements. Daily maintenance auto-closes issues and opportunities, updates invoice statuses, expires quotations, creates fiscal years, reorders items, processes subscriptions, sends digests, posts depreciation and more; weekly and monthly jobs audit the stock ledger, revalue exchange rates and process deferred accounting.

**Evidence** [hooks.py L543–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L543-L607) `<module>`

---

<a id="e-misc-208"></a>

### E-MISC-208 · Regional method overrides by company country

`automation` · trigger `regional override resolution` · applies to Sales Invoice, Purchase Invoice · confidence high

Country-specific implementations replace generic methods: United Arab Emirates and Saudi Arabia replace itemised tax data update (the UAE also the regional purchase GL entries); Italy replaces itemised tax data and the regional validation with its sales invoice checks; France only overrides a test method.

**Edge cases**

- No override for India exists in this app

**Evidence** [hooks.py L718–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L730) `<module>`

---

<a id="e-misc-209"></a>

### E-MISC-209 · Document type lists used by accounting features

`data-model` · trigger `feature configuration` · applies to GL Entry, Payment Ledger Entry · confidence high

The app declares which documents take part in features: invoice doctypes, advance receivable (Sales Order) and payable (Purchase Order), bank reconciliation sources (Payment Entry, Journal Entry, both invoices), accounting dimension targets (ledger entries, headers and child rows), subscription documents, repostable documents and bank clearance queries.

**Evidence** [hooks.py L629–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L716) `<module>`; [hooks.py L804–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L812) `<module>`

---

<a id="e-misc-210"></a>

### E-MISC-210 · Privacy, search, log retention and import providers

`integration` · trigger `platform services` · applies to Lead, Opportunity, Customer, Supplier · confidence high

Personal data deletion redacts Lead contact fields by `email_id` and Opportunity contact fields by `contact_email`. Global search indexes a ranked list from Customer to Employee. Repost Item Valuation logs are kept 60 days by default. Customer and Supplier imports use the party provider that loads contacts and addresses in one file. No custom financial report methods are registered by default.

**Settings**

- `default_log_clearing_doctypes` retention of 60 days

**Evidence** [hooks.py L732–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L732-L781) `<module>`; [hooks.py L792–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L792-L828) `<module>`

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

Domain presets set desktop icons and the default portal role Customer. Distribution, manufacturing and retail turn on `show_barcode_field` in Stock Settings; services turns it off. Manufacturing also collapses the manufacturing section of Item unless it is a stock item.

**Evidence** [distribution.py L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/distribution.py#L1-L16) `<module>`; [manufacturing.py L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/manufacturing.py#L1-L25) `<module>`; [services.py L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/services.py#L1-L17) `<module>`; [retail.py L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/domains/retail.py#L1-L14) `<module>`

---

<a id="e-misc-213"></a>

### E-MISC-213 · Deprecation warnings policy

`automation` · trigger `calling deprecated code` · applies to ERPNext app · confidence high

Deprecated functions are wrapped to emit a warning naming the marked date and removal version. Version 15 and 16 warning classes differ: the version 15 class is an error by default, version 16 is a warning, and version 17 is ignored by default. Old helpers for itemised taxable amount (summed `net_amount` by item code or name) and POS profile and warehouse lookups forward to replacements with flipped arguments.

**Evidence** [deprecation_dumpster.py L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L49-L63) `<module>`; [deprecation_dumpster.py L65–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L65-L99) `<module>`; [deprecation_dumpster.py L124–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L124-L163) `<module>`

---

<a id="e-misc-214"></a>

### E-MISC-214 · Italy electronic invoicing code tables

`data-model` · trigger `selection values` · applies to Company, Sales Invoice, Mode of Payment · confidence high

Fixed lists define Italian fiscal regimes (RF01 to RF19 without RF03), tax exemption reasons N1 to N7, payment mode codes MP01 to MP23, VAT collectability (immediate, deferred, split payment) and province codes by province name.

**Evidence** [__init__.py L1–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L1-L57) `<module>`; [__init__.py L59–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L59-L172) `<module>`

---

<a id="e-misc-215"></a>

### E-MISC-215 · Boot company fields and user defaults

`permission` · trigger `desk boot` · applies to Company · confidence high

Boot data carries company name, default currency, country, letter head and perpetual inventory flag; users with read access additionally get cost center, default selling and buying terms, default bank account and exchange gain or loss account. Company and Territory are standard user defaults.

**Evidence** [boot.py L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L12-L26) `<module>`; [__init__.py L19–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/__init__.py#L19-L20) `<module>`

---

<a id="e-misc-216"></a>

### E-MISC-216 · Fixed module constants for imports, portal and public pages

`data-model` · trigger `module configuration` · applies to Video, Code List, Appointment, Supplier Invoice, Lower Deduction Certificate · confidence high

Constants fix behaviour: remote genericode fetch times out after 15 seconds and local paths under /files/ or /private/files/ are accepted with default name genericode.xml; supplier invoice types TD04 and TD08 are returns; a used lower deduction certificate keeps company, supplier, category, PAN, rate and validity dates fixed; portal order pages cover quotation through purchase invoice types; booking slot requests are limited to 60 per minute; YouTube addresses are only youtube.com, youtu.be and youtube-nocookie.com with 11-character ids; help forum requests time out after 10 seconds.

**Evidence** [code_list_import.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L13-L15) `<module>`; [import_supplier_invoice.py L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L21-L21) `<module>`; [lower_deduction_certificate.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L13-L21) `<module>`; [order.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L13-L21) `<module>`; [index.py L11–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L11-L14) `<module>`; [video.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L14-L16) `<module>`; [help.py L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/help.py#L5-L5) `<module>`

---

<a id="e-misc-217"></a>

### E-MISC-217 · Activity log references cleaned by document type

`data-model` · trigger `log maintenance` · applies to Comment, Version, ToDo, DocShare, View Log, Document Follow, Notification Log · confidence high

A fixed map names the reference type and name fields of each activity log (Comment, Version, ToDo, DocShare, View Log, Document Follow, Notification Log), used when records are renamed or removed. Party import contact fields are mobile number, email and first and last name.

**Evidence** [__init__.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L11-L19) `<module>`; [party_import_provider.py L16–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L16-L19) `<module>`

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

<a id="e-misc-238"></a>

### E-MISC-238 · Bulk log list count

`report` · trigger `api: virtual doctype count` · applies to Bulk Transaction Log · confidence high

The record count of the list requires read permission and is the number of distinct detail dates that satisfy the date filters. No dashboard statistics are produced.

**Refused when**

- Refused when the user may not read Bulk Transaction Log.

**Evidence** [bulk_transaction_log.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L85-L94) `BulkTransactionLog.get_count`

**Tests cited** `TestBulkTransactionLog.test_list_and_count_keep_the_filter_operator`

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
