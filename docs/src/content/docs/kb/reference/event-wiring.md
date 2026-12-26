---
title: "Event wiring"
description: "Which handlers run on which document events and schedules."
pagefind: true
---


Generated from each application's hook declarations at the pinned commits (see `../sources.lock.json`). It shows which handlers run on which document events and schedules. Handlers are named by their dotted path in the source; the package column says which knowledge-base package describes them.

## erpnext

### Scheduled jobs (45)

| Schedule | Handler | Package |
|---|---|---|
| cron 0/15 * * * * | `erpnext.manufacturing.doctype.bom_update_log.bom_update_log.resume_bom_cost_update_jobs` | E-MFG-BOM-PLAN |
| cron 0/15 * * * * | `erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.run_parallel_reposting` | E-STK-LEDGER |
| daily_maintenance | `erpnext.support.doctype.issue.issue.auto_close_tickets` | E-SUPPORT-ETC |
| daily_maintenance | `erpnext.crm.doctype.opportunity.opportunity.auto_close_opportunity` | E-CRM |
| daily_maintenance | `erpnext.controllers.accounts_controller.update_invoice_status` | E-CTL-ACC |
| daily_maintenance | `erpnext.accounts.doctype.fiscal_year.fiscal_year.auto_create_fiscal_year` | E-ACC-STRUCT |
| daily_maintenance | `erpnext.projects.doctype.task.task.set_tasks_as_overdue` | E-PROJECTS |
| daily_maintenance | `erpnext.stock.doctype.serial_no.serial_no.update_maintenance_status` | E-STK-SERIAL |
| daily_maintenance | `erpnext.buying.doctype.supplier_scorecard.supplier_scorecard.refresh_scorecards` | E-BUY |
| daily_maintenance | `erpnext.setup.doctype.company.company.cache_companies_monthly_sales_history` | E-SETUP |
| daily_maintenance | `erpnext.assets.doctype.asset.asset.update_maintenance_status` | E-ASSETS |
| daily_maintenance | `erpnext.assets.doctype.asset.asset.make_post_gl_entry` | E-ASSETS |
| daily_maintenance | `erpnext.crm.doctype.contract.contract.update_status_for_contracts` | E-CRM |
| daily_maintenance | `erpnext.projects.doctype.project.project.update_project_sales_billing` | E-PROJECTS |
| daily_maintenance | `erpnext.projects.doctype.project.project.send_project_status_email_to_users` | E-PROJECTS |
| daily_maintenance | `erpnext.quality_management.doctype.quality_review.quality_review.review` | E-SUPPORT-ETC |
| daily_maintenance | `erpnext.support.doctype.service_level_agreement.service_level_agreement.check_agreement_status` | E-SUPPORT-ETC |
| daily_maintenance | `erpnext.crm.doctype.email_campaign.email_campaign.send_email_to_leads_or_contacts` | E-CRM |
| daily_maintenance | `erpnext.crm.doctype.email_campaign.email_campaign.set_email_campaign_status` | E-CRM |
| daily_maintenance | `erpnext.selling.doctype.quotation.quotation.set_expired_status` | E-SELL-ORDER |
| daily_maintenance | `erpnext.buying.doctype.supplier_quotation.supplier_quotation.set_expired_status` | E-BUY |
| daily_maintenance | `erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_auto_email` | E-ACC-BUDGET |
| daily_maintenance | `erpnext.accounts.utils.auto_create_exchange_rate_revaluation_daily` | E-ACC-GL |
| daily_maintenance | `erpnext.accounts.utils.run_ledger_health_checks` | E-ACC-GL |
| daily_maintenance | `erpnext.assets.doctype.asset_maintenance_log.asset_maintenance_log.update_asset_maintenance_log_status` | E-ASSETS |
| daily_maintenance | `erpnext.stock.reorder_item.reorder_item` | E-STK-ITEM |
| daily_maintenance | `erpnext.accounts.doctype.process_subscription.process_subscription.create_subscription_process` | E-ACC-REST |
| daily_maintenance | `erpnext.setup.doctype.email_digest.email_digest.send` | E-SETUP |
| daily_maintenance | `erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool.auto_update_latest_price_in_all_boms` | E-MFG-BOM-PLAN |
| daily_maintenance | `erpnext.crm.utils.open_leads_opportunities_based_on_todays_event` | E-CRM |
| daily_maintenance | `erpnext.assets.doctype.asset.depreciation.post_depreciation_entries` | E-ASSETS |
| hourly | `erpnext.projects.doctype.project.project.hourly_reminder` | E-PROJECTS |
| hourly | `erpnext.support.doctype.service_level_agreement.service_level_agreement.fail_overdue_agreements` | E-SUPPORT-ETC |
| hourly_maintenance | `erpnext.crm.doctype.appointment.appointment.handle_expired_unverified_appointments` | E-CRM |
| hourly_maintenance | `erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.repost_entries` | E-STK-LEDGER |
| hourly_maintenance | `erpnext.utilities.bulk_transaction.retry` | E-MISC |
| hourly_maintenance | `erpnext.projects.doctype.project.project.collect_project_status` | E-PROJECTS |
| hourly_maintenance | `erpnext.projects.doctype.project.project.project_status_update_reminder` | E-PROJECTS |
| hourly_maintenance | `erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.automatic_synchronization` | E-MISC |
| hourly_maintenance | `erpnext.utilities.doctype.video.video.update_youtube_data` | E-MISC |
| hourly_maintenance | `erpnext.accounts.doctype.bank_transaction_rule.bank_transaction_rule.scheduler_run_rule_evaluation` | E-ACC-BANK |
| monthly_long | `erpnext.accounts.deferred_revenue.process_deferred_accounting` | E-ACC-GL |
| monthly_long | `erpnext.accounts.utils.auto_create_exchange_rate_revaluation_monthly` | E-ACC-GL |
| weekly | `erpnext.accounts.utils.auto_create_exchange_rate_revaluation_weekly` | E-ACC-GL |
| weekly | `erpnext.stock.stock_ledger_audit.audit_stock_ledger_entries` | E-STK-LEDGER |

