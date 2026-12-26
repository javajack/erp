---
title: "I-REST: rules 241 to 252"
description: "Rule catalogue for Income tax, audit trail, VAT and remaining India compliance modules, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Income tax, audit trail, VAT and remaining India compliance modules](/kb/india-gst/i-rest/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-rest-241"></a>

### I-REST-241 · Authenticate and route the account

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Authenticate before showing routed content. Prefer a stored secret, which clears client session. Otherwise load a session and, only when present, submit its ID for validation. Clear session on `InvalidSessionError`, retain it for other errors or absent secret and persist a returned secret on success. Route secret holders to account access including purchases and payment, session-only users to email verification and others to authentication.

**Conditions**

- On startup and navigation compare authentication and mail routes individually, treating all other destinations as home. Replace mismatches.

**Steps**

1. Show the session email. Changing email clears the session. Refresh reruns authentication. Both request authentication routing subject to the guard.
2. On leaving the page hand history back to the framework. On redisplay resume listening and replace the inner route from the current path.

**Refused when**

- Invalid sessions lose verification access. Other validation errors leave the user awaiting verification.

**Evidence** [IndiaComplianceAccountApp.vue L32–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/IndiaComplianceAccountApp.vue#L32-L64) `<module>`; [india_compliance_account.bundle.js L20–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/india_compliance_account.bundle.js#L20-L62) `<module>`; [MailSentPage.vue L29–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/MailSentPage.vue#L29-L52) `<module>`; [router.js L7–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/router.js#L7-L36) `<module>`; [AuthService.js L32–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L32-L57) `<module>`; [auth.js L9–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/auth.js#L9-L75) `<module>`

---

<a id="i-rest-242"></a>

### I-REST-242 · Call the account provider

`integration` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Append the endpoint to the HTTPS ASP provider version-one base at asp.resilient.tech. Use cross-origin JSON, POST unless overridden, overlay supplied headers and encode a truthy body. When authorization is requested send the supplied secret or fetch the stored secret for the API key header. On HTTP success merge decoded data over a true success flag. Otherwise return response data with failure, extracted error and an invalid-token flag for exception types containing `InvalidAuthorizationToken`.

**Conditions**

- The browser invokes the provider wrapper.

**Refused when**

- On provider refusal strip the exception prefix or join decoded server messages by newline, falling back to retry guidance. Display unless silent.

**Porting notes**

- Network and malformed JSON errors can lack the response object assumed by the error handler.

**Evidence** [india_compliance_account.bundle.js L68–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/india_compliance_account.bundle.js#L68-L132) `<module>`; [AuthService.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L1-L9) `<module>`

---

<a id="i-rest-243"></a>

### I-REST-243 · Validate account enrollment

`validation` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Default to signup with trimmed email and GSTIN. Login requires only trimmed email. On edits clear server errors and validate the changed input. Accept a nonempty quoted email local part or dot-separated nonempty parts excluding whitespace, angle, round and square brackets, backslash, comma, semicolon, colon, at sign and double quote. After the at sign require a bracketed dotted address of four one-to-three digit groups or dot-separated alphanumeric or hyphen labels ending in an alphabetic suffix of at least two letters. For signup check [I-REST-171](/kb/rules/i-rest-2/#i-rest-171) silently and use the normalized value for trial lookup.

**Conditions**

- Block while loading, redirecting, missing required values or lacking success on any required input. Switching modes clears server error.

**Steps**

1. Offer a trial for a truthy eligibility result and ordinary signup otherwise.

**Refused when**

- Missing email prompts for one.
- An invalid address is flagged as invalid email.
- On enrollment a missing registration prompts for GSTIN.
- Failed registration validation identifies an invalid number.
- A trial lookup error blocks submission and displays the returned reason.

**Porting notes**

- No request sequence guard prevents a late eligibility result overwriting a newer one.

**Evidence** [AuthPage.vue L29–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AuthPage.vue#L29-L45) `<module>`; [AuthForm.vue L1–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/components/auth/AuthForm.vue#L1-L26) `<module>`; [AuthForm.vue L62–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/components/auth/AuthForm.vue#L62-L104) `<module>`; [AuthForm.vue L136–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/components/auth/AuthForm.vue#L136-L170) `<module>`; [AuthService.js L25–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L25-L30) `<module>`; [datatype.js L41–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datatype.js#L41-L43) `<module>`; [utils.js L503–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/utils.js#L503-L507) `<module>`; [utils.js L519–521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/utils.js#L519-L521) `<module>`

---

<a id="i-rest-244"></a>

### I-REST-244 · Request account verification

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

When submitted set loading, clear server error and stop for existing input errors. Login sends email, signup sends email and the trimmed registration input. Both suppress provider popups. Clear loading after response. On success store any session then request the mail screen with email query, even without a returned session, subject to [I-REST-241](/kb/rules/i-rest-3/#i-rest-241).

**Conditions**

- The form is enabled under [I-REST-243](/kb/rules/i-rest-3/#i-rest-243).

**Refused when**

- Returned errors appear inline and prevent redirection.

**Evidence** [AuthForm.vue L107–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/components/auth/AuthForm.vue#L107-L134) `<module>`; [AuthService.js L11–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L11-L23) `<module>`; [auth.js L46–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/auth.js#L46-L49) `<module>`

---

<a id="i-rest-245"></a>

### I-REST-245 · Fetch account details and update billing

`integration` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Load subscription, calculator or billing details by authenticated GET and store the response under the corresponding type. Send billing changes under `new_billing_details` by authenticated POST and replace billing state with the result. For either request, invalid authorization triggers secret removal before other failure checks.

**Conditions**

- A page requests details or billing updates.

**Refused when**

- Invalid tokens clear login credentials.
- An unsuccessful detail load or absent message aborts the operation without further explanation here.
- An unsuccessful billing update or absent message also aborts without additional guidance.

**Evidence** [AccountService.js L1–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AccountService.js#L1-L14) `<module>`; [account.js L4–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/account.js#L4-L50) `<module>`

---

<a id="i-rest-246"></a>

### I-REST-246 · Present account usage and logout

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Load subscription, consume the stored notice once and show registered email. Exactly −1 total credits means unlimited, so show used credits and next billing date and hide purchase. Otherwise show available credits and validity. Display credits with zero decimals and dates only when present. Interpret the last sync as Unix time in system timezone, falling back to current system datetime and converting for the user.

**Conditions**

- The account home opens.

**Steps**

1. Usage opens Integration Request filtered to the India Compliance API service. Only confirmed logout clears the secret and requests authentication.

**Evidence** [AccountPage.vue L6–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L6-L37) `<module>`; [AccountPage.vue L91–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L91-L107) `<module>`; [AccountPage.vue L184–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L184-L225) `<module>`; [utils.js L1–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/utils.js#L1-L3) `<module>`

---

<a id="i-rest-247"></a>

### I-REST-247 · Retrieve and email account invoices

`integration` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Require both dates defaulting from 12 months before today through today, allow equal dates and default optional email to the subscription email. Post both dates with authorization. Render nonempty results or an empty history. Only clicking an invoice requests an email with that invoice name and the current address. Confirm delivery request only on success.

**Conditions**

- History is requested or a returned invoice is selected.

**Refused when**

- A start later than the end blocks the request and explains the date ordering.

**Evidence** [AccountPage.vue L108–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L108-L182) `<module>`; [AccountService.js L32–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AccountService.js#L32-L46) `<module>`

---

<a id="i-rest-248"></a>

### I-REST-248 · Normalize credit quantity

`calculation` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Initialize committed and input quantities from calculator default. A click with changed quantity recalculates only. Above maximum set maximum, below minimum set minimum and otherwise round nonmultiples upward to the next configured multiple. Copy the result back to the input. Only a click with unchanged quantity proceeds to payment.

**Conditions**

- Disable the button during redirect.

**Edge cases**

- The rounded quantity receives no second upper-bound check.

**Formula**

Within bounds use ceiling of input divided by multiplier, times multiplier.

**Evidence** [PurchaseCreditsPage.vue L12–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L12-L32) `<module>`; [PurchaseCreditsPage.vue L108–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L108-L131) `<module>`; [PurchaseCreditsPage.vue L166–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L166-L185) `<module>`; [PurchaseCreditsPage.vue L209–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L209-L229) `<module>`

---

<a id="i-rest-249"></a>

### I-REST-249 · Price credits progressively

`calculation` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Traverse provider rate entries in browser enumeration order. Each key represents a tranche size, potentially infinite. Consume the smaller of remaining committed credits and that size. Add quantity times rate divided by 100 in rupees, subtract the consumed quantity and stop at zero or exhaustion of rates. Compute GST on the combined net without intermediate rounding. Default display precision is two places.

**Conditions**

- Pricing uses committed credits and provider tax percentage.

**Formula**

Net = sum of tranche charges. GST = net × tax rate / 100. Payable = net + GST.

**Evidence** [PurchaseCreditsPage.vue L34–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L34-L75) `<module>`; [PurchaseCreditsPage.vue L137–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L137-L164) `<module>`; [utils.js L1–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/utils.js#L1-L3) `<module>`

---

<a id="i-rest-250"></a>

### I-REST-250 · Place an API credit order

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

An unchanged quantity starts redirect mode and captures credits, net, tax, percentage, payable and validity calculated by adding configured months to today. Reset previous order, post credits and full payable with authorization and clear redirect mode after the result. Only success with `order_token` stores the augmented order and opens payment.

**Conditions**

- [I-REST-248](/kb/rules/i-rest-3/#i-rest-248) has no pending input change.

**Refused when**

- Invalid authorization clears the secret and fails creation.
- Unsuccessful creation or missing token blocks payment and directs the user to support.

**Evidence** [PurchaseCreditsPage.vue L179–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PurchaseCreditsPage.vue#L179-L207) `<module>`; [account.js L53–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/account.js#L53-L72) `<module>`; [AccountService.js L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AccountService.js#L16-L22) `<module>`

---

<a id="i-rest-251"></a>

### I-REST-251 · Consume and verify a payment order

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence medium

Read and immediately clear the stored order. With a token load the Cashfree drop-in, initialize card, net banking, app and UPI options and fetch billing details. Only a success callback with order status `PAID` posts its order ID for authenticated verification. Other success callbacks do nothing. Successful verification returns home with the quantity in a success notice.

**Conditions**

- Payment page opens with a stored order and token.

**Refused when**

- Missing order or token returns home with an invalid-order notice.
- Failed verification or a reported error returns home with the error.
- Gateway order errors redirect home with the order reason.
- Other failures raise a payment error with the transaction message or retry guidance.

**Open questions**

- How does the external provider settle the payment and ensure credits are applied once?

**Evidence** [PaymentPage.vue L231–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L231-L305) `<module>`; [AccountService.js L24–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AccountService.js#L24-L30) `<module>`; [account.js L74–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/account.js#L74-L80) `<module>`

---

<a id="i-rest-252"></a>

### I-REST-252 · Edit payment billing address

`defaulting` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

Prefill billing registration, business name, both address lines, city, state, country and postcode. Offer boot state choices only for India ignoring case, both initially and on country change. Identical serialized values close without saving. Otherwise replace local values before [I-REST-245](/kb/rules/i-rest-3/#i-rest-245) and close with confirmation after the call returns.

**Conditions**

- The payment user opens billing edit.

**Edge cases**

- Serialized key order affects equality and local edits have no explicit rollback here.

**Evidence** [PaymentPage.vue L94–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L94-L130) `<module>`; [PaymentPage.vue L134–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L134-L228) `<module>`

---
