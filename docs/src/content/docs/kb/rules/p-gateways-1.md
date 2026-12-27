---
title: "P-GATEWAYS: rules 001 to 134"
description: "Rule catalogue for Payment gateway integrations, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Payment gateway integrations](/kb/payments/p-gateways/). Source: `frappe/payments` at `ab836837e5dd`.

<a id="p-gateways-001"></a>

### P-GATEWAYS-001 · Braintree Settings record

`data-model` · trigger `validate` · applies to Braintree Settings · confidence high

A Braintree Settings record is named from its mandatory `gateway_name`, allows quick entry (`quick_entry`) and is neither submittable nor a single record, so several gateway accounts can exist. `merchant_id` and `public_key` are mandatory text, `private_key` is a mandatory password, `use_sandbox` is a check with no declared default and `header_img` is an image. Changes are not tracked, and `gateway_name` carries an options value of Company that names no link because the field is plain data.

**Evidence** [braintree_settings.json L16–46](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L16-L46) `<module>`; [braintree_settings.json L76–225](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L76-L225) `<module>`; [braintree_settings.json L6–6](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L6-L6) `<module>`; [braintree_settings.json L265–265](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L265-L265) `<module>`; [braintree_settings.json L233–233](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L233-L233) `<module>`; [braintree_settings.json L234–234](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L234-L234) `<module>`; [braintree_settings.py L16–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L16-L16) `<module>`; [braintree_settings.json L22–52](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L22-L52) `<module>`

---

<a id="p-gateways-002"></a>

### P-GATEWAYS-002 · Braintree Settings permissions

`permission` · trigger `validate` · applies to Braintree Settings · confidence high

Only System Manager is listed for Braintree Settings, with create, read, write, delete, share, print and email rights.