### extend_doctype_class (1)

| Target | Handler | Package |
|---|---|---|
| Address | `erpnext.accounts.custom.address.ERPNextAddress` | E-ACC-REST |

### override_whitelisted_methods (2)

| Target | Handler | Package |
|---|---|---|
| erpnext.accounts.doctype.accounting_dimension.accounting_dimension.get_dimensions | `erpnext.accounts.doctype.accounting_dimension.accounting_dimension.get_dimensions_for_user` | E-ACC-STRUCT |
| frappe.www.contact.send_message | `erpnext.templates.utils.send_message` | E-MISC |

### regional_overrides (6)

| Target | Handler | Package |
|---|---|---|
| France: erpnext.tests.test_regional.test_method | `erpnext.regional.france.utils.test_method` | E-MISC |
| Italy: erpnext.controllers.accounts_controller.validate_regional | `erpnext.regional.italy.utils.sales_invoice_validate` | E-MISC |
| Italy: erpnext.controllers.taxes_and_totals.update_itemised_tax_data | `erpnext.regional.italy.utils.update_itemised_tax_data` | E-MISC |
| Saudi Arabia: erpnext.controllers.taxes_and_totals.update_itemised_tax_data | `erpnext.regional.united_arab_emirates.utils.update_itemised_tax_data` | E-MISC |
| United Arab Emirates: erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_regional_gl_entries | `erpnext.regional.united_arab_emirates.utils.make_regional_gl_entries` | E-MISC |
| United Arab Emirates: erpnext.controllers.taxes_and_totals.update_itemised_tax_data | `erpnext.regional.united_arab_emirates.utils.update_itemised_tax_data` | E-MISC |

### has_permission (18)

| Target | Handler | Package |
|---|---|---|
| * | `erpnext.stock.doctype.company_restriction.company_restriction.has_inherited_permission` | E-STK-ITEM |
| Activity Cost | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Asset Activity | `erpnext.assets.doctype.asset_activity.asset_activity.has_permission` | E-ASSETS |
| Asset Maintenance Log | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Asset Shift Allocation | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Bank Guarantee | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Call Log | `erpnext.telephony.doctype.call_log.call_log.has_permission` | E-SUPPORT-ETC |
| Contract | `erpnext.crm.doctype.contract.contract.has_permission` | E-CRM |
| Customer | `erpnext.stock.doctype.company_restriction.company_restriction.has_permission` | E-STK-ITEM |
| Delivery Schedule Item | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Item | `erpnext.stock.doctype.company_restriction.company_restriction.has_permission` | E-STK-ITEM |
| Packing Slip | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Process Payment Reconciliation Log | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Process Period Closing Voucher | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Process Subscription | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Project Update | `erpnext.controllers.linked_company_permission.has_permission` | E-CTL-MISC |
| Supplier | `erpnext.stock.doctype.company_restriction.company_restriction.has_permission` | E-STK-ITEM |
| Voice Call Settings | `erpnext.telephony.doctype.voice_call_settings.voice_call_settings.has_permission` | E-SUPPORT-ETC |

### permission_query_conditions (18)

| Target | Handler | Package |
|---|---|---|
| * | `erpnext.stock.doctype.company_restriction.company_restriction.get_inherited_permission_query_conditions` | E-STK-ITEM |
| Activity Cost | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Asset Activity | `erpnext.assets.doctype.asset_activity.asset_activity.get_permission_query_conditions` | E-ASSETS |
| Asset Maintenance Log | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Asset Shift Allocation | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Bank Guarantee | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Call Log | `erpnext.telephony.doctype.call_log.call_log.get_permission_query_conditions` | E-SUPPORT-ETC |
| Contract | `erpnext.crm.doctype.contract.contract.get_permission_query_conditions` | E-CRM |
| Customer | `erpnext.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions` | E-STK-ITEM |
| Delivery Schedule Item | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Item | `erpnext.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions` | E-STK-ITEM |
| Packing Slip | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Process Payment Reconciliation Log | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Process Period Closing Voucher | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Process Subscription | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Project Update | `erpnext.controllers.linked_company_permission.get_permission_query_conditions` | E-CTL-MISC |
| Supplier | `erpnext.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions` | E-STK-ITEM |
| Voice Call Settings | `erpnext.telephony.doctype.voice_call_settings.voice_call_settings.get_permission_query_conditions` | E-SUPPORT-ETC |

### period_closing_doctypes (18)

Sales Invoice, Purchase Invoice, Journal Entry, Bank Clearance, Stock Entry, Dunning, Invoice Discounting, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Asset, Asset Capitalization, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Reconciliation, Subcontracting Receipt

### accounting_dimension_doctypes (54)

GL Entry, Payment Ledger Entry, Sales Invoice, Purchase Invoice, Payment Entry, Asset, Stock Entry, Budget, Delivery Note, Sales Invoice Item, Purchase Invoice Item, Purchase Order Item, Sales Order Item, Journal Entry Account, Journal Entry Template Account, Material Request Item, Request for Quotation Item, Delivery Note Item, Purchase Receipt Item, Stock Entry Detail, Payment Entry Deduction, Sales Taxes and Charges, Purchase Taxes and Charges, Shipping Rule, Landed Cost Item, Landed Cost Taxes and Charges, Asset Value Adjustment, Asset Repair, Asset Capitalization, Loyalty Program, Stock Reconciliation, POS Profile, Opening Invoice Creation Tool, Opening Invoice Creation Tool Item, Subscription, Subscription Plan, POS Invoice, POS Invoice Item, Purchase Order, Purchase Receipt, Sales Order, Subcontracting Order, Subcontracting Order Item, Subcontracting Receipt, Subcontracting Receipt Item, Account Closing Balance, Supplier Quotation, Supplier Quotation Item, Payment Reconciliation, Payment Reconciliation Allocation, Payment Request, Asset Movement Item, Asset Depreciation Schedule, Advance Taxes and Charges

### repost_allowed_doctypes (5)

Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Purchase Receipt

