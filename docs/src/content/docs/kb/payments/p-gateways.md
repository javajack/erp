---
title: "Payment gateway integrations"
description: "What the frappe/payments code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/payments` at commit `ab836837e5dd` (4,754 lines of logic in 52 files). **260 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope
The application connects an ERP to online payment providers: Braintree, GoCardless, Mpesa, PayPal, Paymob, Paytm, Razorpay and Stripe. It holds the provider credentials, builds the address or push request by which a payer pays, records each attempt as an Integration Request (a framework record that is not defined here), receives the provider's answer and tells the paid document. It also adds payment collection to web forms.

It posts no ledger entries of any kind. Accounting is done, if at all, by the paid document when its hook is called.

Installation adds the web form payment fields and a customer link on mandates; removal deletes the web form fields ([P-GATEWAYS-031](/kb/rules/p-gateways-1/#p-gateways-031), [P-GATEWAYS-257](/kb/rules/p-gateways-3/#p-gateways-257)-P-GATEWAYS-259). Code that needs ERPNext reports clearly when it is missing ([P-GATEWAYS-260](/kb/rules/p-gateways-3/#p-gateways-260)).

## Entities
| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Payment Gateway | A selectable way to be paid | gateway (name), gateway_settings, gateway_controller | points to the settings record that drives it ([P-GATEWAYS-012](/kb/rules/p-gateways-1/#p-gateways-012), [P-GATEWAYS-254](/kb/rules/p-gateways-3/#p-gateways-254), [P-GATEWAYS-256](/kb/rules/p-gateways-3/#p-gateways-256)) | not submittable |
| Braintree Settings | One Braintree account | gateway_name, merchant_id, public_key, private_key, use_sandbox, header_img | registers gateway Braintree-name ([P-GATEWAYS-001](/kb/rules/p-gateways-1/#p-gateways-001), [P-GATEWAYS-070](/kb/rules/p-gateways-1/#p-gateways-070)) | many records |
| GoCardless Settings | One GoCardless account | gateway_name, access_token, webhooks_secret, use_sandbox | registers GoCardless-name ([P-GATEWAYS-005](/kb/rules/p-gateways-1/#p-gateways-005), [P-GATEWAYS-090](/kb/rules/p-gateways-1/#p-gateways-090)) | many records, changes tracked |
| GoCardless Mandate | A customer's direct debit authority | mandate (name), customer, gocardless_customer, disabled | linked to Customer when ERPNext is present ([P-GATEWAYS-003](/kb/rules/p-gateways-1/#p-gateways-003), [P-GATEWAYS-258](/kb/rules/p-gateways-3/#p-gateways-258)) | disabled flag |
| Mpesa Settings | One Mpesa account | payment_gateway_name, consumer key and secret, till_number, business_shortcode, online_passkey, transaction_limit, account_balance | registers Mpesa-name ([P-GATEWAYS-007](/kb/rules/p-gateways-1/#p-gateways-007), [P-GATEWAYS-008](/kb/rules/p-gateways-1/#p-gateways-008), [P-GATEWAYS-111](/kb/rules/p-gateways-1/#p-gateways-111)) | many records |
| PayPal Settings | The PayPal account | api_username, api_password, signature, paypal_sandbox, redirect_to | gateway PayPal ([P-GATEWAYS-010](/kb/rules/p-gateways-1/#p-gateways-010), [P-GATEWAYS-178](/kb/rules/p-gateways-2/#p-gateways-178)) | single |
| Paymob Settings | The Paymob account | api_key, public_key, hmac, secret_key, token, expires_in, iframe, payment_integration, redirect_to | ([P-GATEWAYS-014](/kb/rules/p-gateways-1/#p-gateways-014), [P-GATEWAYS-015](/kb/rules/p-gateways-1/#p-gateways-015)) | single |
| Paytm Settings | The Paytm account | merchant_id, merchant_key, staging, website, industry_type_id | gateway Paytm ([P-GATEWAYS-017](/kb/rules/p-gateways-1/#p-gateways-017), [P-GATEWAYS-199](/kb/rules/p-gateways-2/#p-gateways-199)) | single |
| Razorpay Settings | The Razorpay account | api_key, api_secret, redirect_to | gateway Razorpay ([P-GATEWAYS-019](/kb/rules/p-gateways-1/#p-gateways-019), [P-GATEWAYS-209](/kb/rules/p-gateways-2/#p-gateways-209)) | single |
| Stripe Settings | One Stripe account | gateway_name, publishable_key, secret_key, header_img, redirect_url | registers Stripe-name ([P-GATEWAYS-021](/kb/rules/p-gateways-1/#p-gateways-021), [P-GATEWAYS-166](/kb/rules/p-gateways-2/#p-gateways-166)) | many records |

Permissions: System Manager only for Braintree, GoCardless (both document types), PayPal, Paytm, Razorpay, Stripe and Payment Gateway; Accounts Manager and Accounts User also have access to Mpesa Settings and Paymob Settings ([P-GATEWAYS-002](/kb/rules/p-gateways-1/#p-gateways-002), [P-GATEWAYS-004](/kb/rules/p-gateways-1/#p-gateways-004), [P-GATEWAYS-006](/kb/rules/p-gateways-1/#p-gateways-006), [P-GATEWAYS-009](/kb/rules/p-gateways-1/#p-gateways-009), [P-GATEWAYS-011](/kb/rules/p-gateways-1/#p-gateways-011), [P-GATEWAYS-013](/kb/rules/p-gateways-1/#p-gateways-013), [P-GATEWAYS-016](/kb/rules/p-gateways-1/#p-gateways-016), [P-GATEWAYS-018](/kb/rules/p-gateways-1/#p-gateways-018), [P-GATEWAYS-020](/kb/rules/p-gateways-1/#p-gateways-020), [P-GATEWAYS-022](/kb/rules/p-gateways-1/#p-gateways-022)).

## Lifecycle and states
No document type here is submittable. The state that matters is the status of the Integration Request.

| Status | Set by |
|---|---|
| Queued | Mpesa before the callback is processed ([P-GATEWAYS-119](/kb/rules/p-gateways-1/#p-gateways-119)); Razorpay checkout submission ([P-GATEWAYS-218](/kb/rules/p-gateways-2/#p-gateways-218)); stored PayPal and Razorpay notifications ([P-GATEWAYS-195](/kb/rules/p-gateways-2/#p-gateways-195), [P-GATEWAYS-231](/kb/rules/p-gateways-2/#p-gateways-231)) |
| Authorized | GoCardless pending statuses ([P-GATEWAYS-098](/kb/rules/p-gateways-1/#p-gateways-098)); PayPal approval return ([P-GATEWAYS-187](/kb/rules/p-gateways-2/#p-gateways-187)); Razorpay authorized payment ([P-GATEWAYS-219](/kb/rules/p-gateways-2/#p-gateways-219)) |
| Completed | provider success ([P-GATEWAYS-076](/kb/rules/p-gateways-1/#p-gateways-076), [P-GATEWAYS-098](/kb/rules/p-gateways-1/#p-gateways-098), [P-GATEWAYS-120](/kb/rules/p-gateways-1/#p-gateways-120), [P-GATEWAYS-143](/kb/rules/p-gateways-2/#p-gateways-143), [P-GATEWAYS-165](/kb/rules/p-gateways-2/#p-gateways-165), [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172), [P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188), [P-GATEWAYS-191](/kb/rules/p-gateways-2/#p-gateways-191), [P-GATEWAYS-206](/kb/rules/p-gateways-2/#p-gateways-206), [P-GATEWAYS-219](/kb/rules/p-gateways-2/#p-gateways-219)); scheduled Razorpay capture ([P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225)) |
| Failed | provider failure or processing error ([P-GATEWAYS-076](/kb/rules/p-gateways-1/#p-gateways-076), [P-GATEWAYS-098](/kb/rules/p-gateways-1/#p-gateways-098), [P-GATEWAYS-121](/kb/rules/p-gateways-2/#p-gateways-121), [P-GATEWAYS-128](/kb/rules/p-gateways-2/#p-gateways-128), [P-GATEWAYS-165](/kb/rules/p-gateways-2/#p-gateways-165), [P-GATEWAYS-183](/kb/rules/p-gateways-2/#p-gateways-183), [P-GATEWAYS-206](/kb/rules/p-gateways-2/#p-gateways-206), [P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225)) |
| Cancelled | GoCardless cancelled, denied or charged back ([P-GATEWAYS-098](/kb/rules/p-gateways-1/#p-gateways-098)); the payment cancel page ([P-GATEWAYS-242](/kb/rules/p-gateways-3/#p-gateways-242)) |

A Cancelled request cannot be reused by the pages that check it ([P-GATEWAYS-253](/kb/rules/p-gateways-3/#p-gateways-253)); a request name that does not exist passes. Several paths leave the status unchanged on failure ([P-GATEWAYS-143](/kb/rules/p-gateways-2/#p-gateways-143), [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172), [P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188), [P-GATEWAYS-204](/kb/rules/p-gateways-2/#p-gateways-204), [P-GATEWAYS-229](/kb/rules/p-gateways-2/#p-gateways-229)).

The GoCardless Mandate is enabled or disabled by webhook ([P-GATEWAYS-082](/kb/rules/p-gateways-1/#p-gateways-082), [P-GATEWAYS-083](/kb/rules/p-gateways-1/#p-gateways-083)). Paymob keeps a token with an expiry ([P-GATEWAYS-132](/kb/rules/p-gateways-2/#p-gateways-132), [P-GATEWAYS-133](/kb/rules/p-gateways-2/#p-gateways-133)).

## Main flows

### Registering a gateway
1. The user saves a settings record.
2. A Payment Gateway is created if none of that name exists; an existing one is never repointed ([P-GATEWAYS-256](/kb/rules/p-gateways-3/#p-gateways-256)).
3. The payment_gateway_enabled hook is called. PayPal, Razorpay and Stripe then test the credentials ([P-GATEWAYS-070](/kb/rules/p-gateways-1/#p-gateways-070), [P-GATEWAYS-090](/kb/rules/p-gateways-1/#p-gateways-090), [P-GATEWAYS-111](/kb/rules/p-gateways-1/#p-gateways-111), [P-GATEWAYS-166](/kb/rules/p-gateways-2/#p-gateways-166), [P-GATEWAYS-178](/kb/rules/p-gateways-2/#p-gateways-178), [P-GATEWAYS-199](/kb/rules/p-gateways-2/#p-gateways-199), [P-GATEWAYS-209](/kb/rules/p-gateways-2/#p-gateways-209)). Braintree and GoCardless only build a client, without a test call, and Mpesa makes no test ([P-GATEWAYS-069](/kb/rules/p-gateways-1/#p-gateways-069), [P-GATEWAYS-087](/kb/rules/p-gateways-1/#p-gateways-087)); Paytm verifies nothing ([P-GATEWAYS-199](/kb/rules/p-gateways-2/#p-gateways-199)).

### Web form payment
1. Saving a Web Form with accept_payment checks its amount settings ([P-GATEWAYS-063](/kb/rules/p-gateways-1/#p-gateways-063), [P-GATEWAYS-064](/kb/rules/p-gateways-1/#p-gateways-064)).
2. On submission of an unpaid document, its validate_payment check runs ([P-GATEWAYS-065](/kb/rules/p-gateways-1/#p-gateways-065)).
3. The replaced accept method saves the document first, then returns a payment address unless the form takes no payment or the document is already paid ([P-GATEWAYS-032](/kb/rules/p-gateways-1/#p-gateways-032), [P-GATEWAYS-068](/kb/rules/p-gateways-1/#p-gateways-068)).
4. The amount is the fixed amount or a field of the document; none or not positive skips the gateway ([P-GATEWAYS-066](/kb/rules/p-gateways-1/#p-gateways-066), [P-GATEWAYS-067](/kb/rules/p-gateways-1/#p-gateways-067)).

### Choosing a controller and address
The controller is the settings record named by the Payment Gateway, or the single settings document of that name ([P-GATEWAYS-254](/kb/rules/p-gateways-3/#p-gateways-254)). Each provider builds its address: Braintree ([P-GATEWAYS-073](/kb/rules/p-gateways-1/#p-gateways-073)), GoCardless ([P-GATEWAYS-095](/kb/rules/p-gateways-1/#p-gateways-095)), PayPal ([P-GATEWAYS-182](/kb/rules/p-gateways-2/#p-gateways-182)), Paymob ([P-GATEWAYS-134](/kb/rules/p-gateways-2/#p-gateways-134)-P-GATEWAYS-137), Paytm ([P-GATEWAYS-201](/kb/rules/p-gateways-2/#p-gateways-201)), Razorpay ([P-GATEWAYS-216](/kb/rules/p-gateways-2/#p-gateways-216)), Stripe ([P-GATEWAYS-170](/kb/rules/p-gateways-2/#p-gateways-170)). A generic endpoint builds it from the gateway name alone ([P-GATEWAYS-255](/kb/rules/p-gateways-3/#p-gateways-255)). The documented contract with the paid document is its on_payment_authorized method ([P-GATEWAYS-035](/kb/rules/p-gateways-1/#p-gateways-035), [P-GATEWAYS-036](/kb/rules/p-gateways-1/#p-gateways-036)).

### Braintree
1. The page checks its parameters, gets a client token and shows the drop-in form ([P-GATEWAYS-041](/kb/rules/p-gateways-1/#p-gateways-041), [P-GATEWAYS-057](/kb/rules/p-gateways-1/#p-gateways-057), [P-GATEWAYS-080](/kb/rules/p-gateways-1/#p-gateways-080), [P-GATEWAYS-235](/kb/rules/p-gateways-2/#p-gateways-235)).
2. The browser posts the nonce to make_payment ([P-GATEWAYS-058](/kb/rules/p-gateways-1/#p-gateways-058), [P-GATEWAYS-236](/kb/rules/p-gateways-2/#p-gateways-236)); the account comes from the Payment Request ([P-GATEWAYS-079](/kb/rules/p-gateways-1/#p-gateways-079)).
3. The request is logged and a sale submitted for settlement ([P-GATEWAYS-074](/kb/rules/p-gateways-1/#p-gateways-074), [P-GATEWAYS-075](/kb/rules/p-gateways-1/#p-gateways-075)).
4. Status is set, the paid document and any success page hook run, and the browser is redirected ([P-GATEWAYS-076](/kb/rules/p-gateways-1/#p-gateways-076)-P-GATEWAYS-078).

### GoCardless
1. On Payment Request preparation, a usable mandate is charged at once and no link is produced ([P-GATEWAYS-092](/kb/rules/p-gateways-1/#p-gateways-092)-P-GATEWAYS-094).
2. Otherwise the checkout page starts a mandate sign-up with the provider ([P-GATEWAYS-059](/kb/rules/p-gateways-1/#p-gateways-059), [P-GATEWAYS-237](/kb/rules/p-gateways-2/#p-gateways-237), [P-GATEWAYS-238](/kb/rules/p-gateways-2/#p-gateways-238)).
3. On return, the flow is completed, the mandate recorded and the first charge made ([P-GATEWAYS-060](/kb/rules/p-gateways-1/#p-gateways-060), [P-GATEWAYS-239](/kb/rules/p-gateways-2/#p-gateways-239)-P-GATEWAYS-241).
4. The charge is logged, created and mapped to a status; the paid document is notified on success ([P-GATEWAYS-096](/kb/rules/p-gateways-1/#p-gateways-096)-P-GATEWAYS-100).
5. Later webhooks only change mandates, never payments ([P-GATEWAYS-081](/kb/rules/p-gateways-1/#p-gateways-081)-P-GATEWAYS-085).

### Mpesa
1. A phone payment request above the limit is split into several pushes, each with its own token ([P-GATEWAYS-112](/kb/rules/p-gateways-1/#p-gateways-112)-P-GATEWAYS-118).
2. Each answer is logged under the checkout identifier ([P-GATEWAYS-115](/kb/rules/p-gateways-1/#p-gateways-115)).
3. The callback is authenticated by token; for success the amounts of completed pushes are added up, and the paid document is authorised when the total reaches its grand total ([P-GATEWAYS-119](/kb/rules/p-gateways-1/#p-gateways-119)-P-GATEWAYS-125, [P-GATEWAYS-130](/kb/rules/p-gateways-2/#p-gateways-130)).
4. A message is pushed to the point of sale user ([P-GATEWAYS-122](/kb/rules/p-gateways-2/#p-gateways-122)).
5. A balance query follows the same pattern and stores a formatted balance ([P-GATEWAYS-105](/kb/rules/p-gateways-1/#p-gateways-105), [P-GATEWAYS-114](/kb/rules/p-gateways-1/#p-gateways-114), [P-GATEWAYS-126](/kb/rules/p-gateways-2/#p-gateways-126)-P-GATEWAYS-129).

### PayPal
1. An express checkout is opened and logged under its token ([P-GATEWAYS-182](/kb/rules/p-gateways-2/#p-gateways-182)-P-GATEWAYS-184).
2. On return the request is Authorized and the browser moved on ([P-GATEWAYS-185](/kb/rules/p-gateways-2/#p-gateways-185)-P-GATEWAYS-187, [P-GATEWAYS-193](/kb/rules/p-gateways-2/#p-gateways-193)).
3. A one-time payment is captured ([P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188)); a subscription creates a recurring profile, cancelling an old one first ([P-GATEWAYS-189](/kb/rules/p-gateways-2/#p-gateways-189)-P-GATEWAYS-191, [P-GATEWAYS-194](/kb/rules/p-gateways-2/#p-gateways-194)).
4. Notifications are validated, queued and handed to hooks ([P-GATEWAYS-195](/kb/rules/p-gateways-2/#p-gateways-195)-P-GATEWAYS-198).

### Paymob
1. A token is fetched and reused until near expiry ([P-GATEWAYS-132](/kb/rules/p-gateways-2/#p-gateways-132), [P-GATEWAYS-133](/kb/rules/p-gateways-2/#p-gateways-133), [P-GATEWAYS-147](/kb/rules/p-gateways-2/#p-gateways-147)-P-GATEWAYS-155).
2. Either a payment key and iframe address are produced ([P-GATEWAYS-134](/kb/rules/p-gateways-2/#p-gateways-134)-P-GATEWAYS-137) or an order is created and logged ([P-GATEWAYS-138](/kb/rules/p-gateways-2/#p-gateways-138), [P-GATEWAYS-139](/kb/rules/p-gateways-2/#p-gateways-139)).
3. The callback is verified by HMAC, matched to a request by order identifier, and judged ([P-GATEWAYS-140](/kb/rules/p-gateways-2/#p-gateways-140)-P-GATEWAYS-145, [P-GATEWAYS-156](/kb/rules/p-gateways-2/#p-gateways-156)-P-GATEWAYS-162).

### Paytm
1. A request is logged and its name used as order identifier ([P-GATEWAYS-201](/kb/rules/p-gateways-2/#p-gateways-201)); the page posts signed parameters ([P-GATEWAYS-202](/kb/rules/p-gateways-2/#p-gateways-202), [P-GATEWAYS-203](/kb/rules/p-gateways-2/#p-gateways-203), [P-GATEWAYS-244](/kb/rules/p-gateways-3/#p-gateways-244)).
2. On return the checksum and response code are checked, the status is enquired from the server and the request finished ([P-GATEWAYS-204](/kb/rules/p-gateways-2/#p-gateways-204)-P-GATEWAYS-206).

### Razorpay
1. For a subscription the subscription is created first ([P-GATEWAYS-212](/kb/rules/p-gateways-2/#p-gateways-212)-P-GATEWAYS-215); otherwise an order where needed ([P-GATEWAYS-216](/kb/rules/p-gateways-2/#p-gateways-216), [P-GATEWAYS-217](/kb/rules/p-gateways-2/#p-gateways-217)).
2. The payer pays in a modal, either on the checkout page ([P-GATEWAYS-055](/kb/rules/p-gateways-1/#p-gateways-055), [P-GATEWAYS-056](/kb/rules/p-gateways-1/#p-gateways-056), [P-GATEWAYS-245](/kb/rules/p-gateways-3/#p-gateways-245), [P-GATEWAYS-247](/kb/rules/p-gateways-3/#p-gateways-247)) or through the browser class ([P-GATEWAYS-052](/kb/rules/p-gateways-1/#p-gateways-052)-P-GATEWAYS-054, [P-GATEWAYS-227](/kb/rules/p-gateways-2/#p-gateways-227)-P-GATEWAYS-229).
3. The server fetches the payment to decide the status and notifies the paid document ([P-GATEWAYS-218](/kb/rules/p-gateways-2/#p-gateways-218)-P-GATEWAYS-221).
4. A scheduled job captures authorised payments ([P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225)). Subscriptions can be cancelled ([P-GATEWAYS-222](/kb/rules/p-gateways-2/#p-gateways-222)); notifications are handled like PayPal ([P-GATEWAYS-231](/kb/rules/p-gateways-2/#p-gateways-231)-P-GATEWAYS-234).

### Stripe
1. The page validates its parameters and takes a card token in the browser ([P-GATEWAYS-061](/kb/rules/p-gateways-1/#p-gateways-061), [P-GATEWAYS-062](/kb/rules/p-gateways-1/#p-gateways-062), [P-GATEWAYS-248](/kb/rules/p-gateways-3/#p-gateways-248)-P-GATEWAYS-250).
2. A subscription reference creates a customer and subscription ([P-GATEWAYS-163](/kb/rules/p-gateways-2/#p-gateways-163)-P-GATEWAYS-165, [P-GATEWAYS-251](/kb/rules/p-gateways-3/#p-gateways-251), [P-GATEWAYS-252](/kb/rules/p-gateways-3/#p-gateways-252)); otherwise one charge is made ([P-GATEWAYS-171](/kb/rules/p-gateways-2/#p-gateways-171), [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172), [P-GATEWAYS-175](/kb/rules/p-gateways-2/#p-gateways-175)).
3. The common finish notifies the paid document and builds the redirect ([P-GATEWAYS-173](/kb/rules/p-gateways-2/#p-gateways-173), [P-GATEWAYS-174](/kb/rules/p-gateways-2/#p-gateways-174)).

## Calculations
| Calculation | Rule in short | Rule ids |
|---|---|---|
| Stripe charge | amount times 100, truncated | [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172) |
| Razorpay order and checkout | amount times 100, truncated | [P-GATEWAYS-055](/kb/rules/p-gateways-1/#p-gateways-055), [P-GATEWAYS-217](/kb/rules/p-gateways-2/#p-gateways-217) |
| Razorpay add-ons | each amount times 100 in place; a process-wide flag stops a second conversion | [P-GATEWAYS-212](/kb/rules/p-gateways-2/#p-gateways-212), [P-GATEWAYS-230](/kb/rules/p-gateways-2/#p-gateways-230) |
| GoCardless charge | grand total of the reference times 100, truncated; request amount rounded to field precision | [P-GATEWAYS-092](/kb/rules/p-gateways-1/#p-gateways-092), [P-GATEWAYS-097](/kb/rules/p-gateways-1/#p-gateways-097) |
| Paymob payment key | (amount times 100), then truncated | [P-GATEWAYS-136](/kb/rules/p-gateways-2/#p-gateways-136) |
| Paymob order | amount truncated first, then times 100, so fractions are lost | [P-GATEWAYS-138](/kb/rules/p-gateways-2/#p-gateways-138) |
| Paytm amount | rounded to 2 decimals, no minor units | [P-GATEWAYS-203](/kb/rules/p-gateways-2/#p-gateways-203) |
| Braintree and PayPal | amount sent as received | [P-GATEWAYS-075](/kb/rules/p-gateways-1/#p-gateways-075), [P-GATEWAYS-183](/kb/rules/p-gateways-2/#p-gateways-183), [P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188) |
| Mpesa split | ceiling of amount over limit; last part is the remainder | [P-GATEWAYS-113](/kb/rules/p-gateways-1/#p-gateways-113) |
| Mpesa total paid | this amount plus other completed pushes | [P-GATEWAYS-120](/kb/rules/p-gateways-1/#p-gateways-120), [P-GATEWAYS-125](/kb/rules/p-gateways-2/#p-gateways-125) |
| Mpesa phone and password | 254 prefix after stripping leading zeros; Base64 of shortcode, pass key and timestamp | [P-GATEWAYS-106](/kb/rules/p-gateways-1/#p-gateways-106), [P-GATEWAYS-118](/kb/rules/p-gateways-1/#p-gateways-118) |
| Mpesa balances | parsed and formatted per account | [P-GATEWAYS-129](/kb/rules/p-gateways-2/#p-gateways-129) |
| Signatures | HMAC SHA-256 (GoCardless, Razorpay), HMAC SHA-512 (Paymob), SHA-256 token hash (Mpesa) | [P-GATEWAYS-084](/kb/rules/p-gateways-1/#p-gateways-084), [P-GATEWAYS-223](/kb/rules/p-gateways-2/#p-gateways-223), [P-GATEWAYS-157](/kb/rules/p-gateways-2/#p-gateways-157), [P-GATEWAYS-123](/kb/rules/p-gateways-2/#p-gateways-123) |
| Stripe minimum charge | refuse an amount below the currency minimum | [P-GATEWAYS-030](/kb/rules/p-gateways-1/#p-gateways-030), [P-GATEWAYS-169](/kb/rules/p-gateways-2/#p-gateways-169) |

The multiplication by 100 is applied to every currency, whatever its number of minor units.

## Ledger postings
| Ledger | Posting |
|---|---|
| general, stock, payment, tax | none; no code in this package writes a ledger |

The only accounting-adjacent record is the Mode of Payment created for a gateway account ([P-GATEWAYS-131](/kb/rules/p-gateways-2/#p-gateways-131)), and the receipt numbers written to the POS Invoice ([P-GATEWAYS-120](/kb/rules/p-gateways-1/#p-gateways-120)).

## Validations by document
| Document or page | Refusal or check | Rule ids |
|---|---|---|
| Web Form | amount field must be chosen, or the fixed amount above zero | [P-GATEWAYS-063](/kb/rules/p-gateways-1/#p-gateways-063), [P-GATEWAYS-064](/kb/rules/p-gateways-1/#p-gateways-064) |
| Braintree Settings, Payment Request | unsupported currency | [P-GATEWAYS-023](/kb/rules/p-gateways-1/#p-gateways-023), [P-GATEWAYS-072](/kb/rules/p-gateways-1/#p-gateways-072) |
| GoCardless Settings | client cannot be built; unsupported currency | [P-GATEWAYS-027](/kb/rules/p-gateways-1/#p-gateways-027), [P-GATEWAYS-087](/kb/rules/p-gateways-1/#p-gateways-087), [P-GATEWAYS-088](/kb/rules/p-gateways-1/#p-gateways-088), [P-GATEWAYS-091](/kb/rules/p-gateways-1/#p-gateways-091) |
| GoCardless Mandate | usability by provider status | [P-GATEWAYS-094](/kb/rules/p-gateways-1/#p-gateways-094) |
| Mpesa Settings | currency other than KES; balance button without credentials; provider errors; push preparation errors | [P-GATEWAYS-028](/kb/rules/p-gateways-1/#p-gateways-028), [P-GATEWAYS-047](/kb/rules/p-gateways-1/#p-gateways-047), [P-GATEWAYS-110](/kb/rules/p-gateways-1/#p-gateways-110), [P-GATEWAYS-115](/kb/rules/p-gateways-1/#p-gateways-115), [P-GATEWAYS-117](/kb/rules/p-gateways-1/#p-gateways-117), [P-GATEWAYS-126](/kb/rules/p-gateways-2/#p-gateways-126) |
| PayPal Settings | unsupported currency; credential test; express checkout failure; profile action failure; invalid notification | [P-GATEWAYS-024](/kb/rules/p-gateways-1/#p-gateways-024), [P-GATEWAYS-179](/kb/rules/p-gateways-2/#p-gateways-179), [P-GATEWAYS-181](/kb/rules/p-gateways-2/#p-gateways-181), [P-GATEWAYS-183](/kb/rules/p-gateways-2/#p-gateways-183), [P-GATEWAYS-194](/kb/rules/p-gateways-2/#p-gateways-194), [P-GATEWAYS-196](/kb/rules/p-gateways-2/#p-gateways-196), [P-GATEWAYS-197](/kb/rules/p-gateways-2/#p-gateways-197) |
| Paymob Settings | order identifier and amount required; any build or order error | [P-GATEWAYS-134](/kb/rules/p-gateways-2/#p-gateways-134), [P-GATEWAYS-137](/kb/rules/p-gateways-2/#p-gateways-137), [P-GATEWAYS-139](/kb/rules/p-gateways-2/#p-gateways-139) |
| Paytm Settings | currency other than INR; checksum or response code failure | [P-GATEWAYS-029](/kb/rules/p-gateways-1/#p-gateways-029), [P-GATEWAYS-200](/kb/rules/p-gateways-2/#p-gateways-200), [P-GATEWAYS-204](/kb/rules/p-gateways-2/#p-gateways-204) |
| Razorpay Settings | unsupported currency; key test; invalid notification; document without get_razorpay_order | [P-GATEWAYS-025](/kb/rules/p-gateways-1/#p-gateways-025), [P-GATEWAYS-211](/kb/rules/p-gateways-2/#p-gateways-211), [P-GATEWAYS-210](/kb/rules/p-gateways-2/#p-gateways-210), [P-GATEWAYS-227](/kb/rules/p-gateways-2/#p-gateways-227), [P-GATEWAYS-232](/kb/rules/p-gateways-2/#p-gateways-232), [P-GATEWAYS-233](/kb/rules/p-gateways-2/#p-gateways-233) |
| Stripe Settings | unsupported currency; below minimum; credential test | [P-GATEWAYS-026](/kb/rules/p-gateways-1/#p-gateways-026), [P-GATEWAYS-167](/kb/rules/p-gateways-2/#p-gateways-167)-P-GATEWAYS-169 |
| Payment pages | missing parameters, or invalid or cancelled token | [P-GATEWAYS-041](/kb/rules/p-gateways-1/#p-gateways-041)-P-GATEWAYS-045, [P-GATEWAYS-235](/kb/rules/p-gateways-2/#p-gateways-235), [P-GATEWAYS-237](/kb/rules/p-gateways-2/#p-gateways-237), [P-GATEWAYS-239](/kb/rules/p-gateways-2/#p-gateways-239), [P-GATEWAYS-244](/kb/rules/p-gateways-3/#p-gateways-244), [P-GATEWAYS-245](/kb/rules/p-gateways-3/#p-gateways-245), [P-GATEWAYS-248](/kb/rules/p-gateways-3/#p-gateways-248), [P-GATEWAYS-253](/kb/rules/p-gateways-3/#p-gateways-253) |
| Payment Gateway | controller cannot be loaded; generic checkout address misconfigured | [P-GATEWAYS-254](/kb/rules/p-gateways-3/#p-gateways-254), [P-GATEWAYS-255](/kb/rules/p-gateways-3/#p-gateways-255) |
| Webhooks and callbacks | signature or token check | [P-GATEWAYS-081](/kb/rules/p-gateways-1/#p-gateways-081), [P-GATEWAYS-084](/kb/rules/p-gateways-1/#p-gateways-084), [P-GATEWAYS-124](/kb/rules/p-gateways-2/#p-gateways-124), [P-GATEWAYS-162](/kb/rules/p-gateways-2/#p-gateways-162), [P-GATEWAYS-232](/kb/rules/p-gateways-2/#p-gateways-232) |
| Any ERPNext-dependent code | ERPNext missing | [P-GATEWAYS-260](/kb/rules/p-gateways-3/#p-gateways-260) |

## Configuration switches
| Setting | Effect | Rule ids |
|---|---|---|
| Web Form accept_payment, amount_based_on_field, amount_field, amount, currency, payment_gateway | turn payment on and define it | [P-GATEWAYS-064](/kb/rules/p-gateways-1/#p-gateways-064)-P-GATEWAYS-067, [P-GATEWAYS-257](/kb/rules/p-gateways-3/#p-gateways-257) |
| Braintree use_sandbox | sandbox or production environment | [P-GATEWAYS-071](/kb/rules/p-gateways-1/#p-gateways-071) |
| GoCardless use_sandbox | sandbox or live | [P-GATEWAYS-089](/kb/rules/p-gateways-1/#p-gateways-089) |
| GoCardless webhooks_secret | accepted webhook signatures, cached | [P-GATEWAYS-085](/kb/rules/p-gateways-1/#p-gateways-085), [P-GATEWAYS-086](/kb/rules/p-gateways-1/#p-gateways-086) |
| Mpesa sandbox | server, shortcode and transaction type | [P-GATEWAYS-103](/kb/rules/p-gateways-1/#p-gateways-103), [P-GATEWAYS-107](/kb/rules/p-gateways-1/#p-gateways-107), [P-GATEWAYS-116](/kb/rules/p-gateways-1/#p-gateways-116) |
| Mpesa transaction_limit (default 150000) | splitting of requests | [P-GATEWAYS-008](/kb/rules/p-gateways-1/#p-gateways-008), [P-GATEWAYS-113](/kb/rules/p-gateways-1/#p-gateways-113) |
| PayPal paypal_sandbox and the request's use_sandbox | endpoint and, for use_sandbox, site configuration credentials | [P-GATEWAYS-176](/kb/rules/p-gateways-2/#p-gateways-176), [P-GATEWAYS-177](/kb/rules/p-gateways-2/#p-gateways-177), [P-GATEWAYS-180](/kb/rules/p-gateways-2/#p-gateways-180) |
| Paymob iframe, payment_integration | iframe and integration used | [P-GATEWAYS-136](/kb/rules/p-gateways-2/#p-gateways-136), [P-GATEWAYS-151](/kb/rules/p-gateways-2/#p-gateways-151) |
| Paytm staging | staging addresses and fixed website and industry | [P-GATEWAYS-202](/kb/rules/p-gateways-2/#p-gateways-202) |
| Razorpay use_sandbox in request data, and site keys | key selection | [P-GATEWAYS-221](/kb/rules/p-gateways-2/#p-gateways-221), [P-GATEWAYS-246](/kb/rules/p-gateways-3/#p-gateways-246) |
| converted_rupee_to_paisa (configuration flag) | skips add-on conversion | [P-GATEWAYS-212](/kb/rules/p-gateways-2/#p-gateways-212), [P-GATEWAYS-230](/kb/rules/p-gateways-2/#p-gateways-230) |
| Stripe redirect_url | overrides the result page | [P-GATEWAYS-173](/kb/rules/p-gateways-2/#p-gateways-173) |
| Stripe request use_sandbox | sandbox publishable key | [P-GATEWAYS-249](/kb/rules/p-gateways-3/#p-gateways-249) |
| flags.ignore_mandatory | skips credential checks on save | [P-GATEWAYS-069](/kb/rules/p-gateways-1/#p-gateways-069), [P-GATEWAYS-166](/kb/rules/p-gateways-2/#p-gateways-166), [P-GATEWAYS-178](/kb/rules/p-gateways-2/#p-gateways-178), [P-GATEWAYS-209](/kb/rules/p-gateways-2/#p-gateways-209), [P-GATEWAYS-224](/kb/rules/p-gateways-2/#p-gateways-224) |

## Scheduled and background work
| Work | When | Rule ids |
|---|---|---|
| Capture authorised Razorpay payments | every scheduler tick | [P-GATEWAYS-033](/kb/rules/p-gateways-1/#p-gateways-033), [P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225) |
| Process a PayPal notification | long queue, 600 seconds | [P-GATEWAYS-195](/kb/rules/p-gateways-2/#p-gateways-195), [P-GATEWAYS-198](/kb/rules/p-gateways-2/#p-gateways-198) |
| Process a Razorpay notification | long queue, 600 seconds | [P-GATEWAYS-231](/kb/rules/p-gateways-2/#p-gateways-231), [P-GATEWAYS-234](/kb/rules/p-gateways-2/#p-gateways-234) |

## Callable methods
Methods marked guest can be called without signing in.

| Method | Purpose | Rule ids |
|---|---|---|
| web form accept (guest) | save, then redirect to payment | [P-GATEWAYS-068](/kb/rules/p-gateways-1/#p-gateways-068) |
| get_checkout_url (guest) | generic payment address | [P-GATEWAYS-255](/kb/rules/p-gateways-3/#p-gateways-255) |
| GoCardless webhooks (guest) | mandate events | [P-GATEWAYS-081](/kb/rules/p-gateways-1/#p-gateways-081) |
| Mpesa verify_transaction, process_balance_info (guest) | callbacks | [P-GATEWAYS-119](/kb/rules/p-gateways-1/#p-gateways-119)-P-GATEWAYS-128 |
| Mpesa get_account_balance_info | balance query | [P-GATEWAYS-114](/kb/rules/p-gateways-1/#p-gateways-114) |
| Paymob callback (guest) | transaction result | [P-GATEWAYS-140](/kb/rules/p-gateways-2/#p-gateways-140)-P-GATEWAYS-145 |
| Paymob refresh_access_token | new token, returned to caller | [P-GATEWAYS-132](/kb/rules/p-gateways-2/#p-gateways-132) |
| Paymob update_paymob_settings | overwrite six settings | [P-GATEWAYS-146](/kb/rules/p-gateways-2/#p-gateways-146) |
| PayPal get_express_checkout_details, confirm_payment, create_recurring_profile, ipn_handler (guest) | approval, capture, profile, notification | [P-GATEWAYS-187](/kb/rules/p-gateways-2/#p-gateways-187)-P-GATEWAYS-191, [P-GATEWAYS-195](/kb/rules/p-gateways-2/#p-gateways-195) |
| Paytm verify_transaction (guest) | return from provider | [P-GATEWAYS-204](/kb/rules/p-gateways-2/#p-gateways-204)-P-GATEWAYS-206 |
| Razorpay clear | empty the keys | [P-GATEWAYS-051](/kb/rules/p-gateways-1/#p-gateways-051), [P-GATEWAYS-224](/kb/rules/p-gateways-2/#p-gateways-224) |
| Razorpay get_api_key, get_order, order_payment_success, order_payment_failure, razorpay_subscription_callback (guest) | checkout and notification | [P-GATEWAYS-226](/kb/rules/p-gateways-2/#p-gateways-226)-P-GATEWAYS-229, [P-GATEWAYS-231](/kb/rules/p-gateways-2/#p-gateways-231) |
| Braintree page make_payment (guest) | charge | [P-GATEWAYS-236](/kb/rules/p-gateways-2/#p-gateways-236) |
| GoCardless check_mandate, confirm_payment (guest) | mandate sign-up and first charge | [P-GATEWAYS-238](/kb/rules/p-gateways-2/#p-gateways-238), [P-GATEWAYS-240](/kb/rules/p-gateways-2/#p-gateways-240) |
| Razorpay page make_payment (guest) | authorise | [P-GATEWAYS-247](/kb/rules/p-gateways-3/#p-gateways-247) |
| Stripe page make_payment (guest) | charge or subscribe | [P-GATEWAYS-251](/kb/rules/p-gateways-3/#p-gateways-251) |

Cancel and success pages are also reachable and act on query values ([P-GATEWAYS-046](/kb/rules/p-gateways-1/#p-gateways-046), [P-GATEWAYS-242](/kb/rules/p-gateways-3/#p-gateways-242), [P-GATEWAYS-243](/kb/rules/p-gateways-3/#p-gateways-243)). Service addresses, callback types and outcome codes are fixed in code ([P-GATEWAYS-034](/kb/rules/p-gateways-1/#p-gateways-034), [P-GATEWAYS-037](/kb/rules/p-gateways-1/#p-gateways-037)-P-GATEWAYS-040).

## India-specific behaviour
- Paytm accepts only INR ([P-GATEWAYS-029](/kb/rules/p-gateways-1/#p-gateways-029), [P-GATEWAYS-200](/kb/rules/p-gateways-2/#p-gateways-200)); it uses signed parameters, a checksum on return and a server-side status enquiry ([P-GATEWAYS-201](/kb/rules/p-gateways-2/#p-gateways-201)-P-GATEWAYS-206).
- Razorpay defaults the order currency to INR, works in paise, supports subscriptions and add-ons, and captures authorised payments on a schedule ([P-GATEWAYS-212](/kb/rules/p-gateways-2/#p-gateways-212), [P-GATEWAYS-213](/kb/rules/p-gateways-2/#p-gateways-213), [P-GATEWAYS-216](/kb/rules/p-gateways-2/#p-gateways-216), [P-GATEWAYS-217](/kb/rules/p-gateways-2/#p-gateways-217), [P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225), [P-GATEWAYS-230](/kb/rules/p-gateways-2/#p-gateways-230)).
- No tax or statutory calculation exists in this package.

## Reports
There are no report definitions. The one report-like view is the Mpesa balance dashboard: it answers what each account of the shortcode holds; there are no filters; rows are accounts, with current, available, reserved and uncleared balances taken from the provider answer and formatted as KES ([P-GATEWAYS-048](/kb/rules/p-gateways-1/#p-gateways-048), [P-GATEWAYS-129](/kb/rules/p-gateways-2/#p-gateways-129)).

## Porting notes

### Trust and security
- Guest endpoints take amounts and references from the browser and do not compare them with the paid document ([P-GATEWAYS-236](/kb/rules/p-gateways-2/#p-gateways-236), [P-GATEWAYS-251](/kb/rules/p-gateways-3/#p-gateways-251), [P-GATEWAYS-255](/kb/rules/p-gateways-3/#p-gateways-255)). Derive them on the server.
- A guest can write into any Integration Request whose name is known ([P-GATEWAYS-228](/kb/rules/p-gateways-2/#p-gateways-228)); get_order loads any document without a permission check ([P-GATEWAYS-227](/kb/rules/p-gateways-2/#p-gateways-227)); the caller of check_mandate chooses the customer ([P-GATEWAYS-238](/kb/rules/p-gateways-2/#p-gateways-238)).
- Sandbox key selection can be driven by request data ([P-GATEWAYS-221](/kb/rules/p-gateways-2/#p-gateways-221)).
- Notifications from PayPal and Razorpay are not signature-checked ([P-GATEWAYS-196](/kb/rules/p-gateways-2/#p-gateways-196), [P-GATEWAYS-232](/kb/rules/p-gateways-2/#p-gateways-232)). Paymob compares signatures with a plain comparison ([P-GATEWAYS-162](/kb/rules/p-gateways-2/#p-gateways-162)).
- GoCardless secrets are stored as plain data ([P-GATEWAYS-005](/kb/rules/p-gateways-1/#p-gateways-005)); Paymob returns the raw token to the client ([P-GATEWAYS-132](/kb/rules/p-gateways-2/#p-gateways-132)).

### Idempotency and concurrency
- Braintree and Stripe send no idempotency key ([P-GATEWAYS-075](/kb/rules/p-gateways-1/#p-gateways-075), [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172)); GoCardless does ([P-GATEWAYS-097](/kb/rules/p-gateways-1/#p-gateways-097)).
- Resubmitting a Razorpay token re-queues a completed request ([P-GATEWAYS-218](/kb/rules/p-gateways-2/#p-gateways-218)); PayPal has no guard against a second confirm ([P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188)).
- Mpesa checks status without a row lock ([P-GATEWAYS-119](/kb/rules/p-gateways-1/#p-gateways-119)); the scheduled capture does not lock between runs ([P-GATEWAYS-225](/kb/rules/p-gateways-2/#p-gateways-225)); gateway creation is check-then-insert ([P-GATEWAYS-256](/kb/rules/p-gateways-3/#p-gateways-256)).

### Transactions and process state
- Web form documents stay saved if payment is abandoned ([P-GATEWAYS-068](/kb/rules/p-gateways-1/#p-gateways-068)).
- Explicit commits occur inside saves and callbacks ([P-GATEWAYS-111](/kb/rules/p-gateways-1/#p-gateways-111), [P-GATEWAYS-139](/kb/rules/p-gateways-2/#p-gateways-139), [P-GATEWAYS-188](/kb/rules/p-gateways-2/#p-gateways-188), [P-GATEWAYS-195](/kb/rules/p-gateways-2/#p-gateways-195)); an error log written before a refusal can be rolled back ([P-GATEWAYS-115](/kb/rules/p-gateways-1/#p-gateways-115)).
- The Braintree client configuration and the add-on conversion flag are process-wide ([P-GATEWAYS-071](/kb/rules/p-gateways-1/#p-gateways-071), [P-GATEWAYS-230](/kb/rules/p-gateways-2/#p-gateways-230)).
- Lookups by text match on serialised JSON are fragile ([P-GATEWAYS-144](/kb/rules/p-gateways-2/#p-gateways-144)).

### Apparent defects to decide on
- Money is truncated after floating point multiplication ([P-GATEWAYS-055](/kb/rules/p-gateways-1/#p-gateways-055), [P-GATEWAYS-172](/kb/rules/p-gateways-2/#p-gateways-172)); Paymob orders lose fractions ([P-GATEWAYS-138](/kb/rules/p-gateways-2/#p-gateways-138)).
- GoCardless reports success for a merely Authorized payment ([P-GATEWAYS-099](/kb/rules/p-gateways-1/#p-gateways-099)); its failure address is malformed when a message is present ([P-GATEWAYS-100](/kb/rules/p-gateways-1/#p-gateways-100)); webhooks ignore payment events ([P-GATEWAYS-082](/kb/rules/p-gateways-1/#p-gateways-082)).
- The Paymob payment address writes no Integration Request, so its callback may find none ([P-GATEWAYS-136](/kb/rules/p-gateways-2/#p-gateways-136)).
- A failed Braintree charge message promises a refund that no code performs ([P-GATEWAYS-074](/kb/rules/p-gateways-1/#p-gateways-074)).
- Stripe verification runs after the gateway records are written and relies on rollback ([P-GATEWAYS-166](/kb/rules/p-gateways-2/#p-gateways-166)).
- The web form fields are placed after a field this installer does not create ([P-GATEWAYS-257](/kb/rules/p-gateways-3/#p-gateways-257)).
- A new access token is requested for every Mpesa connector, and a refused login surfaces as a missing key ([P-GATEWAYS-103](/kb/rules/p-gateways-1/#p-gateways-103), [P-GATEWAYS-104](/kb/rules/p-gateways-1/#p-gateways-104)).

## Open questions
- No automatic caller of the GoCardless secret cache clearing was found, so a changed secret may not take effect until the cache is cleared ([P-GATEWAYS-085](/kb/rules/p-gateways-1/#p-gateways-085), [P-GATEWAYS-086](/kb/rules/p-gateways-1/#p-gateways-086)).
- Whether the two dates compared for a GoCardless charge always have compatible types was not established ([P-GATEWAYS-093](/kb/rules/p-gateways-1/#p-gateways-093)).
- Which Mpesa Settings attributes end up in the logged data depends on the framework object ([P-GATEWAYS-114](/kb/rules/p-gateways-1/#p-gateways-114)).
- The package shows no caller for Paymob order creation ([P-GATEWAYS-138](/kb/rules/p-gateways-2/#p-gateways-138)) or the generic checkout address ([P-GATEWAYS-255](/kb/rules/p-gateways-3/#p-gateways-255)).
- No app in the available sources registers the subscription notification hook ([P-GATEWAYS-198](/kb/rules/p-gateways-2/#p-gateways-198)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/p-gateways-1/) | P-GATEWAYS-001 to P-GATEWAYS-120 |
| [Part 2](/kb/rules/p-gateways-2/) | P-GATEWAYS-121 to P-GATEWAYS-240 |
| [Part 3](/kb/rules/p-gateways-3/) | P-GATEWAYS-241 to P-GATEWAYS-260 |
