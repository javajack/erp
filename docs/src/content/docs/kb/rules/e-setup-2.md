---
title: "E-SETUP: rules 121 to 263"
description: "Rule catalogue for Company, masters, authorisation and setup, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-121"></a>

### E-SETUP-121 · Company: rounding, exchange and deferred accounting defaults

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Accounts and cost centre for rounding, exchange differences, unrealised profit and deferrals. Fields: `round_off_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `round_off_cost_center` (Link to Cost Center; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `round_off_for_opening` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `exchange_gain_loss_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `unrealized_exchange_gain_loss_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `unrealized_profit_loss_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_deferred_revenue_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_deferred_expense_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions).

**Evidence** [company.json L359–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L359-L376) `<module>`; [company.json L386–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L386-L403) `<module>`; [company.json L446–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L446-L463) `<module>`; [company.json L763–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L763-L771) `<module>`; [company.json L935–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L935-L943) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-122"></a>

### E-SETUP-122 · Company: advance payment settings

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Whether advances are held in separate accounts and when reconciliation takes effect. Fields: `book_advance_payments_in_separate_party_account` (Check; default 0); `reconcile_on_advance_payment_date` (Check; default 0; hidden; shown only when advances are booked in a separate party account); `reconciliation_takes_effect_on` (Select; choices Advance Payment Date, Oldest Of Invoice Or Advance, Reconciliation Date; default Oldest Of Invoice Or Advance); `default_advance_received_account` (Link to Account; shown only when advances are booked in a separate party account; mandatory when a field named book_advance_payments_as_liability is set (no field of that name exists among the Company fields); not carried to copies; not filtered by user permissions); `default_advance_paid_account` (Link to Account; shown only when advances are booked in a separate party account; mandatory when a field named book_advance_payments_as_liability is set (no field of that name exists among the Company fields); not carried to copies; not filtered by user permissions).

**Evidence** [company.json L814–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L814-L837) `<module>`; [company.json L842–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L842-L848) `<module>`; [company.json L915–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L915-L923) `<module>`; [company.json L971–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L971-L977) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-123"></a>

### E-SETUP-123 · Company: exchange rate revaluation and period controls

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Automatic revaluation, the accounting freeze date and the budget exception role. Fields: `auto_exchange_rate_revaluation` (Check; default 0); `auto_err_frequency` (Select; choices Daily, Weekly, Monthly); `submit_err_jv` (Check; default 0); `accounts_frozen_till_date` (Date); `role_allowed_for_frozen_entries` (Link to Role); `exception_budget_approver_role` (Link to Role).

**Evidence** [company.json L615–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L615-L620) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [company.json L1056–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1056-L1061) `<module>`; [company.json L1071–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1071-L1076) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-124"></a>

### E-SETUP-124 · Company: fixed asset defaults

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Accounts, cost centre and series used by asset depreciation and disposal. Fields: `accumulated_depreciation_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `depreciation_expense_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `series_for_depreciation_entry` (Data); `disposal_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `depreciation_cost_center` (Link to Cost Center; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `capital_work_in_progress_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `asset_received_but_not_billed` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions).

**Evidence** [company.json L547–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L547-L569) `<module>`; [company.json L574–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L574-L609) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-125"></a>

### E-SETUP-125 · Company: inventory accounting settings

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Perpetual inventory, valuation method and stock related accounts. Fields: `enable_perpetual_inventory` (Check; default 1); `enable_item_wise_inventory_account` (Check; default 0); `enable_provisional_accounting_for_non_stock_items` (Check; default 0); `default_inventory_account` (Link to Account); `valuation_method` (Select; choices FIFO, Moving Average, LIFO; mandatory; default FIFO); `stock_adjustment_account` (Link to Account; not carried to copies; not filtered by user permissions); `default_purchase_price_variance_account` (Link to Account; not carried to copies; not filtered by user permissions); `default_manufacturing_variance_account` (Link to Account; not carried to copies; not filtered by user permissions); `stock_received_but_not_billed` (Link to Account; not carried to copies; not filtered by user permissions); `default_provisional_account` (Link to Account; not carried to copies; not filtered by user permissions).

**Evidence** [company.json L494–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L534) `<module>`; [company.json L539–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L539-L546) `<module>`; [company.json L795–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L808) `<module>`; [company.json L1014–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1028) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-126"></a>

### E-SETUP-126 · Company: purchase, service and stock expense accounts

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Extra expense and contra accounts. Fields: `purchase_expense_account` (Link to Account); `purchase_expense_contra_account` (Link to Account); `service_expense_account` (Link to Account); `expenses_added_to_stock_account` (Link to Account); `expenses_added_to_stock_contra_account` (Link to Account); `default_operating_cost_account` (Link to Account).

**Evidence** [company.json L888–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L888-L893) `<module>`; [company.json L898–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L898-L903) `<module>`; [company.json L929–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L929-L934) `<module>`; [company.json L995–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L995-L1013) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-127"></a>

### E-SETUP-127 · Company: warehouse defaults

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Default warehouses by purpose; the choices exclude group and disabled warehouses. Fields: `default_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0); `sample_retention_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0); `default_in_transit_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0 and warehouse_type = Transit); `default_warehouse_for_sales_return` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0); `default_wip_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0); `default_fg_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0); `default_scrap_warehouse` (Link to Warehouse; choices limited to is_group = 0 and disabled = 0).

**Evidence** [company.json L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L275-L281) `<module>`; [company.json L732–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L732-L738) `<module>`; [company.json L744–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L744-L758) `<module>`; [company.json L1029–1049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1029-L1049) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-128"></a>

### E-SETUP-128 · Employee: record type and naming

`naming` · trigger `on-definition:Employee` · applies to Employee · confidence high

An Employee record holds personal, employment and exit data; employees form a reporting tree. Employee is a regular master or document, a tree linked through reports_to, not submittable, named from a naming series, changes are tracked, records may be renamed, bulk import is allowed. The record is displayed by its `employee_name` (title field).

**Evidence** [employee.json L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L4-L6) `<module>`; [employee.json L847–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L847-L847) `<module>`; [employee.json L852–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L852-L852) `<module>`; [employee.json L854–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L854-L854) `<module>`; [employee.json L938–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L938-L938) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`; [employee.json L937–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L937-L937) `<module>`

---

<a id="e-setup-129"></a>

### E-SETUP-129 · Employee: role permissions

`permission` · trigger `on-access:Employee` · applies to Employee · confidence high

Permissions on Employee by role (anything not listed is refused to that role). Employee: read, report, print, email. HR User: read, write, create, delete, import, export, share, report, print, email. HR Manager: read, write, create, delete, import, export, share, report, print, email. Accounts Manager: select. Accounts User: select. Delivery Manager: select. Fleet Manager: select. Manufacturing Manager: select. Manufacturing User: select. Projects User: select. Quality Manager: select. Sales Master Manager: select. Stock Manager: select.

**Evidence** [employee.json L857–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L857-L929) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-130"></a>

### E-SETUP-130 · Employee: name and identity

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Core identity of the employee. Fields: `employee` (Data; hidden; not carried to copies); `naming_series` (Select; choices HR-EMP-; cannot be changed after first save; not carried to copies); `salutation` (Link to Salutation); `first_name` (Data; mandatory); `middle_name` (Data); `last_name` (Data); `employee_name` (Data; read-only); `image` (Attach Image; hidden; not carried to copies); `gender` (Link to Gender; mandatory); `date_of_birth` (Date; mandatory); `employee_number` (Data); `attendance_device_id` (Data; unique; not carried to copies); `status` (Select; choices Active, Inactive, Suspended, Left; mandatory; default Active).

**Evidence** [employee.json L130–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L130-L193) `<module>`; [employee.json L209–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L209-L244) `<module>`; [employee.json L713–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L713-L719) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-131"></a>

### E-SETUP-131 · Employee: company placement

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Where the employee works and to whom they report. Fields: `company` (Link to Company; mandatory); `department` (Link to Department); `designation` (Link to Designation); `reports_to` (Link to Employee; not filtered by user permissions); `branch` (Link to Branch); `holiday_list` (Link to Holiday List; not filtered by user permissions); `date_of_joining` (Date; mandatory); `lft` (Int; read-only; hidden); `rgt` (Int; read-only; hidden); `old_parent` (Data; hidden; not filtered by user permissions).

**Evidence** [employee.json L200–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L200-L208) `<module>`; [employee.json L245–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L245-L252) `<module>`; [employee.json L355–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L355-L407) `<module>`; [employee.json L692–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L692-L712) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-132"></a>

### E-SETUP-132 · Employee: system user linkage

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Linking the employee to a login and restricting that login. Fields: `user_id` (Link to User; not filtered by user permissions); `create_user_permission` (Check; default 1; shown only when user_id is set or create_user_automatically is ticked); `create_user_automatically` (Check; default 0; cannot be changed after first save; shown only when the record is new and has no user_id).

**Evidence** [employee.json L284–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L284-L308) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-133"></a>

### E-SETUP-133 · Employee: confirmation and contract dates

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Employment milestones. Fields: `scheduled_confirmation_date` (Date); `final_confirmation_date` (Date); `contract_end_date` (Date); `notice_number_of_days` (Int); `date_of_retirement` (Date).

**Evidence** [employee.json L316–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L316-L329) `<module>`; [employee.json L334–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L334-L354) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-134"></a>

### E-SETUP-134 · Employee: salary information

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Pay mode, bank details and cost to company. Fields: `ctc` (Currency; currency taken from salary_currency); `salary_currency` (Link to Currency); `salary_mode` (Select; choices Bank, Cash, Cheque or blank); `bank_name` (Data; shown only when salary_mode is Bank); `bank_ac_no` (Data; shown only when salary_mode is Bank); `iban` (Data; IBAN format; shown only when salary_mode is Bank).

**Evidence** [employee.json L416–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L416-L439) `<module>`; [employee.json L734–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L734-L745) `<module>`; [employee.json L832–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L832-L838) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-135"></a>

