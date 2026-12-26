---
title: "P-GATEWAYS: rules 241 to 260"
description: "Rule catalogue for Payment gateway integrations, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Payment gateway integrations](/kb/payments/p-gateways/). Source: `frappe/payments` at `ab836837e5dd`.

<a id="p-gateways-241"></a>

### P-GATEWAYS-241 · GoCardless mandate record creation

`automation` · trigger `called-by:gocardless_confirmation.confirm_payment` · applies to GoCardless Mandate · confidence high

Nothing happens if the mandate already exists. Otherwise the referenced document of the Payment Request gives the `customer_name`, and a GoCardless Mandate is inserted, ignoring permissions, with mandate, customer and `gocardless_customer`. An insert error is logged.

**Evidence** [gocardless_confirmation.py L74–105](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L74-L105) `create_mandate`

---

<a id="p-gateways-242"></a>

### P-GATEWAYS-242 · Payment cancel page cancels the request

`state` · trigger `called-by:page payment_cancel` · applies to Integration Request · confidence high

When a `token` is given, the Integration Request of that name is set to Cancelled and committed. Without a token nothing changes.

**Edge cases**

- The current status is not checked and no authentication is required, so a completed request can be overwritten.

**Evidence** [payment_cancel.py L7–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_cancel.py#L7-L13) `get_context`

---

<a id="p-gateways-243"></a>

### P-GATEWAYS-243 · Payment success page message

`integration` · trigger `called-by:page payment_success` · applies to reference document · confidence high

The document named by `doctype` and `docname` is loaded; if it has `get_payment_success_message`, its result is shown, else the message is empty.

**Evidence** [payment_success.py L9–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_success.py#L9-L14) `get_context`

---

<a id="p-gateways-244"></a>

### P-GATEWAYS-244 · Paytm checkout page context

`validation` · trigger `called-by:page paytm_checkout` · applies to Integration Request · confidence high

The request named by `order_id` must not be cancelled; its data is turned into signed Paytm parameters and the order address. Any failure shows an invalid token message with status 400 and redirects.

**Refused when**

- The token is unknown, cancelled or unusable; the visitor is told it is invalid.

**Evidence** [paytm_checkout.py L15–38](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/paytm_checkout.py#L15-L38) `get_context`

---

<a id="p-gateways-245"></a>

### P-GATEWAYS-245 · Razorpay checkout page context

`validation` · trigger `called-by:page razorpay_checkout` · applies to Integration Request · confidence high

The request named by `token` must not be cancelled. All expected values are copied from its data, the amount converted to a number and `subscription_id` defaulted to empty text. Any failure, including a missing key, shows an invalid token message with status 400 and redirects.

**Refused when**

- The token is unknown or cancelled, or the data lacks a value; the visitor is told the token is invalid.

**Evidence** [razorpay_checkout.py L26–55](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L26-L55) `get_context`; [razorpay_checkout.py L13–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L13-L23) `<module>`

---

<a id="p-gateways-246"></a>

### P-GATEWAYS-246 · Razorpay page key choice

`defaulting` · trigger `called-by:razorpay_checkout.get_context` · applies to Razorpay Settings · confidence high

The page uses `api_key` of Razorpay Settings, or the site configuration `sandbox_api_key` when the request has `use_sandbox` set.

**Evidence** [razorpay_checkout.py L58–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L58-L63) `get_api_key`

---

<a id="p-gateways-247"></a>

### P-GATEWAYS-247 · Razorpay page payment submission

`integration` · trigger `api:payments.templates.pages.razorpay_checkout.make_payment (guests allowed)` · applies to Integration Request · confidence high

The `options` are used as data only when given as text; a dictionary is discarded. The payment identifier, reference and token are added, the Razorpay request is processed and the transaction committed.

**Evidence** [razorpay_checkout.py L67–92](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L67-L92) `make_payment`

---

<a id="p-gateways-248"></a>

### P-GATEWAYS-248 · Stripe checkout page context

`validation` · trigger `called-by:page stripe_checkout` · applies to Stripe Settings, Payment Request · confidence high

With all expected keys present, the account is resolved, the publishable key and header image are added and the amount is formatted as money. For a subscription reference the recurrence of its `payment_plan` is appended to the amount text. Otherwise an incomplete address message is shown and the request redirected.

**Refused when**

- A required query value is missing; the visitor is told the address is incomplete.

**Evidence** [stripe_checkout.py L28–57](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L28-L57) `get_context`; [stripe_checkout.py L15–25](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L15-L25) `<module>`

---

<a id="p-gateways-249"></a>

### P-GATEWAYS-249 · Stripe publishable key choice

`defaulting` · trigger `called-by:stripe_checkout.get_context` · applies to Stripe Settings · confidence high

The account `publishable_key` is used, or the site configuration `sandbox_publishable_key` when the request has `use_sandbox` set.

**Edge cases**

- Only the page key changes; the charge endpoint does not read this switch here.

**Evidence** [stripe_checkout.py L60–65](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L60-L65) `get_api_key`

---

<a id="p-gateways-250"></a>

### P-GATEWAYS-250 · Stripe checkout header image

`defaulting` · trigger `called-by:stripe_checkout.get_context` · applies to Stripe Settings · confidence high

The header image shown on the Stripe checkout page is the `header_img` field of the Stripe Settings record.

**Evidence** [stripe_checkout.py L68–69](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L68-L69) `get_header_image`

---

<a id="p-gateways-251"></a>

### P-GATEWAYS-251 · Stripe payment submission endpoint

`integration` · trigger `api:payments.templates.pages.stripe_checkout.make_payment (guests allowed)` · applies to Payment Request, Integration Request · confidence high

The posted data gains `stripe_token_id`. A subscription reference runs its `create_subscription` with provider stripe; any other charges through the Stripe account. The transaction is then committed.

**Porting notes**

- The amount and currency come from the client and are not checked against the reference document.

**Evidence** [stripe_checkout.py L72–95](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L72-L95) `make_payment`

---

<a id="p-gateways-252"></a>

### P-GATEWAYS-252 · Subscription reference test

`validation` · trigger `called-by:stripe_checkout pages` · applies to reference document · confidence high

A reference is a subscription only if its type has an `is_a_subscription` field and the value is set.

**Evidence** [stripe_checkout.py L98–101](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L98-L101) `is_a_subscription`

---

<a id="p-gateways-253"></a>

### P-GATEWAYS-253 · Cancelled request tokens are refused

`validation` · trigger `called-by:paytm_checkout and razorpay_checkout pages` · applies to Integration Request · confidence high

An Integration Request whose status is Cancelled cannot be used again. A name that does not exist passes this check.

**Refused when**

- The request is Cancelled; the token is reported as expired.

**Evidence** [utils.py L9–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L9-L11) `validate_integration_request`

---

<a id="p-gateways-254"></a>

### P-GATEWAYS-254 · Resolving the controller of a payment gateway

`integration` · trigger `called-by:PaymentWebForm.get_payment_gateway_url, erpnext Payment Request` · applies to Payment Gateway · confidence high

The Payment Gateway record is loaded. When its `gateway_controller` is empty (not set), the single settings document named after the gateway is used; otherwise the record of type `gateway_settings` named `gateway_controller`. A failure to load either is refused.

**Refused when**

- No controller is set and the single settings cannot be loaded; the user is told the settings were not found.
- The named controller record cannot be loaded; the user is told the settings were not found.

**Evidence** [utils.py L14–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L14-L26) `get_payment_gateway_controller`

---

<a id="p-gateways-255"></a>

### P-GATEWAYS-255 · Generic checkout URL endpoint

`integration` · trigger `api:payments.utils.utils.get_checkout_url (guests allowed)` · applies to Payment Gateway · confidence high

When a `payment_gateway` value is supplied, the single settings document named by that gateway followed by the word Settings is loaded and all the supplied values are passed to its `get_payment_url`, whose result is returned. The Payment Gateway record and its `gateway_controller` are not consulted, so named multi-account gateways are not resolved this way. Without the value, or on any error, a red error web page with the validation error status code tells the visitor that the gateway configuration is wrong and that no payment was made, and nothing is returned.

**Conditions**

- No sign-in is required.

**Refused when**

- `payment_gateway` is missing; an internal exception leads to the error page.
- Loading the settings or building the address fails; the same error page is shown.

**Porting notes**

- The amount and reference values come from the caller and are not checked here.

**Open questions**

- No caller was found in the available sources.

**Evidence** [utils.py L29–45](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L29-L45) `get_checkout_url`; [utils.py L14–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L14-L26) `get_payment_gateway_controller`

---

<a id="p-gateways-256"></a>

### P-GATEWAYS-256 · Payment Gateway record is created once

`automation` · trigger `called-by:every gateway settings validate or on_update` · applies to Payment Gateway · confidence high

If no Payment Gateway with the given name exists, one is inserted with that name as `gateway`, the given settings type as `gateway_settings` and the given account as `gateway_controller`, ignoring permissions. The last two are empty when not supplied. An existing record is left unchanged, even if it points elsewhere.

**Edge cases**

- Renaming the account does not update or remove an earlier gateway record.

**Porting notes**

- The existence test and the insert are not locked against concurrent saves.

**Evidence** [utils.py L48–59](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L48-L59) `create_payment_gateway`

---

<a id="p-gateways-257"></a>

### P-GATEWAYS-257 · Payment fields are added to web forms at installation

`data-model` · trigger `called-by:after_install hook` · applies to Web Form · confidence high

When the Web Form has no `payments_tab` field, custom fields are added after `custom_css`: a Payments tab, the check `accept_payment` (default 0), a `payment_gateway` link to Payment Gateway, `payment_button_label` (default Buy Now), `payment_button_help`, a column break, the check `amount_based_on_field` (default 0), the selection `amount_field`, the currency amount `amount` and a `currency` link. The gateway, label, help, amount and currency settings show only when payment is accepted; `amount_field` shows when the amount comes from a field and `amount` when it does not. The Web Form cache is then cleared.

**Conditions**

- The `payments_tab` field does not exist yet.

**Edge cases**

- If the tab exists, missing individual fields are not repaired.

**Porting notes**

- The first check field is placed after a field named payments, which is not among the fields created here.

**Evidence** [utils.py L62–144](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L62-L144) `make_custom_fields`; [hooks.py L66–67](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L66-L67) `<module>`

---

<a id="p-gateways-258"></a>

### P-GATEWAYS-258 · GoCardless mandate gets a customer link with ERPNext

`data-model` · trigger `called-by:after_install hook` · applies to GoCardless Mandate · confidence high

Whether or not the Web Form fields were just added, when the app erpnext is installed a mandatory `customer` link to Customer, shown in the list view, is added to GoCardless Mandate after `disabled`.

**Conditions**

- erpnext is among the installed apps.

**Edge cases**

- Installing erpnext after this app does not add the field through this function by itself.

**Evidence** [utils.py L146–161](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L146-L161) `make_custom_fields`

---

<a id="p-gateways-259"></a>

### P-GATEWAYS-259 · Uninstalling removes the web form payment fields

`data-model` · trigger `called-by:before_uninstall hook` · applies to Web Form · confidence high

Nothing happens when the Web Form has no `payments_tab` field. Otherwise the Custom Field records of Web Form named `payments_tab`, `accept_payment`, `payment_gateway`, `payment_button_label`, `payment_button_help`, `payments_cb`, `amount_field`, `amount_based_on_field`, `amount` and `currency` are deleted directly, and the Web Form cache is cleared. The GoCardless Mandate `customer` field is not removed here.

**Porting notes**

- The deletion is a direct database delete without document events.

**Evidence** [utils.py L164–191](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L164-L191) `delete_custom_fields`; [hooks.py L72–72](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L72-L72) `<module>`; [utils.py L147–151](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L147-L151) `make_custom_fields`

---

<a id="p-gateways-260"></a>

### P-GATEWAYS-260 · Missing ERPNext is reported clearly

`validation` · trigger `called-by:create_mode_of_payment` · applies to Mode of Payment · confidence high

Code that needs ERPNext runs its imports inside a guard: if an import fails, the user is refused with a message that the erpnext app is not installed, with links to get it from the marketplace or from the source repository.

**Refused when**

- An import inside the guard fails; the user is told to install erpnext.

**Evidence** [utils.py L207–217](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L207-L217) `erpnext_app_import_guard`

---
