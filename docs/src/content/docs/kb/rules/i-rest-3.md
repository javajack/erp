---
title: "I-REST: rules 241 to 261"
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

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-244"></a>

### I-REST-244 · Request account verification

`state` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

When submitted set loading, clear server error and stop for existing input errors. Login sends email, signup sends email and the trimmed registration input. Both suppress provider popups. Clear loading after response. On success store any session then request the mail screen with email query, even without a returned session, subject to [I-REST-241](/kb/rules/i-rest-3/#i-rest-241).

**Conditions**

- The form is enabled under [I-REST-243](/kb/rules/i-rest-3/#i-rest-243).

**Refused when**

- Returned errors appear inline and prevent redirection.

**Edge cases**

- Stopping for an input error happens after loading is set and leaves it set.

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
2. The action list also links to the community forum for India Compliance, a new bug report on the project repository and a support email to `api-support@indiacompliance.app`.

**Evidence** [AccountPage.vue L6–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L6-L37) `<module>`; [AccountPage.vue L91–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L91-L107) `<module>`; [AccountPage.vue L184–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L184-L225) `<module>`; [utils.js L1–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/utils.js#L1-L3) `<module>`; [AccountPage.vue L41–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/AccountPage.vue#L41-L61) `<module>`

**Audit** round 3 (after the re-read): faithful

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

**Audit** round 3 (after the re-read): faithful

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

**Audit** round 3 (after the re-read): faithful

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
- If saving finds the authorization invalid, the billing update only clears the stored secret and returns, and the success alert is still shown.
- Opening the editor or clearing the country assumes a country value is present, because it is lower-cased without a guard.

**Evidence** [PaymentPage.vue L94–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L94-L130) `<module>`; [PaymentPage.vue L134–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L134-L228) `<module>`; [account.js L44–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/store/modules/account.js#L44-L51) `<module>`; [PaymentPage.vue L183–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/pages/PaymentPage.vue#L183-L196) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-253"></a>

### I-REST-253 · Keep GST account and credential rows through company data deletion

`data-model` · trigger `called-by:company transaction deletion` · applies to GST Account, GST Credential, Transaction Deletion Record · India-specific · confidence high

When the ERP builds the list of document types that a company transaction deletion must leave alone, this app adds `GST Account` and `GST Credential` to the built-in exclusions, so the company-wise tax account mappings and portal credentials are not wiped with the transactions.

**Evidence** [hooks.py L455–455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L455-L455) `<module>`; [transaction_deletion_record.py L1215–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1215-L1241) `get_doctypes_to_be_ignored`

---

<a id="i-rest-254"></a>

### I-REST-254 · Let logs of electronic documents not block deletion

`integration` · trigger `called-by:linked document checks` · applies to e-Waybill Log, e-Invoice Log · India-specific · confidence high

The app registers `e-Waybill Log` and `e-Invoice Log` as link holders to ignore. A document that such a log points to can be deleted without the log counting as a linked record. For generic (dynamic) references the framework skips these logs in both the delete and the cancel check. For fixed link fields the registration applies to the delete check only.

**Evidence** [hooks.py L458–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L458-L458) `<module>`; [delete_doc.py L336–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L336-L349) `get_linked_docs`; [delete_doc.py L429–439](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L439) `get_dynamic_linked_docs`

---

<a id="i-rest-255"></a>

### I-REST-255 · Sum tax columns when printing grouped items

`calculation` · trigger `before_print` · applies to Sales Invoice, Sales Order, Purchase Invoice, Purchase Order, Delivery Note, Purchase Receipt, Quotation, Supplier Quotation · India-specific · confidence high

When a printed transaction has `group_same_items` set, the ERP merges rows with the same item code by summing every field in the grouping list. The app adds `taxable_value`, `cgst_amount`, `sgst_amount`, `igst_amount`, `cess_amount` and `cess_non_advol_amount` to that list, so the merged printed row carries the totals of all merged rows for these values as well as quantity and amount.

**Conditions**

- `group_same_items` is set on a transaction type for which the ERP performs grouping before print.

**Steps**

1. Keep the first row per item code with the summed values, recompute its rate from amount and quantity (zero for zero quantity), renumber it and remove the later rows from the printed document.

**Formula**

Grouped value = sum of that field over all rows with the same item code.

**Evidence** [hooks.py L526–533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L526-L533) `<module>`; [accounts_controller.py L888–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L888-L903) `AccountsController.before_print`; [accounts_controller.py L3060–3092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3060-L3092) `AccountsController.group_similar_items`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-256"></a>

### I-REST-256 · Add India documentation links to the help menu

`integration` · trigger `client` · applies to GST Settings, Company, Sales Invoice, Journal Entry, GSTR-1 · India-specific · confidence high

The desk bundle registers documentation links per screen: for the India Compliance account page, GST Settings, Company, Sales Invoice (e-Waybill and e-Invoice), Stock Entry and Subcontracting Receipt (job work flow), Journal Entry (credit reversal), the GSTR-1 and GSTR 3B screens, the job work stock movement, balance, sales and purchase register reports, purchase reconciliation, the audit trail report and lower deduction certificates.

**Edge cases**

- Links for Sales Invoice and Stock Entry are appended to the lists already present, and the other screens have their list replaced. The Stock Entry append assumes the ERP has already created that list.

**Evidence** [help_links.js L1–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/help_links.js#L1-L75) `<module>`; [help_links.js L77–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/help_links.js#L77-L149) `<module>`

---

<a id="i-rest-257"></a>

### I-REST-257 · Drop the warning colour from empty pending cards

`report` · trigger `client` · applies to Number Card · India-specific · confidence high

Before drawing the number cards `Pending e-Waybill`, `Pending e-Invoices` and `Invoice Cancelled But Not e-Invoice`, the app removes the configured colour when the card has no truthy display value, such as a plain numeric zero count. Other cards, and these cards with a value, keep their colour.

**Conditions**

- The card name is one of the three listed and its formatted value is falsy at render time.

**Evidence** [custom_number_card.js L1–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/custom_number_card.js#L1-L17) `<module>`; [number_card_widget.js L219–231](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/widgets/number_card_widget.js#L219-L231) `<module>`

---

<a id="i-rest-258"></a>

### I-REST-258 · Require the ERP application

`integration` · trigger `before_install` · applies to Installed Application · India-specific · confidence high

The app declares `frappe/erpnext` as a required application. The framework installer reads that list and installs each listed application before it installs this one.

**Evidence** [hooks.py L9–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L9-L9) `<module>`; [installer.py L310–313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/installer.py#L310-L313) `install_app`

---

<a id="i-rest-259"></a>

### I-REST-259 · Custom default rate removes the negative sign on sales reverse charge rows

`calculation` · trigger `called-by:modify_tax_defaults` · applies to Sales Taxes and Charges Template · India-specific · confidence high

When the company default GST rate differs from 18, the shipped tax rows are rescaled by testing the absolute value of each shipped rate against 18 and then assigning a new unsigned value: the chosen rate, or half of it rounded to three decimals. A shipped negative rate therefore becomes positive. In the shipped data the sales reverse charge templates hold negative reverse charge rows (`Output Tax SGST RCM`, `Output Tax CGST RCM`, `Output Tax IGST RCM`), and the new template takes its row rate from this value, so with a custom rate these rows add tax instead of cancelling the forward tax rows. With a rate of exactly 18 the shipped data is used unchanged and the signs stay. The setup wizard reaches this with the rate entered there (`default_gst_rate`) through `make_default_tax_templates`.

**Conditions**

- The default rate, parsed to three decimals, is not equal to 18.
- The template title does not already exist for the company.

**Edge cases**

- A sales invoice using such a template would charge the reverse charge rows as additional tax; this is read from the code and data and was not run.

**Porting notes**

- Keep the sign of the shipped rate when rescaling, unless the current behaviour must be reproduced.

**Open questions**

- Whether a later step corrects the sign of already created templates was not found in the creation path.

**Formula**

New rate = chosen rate if |shipped rate| = 18, otherwise chosen rate / 2 rounded to 3 decimals; the sign of the shipped rate is discarded.

**Evidence** [company.py L218–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L218-L233) `<module>`; [tax_defaults.json L812–826](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L812-L826) `<module>`; [tax_defaults.json L841–848](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L841-L848) `<module>`; [taxes_setup.py L134–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L134-L159) `make_taxes_and_charges_template`; [setup_wizard.py L127–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L127-L132) `setup_tax_template`

---

<a id="i-rest-260"></a>

### I-REST-260 · Wizard marks this app set up when the base setup is already done

`automation` · trigger `client` · applies to Installed Application · confidence high

Before the setup wizard loads, if the list of apps that have completed the wizard (`setup_wizard_completed_apps`) is non-empty and includes `erpnext`, the browser skips the India Compliance slide changes and calls `enable_setup_wizard_complete`, then clears the toolbar cache when the call returns. The server-side effect and its role check are stated in [I-REST-068](/kb/rules/i-rest-1/#i-rest-068). Otherwise the method is not called by this script.

**Conditions**

- `setup_wizard_completed_apps` includes `erpnext` at wizard load.

**Edge cases**

- No company country is checked on this path.

**Evidence** [setup_wizard.js L3–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/setup_wizard.js#L3-L11) `<module>`; [setup_wizard.js L29–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/setup_wizard.js#L29-L36) `complete_setup_wizard`; [setup_wizard.py L19–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L19-L29) `enable_setup_wizard_complete`

---

<a id="i-rest-261"></a>

### I-REST-261 · C-Form invoice details are not re-read on the server

`validation` · trigger `validate` · applies to C-Form · India-specific · confidence high

The server check of a C-Form reads only the applicability and current tag of each named invoice. It does not fetch or compare the invoice date, territory, net total or grand total held on the row; those are filled only when a caller asks `get_invoice_details` for one invoice. Rows created by import or through the programming interface keep whatever values they were given, and these are what get summed into the invoiced total.

**Conditions**

- A C-Form is saved with invoice rows.

**Edge cases**

- A row without an invoice number can still carry a grand total that is counted by [I-REST-045](/kb/rules/i-rest-1/#i-rest-045).
- A later change or a different customer or company on the invoice is not detected by this check.

**Porting notes**

- Derive the row values on the server from the invoice if the total is meant to be reliable.

**Evidence** [c_form.py L16–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L16-L23) `CForm.validate`; [c_form.py L83–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L83-L85) `CForm.set_total_invoiced_amount`; [c_form.py L88–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L88-L102) `CForm.get_invoice_details`

---