### invoice_doctypes (2)

Sales Invoice, Purchase Invoice

### bank_reconciliation_doctypes (4)

Payment Entry, Journal Entry, Purchase Invoice, Sales Invoice

### advance_payment_receivable_doctypes (1)

Sales Order

### advance_payment_payable_doctypes (1)

Purchase Order

### subscription_doctypes (4)

Sales Invoice, Purchase Invoice, Payment Request, POS Invoice

### auto_cancel_exempted_doctypes (2)

Payment Entry, Asset Depreciation Schedule

## hrms

### Document events (50)

| Document | Event | Handler | Package |
|---|---|---|---|
| Appraisal | on_submit | `hrms.telemetry.on_appraisal_submit` | H-REST |
| Appraisal Cycle | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Attendance Request | on_submit | `hrms.telemetry.on_attendance_request_submit` | H-REST |
| Company | on_trash | `hrms.overrides.company.handle_linked_docs` | H-CLAIMS-LIFECYCLE |
| Company | on_update | `hrms.overrides.company.make_company_fixtures` | H-CLAIMS-LIFECYCLE |
| Company | on_update | `hrms.overrides.company.set_default_hr_accounts` | H-CLAIMS-LIFECYCLE |
| Company | on_update | `hrms.overrides.company.set_expense_claim_type_accounts` | H-CLAIMS-LIFECYCLE |
| Company | validate | `hrms.overrides.company.validate_default_accounts` | H-CLAIMS-LIFECYCLE |
| Employee | after_delete | `hrms.overrides.employee_master.publish_update` | H-CLAIMS-LIFECYCLE |
| Employee | after_insert | `hrms.overrides.employee_master.update_job_applicant_and_offer` | H-CLAIMS-LIFECYCLE |
| Employee | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Employee | after_insert | `hrms.telemetry.on_employee_from_job_offer` | H-REST |
| Employee | on_trash | `hrms.overrides.employee_master.update_employee_transfer` | H-CLAIMS-LIFECYCLE |
| Employee | on_update | `hrms.overrides.employee_master.update_approver_role` | H-CLAIMS-LIFECYCLE |
| Employee | on_update | `hrms.overrides.employee_master.publish_update` | H-CLAIMS-LIFECYCLE |
| Employee | validate | `hrms.overrides.employee_master.validate_onboarding_process` | H-CLAIMS-LIFECYCLE |
| Employee Checkin | after_insert | `hrms.telemetry.on_employee_checkin` | H-REST |
| Employee Onboarding | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Expense Claim | on_submit | `hrms.telemetry.on_expense_claim_submit` | H-REST |
| Holiday List | on_trash | `hrms.utils.holiday_list.invalidate_cache` | H-LEAVE |
| Holiday List | on_update | `hrms.utils.holiday_list.invalidate_cache` | H-LEAVE |
| Interview | on_submit | `hrms.telemetry.on_interview_submit` | H-REST |
| Job Offer | on_change | `hrms.telemetry.on_job_offer_change` | H-REST |
| Job Offer | on_submit | `hrms.telemetry.on_job_offer_submit` | H-REST |
| Job Opening | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Journal Entry | on_cancel | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Journal Entry | on_cancel | `hrms.payroll.doctype.salary_slip.salary_slip.unlink_ref_doc_from_salary_slip` | H-PAY-SLIP |
| Journal Entry | on_cancel | `hrms.hr.doctype.full_and_final_statement.full_and_final_statement.update_full_and_final_statement_status` | H-CLAIMS-LIFECYCLE |
| Journal Entry | on_cancel | `hrms.payroll.doctype.salary_withholding.salary_withholding.update_salary_withholding_payment_status` | H-PAY-SLIP |
| Journal Entry | on_submit | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Journal Entry | on_submit | `hrms.hr.doctype.full_and_final_statement.full_and_final_statement.update_full_and_final_statement_status` | H-CLAIMS-LIFECYCLE |
| Journal Entry | on_submit | `hrms.payroll.doctype.salary_withholding.salary_withholding.update_salary_withholding_payment_status` | H-PAY-SLIP |
| Journal Entry | on_update_after_submit | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Journal Entry | validate | `hrms.hr.doctype.expense_claim.expense_claim.validate_expense_claim_in_jv` | H-CLAIMS-LIFECYCLE |
| Leave Application | on_submit | `hrms.telemetry.on_leave_application_submit` | H-REST |
| Leave Type | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Loan | validate | `hrms.hr.utils.validate_loan_repay_from_salary` | H-LEAVE |
| Payment Entry | on_cancel | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Payment Entry | on_submit | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Payment Entry | on_update_after_submit | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| Payroll Entry | on_submit | `hrms.telemetry.on_payroll_entry_submit` | H-REST |
| Project | validate | `hrms.controllers.employee_boarding_controller.update_employee_boarding_status` | H-CLAIMS-LIFECYCLE |
| Salary Slip | on_submit | `hrms.telemetry.on_milestone_submit` | H-REST |
| Salary Structure | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Shift Request | on_submit | `hrms.telemetry.on_shift_request_submit` | H-REST |
| Shift Type | after_insert | `hrms.telemetry.on_milestone_insert` | H-REST |
| Task | on_update | `hrms.controllers.employee_boarding_controller.update_task` | H-CLAIMS-LIFECYCLE |
| Timesheet | validate | `hrms.hr.utils.validate_active_employee` | H-LEAVE |
| Unreconcile Payment | on_submit | `hrms.hr.doctype.expense_claim.expense_claim.update_payment_for_expense_claim` | H-CLAIMS-LIFECYCLE |
| User | validate | `hrms.overrides.employee_master.update_approver_user_roles` | H-CLAIMS-LIFECYCLE |

### Scheduled jobs (15)