**Evidence** [braintree_settings.json L243–264](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.json#L243-L264) `<module>`; [braintree_settings.py L16–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L16-L16) `<module>`

---

<a id="p-gateways-003"></a>

### P-GATEWAYS-003 · GoCardless Mandate record

`data-model` · trigger `validate` · applies to GoCardless Mandate · confidence high

A GoCardless Mandate is named from its `mandate` identifier, which is mandatory, unique and read-only. `gocardless_customer` is mandatory and read-only. `disabled` defaults to 0 and is editable. Changes are tracked (`track_changes`). The record type also allows quick entry (`quick_entry`). The `customer` link that the mandate lookup uses is not part of this definition; it is added as a custom field, described by [P-GATEWAYS-271](/kb/rules/p-gateways-3/#p-gateways-271).

**Evidence** [gocardless_mandate.json L14–35](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.json#L14-L35) `<module>`; [gocardless_mandate.json L3–3](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.json#L3-L3) `<module>`; [gocardless_mandate.json L62–62](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.json#L62-L62) `<module>`; [gocardless_mandate.py L8–8](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.py#L8-L8) `<module>`; [gocardless_mandate.json L1–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.json#L1-L63) `<module>`

---

<a id="p-gateways-004"></a>

### P-GATEWAYS-004 · GoCardless Mandate permissions

`permission` · trigger `validate` · applies to GoCardless Mandate · confidence high

Only System Manager is listed for GoCardless Mandate, with create, read, write, delete, report, export, share, print and email rights.

**Evidence** [gocardless_mandate.json L44–57](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.json#L44-L57) `<module>`; [gocardless_mandate.py L8–8](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_mandate/gocardless_mandate.py#L8-L8) `<module>`

---

<a id="p-gateways-005"></a>

### P-GATEWAYS-005 · GoCardless Settings record

`data-model` · trigger `validate` · applies to GoCardless Settings · confidence high

A GoCardless Settings record is named from its mandatory, unique `gateway_name`, with changes tracked. `access_token` is mandatory and stored as plain data, not as a password field. `webhooks_secret` is optional plain data, `use_sandbox` defaults to 0 and `header_img` is an image.

**Porting notes**

- The access token and webhook secret are not held in encrypted password fields.

**Evidence** [gocardless_settings.json L17–51](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.json#L17-L51) `<module>`; [gocardless_settings.json L3–3](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.json#L3-L3) `<module>`; [gocardless_settings.json L77–77](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.json#L77-L77) `<module>`; [gocardless_settings.py L15–15](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L15-L15) `<module>`

---

<a id="p-gateways-006"></a>

### P-GATEWAYS-006 · GoCardless Settings permissions

`permission` · trigger `validate` · applies to GoCardless Settings · confidence high

Only System Manager is listed for GoCardless Settings, with create, read, write, delete, report, export, share, print and email rights.

**Evidence** [gocardless_settings.json L60–73](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.json#L60-L73) `<module>`; [gocardless_settings.py L15–15](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L15-L15) `<module>`

---

<a id="p-gateways-007"></a>

### P-GATEWAYS-007 · Mpesa Settings credentials

`data-model` · trigger `validate` · applies to Mpesa Settings · confidence high

An Mpesa Settings record is named from its mandatory, unique `payment_gateway_name`, with changes tracked. `consumer_key` and `till_number` are mandatory data, `consumer_secret` and `online_passkey` are mandatory passwords, and `initiator_name` and `security_credential` are optional.

**Evidence** [mpesa_settings.json L24–77](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L24-L77) `<module>`; [mpesa_settings.json L3–3](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L3-L3) `<module>`; [mpesa_settings.json L153–153](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L153-L153) `<module>`; [mpesa_settings.py L22–22](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L22-L22) `<module>`

---

<a id="p-gateways-008"></a>

### P-GATEWAYS-008 · Mpesa Settings environment, shortcode and limit

`data-model` · trigger `validate` · applies to Mpesa Settings · confidence high

`sandbox` defaults to 0. `business_shortcode` is shown and mandatory only when `sandbox` is 0, that is for live use. `transaction_limit` is a non-negative number defaulting to 150000. `account_balance` is a hidden, read-only long text and `get_account_balance` is a button.

**Evidence** [mpesa_settings.json L52–57](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L52-L57) `<module>`; [mpesa_settings.json L78–103](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L78-L103) `<module>`; [mpesa_settings.py L22–22](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L22-L22) `<module>`

---

<a id="p-gateways-009"></a>

### P-GATEWAYS-009 · Mpesa Settings permissions

`permission` · trigger `validate` · applies to Mpesa Settings · confidence high

System Manager, Accounts Manager and Accounts User may each create, read, write, delete, report, export, share, print and email Mpesa Settings.

**Evidence** [mpesa_settings.json L112–149](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.json#L112-L149) `<module>`; [mpesa_settings.py L22–22](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L22-L22) `<module>`

---

<a id="p-gateways-010"></a>

### P-GATEWAYS-010 · PayPal Settings record

`data-model` · trigger `validate` · applies to PayPal Settings · confidence high

PayPal Settings is a single settings record with changes tracked, flagged `in_create` and `read_only` at document type level. `api_username` (data), `api_password` (password) and `signature` (data) are mandatory. `paypal_sandbox` marks use of the sandbox API. An optional `redirect_to` field is declared, described as a transaction completion page, but the code never reads it from the settings record: the redirect address comes from the request data or from what the reference document method returns.

**Evidence** [paypal_settings.json L13–154](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L13-L154) `<module>`; [paypal_settings.json L163–163](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L163-L163) `<module>`; [paypal_settings.json L160–160](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L160-L160) `<module>`; [paypal_settings.json L196–196](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L196-L196) `<module>`; [paypal_settings.json L200–200](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L200-L200) `<module>`; [paypal_settings.py L81–81](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L81-L81) `<module>`; [paypal_settings.py L248–256](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L248-L256) `setup_redirect`; [paypal_settings.py L333–337](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L333-L337) `confirm_payment`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="p-gateways-011"></a>

### P-GATEWAYS-011 · PayPal Settings permissions

`permission` · trigger `validate` · applies to PayPal Settings · confidence high

Only System Manager is listed for PayPal Settings, with create, read, write, delete, share, print, email and export rights.

**Evidence** [paypal_settings.json L172–194](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.json#L172-L194) `<module>`; [paypal_settings.py L81–81](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L81-L81) `<module>`

---

<a id="p-gateways-012"></a>

### P-GATEWAYS-012 · Payment Gateway record

`data-model` · trigger `validate` · applies to Payment Gateway · confidence high

A Payment Gateway record is named from its mandatory, unique `gateway` value and allows quick entry. `gateway_settings` is a link to a document type and `gateway_controller` a dynamic link to a record of that type; together they say which settings record drives the gateway, and both are optional. Changes are not tracked.

**Evidence** [payment_gateway.json L14–33](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.json#L14-L33) `<module>`; [payment_gateway.json L3–3](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.json#L3-L3) `<module>`; [payment_gateway.json L51–51](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.json#L51-L51) `<module>`; [payment_gateway.py L7–7](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.py#L7-L7) `<module>`

---

<a id="p-gateways-013"></a>

### P-GATEWAYS-013 · Payment Gateway permissions

`permission` · trigger `validate` · applies to Payment Gateway · confidence high

Only System Manager is listed for Payment Gateway, with create, read, write and delete rights.

**Evidence** [payment_gateway.json L42–50](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.json#L42-L50) `<module>`; [payment_gateway.py L7–7](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payments/doctype/payment_gateway/payment_gateway.py#L7-L7) `<module>`

---

<a id="p-gateways-014"></a>

### P-GATEWAYS-014 · Paymob Settings credentials

`data-model` · trigger `validate` · applies to Paymob Settings · confidence high

Paymob Settings is a single settings record that may be renamed (`allow_rename`). `api_key`, `public_key`, `hmac` and `secret_key` are mandatory passwords; `token` is an optional password.

**Evidence** [paymob_settings.json L28–64](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L28-L64) `<module>`; [paymob_settings.json L101–101](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L101-L101) `<module>`; [paymob_settings.json L3–3](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L3-L3) `<module>`; [paymob_settings.py L19–19](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L19-L19) `<module>`

---

<a id="p-gateways-015"></a>

### P-GATEWAYS-015 · Paymob Settings payment configuration

`data-model` · trigger `validate` · applies to Paymob Settings · confidence high

`iframe` (data) and `payment_integration` (whole number) are mandatory. `expires_in` is an optional date-time and An optional `redirect_to` field is declared as a completion page, but the code never reads it from the settings record: the success redirect uses the `redirect_to` in the Integration Request data, or what the reference document method returns.

**Evidence** [paymob_settings.json L70–97](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L70-L97) `<module>`; [paymob_settings.py L19–19](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L19-L19) `<module>`; [paymob_settings.py L249–266](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L249-L266) `handle_payment_success`

---

<a id="p-gateways-016"></a>

### P-GATEWAYS-016 · Paymob Settings permissions

`permission` · trigger `validate` · applies to Paymob Settings · confidence high

System Manager, Accounts Manager and Accounts User may each create, read, write, delete, share, print and email Paymob Settings.

**Evidence** [paymob_settings.json L108–139](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L108-L139) `<module>`; [paymob_settings.py L19–19](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L19-L19) `<module>`

---

<a id="p-gateways-017"></a>

### P-GATEWAYS-017 · Paytm Settings record

`data-model` · trigger `validate` · applies to Paytm Settings · confidence high

Paytm Settings is a single settings record with changes tracked. `merchant_id` (data) and `merchant_key` (password) are mandatory and `staging` defaults to 0. `website` and `industry_type_id` are shown and mandatory only when `staging` is off.

**Evidence** [paytm_settings.json L16–65](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.json#L16-L65) `<module>`; [paytm_settings.json L67–67](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.json#L67-L67) `<module>`; [paytm_settings.json L88–88](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.json#L88-L88) `<module>`; [paytm_settings.py L26–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L26-L26) `<module>`

---

<a id="p-gateways-018"></a>

### P-GATEWAYS-018 · Paytm Settings permissions

`permission` · trigger `validate` · applies to Paytm Settings · confidence high

Only System Manager is listed for Paytm Settings, with create, read, write, delete, share, print and email rights.

**Evidence** [paytm_settings.json L74–85](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.json#L74-L85) `<module>`; [paytm_settings.py L26–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L26-L26) `<module>`

---

<a id="p-gateways-019"></a>

### P-GATEWAYS-019 · Razorpay Settings record

`data-model` · trigger `validate` · applies to Razorpay Settings · confidence high

Razorpay Settings is a single settings record with changes tracked, flagged `in_create` and `read_only` at document type level. `api_key` (data) and `api_secret` (password) are mandatory, and an optional `redirect_to` field is declared as a completion page. The code never reads that field from the settings record: the redirect uses the `redirect_to` in the request data, or what the reference document method returns.

**Evidence** [razorpay_settings.json L13–97](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L13-L97) `<module>`; [razorpay_settings.json L106–106](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L106-L106) `<module>`; [razorpay_settings.json L103–103](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L103-L103) `<module>`; [razorpay_settings.json L139–139](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L139-L139) `<module>`; [razorpay_settings.json L143–143](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L143-L143) `<module>`; [razorpay_settings.py L81–81](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L81-L81) `<module>`; [razorpay_settings.py L429–444](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L429-L444) `RazorpaySettings.authorize_payment`

---

<a id="p-gateways-020"></a>

### P-GATEWAYS-020 · Razorpay Settings permissions

`permission` · trigger `validate` · applies to Razorpay Settings · confidence high

Only System Manager is listed for Razorpay Settings, with create, read, write, delete, share, print, email and export rights.

**Evidence** [razorpay_settings.json L115–137](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L115-L137) `<module>`; [razorpay_settings.py L81–81](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L81-L81) `<module>`

---

<a id="p-gateways-021"></a>

### P-GATEWAYS-021 · Stripe Settings record

`data-model` · trigger `validate` · applies to Stripe Settings · confidence high

A Stripe Settings record is named from its mandatory `gateway_name` and allows quick entry; it is not a single record, so several accounts can exist. `publishable_key` (data) and `secret_key` (password) are mandatory. `header_img` is an image and `redirect_url` an optional address. Changes are not tracked.

**Evidence** [stripe_settings.json L16–79](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L16-L79) `<module>`; [stripe_settings.json L111–142](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L111-L142) `<module>`; [stripe_settings.json L174–205](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L174-L205) `<module>`; [stripe_settings.json L237–268](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L237-L268) `<module>`; [stripe_settings.json L6–6](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L6-L6) `<module>`; [stripe_settings.json L307–307](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L307-L307) `<module>`; [stripe_settings.json L277–277](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L277-L277) `<module>`; [stripe_settings.py L34–34](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L34-L34) `<module>`

---

<a id="p-gateways-022"></a>

### P-GATEWAYS-022 · Stripe Settings permissions

`permission` · trigger `validate` · applies to Stripe Settings · confidence high

Only System Manager is listed for Stripe Settings, with create, read, write, delete, share, print and email rights.

**Evidence** [stripe_settings.json L286–306](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.json#L286-L306) `<module>`; [stripe_settings.py L34–34](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L34-L34) `<module>`

---

<a id="p-gateways-023"></a>

### P-GATEWAYS-023 · Braintree supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to Braintree Settings · confidence high

The fixed list of transaction currencies (`supported_currencies`) for Braintree consists of: AED, AMD, AOA, ARS, AUD, AWG, AZN, BAM, BBD, BDT, BGN, BIF, BMD, BND, BOB, BRL, BSD, BWP, BYN, BZD, CAD, CHF, CLP, CNY, COP, CRC, CVE, CZK, DJF, DKK, DOP, DZD, EGP, ETB, EUR, FJD, FKP, GBP, GEL, GHS, GIP, GMD, GNF, GTQ, GYD, HKD, HNL, HRK, HTG, HUF, IDR, ILS, INR, ISK, JMD, JPY, KES, KGS, KHR, KMF, KRW, KYD, KZT, LAK, LBP, LKR, LRD, LSL, LTL, MAD, MDL, MKD, MNT, MOP, MUR, MVR, MWK, MXN, MYR, MZN, NAD, NGN, NIO, NOK, NPR, NZD, PAB, PEN, PGK, PHP, PKR, PLN, PYG, QAR, RON, RSD, RUB, RWF, SAR, SBD, SCR, SEK, SGD, SHP, SLL, SOS, SRD, STD, SVC, SYP, SZL, THB, TJS, TOP, TRY, TTD, TWD, TZS, UAH, UGX, USD, UYU, UZS, VEF, VND, VUV, WST, XAF, XCD, XOF, XPF, YER, ZAR, ZMK, ZWD. The list is held in code and cannot be changed by configuration.

**Edge cases**

- How a currency outside the list is refused is described by the currency validation rule of this gateway.

**Evidence** [braintree_settings.py L17–153](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L17-L153) `<module>`

---

<a id="p-gateways-024"></a>

### P-GATEWAYS-024 · PayPal supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to PayPal Settings · confidence high

The fixed list of transaction currencies (`supported_currencies`) for PayPal consists of: AUD, BRL, CAD, CZK, DKK, EUR, HKD, HUF, ILS, JPY, MYR, MXN, TWD, NZD, NOK, PHP, PLN, GBP, RUB, SGD, SEK, CHF, THB, TRY, USD. The list is held in code and cannot be changed by configuration.

**Edge cases**

- How a currency outside the list is refused is described by the currency validation rule of this gateway.

**Evidence** [paypal_settings.py L82–108](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L82-L108) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-025"></a>

### P-GATEWAYS-025 · Razorpay supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to Razorpay Settings · confidence high

The fixed list of transaction currencies (`supported_currencies`) for Razorpay consists of: AED, ALL, AMD, ARS, AUD, AWG, AZN, BAM, BBD, BDT, BGN, BHD, BIF, BMD, BND, BOB, BRL, BSD, BTN, BWP, BZD, CAD, CHF, CLP, CNY, COP, CRC, CUP, CVE, CZK, DJF, DKK, DOP, DZD, EGP, ETB, EUR, FJD, GBP, GHS, GIP, GMD, GNF, GTQ, GYD, HKD, HNL, HRK, HTG, HUF, IDR, ILS, INR, IQD, ISK, JMD, JOD, JPY, KES, KGS, KHR, KMF, KRW, KWD, KYD, KZT, LAK, LKR, LRD, LSL, MAD, MDL, MGA, MKD, MMK, MNT, MOP, MUR, MVR, MWK, MXN, MYR, MZN, NAD, NGN, NIO, NOK, NPR, NZD, OMR, PEN, PGK, PHP, PKR, PLN, PYG, QAR, RON, RSD, RUB, RWF, SAR, SCR, SEK, SGD, SLL, SOS, SSP, SVC, SZL, THB, TND, TRY, TTD, TWD, TZS, UAH, UGX, USD, UYU, UZS, VND, VUV, XAF, XCD, XOF, XPF, YER, ZAR, ZMW. The list is held in code and cannot be changed by configuration.

**Edge cases**

- How a currency outside the list is refused is described by the currency validation rule of this gateway.

**Evidence** [razorpay_settings.py L82–213](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L82-L213) `<module>`

---

<a id="p-gateways-026"></a>

### P-GATEWAYS-026 · Stripe supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to Stripe Settings · confidence high

The fixed list of transaction currencies (`supported_currencies`) for Stripe consists of: AED, ALL, ANG, ARS, AUD, AWG, BBD, BDT, BIF, BMD, BND, BOB, BRL, BSD, BWP, BZD, CAD, CHF, CLP, CNY, COP, CRC, CVE, CZK, DJF, DKK, DOP, DZD, EGP, ETB, EUR, FJD, FKP, GBP, GIP, GMD, GNF, GTQ, GYD, HKD, HNL, HRK, HTG, HUF, IDR, ILS, INR, ISK, JMD, JPY, KES, KHR, KMF, KRW, KYD, KZT, LAK, LBP, LKR, LRD, MAD, MDL, MNT, MOP, MRO, MUR, MVR, MWK, MXN, MYR, NAD, NGN, NIO, NOK, NPR, NZD, PAB, PEN, PGK, PHP, PKR, PLN, PYG, QAR, RUB, SAR, SBD, SCR, SEK, SGD, SHP, SLL, SOS, STD, SVC, SZL, THB, TOP, TTD, TWD, TZS, UAH, UGX, USD, UYU, UZS, VND, VUV, WST, XAF, XOF, XPF, YER, ZAR. The list is held in code and cannot be changed by configuration.

**Edge cases**

- How a currency outside the list is refused is described by the currency validation rule of this gateway.

**Evidence** [stripe_settings.py L35–150](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L35-L150) `<module>`

---

<a id="p-gateways-027"></a>

### P-GATEWAYS-027 · GoCardless supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to GoCardless Settings · confidence high

The only transaction currencies (`supported_currencies`) for GoCardless are EUR, DKK, GBP, SEK, AUD, NZD, CAD, USD. The list is held in code and is not configurable.

**Evidence** [gocardless_settings.py L16–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L16-L16) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-028"></a>

### P-GATEWAYS-028 · Mpesa supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to Mpesa Settings · confidence high

The only transaction currencies (`supported_currencies`) for Mpesa are KES. The list is held in code and is not configurable.

**Evidence** [mpesa_settings.py L23–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L23-L23) `<module>`

---

<a id="p-gateways-029"></a>

### P-GATEWAYS-029 · Paytm supported currencies

`validation` · trigger `called-by:validate_transaction_currency` · applies to Paytm Settings · India-specific · confidence high

The only transaction currencies (`supported_currencies`) for Paytm are INR. The list is held in code and is not configurable.

**Evidence** [paytm_settings.py L27–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L27-L27) `<module>`

---

<a id="p-gateways-030"></a>

### P-GATEWAYS-030 · Stripe minimum charge per currency

`validation` · trigger `called-by:validate_minimum_transaction_amount` · applies to Stripe Settings · confidence high

Stripe has a minimum charge amount per currency: JPY 50, MXN 10, DKK 2.50, HKD 4.00, NOK 3.00, SEK 3.00, USD 0.50, AUD 0.50, BRL 0.50, CAD 0.50, CHF 0.50, EUR 0.50, GBP 0.30, NZD 0.50 and SGD 0.50. The table (`currency_wise_minimum_charge_amount`) is exposed read-only on the settings class; currencies not in it have no entry.

**Evidence** [stripe_settings.py L15–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L15-L31) `<module>`; [stripe_settings.py L152–152](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L152-L152) `<module>`

---

<a id="p-gateways-031"></a>

### P-GATEWAYS-031 · App installation and removal hooks

`automation` · trigger `called-by:app install and uninstall` · applies to Web Form · confidence high

Before the app is installed a pre-install step runs, after installation the custom fields are created, and before uninstall they are deleted.

**Evidence** [hooks.py L66–72](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L66-L72) `<module>`

---

<a id="p-gateways-032"></a>

### P-GATEWAYS-032 · Web Form is extended for payments

`automation` · trigger `all Web Form events` · applies to Web Form · confidence high

The application extends the Web Form document type with the payment behaviour of `PaymentWebForm`, and replaces the public web form submission method (`web_form.accept`) with its own.

**Evidence** [hooks.py L97–97](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L97-L97) `<module>`; [hooks.py L126–128](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L126-L128) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-034"></a>

### P-GATEWAYS-034 · PayPal callback address prefix

`integration` · trigger `called-by:PayPal callbacks` · applies to PayPal Settings · confidence high

PayPal callback methods are addressed under a fixed API path (`api_path`) that points at the PayPal settings module under `/api/method/`.

**Evidence** [paypal_settings.py L78–78](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L78-L78) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-035"></a>

### P-GATEWAYS-035 · PayPal integration contract

`integration` · trigger `called-by:reference documents` · applies to PayPal Settings · confidence medium

The reference document implements `on_payment_authorized`, which receives the payment status; for PayPal the documented values are Completed, Cancelled or Failed. Payment details passed to `get_payment_url` include amount, title, description, reference document type and name, payer email and name, order id, currency, gateway and optional subscription details (plan, start date, billing period of Day, Week, SemiMonth, Month or Year, billing frequency, customer notification and upfront amount).

**Edge cases**

- This is documentation text in the module; the behaviour itself is in the functions.

**Evidence** [paypal_settings.py L18–57](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L18-L57) `<module>`

---

<a id="p-gateways-036"></a>

### P-GATEWAYS-036 · Razorpay integration contract

`integration` · trigger `called-by:reference documents` · applies to Razorpay Settings · confidence medium

The reference document implements `on_payment_authorized`; the documented Razorpay status is Authorized. Subscription details use a billing period of Day, Week, Month or Year with a billing frequency, customer notification flag and upfront amount.

**Edge cases**

- The documented status is only Authorized; the statuses the code actually passes are stated by the Razorpay authorization rule.

**Evidence** [razorpay_settings.py L18–58](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L18-L58) `<module>`

---

<a id="p-gateways-037"></a>

### P-GATEWAYS-037 · Paymob service addresses

`integration` · trigger `called-by:Paymob API calls` · applies to Paymob Settings · confidence high

The Paymob base address is https://accept.paymob.com/. Relative paths are defined for authentication, order creation and inquiry, delivery tracking and airway bill, payment key, payment, capture, refund, void, transaction retrieval (single and paged), loyalty checkout, the iframe page (with `iframe_id` and `payment_token`) and the intention endpoint v1/intention/.

**Evidence** [paymob_urls.py L6–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/paymob_urls.py#L6-L31) `<module>`

---

<a id="p-gateways-039"></a>

### P-GATEWAYS-039 · Paymob request outcome codes

`integration` · trigger `called-by:AcceptConnection` · applies to Paymob Settings · confidence high

Paymob requests report an internal outcome code: 10 for success, 20 for a response that cannot be read as JSON, 21 for a request failure, 22 for a status code outside the success range and 23 for any other error, each with a fixed message.

**Evidence** [response_codes.py L2–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/response_codes.py#L2-L16) `<module>`

---

<a id="p-gateways-040"></a>

### P-GATEWAYS-040 · Paymob response envelope

`data-model` · trigger `called-by:AcceptConnection` · applies to Paymob Settings · confidence high

A Paymob call result carries a message, optional data, a status code and an error text; only the message has to be given.

**Evidence** [response_feedback_dataclass.py L5–10](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/response_feedback_dataclass.py#L5-L10) `<module>`

---

<a id="p-gateways-043"></a>

### P-GATEWAYS-043 · Gocardless Confirmation page required parameters

`validation` · trigger `called-by:page context` · applies to Payment page · confidence high

The Gocardless Confirmation page lists the query parameters it expects (`expected_keys`): `redirect_flow_id`, `reference_doctype`, `reference_docname`. The page is marked not to be cached (`no_cache`); how a missing parameter is handled is described by the page context rule.

**Evidence** [gocardless_confirmation.py L12–12](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L12-L12) `<module>`; [gocardless_confirmation.py L14–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L14-L14) `<module>`

---

<a id="p-gateways-046"></a>

### P-GATEWAYS-046 · Payment success page is not cached

`integration` · trigger `called-by:page load` · applies to Payment page · confidence high

The payment success page is marked not to be cached (`no_cache`).

**Evidence** [payment_success.py L6–6](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_success.py#L6-L6) `<module>`

---

<a id="p-gateways-047"></a>

### P-GATEWAYS-047 · Mpesa account balance button checks

`validation` · trigger `client` · applies to Mpesa Settings · confidence high

Pressing `get_account_balance` is refused in the browser only when both `initiator_name` and `security_credential` are empty; having either one is enough. Otherwise the server method `get_account_balance_info` is called on the document.

**Refused when**

- Both the initiator name and the security credential are empty; the user is told to set them.

**Porting notes**

- The check asks for either value although the message names both; no equivalent check is in this script for the server call itself.

**Evidence** [mpesa_settings.js L16–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.js#L16-L26) `<module>`

---

<a id="p-gateways-048"></a>

### P-GATEWAYS-048 · Mpesa balance dashboard

`report` · trigger `client` · applies to Mpesa Settings · confidence high

After the form renders and whenever the realtime event `refresh_mpesa_dashboard` arrives (which first reloads the record), a stored `account_balance`, read as JSON, is shown as a dashboard section rendered from the `account_balance` template, replacing any earlier custom section. Nothing is shown when the field is empty.

**Edge cases**

- The realtime listener is registered again on every form refresh.
- The form refresh only registers the listener; the first display comes from the after-render event (`onload_post_render`).

**Evidence** [mpesa_settings.js L4–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.js#L4-L14) `<module>`; [mpesa_settings.js L28–37](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.js#L28-L37) `<module>`; [mpesa_settings.js L4–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.js#L4-L14) `<module>`

---

<a id="p-gateways-049"></a>

### P-GATEWAYS-049 · Paymob Get Access Token button

`integration` · trigger `client` · applies to Paymob Settings · confidence high

The form offers a Get Access Token button that calls `refresh_access_token` with the screen frozen. When the call succeeds with a value, that value is put into the `token` field and an alert confirms it; the script does not save the form itself.

**Evidence** [paymob_settings.js L4–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.js#L4-L27) `<module>`

---

<a id="p-gateways-050"></a>

### P-GATEWAYS-050 · Paytm settings help link

`integration` · trigger `client` · applies to Paytm Settings · confidence high

The Paytm Settings form shows a headline linking to external documentation about the Paytm integration.

**Evidence** [paytm_settings.js L4–12](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.js#L4-L12) `<module>`

---

<a id="p-gateways-051"></a>

### P-GATEWAYS-051 · Razorpay Clear button

`state` · trigger `client` · applies to Razorpay Settings · confidence high

The Razorpay Settings form has a Clear button that calls the document method `clear` and then refreshes the form.

**Evidence** [razorpay_settings.js L5–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.js#L5-L14) `<module>`

---

<a id="p-gateways-052"></a>

### P-GATEWAYS-052 · Razorpay checkout library sequence

`integration` · trigger `client` · applies to Razorpay Settings · confidence high

After loading the Razorpay checkout script, the browser class `frappe.checkout.razorpay` takes the caller options and on `init` runs in order: fetch the key (`get_api_key`), create the order (`get_order` with the reference `doctype` and `docname`), prepare options, set the handler and open the modal. The caller `on_open` hook runs when the modal is ready.

**Edge cases**

- The class is defined only after the external checkout script has loaded.
- When the key call or the order call fails, its step is never resolved, so the later steps do not run and the modal does not open.

**Evidence** [razorpay.js L57–110](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L57-L110) `<module>`; [razorpay.js L73–80](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L73-L80) `<module>`; [razorpay.js L82–110](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L82-L110) `<module>`

---

<a id="p-gateways-053"></a>

### P-GATEWAYS-053 · Razorpay checkout options

`defaulting` · trigger `client` · applies to Razorpay Settings · confidence high

The checkout options take the key, the order `amount_due` as amount, the order currency and `order_id`, and the caller name, description, image, prefill, theme and modal settings.

**Evidence** [razorpay.js L136–148](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L136-L148) `<module>`

---

<a id="p-gateways-054"></a>

### P-GATEWAYS-054 · Razorpay checkout result handling

`integration` · trigger `client` · applies to Razorpay Settings, Integration Request · confidence high

If the checkout response carries an error, `order_payment_failure` is called with the integration request and the whole response and then the caller `on_fail` hook runs. Otherwise, if it carries `razorpay_payment_id`, `order_payment_success` is called with the integration request, the payment id, order id and signature, then `on_success` runs. A response with neither does nothing.

**Edge cases**

- The success and failure hooks run without waiting for the server calls to finish.

**Evidence** [razorpay.js L112–134](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L112-L134) `<module>`; [razorpay.js L151–161](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L151-L161) `<module>`

---

<a id="p-gateways-055"></a>

### P-GATEWAYS-055 · Razorpay checkout page

`integration` · trigger `client` · applies to Payment page · confidence high

The Razorpay checkout page opens the modal as soon as it loads. The amount sent is the page amount times 100 (smallest currency unit) truncated to a whole number with `cint`, together with key, currency, title, description, `subscription_id`, `order_id`, payer name and email, and all page query parameters as `notes`. The handler passes the checkout response, these options, the reference document and the `token` to the confirmation step.

**Porting notes**

- The amount and currency come from the page parameters in the browser.
- Truncation after floating point multiplication can lose one minor unit.

**Formula**

cint(amount * 100)

**Evidence** [razorpay_checkout.js L1–22](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/razorpay_checkout.js#L1-L22) `<module>`

---

<a id="p-gateways-056"></a>

### P-GATEWAYS-056 · Razorpay page payment confirmation

`integration` · trigger `client` · applies to Payment page · confidence high

After the modal succeeds the page shows a confirming state and calls `make_payment` with the `razorpay_payment_id`, the checkout options, the reference document and the `token`. When the reply status is 200, 401, 400 or 500 the browser goes to the returned `redirect_to`; any other reply does nothing.

**Evidence** [razorpay_checkout.js L29–52](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/razorpay_checkout.js#L29-L52) `<module>`

---

<a id="p-gateways-057"></a>

### P-GATEWAYS-057 · Braintree drop-in form

`integration` · trigger `client` · applies to Payment page · confidence high

The Braintree page builds the drop-in form with the server `client_token` and offers PayPal in vault flow. The submit button is enabled when a payment method can be requested and disabled when none can.

**Edge cases**

- An error from creating the drop-in form (`createErr`) is not checked.

**Evidence** [braintree_checkout.js L9–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/braintree_checkout.js#L9-L14) `<module>`; [braintree_checkout.js L46–51](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/braintree_checkout.js#L46-L51) `<module>`; [braintree_checkout.js L15–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/braintree_checkout.js#L15-L16) `<module>`

---

<a id="p-gateways-058"></a>

### P-GATEWAYS-058 · Braintree payment submission

`integration` · trigger `client` · applies to Payment page · confidence high

On submit the page requests the payment method; on error it only logs it. Otherwise it calls `make_payment` with the `payload_nonce`, the page parameters and the reference document. When the reply status is Completed or Error the browser goes to `redirect_to`; other replies do nothing.

**Evidence** [braintree_checkout.js L16–41](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/braintree_checkout.js#L16-L41) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-059"></a>

### P-GATEWAYS-059 · GoCardless checkout page

`integration` · trigger `client` · applies to Payment page, GoCardless Mandate · confidence high

On load the page calls `check_mandate` with the page parameters and reference document, and goes to the returned `redirect_to` when there is a reply.

**Evidence** [gocardless_checkout.js L6–21](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/gocardless_checkout.js#L6-L21) `<module>`

---

<a id="p-gateways-060"></a>

### P-GATEWAYS-060 · GoCardless confirmation page

`integration` · trigger `client` · applies to Payment page, GoCardless Mandate · confidence high

On return from GoCardless the page immediately calls `confirm_payment` with the `redirect_flow_id` and the reference document, and goes to the returned `redirect_to` when there is a reply.

**Evidence** [gocardless_confirmation.js L2–21](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/gocardless_confirmation.js#L2-L21) `<module>`

---

<a id="p-gateways-061"></a>

### P-GATEWAYS-061 · Stripe card entry

`integration` · trigger `client` · applies to Payment page · confidence high

The Stripe page creates a card element with the `publishable_key` and with the postal code hidden, shows card errors while the user types, and on the submit button creates a card token carrying the cardholder name and email.

**Evidence** [stripe_checkout.js L1–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/stripe_checkout.js#L1-L27) `<module>`; [stripe_checkout.js L68–86](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/stripe_checkout.js#L68-L86) `<module>`

---

<a id="p-gateways-062"></a>

### P-GATEWAYS-062 · Stripe payment submission

`integration` · trigger `client` · applies to Payment page · confidence high

When a token is obtained the submit button is disabled and `make_payment` is called with `stripe_token_id`, the page parameters, the reference document and `payment_gateway`. A Completed reply shows success, any other reply shows the error block; in both cases the browser goes to `redirect_to` after 2000 milliseconds. A tokenisation error is only displayed.

**Edge cases**

- The reply handler reads the status without checking that a reply message exists.
- The page data sent is the whole set of page query parameters, so amount and currency are those in the address.

**Evidence** [stripe_checkout.js L29–66](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/stripe_checkout.js#L29-L66) `<module>`; [stripe_checkout.js L38–60](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/includes/stripe_checkout.js#L38-L60) `<module>`

---

<a id="p-gateways-063"></a>

### P-GATEWAYS-063 · Manual account balance enquiry

`integration` · trigger `api:MpesaSettings.get_account_balance_info (document method, from the settings form)` · applies to Mpesa Settings · confidence high

The settings record requests its account balance. A random callback token is generated; the logged payload names the Mpesa Settings record, holds its attributes as `doc_details` and the token hash. The answer is recorded under its `ConversationID`. The callback token travels in the callback address and only its hash is stored.

**Refused when**

- The provider answers with a `requestId`, meaning an error; the request is logged under that identifier and the user is shown the provider error message.

**Open questions**

- Which record attributes end up in the logged `doc_details` depends on the framework object.

**Evidence** [mpesa_settings.py L84–95](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L84-L95) `MpesaSettings.get_account_balance_info`; [mpesa_settings.py L97–112](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L97-L112) `MpesaSettings.handle_api_response`; [mpesa_settings.py L266–281](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L266-L281) `get_account_balance`

---

<a id="p-gateways-064"></a>

### P-GATEWAYS-064 · Balance result callback checks

`permission` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.process_balance_info (guests allowed)` · applies to Integration Request · confidence high

The body `Result` must carry a `ConversationID` that is text. The Integration Request of that name is loaded and its callback token checked. A request already Completed is ignored; one that is Failed can be processed again. The token check runs before the status check, so a repeated callback without a valid token is refused rather than ignored.

**Refused when**

- The conversation identifier is not text; the callback is refused.
- The `token` in the callback address is missing, the stored hash is missing, or the two do not match; the callback is refused as an authentication failure.

**Evidence** [mpesa_settings.py L297–311](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L297-L311) `process_balance_info`; [mpesa_settings.py L231–238](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L231-L238) `validate_callback_token`

---

<a id="p-gateways-065"></a>

### P-GATEWAYS-065 · Paymob access token refresh

`integration` · trigger `api:PaymobSettings.refresh_access_token (settings form button); called-by:PaymobSettings.get_valid_token` · applies to Paymob Settings · confidence high

A new authentication token is obtained from Paymob, stored in `token`, `expires_in` is set to now plus 50 minutes, the record is saved ignoring permissions and the token is returned to the caller.

**Porting notes**

- As a whitelisted document method it returns the raw token to the client.

**Evidence** [paymob_settings.py L37–49](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L37-L49) `PaymobSettings.refresh_access_token`

---

<a id="p-gateways-067"></a>

### P-GATEWAYS-067 · Paymob credentials update method

`integration` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.update_paymob_settings` · applies to Paymob Settings · confidence high

A signed-in caller can set `api_key`, `secret_key`, `public_key`, `hmac`, `iframe` and `payment_integration` on Paymob Settings in one call. All six are overwritten with what was supplied, a missing argument clearing the field. The record is saved with the normal permission checks; a success text or, on any exception, a failure text is returned.

**Evidence** [paymob_settings.py L271–289](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L271-L289) `update_paymob_settings`

---

<a id="p-gateways-068"></a>

### P-GATEWAYS-068 · Paymob HMAC computation

`calculation` · trigger `called-by:HMACValidator._generate_processed_hmac` · applies to Paymob Settings · confidence high

The expected HMAC is the lower case hex HMAC SHA-512 of the message, keyed with the decrypted `hmac` secret of Paymob Settings.

**Evidence** [hmac_validator.py L25–44](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L25-L44) `HMACValidator._calculate_hmac`

---

<a id="p-gateways-069"></a>

### P-GATEWAYS-069 · Paymob HMAC message concatenation

`calculation` · trigger `called-by:HMAC field generators` · applies to Paymob Settings · confidence high

The message is the chosen field values joined in their listed order without separators. Booleans are written as lower case true or false, missing values as empty text and everything else as its text form. A field set that is not a dictionary gives an empty string.

**Evidence** [hmac_validator.py L46–67](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L46-L67) `HMACValidator._generate_processed_hmac`

---

<a id="p-gateways-070"></a>

### P-GATEWAYS-070 · Paymob HMAC decision by callback type

`permission` · trigger `called-by:callback` · applies to Paymob Settings · confidence high

A body that is not a dictionary is invalid. The `type` of the body selects the transaction (TRANSACTION), card token (TOKEN) or delivery status (DELIVERY_STATUS) computation; any other type is invalid. The result is valid only when the computed text equals the received HMAC exactly.

**Edge cases**

- When `obj` is missing or not a dictionary the computed text is empty, so a non-empty received value never matches.
- The comparison is an ordinary inequality test, not a constant-time comparison.

**Porting notes**

- The comparison is a plain string comparison, not a constant time one.

**Evidence** [hmac_validator.py L145–168](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L145-L168) `HMACValidator.is_valid`; [constants.py L1–4](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/constants.py#L1-L4) `AcceptCallbackTypes`; [hmac_validator.py L75–76](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L75-L76) `HMACValidator._generate_transaction_processed_hmac`

---

<a id="p-gateways-071"></a>

### P-GATEWAYS-071 · PayPal approval return authorizes the request

`state` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.get_express_checkout_details (guests allowed)` · applies to Integration Request · confidence high

The checkout details are fetched for the token. If unsuccessful, an error page quoting the correlation identifier is shown. Otherwise the request becomes Authorized with `payerid` and `payer_email` stored, and the browser is redirected to the next step. Errors are only logged. The next step is the recurring profile method when the stored data has `subscription_details`, and the one-time capture method otherwise. The recurring profile step receives the token and the payer identifier; the capture step receives the token only.

**Edge cases**

- The current request status is not checked.
- After an exception the payer gets no explicit response.

**Evidence** [paypal_settings.py L266–301](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L266-L301) `get_express_checkout_details`; [paypal_settings.py L427–433](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L427-L433) `get_redirect_uri`

---

<a id="p-gateways-072"></a>

### P-GATEWAYS-072 · PayPal one-time payment capture

`state` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.confirm_payment (guests allowed)` · applies to Integration Request, reference document · confidence high

DoExpressCheckoutPayment is sent with the stored `payerid`, amount, upper-cased currency and action SALE. On success the request becomes Completed with `transaction_id` and `correlation_id`, the reference document `on_payment_authorized` runs with Completed and the transaction is committed; the page is payment-success. Otherwise the page is payment-failed and the request is not changed. All exceptions are only logged. The reference method runs only when both `reference_doctype` and `reference_docname` are present. The browser is redirected with the stored or returned redirect address and the stored redirect message appended.

**Edge cases**

- An error in the reference method happens after the request was already saved as Completed.

**Porting notes**

- No guard prevents the same token from being confirmed again; the provider answer decides.

**Evidence** [paypal_settings.py L304–348](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L304-L348) `confirm_payment`; [paypal_settings.py L248–263](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L248-L263) `setup_redirect`

---

<a id="p-gateways-073"></a>

### P-GATEWAYS-073 · Changing a PayPal subscription cancels the old profile

`state` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.create_recurring_profile (guests allowed)` · applies to Integration Request · confidence high

When the stored data already has a `subscription_id`, the old recurring profile is cancelled before a new one is created. The change counts as an update when `addons` is also present.

**Refused when**

- PayPal does not report success for the cancellation and the first error code is not 11556, which means the old profile was already inactive; the change is stopped, and the refusal is only logged by the caller.

**Evidence** [paypal_settings.py L351–364](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L351-L364) `create_recurring_profile`; [paypal_settings.py L436–452](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L436-L452) `manage_recurring_payment_profile_status`; [paypal_settings.py L416–417](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L416-L417) `create_recurring_profile`

---

<a id="p-gateways-074"></a>

### P-GATEWAYS-074 · PayPal notification intake

`integration` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.ipn_handler (guests allowed)` · applies to Integration Request · confidence high

A valid notification is stored, with `payment_gateway` PayPal, as a Queued remote Integration Request described as Subscription Notification, committed, and processed in a long queue job with timeout 600 seconds. Invalid ones are ignored silently; other errors are logged.

**Evidence** [paypal_settings.py L455–486](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L455-L486) `ipn_handler`

---

<a id="p-gateways-075"></a>

### P-GATEWAYS-075 · Paytm return checksum verification

`permission` · trigger `api:payments.payment_gateways.doctype.paytm_settings.paytm_settings.verify_transaction (guests allowed)` · applies to Integration Request · India-specific · confidence high

The returned values are checked against `CHECKSUMHASH` with the merchant key. Only a valid checksum with `RESPCODE` 01 leads to a status enquiry for the `ORDERID`. Otherwise a failure page with HTTP status 401 is shown and the response logged; the Integration Request is not changed.

**Evidence** [paytm_settings.py L107–129](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L107-L129) `verify_transaction`

---

<a id="p-gateways-076"></a>

### P-GATEWAYS-076 · Clearing Razorpay keys

`state` · trigger `api:RazorpaySettings.clear (document method, settings form button); signed-in callers only` · applies to Razorpay Settings · confidence high

The clear action empties `api_key` and `api_secret`, sets an attribute named `redirect_url` to empty, and saves the record with the mandatory and credential checks skipped. The settings definition has no `redirect_url` field, so the stored `redirect_to` value is not cleared.

**Evidence** [razorpay_settings.py L502–507](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L502-L507) `RazorpaySettings.clear`; [razorpay_settings.json L75–97](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.json#L75-L97) `<module>`

---

<a id="p-gateways-078"></a>

### P-GATEWAYS-078 · Razorpay order from a reference document

`integration` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.get_order (guests allowed)` · applies to reference document · confidence high

The named document of any type is loaded and its `get_razorpay_order` method result returned. A document without that method is logged and refused.

**Refused when**

- The document type has no order method; the user is told the Razorpay order could not be created.

**Edge cases**

- The document is loaded before the guarded call, so a missing document fails with the framework error instead. Any attribute error raised inside the order method is reported with the same message. No permission check on the document is made here.

**Porting notes**

- No read permission check is made before loading the document.
- A guest can name any document type and record; the server side gives no allow-list.

**Evidence** [razorpay_settings.py L564–573](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L564-L573) `get_order`

---

<a id="p-gateways-079"></a>

### P-GATEWAYS-079 · Razorpay client-side success report

`state` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.order_payment_success (guests allowed)` · applies to Integration Request · confidence high

The submitted `params` are merged into the data of the named Integration Request without changing its status, and authorization then runs for it. The payment outcome is taken from Razorpay by the authorization step. The `params` value must be JSON text. The merge is written with the request current status, and the record is reloaded before authorization.

**Edge cases**

- No signature is verified here and the response of authorization is not returned.
- Errors are not caught here, so an unreadable `params` value or an unknown request name fails the call.

**Porting notes**

- A guest can write values into any Integration Request whose name is known.

**Evidence** [razorpay_settings.py L576–601](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L576-L601) `order_payment_success`

---

<a id="p-gateways-080"></a>

### P-GATEWAYS-080 · Razorpay client-side failure report

`integration` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.order_payment_failure (guests allowed)` · applies to Integration Request · confidence high

The failure parameters are logged and merged into the data of the named Integration Request; its status is unchanged.

**Edge cases**

- The raw parameters are logged before they are parsed, and the request name is not checked against the caller.

**Evidence** [razorpay_settings.py L604–615](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L604-L615) `order_payment_failure`

---

<a id="p-gateways-081"></a>

### P-GATEWAYS-081 · Razorpay subscription notification intake

`integration` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.razorpay_subscription_callback (guests allowed)` · applies to Integration Request · confidence high

A validated notification is stored, with `payment_gateway` Razorpay, as a Queued remote Integration Request, committed, and processed in a long queue job with timeout 600 seconds. Invalid ones are ignored silently; other errors are logged.

**Evidence** [razorpay_settings.py L625–656](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L625-L656) `razorpay_subscription_callback`

---

<a id="p-gateways-087"></a>

### P-GATEWAYS-087 · Payment amount configuration is checked when a payment web form is saved

`validation` · trigger `validate` · applies to Web Form · confidence high

When a Web Form is validated, the standard web form validation runs first. If the form has `accept_payment` set, its payment amount settings are then checked; forms that do not accept payment get no extra check.

**Conditions**

- `accept_payment` is truthy.

**Evidence** [payment_webform.py L12–16](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L12-L16) `PaymentWebForm.validate`

---

<a id="p-gateways-088"></a>

### P-GATEWAYS-088 · A payment web form needs an amount source

`validation` · trigger `called-by:PaymentWebForm.validate` · applies to Web Form · confidence high

For a payment web form, if `amount_based_on_field` is set then `amount_field` must be chosen. Otherwise the fixed `amount`, converted to a number (empty becomes zero), must be greater than zero. The value held in the chosen field is not checked at this point.

**Refused when**

- `amount_based_on_field` is set and no `amount_field` is chosen; the user is asked to select the amount field.
- `amount_based_on_field` is not set and `amount` is not greater than zero; the user is told the amount must be greater than zero.

**Edge cases**

- This check does not require a payment gateway or a currency to be chosen.

**Evidence** [payment_webform.py L24–28](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L24-L28) `PaymentWebForm.validate_payment_amount`

---

<a id="p-gateways-089"></a>

### P-GATEWAYS-089 · Submission of an unpaid payment web form runs the document payment check

`validation` · trigger `api:payments.overrides.payment_webform.accept (inside the standard web form accept)` · applies to Web Form · confidence high

After the standard web form submission checks, if the form has `accept_payment` set and the document being submitted has no truthy `paid` value, the document method or event named `validate_payment` is run on it through `run_method`. What that check refuses is decided by the target document type. For forms without payment, or documents already marked paid, nothing extra happens. The standard accept handler runs this submission check before it saves the document, so a refusal by the target check stops the save.

**Conditions**

- `accept_payment` is set.
- The document `paid` value is falsy.

**Evidence** [payment_webform.py L18–22](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L18-L22) `PaymentWebForm.validate_submission`; [web_form.py L991–993](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/doctype/web_form/web_form.py#L991-L993) `accept`

---

<a id="p-gateways-090"></a>

### P-GATEWAYS-090 · Payment redirect is built from the saved web form document

`integration` · trigger `called-by:accept` · applies to Web Form · confidence high

For a web form that accepts payment, the gateway controller is resolved from the form `payment_gateway`. The title and the description are both the words Payment for followed by the document type and name. The amount is the form `amount`, or, when `amount_based_on_field` is set, the value of the document field named by `amount_field`; it is passed on without rounding. The controller receives amount, title, description, `reference_doctype`, `reference_docname`, the session user as `payer_email`, the session user full name as `payer_name`, the document name as `order_id`, the form `currency` and a `redirect_to` address that is the absolute URL of the form `success_url`, or of its `route` when `success_url` is empty; its `get_payment_url` result, the value returned by that call is what the function returns.

**Conditions**

- `accept_payment` is set; otherwise the function returns nothing.

**Edge cases**

- This function itself does not check the currency against the gateway or any minimum charge.
- For a guest the payer e-mail is the guest session user.
- No `payment_gateway` value is put in these details. The Stripe checkout page lists `payment_gateway` among the values that must be in the address, so a web form that uses a Stripe gateway reaches the incomplete address message instead of the card page.

**Porting notes**

- The redirect address is the absolute URL of `success_url`, or of the form `route` when `success_url` is empty.

**Evidence** [payment_webform.py L30–56](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L30-L56) `PaymentWebForm.get_payment_gateway_url`; [stripe_checkout.py L15–32](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L15-L32) `<module>`; [stripe_settings.py L193–194](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L193-L194) `StripeSettings.get_payment_url`

---

<a id="p-gateways-091"></a>

### P-GATEWAYS-091 · A missing or non-positive amount skips payment

`validation` · trigger `called-by:PaymentWebForm.get_payment_gateway_url` · applies to Web Form · confidence high

If the payment amount of a payment web form submission is missing (None) or, read as a decimal, is zero or negative, no gateway is contacted and the user is sent to the absolute URL of the form `success_url`, or of its `route` when `success_url` is empty. The already saved document stays as it is.

**Edge cases**

- An amount value that cannot be read as a decimal, such as an empty string, raises an error instead of skipping payment.

**Evidence** [payment_webform.py L34–40](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L34-L40) `PaymentWebForm.get_payment_gateway_url`

---

<a id="p-gateways-092"></a>

### P-GATEWAYS-092 · Web form accept saves first and then redirects to payment

`integration` · trigger `api:payments.overrides.payment_webform.accept (POST or PUT, guests allowed; replaces the standard web form accept)` · applies to Web Form · confidence high

The standard web form accept method is replaced by this one. It first saves the document through the standard handler with `web_form`, `data` and `web_form_request_key`, then loads the cached Web Form and takes the saved document from the request flag `web_form_doc`. If the form does not have `accept_payment`, or the saved document already has a truthy `paid`, the standard response is returned. Otherwise the payment redirect address is returned in its place. The `for_payment` argument is accepted for compatibility and ignored, so a caller cannot skip a configured payment.

**Conditions**

- The form has `accept_payment`.
- The saved document is not already `paid`.

**Porting notes**

- The document is saved before any payment is made and remains saved if the payment is abandoned or fails.

**Evidence** [payment_webform.py L62–82](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L62-L82) `accept`; [hooks.py L126–128](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L126-L128) `<module>`

---

<a id="p-gateways-093"></a>

### P-GATEWAYS-093 · Braintree settings are applied to the client library on validation

`validation` · trigger `validate` · applies to Braintree Settings · confidence high

Validating a Braintree Settings record configures the Braintree client library with its credentials, unless the record flag `ignore_mandatory` is set. No request is sent to Braintree here to prove that the credentials work.

**Conditions**

- `flags.ignore_mandatory` is not set.

**Evidence** [braintree_settings.py L155–157](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L155-L157) `BraintreeSettings.validate`

---

<a id="p-gateways-094"></a>

### P-GATEWAYS-094 · Saving Braintree settings registers a payment gateway

`automation` · trigger `on_update` · applies to Braintree Settings · confidence high

Each time a Braintree Settings record is saved, a Payment Gateway named Braintree- followed by `gateway_name` is created if it does not exist, pointing at this record (`settings` Braintree Settings, `controller` the `gateway_name`). The `payment_gateway_enabled` hook is then called with that gateway name.

**Evidence** [braintree_settings.py L159–165](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L159-L165) `BraintreeSettings.on_update`

---

<a id="p-gateways-095"></a>

### P-GATEWAYS-095 · Braintree client configuration

`integration` · trigger `called-by:BraintreeSettings.validate, BraintreeSettings.create_charge_on_braintree, get_client_token` · applies to Braintree Settings · confidence high

The Braintree client library is configured with environment sandbox when `use_sandbox` is set and production otherwise, together with `merchant_id`, `public_key` and the decrypted `private_key`. A missing private key does not raise an error here. The configuration is global to the library, not to one request or record.

**Settings**

- `use_sandbox` selects sandbox or production.

**Porting notes**

- Several Braintree accounts in one process overwrite each other; a port should use one client object per account.

**Evidence** [braintree_settings.py L167–178](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L167-L178) `BraintreeSettings.configure_braintree`

---

<a id="p-gateways-096"></a>

### P-GATEWAYS-096 · Braintree refuses unsupported currencies

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to Braintree Settings, Payment Request · confidence high

A currency that is not in the Braintree `supported_currencies` list is refused. Membership is an exact match on the currency code.

**Refused when**

- The currency is not supported; the user is asked to choose another payment method (the message wrongly names Stripe).

**Evidence** [braintree_settings.py L180–186](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L180-L186) `BraintreeSettings.validate_transaction_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-097"></a>

### P-GATEWAYS-097 · Braintree payment address

`integration` · trigger `called-by:ERPNext PaymentRequest.get_payment_url, PaymentWebForm.get_payment_gateway_url and other reference documents` · applies to Braintree Settings · confidence high

The Braintree payment address is the relative page braintree_checkout under the site URL, with all the supplied keyword values URL encoded as its query string.

**Evidence** [braintree_settings.py L188–189](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L188-L189) `BraintreeSettings.get_payment_url`

---

<a id="p-gateways-098"></a>

### P-GATEWAYS-098 · Braintree charge request is logged and failures are masked

`integration` · trigger `called-by:braintree_checkout.make_payment` · applies to Braintree Settings, Integration Request · confidence high

A Braintree payment request is turned into an attribute dictionary, recorded as an Integration Request for service Braintree and then charged. Any exception in logging or charging is written to the error log and the payer receives a redirect to a server error message page together with `status` 401. The message tells the payer a refund will follow, but no refund is performed by this code.

**Edge cases**

- The request record can remain in its initial state when the charge raises.

**Evidence** [braintree_settings.py L191–208](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L191-L208) `BraintreeSettings.create_payment_request`

---

<a id="p-gateways-099"></a>

### P-GATEWAYS-099 · Braintree sale is submitted for settlement

`integration` · trigger `called-by:BraintreeSettings.create_payment_request` · applies to Integration Request · confidence high

The charge configures the library and sends one sale with the `amount` exactly as received from the checkout data, the payment method nonce `payload_nonce` and `submit_for_settlement` set to true. No rounding, currency or order reference is sent.

**Edge cases**

- The currency is not passed; the merchant account currency applies at the provider.
- The data is the JSON posted by the guest checkout page, so the amount charged is the one the browser sends; it is not compared with the Payment Request total.

**Porting notes**

- No idempotency key is used, so a repeated call charges again.

**Evidence** [braintree_settings.py L210–222](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L210-L222) `BraintreeSettings.create_charge_on_braintree`; [braintree_checkout.py L55–62](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/braintree_checkout.py#L55-L62) `make_payment`

---

<a id="p-gateways-100"></a>

### P-GATEWAYS-100 · Braintree sale result sets the request status

`state` · trigger `called-by:BraintreeSettings.create_payment_request` · applies to Integration Request · confidence high

If the sale succeeds, the Integration Request becomes Completed and its `output` stores the transaction status. If it fails but a transaction exists, the request becomes Failed and `error` stores an error log built from the processor response code and text. If there is no transaction, the request becomes Failed and every deep validation error is logged, with `error` overwritten each time so that the last one remains. These writes do not change the modification time.

**Evidence** [braintree_settings.py L224–246](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L224-L246) `BraintreeSettings.create_charge_on_braintree`

---

<a id="p-gateways-101"></a>

### P-GATEWAYS-101 · Braintree completion notifies the reference document

`integration` · trigger `called-by:BraintreeSettings.create_charge_on_braintree` · applies to Integration Request, reference document · confidence high

After a successful sale, when the data has both `reference_doctype` and `reference_docname`, the reference document `on_payment_authorized` method is run with Completed. Then, if any app registers the `braintree_success_page` hook, the last registered function is called with the data and its return value replaces whatever the document returned, even if empty. A non-empty result replaces the `redirect_to` address. Any exception in these calls is only logged, and the payment stays Completed.

**Conditions**

- The sale succeeded.
- Both reference values are present.

**Edge cases**

- When the document method raises, the `braintree_success_page` hook is not called, because both calls share one guarded block.

**Evidence** [braintree_settings.py L248–263](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L248-L263) `BraintreeSettings.create_charge_on_braintree`

---

<a id="p-gateways-102"></a>

### P-GATEWAYS-102 · Braintree result address and returned status

`integration` · trigger `called-by:BraintreeSettings.create_charge_on_braintree` · applies to Integration Request · confidence high

The returned status is Completed with page payment-success for a successful sale, and Error with page payment-failed otherwise. The page address carries `doctype` and `docname` from the data, then `redirect_to` and `redirect_message` when they are non-empty, all URL encoded after a question mark. On a successful sale the `redirect_to` from the data may first have been replaced by a custom address, as described in [P-GATEWAYS-101](/kb/rules/p-gateways-1/#p-gateways-101). The result is returned as `redirect_to` and `status`.

**Evidence** [braintree_settings.py L262–277](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L262-L277) `BraintreeSettings.create_charge_on_braintree`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="p-gateways-103"></a>

### P-GATEWAYS-103 · Gateway account of a Payment Request (Braintree)

`integration` · trigger `called-by:get_client_token, braintree_checkout.get_context, braintree_checkout.make_payment` · applies to Payment Request · confidence high

The Braintree account used for a Payment Request is the `gateway_controller` of the Payment Gateway named in the request `payment_gateway`.

**Evidence** [braintree_settings.py L280–282](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L280-L282) `get_gateway_controller`

---

<a id="p-gateways-105"></a>

### P-GATEWAYS-105 · GoCardless webhook endpoint authenticates and processes events

`integration` · trigger `api:payments.payment_gateways.doctype.gocardless_settings.webhooks (guests allowed)` · applies to GoCardless Mandate · confidence high

The GoCardless webhook does nothing when there is no HTTP request. A request whose signature cannot be verified is rejected with an authentication error. Otherwise the JSON body is read and every entry of its `events` list is processed in order; the endpoint returns 200.

**Refused when**

- The signature check fails; an authentication error is raised and no event is processed.

**Edge cases**

- A body without an `events` list raises an error.
- Events are not checked for duplicates.

**Evidence** [__init__.py L13–25](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L13-L25) `webhooks`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-106"></a>

### P-GATEWAYS-106 · Only mandate events are acted on

`state` · trigger `called-by:webhooks` · applies to GoCardless Mandate · confidence high

An event whose `resource_type` is mandates updates mandate status. Events of every other resource type, including payments, are ignored, so payment results reported later by GoCardless do not change any record.

**Evidence** [__init__.py L28–32](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L28-L32) `set_status`

---

<a id="p-gateways-107"></a>

### P-GATEWAYS-107 · Mandate webhook enables or disables the mandate

`state` · trigger `called-by:set_status` · applies to GoCardless Mandate · confidence high

The mandate identifiers are taken from the event `links`, which may be a list of link objects or a single object. When the event `action` is pending_customer_approval, pending_submission, submitted or active, each GoCardless Mandate with that name gets `disabled` 0; for any other action it gets `disabled` 1. The write is direct, without validation.

**Edge cases**

- A mandate that does not exist locally is not created.

**Evidence** [__init__.py L35–54](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L35-L54) `set_mandate_status`

---

<a id="p-gateways-108"></a>

### P-GATEWAYS-108 · GoCardless webhook signature check

`permission` · trigger `called-by:webhooks` · applies to GoCardless Settings · confidence high

The request must carry a `Webhook-Signature` header. An HMAC SHA-256 hex digest of the raw body is computed with each known webhook secret, and the request is accepted when any digest equals the header, compared in constant time. With no header or no matching secret it is not accepted.

**Evidence** [__init__.py L57–69](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L57-L69) `authenticate_signature`

---

<a id="p-gateways-109"></a>

### P-GATEWAYS-109 · Webhook secrets are gathered from all accounts and cached

`integration` · trigger `called-by:authenticate_signature` · applies to GoCardless Settings · confidence high

The accepted webhook secrets are the non-empty `webhooks_secret` values of all GoCardless Settings records, cached under the key `gocardless_webhooks_secret` and loaded only when the cache is empty.

**Edge cases**

- Saving GoCardless Settings does not clear this cache, so a new or changed secret is not used until the cache entry is removed by other means.

**Open questions**

- No automatic caller of the cache clearing function was found in the package, so a changed secret may not take effect until the cache is cleared.

**Evidence** [__init__.py L72–85](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L72-L85) `get_webhook_keys`; [gocardless_settings.py L29–35](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L29-L35) `GoCardlessSettings.on_update`

---

<a id="p-gateways-110"></a>

### P-GATEWAYS-110 · Webhook secret cache clearing

`automation` · trigger `called-by:no caller found` · applies to GoCardless Settings · confidence high

A module function deletes the cached webhook secrets (`gocardless_webhooks_secret`) so that they are read again on the next webhook.

**Porting notes**

- A search of the application sources found no caller and no hook that runs this function.

**Open questions**

- No caller was found in the package.

**Evidence** [__init__.py L88–89](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/__init__.py#L88-L89) `clear_cache`

---

<a id="p-gateways-111"></a>

### P-GATEWAYS-111 · GoCardless settings validation creates an API client

`validation` · trigger `validate` · applies to GoCardless Settings · confidence high

Validating GoCardless Settings builds an API client from the record. No request is sent to GoCardless to prove the token.

**Evidence** [gocardless_settings.py L18–19](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L18-L19) `GoCardlessSettings.validate`

---

<a id="p-gateways-112"></a>

### P-GATEWAYS-112 · GoCardless client construction

`integration` · trigger `called-by:GoCardlessSettings.validate, check_mandate_validity, create_charge_on_gocardless, gocardless_initialization` · applies to GoCardless Settings · confidence high

The client is built with the record `access_token` and the environment of the record, and is kept on the record. If the library raises while building it, that exception is raised to the user as a refusal.

**Refused when**

- The client library raises while constructing the client; the library error is shown.

**Evidence** [gocardless_settings.py L21–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L21-L27) `GoCardlessSettings.initialize_client`

---

<a id="p-gateways-113"></a>

### P-GATEWAYS-113 · GoCardless environment selection

`defaulting` · trigger `called-by:GoCardlessSettings.initialize_client` · applies to GoCardless Settings · confidence high

The GoCardless environment is sandbox when `use_sandbox` is set and live otherwise.

**Settings**

- `use_sandbox` selects the sandbox environment.

**Evidence** [gocardless_settings.py L85–89](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L85-L89) `GoCardlessSettings.get_environment`

---

<a id="p-gateways-114"></a>

### P-GATEWAYS-114 · Saving GoCardless settings registers a payment gateway

`automation` · trigger `on_update` · applies to GoCardless Settings · confidence high

Each save creates, if missing, a Payment Gateway named GoCardless- followed by `gateway_name` that points at this GoCardless Settings record, and then calls the `payment_gateway_enabled` hook with that name.

**Evidence** [gocardless_settings.py L29–35](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L29-L35) `GoCardlessSettings.on_update`

---

<a id="p-gateways-115"></a>

### P-GATEWAYS-115 · GoCardless refuses unsupported currencies

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to GoCardless Settings, Payment Request · confidence high

A currency outside the GoCardless `supported_currencies` list is refused by exact code match.

**Refused when**

- The currency is not supported; the user is asked to choose another payment method.

**Evidence** [gocardless_settings.py L91–97](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L91-L97) `GoCardlessSettings.validate_transaction_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-116"></a>

### P-GATEWAYS-116 · GoCardless payment data for a submitted Payment Request

`integration` · trigger `called-by:erpnext Payment Request.payment_gateway_validation` · applies to Payment Request · confidence high

When a Payment Request is prepared for GoCardless, the company and customer name are read from its referenced document unless that document type is Fees. The payment data is: `grand_total` rounded to the field precision as amount, the company as title, the request `subject` as description, the Payment Request as reference, `email_to` or else the session user as payer e-mail, the customer name as payer name, the request name as `order_id`, its currency, and `transaction_date` or else today as `charge_date`. The title and the description are passed as UTF-8 encoded bytes.

**Edge cases**

- For a Fees reference the customer data is never loaded, so the method fails; the ERPNext caller catches the error and treats it as a failed gateway check.

**Porting notes**

- Title and description are encoded to bytes before use.

**Evidence** [gocardless_settings.py L37–54](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L37-L54) `GoCardlessSettings.on_payment_request_submission`; [payment_request.py L404–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L404-L416) `PaymentRequest.payment_gateway_validation`

---

<a id="p-gateways-117"></a>

### P-GATEWAYS-117 · A valid existing mandate is charged instead of sending a payment link

`automation` · trigger `called-by:erpnext Payment Request.payment_gateway_validation` · applies to Payment Request, GoCardless Mandate · confidence high

If the customer already has a usable mandate, the mandate identifier is added to the payment data, `charge_date` becomes the later of the request date and the next possible charge date of the mandate, the payment is created immediately and the method returns False so that no payment address is produced. Without a usable mandate it returns True and the normal payment address is generated.

**Edge cases**

- False is returned whether the immediate charge succeeds or fails.
- This path runs before the payment address is built, so the currency check and the minimum amount check that the address step performs are not applied to a direct mandate charge.
- The two charge dates are compared without conversion; the request transaction date and the provider date are not brought to one type first. If they differ in type the comparison raises, and the ERPNext caller then treats the gateway check as failed, so neither a charge nor a payment address results.

**Open questions**

- The stored type of the transaction date at the moment of submission decides whether the date comparison succeeds.

**Evidence** [gocardless_settings.py L56–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L56-L63) `GoCardlessSettings.on_payment_request_submission`; [payment_request.py L414–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L414-L416) `PaymentRequest.set_payment_request_url`; [payment_request.py L428–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L428-L433) `PaymentRequest.get_payment_url`; [payment_request.py L404–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L404-L412) `PaymentRequest.payment_gateway_validation`

---

<a id="p-gateways-118"></a>

### P-GATEWAYS-118 · Test for a usable GoCardless mandate

`validation` · trigger `called-by:on_payment_request_submission` · applies to GoCardless Mandate · confidence high

A mandate is looked for among GoCardless Mandate records with `customer` equal to the payer name and `disabled` 0. One such record is read, without a stated order, and its mandate is fetched from GoCardless. It is usable when the provider status is pending_customer_approval, pending_submission, submitted or active; then the identifier and `next_possible_charge_date` are returned. Otherwise, or with no record, two empty values are returned.

**Edge cases**

- Only one enabled mandate is checked even when the customer has several.
- The local `disabled` value is not changed when the provider reports an unusable status.

**Evidence** [gocardless_settings.py L65–83](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L65-L83) `GoCardlessSettings.check_mandate_validity`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-119"></a>

### P-GATEWAYS-119 · GoCardless payment address

`integration` · trigger `called-by:ERPNext PaymentRequest.get_payment_url, PaymentWebForm.get_payment_gateway_url and other reference documents` · applies to GoCardless Settings · confidence high

The GoCardless payment address is the gocardless_checkout page under the site URL with all supplied values URL encoded in the query string.

**Evidence** [gocardless_settings.py L99–100](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L99-L100) `GoCardlessSettings.get_payment_url`

---

<a id="p-gateways-120"></a>

### P-GATEWAYS-120 · GoCardless payment request is logged and failures are masked

`integration` · trigger `called-by:on_payment_request_submission, gocardless_confirmation.confirm_payment` · applies to Integration Request · confidence high

The payment data is recorded as an Integration Request of type Host for service GoCardless and then charged. Any exception is logged and the caller receives a redirect to a server error message page with `status` 401.

**Evidence** [gocardless_settings.py L102–119](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L102-L119) `GoCardlessSettings.create_payment_request`

---

<a id="p-gateways-121"></a>

### P-GATEWAYS-121 · GoCardless payment creation

`integration` · trigger `called-by:GoCardlessSettings.create_payment_request` · applies to Integration Request, reference document · confidence high

The reference document is loaded from `reference_doctype` and `reference_docname` and a payment is created on the mandate. The amount sent is the reference document `grand_total` times 100 cut to a whole number (truncated, not rounded), in the reference document currency, with the `charge_date` from the data, metadata naming the reference document, and an `Idempotency-Key` equal to `reference_docname`.

**Conditions**

- A client is initialised for the account first.

**Edge cases**

- Binary floating point can make the truncated amount one minor unit short.
- From the mandate confirmation page no `charge_date` is supplied.
- The amount in the payment data is not used; the document total is.

**Formula**

amount sent = integer part of (grand_total x 100)

**Evidence** [gocardless_settings.py L121–143](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L121-L143) `GoCardlessSettings.create_charge_on_gocardless`

---

<a id="p-gateways-122"></a>

### P-GATEWAYS-122 · GoCardless payment status is mapped to the request status

`state` · trigger `called-by:GoCardlessSettings.create_payment_request` · applies to Integration Request · confidence high

Provider status pending_submission, pending_customer_approval or submitted sets the request to Authorized; confirmed or paid_out sets it to Completed; both groups count as a successful payment for the next step and store the provider status in `output`. Status cancelled, customer_approval_denied or charged_back sets Cancelled, and any other status sets Failed; both store the provider status in `error` and log it. An exception from the provider call is only logged and leaves the request status unchanged.

**Evidence** [gocardless_settings.py L145–173](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L145-L173) `GoCardlessSettings.create_charge_on_gocardless`

---

<a id="p-gateways-123"></a>

### P-GATEWAYS-123 · GoCardless success notifies the reference document

`integration` · trigger `called-by:GoCardlessSettings.create_charge_on_gocardless` · applies to reference document · confidence high

For a successful payment, including one only Authorized, the reference document `on_payment_authorized` method is run with Completed when the data holds `reference_doctype` and `reference_docname`. A non-empty return value replaces `redirect_to`; an exception is only logged. The returned status is Completed and the returned address is `redirect_to`, which may be empty. The `redirect_message` in the data is not added to the success address, and the address is not turned into a site URL.

**Evidence** [gocardless_settings.py L175–189](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L175-L189) `GoCardlessSettings.create_charge_on_gocardless`; [gocardless_settings.py L189–199](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L189-L199) `GoCardlessSettings.create_charge_on_gocardless`

---

<a id="p-gateways-124"></a>

### P-GATEWAYS-124 · GoCardless failure address

`integration` · trigger `called-by:GoCardlessSettings.create_charge_on_gocardless` · applies to Integration Request · confidence high

For an unsuccessful payment the returned status is Error and the address is the site URL of payment-failed. When a `redirect_message` exists it is appended with an ampersand, although no question mark precedes it.

**Evidence** [gocardless_settings.py L190–199](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L190-L199) `GoCardlessSettings.create_charge_on_gocardless`

---

<a id="p-gateways-125"></a>

### P-GATEWAYS-125 · Gateway account of a Payment Request (GoCardless)

`integration` · trigger `called-by:gocardless_initialization, GoCardless checkout and confirmation pages` · applies to Payment Request · confidence high

The GoCardless account of a Payment Request is the `gateway_controller` of the Payment Gateway named in its `payment_gateway`.

**Evidence** [gocardless_settings.py L202–204](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L202-L204) `get_gateway_controller`

---

<a id="p-gateways-126"></a>

### P-GATEWAYS-126 · GoCardless client for a Payment Request

`integration` · trigger `called-by:gocardless_checkout.check_mandate, gocardless_confirmation.confirm_payment` · applies to Payment Request · confidence high

For a Payment Request name, the matching GoCardless Settings record is loaded and an API client built from it is returned.

**Evidence** [gocardless_settings.py L207–210](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L207-L210) `gocardless_initialization`

---

<a id="p-gateways-127"></a>

### P-GATEWAYS-127 · Mpesa connector selects the server and authenticates at once

`integration` · trigger `called-by:generate_stk_push, get_account_balance` · applies to Mpesa Settings · confidence high

A connector is created with environment (default sandbox), consumer key and secret. Environment sandbox uses `https://sandbox.safaricom.co.ke`; any other value uses `https://api.safaricom.co.ke`. An access token is requested immediately on creation.

**Evidence** [mpesa_connector.py L9–25](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L9-L25) `MpesaConnector.__init__`

---

<a id="p-gateways-128"></a>

### P-GATEWAYS-128 · Mpesa access token request

`integration` · trigger `called-by:MpesaConnector.__init__` · applies to Mpesa Settings · confidence high

The token is obtained by a GET to the path /oauth/v1/generate with client credentials grant, using HTTP basic authentication with the app key and secret. The `access_token` of the JSON answer is stored and returned. There is no status check, so a refused login fails on the missing key.

**Porting notes**

- A new token is fetched for every connector; it is not cached.

**Evidence** [mpesa_connector.py L27–38](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L27-L38) `MpesaConnector.authenticate`

---

<a id="p-gateways-129"></a>

### P-GATEWAYS-129 · Mpesa account balance query

`integration` · trigger `called-by:get_account_balance` · applies to Mpesa Settings · confidence high

The balance query posts to /mpesa/accountbalance/v1/query with bearer token authentication: initiator, security credential, command AccountBalance, party, identifier type, remarks and the timeout and result callback addresses. The JSON answer is returned without any status check.

**Edge cases**

- The answer only acknowledges receipt; the balance arrives later at the result address.

**Evidence** [mpesa_connector.py L40–85](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L40-L85) `MpesaConnector.get_balance`

---

<a id="p-gateways-130"></a>

### P-GATEWAYS-130 · Mpesa express payment password and timestamp

`calculation` · trigger `called-by:MpesaConnector.stk_push` · applies to Mpesa Settings · confidence high

The timestamp is the current local date and time written as digits only, from year down to second. The request password is the Base64 encoding of the business shortcode, the pass key and that timestamp joined together.

**Formula**

password = base64(shortcode + passkey + timestamp)

**Evidence** [mpesa_connector.py L122–124](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L122-L124) `MpesaConnector.stk_push`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-131"></a>

### P-GATEWAYS-131 · Mpesa express payment request content

`integration` · trigger `called-by:generate_stk_push` · applies to Mpesa Settings · confidence high

The express payment posts to /mpesa/stkpush/v1/processrequest with bearer authentication. The payer number, converted to an integer, is used both as party A and as phone number; the reference code is used both as party B and as account reference; the amount is sent unchanged. The transaction type is CustomerPayBillOnline in the sandbox and CustomerBuyGoodsOnline otherwise. The JSON answer is returned without a status check.

**Edge cases**

- A phone number with non-digit characters fails the integer conversion.

**Evidence** [mpesa_connector.py L125–145](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L125-L145) `MpesaConnector.stk_push`

---

<a id="p-gateways-132"></a>

### P-GATEWAYS-132 · Mpesa custom fields for point of sale

`automation` · trigger `called-by:MpesaSettings.on_update` · applies to POS Invoice, POS Settings · confidence high

When the POS Invoice has no `request_for_payment` field, two custom fields are added to it: a hidden button `request_for_payment` and a read-only text field `mpesa_receipt_number`. In every call, POS Settings invoice field rows for `contact_mobile` and `request_for_payment` are then ensured. The button is placed after `contact_email` and the receipt field after `company`.

**Conditions**

- ERPNext is installed (checked by the caller).

**Evidence** [mpesa_custom_fields.py L5–49](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_custom_fields.py#L5-L49) `create_custom_pos_fields`

---

<a id="p-gateways-133"></a>

### P-GATEWAYS-133 · POS field rows are inserted only once

`automation` · trigger `called-by:create_custom_pos_fields` · applies to POS Field · confidence high

Each POS Field row is inserted unless any POS Field with the same `fieldname` already exists, whatever its parent.

**Evidence** [mpesa_custom_fields.py L52–56](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_custom_fields.py#L52-L56) `create_pos_settings`

---

<a id="p-gateways-134"></a>

### P-GATEWAYS-134 · Mpesa accepts only Kenyan shillings

`validation` · trigger `called-by:erpnext Payment Request.request_phone_payment` · applies to Mpesa Settings, Payment Request · confidence high

A payment currency is accepted for Mpesa only when it is KES; any other currency code is refused before a request is sent.

**Refused when**

- The currency is not KES; the user is asked to choose another payment method.

**Evidence** [mpesa_settings.py L23–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L23-L23) `<module>`; [mpesa_settings.py L25–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L25-L31) `MpesaSettings.validate_transaction_currency`

---
