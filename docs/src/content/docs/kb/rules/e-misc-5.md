---
title: "E-MISC: rules 481 to 579"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-481"></a>

### E-MISC-481 · Onboarding help messages

`report` · trigger `get_help_messages hook` · applies to desk · confidence medium

Nothing is shown when the activation level is above 6. Otherwise, for Lead, Quotation, Sales Order, Purchase Order, User, Timesheet and Employee, a suggestion appears while the record count is below its target (3, or 5 for Timesheet) and the company domain fits; Employee has no domain limit and Timesheet only Services.

**Porting notes**

- The level function is called without its required argument, so this routine would fail when called.

**Evidence** [activation.py L66–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L66-L149) `get_help_messages`; [hooks.py L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L117-L117) `<module>`

---

<a id="e-misc-482"></a>

### E-MISC-482 · Starting a bulk conversion: permissions

`permission` · trigger `api:erpnext.utilities.bulk_transaction.transaction_processing` · applies to Bulk Transaction Log, bulk conversion · confidence high

The POST method needs read permission on the source type, create permission on the target type and read permission on each listed source document. A row without a text name is refused. JSON strings are decoded.

**Refused when**

- Refused when the user lacks a doctype permission.
- Refused when a row has no valid name.
- Refused when the user may not read a source document.

**Evidence** [bulk_transaction.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L9-L29) `transaction_processing`

---

<a id="e-misc-483"></a>

### E-MISC-483 · Held and closed documents are skipped

`validation` · trigger `api:transaction_processing` · applies to Bulk Transaction Log, bulk conversion · confidence high

Source documents whose current status in the database is On Hold or Closed are removed and listed to the user; client supplied status is not trusted. When nothing remains only the message is shown; otherwise one background job is queued.

**Evidence** [bulk_transaction.py L31–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L31-L62) `transaction_processing`; [bulk_transaction.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L65-L72) `get_statuses`

**Tests cited** `TestBulkTransactionLogDetail.test_held_and_closed_orders_are_skipped_without_a_client_status`

---

<a id="e-misc-484"></a>

### E-MISC-484 · List view action for bulk conversion

`integration` · trigger `client` · applies to Bulk Transaction Log, bulk conversion · confidence high

From the list views the action asks for confirmation and sends the checked rows only when none of them is a draft (`docstatus` 0); otherwise it says the documents must be submitted.

