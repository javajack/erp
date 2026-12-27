---
title: "P-GATEWAYS: rules 135 to 256"
description: "Rule catalogue for Payment gateway integrations, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Payment gateway integrations](/kb/payments/p-gateways/). Source: `frappe/payments` at `ab836837e5dd`.

<a id="p-gateways-135"></a>

### P-GATEWAYS-135 · Saving Mpesa settings sets up gateway and mode of payment

`automation` · trigger `on_update` · applies to Mpesa Settings, Payment Gateway, Mode of Payment · confidence high

On save, the point of sale custom fields are created when ERPNext is installed. A Payment Gateway named Mpesa- followed by `payment_gateway_name` is created if missing, the `payment_gateway_enabled` hook is called with payment channel Phone, a mode of payment of type Phone is ensured for that gateway, and the database transaction is committed explicitly. Only the creation of the custom fields depends on ERPNext being installed: the mode of payment step runs on every save and requires ERPNext. ERPNext listens to the enabled hook and creates the gateway account, which that step then looks up. Saving sends no request to Mpesa to check the credentials.

**Refused when**

- ERPNext cannot be imported in the mode of payment step; the user is told the erpnext app is not installed.

**Porting notes**

- The commit inside a save means later failures in the same request cannot undo it.

**Evidence** [mpesa_settings.py L33–50](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L33-L50) `MpesaSettings.on_update`; [utils.py L207–217](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/utils/utils.py#L207-L217) `erpnext_app_import_guard`; [mpesa_settings.py L366–368](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L366-L368) `create_mode_of_payment`; [hooks.py L629–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L629) `<module>`

---

<a id="p-gateways-136"></a>

### P-GATEWAYS-136 · One express request is sent per split amount

`integration` · trigger `called-by:erpnext Payment Request.request_phone_payment` · applies to Mpesa Settings, Payment Request, Integration Request · confidence high

A phone payment request is split into amounts and, for each amount in order, a new random callback token is generated, its hash is stored with the request values as `callback_token_hash`, an express push is sent with that `request_amount` and the answer is recorded under its `CheckoutRequestID`.

**Conditions**

- The ERPNext Payment Request has already checked the currency.

**Edge cases**

- A refusal for one part stops the loop; earlier parts have already been sent to the payer phone.
- The caller passes `request_amount` as the request `grand_total` when it has no Completed Integration Request, and otherwise as the sum of the `request_amount` values of the Completed ones. A repeated request therefore asks again for the sum already paid, not for the unpaid remainder.

**Evidence** [mpesa_settings.py L52–62](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L52-L62) `MpesaSettings.request_for_payment`; [payment_request.py L374–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L374-L387) `PaymentRequest.get_request_amount`; [payment_request.py L356–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L356-L372) `PaymentRequest.request_phone_payment`

---

<a id="p-gateways-137"></a>

### P-GATEWAYS-137 · Amounts above the transaction limit are split

`calculation` · trigger `called-by:MpesaSettings.request_for_payment` · applies to Mpesa Settings · confidence high

If the requested amount is greater than `transaction_limit`, it is split into as many requests as the ceiling of amount divided by limit; each is the limit except the last, which is the remainder. An amount equal to or below the limit is sent as one request.

**Settings**

- `transaction_limit` is the largest amount of one request.

**Edge cases**

- A zero limit with a positive amount fails with a division error.
- The parts are not rounded, so the last part carries any floating point difference.

**Formula**

n = ceil(amount / limit); each part i &lt; n equals limit; the last part equals amount - limit x (n - 1)

**Evidence** [mpesa_settings.py L64–82](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L64-L82) `MpesaSettings.split_request_amount_according_to_transaction_limit`

---

<a id="p-gateways-138"></a>

### P-GATEWAYS-138 · Mpesa acknowledgements are logged and errors refused

`integration` · trigger `called-by:request_for_payment, get_account_balance_info` · applies to Integration Request · confidence high

An answer containing `requestId` is an error: it is logged under that identifier together with the error and then refused with the provider `errorMessage`. Otherwise the answer identifier (checkout or conversation identifier) names the log. An Integration Request of type Host for service Mpesa is created only if none with that name exists.

**Refused when**

- The provider answer carries an error; the provider error message is shown under the title Transaction Error.

**Porting notes**

- The error log record is written before the refusal and can be lost if the request transaction rolls back.
- Creating the log commits the transaction, so the log of a refused request remains after the refusal.

**Evidence** [mpesa_settings.py L97–112](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L97-L112) `MpesaSettings.handle_api_response`; [utils.py L164–212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/utils.py#L164-L212) `create_request_log`

---

<a id="p-gateways-139"></a>

### P-GATEWAYS-139 · Express push uses the account named by the gateway

`integration` · trigger `called-by:MpesaSettings.request_for_payment` · applies to Mpesa Settings · confidence high

The Mpesa Settings record is the gateway name without its first six characters (the Mpesa- prefix). The connector authenticates with that record's `consumer_key` and decrypted `consumer_secret` (see [P-GATEWAYS-127](/kb/rules/p-gateways-1/#p-gateways-127) and [P-GATEWAYS-128](/kb/rules/p-gateways-1/#p-gateways-128)). Environment is production when `sandbox` is unset. The business shortcode is `business_shortcode` in production and `till_number` in the sandbox. The till number is also the reference code, the description is POS Payment, the pass key is the decrypted `online_passkey` and the amount is `request_amount`.

**Settings**

- `sandbox` selects the environment.

**Edge cases**

- The number charged is taken from the `sender` value (the Payment Request recipient field), not from `phone_number`.

**Porting notes**

- The callback address is the site address followed by the verify_transaction method path and the callback token as a query value.

**Evidence** [mpesa_settings.py L115–148](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L115-L148) `generate_stk_push`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="p-gateways-140"></a>

### P-GATEWAYS-140 · Express push failures are reported generically

`validation` · trigger `called-by:MpesaSettings.request_for_payment` · applies to Mpesa Settings · confidence high

Any exception while preparing or sending the express push is logged and replaced by one refusal that asks the user to check the Mpesa configuration in the error logs.

**Refused when**

- Any failure while building or sending the request; the user is told there is a problem with the Mpesa configuration.

**Evidence** [mpesa_settings.py L149–154](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L149-L154) `generate_stk_push`

---

<a id="p-gateways-141"></a>

### P-GATEWAYS-141 · Phone numbers get the Kenyan country code

`defaulting` · trigger `called-by:generate_stk_push` · applies to Mpesa Settings · confidence high

The payer number is turned into text, all leading zeros are removed and 254 is put in front.

**Edge cases**

- A number that already starts with the country code or a plus sign is not recognised and gets a second prefix or keeps the sign.
- A missing number becomes the text 254None, which then fails the integer conversion in the push request.

**Formula**

msisdn = "254" + number without leading zeros

**Evidence** [mpesa_settings.py L157–159](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L157-L159) `sanitize_mobile_number`; [mpesa_connector.py L130–132](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_connector.py#L130-L132) `MpesaConnector.stk_push`

---

<a id="p-gateways-142"></a>

### P-GATEWAYS-142 · Express callback is authenticated and replay safe

`permission` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.verify_transaction (guests allowed)` · applies to Integration Request · confidence high

The callback body `Body.stkCallback` must carry a `CheckoutRequestID` that is text. The Integration Request of that name is loaded and the callback token is checked against the hash stored in its data. If its status is no longer Queued the callback is ignored silently.

**Refused when**

- The checkout identifier is not a text value; the callback is refused as an invalid identifier.

**Edge cases**

- No request with that name raises a not found error.

**Porting notes**

- The status test has no row lock, so two simultaneous callbacks could both pass.

**Evidence** [mpesa_settings.py L163–177](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L163-L177) `verify_transaction`

---

<a id="p-gateways-143"></a>

### P-GATEWAYS-143 · Successful phone payment totals the parts and authorizes the request

`state` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.verify_transaction` · applies to Integration Request, Payment Request, POS Invoice · confidence high

For result code 0 with a reference document, the paid amount and receipt number are read from the callback items. They are added to the amounts and receipts of the other Completed requests for the same reference. When the total is greater than or equal to the reference `grand_total`, the reference `on_payment_authorized` method is run with Completed and the outcome counts as success. In every case the joined receipt numbers (separated by comma and space) are written to `mpesa_receipt_number` of the POS Invoice named by `reference_name`, and the request is marked Completed with the callback stored.

**Conditions**

- `ResultCode` equals 0.
- The request has a reference document type and name.

**Edge cases**

- A part payment is marked Completed and its receipt saved without authorizing the document.
- Without a reference document nothing changes and the request stays Queued.

**Porting notes**

- The total is computed from other requests already Completed, without a lock. Callbacks for two parts that are processed at the same time may each miss the other, so that neither reaches the total.

**Formula**

total_paid = amount + sum(amounts of other completed requests)

**Evidence** [mpesa_settings.py L179–204](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L179-L204) `verify_transaction`; [integration_request.py L55–60](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/integration_request/integration_request.py#L55-L60) `IntegrationRequest.handle_success`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-144"></a>

### P-GATEWAYS-144 · Failed or unprocessable phone payment

`state` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.verify_transaction` · applies to Integration Request · confidence high

If processing a successful callback raises, the request is marked Failed with the callback stored and the error logged. A callback with a result code other than 0 marks the request Failed the same way.

**Edge cases**

- Changes made before the exception are not explicitly rolled back.

**Evidence** [mpesa_settings.py L205–210](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L205-L210) `verify_transaction`; [integration_request.py L62–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/integration_request/integration_request.py#L62-L67) `IntegrationRequest.handle_failure`

---

<a id="p-gateways-145"></a>

### P-GATEWAYS-145 · Point of sale screen is told the phone payment outcome

`integration` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.verify_transaction` · applies to POS Invoice · confidence high

After a callback is processed, the event `process_phone_payment` is published for the POS Invoice named by `payment_reference`, to the owner of the Integration Request, with the total paid (0 when it was not computed), the success flag and, for a non-zero result code, the provider `ResultDesc` as failure message.

**Edge cases**

- If the reference document was authorized and a later write raised, the screen is told success although the request is marked Failed.

**Evidence** [mpesa_settings.py L179–181](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L179-L181) `verify_transaction`; [mpesa_settings.py L212–224](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L212-L224) `verify_transaction`

---

<a id="p-gateways-146"></a>

### P-GATEWAYS-146 · Callback token hashing

`calculation` · trigger `called-by:request_for_payment, get_account_balance_info, validate_callback_token` · applies to Mpesa Settings · confidence high

Callback tokens are stored only as their SHA-256 hex digest.

**Formula**

stored = sha256(token) in hex

**Evidence** [mpesa_settings.py L227–228](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L227-L228) `get_callback_token_hash`

---

<a id="p-gateways-147"></a>

### P-GATEWAYS-147 · Mpesa callbacks must carry the token of their request

`permission` · trigger `called-by:verify_transaction, process_balance_info` · applies to Mpesa Settings · confidence high

The token is read from the `token` query parameter of the current request. The callback is accepted only when a token was sent, a hash was stored and the hash of the sent token equals it in constant time; otherwise an authentication error is raised.

**Refused when**

- The token is missing or wrong, no hash was stored, or there is no HTTP request; the callback is refused as an invalid token.

**Evidence** [mpesa_settings.py L231–238](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L231-L238) `validate_callback_token`

---

<a id="p-gateways-148"></a>

### P-GATEWAYS-148 · Other completed payments of the same reference

`calculation` · trigger `called-by:verify_transaction` · applies to Integration Request · confidence high

All Integration Requests with the same reference type and name, status Completed and a name different from the current checkout are read. From each stored `output` the Amount and MpesaReceiptNumber items are collected into two lists.

**Edge cases**

- The service of the request is not filtered.
- A completed request without that output structure raises an error.

**Evidence** [mpesa_settings.py L241–263](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L241-L263) `get_completed_integration_requests_info`

---

<a id="p-gateways-149"></a>

### P-GATEWAYS-149 · Balance enquiry request parameters

`integration` · trigger `called-by:get_account_balance_info` · applies to Mpesa Settings · confidence high

The named Mpesa Settings record gives the environment, consumer key and secret. The query sends `initiator_name`, `security_credential`, `till_number`, identifier type 4, the record name as remarks and the process_balance_info address with the callback token as both timeout and result address. Any exception is logged and the user is asked to check the configuration.

**Refused when**

- Any failure during the enquiry; the user is asked to check the configuration and retry.

**Evidence** [mpesa_settings.py L266–294](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L266-L294) `get_account_balance`

---

<a id="p-gateways-150"></a>

### P-GATEWAYS-150 · Balance result is stored on the settings record

`state` · trigger `api:payments.payment_gateways.doctype.mpesa_settings.mpesa_settings.process_balance_info` · applies to Mpesa Settings, Integration Request · confidence high

For result code 0, the AccountBalance result parameter is formatted and written to `account_balance` of the referenced record, the request is marked successful and the event `refresh_mpesa_dashboard` is published with `user` taken from the `owner` value of the logged data. A failure in this processing, or any other result code, marks the request Failed.

**Conditions**

- `ResultCode` equals 0 for the success path.

**Refused when**

- The `ConversationID` is not text; the callback is refused as an invalid conversation identifier.

**Edge cases**

- The data logged by the manual enquiry has no top-level `owner` value, so the event is published without a specific user.

**Evidence** [mpesa_settings.py L313–334](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L313-L334) `process_balance_info`; [mpesa_settings.py L86–92](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L86-L92) `MpesaSettings.get_account_balance_info`; [mpesa_settings.py L300–304](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L300-L304) `process_balance_info`

---

<a id="p-gateways-151"></a>

### P-GATEWAYS-151 · Balance text is converted to a structure

`calculation` · trigger `called-by:process_balance_info` · applies to Mpesa Settings · confidence high

The balance text is split on ampersands into accounts and each account on vertical bars. The first part is the account name; the third to sixth parts are the current, available, reserved and uncleared balances, each formatted as KES money. The second part is ignored. The result is stored as JSON text keyed by account name.

**Edge cases**

- An account with fewer than six parts raises an error.

**Evidence** [mpesa_settings.py L337–356](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L337-L356) `format_string_to_json`

---

<a id="p-gateways-152"></a>

### P-GATEWAYS-152 · Callback item lookup

`calculation` · trigger `called-by:verify_transaction, process_balance_info` · applies to Mpesa Settings · confidence high

A value is found by scanning a list of items for the first whose key field equals the wanted key and taking its `Value`. If no item matches, nothing is returned.

**Evidence** [mpesa_settings.py L359–363](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L359-L363) `fetch_param_value`

---

<a id="p-gateways-153"></a>

### P-GATEWAYS-153 · Mode of payment for a gateway

`automation` · trigger `called-by:MpesaSettings.on_update` · applies to Mode of Payment, Payment Gateway Account · confidence high

ERPNext must be present. If no Mode of Payment named after the gateway exists and the gateway has a Payment Gateway Account, an enabled Mode of Payment of the given type (default General) is inserted, ignoring permissions, with one account row for the default company using that account. If it already exists it is returned unchanged; with neither, nothing is created.

**Edge cases**

- The gateway account is looked up by gateway only, not by company.

**Evidence** [mpesa_settings.py L366–395](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L366-L395) `create_mode_of_payment`

---

<a id="p-gateways-154"></a>

### P-GATEWAYS-154 · Paymob token reuse

`defaulting` · trigger `called-by:get_payment_url, create_order` · applies to Paymob Settings · confidence high

The stored token is reused when it exists, `expires_in` is set and now plus 2 minutes is earlier than the expiry; otherwise a new token is fetched.

**Evidence** [paymob_settings.py L51–62](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L51-L62) `PaymobSettings.get_valid_token`

---

<a id="p-gateways-155"></a>

### P-GATEWAYS-155 · Paymob payment address needs an order and amount

`validation` · trigger `called-by:reference documents (get_payment_url)` · applies to Paymob Settings · confidence high

A Paymob payment address requires a non-empty `order_id` and a non-empty `amount`; a zero number counts as empty.

**Refused when**

- The order identifier or amount is missing; the error is caught by the same function and reported as a generic failure.

**Evidence** [paymob_settings.py L64–69](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L64-L69) `PaymobSettings.get_payment_url`

---

<a id="p-gateways-156"></a>

### P-GATEWAYS-156 · Paymob billing data is mostly placeholder

`defaulting` · trigger `called-by:PaymobSettings.get_payment_url` · applies to Paymob Settings · confidence high

The billing data sends the payer e-mail, the first and last words of `payer_name` as first and last name, a fixed phone number, city Cairo, country EG and NA for all other address parts.

**Edge cases**

- A single word name is used as both first and last name.
- A missing payer name raises an error.

**Evidence** [paymob_settings.py L71–86](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L71-L86) `PaymobSettings.get_payment_url`

---

<a id="p-gateways-157"></a>

### P-GATEWAYS-157 · Paymob payment key and iframe address

`integration` · trigger `called-by:PaymobSettings.get_payment_url` · applies to Paymob Settings · confidence high

A payment key is requested with a valid token, `amount_cents` equal to the amount times 100 truncated to a whole number and sent as text, expiration 3600, the order identifier, currency (EGP only when no currency value was supplied), the billing data and `integration_id` from `payment_integration`. The result is the Paymob iframe address for the `iframe` setting with the returned token.

**Refused when**

- Paymob returns nothing or no token; the retrieval failure is raised and then reported generically.

**Edge cases**

- This path writes no Integration Request and stores no redirect address, so the later callback finds no request for the order unless one was recorded by another path.

**Open questions**

- The order identifier sent here is the caller value; no Paymob order is created by this path and no Integration Request is written, so the callback may not find a record.

**Formula**

amount_cents = integer part of (amount x 100)

**Evidence** [paymob_settings.py L88–108](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L88-L108) `PaymobSettings.get_payment_url`

---

<a id="p-gateways-158"></a>

### P-GATEWAYS-158 · Paymob payment address failures

`validation` · trigger `called-by:PaymobSettings.get_payment_url` · applies to Paymob Settings · confidence high

Any error while building the Paymob payment address is logged and replaced by one refusal.

**Refused when**

- Any failure during address generation; the user is told the Paymob payment address could not be generated.

**Evidence** [paymob_settings.py L110–112](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L110-L112) `PaymobSettings.get_payment_url`

---

<a id="p-gateways-159"></a>

### P-GATEWAYS-159 · Paymob order request is logged and prepared

`integration` · trigger `called-by:no caller found in the package` · applies to Paymob Settings · confidence high

Creating a Paymob order first writes an Integration Request for service Paymob with the supplied values, obtains a valid token and prepares `amount_cents` as the amount cut to a whole number and then multiplied by 100, so any fraction of the currency unit is lost. Currency defaults to EGP, `delivery_needed` to false (sent as lower case text) and `items` to an empty list.

**Edge cases**

- The amount is converted to a whole number directly, so a decimal amount given as text raises; the log is written and the token fetched outside the guarded block, so those failures are not replaced by the order message.

**Open questions**

- Who calls this method in an installation is not shown by the package.

**Formula**

amount_cents = integer part of amount x 100

**Evidence** [paymob_settings.py L114–131](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L114-L131) `PaymobSettings.create_order`

---

<a id="p-gateways-160"></a>

### P-GATEWAYS-160 · Paymob order identifier is saved on the request

`state` · trigger `called-by:PaymobSettings.create_order` · applies to Integration Request · confidence high

The order is posted to Paymob. The returned `id` is stored as text `paymob_order_id` in the request data, the request is saved ignoring permissions and committed, and the order with the request name added is returned. Any failure, including an answer without an id, is logged and refused.

**Refused when**

- Paymob returns no order identifier; the order creation failure is raised and then caught by the same function.
- Any failure in the order step; the user is told the order could not be created.

**Evidence** [paymob_settings.py L133–155](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L133-L155) `PaymobSettings.create_order`

---

<a id="p-gateways-161"></a>

### P-GATEWAYS-161 · Paymob success test

`calculation` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.callback` · applies to Integration Request · confidence high

A transaction is successful only when `obj.success` is true, `obj.pending` is false, the order `payment_status` upper-cased equals PAID and the `txn_response_code` upper-cased equals APPROVED. The payment and order identifiers and the capture status `migs_order.status` are also read.

**Evidence** [paymob_settings.py L174–189](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L174-L189) `callback`

---

<a id="p-gateways-162"></a>

### P-GATEWAYS-162 · Paymob callback is matched to its request

`integration` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.callback` · applies to Integration Request · confidence high

The order identifier is required. The Integration Request for it is found and its data gains `paymob_payment_id` and `order_id`.

**Refused when**

- The body has no order identifier; processing stops.

**Edge cases**

- A card token or delivery status notification that passes the signature check but has no `order.id` inside `obj` stops here.

**Evidence** [paymob_settings.py L191–204](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L191-L204) `callback`

---

<a id="p-gateways-163"></a>

### P-GATEWAYS-163 · Paymob result updates the request

`state` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.callback` · applies to Integration Request · confidence high

For a successful transaction the request becomes Completed only when the capture status is CAPTURED (otherwise its status is left as is); it is saved, committed and the success handling runs. For an unsuccessful one, `error` records the payment status and response code, the request is saved, committed and logged, and its status is not changed. Any exception in the whole callback is only logged.

**Refused when**

- No `hmac` value arrives with the call; processing stops and the refusal is only logged.
- The signature does not match the body; processing stops and the refusal is only logged.

**Edge cases**

- Success handling runs even when the capture status is not CAPTURED.
- Repeated callbacks are not rejected, so success handling can run again.
- The paid amount is not compared with the amount of the order.

**Evidence** [paymob_settings.py L206–224](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L206-L224) `callback`; [paymob_settings.py L158–172](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L158-L172) `callback`

---

<a id="p-gateways-164"></a>

### P-GATEWAYS-164 · Finding the request of a Paymob order

`integration` · trigger `called-by:callback` · applies to Integration Request · confidence high

Integration Requests of service Paymob whose data text contains the `paymob_order_id` entry for the order are searched, newest creation first, and the first is loaded.

**Refused when**

- No request matches; an error says none was found for the order.

**Porting notes**

- The lookup is a text match on serialized JSON and depends on the exact formatting.

**Evidence** [paymob_settings.py L227–243](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L227-L243) `get_integration_request`

---

<a id="p-gateways-165"></a>

### P-GATEWAYS-165 · Paymob success handling notifies the reference document

`integration` · trigger `called-by:callback` · applies to reference document · confidence high

When the stored data names a reference document type and name, its `on_payment_authorized` method runs with Completed, errors being only logged; a non-empty result replaces `redirect_to`. A payment-success address with the document and optional redirect is built and returned with status Completed.

**Edge cases**

- The data must contain the keys `redirect_to`, `reference_doctype` and `reference_docname`.
- The calling callback discards the returned value, so no redirect reaches the payer.

**Evidence** [paymob_settings.py L246–268](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L246-L268) `handle_payment_success`

---

<a id="p-gateways-166"></a>

### P-GATEWAYS-166 · PayPal sandbox mode starts off

`defaulting` · trigger `called-by:document setup` · applies to PayPal Settings · confidence high

Each loaded PayPal Settings object starts with `use_sandbox` set to 0.

**Evidence** [paypal_settings.py L110–111](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L110-L111) `PayPalSettings.__setup__`

---

<a id="p-gateways-167"></a>

### P-GATEWAYS-167 · PayPal sandbox mode is taken from the logged request

`defaulting` · trigger `called-by:get_paypal_and_transaction_details, get_express_checkout_details` · applies to PayPal Settings, Integration Request · confidence high

For a token, `use_sandbox` is set to the integer value of `use_sandbox` stored in the data of the Integration Request of that name, or 0.

**Evidence** [paypal_settings.py L113–115](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L113-L115) `PayPalSettings.setup_sandbox_env`

---

<a id="p-gateways-168"></a>

### P-GATEWAYS-168 · Saving PayPal settings enables the gateway and checks credentials

`validation` · trigger `validate` · applies to PayPal Settings · confidence high

Every validation creates the Payment Gateway PayPal if missing and calls the `payment_gateway_enabled` hook for it, then verifies the credentials unless `flags.ignore_mandatory` is set.

**Edge cases**

- Nothing further happens on update.
- The gateway is created before the credential test, inside the same save, whether or not the test is skipped.

**Evidence** [paypal_settings.py L117–121](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L117-L121) `PayPalSettings.validate`; [paypal_settings.py L123–124](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L123-L124) `PayPalSettings.on_update`

---

<a id="p-gateways-169"></a>

### P-GATEWAYS-169 · PayPal refuses unsupported currencies

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to PayPal Settings, Payment Request · confidence high

A currency not in the PayPal `supported_currencies` list is refused.

**Refused when**

- The currency is not supported; the user is asked to choose another payment method.

**Evidence** [paypal_settings.py L126–132](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L126-L132) `PayPalSettings.validate_transaction_currency`

---

<a id="p-gateways-170"></a>

### P-GATEWAYS-170 · PayPal credentials and endpoint selection

`integration` · trigger `called-by:validate_paypal_credentails, execute_set_express_checkout, callback handlers, validate_ipn_request` · applies to PayPal Settings · confidence high

API calls use `api_username`, the decrypted `api_password`, `signature` and version 98. When `use_sandbox` is on, the three credentials are replaced by the site configuration values `sandbox_api_username`, `sandbox_api_password` and `sandbox_signature`. The sandbox address is used when `paypal_sandbox` or `use_sandbox` is set, the live address otherwise.

**Settings**

- PayPal Settings `paypal_sandbox` selects the sandbox address.

**Evidence** [paypal_settings.py L134–158](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L134-L158) `PayPalSettings.get_paypal_params_and_url`

---

<a id="p-gateways-171"></a>

### P-GATEWAYS-171 · PayPal credential verification

`validation` · trigger `called-by:PayPalSettings.validate` · applies to PayPal Settings · confidence high

A test call is posted with the credential parameters. An answer whose `ACK` is Failure, or any error in the call, refuses the save.

**Refused when**

- The provider acknowledges Failure; this is raised internally.
- Any failure of the test call; the user is told the payment gateway credentials are invalid.

**Evidence** [paypal_settings.py L160–171](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L160-L171) `PayPalSettings.validate_paypal_credentails`

---

<a id="p-gateways-172"></a>

### P-GATEWAYS-172 · PayPal payment address and request log

`integration` · trigger `called-by:reference documents (get_payment_url)` · applies to PayPal Settings, Integration Request · confidence high

`use_sandbox` is taken from the arguments (default 0) and an express checkout is opened. The returned token and correlation identifier are added to the values, which are logged as an Integration Request of service PayPal named by the token. The payer address is the PayPal sandbox or live express checkout page for that token.

**Evidence** [paypal_settings.py L173–192](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L173-L192) `PayPalSettings.get_payment_url`

---

<a id="p-gateways-174"></a>

### P-GATEWAYS-174 · The balance enquiry log keeps a copy of the whole settings record

`integration` · trigger `api:MpesaSettings.get_account_balance_info (document method, from the settings form)` · applies to Mpesa Settings, Integration Request · confidence high

The manual balance enquiry puts every attribute of the in-memory Mpesa Settings record (`vars` of the record) under `doc_details` in the data it logs as an Integration Request. Whatever credential values the record object holds at that moment are therefore copied into the log. The method itself makes no role check beyond what the framework applies to a signed-in document method call.

**Porting notes**

- A re-implementation should log only the record name and the token hash that the callback needs.

**Evidence** [mpesa_settings.py L84–95](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L84-L95) `MpesaSettings.get_account_balance_info`

---

<a id="p-gateways-175"></a>

### P-GATEWAYS-175 · A failed Paymob authentication still overwrites the stored token

`state` · trigger `api:PaymobSettings.refresh_access_token; called-by:PaymobSettings.get_valid_token` · applies to Paymob Settings · confidence high

The token refresh does not check that authentication worked. When the authentication request does not end in the success code, the obtained token is empty, yet `token` is set to that empty value, `expires_in` is set to 50 minutes from now, the record is saved and the empty value is returned. No refusal is raised at this step.

**Conditions**

- The Paymob authentication call failed.

**Edge cases**

- The next use finds no stored token and authenticates again.

**Evidence** [paymob_settings.py L38–49](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L38-L49) `PaymobSettings.refresh_access_token`; [connection.py L53–64](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L53-L64) `AcceptConnection._get_auth_token`; [paymob_settings.py L52–55](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L52-L55) `PaymobSettings.get_valid_token`

---

<a id="p-gateways-176"></a>

### P-GATEWAYS-176 · A partial Paymob credential update is rejected as a whole

`validation` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.update_paymob_settings` · applies to Paymob Settings · confidence high

Because the credential update method writes all of `api_key`, `secret_key`, `public_key`, `hmac`, `iframe` and `payment_integration`, and these are mandatory on Paymob Settings, leaving one out clears a mandatory field and the save fails. Nothing is changed then and the caller receives only the failure text; the cause is neither returned nor logged.

**Evidence** [paymob_settings.py L271–289](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L271-L289) `update_paymob_settings`; [paymob_settings.json L28–83](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.json#L28-L83) `<module>`

---

<a id="p-gateways-177"></a>

### P-GATEWAYS-177 · The Paymob controller has no currency check and registers no Payment Gateway

`integration` · trigger `called-by:ERPNext PaymentRequest.get_payment_url` · applies to Paymob Settings, Payment Request · confidence medium

The Paymob Settings class defines token, payment address and order methods only: it has no `validate_transaction_currency` method, no list of supported currencies and no save handler that creates a Payment Gateway record or announces that the gateway is enabled. The ERPNext Payment Request calls `validate_transaction_currency` on every controller before asking for an address, so that standard flow cannot complete with this controller as written.

**Edge cases**

- A Payment Gateway record for Paymob has to be created by other means.

**Open questions**

- Whether an application outside these sources adds the missing method or gateway record.

**Evidence** [paymob_settings.py L19–66](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L19-L66) `PaymobSettings`; [payment_request.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L428-L431) `PaymentRequest.get_payment_url`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-178"></a>

### P-GATEWAYS-178 · Paymob API object construction

`integration` · trigger `called-by:PaymobSettings.refresh_access_token` · applies to Paymob Settings · confidence high

Creating the Accept API object opens a connection, which authenticates with Paymob at once, loads Paymob Settings and prepares the service addresses.

**Evidence** [accept_api.py L14–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/accept_api.py#L14-L23) `AcceptAPI.__init__`

---

<a id="p-gateways-179"></a>

### P-GATEWAYS-179 · Paymob authentication token accessor

`integration` · trigger `called-by:PaymobSettings.refresh_access_token` · applies to Paymob Settings · confidence high

The token returned is the one obtained when the connection was created; it is empty when authentication failed.

**Evidence** [accept_api.py L25–30](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/accept_api.py#L25-L30) `AcceptAPI.retrieve_auth_token`; [connection.py L61–64](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L61-L64) `AcceptConnection._get_auth_token`

---

<a id="p-gateways-180"></a>

### P-GATEWAYS-180 · Paymob payment intention

`integration` · trigger `called-by:no caller found in the package` · applies to Paymob Settings · confidence high

A payment intention posts the supplied data as JSON to the intention address with a Token authorization header built from the decrypted `secret_key`. On success code the answer data is returned as the intention; otherwise an empty dictionary, together with the code and feedback.

**Evidence** [accept_api.py L32–55](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/accept_api.py#L32-L55) `AcceptAPI.create_payment_intent`

---

<a id="p-gateways-181"></a>

### P-GATEWAYS-181 · Paymob transaction retrieval

`integration` · trigger `called-by:no caller found in the package` · applies to Paymob Settings · confidence high

A transaction is read by identifier; on success the data and a success message are returned, otherwise no transaction, with the code and feedback.

**Evidence** [accept_api.py L57–73](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/accept_api.py#L57-L73) `AcceptAPI.retrieve_transaction`

---

<a id="p-gateways-182"></a>

### P-GATEWAYS-182 · Paymob iframe address helper

`integration` · trigger `called-by:no caller found in the package` · applies to Paymob Settings · confidence high

The iframe address is built with the configured `iframe` of the settings and the given payment token; the iframe identifier argument is ignored.

**Evidence** [accept_api.py L75–79](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/accept_api.py#L75-L79) `AcceptAPI.retrieve_iframe`

---

<a id="p-gateways-183"></a>

### P-GATEWAYS-183 · Paymob connection setup

`integration` · trigger `called-by:AcceptAPI.__init__` · applies to Paymob Settings · confidence high

A connection opens an HTTP session, fetches the authentication token and then sets JSON content type and the raw token as the Authorization header for later requests.

**Evidence** [connection.py L24–34](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L24-L34) `AcceptConnection.__init__`; [connection.py L36–45](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L36-L45) `AcceptConnection._get_headers`

---

<a id="p-gateways-184"></a>

### P-GATEWAYS-184 · Paymob authentication by API key

`integration` · trigger `called-by:AcceptConnection.__init__` · applies to Paymob Settings · confidence high

The decrypted `api_key` of Paymob Settings is posted to the authentication address. The token is taken from the answer only when the request succeeded; otherwise there is no token and no error is raised.

**Evidence** [connection.py L47–64](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L47-L64) `AcceptConnection._get_auth_token`

---

<a id="p-gateways-185"></a>

### P-GATEWAYS-185 · Paymob request execution and error codes

`integration` · trigger `called-by:AcceptConnection.get, AcceptConnection.post` · applies to Paymob Settings · confidence high

Each request has a 90 second timeout. The answer is parsed as JSON before the HTTP status is checked. A JSON parse failure, an HTTP error status, another request failure and any other exception each return their own code and feedback (the HTTP error keeps the parsed data) instead of raising; success returns the success code with data and status.

**Edge cases**

- A non-JSON error page is reported as a parse failure, not as an HTTP failure.

**Evidence** [connection.py L66–115](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L66-L115) `AcceptConnection._process_request`

---

<a id="p-gateways-186"></a>

### P-GATEWAYS-186 · Paymob GET and POST wrappers

`integration` · trigger `called-by:AcceptAPI, AcceptConnection` · applies to Paymob Settings · confidence high

GET and POST calls go through the common request processing with the connection session, so they share its timeout and error codes.

**Evidence** [connection.py L117–126](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L117-L126) `AcceptConnection.get`; [connection.py L128–137](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/connection.py#L128-L137) `AcceptConnection.post`

---

<a id="p-gateways-187"></a>

### P-GATEWAYS-187 · Paymob HMAC validator inputs

`integration` · trigger `called-by:callback` · applies to Paymob Settings · confidence high

The validator keeps the received HMAC and the callback body; when the body is a dictionary it also keeps its `obj` part.

**Evidence** [hmac_validator.py L11–23](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L11-L23) `HMACValidator.__init__`

---

<a id="p-gateways-188"></a>

### P-GATEWAYS-188 · Fields signed in a transaction callback

`calculation` · trigger `called-by:HMACValidator.is_valid` · applies to Paymob Settings · confidence high

For a transaction callback the signed values, in order, are: `amount_cents`, `created_at`, `currency`, `error_occured`, `has_parent_transaction`, `id`, `integration_id`, `is_3d_secure`, `is_auth`, `is_capture`, `is_refunded`, `is_standalone_payment`, `is_voided`, the order `id`, `owner`, `pending`, the source data `pan`, `sub_type` and `type`, and `success`. An `obj` that is not a dictionary gives an empty result.

**Edge cases**

- An `order` or `source_data` entry that is present but empty of an object (null) is not replaced by the default and raises instead of giving a result.

**Evidence** [hmac_validator.py L69–101](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L69-L101) `HMACValidator._generate_transaction_processed_hmac`

---

<a id="p-gateways-189"></a>

### P-GATEWAYS-189 · Fields signed in a card token callback

`calculation` · trigger `called-by:HMACValidator.is_valid` · applies to Paymob Settings · confidence high

For a card token callback the signed values, in order, are `card_subtype`, `created_at`, `email`, `id`, `masked_pan`, `merchant_id`, `order_id` and `token`; a non-dictionary `obj` gives an empty result.

**Evidence** [hmac_validator.py L103–123](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L103-L123) `HMACValidator._generate_card_token_processed_hmac`

---

<a id="p-gateways-190"></a>

### P-GATEWAYS-190 · Fields signed in a delivery status callback

`calculation` · trigger `called-by:HMACValidator.is_valid` · applies to Paymob Settings · confidence high

For a delivery status callback the signed values, in order, are `order_id`, `order_delivery_status`, `merchant_id`, `merchant_name` and `updated_at`; a non-dictionary `obj` gives an empty result.

**Evidence** [hmac_validator.py L125–142](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L125-L142) `HMACValidator._generate_delivery_status_processed_hmac`

---

<a id="p-gateways-191"></a>

### P-GATEWAYS-191 · Saving Stripe settings registers the gateway and checks keys

`automation` · trigger `on_update` · applies to Stripe Settings · confidence high

Each save creates, if missing, a Payment Gateway named Stripe- followed by `gateway_name`, calls the `payment_gateway_enabled` hook, and then verifies the credentials unless `flags.ignore_mandatory` is set.

**Porting notes**

- Verification runs after the gateway records are written and relies on rollback if it fails.

**Evidence** [stripe_settings.py L154–162](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L154-L162) `StripeSettings.on_update`

---

<a id="p-gateways-192"></a>

### P-GATEWAYS-192 · Stripe key verification

`validation` · trigger `called-by:StripeSettings.on_update` · applies to Stripe Settings · confidence high

When both `publishable_key` and `secret_key` are filled, a test read of the Stripe charges list is made with the decrypted secret key. The publishable key is not itself verified. With either key empty nothing is checked.

**Refused when**

- The test request raises; the user is told the publishable or secret key seems wrong.

**Evidence** [stripe_settings.py L164–174](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L164-L174) `StripeSettings.validate_stripe_credentails`

---

<a id="p-gateways-193"></a>

### P-GATEWAYS-193 · Stripe refuses unsupported currencies

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to Stripe Settings, Payment Request · confidence high

A currency not listed in the Stripe `supported_currencies` is refused.

**Refused when**

- The currency is not supported; the user is asked to choose another payment method.

**Evidence** [stripe_settings.py L176–182](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L176-L182) `StripeSettings.validate_transaction_currency`

---

<a id="p-gateways-194"></a>

### P-GATEWAYS-194 · Stripe minimum charge amount

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to Stripe Settings, Payment Request · confidence high

If the currency has an entry in the minimum charge table and the amount (converted to a number) is strictly below it, the payment is refused. Currencies without an entry have no minimum.

**Refused when**

- The amount is below the minimum for its currency; the message states the currency and minimum.

**Evidence** [stripe_settings.py L184–191](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L184-L191) `StripeSettings.validate_minimum_transaction_amount`

---

<a id="p-gateways-195"></a>

### P-GATEWAYS-195 · Stripe payment address

`integration` · trigger `called-by:ERPNext PaymentRequest.get_payment_url, PaymentWebForm.get_payment_gateway_url and other reference documents` · applies to Stripe Settings · confidence high

The Stripe payment address is the stripe_checkout page under the site URL with all supplied values URL encoded.

**Evidence** [stripe_settings.py L193–194](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L193-L194) `StripeSettings.get_payment_url`

---

<a id="p-gateways-196"></a>

### P-GATEWAYS-196 · Stripe charge request is logged and failures masked

`integration` · trigger `called-by:stripe_checkout.make_payment` · applies to Integration Request · confidence high

The data is logged as an Integration Request for Stripe after the library is given the decrypted `secret_key`, and is then charged. An exception in logging or charging is logged and returns a server error message redirect with `status` 401.

**Evidence** [stripe_settings.py L196–217](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L196-L217) `StripeSettings.create_request`

---

<a id="p-gateways-197"></a>

### P-GATEWAYS-197 · Stripe charge amount and result

`integration` · trigger `called-by:StripeSettings.create_request` · applies to Integration Request · confidence high

One charge is created with amount equal to the data amount times 100 truncated to a whole number, the data currency, the card token, description and receipt e-mail. If the charge is captured the request becomes Completed; otherwise the failure message is logged and the request keeps its status. Exceptions are logged. The finishing step then runs.

**Edge cases**

- The factor of 100 is applied to every currency, including currencies without minor units.
- Binary floating point can truncate one minor unit too low.
- The amount and currency come from the data the guest checkout page posts; they are not compared with the reference document.

**Porting notes**

- No idempotency key is sent.

**Formula**

amount sent = integer part of (amount x 100)

**Evidence** [stripe_settings.py L219–241](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L219-L241) `StripeSettings.create_charge_on_stripe`; [stripe_checkout.py L81–91](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/stripe_checkout.py#L81-L91) `make_payment`

---

<a id="p-gateways-198"></a>

### P-GATEWAYS-198 · Stripe success handling and redirect override

`integration` · trigger `called-by:create_charge_on_stripe, create_subscription_on_stripe` · applies to Integration Request, reference document · confidence high

After success, the reference document `on_payment_authorized` method runs with Completed when both reference values exist, errors only logged; a non-empty result replaces `redirect_to`, and the page is payment-success with the document. When the settings record has a `redirect_url`, it replaces the page and `redirect_to` is dropped. Without success the page is payment-failed.

**Settings**

- Stripe Settings `redirect_url` overrides the success page.

**Edge cases**

- A success without reference values and without `redirect_url` leaves no page and raises an error.
- In the one-time charge path the error for the missing page is raised inside the guarded block, so the payer receives the server error redirect although the card was already charged.

**Evidence** [stripe_settings.py L243–267](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L243-L267) `StripeSettings.finalize_request`; [stripe_settings.py L203–217](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L203-L217) `StripeSettings.create_request`

---

<a id="p-gateways-199"></a>

### P-GATEWAYS-199 · Stripe response query values

`integration` · trigger `called-by:StripeSettings.finalize_request` · applies to Integration Request · confidence high

`redirect_to` and `redirect_message`, when present, are URL encoded and appended with a question mark or an ampersand according to whether the address already has a query. The result carries the address and the status of the Integration Request.

**Evidence** [stripe_settings.py L269–277](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L269-L277) `StripeSettings.finalize_request`

---

<a id="p-gateways-200"></a>

### P-GATEWAYS-200 · Gateway account for a Stripe checkout

`integration` · trigger `called-by:stripe_checkout.get_context, stripe_checkout.make_payment` · applies to Payment Gateway · confidence high

The Stripe account is the `gateway_controller` of the given `payment_gateway`; when none is given, the gateway is read from the reference document.

**Evidence** [stripe_settings.py L280–284](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L280-L284) `get_gateway_controller`

---

<a id="p-gateways-201"></a>

### P-GATEWAYS-201 · PayPal express checkout is opened

`integration` · trigger `called-by:PayPalSettings.get_payment_url` · applies to PayPal Settings · confidence high

SetExpressCheckout is sent with the `amount` unrounded, the upper-cased currency, payment action SALE, the return address of the checkout details method and the cancel page /payment-cancel. If `subscription_details` is given the parameters are changed for recurring billing. An unsuccessful answer is logged as a Failed request and refused.

**Refused when**

- The acknowledgement is not Success; the user is told the PayPal configuration seems wrong.

**Edge cases**

- Any acknowledgement other than exactly Success is refused. The Failed log is committed when it is written, so it remains after the refusal.

**Porting notes**

- The log helper commits the transaction.

**Evidence** [paypal_settings.py L194–218](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L194-L218) `PayPalSettings.execute_set_express_checkout`

---

<a id="p-gateways-202"></a>

### P-GATEWAYS-202 · PayPal recurring billing agreement parameters

`integration` · trigger `called-by:execute_set_express_checkout` · applies to PayPal Settings · confidence high

For a subscription the one-time payment action, amount and currency parameters are removed and replaced by billing type RecurringPayments and the `description` as agreement text.

**Evidence** [paypal_settings.py L220–234](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L220-L234) `PayPalSettings.configure_recurring_payments`

---

<a id="p-gateways-203"></a>

### P-GATEWAYS-203 · PayPal context for a returning token

`integration` · trigger `called-by:confirm_payment, create_recurring_profile` · applies to PayPal Settings, Integration Request · confidence high

For a token the settings are loaded with the sandbox mode of the request, and the stored request data, API parameters and address are returned.

**Evidence** [paypal_settings.py L237–245](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L237-L245) `get_paypal_and_transaction_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-204"></a>

### P-GATEWAYS-204 · PayPal browser redirect

`integration` · trigger `called-by:confirm_payment, create_recurring_profile` · applies to Integration Request · confidence high

`redirect_to` from the data, overridden by a custom value from the reference document, and `redirect_message` are appended to the result address with ampersands. Unless told not to, the response is turned into a redirect to the site URL of that address.

**Evidence** [paypal_settings.py L248–263](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L248-L263) `setup_redirect`

---

<a id="p-gateways-205"></a>

### P-GATEWAYS-205 · PayPal recurring profile terms and start

`calculation` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.create_recurring_profile` · applies to Integration Request · confidence high

The profile is created with the description, `billing_period`, `billing_frequency`, `subscription_amount` as recurring amount, upper-cased currency and `upfront_amount` as initial amount. The start is `start_date` or else now, read as system time zone, converted to UTC and sent in ISO form. The outcome status is Completed when `starting_immediately` is set or this is an update, otherwise Verified.

**Edge cases**

- The amounts are sent as stored, without rounding.

**Evidence** [paypal_settings.py L366–388](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L366-L388) `create_recurring_profile`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-206"></a>

### P-GATEWAYS-206 · PayPal recurring profile result

`state` · trigger `api:payments.payment_gateways.doctype.paypal_settings.paypal_settings.create_recurring_profile` · applies to Integration Request, reference document · confidence high

On success the request becomes Completed with `profile_id`; the profile identifier is also put in the data as `subscription_id`, the data is exposed in request flags, the reference document `on_payment_authorized` runs with the outcome status and the transaction is committed; the page is payment-success. Otherwise it is payment-failed. Exceptions are only logged.

**Edge cases**

- An old profile cancelled earlier stays cancelled when the new one fails.
- The `subscription_id` is put into the data and the reference method runs only when the data names both a reference document type and name.
- When PayPal does not report success the request status is left as it was.

**Evidence** [paypal_settings.py L390–417](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L390-L417) `create_recurring_profile`

---

<a id="p-gateways-207"></a>

### P-GATEWAYS-207 · Updating a PayPal request status

`state` · trigger `called-by:PayPal return handlers` · applies to Integration Request · confidence high

The request (loaded by token unless given) is updated with extra data and a status: the data is merged into its stored data, the record is saved ignoring permissions and committed.

**Evidence** [paypal_settings.py L420–424](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L420-L424) `update_integration_request_status`; [integration_request.py L46–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/integration_request/integration_request.py#L46-L53) `IntegrationRequest.update_status`

---

<a id="p-gateways-209"></a>

### P-GATEWAYS-209 · PayPal recurring profile status change

`integration` · trigger `called-by:create_recurring_profile` · applies to Integration Request · confidence high

A profile action such as Cancel is sent for the profile identifier. A failure is refused unless the first error code is 11556, which means the profile is not active or already cancelled.

**Refused when**

- The acknowledgement is not Success and the error code is not 11556; the user is told amending the subscription failed.

**Edge cases**

- An unsuccessful answer that carries no error code raises an index error instead of the refusal.

**Evidence** [paypal_settings.py L436–452](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L436-L452) `manage_recurring_payment_profile_status`

---

<a id="p-gateways-210"></a>

### P-GATEWAYS-210 · PayPal notification validation

`permission` · trigger `called-by:ipn_handler` · applies to Integration Request · confidence high

The notification needs a `recurring_payment_id`, and the provider must return the details of that profile successfully. Nothing else in the notification is verified.

**Refused when**

- There is no profile identifier, or the provider does not confirm it; the request is treated as invalid.

**Evidence** [paypal_settings.py L489–510](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L489-L510) `validate_ipn_request`

---

<a id="p-gateways-211"></a>

### P-GATEWAYS-211 · PayPal invalid notification error

`validation` · trigger `called-by:validate_ipn_request` · applies to Integration Request · confidence high

An invalid notification raises an invalid status error, which the intake method swallows.

**Refused when**

- Raised when the notification fails validation; the message says the request is invalid.

**Evidence** [paypal_settings.py L490–491](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L490-L491) `validate_ipn_request._throw`

---

<a id="p-gateways-212"></a>

### P-GATEWAYS-212 · PayPal notification is handed to apps

`automation` · trigger `called-by:ipn_handler (background job)` · applies to Integration Request · confidence high

The queued notification calls the `handle_subscription_notification` hook with the document type and name of the stored request.

**Porting notes**

- No application in the sources read here registers this hook.

**Open questions**

- No app in the available sources was seen registering this hook.

**Evidence** [paypal_settings.py L513–514](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L513-L514) `handle_subscription_notification`

---

<a id="p-gateways-213"></a>

### P-GATEWAYS-213 · Saving Paytm settings enables the gateway

`automation` · trigger `validate` · applies to Paytm Settings · confidence high

Every validation creates the Payment Gateway Paytm if missing and calls the `payment_gateway_enabled` hook. Credentials are not verified.

**Evidence** [paytm_settings.py L29–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L29-L31) `PaytmSettings.validate`

---

<a id="p-gateways-214"></a>

### P-GATEWAYS-214 · Paytm accepts only Indian rupees

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to Paytm Settings, Payment Request · India-specific · confidence high

A payment currency is accepted for Paytm only when it is INR; any other currency code is refused.

**Refused when**

- The currency is not INR; the user is asked to choose another payment method.

**Evidence** [paytm_settings.py L27–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L27-L27) `<module>`; [paytm_settings.py L33–39](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L33-L39) `PaytmSettings.validate_transaction_currency`

---

<a id="p-gateways-215"></a>

### P-GATEWAYS-215 · Paytm payment address creates the order reference

`integration` · trigger `called-by:ERPNext PaymentRequest.get_payment_url, PaymentWebForm.get_payment_gateway_url and other reference documents` · applies to Integration Request · India-specific · confidence high

An Integration Request for service Paytm is created from the values, and its name is used as `order_id` in the paytm_checkout page address, which carries all values as query.

**Edge cases**

- The stored request data is written before `order_id` is replaced.

**Evidence** [paytm_settings.py L41–47](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L41-L47) `PaytmSettings.get_payment_url`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-216"></a>

### P-GATEWAYS-216 · Paytm configuration and environment

`defaulting` · trigger `called-by:paytm_checkout page, verify_transaction` · applies to Paytm Settings · India-specific · confidence high

The configuration is the Paytm Settings values with the decrypted `merchant_key`. With `staging` set, website WEBSTAGING, industry RETAIL and the staging order and status addresses are used; otherwise the live addresses are used and website and industry type come from the stored settings.

**Settings**

- Paytm Settings `staging` selects the staging service.

**Evidence** [paytm_settings.py L50–74](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L50-L74) `get_paytm_config`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-217"></a>

### P-GATEWAYS-217 · Paytm signed payment parameters

`integration` · trigger `called-by:paytm_checkout page` · applies to Integration Request · India-specific · confidence high

The form posted to Paytm holds merchant, website, industry, channel WEB, order identifier, the payer e-mail as customer id and e-mail, the amount as text rounded to 2 decimals and the callback address of verify_transaction. A checksum of these values with the merchant key is added.

**Formula**

TXN_AMOUNT = amount rounded to 2 decimals

**Evidence** [paytm_settings.py L77–104](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L77-L104) `get_paytm_params`

---

<a id="p-gateways-218"></a>

### P-GATEWAYS-218 · Paytm server side status enquiry

`integration` · trigger `called-by:verify_transaction` · applies to Integration Request · India-specific · confidence high

A signed status request with merchant and order identifiers is posted to the status address, and its JSON answer is used to finish the request.

**Edge cases**

- The paid amount in the answer is not compared with the requested amount.

**Evidence** [paytm_settings.py L132–143](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L132-L143) `verify_transaction_status`

---

<a id="p-gateways-219"></a>

### P-GATEWAYS-219 · Paytm final request state and redirect

`state` · trigger `called-by:verify_transaction_status` · applies to Integration Request, reference document · India-specific · confidence high

When the status is TXN_SUCCESS and the data has a reference document, its `on_payment_authorized` runs with Completed and the request becomes Completed, or Failed if that raises; a non-empty result replaces `redirect_to`; the page is payment-success. Any other status sets Failed and payment-failed. `redirect_to` is appended after a question mark and `redirect_message` after an ampersand, and the browser is redirected. The success page is chosen even when the reference method raised and the request was set to Failed.

**Edge cases**

- A successful status without a reference document leaves no page address and raises an error.
- No guard prevents finishing the same order twice.
- With a `redirect_message` but no `redirect_to`, the message is joined with an ampersand although the address has no question mark.

**Evidence** [paytm_settings.py L146–178](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L146-L178) `finalize_request`

---

<a id="p-gateways-220"></a>

### P-GATEWAYS-220 · Gateway account for a Paytm reference document

`integration` · trigger `called-by:no caller found in the package` · applies to Payment Gateway · confidence high

The account is the `gateway_controller` of the `payment_gateway` of the given document.

**Evidence** [paytm_settings.py L181–183](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L181-L183) `get_gateway_controller`

---

<a id="p-gateways-221"></a>

### P-GATEWAYS-221 · Razorpay client initialisation

`integration` · trigger `called-by:no caller found in the package` · applies to Razorpay Settings · confidence high

When `api_key` is set, a Razorpay library client is built with the key and the decrypted `api_secret` and kept on the object.

**Evidence** [razorpay_settings.py L215–218](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L215-L218) `RazorpaySettings.init_client`

---

<a id="p-gateways-222"></a>

### P-GATEWAYS-222 · Saving Razorpay settings enables the gateway and checks keys

`validation` · trigger `validate` · applies to Razorpay Settings · confidence high

Every validation creates the Payment Gateway Razorpay if missing and calls the `payment_gateway_enabled` hook, then verifies the credentials unless `flags.ignore_mandatory` is set.

**Evidence** [razorpay_settings.py L220–224](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L220-L224) `RazorpaySettings.validate`

---

<a id="p-gateways-223"></a>

### P-GATEWAYS-223 · Razorpay key verification

`validation` · trigger `called-by:RazorpaySettings.validate` · applies to Razorpay Settings · confidence high

With both `api_key` and `api_secret` filled, a test read of the payments list is made; a failure refuses the save. With either empty nothing is checked.

**Refused when**

- The test request raises; the user is told the API key or secret seems wrong.

**Evidence** [razorpay_settings.py L226–237](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L226-L237) `RazorpaySettings.validate_razorpay_credentails`

---

<a id="p-gateways-224"></a>

### P-GATEWAYS-224 · Razorpay refuses unsupported currencies

`validation` · trigger `called-by:erpnext Payment Request get_payment_url` · applies to Razorpay Settings, Payment Request · confidence high

A currency outside the Razorpay `supported_currencies` list is refused.

**Refused when**

- The currency is not supported; the user is asked to choose another payment method.

**Evidence** [razorpay_settings.py L239–245](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L239-L245) `RazorpaySettings.validate_transaction_currency`

---

<a id="p-gateways-225"></a>

### P-GATEWAYS-225 · Adding add-ons to a Razorpay subscription

`integration` · trigger `called-by:reference documents` · applies to Razorpay Settings · India-specific · confidence high

Add-on amounts are first converted to paise unless the configuration flag `converted_rupee_to_paisa` is set. Each add-on is then posted to the subscription; an answer without an id is logged. Any exception stops the remaining add-ons and is only logged.

**Edge cases**

- The flag is kept in the configuration object of the running process context, so a later add-on call in the same context sends its amounts without conversion.
- The subscription creation step converts without looking at the flag, so add-on amounts converted earlier can be multiplied by 100 a second time when the same objects are passed again.

**Evidence** [razorpay_settings.py L247–278](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L247-L278) `RazorpaySettings.setup_addon`; [razorpay_settings.py L296–298](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L296-L298) `RazorpaySettings.setup_subscription`; [razorpay_settings.py L618–622](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L618-L622) `convert_rupee_to_paisa`

---

<a id="p-gateways-226"></a>

### P-GATEWAYS-226 · Razorpay subscription request terms

`integration` · trigger `called-by:RazorpaySettings.prepare_subscription_details` · applies to Razorpay Settings · India-specific · confidence high

The subscription is described by `plan_id`, a total count taken from `billing_frequency`, `customer_notify`, a whole number `start_at` timestamp when `start_date` is given, and the add-ons converted to paise when present.

**Formula**

total_count = billing_frequency

**Evidence** [razorpay_settings.py L280–298](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L280-L298) `RazorpaySettings.setup_subscription`

---

<a id="p-gateways-227"></a>

### P-GATEWAYS-227 · Razorpay subscription creation result

`state` · trigger `called-by:RazorpaySettings.prepare_subscription_details` · applies to Razorpay Settings · confidence high

The request is posted to Razorpay. Only an answer with status created stores the new `subscription_id` in the values, marks the request flag as created and returns the values. Any other answer or an exception is logged and nothing is returned.

**Evidence** [razorpay_settings.py L300–316](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L300-L316) `RazorpaySettings.setup_subscription`

---

<a id="p-gateways-228"></a>

### P-GATEWAYS-228 · Razorpay subscription identifier preparation

`defaulting` · trigger `called-by:reference documents` · applies to Razorpay Settings · confidence high

A subscription is created when no `subscription_id` is supplied. Unless the request flag status equals created, `subscription_id` is then emptied, which also removes an identifier supplied by the caller.

**Edge cases**

- When creation fails nothing is returned by the creation step and this method raises an error.

**Evidence** [razorpay_settings.py L318–325](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L318-L325) `RazorpaySettings.prepare_subscription_details`

---

<a id="p-gateways-229"></a>

### P-GATEWAYS-229 · Razorpay payment address creation

`integration` · trigger `called-by:reference documents (get_payment_url)` · applies to Razorpay Settings, Integration Request · India-specific · confidence high

Unless `order_id` already starts with order_, a Razorpay order is created first, with `receipt` defaulting to the given order identifier, and its id becomes the `order_id`. The values are then logged as an Integration Request and the address is the razorpay_checkout page with that request name as token.

**Edge cases**

- When no order is returned (credentials missing) the method raises an error.
- The values logged for the checkout page keep the amount in major units; the conversion to paise inside the order step works on its own copy.

**Evidence** [razorpay_settings.py L327–335](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L327-L335) `RazorpaySettings.get_payment_url`

---

<a id="p-gateways-230"></a>

### P-GATEWAYS-230 · Razorpay order amount and request

`integration` · trigger `called-by:RazorpaySettings.get_payment_url, reference documents` · applies to Integration Request · India-specific · confidence high

The amount times 100 truncated to a whole number is used as paise. An Integration Request is logged, then, only when `api_key` and `api_secret` exist, an order is created with amount, currency (default INR), `receipt` and `payment_capture`; the order is returned with the request name. Without credentials nothing is returned. The order call always authenticates with the stored `api_key` and decrypted `api_secret`: a `use_sandbox` value or `notes` flag in the request does not switch to the site sandbox keys, unlike the key selection of [P-GATEWAYS-234](/kb/rules/p-gateways-2/#p-gateways-234). The Integration Request is logged after `amount` has been replaced by the paise figure, so the logged data holds the amount multiplied by 100.

**Refused when**

- The order request fails; the user is told the Razorpay order could not be created.

**Edge cases**

- Binary floating point can lose one paisa.
- Together with the address log this leaves two request records for one payment.
- An `amount` given as text is repeated by the multiplication and not scaled, because it is not converted to a number first.

**Formula**

paise = integer part of (amount x 100)

**Evidence** [razorpay_settings.py L337–367](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L337-L367) `RazorpaySettings.create_order`; [razorpay_settings.py L467–473](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L467-L473) `RazorpaySettings.get_settings`

---

<a id="p-gateways-231"></a>

### P-GATEWAYS-231 · Razorpay checkout submission queues and authorizes

`state` · trigger `called-by:razorpay_checkout.make_payment` · applies to Integration Request · confidence high

The Integration Request named by `token` is updated with the submitted values and status Queued, then authorization runs. Any exception is logged and returns a server error message redirect with `status` 401.

**Edge cases**

- The state of the named request is not checked, so a Cancelled or Completed request can be queued and authorized again.
- The submitted values are merged into the stored data and overwrite stored entries of the same name.

**Porting notes**

- An already completed request is set back to Queued if the token is submitted again.

**Evidence** [razorpay_settings.py L369–387](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L369-L387) `RazorpaySettings.create_request`; [integration_request.py L46–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/integration_request/integration_request.py#L46-L53) `IntegrationRequest.update_status`; [razorpay_checkout.py L80–91](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L80-L91) `make_payment`

---

<a id="p-gateways-232"></a>

### P-GATEWAYS-232 · Razorpay payment status decides the request status

`state` · trigger `called-by:RazorpaySettings.authorize_payment` · applies to Integration Request · confidence high

The payment `razorpay_payment_id` is fetched with the keys for the request. Status authorized makes the request Authorized; captured makes it Completed; for a request with a `subscription_id`, refunded also makes it Completed but reports Verified, because a future-dated subscription refunds the card check. Without a subscription any other status is logged. Exceptions are logged.

**Edge cases**

- For subscriptions, other statuses are neither applied nor logged.
- The amount, currency and order of the fetched payment are not compared with the request.

**Evidence** [razorpay_settings.py L389–425](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L389-L425) `RazorpaySettings.authorize_payment`

---

<a id="p-gateways-233"></a>

### P-GATEWAYS-233 · Razorpay authorization notifies the reference document

`integration` · trigger `called-by:RazorpaySettings.authorize_payment` · applies to reference document · confidence high

When the outcome is Authorized, Verified or Completed and the submitted values name a reference document, its `on_payment_authorized` runs with that outcome, with the request data exposed in request flags; errors are only logged and a non-empty result replaces `redirect_to`. The page is payment-success, otherwise payment-failed. Redirect values are appended with ampersands and the returned status is the HTTP status code of the last gateway request.

**Edge cases**

- The reference document is the one named in the values held by the controller, which in the checkout page path are those the browser submitted.

**Evidence** [razorpay_settings.py L427–457](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L427-L457) `RazorpaySettings.authorize_payment`; [razorpay_checkout.py L80–89](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L80-L89) `make_payment`

---

<a id="p-gateways-234"></a>

### P-GATEWAYS-234 · Razorpay key selection per request

`defaulting` · trigger `called-by:authorize_payment, capture_payment, cancel_subscription, validate_payment_callback` · applies to Razorpay Settings, Integration Request · confidence high

The keys are `api_key` and the decrypted `api_secret`. If the data has `notes.use_sandbox` set or a `use_sandbox` value, the site configuration `sandbox_api_key` and `sandbox_api_secret` are used instead.

**Edge cases**

- In the notification path the data is the incoming request, so the sender can choose the sandbox keys.

**Porting notes**

- The switch is read from data that can originate from the client.

**Evidence** [razorpay_settings.py L459–475](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L459-L475) `RazorpaySettings.get_settings`; [razorpay_settings.py L668–675](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L668-L675) `validate_payment_callback`

---

<a id="p-gateways-235"></a>

### P-GATEWAYS-235 · Razorpay subscription cancellation

`integration` · trigger `called-by:reference documents` · applies to Razorpay Settings · confidence high

A cancel call is posted for the subscription using the live keys; errors are only logged.

**Evidence** [razorpay_settings.py L477–486](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L477-L486) `RazorpaySettings.cancel_subscription`

---

<a id="p-gateways-236"></a>

### P-GATEWAYS-236 · Razorpay signature check

`permission` · trigger `called-by:reference documents` · applies to Razorpay Settings · confidence high

The HMAC SHA-256 hex digest of the body with the given key must equal the signature, compared in constant time.

**Refused when**

- The signature differs; a permission error says signature verification failed.

**Evidence** [razorpay_settings.py L488–500](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L488-L500) `RazorpaySettings.verify_signature`

---

<a id="p-gateways-237"></a>

### P-GATEWAYS-237 · Scheduled capture of authorized Razorpay payments

`automation` · trigger `scheduler:all` · applies to Integration Request · India-specific · confidence high

Every Integration Request of service Razorpay in status Authorized is processed, without limit or order. The payment is fetched; if still authorized, a capture is posted for the stored `amount`; when the resulting status is captured the request is set to Completed directly. An error sets that request to Failed with the traceback and logs it, and the run continues. The routine `capture_payment` is registered on the all queue of the scheduler, so it runs at every scheduler tick; no other scheduled job or document event of this application points at the gateways.

**Edge cases**

- The stored amount is sent as it is, without conversion here.
- The reference document is not notified on capture.
- A payment in any other status stays Authorized.
- When the job function is called with `is_sandbox` set, no request is made and the supplied `sanbox_response` is used as the gateway answer.

**Porting notes**

- There is no locking between overlapping runs.

**Evidence** [razorpay_settings.py L510–555](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L510-L555) `capture_payment`; [hooks.py L114–118](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/hooks.py#L114-L118) `<module>`

---

<a id="p-gateways-238"></a>

### P-GATEWAYS-238 · Conversion of add-on amounts to paise

`calculation` · trigger `called-by:setup_addon, setup_subscription` · applies to Razorpay Settings · India-specific · confidence high

Each add-on item amount is multiplied by 100 in place and the configuration flag `converted_rupee_to_paisa` is set.

**Porting notes**

- The flag lives in process configuration, so it can stay set for later work.

**Formula**

item.amount = item.amount x 100

**Evidence** [razorpay_settings.py L618–622](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L618-L622) `convert_rupee_to_paisa`

---

<a id="p-gateways-239"></a>

### P-GATEWAYS-239 · Razorpay notification validation

`permission` · trigger `called-by:razorpay_subscription_callback` · applies to Integration Request · confidence high

The notification must carry `payload.subscription.entity.id`, and Razorpay must report that subscription as active. No webhook signature is checked.

**Refused when**

- The subscription id is missing, or the subscription is not active; the notification is treated as invalid.

**Edge cases**

- Notifications about cancelled or halted subscriptions are therefore dropped.
- A body without the `payload` structure fails with an attribute error, which is logged by the intake and not treated as the invalid notification.

**Evidence** [razorpay_settings.py L659–678](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L659-L678) `validate_payment_callback`; [razorpay_settings.py L653–656](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L653-L656) `razorpay_subscription_callback`

---

<a id="p-gateways-240"></a>

### P-GATEWAYS-240 · Razorpay invalid notification error

`validation` · trigger `called-by:validate_payment_callback` · applies to Integration Request · confidence high

An invalid subscription notification raises an invalid status error that the intake swallows.

**Refused when**

- Raised when the notification fails validation; the message says the subscription is invalid.

**Evidence** [razorpay_settings.py L660–661](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L660-L661) `validate_payment_callback._throw`

---

<a id="p-gateways-241"></a>

### P-GATEWAYS-241 · Razorpay notification is handed to apps

`automation` · trigger `called-by:razorpay_subscription_callback (background job)` · applies to Integration Request · confidence high

The queued notification calls the `handle_subscription_notification` hook with the stored request.

**Evidence** [razorpay_settings.py L681–682](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L681-L682) `handle_subscription_notification`

---

<a id="p-gateways-242"></a>

### P-GATEWAYS-242 · Clearing Razorpay keys still runs the save checks

`state` · trigger `api:RazorpaySettings.clear (document method)` · applies to Razorpay Settings, Payment Gateway · confidence high

The clear action saves the record through the normal save, so validation still runs: the Razorpay Payment Gateway record is created if it is missing and the `payment_gateway_enabled` hook is called again, even though the keys have just been emptied. Only the mandatory field check and the credential test are skipped, through `ignore_mandatory`.

**Evidence** [razorpay_settings.py L502–507](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L502-L507) `RazorpaySettings.clear`; [razorpay_settings.py L220–224](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L220-L224) `RazorpaySettings.validate`

---

<a id="p-gateways-243"></a>

### P-GATEWAYS-243 · The popup checkout always receives the stored Razorpay key

`integration` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.get_api_key` · applies to Razorpay Settings · confidence high

The public key method `get_api_key` of the Razorpay settings module is open to guests and returns its value to any caller. The public key method used by the popup checkout returns the stored `api_key` and never looks at a `use_sandbox` request value. The key lookup of the hosted checkout page is a different function that switches to `sandbox_api_key` from the site configuration when `use_sandbox` is set. A sandbox payment through the popup therefore opens with the stored key.

**Evidence** [razorpay_settings.py L558–561](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L558-L561) `get_api_key`; [razorpay_checkout.py L58–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/razorpay_checkout.py#L58-L63) `get_api_key`

---

<a id="p-gateways-244"></a>

### P-GATEWAYS-244 · Contract of the order returned to the popup checkout

`integration` · trigger `api:payments.payment_gateways.doctype.razorpay_settings.razorpay_settings.get_order` · applies to all transactions · confidence high

The reference document method `get_razorpay_order` must return an order object that the browser can use: its `id`, `amount_due`, `currency` and `integration_request` are read by the popup checkout. The controller order method supplies `integration_request` by adding the name of the log it wrote to the Razorpay answer. The server passes the returned object on without checking these entries.

**Refused when**

- The reference document type has no `get_razorpay_order` method (an attribute error); the user is told the Razorpay order could not be created.

**Evidence** [razorpay_settings.py L564–573](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L564-L573) `get_order`; [razorpay_settings.py L355–364](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L355-L364) `RazorpaySettings.create_order`; [razorpay.js L136–148](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/public/js/razorpay.js#L136-L148) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-245"></a>

### P-GATEWAYS-245 · Browser reports can overwrite any stored request value

`permission` · trigger `api:order_payment_success and order_payment_failure of the Razorpay settings module (guests allowed)` · applies to Integration Request · confidence high

Both browser report methods merge every entry of the submitted `params` into the data of whichever Integration Request is named, with no list of permitted keys and no check that the request belongs to Razorpay or to the caller. The success report then authorizes from the merged data, so values such as `redirect_to`, `reference_docname`, `use_sandbox` or `razorpay_payment_id` come from the browser.

**Porting notes**

- A re-implementation should accept only the gateway identifiers and verify the payment signature.

**Evidence** [razorpay_settings.py L576–601](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L576-L601) `order_payment_success`; [razorpay_settings.py L604–615](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L604-L615) `order_payment_failure`; [razorpay_settings.py L429–438](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L429-L438) `RazorpaySettings.authorize_payment`; [razorpay_settings.py L467–473](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L467-L473) `RazorpaySettings.get_settings`; [razorpay_settings.py L399–402](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L399-L402) `RazorpaySettings.authorize_payment`; [integration_request.py L46–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/integration_request/integration_request.py#L46-L53) `IntegrationRequest.update_status`

---

<a id="p-gateways-246"></a>

### P-GATEWAYS-246 · Subscription notifications are not de-duplicated

`integration` · trigger `api:ipn_handler (PayPal) and razorpay_subscription_callback (Razorpay), guests allowed` · applies to Integration Request · confidence high

Neither subscription notification intake looks for an earlier copy of the same message. Every delivery that passes validation inserts a new Integration Request with status Queued and enqueues its own job, so a repeated delivery calls the application hook again.

**Evidence** [paypal_settings.py L458–481](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L458-L481) `ipn_handler`; [razorpay_settings.py L628–651](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L628-L651) `razorpay_subscription_callback`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-247"></a>

### P-GATEWAYS-247 · PayPal return steps do not check the state of the request

`state` · trigger `api:get_express_checkout_details and confirm_payment of the PayPal settings module (guests allowed)` · applies to Integration Request · confidence high

Neither the approval return nor the capture step reads the current status of the Integration Request named by the token before acting, and neither refuses a Cancelled token. A payer who cancelled and then follows a saved return address is processed as usual if PayPal still accepts the token. The error page of the approval return is sent with the HTTP status of a validation error.

**Evidence** [paypal_settings.py L267–295](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L267-L295) `get_express_checkout_details`; [paypal_settings.py L305–331](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L305-L331) `confirm_payment`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-248"></a>

### P-GATEWAYS-248 · Paytm return values are prepared before the checksum test

`validation` · trigger `api:payments.payment_gateways.doctype.paytm_settings.paytm_settings.verify_transaction (guests allowed)` · applies to Paytm Settings · confidence high

The Paytm return method removes the `cmd` entry and takes `CHECKSUMHASH` out of the received values before testing them. The checksum is tested only when other values remain and a checksum was sent; otherwise the result counts as invalid and the failure page is shown.

**Edge cases**

- A validly signed success response without `ORDERID` raises an error.

**Evidence** [paytm_settings.py L108–121](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L108-L121) `verify_transaction`

---

<a id="p-gateways-249"></a>

### P-GATEWAYS-249 · The Paymob signature does not cover all values that decide success

`permission` · trigger `api:payments.payment_gateways.doctype.paymob_settings.paymob_settings.callback (guests allowed)` · applies to Paymob Settings, Integration Request · confidence high

The transaction signature covers a fixed list of fields that includes `success`, `pending` and the order `id`. The callback also decides on the order `payment_status`, on `txn_response_code` and on the capture status in `migs_order`, and none of these three is in the signed list. A changed value in one of them therefore does not invalidate the signature.

**Evidence** [hmac_validator.py L78–101](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L78-L101) `HMACValidator._generate_transaction_processed_hmac`; [hmac_validator.py L59–67](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L59-L67) `HMACValidator._generate_processed_hmac`; [hmac_validator.py L35–44](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L35-L44) `HMACValidator._calculate_hmac`; [hmac_validator.py L155–168](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/paymob/hmac_validator.py#L155-L168) `HMACValidator.is_valid`; [paymob_settings.py L174–189](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paymob_settings/paymob_settings.py#L174-L189) `callback`

---

<a id="p-gateways-250"></a>

### P-GATEWAYS-250 · Stripe subscription setup

`integration` · trigger `called-by:erpnext Payment Request.create_subscription (from stripe_checkout.make_payment)` · applies to Stripe Settings, Payment Request, Integration Request · confidence high

Setting up a Stripe subscription first loads the Stripe Settings record named by the resolved gateway controller and gives the Stripe library that account's decrypted `secret_key` (a missing secret raises no error at that point). It then writes an Integration Request log for the service Stripe from the submitted data and reads the plan rows (`subscription_plans`) of the Payment Request named by `reference_docname`, whatever reference type was submitted. It passes the settings, log and plan rows to the subscription creation step. Any exception inside this sequence, including one raised later by that step, is logged and answered with a server error message redirect and `status` 401.

**Conditions**

- The reference is a subscription and the payment provider is stripe (the check is made by the caller, ERPNext `create_subscription`).

**Steps**

1. Load Stripe Settings and set the secret key and HTTP client.
2. Inside one error guard: log the Integration Request.
3. Read the plan rows of the Payment Request.
4. Create the subscription.

**Refused when**

- Any failure after the settings are loaded is not raised to the caller; the payer is redirected to a server error message that says a refund follows if money was taken, with status 401.

**Edge cases**

- A failure to load the Stripe Settings record happens outside the guard and propagates as an ordinary error.
- When the failure happens after the log was written, this handler does not change the status of that Integration Request.

**Evidence** [stripe_integration.py L10–34](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/stripe_integration.py#L10-L34) `create_stripe_subscription`; [payment_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L632-L637) `PaymentRequest.create_subscription`

---

<a id="p-gateways-251"></a>

### P-GATEWAYS-251 · Stripe subscription items and creation

`integration` · trigger `called-by:create_stripe_subscription` · applies to Subscription Plan, Integration Request · confidence high

Each plan row becomes one Stripe subscription item: its price is the `product_price_id` of the Subscription Plan named in the row's `plan`, and its quantity is the row's `qty`. A new Stripe customer is then created with the card token (`stripe_token_id`) as payment source, the payer name (`payer_name`) as description and the payer e-mail (`payer_email`), and one subscription is created for that customer with all the items. No amount or currency from the checkout request is sent, so what is charged is decided by the Stripe price objects.

**Edge cases**

- The items are built before the inner error guard, so an error while reading a plan is handled by the outer subscription setup handler and no status is written here.
- A plan with no `product_price_id` yields an empty price, which is left to Stripe to reject.
- Nothing here looks for an existing customer or passes an idempotency key, so a second submission creates a second customer and subscription.

**Evidence** [stripe_integration.py L37–50](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/stripe_integration.py#L37-L50) `create_subscription_on_stripe`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-252"></a>

### P-GATEWAYS-252 · Stripe subscription result

`state` · trigger `called-by:create_stripe_subscription` · applies to Integration Request · confidence high

When the new subscription reports the status `active`, the Integration Request is set to Completed without changing its modified time and the settings are flagged so that the finishing step treats the payment as successful. Any other subscription status sets the request to Failed and logs the Stripe subscription id. An exception from creating the customer or the subscription also sets Failed and is logged. In all three cases the common Stripe finishing step (`finalize_request`) then builds the response: on success it calls `on_payment_authorized` on the reference document and returns a success page address, and otherwise it returns the payment-failed page, both with the request status.

**Edge cases**

- A subscription that is not yet active (for example one needing further payer action) is recorded as Failed and is not cancelled at Stripe by this code.
- An error raised by the finishing step is caught by the outer subscription setup handler.

**Evidence** [stripe_integration.py L50–63](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/stripe_integration.py#L50-L63) `create_subscription_on_stripe`; [stripe_settings.py L243–276](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L243-L276) `StripeSettings.finalize_request`

---

<a id="p-gateways-253"></a>

### P-GATEWAYS-253 · Braintree checkout page context

`validation` · trigger `called-by:page braintree_checkout` · applies to Braintree Settings, Payment Request · confidence high

The Braintree checkout page is served uncached and only when all of `amount`, `title`, `description`, `reference_doctype`, `reference_docname`, `payer_name`, `payer_email`, `order_id` and `currency` are present among the request parameters; only presence is tested, so empty values pass. The values are copied to the page, a Braintree client token is obtained for the Payment Request named by `reference_docname`, the amount is converted to a number (text that is not a number becomes 0) and the `header_img` of the Braintree Settings account of that Payment Request's gateway is added. Otherwise no token is requested and the page redirects to a message about an incomplete address. The page module marks the page `no_cache` and names the required parameters in `expected_keys`; the client token is newly generated on each page load.

**Steps**

1. Check that the nine parameters are present.
2. Copy them to the page.
3. Resolve the Braintree account through the Payment Request and its Payment Gateway, configure Braintree and generate a client token.
4. Convert the amount and add the header image.

**Refused when**

- A required parameter is missing. It is told to the visitor as an incomplete address, and the visitor is redirected to that message.

**Edge cases**

- `reference_doctype` is not used: the reference name is always read as a Payment Request.
- An unknown Payment Request or an account that cannot be configured raises an ordinary error, which this page does not handle.

**Evidence** [braintree_checkout.py L30–51](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/braintree_checkout.py#L30-L51) `get_context`; [braintree_checkout.py L17–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/braintree_checkout.py#L17-L27) `<module>`; [braintree_settings.py L280–290](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L280-L290) `get_client_token`; [braintree_checkout.py L15–15](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/braintree_checkout.py#L15-L15) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="p-gateways-254"></a>

### P-GATEWAYS-254 · GoCardless checkout page context

`validation` · trigger `called-by:page gocardless_checkout` · applies to GoCardless Settings, Payment Request · confidence high

The GoCardless checkout page is served uncached and only when all of `amount`, `title`, `description`, `reference_doctype`, `reference_docname`, `payer_name`, `payer_email`, `order_id` and `currency` are present among the request parameters (presence only). The values are copied to the page, the amount is converted to a number (non-numeric text becomes 0) and the `header_img` of the GoCardless Settings account is added, the account being the `gateway_controller` of the Payment Gateway on the Payment Request named by `reference_docname`. Otherwise the page redirects to a message about an incomplete address.

**Refused when**

- A required parameter is missing. It is told to the visitor as an incomplete address, and the visitor is redirected to that message.

**Edge cases**

- `reference_doctype` is not used to find the account.
- A Payment Request that does not exist raises an ordinary error.
- The page module marks the page `no_cache` and names the required parameters in `expected_keys`.

**Evidence** [gocardless_checkout.py L30–49](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_checkout.py#L30-L49) `get_context`; [gocardless_checkout.py L17–27](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_checkout.py#L17-L27) `<module>`; [gocardless_settings.py L202–204](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L202-L204) `get_gateway_controller`; [gocardless_checkout.py L15–15](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_checkout.py#L15-L15) `<module>`

---

<a id="p-gateways-255"></a>

### P-GATEWAYS-255 · GoCardless confirmation page context

`validation` · trigger `called-by:page gocardless_confirmation` · applies to Payment Request · confidence high

The GoCardless confirmation page, to which GoCardless returns the payer, is served uncached and needs `redirect_flow_id`, `reference_doctype` and `reference_docname` among the request parameters; only their presence is checked. They are copied to the page for the browser to submit. Nothing is completed or charged while the page is rendered.

**Refused when**

- One of the three parameters is missing. It is told to the visitor as an incomplete address, and the visitor is redirected to that message.

**Evidence** [gocardless_confirmation.py L17–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L17-L31) `get_context`; [gocardless_confirmation.py L14–14](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L14-L14) `<module>`

---

<a id="p-gateways-256"></a>

### P-GATEWAYS-256 · GoCardless mandate record creation

`automation` · trigger `called-by:gocardless_confirmation.confirm_payment` · applies to GoCardless Mandate · confidence high

Before the first charge, a GoCardless Mandate record is kept for the mandate returned by GoCardless. If a record with that mandate id already exists, nothing is read or changed. Otherwise the reference document (normally a Payment Request) is read for its own `reference_doctype` and `reference_name`, that second document is read for its `customer_name`, and a GoCardless Mandate is inserted, ignoring permissions, with `mandate`, `customer` set to that customer name and `gocardless_customer` set to the GoCardless customer id. An error during the insert is logged and not raised.

**Conditions**

- Called after the GoCardless redirect flow has been completed.

**Steps**

1. Return if the mandate exists.
2. Read the referenced document and then its customer name.
3. Insert the mandate, logging a failure.

**Edge cases**

- The `customer` value is the referenced document's customer name text, not its `customer` id, so where the two differ the link may not resolve and the insert is only logged.
- Errors while reading the two documents are not handled here; the caller logs them and still goes on to charge.
- An existing mandate is not updated when the customer differs.

**Evidence** [gocardless_confirmation.py L74–105](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L74-L105) `create_mandate`; [gocardless_confirmation.py L59–65](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/templates/pages/gocardless_confirmation.py#L59-L65) `confirm_payment`

**Audit** round 3 (after the re-read): faithful

---