### E-SETUP-135 · Employee: contact and address details

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Phone, email and addresses. Fields: `cell_number` (Data; Phone format); `company_email` (Data; Email format); `personal_email` (Data; Email format); `prefered_contact_email` (Select; choices Company Email, Personal Email, User ID or blank); `prefered_email` (Data; Email format; read-only); `unsubscribed` (Check; default 0); `current_address` (Small Text); `current_accommodation_type` (Select; choices Rented, Owned or blank); `permanent_address` (Small Text); `permanent_accommodation_type` (Select; choices Rented, Owned or blank).

**Evidence** [employee.json L446–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L446-L491) `<module>`; [employee.json L497–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L497-L518) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-136"></a>

### E-SETUP-136 · Employee: emergency contact

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Who to call in an emergency. Fields: `person_to_be_contacted` (Data); `emergency_phone_number` (Data; Phone format); `relation` (Data).

**Evidence** [employee.json L259–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L259-L276) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-137"></a>

### E-SETUP-137 · Employee: personal and passport details

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Personal background and passport data. Fields: `marital_status` (Select; choices Single, Married, Divorced, Widowed or blank); `family_background` (Small Text); `blood_group` (Select; choices A+, A-, B+, B-, AB+, AB-, O+, O- or blank); `health_details` (Small Text); `passport_number` (Data); `date_of_issue` (Date); `valid_upto` (Date); `place_of_issue` (Data); `bio` (Text Editor).

**Evidence** [employee.json L519–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L519-L524) `<module>`; [employee.json L531–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L531-L550) `<module>`; [employee.json L556–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L556-L579) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-138"></a>

### E-SETUP-138 · Employee: history tables

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Education, outside experience and internal postings. Fields: `education` (Table to Employee Education); `external_work_history` (Table to Employee External Work History); `internal_work_history` (Table to Employee Internal Work History).

**Evidence** [employee.json L586–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L586-L591) `<module>`; [employee.json L599–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L599-L604) `<module>`; [employee.json L612–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L612-L617) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-139"></a>

### E-SETUP-139 · Employee: exit details

`data-model` · trigger `on-definition:Employee` · applies to Employee · confidence high

Resignation and leaving data. Fields: `resignation_letter_date` (Date); `relieving_date` (Date; mandatory when status is Left; not carried to copies); `held_on` (Date); `new_workplace` (Data); `leave_encashed` (Select; choices Yes, No or blank); `encashment_date` (Date; shown only when leave_encashed is Yes); `reason_for_leaving` (Small Text); `feedback` (Small Text).

**Evidence** [employee.json L625–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L625-L663) `<module>`; [employee.json L671–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L671-L691) `<module>`; [employee.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L17-L24) `EmployeeUserDisabledError`

---

<a id="e-setup-140"></a>

### E-SETUP-140 · Authorization Rule: target master by basis

`defaulting` · trigger `ui:Authorization Rule form` · applies to Authorization Rule · confidence high

When based_on is Customerwise Discount, Itemwise Discount or Item Group wise Discount, the master name field is shown and customer_or_item is set to Customer, Item or Item Group respectively. For any other basis both values are cleared and the master name is hidden. When based_on is Not Applicable the threshold value is set to 0 and hidden.