| Schedule | Handler | Package |
|---|---|---|
| all | `hrms.hr.doctype.interview.interview.send_interview_reminder` | H-RECRUIT-PERF |
| daily | `hrms.controllers.employee_reminders.send_birthday_reminders` | H-CLAIMS-LIFECYCLE |
| daily | `hrms.controllers.employee_reminders.send_work_anniversary_reminders` | H-CLAIMS-LIFECYCLE |
| daily | `hrms.hr.doctype.interview.interview.send_daily_feedback_reminder` | H-RECRUIT-PERF |
| daily | `hrms.hr.doctype.shift_assignment.shift_assignment.mark_expired_shift_assignments_as_inactive` | H-ATTEND |
| daily | `hrms.hr.doctype.job_opening.job_opening.close_expired_job_openings` | H-RECRUIT-PERF |
| daily | `hrms.telemetry.capture_daily_attendance_pulse` | H-REST |
| daily_long | `hrms.hr.doctype.leave_ledger_entry.leave_ledger_entry.process_expired_allocation` | H-LEAVE |
| daily_long | `hrms.hr.utils.generate_leave_encashment` | H-LEAVE |
| daily_long | `hrms.hr.utils.allocate_earned_leaves` | H-LEAVE |
| hourly_long | `hrms.hr.doctype.shift_type.shift_type.update_last_sync_of_checkin` | H-ATTEND |
| hourly_long | `hrms.hr.doctype.shift_type.shift_type.process_auto_attendance_for_all_shifts` | H-ATTEND |
| hourly_long | `hrms.hr.doctype.shift_schedule_assignment.shift_schedule_assignment.process_auto_shift_creation` | H-ATTEND |
| monthly | `hrms.controllers.employee_reminders.send_reminders_in_advance_monthly` | H-CLAIMS-LIFECYCLE |
| weekly | `hrms.controllers.employee_reminders.send_reminders_in_advance_weekly` | H-CLAIMS-LIFECYCLE |

### override_doctype_class (4)

| Target | Handler | Package |
|---|---|---|
| Employee | `hrms.overrides.employee_master.EmployeeMaster` | H-CLAIMS-LIFECYCLE |
| Payment Entry | `hrms.overrides.employee_payment_entry.EmployeePaymentEntry` | H-CLAIMS-LIFECYCLE |
| Project | `hrms.overrides.employee_project.EmployeeProject` | H-CLAIMS-LIFECYCLE |
| Timesheet | `hrms.overrides.employee_timesheet.EmployeeTimesheet` | H-CLAIMS-LIFECYCLE |

### regional_overrides (3)

| Target | Handler | Package |
|---|---|---|
| India: hrms.hr.utils.calculate_annual_eligible_hra_exemption | `hrms.regional.india.utils.calculate_annual_eligible_hra_exemption` | H-REST |
| India: hrms.hr.utils.calculate_hra_exemption_for_period | `hrms.regional.india.utils.calculate_hra_exemption_for_period` | H-REST |
| India: hrms.hr.utils.calculate_tax_with_marginal_relief | `hrms.regional.india.utils.calculate_tax_with_marginal_relief` | H-REST |

### has_permission (1)

| Target | Handler | Package |
|---|---|---|
| PWA Notification | `hrms.hr.doctype.pwa_notification.pwa_notification.has_permission` | H-RECRUIT-PERF |

### permission_query_conditions (1)

| Target | Handler | Package |
|---|---|---|
| PWA Notification | `hrms.hr.doctype.pwa_notification.pwa_notification.get_permission_query_conditions` | H-RECRUIT-PERF |

### period_closing_doctypes (1)

Payroll Entry

### accounting_dimension_doctypes (5)

Expense Claim, Expense Claim Detail, Expense Taxes and Charges, Payroll Entry, Leave Encashment

### repost_allowed_doctypes (1)

Expense Claim

### invoice_doctypes (1)

Expense Claim

### bank_reconciliation_doctypes (1)

Expense Claim

### advance_payment_payable_doctypes (3)

Leave Encashment, Gratuity, Employee Advance

### audit_trail_doctypes (5)

Expense Claim, Payroll Entry, Salary Slip, Leave Encashment, Gratuity

## india-compliance

### Scheduled jobs (7)

| Schedule | Handler | Package |
|---|---|---|
| cron */10 * * * * | `india_compliance.gst_india.utils.gstr_utils.auto_refresh_authtoken` | I-GSTR1 |
| cron */5 * * * * | `india_compliance.gst_india.utils.e_invoice.retry_e_invoice_e_waybill_generation` | I-EINV-EWB |
| cron */5 * * * * | `india_compliance.gst_india.utils.gstr_utils.download_queued_request` | I-GSTR1 |
| cron 0 1 * * * | `india_compliance.gst_india.utils.e_waybill.extend_scheduled_e_waybills` | I-EINV-EWB |
| cron 0 2 * * * | `india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.auto_download_gstr` | I-GSTR2-RECO |
| cron 0 3 * * * | `india_compliance.gst_india.doctype.gst_return_export.gst_return_export.delete_export_files` | I-GSTR3B-ISD |
| cron 0 4 * * * | `india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.auto_reconcile` | I-GSTR2-RECO |

### override_doctype_class (1)

| Target | Handler | Package |
|---|---|---|
| Customize Form | `india_compliance.audit_trail.overrides.customize_form.CustomizeForm` | I-REST |

### override_whitelisted_methods (1)

| Target | Handler | Package |
|---|---|---|
| erpnext.accounts.doctype.payment_entry.payment_entry.get_outstanding_reference_documents | `india_compliance.gst_india.overrides.payment_entry.get_outstanding_reference_documents` | I-TXN |

### regional_overrides (12)

