---
title: "E-MISC: rules 494 to 613"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 5 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-494"></a>

### E-MISC-494 · Rename Tool access checks

`permission` · trigger `api:upload` · applies to Rename Tool · confidence high

The user needs write permission on the Rename Tool and on the chosen type, which must exist, allow renaming and not belong to the Core module. The deprecated listing method get_doctypes (rule [E-MISC-493](/kb/rules/e-misc-4/#e-misc-493)) returns the types that pass the same renaming and module filter, ordered by name.

**Refused when**

- Refused without write permission on the tool.
- Refused when the type is missing or cannot be renamed.
- Refused without write permission on the type.

**Evidence** [rename_tool.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L66-L74) `validate_access`; [rename_tool.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L33-L41) `get_doctypes`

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

Each queued batch is passed to the framework bulk rename. A row is processed only when it has at least two columns and both the old and the new name are filled; a third column equal to 1 or true asks for a merge. Each successful rename is committed on its own and each failed one is rolled back and reported as a failure line; a search index rebuild is queued afterwards. The Rename Tool keeps the lines that start with the translated failure prefix and, when there are any, creates an Alert notification for the session user, without permission checks, stating the number of failed rows, the number of rows in the batch and the document type, with the escaped lines as content. Successful rows produce no notification.

**Refused when**

- The framework refuses a batch that has no rows.
- The framework refuses a batch of more than 500 rows.

**Evidence** [rename_tool.py L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L77-L83) `rename_rows`; [rename_tool.py L86–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L86-L98) `notify_failed_rows`; [rename_doc.py L692–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L692-L729) `bulk_rename`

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

A video of a provider other than YouTube only needs a valid web address. For a YouTube video with a filled URL, the video id is read from the URL (rule [E-MISC-503](/kb/rules/e-misc-5/#e-misc-503)) and stored, and then, when tracking is enabled, the statistics are fetched. The id extraction refuses a URL that is not text and a URL from which no id can be read, so such a video cannot be saved.

**Refused when**

- Refused when the URL of a YouTube video is not text.
- Refused when no YouTube video id can be read from the URL.

**Evidence** [video.py L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L42-L49) `Video.validate`; [video.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L59-L61) `Video.set_video_id`; [video.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L82-L83) `is_tracking_enabled`; [video.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L126-L138) `get_id_from_url`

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

For a YouTube video with tracking on, the statistics of the video id are requested with the `api_key` of Video Settings, and the like, view, dislike and comment counts of the first returned item are copied to the video as received. Any failure while requesting or copying, including an empty result, is logged against the video and the save continues with the earlier values.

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

The URL is trimmed, and https is assumed when it contains no scheme. The host must equal youtube.com, youtu.be or youtube-nocookie.com or be a subdomain of one of them. For a youtu.be host the id is the first non-empty path segment. Otherwise, when there are at least two segments and the first is embed, shorts, live or v, the id is the second segment; in all other cases it is the `v` query parameter. The id is accepted only when it is exactly 11 letters, digits, underscores or hyphens, and in every other case there is no id.

**Evidence** [video.py L141–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L141-L155) `parse_youtube_video_id`; [video.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L14-L16) `<module>`

---

<a id="e-misc-504"></a>

### E-MISC-504 · Hourly statistics update

`automation` · trigger `scheduler:hourly_maintenance` · applies to Video · confidence high

The hourly job does nothing unless YouTube tracking is enabled and an update is due. Otherwise it runs the batch refresh (rule [E-MISC-506](/kb/rules/e-misc-5/#e-misc-506)) and then stores the current time in `last_youtube_update`, also when the refresh logged API errors for some or all batches.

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

`integration` · trigger `api:erpnext.utilities.doctype.video.video.batch_update_youtube_data and called-by:update_youtube_data` · applies to Video · confidence high

The refresh requires write permission on Video Settings, also when the hourly job calls it. It reads every Video whose provider is YouTube and whose video id is filled. When there are more than 50 they are processed in consecutive batches of 50, otherwise in a single batch, which may be empty; the ids of a batch are joined with commas into one request.

**Refused when**

- Refused without write permission on Video Settings.

**Evidence** [video.py L158–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L158-L160) `batch_update_youtube_data`; [video.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L192-L206) `batch_update_youtube_data`; [video.py L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L174-L178) `batch_update_youtube_data.prepare_and_set_data`; [video.py L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L116-L122) `get_formatted_ids`; [video.py L86–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L86-L93) `update_youtube_data`

---

<a id="e-misc-507"></a>

### E-MISC-507 · Writing fetched statistics

`state` · trigger `called-by:batch refresh` · applies to Video · confidence high

The statistics of a batch are requested with the stored `api_key`. An error in the request itself is logged and the batch is skipped; an error while setting up the API client is outside that guard and stops the refresh. For each returned item, every Video with that video id, whatever its provider, has its like, view, dislike and comment counts overwritten with whole numbers, a missing count becoming 0. Videos for which nothing is returned keep their values.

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

`defaulting` · trigger `called-by:ProformaInvoice.get_email_content` · applies to Proforma Invoice · confidence high

When no Email Template name is configured, the default subject and message supplied by the caller are returned. Otherwise the subject and the response body of the template are each rendered with the caller context under restricted globals. For a Proforma Invoice the template name is the `proforma_email_template` of Selling Settings, the context holds the invoice as `doc`, and the default subject and message name the invoice.

**Settings**

- Selling Settings `proforma_email_template` chooses the template; empty means the built-in default text.

**Evidence** [email_template.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/email_template.py#L4-L16) `get_email_subject_and_message`; [proforma_invoice.py L179–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L179-L185) `ProformaInvoice.get_email_content`

---

<a id="e-misc-512"></a>

### E-MISC-512 · Naming by series: field settings

`naming` · trigger `called-by:Selling, Buying and Stock Settings save` · applies to Customer, Supplier, Item · confidence high

When the settings record is saved with naming by series chosen, the series field of the type is shown and its mandatory flag is set as the caller asks: mandatory for Customer and Supplier, not mandatory for Item. Every existing record with an empty series is then given the first non-empty series option of the type, directly in the table; when no option exists the value written is empty, and the guard for a missing series does not come into play. Only when the caller asks to hide the manual name field, which is the default and is kept for Item but switched off for Customer and Supplier, is that field made optional and hidden.

**Settings**

- Selling Settings `cust_master_name` equal to Naming Series for Customer.
- Buying Settings `supp_master_name` equal to Naming Series for Supplier.
- Stock Settings `item_naming_by` equal to Naming Series for Item.

**Evidence** [naming.py L9–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L33) `set_by_naming_series`; [stock_settings.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L92-L98) `StockSettings.validate`; [selling_settings.py L98–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L98-L103) `SellingSettings.validate`; [buying_settings.py L59–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L59-L64) `BuyingSettings.validate`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`

---

<a id="e-misc-513"></a>

### E-MISC-513 · Naming without series: field settings

`naming` · trigger `called-by:settings save` · applies to Customer, Supplier, Item · confidence high

When naming by series is not chosen, the series field is made optional and hidden. When the caller also asks to handle the manual name field, which only the Item call does, that field is shown and made mandatory, and every existing record with an empty value in it is filled with the record name directly in the table. The Customer and Supplier calls switch this off, so for them only the series field changes.

**Evidence** [naming.py L34–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L34-L48) `set_by_naming_series`; [stock_settings.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L92-L98) `StockSettings.validate`; [selling_settings.py L98–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L98-L103) `SellingSettings.validate`; [buying_settings.py L59–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L59-L64) `BuyingSettings.validate`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-524"></a>

### E-MISC-524 · Finding records linked to a party

`calculation` · trigger `called-by:import and export` · applies to Customer, Supplier, Contact, Address · confidence high

Matching looks for a record linked to the party whose given fields equal the values. Export reads linked records the user may read, oldest first, one row per party and record even when linked twice.

**Evidence** [party_import_provider.py L197–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L197-L206) `_find_linked`; [party_import_provider.py L209–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/party_import_provider.py#L209-L234) `_linked_records`

**Audit** round 3 (after the re-read): faithful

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

A web price is looked up only when a price list is given. The Item Price rows of that list for the item are read, and when there are none and the item is a variant, the rows of its template. The first row returned in the default list order is used, without filtering by unit, validity dates, customer or currency. When there is no price list or no row, the result is empty, which the subscription plan rate turns into 0; otherwise that caller multiplies the resulting rate by its proration factor.

**Edge cases**

- With several Item Price rows the one used is not determined by the business fields.

**Evidence** [product.py L10–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L10-L27) `get_price`; [subscription_plan.py L53–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L53-L70) `get_plan_rate`

---

<a id="e-misc-528"></a>

### E-MISC-528 · Pricing rules applied to the web price

`calculation` · trigger `called-by:get_price` · applies to Item Price, Subscription Plan · confidence high

The first price is run through pricing rules as a selling Quotation line with quantity and stock quantity equal to the given quantity, conversion rate 1, the currency of the price list, and the customer only when the party is a Customer. The rate becomes the rate returned by the rule, or the list rate when the rule returns none. A Percentage margin multiplies it by (1 + margin / 100) and an Amount margin is added. A Discount Percentage rule then multiplies it by (1 - percent / 100), and a Discount Amount rule subtracts the amount. No explicit precision is applied.

**Formula**

base = rule rate or list rate; with margin: base x (1 + m / 100) or base + m; then x (1 - d / 100) or - discount amount

**Evidence** [product.py L28–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L28-L49) `get_price`; [product.py L51–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L51-L70) `get_price`

---

<a id="e-misc-529"></a>

### E-MISC-529 · Formatted price information

`report` · trigger `called-by:get_price` · applies to Item Price, Subscription Plan · confidence high

The result carries the formatted rate and, when it differs from the list rate, the formatted list rate. A rule for Rate or Discount Amount adds the formatted reduction from the list rate when it is positive, and a Discount Percentage rule adds the percentage and its text rounded to a whole number. The currency symbol of the currency, or the currency code when it has none, is added unless the default `hide_currency_symbol` is set, in which case it is blank. The price in the sales unit is the rate times the conversion factor of the item sales unit, or 1 when the item has no such row. After these computations an empty rate becomes 0, an empty currency becomes blank and an empty formatted price blanks both formatted prices.

**Evidence** [product.py L61–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L61-L92) `get_price`; [product.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L93-L115) `get_price`

---

<a id="e-misc-530"></a>

### E-MISC-530 · Items matching variant attributes

`calculation` · trigger `called-by:find_variant` · applies to Item · confidence high

For each attribute, a single value is treated as a list of one, and an attribute with an empty list is ignored. The items that have a variant attribute row with any of the given values are collected, limited to variants of the template when a template is given. The result is the set of items present for every attribute, in no particular order. Disabled items are not filtered out, and the variant finder removes the variant being edited from the result.

**Edge cases**

- With no usable attribute at all the intersection has no input and raises an error.

**Evidence** [product.py L118–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L118-L174) `get_item_codes_by_attributes`; [item_variant.py L342–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L342-L344) `find_variant`

---

<a id="e-misc-531"></a>

### E-MISC-531 · User permissions in query builder reports

`permission` · trigger `called-by:pick list lookup for a customer and Production Plan open Sales Order query` · applies to Pick List, Sales Order · confidence high

The query conditions are the framework user-permission conditions on the fields of the document type itself plus one exclusion per child table that has a restricted link field. For a child table, a document is left out when at least one of its rows of that table (matched by parent, parent type and table field) holds a refused link value. Without any user permission of the session user, no child exclusion is added. The pick list lookup applies this to Pick List and Sales Order, and the production plan query to Sales Order.

**Evidence** [query.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L4-L12) `get_user_permission_conditions_qb`; [query.py L15–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L15-L39) `get_child_user_permission_conditions_qb`; [pick_list.py L2576–2578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2576-L2578) `get_pick_list_query`; [production_plan.py L3238–3239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3238-L3239) `sales_order_query`

---

<a id="e-misc-532"></a>

### E-MISC-532 · Which child links are refused

`permission` · trigger `called-by:get_child_user_permission_conditions_qb` · applies to child tables · confidence high

Each link field of the child type that is not marked to ignore user permissions is restricted when the user has allowed records of the target type that are unscoped or scoped to the parent document type; without such records the field imposes nothing. An empty value is read as blank. With strict user permissions a value outside the allowed records, blank included, is refused; without it a blank value is accepted and only a filled value outside the allowed records is refused.

**Settings**

- System Settings `apply_strict_user_permissions`.

**Evidence** [query.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L42-L55) `get_refused_link_conditions`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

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

Nothing is returned unless YouTube tracking is enabled and filters are passed. A from date later than the to date is refused when both are given. Videos that have a view count are listed with publish date, title, duration and the view, like, dislike and comment counts, ordered by views from highest to lowest, keeping only publish dates on or after the from date and on or before the to date when those are given.

**Refused when**

- The report is refused when both dates are given and the from date is later than the to date.

**Evidence** [youtube_interactions.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L12-L21) `execute`; [youtube_interactions.py L36–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L36-L58) `get_data`; [youtube_interactions.py L24–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L24-L33) `get_columns`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-misc-535"></a>

### E-MISC-535 · YouTube report chart and total

`report` · trigger `report:YouTube Interactions` · applies to YouTube Interactions · confidence high

A stacked bar chart shows likes and views per video title, and the summary gives the total views with missing values counted as 0.

**Evidence** [youtube_interactions.py L61–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.py#L61-L88) `get_chart_summary_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-536"></a>

### E-MISC-536 · Terms attachments copied after saving

`automation` · trigger `on_change during insert or save` · applies to transaction documents · confidence high

Only during an actual insert or save, not a direct database write, and only when `tc_name` changed and the Terms and Conditions has `copy_attachments_to_transaction`, each of its files not yet attached to the document by URL is attached as a copy sharing the stored file.

**Edge cases**

- A source file without a URL is not copied.

**Evidence** [transaction_base.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L29-L35) `TransactionBase.on_change`; [transaction_base.py L58–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L58-L106) `TransactionBase.copy_terms_and_conditions_attachments`

---

<a id="e-misc-537"></a>

### E-MISC-537 · Posting date and time of stock and invoice documents

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt, Asset Capitalization · confidence high

During data import or restore, a document with a posting date keeps it (`set_posting_time` is forced on). Without that flag, posting date and time are overwritten with the current moment. With it, an unreadable posting time is refused.

**Refused when**

- Refused when the posting time cannot be read.

**Edge cases**

- With `set_posting_time` on and an empty posting time, nothing is checked or filled here.

**Evidence** [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`

---

<a id="e-misc-538"></a>

### E-MISC-538 · Consistency with the previous document

`validation` · trigger `validate_with_previous_doc` · applies to transaction documents · confidence high

Only rows of the table named after the document (doctype plus Item) are read. For each configured source type, the row fields (child source) or the document fields (header source) are compared, with the configured operator, against the stored source named by the rows. A reference that does not exist or a failed comparison is refused; blank source values are not compared, and returns skip `conversion_factor` and `uom`.

**Refused when**

- Refused when a referred record does not exist.
- Refused when two rows use the same source row and that is not allowed.
- Refused when a compared value does not satisfy the configured operator.

**Evidence** [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`; [document.py L2016–2046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2016-L2046) `Document.validate_value`

---

<a id="e-misc-539"></a>

### E-MISC-539 · Reading source values for comparison

`calculation` · trigger `called-by:validate_with_previous_doc` · applies to transaction documents · confidence high

The referred records are read by name, without permission filtering, with the compared fields. For header sources each distinct referred name is compared once; for child sources each row is compared with its source row.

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

**Edge cases**

- A linked source row that no longer exists is not handled here and makes the check fail with a program error.

**Evidence** [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`

---

<a id="e-misc-541"></a>

### E-MISC-541 · Which documents compare rates with which source

`validation` · trigger `validate` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Sales Order compares with Quotation; Sales Invoice with Sales Order and Delivery Note; Delivery Note with Sales Order and Sales Invoice; Purchase Order with Supplier Quotation; Purchase Invoice with Purchase Order and Purchase Receipt; Purchase Receipt with Purchase Order. Invoices, delivery notes and receipts skip the check for returns.

**Settings**

- Selling Settings `maintain_same_sales_rate` and Buying Settings `maintain_same_rate` switch the check on.

**Evidence** [sales_order.py L540–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L540-L542) `SalesOrder.validate_maintain_same_rate`; [delivery_note.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L405-L411) `DeliveryNote.validate_with_previous_doc`; [purchase_order.py L314–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L314-L318) `PurchaseOrder.validate_maintain_same_rate`; [purchase_invoice.py L613–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L613-L617) `PurchaseInvoice.validate_with_previous_doc`; [purchase_receipt.py L361–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L361-L364) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L170–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L173) `TransactionBase.validate_rate_with_reference_doc`; [sales_invoice.py L1295–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1295-L1300) `SalesInvoice.validate_with_previous_doc`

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

**Open questions**

- No document in this package tree sets `prev_link_mapper` and no caller of the method was found.

**Evidence** [transaction_base.py L239–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L239-L252) `TransactionBase.get_link_filters`

---

<a id="e-misc-544"></a>

### E-MISC-544 · Clearing a header default that rows contradict

`defaulting` · trigger `validate` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt, Material Request, Stock Entry, Subcontracting Order, Subcontracting Receipt · confidence high

After any copy of a changed default, the header default field is emptied when the item rows hold more than one distinct value. Drop-ship rows (`delivered_by_supplier`) are ignored for `set_warehouse`.

**Conditions**

- Stock Entry does not apply this to its warehouses when the purpose is Manufacture.

**Evidence** [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [stock_entry.py L450–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L450-L454) `StockEntry.validate`

---

<a id="e-misc-545"></a>

### E-MISC-545 · Copying a changed header default to saved rows

`defaulting` · trigger `validate on update` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt, Material Request, Stock Entry, Subcontracting Order, Subcontracting Receipt · confidence high

When a header default changed to a value since the last save and none of the saved rows was changed in the same update, the value is copied to those rows (also packed items for `set_warehouse`, never drop-ship rows), and write permission is checked again. New rows are not touched.

**Refused when**

- Refused when the user lacks write permission on the document after the copy.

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

**Conditions**

- Readability of the default address and rendering of the address are checked against permissions unless the document ignores permissions.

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

When the document is for an internal customer (`is_internal_customer`) or internal supplier (`is_internal_supplier`) and `fetch_valuation_rate_for_internal_transaction` is on, the selected row's rate is taken from the incoming rate instead of the price list. The rate is asked for the stock quantity (`qty` times `conversion_factor`). The quantity is negative only for an internal customer on a document that is not a return (`is_return`); a return, and an internal supplier who is not also an internal customer, ask with the quantity's own sign. Purchase Receipt and Purchase Invoice use the row's `from_warehouse`, other documents its `warehouse`. Purchase Order and Sales Order ask at the transaction date and time; other documents ask at the posting date and time and also pass `serial_no`, `batch_no` and `allow_zero_valuation_rate`. The row rate is the returned incoming rate times `conversion_factor`; when the condition does not hold, the price list rate logic applies.

**Conditions**

- An item is selected on a row that has an `item_code`, and the document is not a Request for Quotation.

**Settings**

- Accounts Settings `fetch_valuation_rate_for_internal_transaction` switches this behaviour on.

**Formula**

stock quantity = qty x conversion_factor; rate = incoming rate x conversion_factor

**Evidence** [transaction_base.py L536–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L536-L580) `TransactionBase.handle_internal_parties`; [transaction_base.py L489–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L489-L522) `TransactionBase.process_item_selection`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

**Edge cases**

- This runs after the margin and discount step, so for such a row the rate computed with margin or a flat discount amount is overwritten.

**Formula**

rate = price_list_rate x (1 - discount_percentage / 100)

**Evidence** [transaction_base.py L600–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L600-L605) `TransactionBase.set_rate_based_on_price_list`; [transaction_base.py L517–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L517-L522) `TransactionBase.process_item_selection`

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

The base is the blanket order rate times the conversion factor on a Sales Order, Quotation or Purchase Order row that has one, else the price list rate. A Percentage margin is applied on it, any other margin amount is added flat. A discount percentage sets the discount amount; a discount amount is subtracted from the rate with margin. The company currency rate with margin uses the document conversion rate.

**Formula**

rate = rate_with_margin - discount_amount

**Evidence** [transaction_base.py L662–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L662-L692) `TransactionBase.set_item_rate_and_discounts`; [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`; [blanket_order_pricing.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L16) `<module>`

---

<a id="e-misc-559"></a>

### E-MISC-559 · Price list reapplication after item selection

`calculation` · trigger `called-by:conversion_factor` · applies to transaction documents · confidence medium

Material Request is skipped, and nothing happens unless the selected row itself carries a selling or buying price list; only then are all rows repriced from the header price list, customer or supplier, currency and dates.

**Edge cases**

- The guard flag `in_apply_price_list` is set and never cleared here, so a second repricing on the same document object does nothing.

**Porting notes**

- Item rows normally have no price list field, so this repricing appears never to run here.

**Evidence** [transaction_base.py L698–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L698-L746) `TransactionBase._apply_price_list`

---

<a id="e-misc-560"></a>

### E-MISC-560 · Deleting calendar events of a record

`state` · trigger `called-by:on_trash and cancel` · applies to Employee, Department, Maintenance Schedule · confidence high

Every Event that lists the record as a participant is deleted without the usual deletion checks.

**Edge cases**

- The whole Event is deleted even when it has other participants.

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-566"></a>

### E-MISC-566 · Banking page boot data

`integration` · trigger `website route /banking` · applies to banking web app · confidence high

The page gets the session boot data with script tags removed, a security token, build version, application name from website settings, else system settings, else ERPNext, text direction and language. In developer mode only, a guest POST method returns the boot data and text direction after the same desk user check.

**Refused when**

- Boot data cannot be built: the session boot failure is raised.
- Refused outside developer mode.

**Evidence** [banking.py L17–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L17-L32) `get_context`; [banking.py L57–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L57-L69) `get_boot`; [banking.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L13-L14) `<module>`; [banking.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/banking.py#L45-L54) `get_context_for_dev`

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

An unknown time zone and a date or time not in year-month-day and hour:minute:second form are refused. Conversion assumes the naive value is in the source zone. The slot listing and booking creation both check the zone and parse the input; creation stores the chosen time converted to system time without zone information.

**Refused when**

- Refused for an unknown time zone.
- Refused for an unreadable date or time.

**Evidence** [index.py L139–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L139-L150) `validate_timezone`; [index.py L161–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L161-L174) `convert_to_guest_timezone`; [index.py L146–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L146-L150) `parse_datetime`; [index.py L169–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L169-L174) `convert_to_system_timezone`; [index.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L116-L124) `create_appointment`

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

The link expires the configured number of minutes after creation, and a passed appointment time also fails. Otherwise the email is marked verified, the status becomes Open and the change is committed even on a GET; a validation refusal is shown as the message. The Appointment is saved ignoring permissions, so a Guest who holds the link needs no rights on the record.

**Settings**

- Appointment Booking Settings `verification_link_expiry_duration` (minutes).

**Evidence** [index.py L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L36-L57) `get_context`; [index.py L60–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L60-L64) `verify_appointment`; [appointment.py L462–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L462-L464) `get_verification_link_expiry`

---

<a id="e-misc-577"></a>

### E-MISC-577 · Certification history and renewal page

`report` · trigger `website page payment_setup_certification` · applies to Certified Consultant, Certification Application · confidence medium

A signed-in user sees the certifications of paid applications with their email, latest end date first. The option to start a new certification (rupee or dollar, each with its own application form; the price is fixed text on the page) appears when there is none, when the latest has ended, or when it ends within 30 days. Guests are told to sign up and log in.

**Open questions**

- The referenced document types belong to another application and may be absent.

**Evidence** [payment_setup_certification.py L6–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.py#L6-L24) `get_context`; [payment_setup_certification.py L12–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.py#L12-L24) `get_all_certifications_of_a_member`; [payment_setup_certification.html L6–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.html#L6-L25) `<module>`; [payment_setup_certification.html L71–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/payment_setup_certification.html#L71-L80) `<module>`

---

<a id="e-misc-578"></a>

### E-MISC-578 · Support home: favourite articles

`report` · trigger `website page /support` · applies to Help Article, Support Settings · confidence high

Up to 6 published Help Articles with the most page views are shown, filled up to 6 with the newest published ones. Descriptions are plain text cut at 120 characters with an ellipsis. Greeting texts come from Support Settings. The support home page is marked as not cached (`no_cache`).

**Evidence** [index.py L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L4-L29) `get_context`; [index.py L32–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L32-L52) `get_favorite_articles_by_page_view`; [index.py L55–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L55-L68) `get_favorite_articles`

---

<a id="e-misc-579"></a>

### E-MISC-579 · Support home: articles by category

`report` · trigger `website page /support` · applies to Help Article, Support Settings · confidence high

For each Help Category the 5 newest published articles are listed; empty categories are skipped.

**Evidence** [index.py L71–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/support/index.py#L71-L88) `get_help_article_list`

---

<a id="e-misc-580"></a>

### E-MISC-580 · Import Supplier Invoice: no role permissions declared

`permission` · trigger `client` · applies to Import Supplier Invoice · confidence high

The definition of `Import Supplier Invoice` declares an empty permission table (`permissions`), so it grants no role any right on these records. Access has to come from the administrator or from permissions configured on the installation.

**Porting notes**

- A re-implementation has to decide explicitly who may run the import.

**Evidence** [import_supplier_invoice.json L96–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.json#L96-L108) `<module>`; [import_supplier_invoice.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L24-L25) `ImportSupplierInvoice`

---

<a id="e-misc-581"></a>

### E-MISC-581 · Update Items dialog: item choices per document type

`validation` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The item picker of the Update Items dialog searches through `item_query` with a filter chosen by document type. Sales Order and Quotation offer sales items (`is_sales_item`); a subcontracted Sales Order additionally requires a non-stock item (`is_stock_item` 0). Supplier Quotation offers purchase items (`is_purchase_item`). A Purchase Order offers purchase items; when it is subcontracted it offers only non-stock purchase items, except on the old subcontracting flow (`is_old_subcontracting_flow`), where it offers items flagged `is_sub_contracted_item`.

**Evidence** [utils.js L840–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L840-L867) `<module>`

---

<a id="e-misc-582"></a>

### E-MISC-582 · Get items from source documents: mapping call

`automation` · trigger `client` · applies to all transactions · confidence high

Mapping posts the whole current document to `map_docs` with the caller's mapping method, the list of source names and any extra arguments, with the screen frozen. When the call succeeds, the returned document replaces the local one, the form is marked unsaved and redrawn; when it fails the form is not updated.

**Evidence** [utils.js L1168–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1168-L1188) `<module>`

---

<a id="e-misc-583"></a>

### E-MISC-583 · When a barcode scan opens the per-scan dialog

`state` · trigger `client` · applies to all transactions · confidence high

A transaction form sets the scanner's `has_items` flag on each refresh: it is true only when the item table has rows and the first row has both a non-zero quantity and an item code. The scanner clears it when it adds a new row. While it is true, and no quantity prompt is configured, a scan opens the per-scan dialog instead of adding 1.

**Evidence** [transaction.js L675–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L675-L675) `<module>`; [transaction.js L698–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L698-L701) `<module>`; [barcode_scanner.js L127–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L127-L136) `<module>`; [barcode_scanner.js L188–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L188-L198) `<module>`

---

<a id="e-misc-584"></a>

### E-MISC-584 · Barcode scan dialog: update the row and split the remainder

`calculation` · trigger `client` · applies to all transactions · confidence high

On Update in the per-scan dialog, the row receives the item code, a quantity equal to the scanned quantity and `has_item_scanned` 1, so later scans do not match it. Then the dialog's batch and barcode are written and its serial numbers are appended to the row's serial field. When the quantity to scan exceeds the scanned quantity, a new row takes the remainder: it copies every field of the old row except `name`, `idx`, `batch_no`, `barcode`, `received_qty`, `serial_no` and `has_item_scanned`; its `stock_qty` is the remainder times `conversion_factor` when the quantity field is `qty` and the row type has `stock_qty`; and the item change handler runs on it.

**Conditions**

- A new row is added only when the remainder is greater than 0

**Porting notes**

- The dialog path never completes the promise that the scan sequence waits on, so the later steps of that sequence (including resetting the scanner flags and the success sound) do not run; a port should complete the sequence after the dialog closes

**Formula**

remaining_qty = qty - scanned_qty; stock_qty = remaining_qty * conversion_factor

**Evidence** [barcode_scanner.js L202–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L202-L233) `<module>`; [barcode_scanner.js L357–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L357-L401) `<module>`; [barcode_scanner.js L144–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L144-L157) `<module>`; [barcode_scanner.js L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L194-L196) `<module>`

---

<a id="e-misc-585"></a>

### E-MISC-585 · Barcode scanner defaults and caller options

`defaulting` · trigger `client` · applies to all transactions · confidence high

Each scanner instance takes field names from the caller with these defaults: scan field `scan_barcode`, row fields `barcode`, `serial_no`, `batch_no`, `uom`, `qty` and `warehouse`, and item table `items`. The caller may also name a maximum-quantity field (`max_qty_field`), demand reference fields (default none), forbid new rows (`dont_allow_new_row`), ask for typed quantities (`prompt_qty`), name success and failure sounds and replace the scan API (default `erpnext.stock.utils.scan_barcode`). Whether warehouse scanning is supported depends on the document type having `last_scanned_warehouse`.

**Evidence** [barcode_scanner.js L2–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L2-L46) `<module>`

---

<a id="e-misc-586"></a>

### E-MISC-586 · Typing a barcode into an item row

`defaulting` · trigger `client` · applies to all transactions · confidence high

When the `barcode` of an item row changes and the change did not come from the barcode scanner, the barcode is looked up and the row gets the returned `item_code` with `qty` 1. A change made by the scanner is ignored so the quantity it computed is kept.

**Evidence** [transaction.js L688–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L688-L696) `<module>`; [utils.js L1493–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1493-L1496) `<module>`

---

<a id="e-misc-587"></a>

### E-MISC-587 · POS payment dialog: clicking the change field

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence low

Every input with the class `form-control` in the payment dialog runs the same selection step as a payment mode and then applies the value. If the change amount input carries that class, clicking it while `outstanding_amount` is positive and the field reads as zero first fills it with outstanding divided by `conversion_rate`, and the click then writes the field value into `change_amount`.

**Conditions**

- The change amount input has the class `form-control`

**Open questions**

- The dialog template that decides which inputs carry the clickable class was not found under sources.

**Formula**

change_amount = round(outstanding_amount / conversion_rate, precision)

**Evidence** [payments.js L90–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L90-L107) `<module>`; [payments.js L127–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L127-L153) `<module>`; [payments.js L219–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L219-L225) `<module>`; [payments.js L121–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/payment/payments.js#L121-L132) `<module>`

---

<a id="e-misc-588"></a>

### E-MISC-588 · Timesheet Start or Resume Timer button chooses the row

`automation` · trigger `client` · applies to Timesheet · confidence high

On a draft timesheet the form offers a timer button, labelled Resume Timer when some row has a `from_time` not later than now and is not `completed`, else Start Timer. Pressing it walks the rows in order and opens one timer: a row with an activity type but no `from_time` gets the current system time as `from_time`, the timesheet is saved and the timer starts from 0; a row that started in the past and is not completed resumes with the elapsed seconds since `from_time`. If no row qualifies, the timer opens without a row.

**Evidence** [timesheet.js L62–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L62-L103) `<module>`; [timer.js L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L3-L3) `<module>`

---

<a id="e-misc-589"></a>

### E-MISC-589 · Party overview: company list and empty state

`report` · trigger `client` · applies to Customer, Supplier · confidence high

The tab first asks the server method `get_<party type>_companies` for the companies in which the party has activity. If the saved or default company is not in the returned list, the first returned company is selected, without saving it as the new choice. Then the overview and balances are loaded and the recent list is refreshed. With no company returned, the header and body are hidden and a No activity state is shown, offering a New button for each of the party's starter documents that the user may create and the form can make. The starter documents are Quotation and Sales Order for a customer, and Request for Quotation and Purchase Order for a supplier.

**Steps**

1. Request the company list for the party
2. Ignore the answer if the form has since moved to another party or a newer request was made
3. With an empty list show the empty state and stop
4. Otherwise fill the company control, pick the company, load the data and refresh the list

**Evidence** [party_overview.js L144–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L144-L172) `<module>`; [party_overview.js L228–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L228-L249) `<module>`; [customer_overview.js L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L37-L40) `<module>`; [supplier_overview.js L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L37-L40) `<module>`

---

<a id="e-misc-590"></a>

### E-MISC-590 · Party overview: overview and balance requests

`report` · trigger `client` · applies to Customer, Supplier · confidence high

The overview request sends the party, company and `period` to `get_<party type>_overview`. The balance request sends the party and company, with no period, to `get_customer_receivables` or `get_supplier_payables`, and is made only with the accounting read permissions. An empty answer is treated as not available, a failed call as an error, and only the answer to the latest request of each kind is applied. The display currency is the `currency` returned by whichever answer carried data last.

**Conditions**

- The company list has arrived and a company is selected

**Edge cases**

- While loading, panels show placeholders. A not-available answer shows Not available. An error, or an error entry in the answer for that panel's section, shows the panel's error text.

**Evidence** [party_overview.js L188–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L188-L226) `<module>`; [party_overview.js L440–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L440-L458) `<module>`; [customer_overview.js L30–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L30-L30) `<module>`; [supplier_overview.js L30–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L30-L30) `<module>`

---

<a id="e-misc-591"></a>

### E-MISC-591 · Party overview: money formats, period label, trend and ageing panels

`calculation` · trigger `client` · applies to Customer, Supplier · confidence high

Card amounts and chart values use 0 decimals. Short amounts are shortened from the absolute value, using Indian grouping when the currency's number format contains `,##,`, with the minus sign and currency symbol put back in front. The header shows the returned period range as from and to dates, leaving the year off the from date when both fall in the same year. The trend section is hidden when the user lacks the accounting permissions or the trend has no chart to draw; while reloading, an existing chart stays visible and is marked busy. The ageing panel is removed when the total of the ageing data is not above 0; otherwise it shows horizontal bars of the buckets and a note on the overdue amount, or Nothing overdue when that is not above 0.

**Formula**

short amount = sign(value) + currency symbol + shorten(|value|)

**Evidence** [party_overview.js L251–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L251-L272) `<module>`; [party_overview.js L298–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L298-L342) `<module>`; [party_overview.js L383–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L383-L411) `<module>`

---

<a id="e-misc-592"></a>

### E-MISC-592 · Party overview: links to ledger report and reconciliation

`report` · trigger `client` · applies to Customer, Supplier, Payment Reconciliation · confidence high

The ledger link and the balance cards open the Accounts Receivable report for a customer, or Accounts Payable for a supplier, filtered by party type, party and the selected company. The reconciliation action opens the `Payment Reconciliation` form with the same three values preset.

**Evidence** [party_overview.js L574–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_overview.js#L574-L589) `<module>`; [customer_overview.js L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L31-L31) `<module>`; [supplier_overview.js L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L31-L31) `<module>`

---

<a id="e-misc-593"></a>

### E-MISC-593 · Party overview: advances card and reconciliation offer

`report` · trigger `client` · applies to Customer, Supplier, Payment Reconciliation · confidence high

The Advances card (customer) or Advances Paid card (supplier) is decided in this order. A missing value means it is not available with the user's permissions. A zero value shows that there are no unapplied payments. With no unpaid invoices or bills, the balance is described as a credit balance (customer) or debit balance (supplier) with nothing to apply it to. Without write permission on `Payment Reconciliation`, the card states that the amount is not applied to the unpaid count. Otherwise it offers reconciliation, and clicking it opens `Payment Reconciliation`; in the other cases clicking opens the ledger report.

**Edge cases**

- When the value is unavailable, the customer card still opens the ledger report on click, but the supplier card has no click action.

**Evidence** [customer_overview.js L91–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L91-L109) `<module>`; [supplier_overview.js L96–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L96-L109) `<module>`

---

<a id="e-misc-594"></a>

### E-MISC-594 · Customer overview: monthly sales trend and receivables ageing note

`report` · trigger `client` · applies to Customer, Sales Invoice · confidence high

The Monthly Sales Trend is an area chart of the returned monthly points, labelled as net of returns, and is drawn only if at least one point is non-zero. Its notes show the average when it is non-zero and, when `has_mtd` is set, that the last month is month to date. The receivables ageing panel groups unpaid invoices by due date, and its note states the overdue amount and `overdue_pct` rounded to 1 decimal as a share of unpaid invoices. Charts are cleared and hidden when the user lacks accounting permission or balances are not available.

**Evidence** [customer_overview.js L118–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L118-L150) `<module>`; [customer_overview.js L348–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/customer_overview.js#L348-L360) `<module>`

---

<a id="e-misc-595"></a>

### E-MISC-595 · Supplier overview: purchases versus payments chart

`calculation` · trigger `client` · applies to Supplier, Purchase Invoice · confidence high

The chart shows monthly purchased and paid amounts as bars and is drawn only if at least one month has a non-zero amount. When total purchased is above 0, a note states paid of invoiced in short amounts and the paid percentage rounded to a whole number; otherwise there is no note.

**Formula**

percent paid = round(paid / purchased * 100)

**Evidence** [supplier_overview.js L111–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L111-L140) `<module>`

---

<a id="e-misc-596"></a>

### E-MISC-596 · Supplier overview: payables ageing and delivery performance panels

`report` · trigger `client` · applies to Supplier, Purchase Order, Supplier Scorecard · confidence high

The payables ageing panel is placed first and is shown only with accounting permission and available balances; its note states the overdue amount and `overdue_pct` to 1 decimal as a share of unpaid bills. The delivery performance panel is omitted when the answer's `delivery` is null and removed when it has no order lines. Its subtitle gives the number of purchase orders covered, and it draws a donut of lines On time, Received late and Overdue. When the answer names a scorecard, a link opens the Supplier Scorecard of this supplier.

**Evidence** [supplier_overview.js L142–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L142-L197) `<module>`

---

<a id="e-misc-597"></a>

### E-MISC-597 · Supplier overview: pipeline cards

`report` · trigger `client` · applies to Supplier, Supplier Quotation, Purchase Order · confidence high

Open Supplier Quotations appears if the user may read that type; its list shows submitted quotations of this supplier and company in Submitted or Partially Ordered status, and its caption adds the number expiring this week. With read permission on Purchase Order, three cards appear: Pending Receipt (caption with the next due date), Pending Billing (orders received but not billed) and Overdue Deliveries (caption with the age in days of the oldest late one). Each of these opens exactly the order names the server returned in `orders`. A note warns of overlap when there are orders pending receipt and also orders pending billing or overdue.

**Evidence** [supplier_overview.js L199–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L199-L262) `<module>`

---

<a id="e-misc-598"></a>

### E-MISC-598 · Party items tab: restriction list display

`report` · trigger `client` · applies to Customer, Supplier, Party Specific Item · confidence high

The restriction list takes `get_party_specific_items` for the party type and party, 10 per page, and offers search only when there are more rules than one page holds. Each rule shows its value linked to the item, item group or brand (an item rule shows the item name with the code as tooltip), its type, and the number of items covered. A rule whose row carries a `party` is inherited and is marked with a badge naming the source party type and party.

**Edge cases**

- The covers cell is blank when the count is missing and reads No items when it is 0; item rules always read 1 item when the count is non-zero.

**Evidence** [party_items.js L54–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L54-L127) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-599"></a>

### E-MISC-599 · Financial statement load: period fill and switching between statements

`report` · trigger `client` · applies to GL Entry, Fiscal Year · confidence high

When a statement report loads and either period date is empty, both `period_start_date` and `period_end_date` are filled from the year start and end dates of the current fiscal year, if one is found. A Financial Statements menu opens the Balance Sheet, Profit and Loss Statement or Cash Flow report carrying company, filter mode, period dates, fiscal years, periodicity, cost centres and projects. Balance Sheet and Profit and Loss also carry the presentation currency; Cash Flow does not. The finance book is not carried.

**Evidence** [financial_statements.js L332–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L332-L399) `<module>`

---

<a id="e-misc-600"></a>

### E-MISC-600 · Financial statement growth and margin views

`calculation` · trigger `client` · applies to GL Entry, Financial Report Template · confidence high

In the Growth or Margin view selected by `selected_view`, qualifying cells show server-supplied percentages. Without a report template, Growth applies from column index 3 and Margin from column index 2, and Growth never applies to the first column of a dimension. With a template, only period columns listed in the row's segment `period_keys` qualify, never the account column, and Growth skips the first period key. A missing value shows NA. A growth value that is an empty string shows nothing; in the `total` column it is shown as is, otherwise with a plus sign when 0 or more, a percent sign, and red below 0 or green otherwise. A margin value shows with a percent sign, red below 0 or green otherwise.

**Evidence** [financial_statements.js L41–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L41-L70) `<module>`; [financial_statements.js L222–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L222-L250) `<module>`

---

<a id="e-misc-601"></a>

### E-MISC-601 · Setup wizard: financial year table by country

`defaulting` · trigger `client` · applies to Fiscal Year · confidence high

The start and end (month-day) of the financial year by country are: Afghanistan 12-21 to 12-20; Australia, Bangladesh, Egypt, Kenya, Malaysia and Pakistan 07-01 to 06-30; Costa Rica 10-01 to 09-30; Ethiopia 07-08 to 07-07; Hong Kong, India, Myanmar, New Zealand, Singapore and United Kingdom 04-01 to 03-31; Iran 06-23 to 06-22; Nepal 07-16 to 07-15; South Africa 03-01 to 02-28.

**Edge cases**

- The South Africa end date is fixed at 02-28, including in leap years.

**Evidence** [setup_wizard.js L360–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L360-L382) `<module>`

---

<a id="e-misc-602"></a>

### E-MISC-602 · Legacy stock grid valuation: issues and serial rates

`calculation` · trigger `client` · applies to Stock Ledger Entry, Serial No · confidence high

For an entry with `qty` of 0 or less, the FIFO layers are always consumed oldest first, a partly used layer keeping its remainder. The value removed is then chosen by case: a serialised entry removes the sum of its serial numbers' rates; with FIFO it removes the cost of the consumed layers; otherwise it removes quantity at the average rate. The average rate is 0 when the balance quantity is 0 at 2 decimals. If the resulting quantity would be below 0 at 2 decimals, the average method removes the whole balance value instead. Serial numbers are one per line, trimmed and matched without regard to case against the `incoming_rate` of each `Serial No`; unknown ones count as 0.

**Edge cases**

- If the FIFO layers hold less than the issued quantity, the uncovered part is valued at 0.

**Formula**

average rate = balance value / balance quantity; value change = average rate * qty, or minus the balance value when balance quantity + qty &lt; 0

**Evidence** [stock_grid_report.js L41–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L41-L64) `<module>`; [stock_grid_report.js L65–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L65-L94) `<module>`; [stock_grid_report.js L96–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_grid_report.js#L96-L120) `<module>`

---

<a id="e-misc-603"></a>

### E-MISC-603 · Legacy stock analytics grid: cumulative balances and group totals

`calculation` · trigger `client` · applies to Item, Item Group · confidence high

Values are reset on every refresh. Then, for each non-group item that passes the brand filter, each visible period column becomes opening plus all movements up to that period. The item's opening and period values are added into every ancestor item group. Items excluded by the brand filter are neither accumulated nor added to groups.

**Open questions**

- No script in the repository was found that instantiates this grid, so it appears unused.

**Formula**

balance of period n = opening + sum of movements in periods 1 to n

**Evidence** [stock_analytics.js L120–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L120-L152) `<module>`; [stock_analytics.js L207–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_analytics.js#L207-L232) `<module>`

---

<a id="e-misc-604"></a>

### E-MISC-604 · BOM designer tree: row actions and menu

`state` · trigger `client` · applies to BOM Creator · confidence high

In the editable tree each included part row offers add, remove and a More menu, and the finished good row offers add and a More menu. Expand All and Collapse All are listed for the finished good and for any included part that has children or uses an existing BOM, and apply to that node and every such group below it. A part using an existing BOM lists Change and Remove Existing BOM; otherwise a node with an item that is not excluded lists Get Items from BOM, and a part also lists Include Existing BOM. A node with an item lists the image action.

**Conditions**

- The view is editable; a read-only tree has no action column.

**Edge cases**

- The More button is hidden when a node has no menu entries.
- The add button of a part that uses an existing BOM is disabled and says the materials come from that BOM.
- An item cell shows a Map Item button when editable; a read-only tree shows the item code or a Not Mapped badge.

**Evidence** [bom_tree.js L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L103-L116) `<module>`; [bom_tree.js L151–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L151-L165) `<module>`; [bom_tree.js L312–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L312-L347) `<module>`; [bom_tree.js L401–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L401-L414) `<module>`; [bom_tree.js L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L92-L92) `<module>`; [bom_tree.js L462–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/bom_tree.js#L462-L470) `<module>`; [link_field.js L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/link_field.js#L1-L7) `<module>`

---

<a id="e-misc-605"></a>

### E-MISC-605 · BOM designer view: loading the design model

`integration` · trigger `client` · applies to BOM Creator · confidence high

When `design_file` is a STEP file, the view creates a 3D viewer in the model pane, attaches the placement tools and loads the file while showing a loading message. On success the message is removed, the cached answers about which nodes have geometry are cleared and the view is redrawn. On failure the pane shows the error text and the rest of the designer stays usable.

**Evidence** [design_view.js L31–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L31-L45) `<module>`; [design_view.js L93–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L93-L111) `<module>`

---

<a id="e-misc-606"></a>

### E-MISC-606 · BOM operations editor: step outputs and reuse in later steps

`state` · trigger `client` · applies to BOM Creator · confidence high

The last operation of a BOM (or the raw material card when there are no operations) has an output row for the finished good or sub-assembly, with its quantity read-only at the BOM quantity. Only when semi-finished goods are tracked (`track_semi_finished_goods`) does every other operation also have an output row: an item or design part, with a quantity equal to `output_quantity` (blank or 0 as 1) times the BOM quantity, rounded to the `qty` precision. That output and quantity can be changed only while the view is editable and are plain text otherwise. Also only with tracking, and while the view is editable, a later step offers one button per earlier step whose output it does not yet consume, which adds a material with `from_operation_id`. Between two cards a note says the upper output is used in a later step when tracking is on and some material consumes it; in every other case it only says that the next step follows.

**Edge cases**

- The same earlier output can be consumed by several later steps, but only once by each.
- The item shown for the last operation is always the BOM node's item; for other steps it is the item of the linked part, else `output_item`.

**Evidence** [operations_editor.js L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L96-L98) `<module>`; [operations_editor.js L198–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L198-L222) `<module>`; [operations_editor.js L224–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L224-L306) `<module>`; [operations_editor.js L31–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L31-L41) `<module>`; [operations_editor.js L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/operations_editor.js#L95-L95) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-misc-607"></a>

### E-MISC-607 · 3D viewer: capturing a picture of parts

`calculation` · trigger `client` · applies to BOM Creator · confidence high

An item picture of a part that has its own `model_file` is rendered from the meshes of that model. Otherwise it is rendered from the model meshes matched to the part, or from all meshes when there is no part (the finished good). For a part that is not expandable only the first matching mesh is drawn, so further occurrences of that part are not shown. The chosen meshes are drawn alone, in their original colours, on a white 512 by 512 image with the camera fitted to their bounding box. The drawn area, meaning pixels whose darkest colour channel is not above 245, is then scaled so that its longer side fills the image less a 0.1 margin on each side and is centred; an image with nothing drawn is used as rendered.

**Edge cases**

- With no meshes to draw, no picture is produced.

**Open questions**

- The image saving step does not check for a missing picture before uploading it.

**Formula**

scale = size * (1 - 2 * 0.1) / max(drawn width, drawn height)

**Evidence** [model_viewer.js L61–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L61-L91) `<module>`; [model_viewer.js L178–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/model_viewer.js#L178-L219) `<module>`; [design_view.js L456–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L456-L458) `<module>`; [design_view.js L444–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/design_view.js#L444-L454) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-misc-608"></a>

### E-MISC-608 · 3D placement: storing, showing and editing placed models

`data-model` · trigger `client` · applies to BOM Creator · confidence high

Each part keeps its placements in `placements` as a JSON list of `position` and `quaternion` (identity when missing). The viewer draws one outlined copy of the part's model per entry, for every part that has a `model_file` and is not excluded by itself or an ancestor. Selecting a placed copy highlights its part and, while the view is editable, shows handles and a toolbar with Move, Rotate, Remove and Done; the end of a drag overwrites that entry and Remove deletes it. Every change marks the document unsaved.

**Conditions**

- Placed copies are drawn only once the viewer has loaded meshes of the design model.

**Edge cases**

- In a read-only view, clicking a placed copy only highlights the part.
- The toolbar labels the selection with its number out of the part's `qty`.

**Evidence** [placement_panel.js L16–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L16-L40) `<module>`; [placement_panel.js L63–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L63-L103) `<module>`; [placement_panel.js L105–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L105-L119) `<module>`; [placement_panel.js L151–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_panel.js#L151-L154) `<module>`; [placement_layer.js L64–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_layer.js#L64-L80) `<module>`; [placement_layer.js L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bom_creator/placement_layer.js#L96-L98) `<module>`

---

<a id="e-misc-609"></a>

### E-MISC-609 · Country and record events wired to documents

`automation` · trigger `validate, on_submit, on_cancel, on_trash, after_rename` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Company, Address · confidence high

Submitting and cancelling a Sales Invoice run the Italy handlers. Deleting a Sales Invoice or a Payment Entry runs the regional deletion permission check. Validating a Purchase Invoice runs the United Arab Emirates reverse-charge total update and return check. Renaming a Company renames its VAT settings, and validating an Address sets the Italian state code.

**Edge cases**

- The country condition, if any, is applied inside each handler.

**Evidence** [hooks.py L473–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L498) `<module>`

---

<a id="e-misc-610"></a>

### E-MISC-610 · User, communication, contact and lead events

`automation` · trigger `validate, after_insert, on_update, on_trash` · applies to User, Communication, Event, Contact, Lead, Contact Us Settings, Email Unsubscribe, Integration Request · confidence high

A new User updates its contact; User validation checks the employee role and User updates set the default portal role. A Communication update runs the service level agreement, issue first response time and issue reopening handlers, and a new one is linked to prospects and refreshes modification times; a new Event is linked to prospects. Contacts validate lead phone numbers, link earlier call logs on update and update issues on deletion, and Lead updates link call logs too. Updating Contact Us Settings disables opportunity creation when the form is disabled, a new Email Unsubscribe unsubscribes the campaign recipient and Integration Requests validate the payment.

**Evidence** [hooks.py L451–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L451-L472) `<module>`; [hooks.py L499–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L499-L512) `<module>`

---

<a id="e-misc-611"></a>

### E-MISC-611 · Scheduled jobs: daily maintenance

`automation` · trigger `scheduler:daily_maintenance` · applies to all transactions · confidence high

The daily maintenance jobs: auto-close issues and opportunities; update invoice statuses; create fiscal years; mark tasks overdue; update maintenance status of serial numbers, assets and asset maintenance logs; refresh supplier scorecards; cache companies' monthly sales history; post asset GL entries and depreciation; update contract status, project sales billing figures, service level agreement status and email campaign status; send project status emails, campaign emails, statements of account and email digests; run quality reviews; expire quotations and supplier quotations; revalue exchange rates (daily setting); run ledger health checks; reorder items; create subscription processing; update latest prices in all BOMs; and open leads and opportunities that have an event that day.

**Edge cases**

- Each job applies its own settings and conditions, described with that job.

**Evidence** [hooks.py L569–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L599) `<module>`

---

<a id="e-misc-612"></a>

### E-MISC-612 · Scheduled jobs: weekly and monthly

`automation` · trigger `scheduler:weekly and monthly_long` · applies to all transactions · confidence high

Weekly jobs create the weekly exchange rate revaluation and audit stock ledger entries. Long monthly jobs process deferred accounting and create the monthly exchange rate revaluation. The daily, daily long and hourly long lists and the job scheduled at 00:45 are empty.

**Evidence** [hooks.py L543–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L543-L550) `<module>`; [hooks.py L556–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L556-L568) `<module>`; [hooks.py L600–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L600-L608) `<module>`

---

<a id="e-misc-613"></a>

### E-MISC-613 · Document types that carry accounting dimensions

`data-model` · trigger `feature configuration` · applies to all transactions · confidence high

Accounting dimension fields are declared for these document types and rows: GL Entry, Payment Ledger Entry, Account Closing Balance; Sales, Purchase and POS Invoice with their items; Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Supplier Quotation, Subcontracting Order and Subcontracting Receipt with their items; Material Request Item and Request for Quotation Item; Payment Entry and Payment Entry Deduction; Journal Entry Account and Journal Entry Template Account; Stock Entry and Stock Entry Detail; Stock Reconciliation; Asset, Asset Value Adjustment, Asset Repair, Asset Capitalization, Asset Movement Item and Asset Depreciation Schedule; Budget, Shipping Rule, Landed Cost Item, Landed Cost Taxes and Charges, Loyalty Program, POS Profile, Opening Invoice Creation Tool and its item, Subscription, Subscription Plan, Payment Reconciliation and its allocation, Payment Request, Sales Taxes and Charges, Purchase Taxes and Charges and Advance Taxes and Charges.

**Edge cases**

- The Material Request, Request for Quotation and Journal Entry headers are not in the list.

**Evidence** [hooks.py L645–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L645-L700) `<module>`

---