**Evidence** [authorization_rule.js L8–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.js#L8-L32) `<module>`

---

<a id="e-setup-141"></a>

### E-SETUP-141 · Authorization Rule: field visibility on open and on transaction change

`data-model` · trigger `ui:Authorization Rule form` · applies to Authorization Rule · confidence high

On opening the form and when the transaction changes, the role, user and value fields are shown and the employee and designation fields (to_emp, to_designation) are hidden, except that the value is hidden on open for the Not Applicable basis.

**Evidence** [authorization_rule.js L33–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.js#L33-L46) `<module>`

---

<a id="e-setup-142"></a>

### E-SETUP-142 · Authorization Rule: lookup restrictions

`validation` · trigger `ui:Authorization Rule form` · applies to Authorization Rule · confidence medium

The system user and approving user pickers use the standard user search, and the employee picker (`to_emp`) uses the employee search. The restricted role picker (`system_role`) excludes the roles Administrator, Guest and All. The script gives the approving role picker (`approving_role`) the query of the restricted role picker before that query has been assigned, so as written the approving role picker receives no exclusion. The master picker lists customers that are not cancelled, items through the item search, or only non-group item groups; with any other basis it offers nothing.

**Open questions**

- Whether the approving role picker ends up filtered could depend on form framework behaviour outside this script; the order of the two assignments indicates it does not.

**Evidence** [authorization_rule.js L48–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.js#L48-L93) `<module>`

---

<a id="e-setup-143"></a>

### E-SETUP-143 · Brand: account, warehouse and cost centre lookups

`validation` · trigger `ui:Brand form` · applies to Brand · confidence high

In the per-company defaults of a brand, every account, cost centre and warehouse picker is limited to the row's company. The discount account must be a non-group Profit and Loss account, cost centres must be non-group, and the provisional account a non-group Liability or Asset account; expense and income accounts use their dedicated searches.

**Evidence** [brand.js L5–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.js#L5-L70) `<module>`

---

<a id="e-setup-144"></a>

### E-SETUP-144 · Company: parent company entry on new records

`defaulting` · trigger `ui:Company form` · applies to Company · confidence high

For a new company with a parent that is not a group, the parent is cleared. Choosing a parent forces the chart of accounts to be copied from an Existing Company equal to the parent and locks the chart fields; removing it blanks both and unlocks them. The parent picker offers only group companies.

**Evidence** [company.js L19–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L19-L42) `<module>`; [company.js L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L94-L99) `<module>`; [company.js L366–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L366-L370) `<module>`

---

<a id="e-setup-145"></a>

### E-SETUP-145 · Company: currency lock and reporting currency blanking

`validation` · trigger `ui:Company form` · applies to Company · confidence high

For a saved company the default currency is editable only while the server reports no transactions exist. On a new company the reporting currency is blanked.

**Evidence** [company.js L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L26-L33) `<module>`; [company.js L187–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L187-L189) `<module>`

---

<a id="e-setup-146"></a>

### E-SETUP-146 · Company: abbreviation proposal and lock

`defaulting` · trigger `ui:Company form` · applies to Company · confidence high

While a company is new, the abbreviation is proposed from the first letter of each space-separated word of the company name. After saving, the abbreviation and the chart creation fields are read-only. Renaming a company from the form is placed on the long background queue.

**Evidence** [company.js L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L83-L92) `<module>`; [company.js L115–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L115-L117) `<module>`; [company.js L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L36-L36) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-147"></a>

### E-SETUP-147 · Company: commencement date check

`validation` · trigger `ui:Company form` · applies to Company · confidence high

A date of commencement earlier than the date of incorporation is refused in the form. Clearing the commencement date also clears the incorporation date.

**Refused when**

- The date of commencement is earlier than the date of incorporation.

**Edge cases**

- This check exists in the form script only as far as this file shows.

**Evidence** [company.js L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L101-L108) `<module>`

---

<a id="e-setup-148"></a>

### E-SETUP-148 · Company: navigation and action buttons

`permission` · trigger `ui:Company form` · applies to Company · confidence high

A saved company shows addresses and contacts and links to Cost Centers, Chart of Accounts and tax templates when the user can read them. Users with write permission may create default tax templates; deleting transactions additionally requires the System Manager role.

**Evidence** [company.js L110–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L110-L192) `<module>`; [company.js L194–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L194-L203) `<module>`

---

<a id="e-setup-150"></a>

### E-SETUP-150 · Company: chart of accounts template choices

`defaulting` · trigger `ui:Company form` · applies to Company · confidence high

When a country is set, the chart template choices are loaded for that country including the standard ones, and the previous selection is kept if still offered.

**Evidence** [company.js L205–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L205-L207) `<module>`; [company.js L259–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L259-L278) `<module>`

---

<a id="e-setup-151"></a>

### E-SETUP-151 · Company: ledger account lookup filters

`validation` · trigger `ui:Company form` · applies to Company · confidence high

Each time the form is refreshed, the default account and cost centre pickers of a company are limited to non-group records (`is_group` 0) of that company, with extra conditions on root type, account type or report type for most accounts. These are form filters only; this script does not check values entered by other means.

**Steps**

1. Bank and cash defaults require account type Bank and Cash. Inventory requires account type Stock.
2. Receivable requires root Asset with type Receivable; payable requires root Liability with type Payable. Advance received requires root Liability with type Receivable; advance paid requires root Asset with type Payable.
3. Expense, write off, purchase expense, purchase expense contra, service expense, expenses added to stock and its contra account require root Expense. Income requires root Income.
4. Round off and exchange gain or loss accept root Expense or Income. Unrealised exchange gain or loss accepts Expense, Income, Equity or Liability.
5. Round off for opening requires root Liability with account type Round Off for Opening.
6. Accumulated depreciation requires root Asset with type Accumulated Depreciation; depreciation expense requires root Expense with type Depreciation; disposal requires report type Profit and Loss.
7. Capital work in progress and asset received but not billed require the account type of the same name.
8. Unrealised profit and loss and provisional accounts accept root Liability or Asset.
9. Deferred revenue, deferred expense and default discount accounts, and the three cost centre fields, have no condition beyond company and non-group.

**Edge cases**

- The script also registers filters for discount_allowed_account and discount_received_account (root Expense and Income).
- No filter is registered here for the purchase price variance or manufacturing variance accounts.

**Evidence** [company.js L280–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L280-L329) `<module>`; [company.js L349–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L349-L366) `<module>`; [company.js L111–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L111-L111) `<module>`

---

<a id="e-setup-152"></a>

### E-SETUP-152 · Company: stock account lookups under perpetual inventory

`validation` · trigger `ui:Company form` · applies to Company · confidence high

Only when perpetual inventory is enabled are the stock adjustment (Expense, Stock Adjustment), stock received but not billed and service received but not billed (Liability with the matching account type) pickers filtered.

**Evidence** [company.js L329–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L329-L346) `<module>`

---

<a id="e-setup-153"></a>

### E-SETUP-153 · Company: warehouse, terms and contact lookups

`validation` · trigger `ui:Company form` · applies to Company · confidence high

Default warehouses must belong to the company, and work in progress, finished goods and scrap warehouses must also be non-group. Selling terms must be enabled for selling and buying terms for buying, both not disabled. The sales contact must be linked to the company and the operating cost account must be an Expense account of it.

**Evidence** [company.js L6–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L6-L15) `<module>`; [company.js L44–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L44-L80) `<module>`

---

<a id="e-setup-154"></a>

### E-SETUP-154 · Company tree view

`report` · trigger `ui:Company tree` · applies to Company · confidence high

The company tree loads children and adds nodes through server methods, can be rooted at any group company, and offers a new company action to users who may create one.

**Evidence** [company_tree.js L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company_tree.js#L1-L33) `<module>`

---

<a id="e-setup-155"></a>

### E-SETUP-155 · Currency Exchange: defaults and rate label

`defaulting` · trigger `ui:Currency Exchange form` · applies to Currency Exchange · confidence high

A new exchange record takes the system default currency as the target currency. The rate label spells out that one unit of the source currency equals the rate in the target currency.

**Evidence** [currency_exchange.js L5–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.js#L5-L32) `<module>`

---

<a id="e-setup-156"></a>

### E-SETUP-156 · Customer Group: lookups and root protection

`validation` · trigger `ui:Customer Group form` · applies to Customer Group · confidence high

The parent must be a group other than itself. Receivable accounts must be non-group Asset accounts of type Receivable and advance accounts non-group Liability accounts of type Receivable, of the row company. The root group is read-only in the form.

**Evidence** [customer_group.js L5–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.js#L5-L48) `<module>`

---

<a id="e-setup-157"></a>

### E-SETUP-157 · Department: form restrictions

`validation` · trigger `ui:Department form` · applies to Department · confidence high

The parent must be a group department, the company cannot be changed after creation, a saved department without parent is read-only, and saving the node named All Departments is refused.

**Refused when**

- The root department cannot be edited.

**Evidence** [department.js L5–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.js#L5-L22) `<module>`

---

<a id="e-setup-158"></a>

### E-SETUP-158 · Department tree view

`report` · trigger `ui:Department tree` · applies to Department · confidence high

The department tree is filtered by company, shows All Departments as root, and adds nodes through a server method.

**Evidence** [department_tree.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department_tree.js#L1-L27) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-159"></a>

### E-SETUP-159 · Driver: transporter and address behaviour

`defaulting` · trigger `ui:Driver form` · applies to Driver · confidence high

The transporter picker lists suppliers flagged as transporters. Without a transporter the address picker offers own company addresses, otherwise other addresses; choosing a transporter fills its default supplier address.

**Evidence** [driver.js L5–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.js#L5-L43) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-160"></a>

### E-SETUP-160 · Email Digest: recipients and manual actions

`automation` · trigger `ui:Email Digest form` · applies to Email Digest · confidence high

Recipients are limited to enabled System Users. A saved digest can be previewed in a dialog or sent immediately.

**Evidence** [email_digest.js L5–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.js#L5-L35) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-161"></a>

### E-SETUP-161 · Employee: lookups

`validation` · trigger `ui:Employee form` · applies to Employee · confidence high

The login picker searches all user types, the reporting manager picker lists active employees other than the record itself, and departments are limited to the employee's company. The date of birth picker allows no future date.

**Evidence** [employee.js L6–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L6-L21) `<module>`; [employee.js L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L36-L47) `<module>`

---

<a id="e-setup-162"></a>

### E-SETUP-162 · Employee: create a login from the form

`automation` · trigger `ui:Employee form` · applies to Employee · confidence high

A saved employee without a user shows an action to create one. The email defaults to the preferred, then company, then personal email and is required; creating a user permission is on by default.

**Refused when**

- No email is given.

**Evidence** [employee.js L49–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L49-L97) `<module>`

---

<a id="e-setup-163"></a>

### E-SETUP-163 · Employee: automatic user option and preferred email

`defaulting` · trigger `ui:Employee form` · applies to Employee · confidence high

Ticking automatic user creation clears and locks the user field. The preferred email copies the field selected as preferred contact (user ID when none is chosen) whenever that choice or one of the email fields changes.

**Evidence** [employee.js L99–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L99-L127) `<module>`

---

<a id="e-setup-165"></a>

### E-SETUP-165 · Employee: list and tree views

`report` · trigger `ui:Employee list` · applies to Employee · confidence high

The list shows active employees by default with a coloured status and offers data import while no employee exists and the user may create. The reporting tree is filtered by company and does not allow adding nodes inline.

**Evidence** [employee_list.js L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee_list.js#L1-L24) `<module>`; [employee_tree.js L1–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee_tree.js#L1-L36) `<module>`

---

<a id="e-setup-169"></a>

### E-SETUP-169 · Holiday List calendar view

`report` · trigger `ui:Holiday List calendar` · applies to Holiday List · confidence high

Holidays can be shown on a calendar, filtered by holiday list, each as an entry on its holiday date titled with its description.

**Evidence** [holiday_list_calendar.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list_calendar.js#L4-L21) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-171"></a>

### E-SETUP-171 · Item Group: root protection and navigation

`permission` · trigger `ui:Item Group form` · applies to Item Group · confidence high

The root item group is read-only in the form. Buttons open the item group tree and, for a saved group, the items in it.

**Edge cases**

- The script also registers the framework page-name-change warning (`warn_page_name_change`) for the form.

**Evidence** [item_group.js L128–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L128-L150) `<module>`; [item_group.js L150–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L150-L150) `<module>`

---

<a id="e-setup-174"></a>

### E-SETUP-174 · Sales Person: dashboard totals and root protection

`report` · trigger `ui:Sales Person form` · applies to Sales Person · confidence high

A saved sales person shows total contribution amounts against orders and against invoices in the currency supplied by the server. The root sales person is read-only, and a new sales order can be started with this person in its sales team.

**Evidence** [sales_person.js L5–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.js#L5-L50) `<module>`

---

<a id="e-setup-175"></a>

### E-SETUP-175 · Sales Person: lookups and tree entry

`validation` · trigger `ui:Sales Person form` · applies to Sales Person · confidence high

The parent must be a group other than itself, employees are searched through the employee search, and target distributions are limited to the row's fiscal year. New tree nodes ask for a name, an optional employee and a group flag.

**Evidence** [sales_person.js L25–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.js#L25-L33) `<module>`; [sales_person.js L54–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.js#L54-L65) `<module>`; [sales_person_tree.js L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person_tree.js#L1-L18) `<module>`

---

<a id="e-setup-182"></a>

### E-SETUP-182 · Transaction Deletion Record list indicators

`report` · trigger `ui:deletion list` · applies to Transaction Deletion Record · confidence high

The list shows status as Queued, Running, Completed or Failed with its own colour.

**Edge cases**

- Cancelled has no colour assigned.

**Evidence** [transaction_deletion_record_list.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record_list.js#L4-L16) `<module>`

---

<a id="e-setup-183"></a>

### E-SETUP-183 · Tree views of customer, item and supplier groups and territory

`data-model` · trigger `ui:group tree` · applies to Customer Group, Item Group, Supplier Group, Territory · confidence high

These tree views do not ask for the parent field again when a node is added from the tree.

**Evidence** [customer_group_tree.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group_tree.js#L1-L3) `<module>`; [item_group_tree.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group_tree.js#L1-L3) `<module>`; [supplier_group_tree.js L1–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group_tree.js#L1-L4) `<module>`; [territory_tree.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory_tree.js#L1-L3) `<module>`

---

<a id="e-setup-185"></a>

### E-SETUP-185 · Ledger types and lock lifetime for transaction deletion

`data-model` · trigger `config:transaction deletion` · applies to GL Entry, Payment Ledger Entry, Stock Ledger Entry · confidence high

GL Entry, Payment Ledger Entry and Stock Ledger Entry are treated as the ledger entry types. The lifetime used for deletion cache entries is four hours.

**Evidence** [transaction_deletion_record.py L15–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L15-L23) `<module>`

---

<a id="e-setup-187"></a>

### E-SETUP-187 · Email digest content that is specific to each recipient

`report` · trigger `config:Email Digest` · applies to Email Digest · confidence high

Calendar events and the to-do list are the digest blocks marked as specific to the individual user.

**Evidence** [email_digest.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L28-L28) `<module>`

---

<a id="e-setup-190"></a>

### E-SETUP-190 · Default mail footer

`defaulting` · trigger `on-install` · applies to System Settings · confidence high

A default footer is defined for outgoing mail that states it was sent through the product with a link to it.

**Edge cases**

- Where the footer is applied is decided by code outside this module-level constant.

**Evidence** [install.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L17-L18) `<module>`

---

<a id="e-setup-191"></a>

### E-SETUP-191 · Whether a company already has transactions

`validation` · trigger `api:erpnext.setup.doctype.company.company.Company.check_if_transactions_exist, called-by:Company.validate_currency` · applies to Company · confidence high

A company has transactions if any non-cancelled GL Entry or Stock Ledger Entry exists for it, or if at least one submitted Sales Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order or Supplier Quotation belongs to it. The method returns true or false and writes nothing. The company form calls it for saved companies and disables the default currency field when it is true.

**Evidence** [company.py L149–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L149-L175) `Company.check_if_transactions_exist`; [company.js L26–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L26-L30) `<module>`

**Tests cited** `TestCompany.test_currency_change_checks_ledger_entries`

---

<a id="e-setup-192"></a>

### E-SETUP-192 · Manual creation of default tax templates

`automation` · trigger `api:erpnext.setup.doctype.company.company.Company.create_default_tax_template; also after a chart of accounts import` · applies to Company · confidence high

Only users with the System Manager or Accounts Manager role may call this method. It sets up the country's default tax data for the company: the country entry of the bundled tax file is looked up, nothing happens when the country has none, a simple entry is first expanded into the detailed form, the records are created from it and regional tax settings are then updated.

**Refused when**

- The caller has neither of the two roles.
- The company does not exist.

**Evidence** [company.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L303-L306) `Company.create_default_tax_template`; [taxes_setup.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L12-L30) `setup_taxes_and_charges`; [chart_of_accounts_importer.py L540–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L540-L541) `set_default_accounts`

**Tests cited** `TestCompany.test_tax_setup_requires_manager_role`

---

<a id="e-setup-193"></a>

### E-SETUP-193 · Company tree listing

`report` · trigger `api:erpnext.setup.doctype.company.company.get_children` · applies to Company · confidence high

The tree view lists companies whose `parent_company` equals the requested parent; with no parent or All Companies it lists companies without a parent. The caller's permissions apply. Each entry gives the company name and whether it is a group.

**Evidence** [company.py L1062–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1062-L1075) `get_children`; [company_tree.js L2–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company_tree.js#L2-L4) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-194"></a>

### E-SETUP-194 · Adding a company from the tree view

`integration` · trigger `api:erpnext.setup.doctype.company.company.add_node` · applies to Company · confidence high

The POST-only method builds a record from the submitted form values, forces its type to Company, turns a parent of All Companies into no parent and inserts it with normal permission checks and validation.

**Evidence** [company.py L1078–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1078-L1092) `add_node`

---

<a id="e-setup-195"></a>

### E-SETUP-195 · Default address of a company

`defaulting` · trigger `api:erpnext.setup.doctype.company.company.get_default_company_address; client: company address on sales documents and Dunning` · applies to Company, Address · confidence high

The method accepts a sort key of `is_primary_address` or `is_shipping_address` and returns nothing for any other key. The caller needs select permission on the named company. Among all enabled addresses linked to the company, an existing address given by the caller is kept if it is one of them; otherwise the first address with the highest value of the sort flag is returned, or nothing if the company has none.

**Refused when**

- The caller lacks select permission on the company.

**Edge cases**

- An address is returned even when none carries the requested flag.
- The query has no ordering, so ties are resolved by database order.

**Evidence** [company.py L1170–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1170-L1199) `get_default_company_address`; [sales_common.js L133–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L133-L150) `<module>`

**Tests cited** `TestCompany.test_primary_address`

---

<a id="e-setup-196"></a>

### E-SETUP-196 · Billing and shipping addresses for buying documents

`defaulting` · trigger `api:erpnext.setup.doctype.company.company.get_billing_shipping_address; client: company change on buying documents` · applies to Company, Address · confidence high

The method returns a primary address, chosen by the company default address logic with the current billing address as the preferred existing one, and a shipping address chosen likewise with the current shipping address. When the company changes on a buying form that has a billing address field, the form writes the billing address, and writes the shipping address only if the field exists and no item row is delivered by the supplier.

**Evidence** [company.py L1202–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1202-L1207) `get_billing_shipping_address`; [buying.js L172–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L172-L196) `<module>`

---

<a id="e-setup-197"></a>

### E-SETUP-197 · Department tree listing

`report` · trigger `api:erpnext.setup.doctype.department.department.get_children` · applies to Department · confidence high

When the requested company equals the parent value, the list holds only the root department. With a company and another parent, it holds that parent's children of that company; without a company, all children of the parent. Disabled departments are left out unless requested. The caller's permissions apply and results are ordered by name.

**Evidence** [department.py L85–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L85-L107) `get_children`; [department_tree.js L2–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department_tree.js#L2-L4) `<module>`

---

<a id="e-setup-198"></a>

### E-SETUP-198 · Adding a department from the tree view

`integration` · trigger `api:erpnext.setup.doctype.department.department.add_node` · applies to Department · confidence high

The POST-only method builds a record from the submitted values, forces its type to Department, drops a parent equal to the company name (the company pseudo-node) and inserts it with normal permissions and validation.

**Evidence** [department.py L110–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L110-L124) `add_node`

---

<a id="e-setup-199"></a>

### E-SETUP-199 · Manual sending of a digest

`integration` · trigger `api:erpnext.setup.doctype.email_digest.email_digest.EmailDigest.send` · applies to Email Digest · confidence high

A user with read access to the digest can send it through a POST call. It runs the recipient loop without the continue-on-error option, so the first failure is raised to the caller.

**Refused when**

- The caller lacks read permission on the digest.

**Evidence** [email_digest.py L106–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L106-L108) `EmailDigest.send`; [handler.py L321–329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L321-L329) `run_doc_method`

---

<a id="e-setup-200"></a>

### E-SETUP-200 · Preview of a digest

`permission` · trigger `api:erpnext.setup.doctype.email_digest.email_digest.get_digest_msg` · applies to Email Digest · confidence medium

The method loads the digest, requires permission on it for the caller and returns the rendered content for the current user. It does not apply the recipient check on company-wide cards.

**Refused when**

- The caller may not read the digest.

**Open questions**

- Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested.

**Evidence** [email_digest.py L1061–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1061-L1065) `get_digest_msg`; [email_digest.js L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.js#L13-L15) `<module>`

---

<a id="e-setup-201"></a>

### E-SETUP-201 · Disable the sales person of a relieved employee

`automation` · trigger `api:erpnext.setup.doctype.employee.employee.deactivate_sales_person; client: employee status change` · applies to Employee, Sales Person · confidence high

The caller needs write permission on the employee. When the given status is Left, the Sales Person linked to the employee is set disabled by a direct field write, without running the sales person checks. The form calls this on every status change.

**Refused when**

- The caller may not write the employee.

**Edge cases**

- Only one sales person is looked up, so if several are linked to the employee the others stay enabled.
- The status is the value sent by the caller; the form sends it on change, so the sales person is disabled even if the employee form is never saved.
- Nothing enables the sales person again when the status is changed back or the employee save is abandoned.
- A change of status made by import or an interface call without the form does not run this.

**Porting notes**

- The lookup names the field with a capital letter and relies on the database treating column names without regard to case.

**Evidence** [employee.py L477–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L477-L483) `deactivate_sales_person`; [employee.js L129–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L129-L138) `<module>`

---

<a id="e-setup-202"></a>

### E-SETUP-202 · Creating a user from an employee

`integration` · trigger `api:erpnext.setup.doctype.employee.employee.create_user; also called after insert` · applies to Employee, User · confidence high

The caller needs write permission on the employee, which must have no linked user; an email is required and validated. An enabled user is created with names split from the employee name, gender, birth date, mobile number, biography and the role Employee. The employee is updated with the user and the permission option and saved. If the option is set, Employee and Company user permissions are added. The new user name is returned.

**Steps**

1. The employee user field is first written directly with the email, then the user is inserted under the caller's normal create permission, then the employee is updated with the new user name and saved. The first name is the first word of the employee name; with three or more words the second is the middle name and the rest the last name; with two the second is the last name. The user phone is taken from the employee mobile number.

**Refused when**

- The employee already has a linked user.
- No email is given.
- The email is invalid.
- The caller may not write the employee.

**Evidence** [employee.py L486–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L486-L533) `create_user`; [employee.js L80–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L80-L88) `<module>`

---

<a id="e-setup-203"></a>

### E-SETUP-203 · Employee tree listing

`report` · trigger `api:erpnext.setup.doctype.employee.employee.get_children` · applies to Employee · confidence high

The reporting tree lists employees with status Active, optionally of one company (the value All Companies applies no company filter), under the caller's permissions and ordered by name. Direct reports of the requested parent are listed only when a parent and a company are both given and differ; in every other case, including at the root or when no company is passed, only employees without a manager are listed. Each entry is marked expandable when any employee, of any status, reports to it. The tree view offers a company filter that includes All Companies, and does not allow adding nodes from it.

**Edge cases**

- A call with a parent but no company returns top-level employees, not the parent's reports.
- A node whose only reports are not Active is shown as expandable but opens empty.

**Evidence** [employee.py L569–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L569-L590) `get_children`; [employee_tree.js L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee_tree.js#L2-L2) `<module>`; [employee_tree.js L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee_tree.js#L1-L13) `<module>`

---

<a id="e-setup-204"></a>

### E-SETUP-204 · Contact details of an employee

`integration` · trigger `api:erpnext.setup.doctype.employee.employee.get_contact_details; client: employee party contact` · applies to Employee, Payment Entry · confidence high

An employee must be named and the caller must have read permission on it. The method returns the employee contact details used on transactions.

**Refused when**

- No employee is given.
- The caller may not read the employee.

**Evidence** [employee.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L616-L632) `get_contact_details`; [party.js L370–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L370-L376) `<module>`

---

<a id="e-setup-205"></a>

### E-SETUP-205 · Reading the effective defaults

`integration` · trigger `api:erpnext.setup.doctype.global_defaults.global_defaults.GlobalDefaults.get_defaults` · applies to Global Defaults · confidence high

The method returns all default values of the current user as provided by the framework.

**Evidence** [global_defaults.py L65–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L65-L67) `GlobalDefaults.get_defaults`

---

<a id="e-setup-207"></a>

### E-SETUP-207 · Clearing a holiday list

`state` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.clear_table` · applies to Holiday List · confidence high

The method removes all holiday rows from the open record and recomputes the total, without saving.

**Evidence** [holiday_list.py L160–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L160-L163) `HolidayList.clear_table`

---

<a id="e-setup-212"></a>

### E-SETUP-212 · Employee form: related bank account and naming series display

`defaulting` · trigger `client` · applies to Employee, Bank Account · confidence high

The Employee form lets a user create a Bank Account for the employee being viewed, passing the record type and record name of the employee to the shared bank account maker. On each refresh of the form the shared naming series visibility routine is run.

**Open questions**

- What the two shared routines do is defined outside this package.

**Evidence** [employee.js L24–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L24-L26) `<module>`; [employee.js L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L31-L33) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-213"></a>

### E-SETUP-213 · Default success actions for transaction documents

`defaulting` · trigger `called-by:create_default_success_action (after_install and a data patch)` · applies to Success Action, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice · confidence high

At installation the system creates one Success Action for each of Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note and Sales Invoice. Each has the document type as `ref_doctype`, the next actions new, print and email, and a message saying that the document type was submitted successfully. The first-success message (`first_success_message`) is the same text. A document type that already has a Success Action is skipped and its record is left unchanged; new records are inserted without permission checks.

**Evidence** [default_success_action.py L3–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/default_success_action.py#L3-L10) `<module>`; [default_success_action.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/default_success_action.py#L13-L15) `get_message`; [default_success_action.py L18–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/default_success_action.py#L18-L20) `get_first_success_message`; [default_success_action.py L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/default_success_action.py#L23-L34) `get_default_success_action`; [install.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L188-L192) `create_default_success_action`

---

<a id="e-setup-214"></a>

### E-SETUP-214 · Approval check runs only when authorisation rules exist

`permission` · trigger `called-by:on_submit of Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice and Purchase Receipt, and the update-items action on submitted orders and quotations` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

When one of these documents is submitted, or its items are updated after submission, the approval check receives the document type, the company and the company-currency grand total (`base_grand_total`). If the table of Authorization Rule records is completely empty the check ends at once. Otherwise it evaluates user-specific, role-specific and general rules as described in the following rules. On submit, Purchase Order, Purchase Invoice and Purchase Receipt do not pass the document itself, so no discount figure or customer is available for them. The update-items action passes the parent document for whatever record type it is updating, a Purchase Order included.

**Evidence** [authorization_control.py L163–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L163-L165) `AuthorizationControl.validate_approving_authority`; [sales_order.py L605–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L605-L607) `SalesOrder.on_submit`; [quotation.py L342–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L342-L344) `Quotation.on_submit`; [delivery_note.py L506–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L506-L508) `DeliveryNote.on_submit`; [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [purchase_order.py L589–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L589-L591) `PurchaseOrder.on_submit`; [purchase_invoice.py L994–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L994-L996) `PurchaseInvoice.on_submit`; [purchase_receipt.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L401-L403) `PurchaseReceipt.on_submit`; [accounts_controller.py L5390–5392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5390-L5392) `update_child_qty_rate`

**Tests cited** `TestAuthorizationControl.test_update_items_checks_discounts_on_updated_parent`, `TestAuthorizationControl.test_auto_repeat_invoice_still_checks_approval`

---

<a id="e-setup-215"></a>

### E-SETUP-215 · Average discount used by approval rules

`calculation` · trigger `called-by:validate_approving_authority` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice · confidence high

When the document itself is passed to the approval check, the system computes an average discount percentage in company currency. For each item row that has a non-zero company list price (`base_price_list_rate`) or company rate (`base_rate`), it adds the list price, or the rate when the list price is zero, times quantity to the list total, and the rate times quantity to the net total. A non-zero company-currency document discount (`base_discount_amount`) is then subtracted from the net total. If the list total is non-zero the discount is 100 minus the net total times 100 divided by the list total; otherwise, and when no document is passed, it is zero. No rounding is applied.

**Edge cases**

- A free row with a zero rate but a list price still raises the list total and therefore the average discount.
- Rows with negative quantity, as on returns, enter both totals with their sign.

**Formula**

average discount = 100 - (sum(base_rate x qty) - base_discount_amount) x 100 / sum((base_price_list_rate or base_rate) x qty)

**Evidence** [authorization_control.py L167–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L167-L178) `AuthorizationControl.validate_approving_authority`

**Tests cited** `TestAuthorizationControl.test_foreign_currency_additional_discount_uses_base_amount`, `TestAuthorizationControl.test_zero_rate_items_count_toward_average_discount`

---

<a id="e-setup-216"></a>

### E-SETUP-216 · Approval rule levels: user first, then role, then general

`permission` · trigger `called-by:validate_approving_authority` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The bases considered are Grand Total, Average Discount, Customerwise Discount, Itemwise Discount and Item Group wise Discount; Not Applicable is ignored. First the system collects the distinct bases of rules for this transaction type whose `system_user` is the session user, for the company or with no company, excluding cancelled records, and evaluates each. It then does the same for rules whose `system_role` is one of the user's roles, considering only the bases still left, and evaluates each returned row. Finally every remaining basis is evaluated against general rules. A Grand Total, Average Discount or Customerwise Discount basis found at a more specific level is removed from the later levels; the two item-based bases are never removed and are checked at every level. The removal happens because a rule of that basis exists at the level, whether or not any threshold was reached there: a user-specific Grand Total rule with a high threshold therefore stops lower role or general Grand Total rules from applying to that user.

**Steps**

1. Evaluate bases that have user-specific rules.
2. Remove the non-item bases found.
3. Evaluate bases that have role-specific rules among those left.
4. Remove the non-item bases found.
5. Evaluate every remaining basis against general rules.

**Edge cases**

- The role query does not select distinct bases, so a basis with several role rules is evaluated once per rule with the same outcome.

**Evidence** [authorization_control.py L180–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L180-L200) `AuthorizationControl.validate_approving_authority`; [authorization_control.py L202–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L202-L242) `AuthorizationControl.validate_approving_authority`

---

<a id="e-setup-217"></a>

### E-SETUP-217 · Which value and which rules each approval basis uses

`permission` · trigger `called-by:validate_approving_authority` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

For each basis and level the system restricts rules to that level: the session user (`system_user`), any of the user's roles (`system_role`), or rules where both are empty. The tested value is the grand total for Grand Total and the average discount for the other header bases. For Customerwise Discount with a document, the customer is `party_name` when a Quotation is addressed to a Customer and the `customer` field on other documents; without a customer the basis is skipped, and with one only rules whose `master_name` is that customer id apply. Without a document the customer restriction is not added and the discount value is the zero default.

**Edge cases**

- A Quotation to a lead or prospect skips customer-wise rules.

**Evidence** [authorization_control.py L122–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L122-L145) `AuthorizationControl.bifurcate_based_on_type`; [authorization_control.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L160-L161) `AuthorizationControl.bifurcate_based_on_type`; [authorization_control.py L167–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L167-L167) `AuthorizationControl.validate_approving_authority`

**Tests cited** `TestAuthorizationControl.test_customerwise_rule_preserves_user_and_role_scope`, `TestAuthorizationControl.test_customerwise_uses_customer_id_not_display_name`, `TestAuthorizationControl.test_customerwise_skips_documents_without_customer`

---

<a id="e-setup-218"></a>

### E-SETUP-218 · Item-wise and item-group-wise discount measurement

`calculation` · trigger `called-by:validate_approving_authority` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice · confidence high

For the Itemwise Discount and Item Group wise Discount bases, every item row of the passed document is checked separately. The row discount starts as `discount_percentage`. When the row has a non-zero `price_list_rate`, the discount is the larger of that field and 100 times (1 minus rate divided by list price), rounded to the precision of the discount field. The rule subject is the `item_code` or the `item_group` of the row. When no document is passed, these bases are not checked at all.

**Edge cases**

- Margins added to the rate can make the computed discount negative, in which case the stored discount percentage wins.
- The item group compared is the one on the row; parent item groups are not looked up.

**Formula**

row discount = max(discount_percentage, round(100 x (1 - rate / price_list_rate), precision of discount_percentage))

**Evidence** [authorization_control.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L146-L159) `AuthorizationControl.bifurcate_based_on_type`

**Tests cited** `TestAuthorizationControl.test_direct_rate_discount_is_checked_for_item_and_group`, `TestAuthorizationControl.test_item_discount_approval_with_margin_and_exact_threshold`

---

<a id="e-setup-219"></a>

### E-SETUP-219 · Selecting the thresholds that the value has reached

`permission` · trigger `called-by:bifurcate_based_on_type` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Given a tested value, the system looks for non-cancelled rules of the transaction type and basis whose threshold (`value`) is less than or equal to it. For item-based bases it first looks for rules naming the item or item group, for the company and then, if none, with no company; if found, approval is decided from them and generic rules are not consulted. Otherwise it looks for company rules and then company-less rules, which for item-based bases must have an empty `master_name`. The same level restriction is applied to every query. If nothing qualifies, no approval is required.

**Edge cases**

- A threshold of zero applies to a value of zero; a negative tested value, as on a return total, reaches no non-negative threshold.
- Company rules hide company-less rules only when at least one company rule qualifies for the value.

**Evidence** [authorization_control.py L64–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L64-L94) `AuthorizationControl.validate_auth_rule`; [authorization_control.py L95–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L95-L120) `AuthorizationControl.validate_auth_rule`

---

<a id="e-setup-220"></a>

### E-SETUP-220 · Only a listed approver may pass a reached threshold

`permission` · trigger `called-by:validate_auth_rule` · applies to Sales Order, Quotation, Delivery Note, Sales Invoice, Purchase Order, Purchase Invoice, Purchase Receipt · confidence medium

When at least one threshold was reached, the system takes the largest reached value and reads `approving_user` and `approving_role` from non-cancelled rules of the same type, basis and level whose threshold equals that largest value or is greater than the tested value, for the company and, only if none, with no company. The operation passes if the session user is one of the listed users or holds one of the listed roles. Otherwise it is refused and the user is told who can approve.

**Refused when**

- The session user is neither a listed approving user nor holds a listed approving role: the user is told the limit of this basis is exceeded and which roles or users may approve.

**Edge cases**

- Because rules with a threshold above the tested value are also read, approvers of higher tiers are accepted too.
- If the reached thresholds came from company-less rules but company rules with higher thresholds exist, the approvers are taken from those company rules.
- The approver query carries the same subject restriction as the threshold query (the item or item group, an empty subject, or the customer).

**Open questions**

- Whether accepting approvers of rules with thresholds above the document value from a different company scope is intended cannot be told from the code.

**Evidence** [authorization_control.py L23–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L23-L50) `AuthorizationControl.get_appr_user_role`; [authorization_control.py L52–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L52-L62) `AuthorizationControl.get_appr_user_role`

---

<a id="e-setup-221"></a>

### E-SETUP-221 · Employee-based authorisation rule lookup

`permission` · trigger `called-by:no caller found in the sources (controller method of Authorization Control)` · applies to Authorization Rule, Employee · confidence high

The lookup takes a transaction type, an employee, a claimed amount and a company. It considers non-cancelled rules whose `to_emp` is the employee or whose `to_designation` is the employee's designation and whose threshold, empty counting as zero, is strictly below the amount, first for the company and then with no company. The largest such threshold, or zero when none exists, selects the rules with exactly that value, again company first and then company-less. It returns each rule's name, `to_emp`, `to_designation`, `approving_role` and `approving_user`.

**Edge cases**

- An amount above zero that equals a rule threshold does not reach that threshold, unlike the inclusive comparison of the document approval check.
- When no threshold is strictly below the claimed amount, the fallback value zero is used, so rules whose threshold is zero or empty are returned. With a claimed amount of zero this returns rules whose threshold equals the amount.

**Open questions**

- No caller was found in the sources; whether another application uses this method is unknown.

**Evidence** [authorization_control.py L244–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L244-L267) `AuthorizationControl.get_value_based_rule`; [authorization_control.py L268–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L268-L290) `AuthorizationControl.get_value_based_rule`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-setup-222"></a>

### E-SETUP-222 · Authorisation rule needs a valid approver

`validation` · trigger `validate` · applies to Authorization Rule · confidence high

Saving an Authorization Rule requires an approving role or an approving user. The approving user may not equal the user the rule applies to (`system_user`), and the approving role may not equal the role it applies to (`system_role`). These checks and the discount checks form one chain, so only the first failing condition is reported.

**Refused when**

- Neither an approving role nor an approving user is given.
- The approving user is the same as the user the rule applies to.
- The approving role is the same as the role the rule applies to.

**Evidence** [authorization_rule.py L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L77-L83) `AuthorizationRule.validate_rule`

---

<a id="e-setup-223"></a>

### E-SETUP-223 · Restrictions on discount-based authorisation rules

`validation` · trigger `validate` · applies to Authorization Rule · confidence high

Rules based on Average Discount, Customerwise Discount, Itemwise Discount or Item Group wise Discount are refused for Purchase Order, Purchase Receipt, Purchase Invoice and Stock Entry. For allowed transaction types the threshold of such a rule must lie from 0 to 100 inclusive. A Customerwise Discount rule must name a customer in `master_name`.

**Refused when**

- A discount basis is chosen for Purchase Order, Purchase Receipt, Purchase Invoice or Stock Entry.
- The discount threshold is below 0 or above 100.
- A customer-wise discount rule has no customer.

**Evidence** [authorization_rule.py L84–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L84-L108) `AuthorizationRule.validate_rule`

**Tests cited** `TestAuthorizationRule.test_discount_limits_are_within_percent_range`

---

<a id="e-setup-224"></a>

### E-SETUP-224 · Subject of an authorisation rule follows its basis

`defaulting` · trigger `before link validation on every insert and save` · applies to Authorization Rule · confidence high

Before links are checked, the type of the rule subject (`customer_or_item`) is set from the basis: Customer for Customerwise Discount, Item for Itemwise Discount and Item Group for Item Group wise Discount. For any other basis the type is empty and the subject (`master_name`) is cleared.

**Evidence** [authorization_rule.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L110-L119) `AuthorizationRule._validate_links`

**Tests cited** `TestAuthorizationRule.test_master_type_is_derived_from_basis`

---

<a id="e-setup-225"></a>

### E-SETUP-225 · Duplicate authorisation rules are refused

`validation` · trigger `validate` · applies to Authorization Rule · confidence high

After the approver checks, the save is refused if another Authorization Rule of any status has the same transaction type, basis, applicable user and role, approving user and role, employee, designation, subject, company and threshold. Empty text fields compare equal to each other and an empty threshold compares as zero.

**Refused when**

- Another rule with identical scope, approvers and threshold exists; the user is told which one.

**Porting notes**

- Uniqueness is checked by a read before the write, without a database constraint in this code.

**Evidence** [authorization_rule.py L51–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L51-L75) `AuthorizationRule.check_duplicate_entry`; [authorization_rule.py L121–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L121-L123) `AuthorizationRule.validate`

**Tests cited** `TestAuthorizationRule.test_duplicate_rule_is_blocked`, `TestAuthorizationRule.test_rules_with_distinct_scope_or_limit_are_allowed`

---

<a id="e-setup-226"></a>

### E-SETUP-226 · Empty authorisation threshold is stored as zero

`defaulting` · trigger `validate` · applies to Authorization Rule · confidence high

At the end of validation an empty threshold (`value`) of an Authorization Rule is set to 0.0.

**Evidence** [authorization_rule.py L121–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L121-L125) `AuthorizationRule.validate`

---

<a id="e-setup-227"></a>

### E-SETUP-227 · Brand defaults: one row per company with matching links

`validation` · trigger `validate` · applies to Brand · confidence high

A Brand may hold at most one default row (`brand_defaults`) per company. In each row, a selected warehouse, cost center or account that belongs to a company must belong to the company of that row. Each row is also refused if its default inventory account is not a non-group account of type Stock, or if any of its purchase expense, purchase expense contra, expenses added to stock or its contra account is not in the currency of the row company.

**Refused when**

- Two default rows name the same company.
- A warehouse, cost center or account in a row belongs to a different company.
- The default inventory account of a row is a group account or not of type Stock.
- An expense or expense contra account of a row is not in the company currency.

**Evidence** [brand.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L28-L31) `Brand.validate`; [item.py L1929–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1929-L1934) `validate_item_defaults`; [item.py L1937–1958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1937-L1958) `validate_item_default_company_links`; [item.py L1963–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1963-L1985) `validate_expense_pair_account_currency`; [item.py L1988–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1988-L2003) `validate_default_inventory_account`

---

<a id="e-setup-228"></a>

### E-SETUP-228 · Brand default row used for an item

`defaulting` · trigger `called-by:item detail, stock, buying, asset and manufacturing default resolution` · applies to Item, Brand · confidence high

To find brand defaults for an item and company, the system reads the cached Item. If it has a `brand`, the first `brand_defaults` row of that Brand whose company matches is returned as a copy without its row identifier and private properties. With no brand or no matching row, an empty mapping is returned.

**Evidence** [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`

---

<a id="e-setup-229"></a>

### E-SETUP-229 · Address and contact lists shown on the company form

`integration` · trigger `onload` · applies to Company · confidence high

When a Company is opened, the addresses and contacts linked to it are loaded and attached to the form data for display. Nothing is stored.

**Evidence** [company.py L146–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L146-L147) `Company.onload`; [address_and_contact.py L10–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L10-L16) `load_address_and_contact`

---

<a id="e-setup-230"></a>

### E-SETUP-230 · Order of company validation and new-record flag

`state` · trigger `validate` · applies to Company · confidence high

On save, a changed or new default selling terms (`default_selling_terms`) or buying terms (`default_buying_terms`) template is checked: it must not be disabled and must be applicable to selling or buying respectively. A new company is marked so that default accounts are filled after saving (`update_default_account`). The checks then run in this order: abbreviation, currency, default accounts, chart of accounts input, perpetual inventory, provisional account, country change, parent change, chart of accounts from parent, parent company, reporting currency, inventory account setting, warehouses, valuation method and pending reposts.

**Steps**

1. validate_abbr
2. validate_currency
3. validate_default_accounts
4. validate_coa_input
5. validate_perpetual_inventory
6. validate_provisional_account_for_non_stock_items
7. check_country_change
8. check_parent_changed
9. set_chart_of_accounts
10. validate_parent_company
11. set_reporting_currency
12. validate_inventory_account_settings
13. validate_warehouses
14. cant_change_valuation_method
15. validate_pending_reposts

**Refused when**

- A newly selected terms template is disabled.
- A newly selected terms template is not applicable to selling or buying.

**Porting notes**

- With the hrms application installed, a further handler from that application also runs on Company validate.

**Evidence** [company.py L177–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L177-L200) `Company.validate`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`; [hooks.py L182–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L190) `<module>`

---

<a id="e-setup-231"></a>

### E-SETUP-231 · Valuation method cannot change once used

`validation` · trigger `validate` · applies to Company · confidence high

For a saved company whose previous `valuation_method` was set and now differs, the change is refused if any Stock Ledger Entry of the company, cancelled ones included, belongs to an item that has no valuation method of its own.

**Refused when**

- The company valuation method is changed while stock entries exist for items that rely on it.

**Evidence** [company.py L202–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L202-L225) `Company.cant_change_valuation_method`

---

<a id="e-setup-232"></a>

### E-SETUP-232 · Item-wise inventory account switch is locked by stock history

`validation` · trigger `validate` · applies to Company · confidence high

For a saved company, changing `enable_item_wise_inventory_account` in either direction is refused when a non-cancelled Stock Ledger Entry exists for the company and perpetual inventory was enabled before this save. New companies are not checked.

**Refused when**

- The item-wise inventory account setting is changed while stock ledger entries exist under perpetual inventory.

**Evidence** [company.py L227–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L227-L242) `Company.validate_inventory_account_settings`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-233"></a>

### E-SETUP-233 · Default warehouses must be usable warehouses of the company

`validation` · trigger `validate` · applies to Company · confidence high

The seven default warehouse fields `default_warehouse`, `sample_retention_warehouse`, `default_in_transit_warehouse`, `default_warehouse_for_sales_return`, `default_wip_warehouse`, `default_fg_warehouse` and `default_scrap_warehouse` are checked when filled and the warehouse record exists. A group warehouse or one of another company is refused on every save. Only when the field is new or changed, a disabled warehouse is refused, and the in-transit default must have warehouse type Transit.

**Refused when**

- A default warehouse is a group warehouse.
- A default warehouse belongs to another company.
- A newly set default warehouse is disabled.
- The newly set in-transit warehouse is not of type Transit.

**Evidence** [company.py L244–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L244-L289) `Company.validate_warehouses`; [company.py L386–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L386-L388) `Company.is_value_new_or_changed`

**Tests cited** `TestCompany.test_invalid_default_warehouses`, `TestCompany.test_existing_invalid_defaults_do_not_block_unrelated_saves`

---

<a id="e-setup-234"></a>

### E-SETUP-234 · Company abbreviation is derived, mandatory and unique

`naming` · trigger `validate` · applies to Company · confidence high

An empty abbreviation (`abbr`) is built from the first character of each word of the company name, upper-cased. Surrounding spaces are removed. The abbreviation must not be empty and no other company may use it, as compared by the database.

**Refused when**

- The abbreviation is empty after trimming.
- Another company already uses the abbreviation.

**Open questions**

- Whether the uniqueness comparison ignores letter case depends on the database collation.

**Evidence** [company.py L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L291-L301) `Company.validate_abbr`

---

<a id="e-setup-235"></a>

### E-SETUP-235 · Allowed account kinds for company default accounts

`validation` · trigger `validate` · applies to Company, Account · confidence high

Each filled default account field is checked only when the company is new or the field changed. The account must not be disabled or a group and must belong to the company. Required kinds: bank and cash defaults need account type Bank and Cash; receivable needs Asset with type Receivable; payable needs Liability with type Payable; expense, write-off, depreciation expense (type Depreciation), stock adjustment (type Stock Adjustment), purchase, service, operating cost and stock-capitalised expense fields need root type Expense; income needs Income; round off and exchange gain or loss need Expense or Income; unrealised exchange gain or loss allows Expense, Income, Equity or Liability; opening round off needs Liability of type Round Off for Opening.

**Refused when**

- The account is disabled.
- The account is a group account.
- The account belongs to another company.
- The account does not have the required root type, account type or report type.

**Evidence** [company.py L308–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L308-L360) `Company.validate_default_accounts`; [company.py L390–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L390-L409) `Company.validate_default_account`

**Tests cited** `TestCompany.test_invalid_default_accounts_and_cost_centers`

---

<a id="e-setup-236"></a>

### E-SETUP-236 · Kinds for asset, stock, advance and clearing default accounts

`validation` · trigger `validate` · applies to Company, Account · confidence high

Further required kinds are: accumulated depreciation needs Asset of type Accumulated Depreciation; disposal account needs a Profit and Loss report type; inventory needs type Stock; stock received but not billed needs Liability of that type; capital work in progress and asset received but not billed need their own account types; unrealised profit or loss and provisional accounts need Liability or Asset; advance received needs Liability of type Receivable and advance paid needs Asset of type Payable. The price variance, manufacturing variance, discount and deferred revenue and expense defaults have no kind restriction, only the general checks.

**Evidence** [company.py L323–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L323-L352) `Company.validate_default_accounts`

---

<a id="e-setup-237"></a>

### E-SETUP-237 · Default accounts must be in the company currency

`validation` · trigger `validate` · applies to Company, Account · confidence high

A default account is also checked for currency when the field is new or changed, or when the company currency is being changed. The account currency, falling back to the currency of the account's company when empty, must be either the new default currency or the previous one.

**Refused when**

- The account currency is neither the new nor the previous default currency of the company.

**Evidence** [company.py L362–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L362-L371) `Company.validate_default_accounts`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-setup-238"></a>

### E-SETUP-238 · Default cost centers must be leaf cost centers of the company

`validation` · trigger `validate` · applies to Company, Cost Center · confidence high

When the field is new or changed, `cost_center`, `round_off_cost_center` and `depreciation_cost_center` must each be a non-group Cost Center of this company.

**Refused when**

- The chosen cost center is a group or belongs to another company.

**Evidence** [company.py L373–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L373-L384) `Company.validate_default_accounts`

**Tests cited** `TestCompany.test_invalid_default_accounts_and_cost_centers`

---

<a id="e-setup-239"></a>

### E-SETUP-239 · Company currency is locked by transactions

`validation` · trigger `validate` · applies to Company · confidence high

For a saved company, the currency counts as changed when both the previously stored and the new default currency are set and differ. Such a change is refused if the company has transactions as determined by its transaction check. New companies are not checked. The transaction check is true when any non-cancelled GL Entry or Stock Ledger Entry exists for the company, or otherwise any submitted Sales Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order or Supplier Quotation of the company; other document types are not examined.

**Refused when**

- The default currency is changed while transactions exist; they must be cancelled first.

**Evidence** [company.py L411–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L411-L427) `Company.validate_currency`; [company.py L150–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L150-L175) `Company.check_if_transactions_exist`

**Tests cited** `TestCompany.test_currency_change_checks_ledger_entries`

---

<a id="e-setup-240"></a>

### E-SETUP-240 · Currency change carries over to accounts

`state` · trigger `on_update` · applies to Company, Account · confidence high

After a company is saved, the tree position is updated first. If the currency changed, every Account of the company whose currency equals the previous default currency is switched to the new one without touching its modification time, and the cached account currencies are cleared. Accounts in other currencies are left unchanged.

**Evidence** [company.py L429–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L429-L439) `Company.on_update`

**Tests cited** `TestCompany.test_currency_change_without_transactions_updates_chart`

---

<a id="e-setup-241"></a>

### E-SETUP-241 · New company gets chart of accounts and warehouses

`automation` · trigger `on_update` · applies to Company, Account, Warehouse · confidence high

If the company has no Account with document status below 2 and the flag that suppresses chart creation (`ignore_chart_of_accounts`) is not set, the system marks a country change, synchronises financial report templates for the chosen chart or existing company, creates the accounts and then the default warehouses. If the company has no non-group Cost Center, default cost centers are created.

**Edge cases**

- The template synchronisation does nothing when the chart is copied from an existing company.

**Evidence** [company.py L441–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L449) `Company.on_update`; [financial_report_template.py L140–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L140-L149) `sync_financial_report_templates`

---

<a id="e-setup-242"></a>

### E-SETUP-242 · Company follow-up steps after every save

`automation` · trigger `on_update` · applies to Company, Department, Currency · confidence high

When the country-change flag is set, the country's fixtures are installed and tax templates created. Default departments are created if the company has none. Unless chart handling is suppressed, default accounts are set and, when a default cash account exists, it is linked to the cash mode of payment. The default currency is enabled. A cached perpetual inventory flag for the company is refreshed, the company tree is rebuilt if the parent changed, and all caches are cleared. The automatic tax setup calls the setup helper directly, so the role restriction on the manual tax template method ([E-SETUP-192](/kb/rules/e-setup-2/#e-setup-192)) does not apply here.

**Porting notes**

- With the hrms and india-compliance applications installed, their own handlers also run when a Company is updated.

**Evidence** [company.py L451–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L451-L477) `Company.on_update`; [company.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L303-L306) `Company.create_default_tax_template`; [hooks.py L182–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L190) `<module>`; [hooks.py L177–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L177-L184) `<module>`

---

<a id="e-setup-243"></a>

### E-SETUP-243 · Default warehouses of a company

`automation` · trigger `called-by:Company.on_update` · applies to Company, Warehouse · confidence high

The system creates a group warehouse All Warehouses and the warehouses Stores, Work In Progress, Finished Goods and Goods In Transit (type Transit), with translated names, under that group. A warehouse with the same name and company is not created again. Inserts skip permission, mandatory and inventory account checks. Afterwards, an empty `default_warehouse` is set to the Stores warehouse.

**Edge cases**

- If the group warehouse already exists it is skipped, and the warehouses created afterwards get no parent from this routine.

**Evidence** [company.py L479–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L479-L518) `Company.create_default_warehouses`

---

<a id="e-setup-244"></a>

### E-SETUP-244 · Default chart of accounts and party accounts

`automation` · trigger `called-by:Company.on_update` · applies to Company, Account · confidence high

Creating default accounts turns off the check that accounts must first exist in the root company, builds the chart from the chosen template or the existing company, and then stores the first non-group Receivable account and the first non-group Payable account of the company as `default_receivable_account` and `default_payable_account`.

**Edge cases**

- Both party account fields are written even when they already hold a value, and are stored empty when no matching account is found.

**Evidence** [company.py L520–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L520-L536) `Company.create_default_accounts`

---

<a id="e-setup-245"></a>

### E-SETUP-245 · Default departments of a company

`automation` · trigger `called-by:Company.on_update` · applies to Company, Department · confidence high

The root department is the existing root of the department tree, or All Departments, which is created if missing. Under it, for this company, the departments Accounts, Marketing, Sales, Purchase, Operations, Production, Dispatch, Customer Service, Human Resources, Management, Quality Management, Research &amp; Development and Legal are created, with translated names. Tree positions are not maintained during the bulk insert and the whole department tree is rebuilt afterwards.

**Edge cases**

- Each department is inserted without permission checks and with duplicates ignored; a failing insert is rolled back to a savepoint and logged, and the company save continues.
- Departments of a company are named with the company abbreviation as a suffix, while the root department has no company.

**Evidence** [company.py L538–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L538-L635) `Company.create_default_departments`; [setup_wizard.py L699–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/page/setup_wizard/setup_wizard.py#L699-L739) `make_records`; [department.py L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L35-L39) `Department.autoname`

**Tests cited** `TestCompany.test_default_departments_ignore_session_translations`

---

<a id="e-setup-246"></a>

### E-SETUP-246 · Chart of accounts source is normalised

`defaulting` · trigger `validate` · applies to Company · confidence high

If the chart is to be based on an existing company (`create_chart_of_accounts_based_on`), the template name is cleared and an existing company is required. Otherwise the existing company is cleared, the basis is set to Standard Template and an empty `chart_of_accounts` becomes Standard.

**Refused when**

- An existing-company basis is chosen without naming the company.

**Evidence** [company.py L637–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L637-L647) `Company.validate_coa_input`

---

<a id="e-setup-247"></a>

### E-SETUP-247 · Perpetual inventory warnings and lock

`validation` · trigger `validate` · applies to Company · confidence high

A saved company with perpetual inventory enabled but no `default_inventory_account` only shows a warning. Disabling perpetual inventory is refused when a non-cancelled Stock Ledger Entry exists for the company. New records get neither check.

**Refused when**

- Perpetual inventory is disabled while stock ledger entries exist; the stock transactions must be cancelled first.

**Evidence** [company.py L649–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L649-L666) `Company.validate_perpetual_inventory`

**Tests cited** `TestCompany.test_cannot_disable_perpetual_inventory_with_stock`

---

<a id="e-setup-248"></a>

### E-SETUP-248 · Provisional accounting needs a provisional account

`validation` · trigger `validate` · applies to Company, Purchase Receipt · confidence high

For a saved company, enabling `enable_provisional_accounting_for_non_stock_items` requires `default_provisional_account`. The visibility of the provisional expense account on Purchase Receipt is then updated from the current flag.

**Refused when**

- Provisional accounting for non-stock items is enabled without a default provisional account.

**Edge cases**

- A company created with the setting already on is not checked on insert.

**Evidence** [company.py L668–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L668-L680) `Company.validate_provisional_account_for_non_stock_items`

---

<a id="e-setup-249"></a>

### E-SETUP-249 · Visibility of the provisional expense account field

`state` · trigger `called-by:Company validate and Company on_trash` · applies to Purchase Receipt, Company · confidence high

The field `provisional_expense_account` of Purchase Receipt is hidden only when this company does not enable provisional accounting and no other company has it enabled. The change is stored as a system-wide field property override.

**Evidence** [company.py L682–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L682-L697) `Company.set_provisional_expense_visibility`

**Tests cited** `TestCompany.test_provisional_field_stays_visible_if_another_company_uses_it`

---

<a id="e-setup-250"></a>

### E-SETUP-250 · Country and parent change detection

`state` · trigger `validate` · applies to Company · confidence high

Two request flags are reset and then set for saved companies only: `country_change` when the country differs from the stored one, and `parent_company_changed` when the parent company differs from the stored one. They control installation of country fixtures and rebuilding of the company tree after saving.

**Evidence** [company.py L699–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L699-L703) `Company.check_country_change`; [company.py L946–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L946-L952) `Company.check_parent_changed`

**Tests cited** `TestCompany.test_change_parent_company`

---

<a id="e-setup-251"></a>

### E-SETUP-251 · Subsidiaries take the chart and reporting currency of the parent

`defaulting` · trigger `validate` · applies to Company · confidence high

A company with a `parent_company` gets its chart basis set to Existing Company with the parent as the existing company. The reporting currency is the company's default currency, or, when a parent exists, the parent's reporting currency.

**Edge cases**

- This runs after the chart input was normalised, so a template name filled in by that step stays on the record.
- A parent without a reporting currency leaves the field of the subsidiary empty, and later changes on the parent reach a subsidiary only when the subsidiary is saved again.

**Evidence** [company.py L705–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L705-L709) `Company.set_chart_of_accounts`; [company.py L718–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L718-L724) `Company.set_reporting_currency`

**Tests cited** `TestCompany.test_coa_based_on_existing_company`

---

<a id="e-setup-252"></a>

### E-SETUP-252 · Parent company must be a group

`validation` · trigger `validate` · applies to Company · confidence high

A company that names a parent company (`parent_company`) can be saved only when that parent has the group flag (`is_group`) set. A company without a parent is not checked.

**Refused when**

- The chosen parent company is not a group company.

**Evidence** [company.py L711–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L711-L716) `Company.validate_parent_company`

---

<a id="e-setup-253"></a>

### E-SETUP-253 · Freezing accounts waits for pending stock reposting

`validation` · trigger `validate` · applies to Company · confidence high

When the accounts frozen date (`accounts_frozen_till_date`) of a saved company is changed to a filled value, the save is refused if a submitted Repost Item Valuation of the company with posting date on or before that date is still Queued or In Progress.

**Refused when**

- Back-dated reposting is still pending up to the new frozen date.

**Evidence** [company.py L726–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L726-L729) `Company.validate_pending_reposts`; [utils.py L786–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L806) `check_pending_reposting`

---

<a id="e-setup-254"></a>

### E-SETUP-254 · Default accounts filled for a new company

`defaulting` · trigger `called-by:Company.on_update; also run by the chart of accounts importer (E-SETUP-273)` · applies to Company, Account · confidence high

For a newly created company, each empty default is filled with the first non-group account of the company having the matching account type: cash, bank, round off, accumulated depreciation, depreciation, capital work in progress, asset received but not billed, and expense (type Cost of Goods Sold). With perpetual inventory, also stock received but not billed, inventory (type Stock) and stock adjustment. Filled fields and missing matches are left unchanged. The chart of accounts importer runs the same step on an existing company by setting the new-record flag (`update_default_account`) itself.

**Evidence** [company.py L731–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L731-L757) `Company.set_default_accounts`; [company.py L802–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L802-L811) `Company._set_default_account`; [chart_of_accounts_importer.py L535–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L535-L539) `set_default_accounts`

---

<a id="e-setup-255"></a>

### E-SETUP-255 · Named default accounts for a new company

`defaulting` · trigger `called-by:Company.on_update; also run by the chart of accounts importer (E-SETUP-273)` · applies to Company, Account · confidence high

For a new company, an empty default income account is taken from a non-group account named Sales or Sales Account, or of account type Income Account. Empty write-off, exchange gain or loss and asset disposal accounts are taken from non-group accounts named Write Off, Exchange Gain/Loss and Gain/Loss on Asset Disposal (translated names). Where nothing matches, the field is stored empty. The payable account step only writes the empty value back and has no effect. The chart of accounts importer runs the same step on an existing company by setting the new-record flag (`update_default_account`) itself.

**Open questions**

- With several matching income accounts the one chosen depends on the default list ordering.

**Evidence** [company.py L759–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L759-L800) `Company.set_default_accounts`; [chart_of_accounts_importer.py L535–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L535-L539) `set_default_accounts`

---

<a id="e-setup-256"></a>

### E-SETUP-256 · Cash account linked to the cash mode of payment

`automation` · trigger `called-by:Company.on_update; also run by the chart of accounts importer (E-SETUP-273)` · applies to Company, Mode of Payment · confidence high

If a Mode of Payment of type Cash exists, the company has a default cash account and that mode has no account row for the company, a row with the company and account is added. The mode of payment is locked for update and saved without permission checks. The chart of accounts importer also calls this step after filling default accounts.

**Evidence** [company.py L813–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L813-L824) `Company.set_mode_of_payment_account`; [chart_of_accounts_importer.py L535–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L535-L539) `set_default_accounts`

---

<a id="e-setup-257"></a>

### E-SETUP-257 · Default cost centers of a new company

`automation` · trigger `called-by:Company.on_update` · applies to Company, Cost Center · confidence high

The system creates a group cost center named like the company and under it a leaf cost center Main. It then stores Main, suffixed with the abbreviation, as `cost_center`, `round_off_cost_center` and `depreciation_cost_center`.

**Evidence** [company.py L826–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L826-L852) `Company.create_default_cost_center`

---

<a id="e-setup-258"></a>

### E-SETUP-258 · Renaming a company updates its name and user defaults

`state` · trigger `after_rename` · applies to Company · confidence high

After a Company is renamed, `company_name` is set to the new name, every stored default with key Company pointing at the old name is changed to the new one, and the defaults cache is cleared. An installed application hook then renames the UAE VAT Settings and South Africa VAT Settings records that carry the old company name, when a record with the new name does not yet exist, ignoring permissions.

**Evidence** [company.py L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L854-L863) `Company.after_rename`; [hooks.py L491–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L491-L492) `<module>`; [__init__.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L18-L23) `rename_vat_settings`

---

<a id="e-setup-259"></a>

### E-SETUP-259 · Abbreviation from initials helper

`naming` · trigger `called-by:no caller found in the sources` · applies to Company · confidence high

A helper method sets the abbreviation to the upper-cased first letters of the words of the company name, replacing any existing value.

**Evidence** [company.py L865–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L865-L866) `Company.abbreviate`

---

<a id="e-setup-260"></a>

### E-SETUP-260 · Conditions that block deleting a company

`validation` · trigger `on_trash` · applies to Company · confidence high

A company named as the site's demo company in Global Defaults cannot be deleted directly. Deletion is also refused if it has child companies, or if any BOM or Employee record belongs to it. When the checks pass, the company is taken out of the company tree positions before related data is removed.

**Refused when**

- The company is the demo company; the demo data removal must be used.
- The company has child companies.
- BOM or Employee records exist for the company.

**Evidence** [company.py L868–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L868-L883) `Company.on_trash`; [nestedset.py L352–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L352-L357) `NestedSet.validate_if_child_exists`

**Tests cited** `TestCompany.test_cannot_delete_company_with_bom`

---

<a id="e-setup-261"></a>

### E-SETUP-261 · Data removed when a company without ledger history is deleted

`state` · trigger `on_trash` · applies to Company, Account, Cost Center, Budget, Warehouse · confidence high

If no GL Entry of any status exists for the company, its accounts, cost centers, budgets with their budget accounts and party account rows are deleted directly from the database. If no Stock Ledger Entry exists, item reorder rows for its warehouses are removed, references to them as warehouse group are cleared and the warehouses are deleted. When ledger entries exist, the respective records are kept.

**Porting notes**

- Rows are deleted without document hooks or link checks.

**Evidence** [company.py L885–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L885-L900) `Company.on_trash`

**Tests cited** `TestCompany.test_company_deletion_clears_item_reorder_rows`

---

<a id="e-setup-262"></a>

### E-SETUP-262 · Settings and templates removed with a company

`state` · trigger `on_trash` · applies to Company, Global Defaults, Item Default, Department · confidence high

Deleting a company also clears it as a user default, deletes its Mode of Payment Account and Item Default rows, blanks the default company in Global Defaults and the company in Chart of Accounts Importer, and deletes its departments, tax withholding account rows and transaction deletion records. Its sales and purchase tax templates and item tax templates are deleted with their detail rows, including Item Tax rows that point to a deleted item tax template.

**Porting notes**

- Transaction deletion records of the company are removed with a direct delete whatever their state. Installed hrms and india-compliance applications add their own deletion handlers for Company.

**Evidence** [company.py L902–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L902-L937) `Company.on_trash`; [hooks.py L182–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L190) `<module>`; [hooks.py L177–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L177-L184) `<module>`

---

<a id="e-setup-263"></a>

### E-SETUP-263 · Final cleanup on company deletion

`state` · trigger `on_trash` · applies to Company, Process Deferred Accounting, Purchase Receipt · confidence high

If the company has no GL Entry, its Process Deferred Accounting records are deleted. If the deleted company had provisional accounting for non-stock items enabled, the provisional expense field visibility is recalculated as if it were disabled.

**Evidence** [company.py L939–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L939-L944) `Company.on_trash`

**Audit** round 3 (after the re-read): faithful

---