| Target | Handler | Package |
|---|---|---|
| India: erpnext.accounts.doctype.payment_entry.payment_entry.add_regional_gl_entries | `india_compliance.gst_india.overrides.payment_entry.update_gl_for_advance_gst_reversal` | I-TXN |
| India: erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.adjust_allocations_for_taxes | `india_compliance.gst_india.overrides.payment_entry.adjust_allocations_for_taxes_in_payment_reconciliation` | I-TXN |
| India: erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_regional_gl_entries | `india_compliance.gst_india.overrides.ineligible_itc.update_regional_gl_entries` | I-TXN |
| India: erpnext.accounts.doctype.tax_withholding_category.tax_withholding_category.get_tax_id_for_party | `india_compliance.income_tax_india.overrides.tax_withholding_category.get_tax_id_for_party` | I-REST |
| India: erpnext.accounts.party.get_regional_address_details | `india_compliance.gst_india.overrides.transaction.update_party_details` | I-TXN |
| India: erpnext.assets.doctype.asset.depreciation.cancel_depreciation_entries | `india_compliance.income_tax_india.overrides.asset_depreciation_schedule.cancel_depreciation_entries` | I-REST |
| India: erpnext.assets.doctype.asset_depreciation_schedule.depreciation_methods.get_wdv_or_dd_depr_amount | `india_compliance.income_tax_india.overrides.asset_depreciation_schedule.get_wdv_or_dd_depr_amount` | I-REST |
| India: erpnext.controllers.accounts_controller.get_advance_payment_entries_for_regional | `india_compliance.gst_india.overrides.payment_entry.get_advance_payment_entries_for_regional` | I-TXN |
| India: erpnext.controllers.accounts_controller.update_gl_dict_with_regional_fields | `india_compliance.gst_india.overrides.gl_entry.update_gl_dict_with_regional_fields` | I-TXN |
| India: erpnext.controllers.buying_controller.update_regional_item_valuation_rate | `india_compliance.gst_india.overrides.ineligible_itc.update_valuation_rate` | I-TXN |
| India: erpnext.controllers.taxes_and_totals.get_regional_round_off_accounts | `india_compliance.gst_india.overrides.transaction.get_regional_round_off_accounts` | I-TXN |
| India: erpnext.stock.doctype.purchase_receipt.purchase_receipt.update_regional_gl_entries | `india_compliance.gst_india.overrides.ineligible_itc.update_regional_gl_entries` | I-TXN |

### accounting_dimension_doctypes (6)

Bill of Entry, Bill of Entry Item, ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item

### audit_trail_doctypes (27)

Accounts Settings, Dunning, Invoice Discounting, Journal Entry, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Purchase Invoice, Sales Invoice, Asset, Asset Capitalization, Asset Movement, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt, Asset Depreciation Schedule, POS Invoice, Cost Center Allocation, Exchange Rate Revaluation, Asset Value Adjustment, Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice

## lending

### Document events (47)

| Document | Event | Handler | Package |
|---|---|---|---|
| Bulk Repayment Log | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Collection Case | after_insert | `lending.telemetry.on_collection_case_insert` | L-REST-1 |
| Company | validate | `lending.overrides.company.validate_loan_tables` | L-REST-2 |
| Credit Bureau Report | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Custom Field | before_insert | `lending.overrides.custom_field.update_dimensions` | L-REST-2 |
| Days Past Due Log | after_insert | `lending.loan_management.collections.on_dpd_log_upsert` | L-LOAN |
| Days Past Due Log | on_update | `lending.loan_management.collections.on_dpd_log_upsert` | L-LOAN |
| Decision Strategy | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Dunning Rule | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Journal Entry | on_cancel | `lending.overrides.journal_entry.add_ignore_linked_doctypes_for_jv` | L-REST-2 |
| Loan | on_submit | `lending.telemetry.on_loan_submit` | L-REST-1 |
| Loan Adjustment | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Application | on_submit | `lending.telemetry.on_loan_application_submit` | L-REST-1 |
| Loan Balance Adjustment | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Category | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Classification | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Decision | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Disbursement | on_submit | `lending.telemetry.on_loan_disbursement_submit` | L-REST-1 |
| Loan Document Type | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Freeze Log | after_insert | `lending.telemetry.on_loan_freeze_log_insert` | L-REST-1 |
| Loan Lead | on_submit | `lending.telemetry.on_loan_lead_submit` | L-REST-1 |
| Loan NPA Log | after_insert | `lending.telemetry.on_loan_npa_log_insert` | L-REST-1 |
| Loan Partner | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Product | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Purpose | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Refund | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Repayment | on_submit | `lending.telemetry.on_loan_repayment_submit` | L-REST-1 |
| Loan Restructure | on_submit | `lending.telemetry.on_loan_restructure_submit` | L-REST-1 |
| Loan Security Assignment | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Security Deposit | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Security Release | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Security Type | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |
| Loan Transfer | on_submit | `lending.telemetry.on_submit_event` | L-REST-1 |
| Loan Write Off | on_submit | `lending.telemetry.on_loan_write_off_submit` | L-REST-1 |
| Process Collection Dunning | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Process Loan Accounting | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Process Loan Classification | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Process Loan Demand | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Process Loan Interest Accrual | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Process Loan Security Shortfall | on_submit | `lending.telemetry.on_process_submit` | L-REST-1 |
| Sales Invoice | on_cancel | `lending.overrides.sales_invoice.cancel_demand` | L-REST-2 |
| Sales Invoice | on_submit | `lending.overrides.sales_invoice.generate_demand` | L-REST-2 |
| Sales Invoice | on_submit | `lending.overrides.sales_invoice.update_waived_amount_in_demand` | L-REST-2 |
| Sales Invoice | on_submit | `lending.overrides.sales_invoice.make_partner_charge_gl_entries` | L-REST-2 |
| Sales Invoice | on_submit | `lending.overrides.sales_invoice.make_suspense_gl_entry_for_charges` | L-REST-2 |
| Sales Invoice | validate | `lending.overrides.sales_invoice.validate` | L-REST-2 |
| Scorecard | after_insert | `lending.telemetry.on_milestone_insert` | L-REST-1 |

### Scheduled jobs (13)