**Evidence** [bulk_transaction_processing.js L3–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bulk_transaction_processing.js#L3-L38) `<module>`; [bulk_transaction.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L9-L29) `transaction_processing`

---

<a id="e-misc-485"></a>

### E-MISC-485 · Bulk conversion job

`automation` · trigger `background job` · applies to Bulk Transaction Log, bulk conversion · confidence high

Each source is converted inside a savepoint. A failure rolls back that document and writes a Failed log with the error; success writes a Success log. Optional arguments are passed through a request flag, and a summary is shown at the end.

**Evidence** [bulk_transaction.py L141–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L141-L167) `job`

---

<a id="e-misc-486"></a>

### E-MISC-486 · Supported conversions

`automation` · trigger `called-by:job and retry` · applies to Bulk Transaction Log, bulk conversion · confidence high

The converter for the pair of types is taken from a fixed map: Sales Order to invoice, delivery or payment; Sales Invoice to delivery or payment; Delivery Note to invoice or packing slip; Quotation to order or invoice; Supplier Quotation to order; Purchase Order to invoice, receipt or payment; Purchase Invoice to receipt or payment; Purchase Receipt to invoice. Apps may extend the map through the `bulk_transaction_task_mapper` hook.

**Porting notes**

- A hook entry replaces the whole map of its source type.
- An unsupported pair fails with a lookup error that the job logs.

**Evidence** [bulk_transaction.py L170–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L170-L216) `task`

---

<a id="e-misc-487"></a>

### E-MISC-487 · Creating the target document of a bulk conversion

`state` · trigger `called-by:task` · applies to Bulk Transaction Log, bulk conversion · confidence high

A payment is built from the source type and name, other targets from the name. A produced document is inserted as a draft with validation skipped and mandatory fields ignored, after setting its title. The bulk flag is set during the conversion and removed afterwards.

**Porting notes**

- When conversion raises, the bulk flag stays set for the rest of the job until the next document.

**Evidence** [bulk_transaction.py L218–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L218-L230) `task`

---

<a id="e-misc-488"></a>

### E-MISC-488 · Log row of a bulk conversion

`state` · trigger `called-by:job` · applies to Bulk Transaction Log, bulk conversion · confidence high

A Bulk Transaction Log Detail records the source name, today, the time, the status, the error text, both types and the retried marker (0 by default), ignoring permissions.

**Evidence** [bulk_transaction.py L233–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L233-L244) `create_log`

---

<a id="e-misc-489"></a>

### E-MISC-489 · Bulk conversion result message

`report` · trigger `called-by:job` · applies to Bulk Transaction Log, bulk conversion · confidence high

The user is told in real time of success when nothing failed, partial success when some failed, and failure when all failed, with the failed names escaped and listed.

**Evidence** [bulk_transaction.py L247–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L247-L278) `show_job_status`; [bulk_transaction.py L281–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L281-L283) `get_failed_list`

**Tests cited** `TestBulkTransactionLogDetail.test_job_result_is_sent_to_the_user_with_the_failed_sources`

---

<a id="e-misc-490"></a>

### E-MISC-490 · Retrying failed conversions of a day

`automation` · trigger `api:erpnext.utilities.bulk_transaction.retry and scheduler:hourly_maintenance` · applies to Bulk Transaction Log, bulk conversion · confidence high

Only a System Manager may retry. For the given date, or today, the Failed log rows not yet retried are queued as one job; a message says when there are none.

**Refused when**

- Refused when the user is not a System Manager.

**Evidence** [bulk_transaction.py L75–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L75-L98) `retry`; [hooks.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L556-L566) `<module>`

---

<a id="e-misc-491"></a>

### E-MISC-491 · Processing a retry

`state` · trigger `background job` · applies to Bulk Transaction Log, bulk conversion · confidence high

A failed row whose source has since been converted successfully is only marked retried. Otherwise the conversion is run in a savepoint; the row becomes Success, or stays Failed with the new error, and is marked retried either way.

**Evidence** [bulk_transaction.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L101-L115) `retry_failed_transactions`; [bulk_transaction.py L134–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L134-L138) `update_log`

**Tests cited** `TestBulkTransactionLogDetail.test_retry_skips_sources_converted_by_a_later_run`

---

<a id="e-misc-492"></a>

### E-MISC-492 · Detecting a later successful conversion

`calculation` · trigger `called-by:retry_failed_transactions` · applies to Bulk Transaction Log, bulk conversion · confidence high

A source counts as already converted when a Success log with the same source name and type pair was modified after the failed row was created.

**Evidence** [bulk_transaction.py L118–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L118-L131) `succeeded_since`

---

<a id="e-misc-493"></a>

### E-MISC-493 · Document types offered by the Rename Tool

`permission` · trigger `api:erpnext.utilities.doctype.rename_tool.rename_tool.get_doctypes` · applies to Rename Tool · confidence high

A deprecated method that requires permission on the Rename Tool and returns renameable document types outside the Core module, ordered by name.

**Refused when**

- Refused when the user may not access the Rename Tool.

**Evidence** [rename_tool.py L32–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L32-L41) `get_doctypes`

---

<a id="e-misc-494"></a>

### E-MISC-494 · Rename Tool access checks

`permission` · trigger `api:upload` · applies to Rename Tool · confidence high

The user needs write permission on the Rename Tool and on the chosen type, which must exist, allow renaming and not belong to the Core module.

**Refused when**

- Refused without write permission on the tool.
- Refused when the type is missing or cannot be renamed.
- Refused without write permission on the type.

**Evidence** [rename_tool.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L66-L74) `validate_access`

---

<a id="e-misc-495"></a>

### E-MISC-495 · Uploading a rename list

`automation` · trigger `api:erpnext.utilities.doctype.rename_tool.rename_tool.upload` · applies to Rename Tool · confidence high

The POST method validates access, reads the CSV file and queues one long queue job per 500 rows, started after commit, then deletes the file. The type defaults to the form value `select_doctype`.

**Evidence** [rename_tool.py L44–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L44-L63) `upload`

---

<a id="e-misc-496"></a>

### E-MISC-496 · Choosing the uploaded file

`validation` · trigger `called-by:upload` · applies to Rename Tool · confidence high

The newest File attached to the Rename Tool is used, limited to the given address when one is passed.

**Refused when**

- Refused when no file is attached.

**Evidence** [rename_tool.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L109-L118) `get_file_to_rename`

---

<a id="e-misc-497"></a>

### E-MISC-497 · Renaming a batch and reporting failures

`automation` · trigger `background job` · applies to Rename Tool · confidence high

Rows are renamed with the bulk rename routine. Result lines starting with the failure prefix are collected and, if any, sent to the user as an alert notification giving the failed and total counts and the lines.

**Evidence** [rename_tool.py L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L77-L83) `rename_rows`; [rename_tool.py L86–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L86-L98) `notify_failed_rows`

---

<a id="e-misc-498"></a>

### E-MISC-498 · Removing the processed file

`state` · trigger `called-by:upload` · applies to Rename Tool · confidence high

When the tool setting still refers to the file it is cleared first, then the File is deleted.

**Evidence** [rename_tool.py L101–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L101-L106) `delete_file_to_rename`

---

<a id="e-misc-499"></a>

### E-MISC-499 · Saving a video

`validation` · trigger `validate` · applies to Video · confidence high

A video of a provider other than YouTube only needs a valid web address. A YouTube video gets its video id from the URL and, when tracking is enabled, its statistics.

**Evidence** [video.py L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L42-L49) `Video.validate`; [video.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L59-L61) `Video.set_video_id`; [video.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L82-L83) `is_tracking_enabled`

---

<a id="e-misc-500"></a>

### E-MISC-500 · Web address of other videos

`validation` · trigger `validate` · applies to Video · confidence high

An address must use http or https and have a host of letters, digits, dots and hyphens. An empty address is left to the mandatory check.

**Refused when**

- Refused when the address is not a valid http or https URL.

**Evidence** [video.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L51-L57) `Video.validate_web_url`; [video.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L14-L16) `<module>`

---

<a id="e-misc-501"></a>

### E-MISC-501 · Statistics on save

`integration` · trigger `validate` · applies to Video · confidence high

Likes, views, dislikes and comments are fetched with the key in Video Settings. Any failure is logged and does not block saving.

**Evidence** [video.py L63–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L63-L79) `Video.set_youtube_statistics`

---

<a id="e-misc-502"></a>

### E-MISC-502 · Video id from a URL

`validation` · trigger `api:erpnext.utilities.doctype.video.video.get_id_from_url` · applies to Video · confidence high

The method that extracts a video id accepts only a text URL from which a YouTube video id can be read; any other input is refused instead of returning an empty id.

**Refused when**

- Refused when the URL is not text.
- Refused when no video id can be found.

**Evidence** [video.py L125–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L125-L138) `get_id_from_url`

---

<a id="e-misc-503"></a>

### E-MISC-503 · Parsing a YouTube URL

`calculation` · trigger `called-by:get_id_from_url` · applies to Video · confidence high

Without a scheme https is assumed. The host must be youtube.com, youtu.be or youtube-nocookie.com or a subdomain. For youtu.be the id is the first path segment, for embed, shorts, live and v paths the second, otherwise the v parameter. The id must be exactly 11 letters, digits, underscores or hyphens.

**Evidence** [video.py L141–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L141-L155) `parse_youtube_video_id`; [video.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L14-L16) `<module>`

---

<a id="e-misc-504"></a>

### E-MISC-504 · Hourly statistics update

`automation` · trigger `scheduler:hourly_maintenance` · applies to Video · confidence high

When tracking is enabled and an update is due, all statistics are refreshed and the time of the update is stored.

**Evidence** [video.py L86–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L86-L93) `update_youtube_data`; [hooks.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L556-L566) `<module>`

---

<a id="e-misc-505"></a>

### E-MISC-505 · When a statistics update is due

`calculation` · trigger `called-by:update_youtube_data` · applies to Video · confidence high

An update is due when none was done yet, or when the hours between the hour slots of now and of the last update reach the frequency: 6 for 6 hrs, 24 for Daily and 1 for anything else.

**Formula**

due = hour(now) - hour(last) &gt;= frequency hours

**Evidence** [video.py L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L96-L104) `is_update_due`; [video.py L107–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L107-L109) `get_frequency_in_hours`; [video.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L112-L113) `start_of_hour`

---

<a id="e-misc-506"></a>

### E-MISC-506 · Batch refresh of video statistics

`integration` · trigger `api:erpnext.utilities.doctype.video.video.batch_update_youtube_data and scheduler` · applies to Video · confidence high

The method requires write permission on Video Settings. All YouTube videos with an id are processed in batches of 50.

**Refused when**

- Refused without write permission on Video Settings.

**Evidence** [video.py L158–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L158-L160) `batch_update_youtube_data`; [video.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L192-L206) `batch_update_youtube_data`; [video.py L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L174-L178) `batch_update_youtube_data.prepare_and_set_data`; [video.py L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L116-L122) `get_formatted_ids`

---

<a id="e-misc-507"></a>

### E-MISC-507 · Writing fetched statistics

`state` · trigger `called-by:batch refresh` · applies to Video · confidence high

Statistics of a batch are requested with the stored key; an API error is logged and the batch skipped. Each returned video updates the records with that id, with the four counts as whole numbers.

**Evidence** [video.py L162–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L162-L172) `batch_update_youtube_data.get_youtube_statistics`; [video.py L180–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L180-L190) `batch_update_youtube_data.set_youtube_data`

---

<a id="e-misc-508"></a>

### E-MISC-508 · Retired tracking frequency

`defaulting` · trigger `validate` · applies to Video Settings · confidence high

A frequency of 30 mins is replaced by 1 hr before the other checks.

**Evidence** [video_settings.py L30–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L30-L33) `VideoSettings.replace_removed_frequency`; [video_settings.py L25–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L25-L28) `VideoSettings.validate`

---

<a id="e-misc-509"></a>

### E-MISC-509 · Tracking needs key and frequency

`validation` · trigger `validate` · applies to Video Settings · confidence high

With `enable_youtube_tracking` on, `api_key` and `frequency` are mandatory.

**Refused when**

- Refused when the key or the frequency is empty.

**Evidence** [video_settings.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L35-L43) `VideoSettings.validate_tracking_settings`

---

<a id="e-misc-510"></a>

### E-MISC-510 · YouTube key is tested on save

`validation` · trigger `validate` · applies to Video Settings · confidence high

With tracking on and a key present, a test call is made to YouTube; a failure is logged and the save refused.

**Refused when**

- Refused when the key cannot authenticate.

**Evidence** [video_settings.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L45-L54) `VideoSettings.validate_youtube_api_key`

---

<a id="e-misc-511"></a>

### E-MISC-511 · Email subject and message from a template

`defaulting` · trigger `called-by:get_email_subject_and_message` · applies to Proforma Invoice, emails · confidence high

Without a template name the supplied default subject and message are used. Otherwise the subject and body of the Email Template are rendered with the context under restricted globals.

**Evidence** [email_template.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/email_template.py#L4-L16) `get_email_subject_and_message`

---

<a id="e-misc-512"></a>

### E-MISC-512 · Naming by series: field settings

`naming` · trigger `called-by:Selling, Buying and Stock Settings save` · applies to Customer, Supplier, Item · confidence high

When naming series is chosen, the series field is shown and made mandatory as requested (not for Item) and existing records without a series get the default one, ignoring the case that none is configured. The manual name field is hidden only when the caller asks, as for Item.

**Settings**

- Selling Settings `cust_master_name`, Buying Settings `supp_master_name`, Stock Settings `item_naming_by`.

**Evidence** [naming.py L9–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L33) `set_by_naming_series`; [stock_settings.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L92-L98) `StockSettings.validate`; [selling_settings.py L98–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L98-L103) `SellingSettings.validate`; [buying_settings.py L59–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L59-L64) `BuyingSettings.validate`

---

<a id="e-misc-513"></a>

### E-MISC-513 · Naming without series: field settings

`naming` · trigger `called-by:settings save` · applies to Customer, Supplier, Item · confidence high

When naming series is not chosen, the series field is hidden and optional. With the name field hidden option, the name field is shown, made mandatory and empty values are filled with the record name.

**Edge cases**

- Only Item passes the option, so for customers and suppliers only the series field changes.

**Evidence** [naming.py L34–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L34-L48) `set_by_naming_series`

---

<a id="e-misc-514"></a>

### E-MISC-514 · Columns of a party import

`integration` · trigger `data import provider` · applies to Customer, Supplier, Contact, Address · confidence high

Importing customers or suppliers offers the party fields except mobile, email and first and last name, the party child tables, and extra Contact and Address tables only when the user may read them.

**Evidence** [party_import_provider.py L20–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L20-L38) `PartyImportProvider.get_import_fields`; [party_import_provider.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L14-L16) `<module>`; [hooks.py L816–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L816-L819) `<module>`

---

<a id="e-misc-515"></a>

### E-MISC-515 · Importing one party with contacts and addresses

`state` · trigger `data import` · applies to Customer, Supplier, Contact, Address · confidence high

The contact and address rows are separated, the party is saved according to the import type, then contacts and addresses are created. Existing linked records are searched only when the import type is not insert.

**Evidence** [party_import_provider.py L40–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L40-L51) `PartyImportProvider.import_row`

---

<a id="e-misc-516"></a>

### E-MISC-516 · Persisting the party by import type

`state` · trigger `called-by:import_row` · applies to Customer, Supplier · confidence high

Insert creates the record. Update changes it, and a row that changes nothing is accepted only when it brings contacts or addresses. Any other type inserts or updates.

**Evidence** [party_import_provider.py L88–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L88-L96) `PartyImportProvider._persist_party`

---

<a id="e-misc-517"></a>

### E-MISC-517 · Exporting linked contacts and addresses

`report` · trigger `data export` · applies to Customer, Supplier, Contact, Address · confidence high

For the requested tables the linked Contacts and Addresses of each party are exported, the party primary first, and their primary flag is set according to the party own primary field rather than the shared flag of the record.

**Evidence** [party_import_provider.py L53–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L53-L82) `PartyImportProvider.get_export_rows`; [party_import_provider.py L84–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L84-L86) `PartyImportProvider._field`

---

<a id="e-misc-518"></a>

### E-MISC-518 · UAE VAT 201 input boxes

`report` · trigger `called-by:get_data` · applies to UAE VAT 201 · confidence high

The input section follows the output lines. Box 9 holds standard rated expenses and box 10 the recoverable reverse charge supplies, each with its amount and VAT.

**Evidence** [uae_vat_201.py L150–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L150-L166) `append_vat_on_expenses`

---

<a id="e-misc-519"></a>

### E-MISC-519 · Contacts from a party import row

`state` · trigger `data import of a party` · applies to Customer, Supplier, Contact, Address · confidence high

Email, mobile and the primary flag are taken out of each contact row. On an import that is not an insert, a Contact already linked to the party with that email, or else that mobile, is reused and its other fields are not updated. Otherwise a Contact linked to the party is created from the non-blank values, with the email and mobile as primary entries.

**Edge cases**

- A row with neither email nor mobile is never matched, so each re-import creates another Contact.

**Evidence** [party_import_provider.py L98–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L98-L126) `PartyImportProvider._create_contacts`

---

<a id="e-misc-520"></a>

### E-MISC-520 · Choosing the primary contact of an imported party

`state` · trigger `data import of a party` · applies to Customer, Supplier, Contact, Address · confidence high

A row flagged primary becomes the primary, the last flagged one winning; without a flag the first row is used, except on an update where an explicit 0 keeps the row out. Other contacts of the party lose `is_primary_contact`, the chosen one gets it, and the party primary contact, `mobile_no` and `email_id` are written directly.

**Evidence** [party_import_provider.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L127-L137) `PartyImportProvider._create_contacts`; [party_import_provider.py L237–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L237-L248) `_demote_other_primary_contacts`

---

<a id="e-misc-521"></a>

### E-MISC-521 · Names of an imported contact

`defaulting` · trigger `called-by:_create_contacts` · applies to Customer, Supplier, Contact, Address · confidence high

For a party whose type is not Individual, the company name defaults to the party name. For an individual, first and last name come from the row or the party, and when there is no first name the party name is split, filling middle and last names that are blank.

**Evidence** [party_import_provider.py L139–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L139-L157) `PartyImportProvider._resolve_contact_names`

---

<a id="e-misc-522"></a>

### E-MISC-522 · Addresses from a party import row

`state` · trigger `data import of a party` · applies to Customer, Supplier, Contact, Address · confidence high

On an update a linked Address with the same `address_line1` and `city` is reused unchanged. Otherwise a new Address linked to the party is created, with `address_type` Billing and the party name as title when blank.

**Evidence** [party_import_provider.py L159–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L159-L185) `PartyImportProvider._create_addresses`

---

<a id="e-misc-523"></a>

### E-MISC-523 · Primary address of an imported party

`state` · trigger `data import of a party` · applies to Customer, Supplier, Contact, Address · confidence high

The primary address is chosen like the primary contact. It is saved as primary, which clears the flag on other addresses of the party, and the party primary address link and formatted `primary_address` text are written.

**Evidence** [party_import_provider.py L186–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L186-L194) `PartyImportProvider._create_addresses`

---

<a id="e-misc-524"></a>

### E-MISC-524 · Finding records linked to a party

`calculation` · trigger `called-by:import and export` · applies to Customer, Supplier, Contact, Address · confidence high

Matching looks for a record linked to the party whose given fields equal the values. Export reads linked records the user may read, oldest first, one row per party and record even when linked twice.

**Evidence** [party_import_provider.py L197–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L197-L206) `_find_linked`; [party_import_provider.py L209–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L209-L234) `_linked_records`

---

<a id="e-misc-525"></a>

### E-MISC-525 · Which fields the party import offers

`data-model` · trigger `import template and export` · applies to Customer, Supplier, Contact, Address · confidence high

Fields that hold no value, display-only fields, virtual fields and the tree fields `lft` and `rgt` are left out. The party own child tables are offered as groups. For Contact, email and mobile are ticked in the template by default.

**Evidence** [party_import_provider.py L251–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L251-L262) `_doctype_docfields`; [party_import_provider.py L265–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L265-L274) `_contact_docfields`; [party_import_provider.py L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L298-L307) `_doctype_child_tables`

---

<a id="e-misc-526"></a>

### E-MISC-526 · Plain column headers for contact and address fields

`defaulting` · trigger `import template` · applies to Customer, Supplier, Contact, Address · confidence high

A plain label or fieldname maps to a contact or address field only when no other child field uses the same header and no party field does.

**Evidence** [party_import_provider.py L277–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L277-L291) `_add_plain_headers`; [party_import_provider.py L294–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L294-L295) `_plain_headers`

---

<a id="e-misc-527"></a>

### E-MISC-527 · Web price of an item

`calculation` · trigger `called-by:subscription plan rate` · applies to Item Price, Subscription Plan · confidence high

A price is looked up only when a price list is given: Item Price rows of the item, or else of its template for a variant. The first row is used, without filtering by unit, validity dates, customer or currency. Without a price nothing is returned.

**Edge cases**

- With several Item Price rows the one used is not determined by the business fields.

**Evidence** [product.py L10–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L10-L27) `get_price`; [subscription_plan.py L53–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L53-L70) `get_plan_rate`

---

<a id="e-misc-528"></a>

### E-MISC-528 · Pricing rules applied to the web price

`calculation` · trigger `called-by:get_price` · applies to Item Price, Subscription Plan · confidence high

Pricing rules are evaluated as for a selling Quotation with conversion rate 1, and the customer only when the party is a Customer. The rule price replaces the list price, then a Percentage or Amount margin is added, then a Discount Percentage is applied or a Discount Amount subtracted.

**Formula**

rate = (rule or list rate + margin) x (1 - discount percent / 100), or rate - discount amount

**Evidence** [product.py L28–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L28-L49) `get_price`; [product.py L51–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L51-L70) `get_price`

---

<a id="e-misc-529"></a>

### E-MISC-529 · Formatted price information

`report` · trigger `called-by:get_price` · applies to Item Price, Subscription Plan · confidence high

The result carries the formatted price, the list price when it differs, the rate reduction for Rate or Discount Amount rules when positive, the rounded discount percentage, the currency symbol unless `hide_currency_symbol` is set, and the price in the sales unit using its conversion factor or 1. Empty values become 0 or blank.

**Evidence** [product.py L61–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L61-L92) `get_price`; [product.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L93-L115) `get_price`

---

<a id="e-misc-530"></a>

### E-MISC-530 · Items matching variant attributes

`calculation` · trigger `called-by:find_variant` · applies to Item · confidence high

For each attribute with values, the items having any of those values are collected, limited to variants of the template when one is given; an item must match every attribute. Attributes with an empty value list are ignored.

**Edge cases**

- With no usable attribute at all the intersection has no input and raises an error.

**Evidence** [product.py L118–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L118-L174) `get_item_codes_by_attributes`; [item_variant.py L342–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L342-L344) `find_variant`

---

<a id="e-misc-531"></a>

### E-MISC-531 · User permissions in query builder reports

`permission` · trigger `called-by:pick list and production plan queries` · applies to Pick List, Production Plan · confidence high

The restrictions of the user on the document type are combined with exclusions for its child tables: a document is left out when any of its child rows links to a record the user is not allowed.

**Evidence** [query.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L4-L12) `get_user_permission_conditions_qb`; [query.py L15–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L15-L39) `get_child_user_permission_conditions_qb`

---

<a id="e-misc-532"></a>

### E-MISC-532 · Which child links are refused

`permission` · trigger `called-by:get_child_user_permission_conditions_qb` · applies to child tables · confidence high

Each link field not marked to ignore user permissions is checked against the values allowed for that link type on the parent document type. A blank value is refused only when strict user permissions are on.

**Settings**

- System Settings `apply_strict_user_permissions`.

**Evidence** [query.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L42-L55) `get_refused_link_conditions`

---

<a id="e-misc-533"></a>

### E-MISC-533 · Temporary company flag for regional code

`automation` · trigger `called-by:party and tax calculations` · applies to regional overrides · confidence high

A request flag is set for the duration of a block and removed afterwards, even on error; a value set before is not restored.

**Evidence** [regional.py L6–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/regional.py#L6-L13) `temporary_flag`

---

<a id="e-misc-534"></a>

### E-MISC-534 · YouTube Interactions report

`report` · trigger `report:YouTube Interactions` · applies to YouTube Interactions · confidence high

Nothing is returned unless YouTube tracking is enabled and filters are given. Otherwise videos with a view count are listed by views descending, optionally between the publish dates, after refusing reversed dates.

**Evidence** [youtube_interactions.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L12-L21) `execute`; [youtube_interactions.py L36–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L36-L58) `get_data`; [youtube_interactions.py L24–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L24-L33) `get_columns`

---

<a id="e-misc-535"></a>

### E-MISC-535 · YouTube report chart and total

`report` · trigger `report:YouTube Interactions` · applies to YouTube Interactions · confidence high

A stacked bar chart shows likes and views per video title, and the summary gives the total views with missing values counted as 0.

**Evidence** [youtube_interactions.py L61–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L61-L88) `get_chart_summary_data`

---

<a id="e-misc-536"></a>

### E-MISC-536 · Terms attachments copied after saving

`automation` · trigger `on_change during insert or save` · applies to transaction documents · confidence high

Only during an actual insert or save, not a direct database write, and only when `tc_name` changed and the Terms and Conditions has `copy_attachments_to_transaction`, each of its files not yet attached to the document by URL is attached as a copy sharing the stored file.

**Evidence** [transaction_base.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L29-L35) `TransactionBase.on_change`; [transaction_base.py L58–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L58-L106) `TransactionBase.copy_terms_and_conditions_attachments`

---

<a id="e-misc-537"></a>

### E-MISC-537 · Posting date and time of stock and invoice documents

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt, Asset Capitalization · confidence high

During data import or restore, a document with a posting date keeps it (`set_posting_time` is forced on). Without that flag, posting date and time are overwritten with the current moment. With it, an unreadable posting time is refused.

**Refused when**

- Refused when the posting time cannot be read.

**Evidence** [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`

---

<a id="e-misc-538"></a>

### E-MISC-538 · Consistency with the previous document

`validation` · trigger `validate_with_previous_doc` · applies to transaction documents · confidence high

For each configured source type, the rows or header referring to it are compared field by field, with the configured operator, against the stored source. A reference that does not exist is refused; blank source values are not compared, and returns skip `conversion_factor` and `uom`.

**Refused when**

- Refused when a referred record does not exist.
- Refused when two rows use the same source row and that is not allowed.

**Evidence** [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`

---

<a id="e-misc-539"></a>

### E-MISC-539 · Reading source values for comparison

`calculation` · trigger `called-by:validate_with_previous_doc` · applies to transaction documents · confidence high

The referred records are read by name, without permission filtering, with the compared fields, and each referred name is checked once.

**Evidence** [transaction_base.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L138-L144) `TransactionBase.compare_values`; [transaction_base.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L157-L168) `TransactionBase.get_prev_doc_reference_details`

---

<a id="e-misc-540"></a>

### E-MISC-540 · Maintain same rate as the source document

`validation` · trigger `validate, when the maintain same rate setting is on` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Each item row linked to a source row is refused or warned when the rates differ by at least 0.01 at row precision. The action is `maintain_same_rate_action` of Buying Settings for purchases and Selling Settings for sales: Stop refuses unless the user has `role_to_override_stop_action` (then nothing is shown); any other action warns. Internal transfers are exempt except on Sales Order.

**Settings**

- Buying Settings and Selling Settings `maintain_same_rate_action` and `role_to_override_stop_action`.

**Refused when**

- Refused with one line per mismatching row when the action is Stop and the user lacks the override role.

**Evidence** [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`

---

<a id="e-misc-541"></a>

### E-MISC-541 · Which documents compare rates with which source

`validation` · trigger `validate` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Sales Order compares with Quotation; Sales Invoice with Sales Order and Delivery Note; Delivery Note with Sales Order and Sales Invoice; Purchase Order with Supplier Quotation; Purchase Invoice with Purchase Order and Purchase Receipt; Purchase Receipt with Purchase Order. Invoices, delivery notes and receipts skip the check for returns.

**Evidence** [sales_order.py L540–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L540-L542) `SalesOrder.validate_maintain_same_rate`; [delivery_note.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L405-L411) `DeliveryNote.validate_with_previous_doc`; [purchase_order.py L314–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L314-L318) `PurchaseOrder.validate_maintain_same_rate`; [purchase_invoice.py L613–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L613-L617) `PurchaseInvoice.validate_with_previous_doc`; [purchase_receipt.py L361–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L361-L364) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L170–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L173) `TransactionBase.validate_rate_with_reference_doc`; [sales_invoice.py L1295–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1295-L1300) `<module>`

---

<a id="e-misc-542"></a>

### E-MISC-542 · Rate mismatch message and source permission

`permission` · trigger `called-by:validate_rate_with_reference_doc` · applies to transaction documents · confidence high

The message names the row and source and includes both rates only when the user may read the source document that holds the rate.

**Evidence** [transaction_base.py L213–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L213-L219) `TransactionBase.get_rate_mismatch_message`; [transaction_base.py L221–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L221-L227) `TransactionBase.get_reference_rows`; [transaction_base.py L229–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L229-L237) `TransactionBase.get_reference_details`

---

<a id="e-misc-543"></a>

### E-MISC-543 · Source document filters for linking

`report` · trigger `called-by:get_link_filters` · applies to transaction documents · confidence medium

For a type in the previous link map of the document, a filter limiting the choice to the names referred by the item rows is returned; otherwise nothing.

**Edge cases**

- The emptiness test is made on a lazy filter object, so an empty list still produces a filter that matches nothing.

**Evidence** [transaction_base.py L239–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L239-L252) `TransactionBase.get_link_filters`

---

<a id="e-misc-544"></a>

### E-MISC-544 · Clearing a header default that rows contradict

`defaulting` · trigger `validate` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt, Material Request, Stock Entry, Subcontracting Order, Subcontracting Receipt · confidence high

After any copy of a changed default, the header default field is emptied when the item rows hold more than one distinct value. Drop-ship rows (`delivered_by_supplier`) are ignored for `set_warehouse`.

**Evidence** [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`

---

<a id="e-misc-545"></a>

### E-MISC-545 · Copying a changed header default to saved rows

`defaulting` · trigger `validate on update` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt, Material Request, Stock Entry, Subcontracting Order, Subcontracting Receipt · confidence high

When a header default changed to a value since the last save and none of the saved rows was changed in the same update, the value is copied to those rows (also packed items for `set_warehouse`, never drop-ship rows), and write permission is checked again. New rows are not touched.

**Evidence** [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-misc-546"></a>

### E-MISC-546 · Server defaults never override sent values

`defaulting` · trigger `called-by:party detail fetch` · applies to Installation Note, Maintenance Schedule, Maintenance Visit, Warranty Claim, Opportunity · confidence high

A fetched value is written only to a field that exists and was not sent: on insert a value counts as sent when it is non-empty and differs from the new-document default; on update when it differs from the saved one.

**Evidence** [transaction_base.py L302–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L302-L314) `TransactionBase.set_values_not_sent`; [transaction_base.py L307–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L307-L314) `TransactionBase.is_value_sent`

---

<a id="e-misc-547"></a>

### E-MISC-547 · Fetching customer details on service documents

`defaulting` · trigger `validate` · applies to Installation Note, Maintenance Schedule, Maintenance Visit, Warranty Claim, Opportunity · confidence high

When the customer changed, `customer_name`, `territory` and `customer_group` are fetched, then address and contact. Opportunity fetches only address and contact for its party.

**Evidence** [transaction_base.py L316–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L316-L325) `TransactionBase.set_customer_details`

---

<a id="e-misc-548"></a>

### E-MISC-548 · Default address and contact of the party

`defaulting` · trigger `validate` · applies to Installation Note, Maintenance Schedule, Maintenance Visit, Warranty Claim, Opportunity · confidence high

On a party change the default address the user may read and the default contact are filled. When the address changed and no display text was sent, `address_display` is rendered or cleared. Contact fields are refreshed only when `contact_person` changed.

**Evidence** [transaction_base.py L327–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L327-L346) `TransactionBase.set_party_address_and_contact`; [transaction_base.py L348–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L348-L352) `TransactionBase.get_readable_default_address`; [transaction_base.py L354–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L354-L361) `TransactionBase.set_contact_details`; [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`

---

<a id="e-misc-549"></a>

### E-MISC-549 · Currency of party receivable and advance accounts

`validation` · trigger `validate` · applies to Customer, Supplier · confidence high

For each company row, the receivable (Customer) or payable (Supplier) account and the advance account must each be in the party `default_currency` or the company default currency, and both accounts must share one currency.

**Refused when**

- Refused when the receivable or payable account has another currency.
- Refused when the advance account has another currency.
- Refused when the two accounts differ in currency.

**Evidence** [transaction_base.py L363–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L363-L424) `TransactionBase.validate_currency_for_receivable_payable_and_advance_account`

---

<a id="e-misc-550"></a>

### E-MISC-550 · Context for fetching item details on the server

`integration` · trigger `called-by:process_item_selection and item update` · applies to transaction documents · confidence high

The item row and document are turned into a pricing context (quantity defaulting to 1, stock update only on invoices, POS profile only for POS), and the parties and price list named are authorised before the details are fetched.

**Evidence** [transaction_base.py L426–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L426-L482) `TransactionBase.fetch_item_details`

---

<a id="e-misc-551"></a>

### E-MISC-551 · Server side item selection

`automation` · trigger `api:run_doc_method process_item_selection, form and mapping code` · applies to transaction documents · confidence high

For the row with the given index in a table field, nothing happens without an item code. A reset first clears unit, weight, barcode, pricing rules and any mapped discount. Item details are fetched and copied; except for Request for Quotation, rate and discounts, taxes, free items, internal transfer rate, unit conversion and totals follow.

**Evidence** [transaction_base.py L484–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L484-L522) `TransactionBase.process_item_selection`; [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`

---

<a id="e-misc-552"></a>

### E-MISC-552 · Selecting the row and copying details

`validation` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

The table name must be a child table of the document. Only detail values for which the row has an attribute are copied. Dropping a mapped discount zeroes it and clears the header discount when no mapped discount remains.

**Refused when**

- Refused when the named table is not a child table.

**Evidence** [transaction_base.py L524–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L524-L534) `TransactionBase.get_selected_item_row`; [accounts_controller.py L3640–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3640-L3646) `AccountsController.drop_mapped_discount`; [transaction_base.py L531–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L531-L534) `TransactionBase.set_fetched_values`

---

<a id="e-misc-553"></a>

### E-MISC-553 · Valuation rate for internal transfers on item selection

`calculation` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

For an internal customer or supplier with `fetch_valuation_rate_for_internal_transaction` on, the rate is the incoming rate times the conversion factor; a delivery to an internal customer asks with a negative quantity. Purchase receipts and invoices use `from_warehouse`, orders use the transaction date and time.

**Formula**

rate = incoming rate x conversion_factor

**Evidence** [transaction_base.py L536–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L536-L580) `TransactionBase.handle_internal_parties`

---

<a id="e-misc-554"></a>

### E-MISC-554 · Tax rows from the item tax template

`defaulting` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

With `add_taxes_from_item_tax_template` on, each tax account of the item template that is applicable and not yet in the taxes table gets an On Net Total row with rate 0.

**Evidence** [transaction_base.py L582–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L582-L598) `TransactionBase.add_taxes_from_item_template`

---

<a id="e-misc-555"></a>

### E-MISC-555 · Discounted price list rate

`calculation` · trigger `called-by:handle_internal_parties` · applies to transaction documents · confidence high

When not an internal valuation case and the row has both a price list rate and a discount percentage, the rate is the discounted price list rate at rate precision.

**Formula**

rate = price_list_rate x (1 - discount_percentage / 100)

**Evidence** [transaction_base.py L600–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L600-L605) `TransactionBase.set_rate_based_on_price_list`

---

<a id="e-misc-556"></a>

### E-MISC-556 · Adding free items from pricing rules

`automation` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

Each free item updates the existing free row with the same item and pricing rules, or adds one. Its accounting dimensions, expense and income account are then copied from the first row of the table.

**Evidence** [transaction_base.py L607–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L607-L612) `TransactionBase.copy_from_first_row`; [transaction_base.py L614–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L614-L636) `TransactionBase.add_free_item`

---

<a id="e-misc-557"></a>

### E-MISC-557 · Stock quantity and weight after item selection

`calculation` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

For rows with `stock_qty`, it is quantity times conversion factor; except on Material Request the row weight and document net weight are recomputed and the shipping rule applied. Unless a flag suppresses price fetching, the price list is then reapplied where the document has one and the rate per stock unit is set.

**Formula**

stock_uom_rate = rate / conversion_factor

**Evidence** [transaction_base.py L638–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L638-L656) `TransactionBase.conversion_factor`; [transaction_base.py L694–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L694-L696) `TransactionBase.calculate_net_weight`; [transaction_base.py L658–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L658-L660) `TransactionBase.calculate_stock_uom_rate`

---

<a id="e-misc-558"></a>

### E-MISC-558 · Margin and discount on item selection

`calculation` · trigger `called-by:process_item_selection` · applies to transaction documents · confidence high

The base is the blanket order rate times the conversion factor when the row has one, else the price list rate. A Percentage margin is applied on it, any other margin value is added flat. A discount percentage sets the discount amount, which is subtracted from the rate with margin.

**Formula**

rate = rate_with_margin - discount_amount

**Evidence** [transaction_base.py L662–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L662-L692) `TransactionBase.set_item_rate_and_discounts`; [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`

---

<a id="e-misc-559"></a>

### E-MISC-559 · Price list reapplication after item selection

`calculation` · trigger `called-by:conversion_factor` · applies to transaction documents · confidence medium

Material Request is skipped, and nothing happens unless the selected row itself carries a selling or buying price list; only then are all rows repriced from the header price list, customer or supplier, currency and dates.

**Porting notes**

- Item rows normally have no price list field, so this repricing appears never to run here.

**Evidence** [transaction_base.py L698–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L698-L746) `TransactionBase._apply_price_list`

---

<a id="e-misc-560"></a>

### E-MISC-560 · Deleting calendar events of a record

`state` · trigger `called-by:on_trash and cancel` · applies to Employee, Department, Maintenance Schedule · confidence high

Every Event that lists the record as a participant is deleted without the usual deletion checks.

**Evidence** [transaction_base.py L749–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L749-L767) `delete_events`

---

<a id="e-misc-561"></a>

### E-MISC-561 · Disabled and whole number units

`validation` · trigger `validate` · applies to documents with units of measure · confidence high

Using a disabled unit of measure is refused. The units flagged `must_be_whole_number` among those used are looked up and cached.

**Refused when**

- Refused when a unit used is disabled.

**Evidence** [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-misc-562"></a>

### E-MISC-562 · Whole quantities for whole number units

`validation` · trigger `validate` · applies to documents with units of measure · confidence high

In the given child table, or all children, rows whose unit field is a whole number unit must have whole values in each listed quantity field.

**Evidence** [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L52–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L52-L56) `TransactionBase.validate_uom_is_integer`

---

<a id="e-misc-563"></a>

### E-MISC-563 · Whole quantities judged by the item stock unit

`validation` · trigger `validate` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

The unit is taken from the Item stock unit of each row, after an optional row filter; disabled units are refused and whole number units require whole quantities.

**Evidence** [transaction_base.py L798–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L798-L822) `validate_item_stock_uom_is_integer`

---

<a id="e-misc-564"></a>

### E-MISC-564 · Fractional quantity refusal

`validation` · trigger `called-by:unit checks` · applies to documents with units of measure · confidence high

An empty or zero quantity passes. Otherwise the quantity rounded to field precision must equal its integer part.

**Refused when**

- Refused when the quantity is fractional for a whole number unit.

**Evidence** [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`

---

<a id="e-misc-565"></a>

### E-MISC-565 · Banking page access

`permission` · trigger `website route /banking` · applies to banking web app · confidence high

A guest is told to log in and redirected to the login page with the address to return to, and a website user is refused; only desk users continue.

**Refused when**

- Refused for website users.

**Evidence** [banking.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L35-L42) `validate_desk_user`

---

<a id="e-misc-566"></a>

### E-MISC-566 · Banking page boot data

`integration` · trigger `website route /banking` · applies to banking web app · confidence high

The page gets the session boot data with script tags removed, a security token, build version, application name from website settings, else system settings, else ERPNext, text direction and language.

**Refused when**

- Boot data cannot be built: the session boot failure is raised.

**Evidence** [banking.py L17–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L17-L32) `get_context`; [banking.py L57–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L57-L69) `get_boot`; [banking.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L13-L14) `<module>`

---

<a id="e-misc-567"></a>

### E-MISC-567 · Developer boot data for the banking app

`permission` · trigger `api:erpnext.www.banking.get_context_for_dev` · applies to banking web app · confidence high

The guest POST method works only in developer mode and then applies the same desk user check.

**Refused when**

- Refused outside developer mode.

**Evidence** [banking.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L45-L54) `get_context_for_dev`

---

<a id="e-misc-568"></a>

### E-MISC-568 · Public booking page and settings

`permission` · trigger `website page /book_appointment and its methods` · applies to Appointment, Appointment Booking Settings · confidence high

When `enable_appointment_portal` is off, the page and all booking methods redirect to a disabled notice. Guests may read the advance booking days, appointment duration, success redirect address and the list of time zones.

**Settings**

- Appointment Booking Settings `enable_appointment_portal`.

**Refused when**

- Booking portal disabled: the request is redirected to a notice.

**Evidence** [index.py L17–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L17-L31) `handle_appointment_booking_disabled`; [index.py L35–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L35-L50) `get_appointment_settings`; [index.py L47–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L47-L50) `get_timezones`

---

<a id="e-misc-569"></a>

### E-MISC-569 · Listing appointment slots

`report` · trigger `api:erpnext.www.book_appointment.index.get_appointment_slots` · applies to Appointment, Appointment Booking Settings · confidence high

The guest method, limited to 60 calls per 60 seconds, converts the requested day in the guest time zone to system time, builds slots from the availability of those weekdays and returns each in guest time with its availability, keeping only slots on the requested guest date.

**Evidence** [index.py L53–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L53-L75) `get_appointment_slots`; [index.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L91-L93) `get_appointment_slots`; [index.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L11-L11) `<module>`; [index.py L153–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L153-L158) `filter_timeslots`

---

<a id="e-misc-570"></a>

### E-MISC-570 · Slot generation from weekly availability

`calculation` · trigger `called-by:get_appointment_slots` · applies to Appointment, Appointment Booking Settings · confidence high

Availability rows for the weekday of the start or end of the range are used, on the matching date. Consecutive slots of `appointment_duration` minutes are cut from `from_time` while a whole one fits before `to_time`.

**Evidence** [index.py L96–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L96-L110) `get_available_slots_between`; [index.py L205–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L205-L223) `_get_records`; [index.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L12-L12) `<module>`

---

<a id="e-misc-571"></a>

### E-MISC-571 · When a slot is available

`calculation` · trigger `called-by:get_appointment_slots` · applies to Appointment, Appointment Booking Settings · confidence high

A slot on a full day holiday of the booking holiday list (judged by the system date) is unavailable; half day holidays do not block. Otherwise it is available when it has capacity and is not in the past.

**Evidence** [index.py L76–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L76-L90) `get_appointment_slots`; [index.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L200-L202) `_is_holiday`

---

<a id="e-misc-572"></a>

### E-MISC-572 · Slot capacity against booked appointments

`calculation` · trigger `called-by:get_appointment_slots` · applies to Appointment, Appointment Booking Settings · confidence high

With `number_of_agents` 0 capacity is unlimited. Otherwise appointments starting less than one duration before or after the slot are counted, ignoring Closed and Unverified ones, and the count must be below the number of agents.

**Evidence** [index.py L177–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L177-L197) `is_slot_available`; [appointment.py L551–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L551-L561) `get_booked_slot_times`; [index.py L177–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L177-L184) `get_booked_slot_times_for`

---

<a id="e-misc-573"></a>

### E-MISC-573 · Time zone and date input checks

`validation` · trigger `booking methods` · applies to Appointment, Appointment Booking Settings · confidence high

An unknown time zone and a date or time not in year-month-day and hour:minute:second form are refused. Conversion assumes the naive value is in the source zone.

**Refused when**

- Refused for an unknown time zone.
- Refused for an unreadable date or time.

**Evidence** [index.py L139–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L139-L150) `validate_timezone`; [index.py L161–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L161-L174) `convert_to_guest_timezone`; [index.py L146–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L146-L150) `parse_datetime`; [index.py L169–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L169-L174) `convert_to_system_timezone`

---

<a id="e-misc-574"></a>

### E-MISC-574 · Creating a booking from the portal

`state` · trigger `api:erpnext.www.book_appointment.index.create_appointment` · applies to Appointment, Appointment Booking Settings · confidence high

The guest POST method, limited to 5 calls per 300 seconds, converts the chosen time to system time and inserts an Appointment flagged `created_through_portal` with name, phone, Skype, notes and email, ignoring permissions; all other checks are those of the Appointment itself.

**Evidence** [index.py L113–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L113-L135) `create_appointment`

---

<a id="e-misc-575"></a>

### E-MISC-575 · Verification link: states that end early

`validation` · trigger `website page /book_appointment/verify` · applies to Appointment, Appointment Booking Settings · confidence high

Without a key or with a key whose hash matches no appointment verification fails. A Closed appointment reports failure, an Open one reports it is already verified.

**Evidence** [index.py L9–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L9-L34) `get_context`

---

<a id="e-misc-576"></a>

### E-MISC-576 · Verifying a booking from the emailed link

`state` · trigger `website page /book_appointment/verify` · applies to Appointment, Appointment Booking Settings · confidence high

The link expires the configured number of minutes after creation, and a passed appointment time also fails. Otherwise the email is marked verified, the status becomes Open and the change is committed even on a GET; a validation refusal is shown as the message.

**Settings**

- Appointment Booking Settings `verification_link_expiry_duration` (minutes).

**Evidence** [index.py L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L36-L57) `get_context`; [index.py L60–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L60-L64) `verify_appointment`; [appointment.py L462–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L462-L464) `get_verification_link_expiry`

---

<a id="e-misc-577"></a>

### E-MISC-577 · Certification page for signed-in members

`report` · trigger `website page payment_setup_certification` · applies to Certified Consultant, Certification Application · confidence medium

A signed-in user sees the certifications of paid applications with their email, latest end date first; guests see nothing.

**Open questions**

- The referenced document types belong to another application and may be absent.

**Evidence** [payment_setup_certification.py L6–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.py#L6-L24) `get_context`; [payment_setup_certification.py L12–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.py#L12-L24) `get_all_certifications_of_a_member`

---

<a id="e-misc-578"></a>

### E-MISC-578 · Support home: favourite articles

`report` · trigger `website page /support` · applies to Help Article, Support Settings · confidence high

Up to 6 published Help Articles with the most page views are shown, filled up to 6 with the newest published ones. Descriptions are plain text cut at 120 characters with an ellipsis. Greeting texts come from Support Settings.

**Evidence** [index.py L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L4-L29) `get_context`; [index.py L32–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L32-L52) `get_favorite_articles_by_page_view`; [index.py L55–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L55-L68) `get_favorite_articles`

---

<a id="e-misc-579"></a>

### E-MISC-579 · Support home: articles by category

`report` · trigger `website page /support` · applies to Help Article, Support Settings · confidence high

For each Help Category the 5 newest published articles are listed; empty categories are skipped.

**Evidence** [index.py L71–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L71-L88) `get_help_article_list`

---
