---
title: "P-GATEWAYS: rules 257 to 283"
description: "Rule catalogue for Payment gateway integrations, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Payment gateway integrations](/kb/payments/p-gateways/). Source: `frappe/payments` at `ab836837e5dd`.

<a id="p-gateways-257"></a>

### P-GATEWAYS-257 · Payment cancel page cancels the request

`state` · trigger `called-by:page payment_cancel` · applies to Integration Request · confidence high

Opening the payment cancel page with a non-empty `token` sets the `status` of the Integration Request of that name to Cancelled and commits at once, because a page view is otherwise not committed. Without a token nothing is changed. The token pages of Razorpay and Paytm then refuse that request as expired (see [P-GATEWAYS-266](/kb/rules/p-gateways-3/#p-gateways-266)).

**Edge cases**

- No sign-in, ownership check or check of the current status is made, so anyone who knows the name can overwrite a Completed or Authorized request.
- The write is a direct field update, so no document events run and the reference document is not told.
- A token that names no record changes nothing visible.

**Evidence** [payment_cancel.py L7–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_cancel.py#L7-L13) `get_context`

---

<a id="p-gateways-258"></a>

### P-GATEWAYS-258 · Payment success page message

`integration` · trigger `called-by:page payment_success` · applies to reference document · confidence high

The payment success page loads the document named by the `doctype` and `docname` request parameters. If that document defines `get_payment_success_message`, the returned text becomes the page message (`payment_message`); otherwise the message is empty and the page shows its default success wording (see [P-GATEWAYS-277](/kb/rules/p-gateways-3/#p-gateways-277)). Nothing is written and no payment state is checked.

**Edge cases**

- The page does not verify that a payment succeeded, and it makes no permission check before loading the named document.
- Missing parameters or an unknown document raise an ordinary error.
- The page is marked not to be cached.

**Evidence** [payment_success.py L9–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_success.py#L9-L14) `get_context`; [payment_success.py L6–6](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_success.py#L6-L6) `<module>`; [payment-success.html L11–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment-success.html#L11-L11) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-259"></a>

### P-GATEWAYS-259 · Paytm checkout page context

`validation` · trigger `called-by:page paytm_checkout` · applies to Integration Request · confidence high

The Paytm checkout page is served uncached. It first loads the Paytm configuration, then refuses a Cancelled Integration Request, loads the request named by the `order_id` parameter, turns its stored data into the signed Paytm form parameters with that name as the Paytm order id (see the Paytm parameter rules) and takes the form target address from the configuration. Any failure in these last steps is logged and answered with an invalid token message with status 400, shown in red, followed by a redirect.

**Steps**

1. Load the Paytm configuration.
2. Check that the request is not Cancelled.
3. Load the request and build the signed parameters.
4. Set the target address.

**Refused when**

- Any failure while checking, loading or preparing the request (missing or unknown `order_id`, unusable data) is answered with the invalid token message and a redirect.
- The request is Cancelled; the check refuses it, and the visitor sees the same invalid token message.

**Edge cases**

- An error while loading the configuration is outside the guard and is not converted into the invalid token message.
- Only Cancelled is refused, so a Completed or Failed request can be submitted to Paytm again.

**Evidence** [paytm_checkout.py L15–38](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/paytm_checkout.py#L15-L38) `get_context`; [utils.py L9–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L9-L11) `validate_integration_request`

---

<a id="p-gateways-260"></a>

### P-GATEWAYS-260 · Razorpay checkout page context

`validation` · trigger `called-by:page razorpay_checkout` · applies to Integration Request · confidence high

The Razorpay checkout page is served uncached. It sets the public key (see [P-GATEWAYS-261](/kb/rules/p-gateways-3/#p-gateways-261)), refuses a Cancelled Integration Request, and reads the stored data of the request named by the `token` parameter. All of `amount`, `title`, `description`, `reference_doctype`, `reference_docname`, `payer_name`, `payer_email`, `order_id` and `currency` must be keys of that data and are copied to the page; the amount is converted to a number (non-numeric text becomes 0), `token` is kept, and `subscription_id` is the stored value or empty text when absent or empty. Any failure in reading and copying shows a red invalid token message with status 400 and redirects, without writing a log entry. The values named in `expected_keys` are taken from the stored data of the Integration Request, not from the query string.

**Refused when**

- `token` is missing or unknown, the request is Cancelled, or a required value is absent from its data; the visitor is told the token is invalid.

**Edge cases**

- Only Cancelled is refused, so a token whose request is already Completed or Failed opens the checkout again.
- An error while reading the key happens before the guard and is not converted into that message.

**Evidence** [razorpay_checkout.py L26–55](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L26-L55) `get_context`; [razorpay_checkout.py L13–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L13-L23) `<module>`; [utils.py L9–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L9-L11) `validate_integration_request`; [razorpay_checkout.py L11–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L11-L11) `<module>`

---

<a id="p-gateways-261"></a>

### P-GATEWAYS-261 · Razorpay page key choice

`defaulting` · trigger `called-by:razorpay_checkout.get_context` · applies to Razorpay Settings · confidence high

The public key placed on the Razorpay checkout page is the `api_key` of the single Razorpay Settings. When the page request carries `use_sandbox` with a value that converts to a non-zero integer, the site configuration value `sandbox_api_key` is used instead, even if it is not configured.

**Settings**

- Razorpay Settings `api_key`.
- Site configuration `sandbox_api_key`, used when the request parameter `use_sandbox` is non-zero.

**Edge cases**

- Any visitor can select the sandbox key by adding the parameter.
- This function changes only the key shown to the browser.

**Evidence** [razorpay_checkout.py L58–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L58-L63) `get_api_key`

---

<a id="p-gateways-262"></a>

### P-GATEWAYS-262 · Stripe checkout page context

`validation` · trigger `called-by:page stripe_checkout` · applies to Stripe Settings, Payment Request · confidence high

The Stripe checkout page is served uncached and needs `amount`, `title`, `description`, `reference_doctype`, `reference_docname`, `payer_name`, `payer_email`, `currency` and `payment_gateway` among the request parameters (presence only; no order identifier is needed). It resolves the Stripe account from the gateway, adds the publishable key and header image, and replaces the amount by a money-formatted text in the given currency. For a subscription reference it reads the reference's `payment_plan`, reads the `recurrence` of the Payment Plan named there and appends the translated recurrence to the amount text after a space. Otherwise it redirects to a message about an incomplete address.

**Steps**

1. Check that the nine parameters are present and copy them.
2. Resolve the gateway controller: the `gateway_controller` of `payment_gateway`, or of the reference document's gateway when that value is empty.
3. Set key and image and format the amount.
4. Append the recurrence for a subscription.

**Refused when**

- A required parameter is missing. It is told to the visitor as an incomplete address, and the visitor is redirected to that message.

**Edge cases**

- The formatted amount is for display; the browser submits the original request parameters (see [P-GATEWAYS-062](/kb/rules/p-gateways-1/#p-gateways-062)).
- No check is made that the amount matches the reference document.
- The page module marks the page `no_cache` and names the required parameters in `expected_keys`.

**Open questions**

- No `payment_plan` field on ERPNext Payment Request and no Payment Plan document type was found in the available sources, so for an ERPNext subscription reference this lookup appears likely to fail.

**Evidence** [stripe_checkout.py L28–57](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L28-L57) `get_context`; [stripe_checkout.py L15–25](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L15-L25) `<module>`; [stripe_settings.py L280–284](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L280-L284) `get_gateway_controller`; [stripe_checkout.py L13–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L13-L13) `<module>`

---

<a id="p-gateways-263"></a>

### P-GATEWAYS-263 · Stripe publishable key choice

`defaulting` · trigger `called-by:stripe_checkout.get_context` · applies to Stripe Settings · confidence high

The publishable key given to the Stripe checkout page is the `publishable_key` of the Stripe Settings account resolved for the gateway. When the request carries `use_sandbox` with a non-zero integer value, the site configuration value `sandbox_publishable_key` is used instead, even if it is not configured.

**Settings**

- Stripe Settings `publishable_key` per account.
- Site configuration `sandbox_publishable_key`, used when `use_sandbox` is non-zero.

**Edge cases**

- Only the key sent to the page changes here; the reference document argument is not used.
- An unresolved account gives an empty key.

**Evidence** [stripe_checkout.py L60–65](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L60-L65) `get_api_key`

---

<a id="p-gateways-264"></a>

### P-GATEWAYS-264 · Stripe checkout header image

`defaulting` · trigger `called-by:stripe_checkout.get_context` · applies to Stripe Settings · confidence high

The header image shown on the Stripe checkout page is the `header_img` of the Stripe Settings account resolved for the gateway; the page shows no image when it is empty. The reference document argument is not used.

**Evidence** [stripe_checkout.py L68–69](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L68-L69) `get_header_image`; [stripe_checkout.html L16–18](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.html#L16-L18) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-265"></a>

### P-GATEWAYS-265 · Subscription reference test

`validation` · trigger `called-by:stripe_checkout pages` · applies to reference document · confidence high

A payment reference counts as a subscription only when its document type has a field `is_a_subscription` and the stored value of that field on the named record is set; the stored value itself is returned. A document type without the field gives false. The Stripe checkout page uses this to append the recurrence, and the Stripe submission uses it to choose between creating a subscription and a single charge.

**Edge cases**

- A record that does not exist gives an empty value and is treated as not a subscription.

**Evidence** [stripe_checkout.py L98–101](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L98-L101) `is_a_subscription`; [stripe_checkout.py L43–49](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L43-L49) `get_context`; [stripe_checkout.py L87–91](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L87-L91) `make_payment`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-266"></a>

### P-GATEWAYS-266 · Cancelled request tokens are refused

`validation` · trigger `called-by:paytm_checkout and razorpay_checkout pages` · applies to Integration Request · confidence high

Before a token page uses an Integration Request, the stored `status` of the request with the given name is read and the use is refused when it is exactly Cancelled. Every other status, and a name that does not exist, pass this check. The Razorpay and Paytm checkout pages call it and catch the refusal, so the visitor sees their invalid token message.

**Refused when**

- The request is Cancelled; an expired token error is raised.

**Evidence** [utils.py L9–11](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L9-L11) `validate_integration_request`; [razorpay_checkout.py L30–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L30-L31) `get_context`; [paytm_checkout.py L19–20](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/paytm_checkout.py#L19-L20) `get_context`

---

<a id="p-gateways-267"></a>

### P-GATEWAYS-267 · Resolving the controller of a payment gateway

`integration` · trigger `called-by:PaymentWebForm.get_payment_gateway_url, erpnext Payment Request, the PayPal and Razorpay module helpers` · applies to Payment Gateway · confidence high

To find the settings behind a payment gateway, the Payment Gateway record is loaded. When its `gateway_controller` is null, the single settings document whose type is the gateway name followed by the word Settings is returned. Otherwise the record of type `gateway_settings` named `gateway_controller` is returned; an empty text value is not null and takes this second path. A failure to load the settings is refused with a settings not found message.

**Refused when**

- `gateway_controller` is null and the single settings document cannot be loaded; the user is told the gateway's settings were not found.
- The record named by `gateway_settings` and `gateway_controller` cannot be loaded; the user is told the same.

**Edge cases**

- A Payment Gateway name that does not exist fails with the framework's own not found error, outside the two handlers.

**Evidence** [utils.py L14–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L14-L26) `get_payment_gateway_controller`; [payment_webform.py L30–32](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/overrides/payment_webform.py#L30-L32) `PaymentWebForm.get_payment_gateway_url`; [payment_request.py L54–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L54-L58) `_get_payment_gateway_controller`; [paypal_settings.py L11–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L11-L13) `<module>`; [razorpay_settings.py L11–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L11-L13) `<module>`

---

<a id="p-gateways-268"></a>

### P-GATEWAYS-268 · Generic checkout URL endpoint

`integration` · trigger `api:payments.utils.utils.get_checkout_url (guests allowed)` · applies to Payment Gateway · confidence high

When a `payment_gateway` value is supplied, the single settings document named by that gateway followed by the word Settings is loaded and all the supplied values are passed to its `get_payment_url`, whose result is returned. The Payment Gateway record and its `gateway_controller` are not consulted, so named multi-account gateways are not resolved this way. Without the value, or on any error, a red error web page with the validation error status code tells the visitor that the gateway configuration is wrong and that no payment was made, and nothing is returned.

**Conditions**

- No sign-in is required.

**Refused when**

- `payment_gateway` is missing; an internal exception leads to the error page.
- Loading the settings or building the address fails; the same error page is shown.

**Edge cases**

- The caught error is not logged.
- A successful call returns only the address string; nothing is written by this function itself.

**Porting notes**

- The amount and reference values come from the caller and are not checked here.

**Open questions**

- No caller was found in the available sources.

**Evidence** [utils.py L29–45](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L29-L45) `get_checkout_url`; [utils.py L14–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L14-L26) `get_payment_gateway_controller`

---

<a id="p-gateways-269"></a>

### P-GATEWAYS-269 · Payment Gateway record is created once

`automation` · trigger `called-by:the Braintree, GoCardless, M-Pesa, PayPal, Paytm, Razorpay and Stripe settings hooks` · applies to Payment Gateway · confidence high

If no Payment Gateway with the given name exists, one is inserted with that name as `gateway`, the given settings type as `gateway_settings` and the given account as `gateway_controller`, ignoring permissions. The last two are empty when not supplied. An existing record is left unchanged, even if it points elsewhere.

**Edge cases**

- Saving an account again, or renaming it, does not update or remove an earlier gateway record.

**Porting notes**

- The existence test and the insert are not locked against concurrent saves.

**Evidence** [utils.py L48–59](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L48-L59) `create_payment_gateway`

---

<a id="p-gateways-270"></a>

### P-GATEWAYS-270 · Payment fields are added to web forms at installation

`data-model` · trigger `called-by:after_install hook` · applies to Web Form · confidence high

After installation, if the Web Form has no `payments_tab` field, custom fields are added to it: a Payments tab after `custom_css`; the check `accept_payment` (default 0, placed after a field named payments); the link `payment_gateway` to Payment Gateway; `payment_button_label` (default Buy Now); the text `payment_button_help`; a column break; the check `amount_based_on_field` (default 0); the selection `amount_field`; the currency-type field `amount`; and the link `currency` to Currency. All of gateway, label, help, amount-source check and currency show only when `accept_payment` is set; `amount_field` shows when payment is accepted and `amount_based_on_field` is set, and `amount` when payment is accepted and it is not set. The Web Form cache is then cleared. None of the new fields is marked mandatory here.

**Conditions**

- The `payments_tab` field does not exist yet.

**Edge cases**

- If the tab already exists nothing in this block runs, so missing individual fields are not repaired.
- `amount_field` is created without options; the Web Form screen of the framework fills it in the browser with the Currency and Float fields of the form's document type.

**Porting notes**

- `accept_payment` is positioned after a field named payments, which is not one of the fields created here.

**Evidence** [utils.py L62–144](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L62-L144) `make_custom_fields`; [hooks.py L66–67](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L66-L67) `<module>`; [web_form.js L130–146](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/doctype/web_form/web_form.js#L130-L146) `<module>`

---

<a id="p-gateways-271"></a>

### P-GATEWAYS-271 · GoCardless mandate gets a customer link with ERPNext

`data-model` · trigger `called-by:after_install hook` · applies to GoCardless Mandate · confidence high

Whether or not the Web Form fields were just added, when the app erpnext is installed a mandatory `customer` link to Customer, shown in the list view, is added to GoCardless Mandate after `disabled`.

**Conditions**

- erpnext is among the installed apps.

**Edge cases**

- Installing erpnext after this app does not add the field through this function by itself.

**Evidence** [utils.py L146–161](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L146-L161) `make_custom_fields`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-272"></a>

### P-GATEWAYS-272 · Uninstalling removes the web form payment fields

`data-model` · trigger `called-by:before_uninstall hook` · applies to Web Form · confidence high

Nothing happens when the Web Form has no `payments_tab` field. Otherwise the Custom Field records of Web Form named `payments_tab`, `accept_payment`, `payment_gateway`, `payment_button_label`, `payment_button_help`, `payments_cb`, `amount_field`, `amount_based_on_field`, `amount` and `currency` are deleted directly, and the Web Form cache is cleared. The GoCardless Mandate `customer` field is not removed here.

**Porting notes**

- The deletion is a direct database delete without document events.

**Evidence** [utils.py L164–191](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L164-L191) `delete_custom_fields`; [hooks.py L72–72](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L72-L72) `<module>`; [utils.py L147–151](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L147-L151) `make_custom_fields`

---

<a id="p-gateways-273"></a>

### P-GATEWAYS-273 · Braintree payment submission trusts the browser data

`permission` · trigger `api:payments.templates.pages.braintree_checkout.make_payment` · applies to Braintree Settings, Payment Request, Integration Request · confidence high

The Braintree submission endpoint is open to guests. It parses the posted JSON `data`, sets `payload_nonce` in it (replacing any posted value), finds the account from the Payment Request named by the separate `reference_docname` argument and hands the whole data to that account's payment processing. It does not compare the amount, currency or reference values inside `data` with that Payment Request, and `reference_doctype` is accepted but unused. The transaction is committed explicitly so that a call made by GET is also kept.

**Conditions**

- No sign-in is required.

**Edge cases**

- Data that is not valid JSON, or an unknown Payment Request, raises an ordinary error before any request log is written.

**Evidence** [braintree_checkout.py L55–65](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/braintree_checkout.py#L55-L65) `make_payment`; [braintree_settings.py L280–282](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L280-L282) `get_gateway_controller`

---

<a id="p-gateways-274"></a>

### P-GATEWAYS-274 · GoCardless redirect flow request details

`integration` · trigger `api:payments.templates.pages.gocardless_checkout.check_mandate` · applies to GoCardless Settings, Customer, Contact · confidence high

Starting a mandate is open to guests and uses the account of the Payment Request named by `reference_docname`. The record of type Customer named by the posted `payer_name` is loaded. When its `customer_type` is Individual and `customer_primary_contact` is set, the prefill holds the customer record name as `company_name`, the contact's `first_name` as `given_name`, `last_name` as `family_name` only when not null, and the contact's `email_id`, or the session user when that is null; in every other case it holds only the customer name and the session user as e-mail. The redirect flow description is a pay text made of the posted amount and currency, the session token is the session user, and the success address is the confirmation page carrying the reference type and name.

**Conditions**

- No sign-in is required.

**Refused when**

- GoCardless rejects the redirect flow or returns an error: it is logged and the browser is sent to the payment-failed page.

**Edge cases**

- Nothing is written locally by this call: no request log and no mandate.
- A failure to set up the client or to load the customer or contact is outside the guard and raises an ordinary error.
- The reference values are appended to the success address without URL encoding.
- The amount and currency in the description come from the browser and are not checked.

**Porting notes**

- The caller chooses the customer whose contact details are sent, and no permission is checked.

**Evidence** [gocardless_checkout.py L52–98](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_checkout.py#L52-L98) `check_mandate`; [gocardless_settings.py L207–210](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L207-L210) `gocardless_initialization`

---

<a id="p-gateways-275"></a>

### P-GATEWAYS-275 · GoCardless confirmation endpoint data and failure handling

`integration` · trigger `api:payments.templates.pages.gocardless_confirmation.confirm_payment` · applies to GoCardless Settings, Integration Request · confidence high

The confirmation endpoint is open to guests. After completing the redirect flow it builds the payment data itself: the `mandate` and GoCardless `customer` ids from the flow, `redirect_to` as the confirmation address, a fixed mandate created message as `redirect_message`, and the reference type and name. The confirmation address is the flow's `confirmation_url`, or the result of the last registered `gocardless_success_page` hook called with the reference type and name. The data goes to the account's payment processing, whose response (status and address) is discarded.

**Conditions**

- No sign-in is required.

**Steps**

1. Set up the client for the Payment Request named by `reference_docname`.
2. Complete the redirect flow with the session user as session token.
3. Choose the confirmation address.
4. Record the mandate, logging any error.
5. Process the charge and return the confirmation address.

**Refused when**

- The flow cannot be completed, the hook fails or charge processing raises: the error is logged and the payment-failed page is returned.

**Edge cases**

- No amount or charge date is put in the data.
- A charge that ends as failed or cancelled without raising still sends the payer to the confirmation address.
- A failure to set up the client happens before the guard.
- A failure to find the account of the reference after the mandate was recorded returns the payment-failed page although the mandate exists.

**Evidence** [gocardless_confirmation.py L34–71](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L34-L71) `confirm_payment`; [gocardless_settings.py L129–143](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L129-L143) `GoCardlessSettings.create_charge_on_gocardless`

---

<a id="p-gateways-276"></a>

### P-GATEWAYS-276 · Razorpay submission does no checks of its own

`permission` · trigger `api:payments.templates.pages.razorpay_checkout.make_payment` · applies to Razorpay Settings, Integration Request · confidence high

The Razorpay submission endpoint is open to guests. The posted payment id, reference type, reference name and `token` overwrite any keys of the same names in the parsed `options`, and the result goes to Razorpay Settings `create_request`. That loads the Integration Request named by `token`, sets it to Queued with the posted data and authorizes the payment. The endpoint itself checks no signature, amount or ownership and does not repeat the Cancelled check made by the checkout page. The transaction is then committed explicitly.

**Conditions**

- No sign-in is required.

**Edge cases**

- When `options` is not text, the parsed data starts empty and only the four posted values are used.
- An unknown token is caught inside `create_request`, which logs it and answers with a server error redirect.

**Evidence** [razorpay_checkout.py L66–92](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L66-L92) `make_payment`; [razorpay_settings.py L369–384](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L369-L384) `RazorpaySettings.create_request`

---

<a id="p-gateways-277"></a>

### P-GATEWAYS-277 · Result pages: messages, continue link and automatic redirect

`integration` · trigger `client` · applies to reference document · confidence high

The success page shows the reference document's message, or a default success sentence when there is none; the Continue link is shown only when there is no custom message, and points to the `redirect_to` parameter or the site root. When `redirect_to` is present, the browser also goes there after 4000 milliseconds, whether or not a custom message is shown. The cancelled and failed pages each show a fixed sentence and a Continue link to `redirect_to` or the site root, with no automatic redirect.

**Edge cases**

- `redirect_to` is taken from the address and is not restricted to this site.

**Evidence** [payment-success.html L11–33](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment-success.html#L11-L33) `<module>`; [payment-cancel.html L11–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment-cancel.html#L11-L13) `<module>`; [payment-failed.html L11–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment-failed.html#L11-L13) `<module>`; [payment_success.py L9–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_success.py#L9-L14) `get_context`; [payment_cancel.py L7–13](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/payment_cancel.py#L7-L13) `get_context`

---

<a id="p-gateways-278"></a>

### P-GATEWAYS-278 · Paytm form is posted automatically

`integration` · trigger `client` · applies to Paytm Settings, Integration Request · confidence high

The Paytm checkout page holds a hidden form with one field for every entry of the signed parameters (`payment_details`), posting to the configured Paytm address (`url`). The browser submits it automatically once the page has been parsed, without any action by the payer.

**Evidence** [paytm_checkout.html L11–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/paytm_checkout.html#L11-L27) `<module>`; [paytm_checkout.py L24–26](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/paytm_checkout.py#L24-L26) `get_context`

---

<a id="p-gateways-279"></a>

### P-GATEWAYS-279 · Stripe submission: account choice and subscription branch

`permission` · trigger `api:payments.templates.pages.stripe_checkout.make_payment` · applies to Stripe Settings, Payment Request, Integration Request · confidence high

The Stripe submission endpoint is open to guests and takes the account from the posted `payment_gateway`, falling back to the reference document's gateway when it is empty. The posted gateway is not compared with the reference document's own. A subscription reference is loaded and its `create_subscription` is run with provider stripe, the resolved controller and the data; any other reference is charged through that Stripe Settings record using the amount and currency contained in the posted data. Nothing here compares them with the reference document. The posted data gains `stripe_token_id` before it is used, and the transaction is committed after the charge or subscription step.

**Conditions**

- No sign-in is required.

**Edge cases**

- Although the reference arguments are optional in the signature, the subscription test reads the document type, so a call without `reference_doctype` is not handled.

**Porting notes**

- The amount and currency come from the client and are not checked against the reference document.

**Formula**

charged minor units = integer part of (number value of posted `amount` × 100)

**Evidence** [stripe_checkout.py L72–95](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L72-L95) `make_payment`; [stripe_settings.py L280–284](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L280-L284) `get_gateway_controller`; [stripe_settings.py L223–225](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L223-L225) `StripeSettings.create_charge_on_stripe`

---

<a id="p-gateways-280"></a>

### P-GATEWAYS-280 · Paymob callback signature check outcome

`validation` · trigger `called-by:paymob_settings.callback` · applies to Integration Request, Paymob Settings · confidence high

The Paymob callback reads the `hmac` value from the query string or, failing that, the form, and checks the JSON body against it before anything else is done. The Paymob callback accepts a notification only when the validator's `is_valid` is true for the received `hmac` and the JSON body. The computed lower-case hexadecimal text and the received text are compared by plain inequality, so a signature sent in upper case does not match. A body that is not a dictionary or has an unrecognised `type` is invalid without any signature being computed.

**Refused when**

- No `hmac` value arrives with the call: the callback raises an error that its own handler logs, no record is changed and the sender gets no error response.
- The `is_valid` check of the received signature against the body is false: the callback raises an error that its own handler logs, no record is changed and the sender gets no error response.

**Porting notes**

- The comparison is not constant-time.

**Evidence** [hmac_validator.py L146–168](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L146-L168) `HMACValidator.is_valid`; [hmac_validator.py L36–43](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L36-L43) `HMACValidator._calculate_hmac`; [paymob_settings.py L159–172](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L159-L172) `callback`; [paymob_settings.py L220–221](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L220-L221) `callback`; [paymob_settings.py L158–172](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L158-L172) `callback`

---

<a id="p-gateways-281"></a>

### P-GATEWAYS-281 · Installation is skipped on a framework without custom modules

`validation` · trigger `called-by:before_install hook` · applies to Module Def · confidence high

Before the app is installed, the Module Def document type is checked for a field `custom`. When it is missing the hook returns false, and the framework installer then stops installing this app without raising an error. When the field exists nothing is returned and installation continues.

**Evidence** [utils.py L194–204](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L194-L204) `before_install`; [hooks.py L66–66](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L66-L66) `<module>`; [installer.py L338–341](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/installer.py#L338-L341) `install_app`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-282"></a>

### P-GATEWAYS-282 · How a Paymob service address is built

`integration` · trigger `called-by:Paymob connection, order and payment key code` · applies to Paymob Settings · confidence high

A Paymob address is the base address followed by the path held in the attribute named by the endpoint, and the placeholders in the combined text are then filled from the keyword arguments. Arguments with no placeholder are ignored; a placeholder with no argument, or an unknown endpoint name, raises an error. Values are inserted without URL encoding.

**Evidence** [paymob_urls.py L33–35](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/paymob_urls.py#L33-L35) `PaymobUrls.get_url`

---

<a id="p-gateways-283"></a>

### P-GATEWAYS-283 · What the ERPNext import guard converts

`validation` · trigger `called-by:M-Pesa code that imports ERPNext` · applies to Mpesa Settings · confidence high

The guard converts only an import failure raised by the code run inside it into a refusal titled as a missing ERPNext app, with a message linking to the marketplace and the source repository. Every other error raised inside it passes through unchanged. It checks nothing in advance, so work done before the failing import is not undone by the guard itself.

**Refused when**

- An import inside the guarded block fails; the user is told that the erpnext app is not installed and where to get it.

**Evidence** [utils.py L207–217](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L207-L217) `erpnext_app_import_guard`; [mpesa_settings.py L19–19](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L19-L19) `<module>`

---