| Schedule | Handler | Package |
|---|---|---|
| daily | `lending.telemetry.capture_daily_portfolio_pulse` | L-REST-1 |
| daily | `lending.collateral.mutual_fund.nav_job.update_navs` | L-REST-1 |
| daily_long | `lending.loan_management.doctype.process_loan_interest_accrual.process_loan_interest_accrual.schedule_accrual` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.process_loan_demand.process_loan_demand.process_daily_loan_demands` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.process_loan_security_shortfall.process_loan_security_shortfall.run_shortfall_check_job` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.process_loan_classification.process_loan_classification.create_process_loan_classification` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.process_collection_dunning.process_collection_dunning.create_process_collection_dunning` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.loan.loan.auto_close_loc_loans` | L-LOAN |
| daily_long | `lending.loan_management.doctype.process_loan_accounting.process_loan_accounting.process_loan_accounting` | L-ACCRUAL |
| daily_long | `lending.loan_management.doctype.process_loan_statement_of_accounts.process_loan_statement_of_accounts.send_auto_email` | L-ACCRUAL |
| hourly_long | `lending.loan_management.doctype.loan_repayment.loan_repayment.process_pending_credit_notes` | L-REPAY |
| hourly_long | `lending.loan_management.utils.process_cancelled_gl_entries` | L-LOAN |
| monthly_long | `lending.loan_management.doctype.process_loan_restructure_limit.process_loan_restructure_limit.calculate_monthly_restructure_limit` | L-ACCRUAL |

### accounting_dimension_doctypes (8)

Loan, Loan Disbursement, Loan Interest Accrual, Loan Demand, Loan Repayment, Loan Refund, Sales Invoice, Journal Entry

### repost_allowed_doctypes (2)

Loan Repayment, Loan Disbursement

### bank_reconciliation_doctypes (2)

Loan Repayment, Loan Disbursement

### audit_trail_doctypes (6)

Loan Balance Adjustment, Loan Disbursement, Loan Interest Accrual, Loan Refund, Loan Repayment, Loan Write Off

## payments

### Scheduled jobs (1)

| Schedule | Handler | Package |
|---|---|---|
| all | `payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.capture_payment` | P-GATEWAYS |

### extend_doctype_class (1)

| Target | Handler | Package |
|---|---|---|
| Web Form | `payments.overrides.payment_webform.PaymentWebForm` | P-GATEWAYS |

### override_whitelisted_methods (1)

| Target | Handler | Package |
|---|---|---|
| frappe.website.doctype.web_form.web_form.accept | `payments.overrides.payment_webform.accept` | P-GATEWAYS |

## frappe

### Document events (35)

| Document | Event | Handler | Package |
|---|---|---|---|
| * | after_delete | `frappe.core.doctype.permission_log.permission_log.make_perm_log` |  |
| * | after_insert | `frappe.flow.triggers.dispatch` |  |
| * | after_rename | `frappe.desk.notifications.clear_doctype_notifications` |  |
| * | on_cancel | `frappe.desk.notifications.clear_doctype_notifications` |  |
| * | on_cancel | `frappe.workflow.doctype.workflow_action.workflow_action.process_workflow_actions` | F-PERM-FLOW |
| * | on_cancel | `frappe.automation.doctype.assignment_rule.assignment_rule.apply` | F-PERM-FLOW |
| * | on_cancel | `frappe.flow.triggers.dispatch` |  |
| * | on_change | `frappe.automation.doctype.milestone_tracker.milestone_tracker.evaluate_milestone` |  |
| * | on_submit | `frappe.flow.triggers.dispatch` |  |
| * | on_trash | `frappe.desk.notifications.clear_doctype_notifications` |  |
| * | on_trash | `frappe.workflow.doctype.workflow_action.workflow_action.process_workflow_actions` | F-PERM-FLOW |
| * | on_trash | `frappe.search.sqlite_search.delete_doc_index` |  |
| * | on_trash | `frappe.core.doctype.attachment_queue.attachment_queue.unlink_deleted_document` |  |
| * | on_trash | `frappe.flow.triggers.dispatch` |  |
| * | on_update | `frappe.desk.notifications.clear_doctype_notifications` |  |
| * | on_update | `frappe.workflow.doctype.workflow_action.workflow_action.process_workflow_actions` | F-PERM-FLOW |
| * | on_update | `frappe.core.doctype.file.utils.attach_files_to_document` |  |
| * | on_update | `frappe.automation.doctype.assignment_rule.assignment_rule.apply` | F-PERM-FLOW |
| * | on_update | `frappe.automation.doctype.assignment_rule.assignment_rule.update_due_date` | F-PERM-FLOW |
| * | on_update | `frappe.core.doctype.user_type.user_type.apply_permissions_for_non_standard_user_type` |  |
| * | on_update | `frappe.core.doctype.permission_log.permission_log.make_perm_log` |  |
| * | on_update | `frappe.search.sqlite_search.update_doc_index` |  |
| * | on_update | `frappe.flow.triggers.dispatch` |  |
| * | on_update_after_submit | `frappe.workflow.doctype.workflow_action.workflow_action.process_workflow_actions` | F-PERM-FLOW |
| * | on_update_after_submit | `frappe.automation.doctype.assignment_rule.assignment_rule.apply` | F-PERM-FLOW |
| * | on_update_after_submit | `frappe.automation.doctype.assignment_rule.assignment_rule.update_due_date` | F-PERM-FLOW |
| * | on_update_after_submit | `frappe.core.doctype.file.utils.attach_files_to_document` |  |
| Contact | after_insert | `frappe.integrations.doctype.google_contacts.google_contacts.insert_contacts_to_google_contacts` |  |
| Contact | on_update | `frappe.integrations.doctype.google_contacts.google_contacts.update_contacts_to_google_contacts` |  |
| DocShare | on_trash | `frappe.flow.doctype.flow_session.flow_session.on_share_removed` |  |
| DocType | on_update | `frappe.cache_manager.build_domain_restricted_doctype_cache` |  |
| Event | after_insert | `frappe.integrations.doctype.google_calendar.google_calendar.insert_event_in_google_calendar` |  |
| Event | on_trash | `frappe.integrations.doctype.google_calendar.google_calendar.delete_event_from_google_calendar` |  |
| Event | on_update | `frappe.integrations.doctype.google_calendar.google_calendar.update_event_in_google_calendar` |  |
| Page | on_update | `frappe.cache_manager.build_domain_restricted_page_cache` |  |

### Scheduled jobs (43)

| Schedule | Handler | Package |
|---|---|---|
| all | `frappe.email.queue.flush` |  |
| all | `frappe.email.queue.retry_sending_emails` |  |
| all | `frappe.monitor.flush` |  |
| all | `frappe.integrations.doctype.google_calendar.google_calendar.sync` |  |
| cron 0 */3 * * * | `frappe.search.sqlite_search.build_index_if_not_exists` |  |
| cron 0 6 * * * | `frappe.core.doctype.security_settings.security_settings_alert.check_security_txt_expiry` |  |
| cron 0/10 * * * * | `frappe.email.doctype.email_account.email_account.pull` |  |
| cron 0/15 * * * * | `frappe.email.doctype.email_account.email_account.notify_unreplied` |  |
| cron 0/15 * * * * | `frappe.utils.global_search.sync_global_search` |  |
| cron 0/15 * * * * | `frappe.deferred_insert.save_to_db` |  |
| cron 0/15 * * * * | `frappe.automation.doctype.reminder.reminder.send_reminders` |  |
| cron 0/15 * * * * | `frappe.model.utils.link_count.update_link_count` | F-MODEL |
| cron 0/15 * * * * | `frappe.utils.telemetry.pulse.client.send_queued_events` |  |
| cron 0/5 * * * * | `frappe.email.doctype.notification.notification.trigger_offset_alerts` |  |
| cron 0/5 * * * * | `frappe.automation_engine.scheduler.process_cron` |  |
| cron 0/5 * * * * | `frappe.automation_engine.drainer.drain_due` |  |
| cron 0/5 * * * * | `frappe.flow.triggers.dispatch_scheduled` |  |
| daily | `frappe.desk.doctype.event.event.send_event_digest` |  |
| daily | `frappe.email.doctype.notification.notification.trigger_daily_alerts` |  |
| daily | `frappe.desk.form.document_follow.send_daily_updates` |  |
| daily | `frappe.flow.knowledge.ingest.sync_due_sources` |  |
| daily_maintenance | `frappe.email.doctype.auto_email_report.auto_email_report.send_daily` |  |
| daily_maintenance | `frappe.desk.notifications.clear_notifications` |  |
| daily_maintenance | `frappe.sessions.clear_expired_sessions` |  |
| daily_maintenance | `frappe.website.doctype.personal_data_deletion_request.personal_data_deletion_request.remove_unverified_record` |  |
| daily_maintenance | `frappe.automation.doctype.auto_repeat.auto_repeat.make_auto_repeat_entry` | F-PERM-FLOW |
| daily_maintenance | `frappe.core.doctype.log_settings.log_settings.run_log_clean_up` |  |
| daily_maintenance | `frappe.automation_engine.drainer.purge_queue` |  |
| daily_maintenance | `frappe.core.doctype.user_invitation.user_invitation.mark_expired_invitations` |  |
| hourly | `frappe.automation_engine.scheduler.process_date_based` |  |
| hourly | `frappe.integrations.frappe_providers.trial_feedback.retry_pending_feedback` |  |
| hourly_maintenance | `frappe.model.utils.user_settings.sync_user_settings` | F-MODEL |
| hourly_maintenance | `frappe.desk.page.backups.backups.delete_downloadable_backups` |  |
| hourly_maintenance | `frappe.desk.form.document_follow.send_hourly_updates` |  |
| hourly_maintenance | `frappe.website.doctype.personal_data_deletion_request.personal_data_deletion_request.process_data_deletion_request` |  |
| hourly_maintenance | `frappe.core.doctype.prepared_report.prepared_report.expire_stalled_report` |  |
| hourly_maintenance | `frappe.twofactor.delete_all_barcodes_for_users` |  |
| hourly_maintenance | `frappe.oauth.delete_oauth2_data` |  |
| hourly_maintenance | `frappe.website.doctype.web_page.web_page.check_publish_status` |  |
| hourly_maintenance | `frappe.desk.utils.delete_old_exported_report_files` |  |
| monthly | `frappe.email.doctype.auto_email_report.auto_email_report.send_monthly` |  |
| weekly_long | `frappe.desk.form.document_follow.send_weekly_updates` |  |
| weekly_long | `frappe.utils.change_log.check_for_update` |  |

### override_whitelisted_methods (17)

| Target | Handler | Package |
|---|---|---|
| frappe.core.doctype.file.file.create_new_folder | `frappe.core.api.file.create_new_folder` |  |
| frappe.core.doctype.file.file.download_file | `download_file` |  |
| frappe.core.doctype.file.file.get_attached_images | `frappe.core.api.file.get_attached_images` |  |
| frappe.core.doctype.file.file.get_files_by_search_text | `frappe.core.api.file.get_files_by_search_text` |  |
| frappe.core.doctype.file.file.get_files_in_folder | `frappe.core.api.file.get_files_in_folder` |  |
| frappe.core.doctype.file.file.get_max_file_size | `frappe.core.api.file.get_max_file_size` |  |
| frappe.core.doctype.file.file.move_file | `frappe.core.api.file.move_file` |  |
| frappe.core.doctype.file.file.unzip_file | `frappe.core.api.file.unzip_file` |  |
| frappe.core.doctype.file.file.zip_files | `frappe.core.api.file.zip_files` |  |
| frappe.utils.file_manager.download_file | `download_file` |  |
| frappe.www.login.login_via_facebook | `frappe.integrations.oauth2_logins.login_via_facebook` |  |
| frappe.www.login.login_via_fairlogin | `frappe.integrations.oauth2_logins.login_via_fairlogin` |  |
| frappe.www.login.login_via_frappe | `frappe.integrations.oauth2_logins.login_via_frappe` |  |
| frappe.www.login.login_via_github | `frappe.integrations.oauth2_logins.login_via_github` |  |
| frappe.www.login.login_via_google | `frappe.integrations.oauth2_logins.login_via_google` |  |
| frappe.www.login.login_via_office365 | `frappe.integrations.oauth2_logins.login_via_office365` |  |
| frappe.www.login.login_via_salesforce | `frappe.integrations.oauth2_logins.login_via_salesforce` |  |

### has_permission (29)

| Target | Handler | Package |
|---|---|---|
| Address | `frappe.contacts.address_and_contact.has_permission` |  |
| Attachment Queue | `frappe.core.doctype.attachment_queue.attachment_queue.has_permission` |  |
| Comment | `frappe.core.doctype.comment.comment.has_permission` |  |
| Communication | `frappe.core.doctype.communication.communication.has_permission` |  |
| Contact | `frappe.contacts.address_and_contact.has_permission` |  |
| Custom Sidebar | `frappe.desk.doctype.custom_sidebar.custom_sidebar.has_permission` |  |
| Dashboard Chart | `frappe.desk.doctype.dashboard_chart.dashboard_chart.has_permission` |  |
| Dashboard Settings | `frappe.desk.doctype.dashboard_settings.dashboard_settings.has_permission` |  |
| Dock | `frappe.desk.doctype.dock.dock.has_permission` |  |
| Document Follow | `frappe.email.doctype.document_follow.document_follow.has_permission` |  |
| Event | `frappe.desk.doctype.event.event.has_permission` |  |
| File | `frappe.core.doctype.file.file.has_permission` |  |
| Flow Agent | `frappe.flow.permissions.has_role_permission` |  |
| Flow Agent Memory | `frappe.flow.permissions.has_memory_permission` |  |
| Flow Model | `frappe.flow.permissions.has_role_permission` |  |
| Flow Run | `frappe.flow.permissions.has_session_permission` |  |
| Flow Session | `frappe.flow.permissions.has_session_permission` |  |
| Flow Skill | `frappe.flow.permissions.has_skill_permission` |  |
| Kanban Board | `frappe.desk.doctype.kanban_board.kanban_board.has_permission` |  |
| Note | `frappe.desk.doctype.note.note.has_permission` |  |
| Notification Log | `frappe.desk.doctype.notification_log.notification_log.has_permission` |  |
| Notification Settings | `frappe.desk.doctype.notification_settings.notification_settings.has_permission` |  |
| Number Card | `frappe.desk.doctype.number_card.number_card.has_permission` |  |
| Prepared Report | `frappe.core.doctype.prepared_report.prepared_report.has_permission` |  |
| ToDo | `frappe.desk.doctype.todo.todo.has_permission` |  |
| User | `frappe.core.doctype.user.user.has_permission` |  |
| User Invitation | `frappe.core.doctype.user_invitation.user_invitation.has_permission` |  |
| Workflow Action | `frappe.workflow.doctype.workflow_action.workflow_action.has_permission` | F-PERM-FLOW |
| Workspace | `frappe.desk.doctype.workspace.workspace.has_permission` |  |

### permission_query_conditions (31)

| Target | Handler | Package |
|---|---|---|
| Address | `frappe.contacts.address_and_contact.get_permission_query_conditions_for_address` |  |
| Attachment Queue | `frappe.core.doctype.attachment_queue.attachment_queue.get_permission_query_conditions` |  |
| Comment | `frappe.core.doctype.comment.comment.get_permission_query_conditions` |  |
| Communication | `frappe.core.doctype.communication.communication.get_permission_query_conditions_for_communication` |  |
| Contact | `frappe.contacts.address_and_contact.get_permission_query_conditions_for_contact` |  |
| Custom Sidebar | `frappe.desk.doctype.custom_sidebar.custom_sidebar.get_permission_query_conditions` |  |
| Dashboard | `frappe.desk.doctype.dashboard.dashboard.get_permission_query_conditions` |  |
| Dashboard Chart | `frappe.desk.doctype.dashboard_chart.dashboard_chart.get_permission_query_conditions` |  |
| Dashboard Settings | `frappe.desk.doctype.dashboard_settings.dashboard_settings.get_permission_query_conditions` |  |
| Dock | `frappe.desk.doctype.dock.dock.get_permission_query_conditions` |  |
| Document Follow | `frappe.email.doctype.document_follow.document_follow.get_permission_query_conditions` |  |
| Event | `frappe.desk.doctype.event.event.get_permission_query_conditions` |  |
| File | `frappe.core.doctype.file.file.get_permission_query_conditions` |  |
| Flow Agent | `frappe.flow.permissions.role_query_conditions` |  |
| Flow Agent Memory | `frappe.flow.permissions.memory_query_conditions` |  |
| Flow Model | `frappe.flow.permissions.role_query_conditions` |  |
| Flow Run | `frappe.flow.permissions.session_query_conditions` |  |
| Flow Session | `frappe.flow.permissions.session_query_conditions` |  |
| Flow Skill | `frappe.flow.permissions.skill_query_conditions` |  |
| Kanban Board | `frappe.desk.doctype.kanban_board.kanban_board.get_permission_query_conditions` |  |
| Note | `frappe.desk.doctype.note.note.get_permission_query_conditions` |  |
| Notification Log | `frappe.desk.doctype.notification_log.notification_log.get_permission_query_conditions` |  |
| Notification Settings | `frappe.desk.doctype.notification_settings.notification_settings.get_permission_query_conditions` |  |
| Number Card | `frappe.desk.doctype.number_card.number_card.get_permission_query_conditions` |  |
| Prepared Report | `frappe.core.doctype.prepared_report.prepared_report.get_permission_query_condition` |  |
| Tag Link | `frappe.desk.doctype.tag_link.tag_link.get_permission_query_conditions` |  |
| ToDo | `frappe.desk.doctype.todo.todo.get_permission_query_conditions` |  |
| User | `frappe.core.doctype.user.user.get_permission_query_conditions` |  |
| User Invitation | `frappe.core.doctype.user_invitation.user_invitation.get_permission_query_conditions` |  |
| Workflow Action | `frappe.workflow.doctype.workflow_action.workflow_action.get_permission_query_conditions` | F-PERM-FLOW |
| Workspace | `frappe.desk.doctype.workspace.workspace.get_permission_query_conditions` |  |

