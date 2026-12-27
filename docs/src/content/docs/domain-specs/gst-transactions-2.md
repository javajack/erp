---
title: "GST on transactions (part 2)"
description: "Government API clients, e-invoicing, e-way bills and failure handling."
sidebar:
  order: 81
---

## Scope of this part

This is part 2 of [GST on transactions](/domain-specs/gst-transactions/). It holds the requirements for the government API clients, e-invoicing and e-way bills. Terms, records and lifecycles are in part 1. All requirements here are [India].

Outcome words used below: a **refusal** stops the action; a **warning** lets it continue; **strict** generation raises errors to the caller, **non-strict** generation turns most of them into notices and a status.

## 4. Requirements (continued)

### Portal access, sessions and failures

#### GST-R-055 Access gate for government APIs [India]
The system must build no government API client unless API access is enabled and an API secret exists (the value in GST settings, else the site configuration value). Every call carries that secret in the x-api-key header. ([I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001))

- E-invoice and e-way bill clients also require their feature to be enabled and a running background scheduler (skipped in tests and developer mode). ([I-EINV-EWB-018](/kb/rules/i-einv-ewb-1/#i-einv-ewb-018), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033))
- Refusals: API access off or no secret; feature off; scheduler inactive. ([I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001), [I-EINV-EWB-018](/kb/rules/i-einv-ewb-1/#i-einv-ewb-018), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033))

#### GST-R-056 Credentials per registration and service [India]
The system must hold portal credentials as rows of company, GSTIN, service, user name and password. The service is either the combined e-way bill and e-invoice login or the taxpayer (returns) login. ([I-EINV-EWB-002](/kb/rules/i-einv-ewb-1/#i-einv-ewb-002), [I-EINV-EWB-343](/kb/rules/i-einv-ewb-3/#i-einv-ewb-343), [I-EINV-EWB-344](/kb/rules/i-einv-ewb-3/#i-einv-ewb-344))

- A client takes the first row whose GSTIN and service both match, else refuses naming both. An application key is read from the row, or a random 32-character key is generated and stored. Returns rows get such a key when saved without one of that length; combined rows require a password. ([I-EINV-EWB-002](/kb/rules/i-einv-ewb-1/#i-einv-ewb-002), [I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003), [I-EINV-EWB-103](/kb/rules/i-einv-ewb-1/#i-einv-ewb-103))
- Settings save must warn (not refuse) when API access and a feature are on and no combined credential exists (not in sandbox or the setup wizard). ([I-EINV-EWB-104](/kb/rules/i-einv-ewb-1/#i-einv-ewb-104))
- A changed, non-empty API secret discards the stored API provider session. ([I-EINV-EWB-092](/kb/rules/i-einv-ewb-1/#i-einv-ewb-092))
- Architecture-neutral requirement: creating an application key must be atomic per credential, so that concurrent first calls cannot store competing keys. Design decision: the source does not guard this. ([I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003))

#### GST-R-057 Connection mode, routes and operations [India]
The system must support two ways to reach the e-invoice and e-way bill portals: an enriched mode, where the gateway provider does the portal encryption, and a standard mode, where the system logs in and encrypts itself. Enriched mode is used when sandbox mode is on or the fallback setting is on (default on); otherwise standard mode. ([I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368))

- Addresses are built from a base host, a test prefix in sandbox mode, a service path and the operation; an absolute https address is used as given. Only GET, POST and PUT are allowed. ([I-EINV-EWB-004](/kb/rules/i-einv-ewb-1/#i-einv-ewb-004), [I-EINV-EWB-005](/kb/rules/i-einv-ewb-1/#i-einv-ewb-005))

| Service | Operations |
|---|---|
| E-invoice | generate; fetch by IRN; cancel; create e-way bill from IRN; fetch e-way bill by IRN; fetch and synchronize a registration ([I-EINV-EWB-030](/kb/rules/i-einv-ewb-1/#i-einv-ewb-030)) |
| E-way bill | generate, cancel, change vehicle, change transporter, extend validity, each as an action code on one endpoint; fetch by number; list by date; transporter lookup ([I-EINV-EWB-037](/kb/rules/i-einv-ewb-1/#i-einv-ewb-037), [I-EINV-EWB-038](/kb/rules/i-einv-ewb-1/#i-einv-ewb-038)) |

- A list-by-date reply with error 418 means an empty list. ([I-EINV-EWB-037](/kb/rules/i-einv-ewb-1/#i-einv-ewb-037))

#### GST-R-058 Call limits, HTTP errors and replies [India]
Each call must have a connection limit of 10 seconds. E-invoice and e-way bill calls must also have a read limit of 30 seconds; other services have none. ([I-EINV-EWB-006](/kb/rules/i-einv-ewb-1/#i-einv-ewb-006), [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033))

| Condition | Outcome |
|---|---|
| Time-out, including connect time-out | Gateway time-out (a kind of portal server error) ([I-EINV-EWB-006](/kb/rules/i-einv-ewb-1/#i-einv-ewb-006)) |
| Other connection failure | Portal server error ([I-EINV-EWB-006](/kb/rules/i-einv-ewb-1/#i-einv-ewb-006)) |
| HTTP 502 or 503 | Portal server error ([I-EINV-EWB-015](/kb/rules/i-einv-ewb-1/#i-einv-ewb-015)) |
| HTTP 504 | Gateway time-out ([I-EINV-EWB-015](/kb/rules/i-einv-ewb-1/#i-einv-ewb-015)) |
| HTTP 401, or 403 with access_denied | Refusal pointing to provider support, with a mail link ([I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014)) |
| HTTP 429 | Refusal: API credits used up ([I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014)) |
| Other HTTP 403 | Refusal: invalid API key ([I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014)) |
| Error text containing GSPGSTDOWN, GSPERR300, Connection reset or No route to host | Portal server error ([I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466)) |
| Error text containing GEN5005 | Usage limit exceeded ([I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466)) |
| Empty or unreadable body where JSON is expected | Refusal showing the content ([I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008)) |
| Any other HTTP error status | Refused with the HTTP error ([I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008)) |

- Every call gets a request identifier prefixed IC, 12 characters by default. ([I-EINV-EWB-016](/kb/rules/i-einv-ewb-1/#i-einv-ewb-016))
- A reply whose error type is invalid_public_key makes the client repeat the whole request. ([I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008))

#### GST-R-059 Portal health flags [India]
For e-invoice and e-way bill calls outside sandbox mode, the system must keep two flags per portal, shared by every process and tenant of the installation: ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009))

| Flag | Set when | Lifetime | Effect |
|---|---|---|---|
| Down | A call fails with a portal server error other than usage-limit exhaustion | 60 seconds | Further calls are refused before anything is sent ([I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009), [I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013)) |
| Slow | A reply is received more than 5 seconds after the request | 600 seconds | Interactive generation is deferred to a background job ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262)) |

- A call that times out does not set the slow flag. ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007))
- Interactive generation is also deferred when another interactive call has been in flight for at least 5 and under 60 seconds. ([I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262))
- Architecture-neutral requirement: the source's slow flag is shared and, unlike the down flag, not described as per portal. Design decision: key it by portal, so that a slow e-way bill portal does not defer e-invoices. ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007))

#### GST-R-060 Standard-mode login and message protection [India]
In standard mode the system must log in only when no unexpired token and session key are stored, keep the session for 6 hours from login, and store token, session key and expiry on the combined credential so that all processes share it. ([I-EINV-EWB-020](/kb/rules/i-einv-ewb-1/#i-einv-ewb-020), [I-EINV-EWB-022](/kb/rules/i-einv-ewb-1/#i-einv-ewb-022), [I-EINV-EWB-026](/kb/rules/i-einv-ewb-1/#i-einv-ewb-026), [I-EINV-EWB-035](/kb/rules/i-einv-ewb-1/#i-einv-ewb-035))

- E-invoice login sends user name, password, application key and ForceRefreshAccessToken set to false. E-way bill login sends the access-token action with user name, password and application key. ([I-EINV-EWB-026](/kb/rules/i-einv-ewb-1/#i-einv-ewb-026), [I-EINV-EWB-035](/kb/rules/i-einv-ewb-1/#i-einv-ewb-035))
- Login bodies are encrypted with the portal's public key (RSA, PKCS1 v1.5 padding); other bodies with the session key (AES, ECB mode, 16-byte block padding, Base64). The public key is taken from settings or downloaded. ECB is what the portal interface expects. ([I-EINV-EWB-021](/kb/rules/i-einv-ewb-1/#i-einv-ewb-021))
- The session key in the login reply is itself decrypted with the Base64-decoded application key; the e-way bill login sends the stored key unencoded, so the same decoding gives a shorter (24-byte) key there. Replies are decrypted with the response key or session key. A supplied digest (HMAC SHA-256) must match, else processing stops. ([I-EINV-EWB-023](/kb/rules/i-einv-ewb-1/#i-einv-ewb-023))
- An invalid-token reply (e-invoice 1005, e-way bill 238) makes the client log in again and repeat the request exactly once. ([I-EINV-EWB-027](/kb/rules/i-einv-ewb-1/#i-einv-ewb-027), [I-EINV-EWB-036](/kb/rules/i-einv-ewb-1/#i-einv-ewb-036))

#### GST-R-061 Portal errors that are handled rather than raised [India]
The system must read success from each service's own marker and must treat a fixed list of codes as outcomes to act on. Anything else is a refusal carrying the portal's text. ([I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011), [I-EINV-EWB-029](/kb/rules/i-einv-ewb-1/#i-einv-ewb-029), [I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041))

| Service | Failure marker | Codes handled by the caller |
|---|---|---|
| E-invoice, standard | Status is 0 ([I-EINV-EWB-029](/kb/rules/i-einv-ewb-1/#i-einv-ewb-029)) | 1005, 2150, 2283, 9999, 4002, 2148, 3001, 3028, 3029 (first error only) ([I-EINV-EWB-028](/kb/rules/i-einv-ewb-1/#i-einv-ewb-028)) |
| E-invoice, enriched | success is false ([I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011)) | the same codes, recognized from the start of the message ([I-EINV-EWB-028](/kb/rules/i-einv-ewb-1/#i-einv-ewb-028)) |
| E-way bill | standard: status is 0; enriched: success is false ([I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011), [I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041)) | 238 token, 312 ownership or already cancelled, 604 duplicate document, 328 transporter missing, 418 no records ([I-EINV-EWB-040](/kb/rules/i-einv-ewb-1/#i-einv-ewb-040)) |

| Code | Required handling |
|---|---|
| 1005, 238 | Log in again and repeat once (GST-R-060) ([I-EINV-EWB-027](/kb/rules/i-einv-ewb-1/#i-einv-ewb-027), [I-EINV-EWB-036](/kb/rules/i-einv-ewb-1/#i-einv-ewb-036)) |
| 3001, 3028, 3029 | Refresh the party registration and repeat once if active (GST-R-076) ([I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263)) |
| 2283 | Recover invoice details through the taxpayer service when enabled (GST-R-075) ([I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186)) |
| 9999 on IRN cancel | Already cancelled: record the cancellation with the current time ([I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192)) |
| 312 on e-way bill cancel | Treat as cancelled successfully ([I-EINV-EWB-272](/kb/rules/i-einv-ewb-3/#i-einv-ewb-272), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273)) |
| 4002, 2148 | On 4002 fetch the bill by IRN; on 2148, returned at first or by that fetch, build a direct e-way bill (GST-R-087) ([I-EINV-EWB-264](/kb/rules/i-einv-ewb-3/#i-einv-ewb-264)) |
| 604 | Find the existing bill and link it (GST-R-089) ([I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265)) |

- E-way bill rejections carry comma-separated numeric codes. The system must show each code with a description, and show the code itself when no description is known. The catalogue covers login, supply, party, tax, transport, cancellation, extension and time-limit errors, for example 282 and 283 (classification code digits by turnover), 721 (distance required), 820 (document older than 180 days) and 821 (extension beyond 360 days). These are portal checks, not local ones. ([I-EINV-EWB-406](/kb/rules/i-einv-ewb-4/#i-einv-ewb-406), [I-EINV-EWB-408](/kb/rules/i-einv-ewb-4/#i-einv-ewb-408), [I-EINV-EWB-417](/kb/rules/i-einv-ewb-4/#i-einv-ewb-417), [I-EINV-EWB-418](/kb/rules/i-einv-ewb-4/#i-einv-ewb-418))
- Design decision: handle an error reply that carries no codes without failing; the source can crash there. ([I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041))

#### GST-R-062 Taxpayer service session and one-time password [India]
The taxpayer service (returns data and taxpayer e-invoice downloads) must be refused in sandbox mode and must log in with a one-time password (OTP) sent to the taxpayer. ([I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-469](/kb/rules/i-einv-ewb-4/#i-einv-ewb-469), [I-EINV-EWB-049](/kb/rules/i-einv-ewb-1/#i-einv-ewb-049))

| Step | Rule |
|---|---|
| Request OTP | Send application key and user name. Reply status 1 means an OTP was sent; the caller is asked for it. ([I-EINV-EWB-049](/kb/rules/i-einv-ewb-1/#i-einv-ewb-049)) |
| Interactive start | Obtain the public IP address (refuse if none), discard the old token, store the IP, request the OTP. A background job without an OTP fails and discards the token after it ends. ([I-EINV-EWB-050](/kb/rules/i-einv-ewb-1/#i-einv-ewb-050), [I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055)) |
| Submit OTP | Send OTP encrypted with the application key. An invalid session code raises an invalid-OTP outcome; a success marks the registration authenticated for 15 minutes. ([I-EINV-EWB-051](/kb/rules/i-einv-ewb-1/#i-einv-ewb-051), [I-EINV-EWB-054](/kb/rules/i-einv-ewb-1/#i-einv-ewb-054)) |
| Session life | The smaller of the returned minutes and 360 from now. ([I-EINV-EWB-053](/kb/rules/i-einv-ewb-1/#i-einv-ewb-053)) |
| Renewal | Only while unexpired. A scheduled job renews sessions expiring within 60 minutes, between 08:00 and 20:00 unless the keep-logged-in setting allows all hours; never in sandbox mode. ([I-EINV-EWB-052](/kb/rules/i-einv-ewb-1/#i-einv-ewb-052), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399)) |
| Authorization failure | Discard the token only if it is still the same token, then start a new OTP login; the data call is not repeated automatically. ([I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055), [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057)) |
| Probe | Before interactive work, when not marked authenticated, read the preferences to prove the session works. ([I-EINV-EWB-063](/kb/rules/i-einv-ewb-1/#i-einv-ewb-063)) |

- Errors that are classified but not raised (such as an expired or wrong OTP, RET13506) still set the 15-minute authenticated marker. ([I-EINV-EWB-051](/kb/rules/i-einv-ewb-1/#i-einv-ewb-051))
- The application key is sent encrypted with the portal certificate (RSA), or with the session key on renewal. A missing or expired certificate is downloaded again; a download equal to the stored one is refused. ([I-EINV-EWB-054](/kb/rules/i-einv-ewb-1/#i-einv-ewb-054), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462))
- Request data is Base64 encoded, encrypted with the session key and accompanied by an HMAC SHA-256 (a signature keyed by the filing reference for EVC filing). ([I-EINV-EWB-059](/kb/rules/i-einv-ewb-1/#i-einv-ewb-059))
- Outcomes: AUTH4033 invalid OTP; RETOTPREQUEST, EVCREQUEST OTP required; AUTH158, AUTH4038, OTP0011, RT-R1R3BAV-1007 authorization failed; TEC4002 invalid public key (authorization failed during renewal). Unknown codes are refusals. ([I-EINV-EWB-060](/kb/rules/i-einv-ewb-1/#i-einv-ewb-060), [I-EINV-EWB-061](/kb/rules/i-einv-ewb-1/#i-einv-ewb-061), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463))
- After an invalid public key, download the certificate and repeat only if it changed. Design decision: repeat once, from the unencrypted body; the source re-encrypts an already encrypted body and does not limit repeats. ([I-EINV-EWB-060](/kb/rules/i-einv-ewb-1/#i-einv-ewb-060), [I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464), [I-EINV-EWB-008](/kb/rules/i-einv-ewb-1/#i-einv-ewb-008))

#### GST-R-063 Public registration lookup and party autofill [India]
The system must look up a GSTIN on the public service to fill party name, category, status and addresses. Only users with desk access may ask. ([I-EINV-EWB-155](/kb/rules/i-einv-ewb-2/#i-einv-ewb-155), [I-EINV-EWB-156](/kb/rules/i-einv-ewb-2/#i-einv-ewb-156))

1. Validate the trimmed, upper-cased GSTIN (15 characters and check character). No input returns nothing. ([I-EINV-EWB-156](/kb/rules/i-einv-ewb-2/#i-einv-ewb-156))
2. Reuse a stored successful reply younger than the archive period (default 7 days; 0 turns reuse off). ([I-EINV-EWB-160](/kb/rules/i-einv-ewb-2/#i-einv-ewb-160))
3. Otherwise, unless a server failure was cached in the last 60 seconds, call the public service and queue an update of the stored registration status. ([I-EINV-EWB-156](/kb/rules/i-einv-ewb-2/#i-einv-ewb-156), [I-EINV-EWB-157](/kb/rules/i-einv-ewb-2/#i-einv-ewb-157))

- A portal reply "no such registration" (FO8000) marks it Invalid; "no documents" (RET13510) is not an error. ([I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042), [I-EINV-EWB-043](/kb/rules/i-einv-ewb-1/#i-einv-ewb-043))
- The public service is refused in sandbox mode. ([I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042))
- Name: trade name for a proprietorship or Hindu undivided family, else legal name, title-cased. Category: portal taxpayer type mapped to the GST categories of part 1; unknown gives blank. ([I-EINV-EWB-158](/kb/rules/i-einv-ewb-2/#i-einv-ewb-158), [I-EINV-EWB-159](/kb/rules/i-einv-ewb-2/#i-einv-ewb-159))
- Addresses: clean punctuation, drop repeated parts, build two lines, city, state and postal code; a primary address must exist or no address is returned; optional parts are added only if they fit the field. ([I-EINV-EWB-158](/kb/rules/i-einv-ewb-2/#i-einv-ewb-158), [I-EINV-EWB-161](/kb/rules/i-einv-ewb-2/#i-einv-ewb-161), [I-EINV-EWB-162](/kb/rules/i-einv-ewb-2/#i-einv-ewb-162))
- A bulk repair, with API access on, fills blank categories on party and company addresses, once per GSTIN, for users who may write GST settings. ([I-EINV-EWB-112](/kb/rules/i-einv-ewb-1/#i-einv-ewb-112), [I-EINV-EWB-474](/kb/rules/i-einv-ewb-4/#i-einv-ewb-474))

#### GST-R-064 Audit of every portal call [India]
Every call that passes the method and portal-outage checks, successful or not, must leave an audit record with address, request identifier, headers, unencrypted body, reply or error, status (Failed when there is an error, else Completed) and the source document. It is written in the background. ([I-EINV-EWB-005](/kb/rules/i-einv-ewb-1/#i-einv-ewb-005), [I-EINV-EWB-010](/kb/rules/i-einv-ewb-1/#i-einv-ewb-010), [I-EINV-EWB-420](/kb/rules/i-einv-ewb-4/#i-einv-ewb-420))

- Secrets must be masked before storage: API key, tokens, passwords, session and response keys and application keys. ([I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017))
- Design decision: mask at every depth and include the OTP and every token spelling; the source masks only top-level, exact spellings and stores the OTP and the e-way bill token in clear. ([I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017))

#### GST-R-065 Sandbox behaviour [India]
Sandbox mode must send test identities instead of real ones, so that no real registration or number reaches a test portal. ([I-EINV-EWB-025](/kb/rules/i-einv-ewb-1/#i-einv-ewb-025), [I-EINV-EWB-034](/kb/rules/i-einv-ewb-1/#i-einv-ewb-034), [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246))

| Area | Sandbox difference |
|---|---|
| E-invoice login | Test registration 02AMBPG7773M002 and fixed test account ([I-EINV-EWB-025](/kb/rules/i-einv-ewb-1/#i-einv-ewb-025)) |
| E-way bill login | Test registration 05AAACG2115R1ZN ([I-EINV-EWB-034](/kb/rules/i-einv-ewb-1/#i-einv-ewb-034)) |
| Document number | A random six-character value (leading zeros removed) replaces the name ([I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246), [I-EINV-EWB-328](/kb/rules/i-einv-ewb-3/#i-einv-ewb-328)) |
| E-invoice parties | Seller and dispatch become the test registration (state 02, PIN 171001); buyer a second test registration (36, 500055); a shipping address that is not URP uses the seller identity with PIN 173212; exports to other countries replace only seller and dispatch ([I-EINV-EWB-249](/kb/rules/i-einv-ewb-2/#i-einv-ewb-249)) |
| Self-invoice | Buyer becomes 02AMBPG7773M002; for domestic reverse charge the seller state follows the tax type ([I-EINV-EWB-250](/kb/rules/i-einv-ewb-3/#i-einv-ewb-250)) |
| E-way bill parties | 05AAACG2115R1ZN and 05AAACG2140A1ZL; SEZ counterparty 27AAJCS5738D1Z6; shipping 02AMBPG7773M002 for transaction types 2 and 4; URP kept ([I-EINV-EWB-328](/kb/rules/i-einv-ewb-3/#i-einv-ewb-328), [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329)) |
| Reporting time limit | Purchase invoices exempt ([I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178)) |
| Purchase applicability | Any posting date once a company start date resolves ([I-EINV-EWB-200](/kb/rules/i-einv-ewb-2/#i-einv-ewb-200)) |
| Health flags and scheduled retry | Not used ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009), [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210)) |
| Public lookup, taxpayer service, transporter lookup | Not available ([I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042), [I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463)) |
| Ship-to registration rule | Active regardless of the rollout date ([I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-EINV-EWB-325](/kb/rules/i-einv-ewb-3/#i-einv-ewb-325)) |

### E-invoice

#### GST-R-066 When an invoice needs an e-invoice [India]
The system must test a sales or purchase invoice in this order and stop at the first failure (silently when non-strict): ([I-EINV-EWB-176](/kb/rules/i-einv-ewb-2/#i-einv-ewb-176), [I-EINV-EWB-197](/kb/rules/i-einv-ewb-2/#i-einv-ewb-197), [I-EINV-EWB-198](/kb/rules/i-einv-ewb-2/#i-einv-ewb-198), [I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-200](/kb/rules/i-einv-ewb-2/#i-einv-ewb-200))

1. No IRN is stored.
2. The transaction is within GST scope.
3. Purchase invoice: reverse charge and no supplier GSTIN (a self-invoice). Sales invoice: place of supply 96-Other Countries or a billing GSTIN (consumer invoices are excluded).
4. E-invoicing is enabled.
5. If the treatment of nil and exempt value is "Do Not Generate" (default), at least one line is taxable or zero rated. ([I-EINV-EWB-369](/kb/rules/i-einv-ewb-3/#i-einv-ewb-369))
6. The posting date is on or after the start date. In selected-company mode the company needs a row; a purchase invoice uses the later of that date and the purchase start date. In sandbox mode a purchase invoice still needs a start date that resolves, but then any posting date passes.

- Refusals in strict mode: already registered (names the document); out of scope; ineligible purchase; consumer invoice; feature off; all items non-taxable; company not applicable; dated before the start date. ([I-EINV-EWB-197](/kb/rules/i-einv-ewb-2/#i-einv-ewb-197), [I-EINV-EWB-198](/kb/rules/i-einv-ewb-2/#i-einv-ewb-198), [I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-200](/kb/rules/i-einv-ewb-2/#i-einv-ewb-200))
- Start date default for purchases when e-invoicing is on and the date is blank: the later of 2026-12-15 and the sales start date. ([I-EINV-EWB-094](/kb/rules/i-einv-ewb-1/#i-einv-ewb-094), [I-EINV-EWB-114](/kb/rules/i-einv-ewb-1/#i-einv-ewb-114))
- Note: the server's self-invoice test has no start date condition of its own; the start dates are tested in step 6. ([I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196))
- The e-invoice actions accept only Sales Invoice and Purchase Invoice; other types are refused. ([I-EINV-EWB-176](/kb/rules/i-einv-ewb-2/#i-einv-ewb-176))

#### GST-R-067 E-invoice status and reassessment [India]
The system must set the status during invoice validation and recompute it when the inputs change. ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201), [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202))

- Cancelled invoice: with an IRN it becomes Pending Cancellation; without one it keeps its status. ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201))
- Not enabled or not eligible: Not Applicable. Eligible, posted and without IRN: Pending. A draft gets no status. ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201), [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202))
- Eligible invoices must pass on save: a valid GST number for a self-invoice; the party address (supplier's for self-invoice, customer's for sales); classification codes of length 4, 6 or 8 whatever the validation switch says (refused on posted invoices, notices only on drafts); for an overseas supply to other countries or an overseas self-invoice, a two-letter country code for a non-Indian address. ([I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202), [I-EINV-EWB-438](/kb/rules/i-einv-ewb-4/#i-einv-ewb-438))
- A submitted invoice whose party address or place of supply changes is reassessed, unless it has an IRN or a cancelled status; a Failed or Auto-Retry status is kept when the result would be Pending. ([I-EINV-EWB-203](/kb/rules/i-einv-ewb-2/#i-einv-ewb-203), [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426))
- Changing the enable switch, a start date or the company list reclassifies submitted invoices after commit: eligible ones with a blank or Not Applicable status, on or after the start date and without IRN, become Pending (other statuses are kept); Pending ones before it, or with no date, or when disabled, become Not Applicable (in sandbox mode purchase invoices are promoted and demoted without regard to the date). ([I-EINV-EWB-090](/kb/rules/i-einv-ewb-1/#i-einv-ewb-090), [I-EINV-EWB-113](/kb/rules/i-einv-ewb-1/#i-einv-ewb-113), [I-EINV-EWB-115](/kb/rules/i-einv-ewb-1/#i-einv-ewb-115), [I-EINV-EWB-116](/kb/rules/i-einv-ewb-1/#i-einv-ewb-116))
- Design decision: a document that holds an IRN must keep its Generated status on revalidation; the source turns it into Not Applicable. ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201))

#### GST-R-068 Starting e-invoice generation [India]
The system must offer generation by user action, automatically on posting and in bulk; each path requires submit permission on the invoice. ([I-EINV-EWB-177](/kb/rules/i-einv-ewb-2/#i-einv-ewb-177), [I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175))

- Automatic (default on): on posting an invoice with status Pending, after the posting commits, never inside the posting transaction. If that does not apply, a sales invoice with status Pending e-way bill, not a return or debit note, starts e-way bill generation when automatic e-way bill is on. ([I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208), [I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355))
- An existing IRN is refused. ([I-EINV-EWB-177](/kb/rules/i-einv-ewb-2/#i-einv-ewb-177))
- Reporting time limit: when the limit (default 30 days) is non-zero, today must not be later than posting date plus that many days. The refusal marks the invoice Failed and applies to every path; only sandbox purchase invoices are exempt. ([I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368))
- Design decision: generate only for posted invoices. The source endpoint refuses only cancelled documents (confidence of that rule is medium). ([I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479))
- Bulk (needs API access and e-invoicing on): sales invoices are processed one at a time, each committed, so one failure does not stop the rest; fewer than five go to the short queue, else the long queue, with a time allowance of 240 seconds per name. The list action sends only posted invoices. ([I-EINV-EWB-174](/kb/rules/i-einv-ewb-2/#i-einv-ewb-174), [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-476](/kb/rules/i-einv-ewb-4/#i-einv-ewb-476))

#### GST-R-069 Checks before any e-invoice or e-way bill payload [India]
Before building a payload the system must run, in this order: ([I-TXN-245](/kb/rules/i-txn-3/#i-txn-245), [I-EINV-EWB-216](/kb/rules/i-einv-ewb-2/#i-einv-ewb-216), [I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217))

1. Refuse a cancelled document.
2. Check the number: at most 16 characters, first a letter or digit, then letters, digits, hyphen or slash. A non-return purchase invoice e-way bill checks the supplier's bill number when present, else the document name. ([I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217), [I-EINV-EWB-286](/kb/rules/i-einv-ewb-3/#i-einv-ewb-286))
3. Refuse a posting date (else transaction date) after today.
4. When transport receipt number and date both exist, refuse a document dated after the receipt.
5. Require classification codes of length 4, 6 or 8 on every line, regardless of the validation switch. Posted documents get one refusal listing bad rows; drafts get warnings. ([I-TXN-245](/kb/rules/i-txn-3/#i-txn-245), [I-EINV-EWB-218](/kb/rules/i-einv-ewb-2/#i-einv-ewb-218))

- An invoice payload also requires a party address, and at most 1,000 source lines. ([I-EINV-EWB-235](/kb/rules/i-einv-ewb-2/#i-einv-ewb-235))
- Architecture-neutral requirement: portal document numbers must be compared without regard to how the store orders or pads them; keep the number as text. ([I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217))

#### GST-R-070 Addresses and text sent to the portals [India]
The system must take each party's registration from the transaction's own GSTIN field for that address, else the address record, else the literal URP. ([I-TXN-253](/kb/rules/i-txn-3/#i-txn-253), [I-EINV-EWB-228](/kb/rules/i-einv-ewb-2/#i-einv-ewb-228))

- State 97 sends postal code 999999. A non-Indian address sends state 96 and postal code 999999. ([I-TXN-254](/kb/rules/i-txn-3/#i-txn-254), [I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229))
- Required, in order: title, first line, city, postal code, state number. Indian postal codes are six digits not starting with 0. ([I-TXN-254](/kb/rules/i-txn-3/#i-txn-254), [I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229))
- Invoice payloads also require the address GSTIN for the company, and for a non-Overseas party except on self-invoices. ([I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229))
- Non-Indian addresses require a two-letter country code. ([I-TXN-255](/kb/rules/i-txn-3/#i-txn-255), [I-EINV-EWB-230](/kb/rules/i-einv-ewb-2/#i-einv-ewb-230))

Text is filtered before it is sent: ([I-TXN-257](/kb/rules/i-txn-3/#i-txn-257), [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231))

| Profile | Keeps | Used for |
|---|---|---|
| 1 | ASCII letters and digits | vehicle number |
| 2 | 1 plus hyphen, slash, period, space | address title, receipt number |
| 3 | 2 plus at sign, hash, comma, ampersand, parentheses, asterisk | transporter name, address lines, city, item name, remarks |

- Company and party names are not filtered, only held to the length limits. ([I-TXN-239](/kb/rules/i-txn-2/#i-txn-239))
- Default minimum is 3 characters before and after filtering and maximum 100 with truncation. Title and city need 3, the first line 1; city is cut at 50; item names allow 300; receipt numbers 15. A value below the minimum is omitted unless the field is required, in which case it is refused naming the record and the removed characters. ([I-TXN-255](/kb/rules/i-txn-3/#i-txn-255), [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257), [I-TXN-239](/kb/rules/i-txn-2/#i-txn-239), [I-TXN-248](/kb/rules/i-txn-3/#i-txn-248), [I-TXN-243](/kb/rules/i-txn-3/#i-txn-243))
- Online payloads are cleaned recursively: null, empty text and empty objects or lists are removed; zero and false are kept. ([I-TXN-256](/kb/rules/i-txn-3/#i-txn-256), [I-EINV-EWB-232](/kb/rules/i-einv-ewb-2/#i-einv-ewb-232))

#### GST-R-071 Values and lines in the payload [India]
The system must build header totals and lines from the document's stored company-currency values, rounding the magnitude with the configured method (default legacy banker rounding) and restoring the sign. ([I-TXN-236](/kb/rules/i-txn-2/#i-txn-236), [I-TXN-238](/kb/rules/i-txn-2/#i-txn-238), [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219), [I-EINV-EWB-220](/kb/rules/i-einv-ewb-2/#i-einv-ewb-220))

Header:

1. Round each line's taxable value, then sum all lines, and separately taxable plus zero-rated lines. The taxable total is the absolute taxable plus zero-rated sum; the non-taxable total is the absolute difference between the all-lines sum and that subset. ([I-TXN-238](/kb/rules/i-txn-2/#i-txn-238), [I-EINV-EWB-221](/kb/rules/i-einv-ewb-2/#i-einv-ewb-221))
2. Sum each tax component as absolute line amounts, then round. The e-way bill omits reverse-charge tax, on the header and on the lines. ([I-TXN-238](/kb/rules/i-txn-2/#i-txn-238), [I-TXN-251](/kb/rules/i-txn-3/#i-txn-251), [I-EINV-EWB-221](/kb/rules/i-einv-ewb-2/#i-einv-ewb-221))
3. Grand total is the absolute base rounded total, or base grand total when rounded totals are disabled or unknown, minus refund tax rows. ([I-TXN-238](/kb/rules/i-txn-2/#i-txn-238), [I-TXN-240](/kb/rules/i-txn-2/#i-txn-240), [I-EINV-EWB-222](/kb/rules/i-einv-ewb-2/#i-einv-ewb-222))
4. Discount is sent only when it is a cash or non-trade discount. Rounding adjustment is negated on returns. A foreign-currency grand total is added when the currency is not INR. ([I-TXN-239](/kb/rules/i-txn-2/#i-txn-239), [I-EINV-EWB-222](/kb/rules/i-einv-ewb-2/#i-einv-ewb-222))
5. Reconcile: residual = grand total - (line total + rounding adjustment + included taxes - discount), with taxes left out for reverse charge. Between -0.1 and 0 (both exclusive) it is added to rounding; above 0 it becomes other charges; otherwise (0, or -0.1 and below) its absolute value is added to discount. ([I-TXN-241](/kb/rules/i-txn-2/#i-txn-241), [I-EINV-EWB-223](/kb/rules/i-einv-ewb-2/#i-einv-ewb-223))

Lines:

1. When "group same items" is set, require one unit and one code per item, then merge by item in first-seen order; the first row supplies rates and names. ([I-TXN-246](/kb/rules/i-txn-3/#i-txn-246), [I-TXN-247](/kb/rules/i-txn-3/#i-txn-247), [I-EINV-EWB-224](/kb/rules/i-einv-ewb-2/#i-einv-ewb-224))
2. Quantity is absolute, 3 decimals. The line value goes to taxable for taxable and zero-rated lines, else to non-taxable. ([I-TXN-248](/kb/rules/i-txn-3/#i-txn-248), [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225))
3. Unit: the configured mapping, else a portal code equal to the upper-cased unit, else a matching description, else OTH. ([I-TXN-249](/kb/rules/i-txn-3/#i-txn-249), [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225))
4. Each component amount is rounded with the previous line's remainder of the same component carried forward. ([I-TXN-250](/kb/rules/i-txn-3/#i-txn-250), [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226))
5. The sum of central, state and integrated rates (each to 3 decimals) must be exactly one of 0, 0.1, 0.25, 1, 1.5, 3, 5, 6, 7.5, 12, 18, 28 or 40. ([I-TXN-251](/kb/rules/i-txn-3/#i-txn-251), [I-TXN-252](/kb/rules/i-txn-3/#i-txn-252), [I-EINV-EWB-227](/kb/rules/i-einv-ewb-2/#i-einv-ewb-227))
6. Line total is the absolute rounded sum of value and component amounts. ([I-TXN-251](/kb/rules/i-txn-3/#i-txn-251), [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226))

#### GST-R-072 E-invoice payload content [India]
The system must send schema version 1.1 with the blocks below; empty blocks are dropped. ([I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246), [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247), [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248), [I-EINV-EWB-251](/kb/rules/i-einv-ewb-3/#i-einv-ewb-251))

| Block | Content and rule |
|---|---|
| Transaction | Supply type and reverse-charge flag (table below) ([I-EINV-EWB-238](/kb/rules/i-einv-ewb-2/#i-einv-ewb-238), [I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242)) |
| Document | INV; DBN for a debit note; CRN for a return, with original number and date when linked ([I-EINV-EWB-238](/kb/rules/i-einv-ewb-2/#i-einv-ewb-238)) |
| Seller, buyer | Company sells and party buys; on a self-invoice the party sells and the company buys. Returns are not swapped. The party needs no registration on a self-invoice or overseas invoice. ([I-EINV-EWB-244](/kb/rules/i-einv-ewb-2/#i-einv-ewb-244)) |
| Dispatch, ship-to | Not on self-invoices. Ship-to is the port for supplies to other countries, else the shipping address, only when it differs from the customer address. In sandbox mode or from the rollout date, omitted when its GSTIN equals the buyer's, unless URP. Dispatch when it differs from the company address. ([I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040)) |
| Values | Totals of GST-R-071; cess and per-quantity cess sent as one combined amount ([I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247)) |
| Lines | Row number, description, service flag for codes starting 99, code, barcode (3 to 30 characters), unit, quantity, unit price (taxable / quantity, or the taxable value when quantity is zero; 3 decimals), rates, amounts, non-taxable value as other charges, batch (3 to 20 characters) and expiry ([I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-237](/kb/rules/i-einv-ewb-2/#i-einv-ewb-237), [I-EINV-EWB-251](/kb/rules/i-einv-ewb-3/#i-einv-ewb-251)) |
| Payment | Credit days, payee, modes (18 characters), terms, paid and due amounts ([I-EINV-EWB-240](/kb/rules/i-einv-ewb-2/#i-einv-ewb-240), [I-EINV-EWB-241](/kb/rules/i-einv-ewb-2/#i-einv-ewb-241)) |
| Export | Supplies to other countries only: country, currency when recognized and not INR, and only when goods exist the shipping bill number and date and the port when recognized; not on self-invoices ([I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252)) |
| E-way bill | Only for a non-self-invoice whose grand total is at least the threshold, with combined generation on and no existing bill ([I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243)) |

| Buyer or seller category | Supply type ([I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242)) |
|---|---|
| Self-invoice, unregistered supplier | RCMDOM |
| Self-invoice, overseas supplier | RCMIMP (supplier country on each line) ([I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248)) |
| Regular, composition, UIN holder, deductor, collector, distributor | B2B |
| Unregistered | B2C |
| SEZ | SEZWP with export tax, SEZWOP without |
| Overseas | EXPWP or EXPWOP for supplies to other countries, else EXP |
| Deemed export | DEXP |

- With "Generate with Taxable Values", non-taxable value is reported as taxable in header and lines. ([I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-239](/kb/rules/i-einv-ewb-2/#i-einv-ewb-239), [I-EINV-EWB-480](/kb/rules/i-einv-ewb-4/#i-einv-ewb-480))
- On reverse charge the line total is the taxable value. ([I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236))

#### GST-R-073 Dispatch, outage and slow portal [India]
After the payload is valid the system must: ([I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182))

1. If the e-invoice portal is flagged down (ignored in sandbox mode), treat the attempt as a portal server error.
2. Else, for an interactive request, if the portal is flagged slow or another call of this installation has been waiting at least 5 and under 60 seconds, queue the generation after commit and tell the user.
3. Else call the portal at once.

A portal server error does not raise: the status becomes Auto-Retry and a retry is marked pending when automatic retry is on (field default off, switched on at installation; never in sandbox mode), else Failed. The user is told which applies. ([I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364), [I-CONST-SETUP-130](/kb/rules/i-const-setup-2/#i-const-setup-130))

#### GST-R-074 Recording an IRN [India]
On success the system must store IRN and status (Generated) on the invoice and keep a log with IRN, document, acknowledgement number and time, signed invoice and its decoded form, signed QR code and a sandbox marker. ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-388](/kb/rules/i-einv-ewb-4/#i-einv-ewb-388), [I-EINV-EWB-390](/kb/rules/i-einv-ewb-4/#i-einv-ewb-390))

- A result without an IRN is a failure. ([I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182))
- Portal times are Indian time and are converted to the system time zone. ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271))
- A combined reply carrying an e-way bill number also records the bill (GST-R-088). ([I-EINV-EWB-189](/kb/rules/i-einv-ewb-2/#i-einv-ewb-189))
- A distance alert (EWBPPD) in the reply replaces the distance with the portal's value. ([I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032))
- Architecture-neutral requirement: the invoice fields and the log must be written atomically, and the IRN must be unique across logs. ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-388](/kb/rules/i-einv-ewb-4/#i-einv-ewb-388))
- Design decision: verify the portal signature before trusting the signed invoice; the source decodes it without verification. ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188))

#### GST-R-075 Duplicate IRN recovery [India]
When generation returns DUPIRN (the document was already registered) the system must recover the existing IRN and link it only if it matches. ([I-EINV-EWB-031](/kb/rules/i-einv-ewb-1/#i-einv-ewb-031), [I-EINV-EWB-180](/kb/rules/i-einv-ewb-2/#i-einv-ewb-180))

1. Fetch the invoice by IRN. ([I-EINV-EWB-185](/kb/rules/i-einv-ewb-2/#i-einv-ewb-185))
2. If that fails with 2283 and fetching from the taxpayer portal is enabled (default on), repeat the lookup through the taxpayer service, which may need an OTP. ([I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186), [I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366))
3. Compare buyer GSTIN and total invoice value exactly with the signed invoice. Any difference refuses the link, lists the differences and names the earlier document. ([I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187))
4. If an error still remains, use the data returned with the duplicate reply. A result without IRN is refused; else record it as in GST-R-074. ([I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186))

- Design decision: the continuation in step 2 must run on every path, and data that could not be compared must be held for user confirmation. In the source only the form button continues, and fallback data is linked unchecked. ([I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186))

#### GST-R-076 Stale party registration [India]
On error 3001, 3028 or 3029 the system must refresh the registration concerned on the portal (the buyer's for 3001; the one named in the message otherwise) and repeat the same payload once only if the refreshed status is active. Otherwise it reports the original error. ([I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263))

- Refusal: no registration can be identified in a 3028 or 3029 message. The e-way bill from IRN path reacts only to 3028 and 3029. ([I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181), [I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263))

#### GST-R-077 Failed e-invoice attempts [India]
The system must leave a definite status after every failed attempt, after discarding any partial changes of that attempt. ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183), [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184))

| Cause | Status | Notice (non-strict) |
|---|---|---|
| Already generated | unchanged | warning ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183)) |
| Not applicable | Not Applicable | notice ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183)) |
| Validation or missing data | Failed | error asking to repair and generate manually ([I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184)) |
| Unexpected error | Failed, and the error is raised | ([I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184)) |
| Portal server error | Auto-Retry or Failed | GST-R-073 ([I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182)) |

- Architecture-neutral requirement: the status write must be committed even though the attempt is rolled back, and must add a version entry. ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183), [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184), [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444))

#### GST-R-078 Cancelling an IRN [India]
The system must cancel an IRN only with cancel permission and only within 24 hours of acknowledgement; exactly 24 hours is allowed and a missing acknowledgement time is refused. ([I-EINV-EWB-190](/kb/rules/i-einv-ewb-2/#i-einv-ewb-190), [I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209))

1. Check the window. ([I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209))
2. If an e-way bill is linked, cancel it on the portal first and commit that result; if this fails, stop. ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191))
3. Send IRN, reason code and remark (the reason text when blank). ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191))
4. Mark the log cancelled with reason, remark and time, set status Cancelled and clear the IRN on the invoice. ([I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192))

| Reason | IRN reason code ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191)) |
|---|---|
| Duplicate | 1 |
| Data Entry Mistake | 2 |
| Order Cancelled | 3 |
| Others | 4 |

- A failed IRN request keeps the IRN; the e-way bill stays cancelled. Design decision: the system must show this partial state. ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191))
- The dialog preselects the configured reason (default Data Entry Mistake) and requires a remark. ([I-EINV-EWB-190](/kb/rules/i-einv-ewb-2/#i-einv-ewb-190))

#### GST-R-079 Cancelling an invoice that has portal documents [India]
The system must govern invoice cancellation as follows: ([I-EINV-EWB-204](/kb/rules/i-einv-ewb-2/#i-einv-ewb-204), [I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205), [I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206))

1. When the block setting is on (default off), refuse cancelling an invoice whose IRN is older than 24 hours or has no acknowledgement time, and tell the user to issue a return. ([I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205), [I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367))
2. Ask the user, on the form, whether to cancel the IRN first, cancel the invoice only, or stop; warn when the window has passed. With automatic cancellation on, do not ask. ([I-EINV-EWB-478](/kb/rules/i-einv-ewb-4/#i-einv-ewb-478))
3. With API access and automatic cancellation on (default off), and the IRN or bill, each under its own switch, aged 24 hours or less (inclusive), register one action for the invoice that runs only after the cancellation commits. It cancels the IRN (with its bill) with the configured reason; if the IRN was not cancelled, it tries the bill alone. ([I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206), [I-EINV-EWB-213](/kb/rules/i-einv-ewb-2/#i-einv-ewb-213), [I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214))
4. A failed portal cancellation does not undo the invoice cancellation; it is logged on the document and the user is alerted. ([I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206), [I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334))
5. A cancelled invoice that keeps its IRN shows Pending Cancellation (GST-R-067). ([I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201))

- Design decision: treat the settings-independent acknowledgement time as the input to step 1; in the source it is loaded only when API access and e-invoicing are on, so switching them off makes every IRN look too old. ([I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205))

#### GST-R-080 Manual link, manual cancellation and amendment [India]
The system must let a user record portal work done elsewhere, without calling the portal: ([I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193), [I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194))

- Link: IRN, acknowledgement number and date; status Manually Generated; submit permission. ([I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193))
- Mark cancelled: only on a cancelled invoice; reason, remark and time; status Manually Cancelled; cancel permission. ([I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194))
- An amended copy of a cancelled document starts with blank IRN, e-invoice status, bill number and bill status; the old logs stay. ([I-EINV-EWB-253](/kb/rules/i-einv-ewb-3/#i-einv-ewb-253))
- Design decision: a manual link must require a posted invoice without an IRN and a well-formed IRN; the source checks neither and overwrites. ([I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193))

### E-way bill

#### GST-R-081 Threshold and initial status [India]
The threshold is the general value (default 50,000) for interstate supplies. For intrastate supplies a state-wise row for the source state overrides it: a row marked not applicable means no threshold (exempt); otherwise the row's value, even if zero. A state without a row uses the general value. ([I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337), [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339))

- Interstate: always for SEZ; with no place of supply a non-SEZ supply is intrastate; otherwise the place's state differs from the source state. Source is the company state for sales, the bill-from state for movements and the supplier state for purchases (address state for an unregistered source; 96 for overseas purchases). ([I-EINV-EWB-338](/kb/rules/i-einv-ewb-3/#i-einv-ewb-338))
- On posting, a sales invoice without a status gets: Manually Generated if a number is already entered; Pending if e-way bills are enabled, the invoice is in scope, has a goods line (code not starting 99) with non-zero quantity and the absolute base grand total is at least the threshold; else Not Applicable. ([I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340))
- After saving, warn (not block) when the party address is missing and the total reaches the threshold: on sales invoices other than returns and debit notes, and on purchase invoices and receipts only for an unregistered supplier or a return. ([I-EINV-EWB-490](/kb/rules/i-einv-ewb-4/#i-einv-ewb-490))

#### GST-R-082 Gates before an e-way bill [India]
E-way bills apply to sales invoice, purchase invoice, delivery note, purchase receipt, stock entry, asset movement and subcontracting receipt. The system must check, in order: ([I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303), [I-EINV-EWB-309](/kb/rules/i-einv-ewb-3/#i-einv-ewb-309), [I-EINV-EWB-310](/kb/rules/i-einv-ewb-3/#i-einv-ewb-310), [I-EINV-EWB-311](/kb/rules/i-einv-ewb-3/#i-einv-ewb-311), [I-EINV-EWB-313](/kb/rules/i-einv-ewb-3/#i-einv-ewb-313))

1. E-way bills enabled and the document type supported.
2. The common checks of GST-R-069.
3. No bill is linked yet.
4. In scope, with a bill-from and a bill-to address.
5. At least one goods line (code not starting 99).
6. Without a transporter GSTIN: a transport mode; Road needs a vehicle number; Ship a vehicle and a receipt number; Rail or Air a receipt number. ([I-EINV-EWB-233](/kb/rules/i-einv-ewb-2/#i-einv-ewb-233), [I-EINV-EWB-311](/kb/rules/i-einv-ewb-3/#i-einv-ewb-311))
7. Sender and recipient registrations differ, except delivery notes, asset movements and non-return material transfer or issue. ([I-EINV-EWB-312](/kb/rules/i-einv-ewb-3/#i-einv-ewb-312))
8. A purchase invoice that is not a return and not from an unregistered supplier has a supplier bill number. ([I-EINV-EWB-313](/kb/rules/i-einv-ewb-3/#i-einv-ewb-313))

The form additionally enables each document type by its own switch (delivery note, purchase invoice, purchase receipt, subcontracting and stock movement, asset movement) and restricts stock entries to material transfer, material issue, send to subcontractor, subcontracting delivery and return of customer material, and refuses opening stock entries. Design decision: enforce these switches on the server too; the source server checks only the main switch. ([I-EINV-EWB-403](/kb/rules/i-einv-ewb-4/#i-einv-ewb-403), [I-EINV-EWB-404](/kb/rules/i-einv-ewb-4/#i-einv-ewb-404), [I-EINV-EWB-405](/kb/rules/i-einv-ewb-4/#i-einv-ewb-405))

#### GST-R-083 Supply classification and addresses [India]

| Document | Supply | Sub-supply | Document code ([I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321), [I-EINV-EWB-322](/kb/rules/i-einv-ewb-3/#i-einv-ewb-322)) |
|---|---|---|---|
| Sales invoice / return | Outward / Inward | 1 / 7 | INV / CHL |
| Purchase invoice / return | Inward / Outward | 1 / 8 | INV / OTH |
| Purchase receipt / return | Inward / Outward | 1 / 8 | INV / CHL |
| Delivery note, stock entry / return | Outward / Inward | user's choice | CHL |
| Subcontracting receipt / return | Inward / Outward | user's choice | CHL |
| Asset movement: receipt / other | Inward / Outward | user's choice | CHL |

- User-chosen sub-supply codes 1 to 12: supply, import, export, job work, own use, job work returns, sales return, other, SKD/CKD, line sales, unknown recipient, exhibitions or fairs. ([I-EINV-EWB-423](/kb/rules/i-einv-ewb-4/#i-einv-ewb-423))
- Supply to other countries forces sub-supply 3, and document BIL when exported without tax. A non-return invoice with no taxable or zero-rated line is BIL. ([I-EINV-EWB-323](/kb/rules/i-einv-ewb-3/#i-einv-ewb-323))
- Each document type maps its own fields to bill-from, bill-to, ship-from and ship-to. For supplies to other countries the port replaces ship-to; then a return swaps both pairs. ([I-EINV-EWB-300](/kb/rules/i-einv-ewb-3/#i-einv-ewb-300), [I-EINV-EWB-302](/kb/rules/i-einv-ewb-3/#i-einv-ewb-302))

#### GST-R-084 Parties, states and transaction type [India]
The system must send names and registrations from the billing addresses and physical address, postal code and actual state from the shipping or dispatch addresses. ([I-EINV-EWB-324](/kb/rules/i-einv-ewb-3/#i-einv-ewb-324), [I-EINV-EWB-326](/kb/rules/i-einv-ewb-3/#i-einv-ewb-326), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330))

| Transaction type ([I-EINV-EWB-325](/kb/rules/i-einv-ewb-3/#i-einv-ewb-325)) | When |
|---|---|
| 1 | Ship-to and dispatch-from equal the billing addresses |
| 2 | A distinct ship-to only (in sandbox mode or from the rollout date: with a different GSTIN or URP) |
| 3 | A distinct dispatch-from only |
| 4 | Both |

- Destination state is the place of supply, or the billing destination state for returns and SEZ recipients; SEZ billing states are sent as 96. ([I-EINV-EWB-324](/kb/rules/i-einv-ewb-3/#i-einv-ewb-324), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330))
- Ship-to GSTIN and trade name are added only for types 2 and 4, in sandbox mode or from the rollout date. ([I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330), [I-CONST-SETUP-040](/kb/rules/i-const-setup-1/#i-const-setup-040))
- When dispatch and delivery postal codes are equal, a distance of 0 becomes 1 km and more than 100 km is refused; exactly 100 is allowed. ([I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327))

#### GST-R-085 Lines, totals and size limit [India]
Lines follow GST-R-071, then: ([I-EINV-EWB-319](/kb/rules/i-einv-ewb-3/#i-einv-ewb-319), [I-EINV-EWB-320](/kb/rules/i-einv-ewb-3/#i-einv-ewb-320), [I-EINV-EWB-331](/kb/rules/i-einv-ewb-3/#i-einv-ewb-331), [I-EINV-EWB-333](/kb/rules/i-einv-ewb-3/#i-einv-ewb-333))

- On reverse charge all component amounts and rates on the bill are zero. ([I-EINV-EWB-320](/kb/rules/i-einv-ewb-3/#i-einv-ewb-320))
- Above 250 source rows, merge lines by classification code, unit and combined rate, with blank description; more than 250 groups is refused. ([I-EINV-EWB-319](/kb/rules/i-einv-ewb-3/#i-einv-ewb-319))
- Line amount is taxable plus non-taxable value. Other value = rounding adjustment + other charges - discount. ([I-EINV-EWB-331](/kb/rules/i-einv-ewb-3/#i-einv-ewb-331), [I-EINV-EWB-333](/kb/rules/i-einv-ewb-3/#i-einv-ewb-333))
- The main classification code is the first goods code. ([I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321))
- The download-file form uses its own field names, keeps empty fields and is versioned 1.0.0621. It needs no API access. When transport values are passed with it, they are written to every selected document; one failure returns no file. A document that already has a bill is refused. ([I-EINV-EWB-254](/kb/rules/i-einv-ewb-3/#i-einv-ewb-254), [I-EINV-EWB-332](/kb/rules/i-einv-ewb-3/#i-einv-ewb-332), [I-EINV-EWB-481](/kb/rules/i-einv-ewb-4/#i-einv-ewb-481))

#### GST-R-086 Transport details and distance [India]
- Distance is a whole number of km; 4,000 or more is sent as 0. ([I-TXN-243](/kb/rules/i-txn-3/#i-txn-243), [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234))
- Mode codes: Road 1, Rail 2, Air 3, Ship 4, In Transit 5. Vehicle type O for over-dimensional cargo, else R. ([I-TXN-243](/kb/rules/i-txn-3/#i-txn-243))
- Receipt date is sent only with a receipt number. ([I-TXN-243](/kb/rules/i-txn-3/#i-txn-243))
- When the mode details are incomplete but a transporter GSTIN exists, send the transporter ID and name with vehicle and receipt blank (mode 1 and type R in the download file, blank online). This produces a Part A only bill. ([I-TXN-244](/kb/rules/i-txn-3/#i-txn-244), [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269))
- Design decision: refuse a negative distance; the source passes it through. ([I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327))
- A vehicle number, receipt number or transporter name shorter than 3 characters (before or after filtering) becomes empty without an error; receipt number is capped at 15 characters and name at 100. ([I-TXN-243](/kb/rules/i-txn-3/#i-txn-243))
- Mode details are incomplete when the mode is missing, Road has no vehicle, Rail or Air has no receipt number, or Ship lacks either; then with no transporter GSTIN only the distance is sent. ([I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234))

#### GST-R-087 Generation channel and dispatch [India]
The system must generate through the e-invoice service (from the IRN) only for a sales invoice with an IRN, with only taxable or zero-rated lines, that is not a return, debit note or supply to other countries. All other cases send a direct e-way bill. ([I-EINV-EWB-261](/kb/rules/i-einv-ewb-3/#i-einv-ewb-261))

- The IRN route sends only IRN, distance, mode, transporter, receipt and vehicle details. ([I-EINV-EWB-304](/kb/rules/i-einv-ewb-3/#i-einv-ewb-304))
- Outage and slow-portal handling are as in GST-R-073, per portal. Auto-Retry applies only to sales invoices; other documents become Failed. ([I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262), [I-EINV-EWB-266](/kb/rules/i-einv-ewb-3/#i-einv-ewb-266))
- From the form, supplied transport values are saved and committed before any check, then generation is strict; without values it is non-strict. The saved values stay even when generation then fails or is refused. ([I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260))
- A distance in the direct reply's alert replaces the distance. ([I-EINV-EWB-039](/kb/rules/i-einv-ewb-1/#i-einv-ewb-039))
- Errors 3028 and 3029 follow GST-R-076; On 4002 the existing bill is fetched by IRN; only 2148, returned at first or by that fetch, falls back from the IRN route to a direct bill. ([I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263), [I-EINV-EWB-264](/kb/rules/i-einv-ewb-3/#i-einv-ewb-264))
- Failure statuses follow GST-R-077 with the e-way bill status. ([I-EINV-EWB-267](/kb/rules/i-einv-ewb-3/#i-einv-ewb-267), [I-EINV-EWB-268](/kb/rules/i-einv-ewb-3/#i-einv-ewb-268))

#### GST-R-088 Recording, fetching and printing a bill [India]
On success the system must store the number on the document (status Generated for sales invoices), the portal distance if returned, and a log with number, creation time, validity, document and sandbox marker. A reply without validity means only Part A was recorded. ([I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269), [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270))

- When fetching is on (default), the full bill data is retrieved after commit; when attaching is also on (default; nothing is attached without fetching) a PDF is rendered and replaces the earlier one for that bill on the document. ([I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294), [I-EINV-EWB-290](/kb/rules/i-einv-ewb-3/#i-einv-ewb-290), [I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355))
- A log whose data is stale is refreshed before printing or on demand. Manual refresh needs read access to the log and print access to the document. ([I-EINV-EWB-080](/kb/rules/i-einv-ewb-1/#i-einv-ewb-080), [I-EINV-EWB-283](/kb/rules/i-einv-ewb-3/#i-einv-ewb-283), [I-EINV-EWB-471](/kb/rules/i-einv-ewb-4/#i-einv-ewb-471))
- Batch printing needs print permission on the log type and returns the printable numbers plus a reason for each rejected document. ([I-EINV-EWB-292](/kb/rules/i-einv-ewb-3/#i-einv-ewb-292))
- Portal date and time values are Indian time, with day-first format for direct generation, cancellation, vehicle change, extension and data-fetch replies (manual entries use the default order). ([I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271))

#### GST-R-089 Duplicate bill, finding and manual linking [India]
On error 604 the system must search the portal's bills for the posting date, the transaction date and today, and link the first active bill whose document number matches (the supplier's bill number for a non-return purchase invoice). If none matches it fails and tells the user to search by date. ([I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265), [I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287))

- A user may search any date with "fetch if generated". ([I-EINV-EWB-285](/kb/rules/i-einv-ewb-3/#i-einv-ewb-285))
- A user may type a number: spaces removed, 12 or 14 digits, status Manually Generated, no portal call; submit permission. ([I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288), [I-EINV-EWB-299](/kb/rules/i-einv-ewb-3/#i-einv-ewb-299))
- Design decision: a matched or typed bill must not replace an existing one, and matching must also require the same parties and value; the source checks only the number. ([I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287), [I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288))

#### GST-R-090 Guards on changing transport details [India]
On a posted document with a linked bill, ordinary edits of transporter, transporter GSTIN, receipt number or date, vehicle number, distance, mode or vehicle type must be refused; the portal actions below are the only way. Without a bill a transporter GSTIN is upper-cased and must have 15 characters (no check-character test, because enrolment numbers may fail it). ([I-EINV-EWB-427](/kb/rules/i-einv-ewb-4/#i-einv-ewb-427))

- Vehicle and transporter changes are refused when the validity is strictly in the past. ([I-EINV-EWB-314](/kb/rules/i-einv-ewb-3/#i-einv-ewb-314))
- The form sends a vehicle change before a transporter change, because the portal accepts vehicle details from the generator only while no transporter is assigned. A second-step failure leaves the first in place. ([I-EINV-EWB-484](/kb/rules/i-einv-ewb-4/#i-einv-ewb-484))

#### GST-R-091 Vehicle update [India]
The system must require submit permission, a linked, unexpired bill and the mode-specific details of GST-R-082 (even when a transporter is assigned), and send number, vehicle, place and state of change, reason, remark, receipt and mode. ([I-EINV-EWB-306](/kb/rules/i-einv-ewb-3/#i-einv-ewb-306))

| Reason | Code ([I-EINV-EWB-306](/kb/rules/i-einv-ewb-3/#i-einv-ewb-306)) |
|---|---|
| Due to breakdown | 1 |
| Due to transshipment | 2 |
| Others | 3 |
| First time | 4 |

- Place and remark are filtered and sent empty (null) when under 3 characters before or after filtering; place is cut at 50 and remark at 100 characters. A remark is required for Others (form check). ([I-EINV-EWB-306](/kb/rules/i-einv-ewb-3/#i-einv-ewb-306), [I-EINV-EWB-484](/kb/rules/i-einv-ewb-4/#i-einv-ewb-484))
- After success, mark the log stale, store the new validity and record old and new values with the user. ([I-EINV-EWB-275](/kb/rules/i-einv-ewb-3/#i-einv-ewb-275))
- Design decision: change local fields only after the portal accepts; the source writes them first. ([I-EINV-EWB-274](/kb/rules/i-einv-ewb-3/#i-einv-ewb-274))

#### GST-R-092 Transporter update [India]
The system must send only the bill number and the new transporter GSTIN, then on success store transporter, name and GSTIN, mark the log stale and record old and new identifiers. ([I-EINV-EWB-276](/kb/rules/i-einv-ewb-3/#i-einv-ewb-276), [I-EINV-EWB-277](/kb/rules/i-einv-ewb-3/#i-einv-ewb-277), [I-EINV-EWB-307](/kb/rules/i-einv-ewb-3/#i-einv-ewb-307))

- Refusals: no submit permission, no linked bill, or a validity strictly in the past. The new identifier is not format-checked and may be sent empty. ([I-EINV-EWB-276](/kb/rules/i-einv-ewb-3/#i-einv-ewb-276), [I-EINV-EWB-307](/kb/rules/i-einv-ewb-3/#i-einv-ewb-307))

#### GST-R-093 Validity extension [India]
An extension must satisfy, in order: ([I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449), [I-EINV-EWB-450](/kb/rules/i-einv-ewb-4/#i-einv-ewb-450), [I-EINV-EWB-451](/kb/rules/i-einv-ewb-4/#i-einv-ewb-451))

1. A linked bill.
2. Now is between 8 hours before and 8 hours after expiry, both inclusive.
3. No transporter assigned, or the company's own registration is assigned.
4. Mode details as in GST-R-082 (a transporter does not waive them). ([I-EINV-EWB-451](/kb/rules/i-einv-ewb-4/#i-einv-ewb-451))
5. In Transit needs a transit type (Road, Warehouse, Others); In Movement clears it. ([I-EINV-EWB-452](/kb/rules/i-einv-ewb-4/#i-einv-ewb-452), [I-EINV-EWB-453](/kb/rules/i-einv-ewb-4/#i-einv-ewb-453))
6. A remaining distance, not above the original distance when that is non-zero. ([I-EINV-EWB-454](/kb/rules/i-einv-ewb-4/#i-einv-ewb-454), [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455))

- Sent: bill number, vehicle, receipt number and date, mode, remaining distance, status M or T, transit code R, W or O, reason code (natural calamity 1, law and order 2, transshipment 4, accident 5, others 99), current place, postal code, state, remark (else the reason); In Transit adds three address lines and sends mode In Transit. Empty members are kept. ([I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308), [I-EINV-EWB-457](/kb/rules/i-einv-ewb-4/#i-einv-ewb-457), [I-EINV-EWB-459](/kb/rules/i-einv-ewb-4/#i-einv-ewb-459), [I-EINV-EWB-460](/kb/rules/i-einv-ewb-4/#i-einv-ewb-460), [I-EINV-EWB-461](/kb/rules/i-einv-ewb-4/#i-einv-ewb-461))
- After success store the new distance and validity, clear the schedule and record the change. ([I-EINV-EWB-278](/kb/rules/i-einv-ewb-3/#i-einv-ewb-278), [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296))
- Design decision: convert the distance to a number before comparing and require it to be positive. ([I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455), [I-EINV-EWB-316](/kb/rules/i-einv-ewb-3/#i-einv-ewb-316))

#### GST-R-094 Scheduled extension [India]
When the time is outside the extension window, the system must let the user schedule the extension: save the transport fields, run the mode, transit and distance checks and store the request on the log. Scheduling checks neither the window nor the assigned transporter. ([I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-485](/kb/rules/i-einv-ewb-4/#i-einv-ewb-485))

- The source runs one daily job at 01:00 over scheduled bills whose validity ended within the past day, clears the schedule first and logs failures. A bill that expired more than 8 hours before the run fails and is not retried. ([I-EINV-EWB-279](/kb/rules/i-einv-ewb-3/#i-einv-ewb-279), [I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280))
- Design decision: run each scheduled extension inside its own window (for example shortly after expiry), keep the request until success or window close, and alert on failure; the source behaviour loses extensions. ([I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280), [I-EINV-EWB-485](/kb/rules/i-einv-ewb-4/#i-einv-ewb-485))

#### GST-R-095 Cancelling an e-way bill [India]
A portal cancellation needs cancel permission, a linked bill and creation time plus one day not earlier than now. ([I-EINV-EWB-272](/kb/rules/i-einv-ewb-3/#i-einv-ewb-272), [I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305), [I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318))

| Reason | E-way bill code ([I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305)) |
|---|---|
| Duplicate | 1 |
| Order Cancelled | 2 |
| Data Entry Mistake | 3 |
| Others | 4 |

- The codes differ from the IRN codes for the two middle reasons (GST-R-078). ([I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305), [I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191))
- A blank remark is replaced by the reason. On success mark the log cancelled, clear the number, set a sales invoice's status to Cancelled and delete the attached print. ([I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273))
- Manual mark-cancelled records the same without a portal call or age limit; status Manually Cancelled. ([I-EINV-EWB-289](/kb/rules/i-einv-ewb-3/#i-einv-ewb-289))
- Design decision: a missing creation time must not count as "just created"; the source then allows the user's portal cancellation and blocks automatic cancellation. ([I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336))

#### GST-R-096 Cancelling the source document of a bill [India]
For documents other than through the invoice flow of GST-R-079: when API access, e-way bills and automatic cancellation are on and the bill is at most one day old (inclusive), cancel it after the document cancellation commits, with the configured reason; recheck in the worker. ([I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334), [I-EINV-EWB-335](/kb/rules/i-einv-ewb-3/#i-einv-ewb-335), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336))

- Otherwise, on the form, warn when the bill cannot be cancelled, or let the user cancel the bill first, cancel the document only, or stop. ([I-EINV-EWB-486](/kb/rules/i-einv-ewb-4/#i-einv-ewb-486))
- A failed portal call leaves the bill active; log it and alert. ([I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334))

### Retries, bulk work and status records

#### GST-R-097 Automatic retry [India]
When automatic retry is on and a retry is pending, a job every five minutes (not in sandbox mode) must clear the pending mark and both down flags, then retry e-invoices and then e-way bills. ([I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364))

- E-invoices: every posted sales and purchase invoice in Auto-Retry. E-way bills: posted sales invoices in Auto-Retry. No batch limit is applied. ([I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282))
- Each attempt commits on its own. A new portal failure marks Auto-Retry again; a validation failure marks Failed and is not retried. ([I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282))
- Turning the switch off stops the job. ([I-EINV-EWB-096](/kb/rules/i-einv-ewb-1/#i-einv-ewb-096))
- Design decision: bound each run and add back-off; the source retries the whole backlog every run. ([I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282))

#### GST-R-098 Bulk operations [India]
- Bulk generation runs as one background job over the chosen names, permission and eligibility checked per document, each attempt committed. ([I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-259](/kb/rules/i-einv-ewb-3/#i-einv-ewb-259), [I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489))
- The e-way bill job's time limit is 240 seconds per name, shared. ([I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489))
- Queuing e-way bill generation is refused without submit permission on the document type, API access and e-way bills on. ([I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489))
- Bulk transporter update changes only documents that are not cancelled and have no bill; it warns listing the others. ([I-EINV-EWB-255](/kb/rules/i-einv-ewb-3/#i-einv-ewb-255), [I-EINV-EWB-256](/kb/rules/i-einv-ewb-3/#i-einv-ewb-256), [I-EINV-EWB-257](/kb/rules/i-einv-ewb-3/#i-einv-ewb-257))
- Design decision: a blank value in the bulk update must leave the field unchanged, and check permission per document; the source overwrites with blank and checks only the type. ([I-EINV-EWB-256](/kb/rules/i-einv-ewb-3/#i-einv-ewb-256))

#### GST-R-099 Registration and transporter status records [India]
The system must store per GSTIN: names, status, registration and cancellation dates, blocked flag, check time and transporter status. ([I-EINV-EWB-372](/kb/rules/i-einv-ewb-4/#i-einv-ewb-372), [I-EINV-EWB-373](/kb/rules/i-einv-ewb-4/#i-einv-ewb-373), [I-EINV-EWB-374](/kb/rules/i-einv-ewb-4/#i-einv-ewb-374))

- Status codes ACT, CNL, INA, PRO, SUS become Active, Cancelled, Inactive, Provisional, Suspended; B in the block field means blocked; a Cancelled record without a cancellation date takes the registration date. ([I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118))
- Transporter verification: a reply with a transporter identifier is Active, else Invalid. An identifier starting 88 or failing the check character is looked up as a transporter ID. An invalid one only warns. ([I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127), [I-EINV-EWB-128](/kb/rules/i-einv-ewb-1/#i-einv-ewb-128), [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165))
- A refresh happens when status validation is on and API access is available (not sandbox): when the record is missing, not Active or Cancelled, or at least the interval old; a transaction date is needed and the document status passed in must not be above draft. ([I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126))
- Design decision: change the blocked flag only when the portal sends a value; the source clears it on any other save. ([I-EINV-EWB-468](/kb/rules/i-einv-ewb-4/#i-einv-ewb-468), [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118))

#### GST-R-100 Validating the service settings [India]
Saving GST settings must check and adjust: ([I-EINV-EWB-088](/kb/rules/i-einv-ewb-1/#i-einv-ewb-088), [I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093), [I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101), [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102), [I-EINV-EWB-105](/kb/rules/i-einv-ewb-1/#i-einv-ewb-105), [I-EINV-EWB-106](/kb/rules/i-einv-ewb-1/#i-einv-ewb-106))

| Check | Outcome |
|---|---|
| Enabling API access without a secret | refused ([I-EINV-EWB-105](/kb/rules/i-einv-ewb-1/#i-einv-ewb-105)) |
| A GST account used twice, an account type repeated within a company, or an account of another company | refused ([I-EINV-EWB-098](/kb/rules/i-einv-ewb-1/#i-einv-ewb-098), [I-EINV-EWB-099](/kb/rules/i-einv-ewb-1/#i-einv-ewb-099), [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100)) |
| API access and e-invoicing on without a general start date (when not per company) | refused ([I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101)) |
| With API access and e-invoicing on: a start date before 2021-01-01; per-company mode with no rows, a row without date or a repeated company | refused ([I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101), [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102)) |
| Same state twice in the state-wise threshold table | refused ([I-EINV-EWB-091](/kb/rules/i-einv-ewb-1/#i-einv-ewb-091)) |
| Status refresh interval below 15 days, with API access and status validation on | raised to 15 with a notice ([I-EINV-EWB-106](/kb/rules/i-einv-ewb-1/#i-einv-ewb-106)) |
| Attach print on | forces fetch data on ([I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093)) |
| Automatic reconciliation on | forces keep-logged-in on ([I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093)) |
| E-invoicing switches changed | while e-invoicing is on, automatic e-way bill becomes automatic e-invoice and combined generation; changes to e-invoice cancellation or its reason are copied to e-way bills ([I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150)) |
| Nil and exempt treatment changed to "with Taxable Values" | warning about zero-rated return data ([I-EINV-EWB-089](/kb/rules/i-einv-ewb-1/#i-einv-ewb-089)) |
| Enabling e-way bills for asset movements | shorter asset movement numbering when the standard numbering is unchanged, so the number fits 16 characters ([I-EINV-EWB-400](/kb/rules/i-einv-ewb-4/#i-einv-ewb-400), [I-EINV-EWB-095](/kb/rules/i-einv-ewb-1/#i-einv-ewb-095), [I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217)) |

