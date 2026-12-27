---
title: "E-MISC: rules 244 to 372"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 3 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-244"></a>

### E-MISC-244 · Default common code must belong to its list

`validation` · trigger `validate` · applies to Code List · confidence high

When a Code List names a `default_common_code`, that Common Code must have this list as its `code_list`; otherwise saving is refused. An empty default is accepted.

**Refused when**

- Saving is refused when the default code belongs to another Code List.

**Evidence** [code_list.py L35–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L35-L47) `CodeList.validate_default_common_code`; [code_list.py L35–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L35-L36) `CodeList.validate`

**Tests cited** `TestCodeList.test_default_common_code_must_belong_to_the_list`

---

<a id="e-misc-245"></a>

### E-MISC-245 · Deleting a code list deletes its codes

`state` · trigger `on_trash` · applies to Code List, Common Code · confidence high

Deleting a Code List first clears its `default_common_code` directly in the database and then deletes every Common Code whose `code_list` is this list, one document at a time.

**Evidence** [code_list.py L49–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L49-L62) `CodeList.__delete_linked_docs`; [code_list.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L49-L50) `CodeList.on_trash`

**Tests cited** `TestCodeList.test_bulk_delete_removes_the_codes_of_the_list`

---

<a id="e-misc-246"></a>

### E-MISC-246 · Code list methods for codes and names

`integration` · trigger `called-by:CodeList methods` · applies to Code List · confidence high

A Code List document exposes three lookups: the common codes of a record, the record names mapped to a code, and the default code. The default code is the `common_code` value of the linked `default_common_code`, or nothing when none is set.

**Evidence** [code_list.py L64–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L64-L78) `CodeList.get_default_code`; [code_list.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L64-L66) `CodeList.get_codes_for`; [code_list.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L68-L70) `CodeList.get_docnames_for`

---

<a id="e-misc-247"></a>

### E-MISC-247 · Code list header fields from a genericode file

`defaulting` · trigger `called-by:import_genericode_content` · applies to Code List · confidence high

Importing a genericode file fills the Code List from its identification block: `title` from ShortName, `version` from Version and `canonical_uri` from CanonicalUri are required. `description` comes from LongName, `publisher` from the agency short name or else its long name, `publisher_id` from the agency identifier and `url` from LocationUri; absent optional elements leave the value empty. Title, description and publisher are HTML escaped.

**Refused when**

- The import is refused when a required element (ShortName, Version or CanonicalUri) is absent.

**Evidence** [code_list.py L80–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L80-L93) `CodeList.from_genericode`; [code_list.py L96–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L96-L105) `get_required_text`

**Tests cited** `TestCodeListImport.test_import_genericode_refuses_files_without_required_elements`

---

<a id="e-misc-248"></a>

### E-MISC-248 · Required genericode elements

`validation` · trigger `called-by:from_genericode and import_genericode_content` · applies to Code List · confidence high

A required element is looked up by path; when the element is absent the upload is refused with a parsing error that names it. An element that exists but has no text is accepted and yields an empty value.

**Refused when**

- Refused when the required element is missing from the file.

**Evidence** [code_list.py L96–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L96-L105) `get_required_text`

---

<a id="e-misc-249"></a>

### E-MISC-249 · Resolving a code list reference

`calculation` · trigger `called-by:get_codes_for, get_docnames_for, get_default_code` · applies to Code List · confidence high

A reference is first tried as a Code List name; an existing name wins, which lets a caller ask for a specific version. Otherwise it is treated as a canonical URI and the latest version among the lists with that `canonical_uri` is chosen. Versions are compared piece by piece with digit runs read as numbers, so 10 sorts after 3 and ISO dates sort chronologically. With no match nothing is returned. The answer is cached for the request.

**Edge cases**

- Mixing integer and date versions under one canonical URI makes the date win.

**Evidence** [code_list.py L116–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L116-L139) `resolve_code_list`; [code_list.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L108-L113) `_version_key`

**Tests cited** `TestCodeList.test_canonical_uri_resolves_to_latest_version`, `TestCodeList.test_name_takes_precedence_over_canonical_uri`, `TestCodeList.test_version_key_orders_integers_and_iso_dates`

---

<a id="e-misc-250"></a>

### E-MISC-250 · Common codes mapped to a record

`report` · trigger `called-by:get_codes_for` · applies to Common Code · confidence high

For a code list reference, a document type and a document name, the result is the distinct `common_code` values of the Common Codes of that list whose linked documents (`Dynamic Link` rows) include the record, ordered by code. An unresolved list or no match gives an empty result. No permission check is applied.

**Evidence** [code_list.py L142–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L142-L167) `get_codes_for`

**Tests cited** `TestCodeList.test_lookups_are_empty_for_unknown_code_list`

---

<a id="e-misc-251"></a>

### E-MISC-251 · Records mapped to a common code

`report` · trigger `called-by:get_docnames_for` · applies to Common Code · confidence high

For a code list reference, a document type and a code, the result is the distinct `link_name` values of that document type linked to the Common Code of that list, ordered by the position `idx` of the link row. An unresolved list or no match gives an empty result. No permission check is applied.

**Evidence** [code_list.py L170–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L170-L195) `get_docnames_for`

**Tests cited** `TestCodeList.test_lookups_are_empty_for_unknown_code_list`

---

<a id="e-misc-252"></a>

### E-MISC-252 · Default code of a code list reference

`defaulting` · trigger `called-by:get_default_code` · applies to Code List · confidence high

The default code of a list reference is the `common_code` of the Common Code named in `default_common_code` of the resolved list. Nothing is returned when the reference does not resolve or no default is set.

**Evidence** [code_list.py L198–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L198-L207) `get_default_code`

**Tests cited** `TestCodeList.test_default_code_follows_latest_version`

---

<a id="e-misc-254"></a>

### E-MISC-254 · Sources accepted for an uploaded genericode file

`validation` · trigger `called-by:import_genericode` · applies to File · confidence high

Directly uploaded bytes with a file name are used first. Otherwise a file address must be supplied and must be local: it may have no scheme and no host and its path must start with /files/ or /private/files/. The File record for that address is loaded, read permission on it is checked and its raw bytes are used.

**Refused when**

- Refused when neither file content nor a file address is supplied.
- Refused when the address is not a local file address.
- Refused when the user may not read the File record.

**Evidence** [code_list_import.py L71–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L71-L86) `get_uploaded_genericode_file`; [code_list_import.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L89-L94) `is_local_file_url`; [code_list_import.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L13-L15) `<module>`

**Tests cited** `TestCodeListImport.test_import_genericode_rejects_remote_file_url`, `TestCodeListImport.test_import_genericode_rejects_file_scheme_url`

---

<a id="e-misc-255"></a>

### E-MISC-255 · Importing a code list from a trusted URL

`integration` · trigger `called-by:import_genericode_from_url` · applies to Code List · confidence high

Backend code may import a list from a URL. The content is downloaded with a timeout of 15 seconds and an HTTP error status raises. The file name is the last path segment of the URL or genericode.xml. The routine performs no permission or address check of its own and is not exposed to clients; no caller was found in the application.

**Evidence** [code_list_import.py L54–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L54-L68) `import_genericode_from_url`; [code_list_import.py L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L97-L102) `fetch_genericode_from_url`; [code_list_import.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L13-L15) `<module>`

**Tests cited** `TestCodeListImport.test_import_genericode_from_trusted_url`, `TestCodeListImport.test_import_genericode_from_trusted_url_propagates_fetch_errors`

---

<a id="e-misc-256"></a>

### E-MISC-256 · Creating or updating a code list from file content

`state` · trigger `called-by:import_genericode and import_genericode_from_url` · applies to Code List, File · confidence high

The file must contain a CanonicalVersionUri, which is the name of the list. The target is the name passed by the caller, else that URI. An existing record of that name must be named exactly by the URI, otherwise the import is refused; a missing record is created with the URI as its name. The header fields are filled and the list saved with normal checks. The file is then attached privately to the list under a sanitised name without leading dots (genericode.xml when nothing is left). The reply carries the list name and title, the File, the columns, example values and filterable columns.

**Refused when**

- Refused when the existing target list is not the one described by the file.

**Porting notes**

- When a new list name is supplied that differs from the URI, the new record still takes the URI as its name.

**Evidence** [code_list_import.py L105–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L105-L147) `import_genericode_content`; [code_list_import.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L13-L15) `<module>`

**Tests cited** `TestCodeListImport.test_import_genericode_from_uploaded_file_returns_metadata`, `TestCodeListImport.test_uploaded_file_is_saved_under_a_plain_name`

---

<a id="e-misc-257"></a>

### E-MISC-257 · Safe XML parsing of genericode files

`integration` · trigger `called-by:genericode import` · applies to Code List, Common Code · confidence high

Genericode content is parsed with entity resolution, DTD loading and network access all switched off, and blank text removed.

**Evidence** [code_list_import.py L150–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L150-L157) `parse_genericode_content`

---

<a id="e-misc-259"></a>

### E-MISC-259 · Columns and example values offered for import

`calculation` · trigger `called-by:import_genericode_content` · applies to Code List · confidence medium

The columns offered are the Column identifiers declared in the file followed by any undeclared identifier found in row values, HTML escaped. For each column up to three example values are taken from the first 3 rows. A column is offered as a filter when it has at most 5 distinct values, including none. Values without a SimpleValue element are skipped.

**Edge cases**

- The example values of each column are collected without placeholders for rows that lack a value, so the values at the same position in different columns can come from different rows of the file.

**Porting notes**

- Example values are keyed by the unescaped column identifier while the column list holds escaped ones, so an identifier containing characters that escaping changes would fail.

**Evidence** [code_list_import.py L188–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L188-L228) `get_genericode_columns_and_examples`

---

<a id="e-misc-260"></a>

### E-MISC-260 · One common code per record within a list

`validation` · trigger `validate` · applies to Common Code · confidence high

For each linked document in `applies_to`, no other Common Code of the same `code_list` may be linked to the same document type and name; if one exists, saving is refused and the existing code is named. The same document may be linked to codes of different lists.

**Refused when**

- Saving is refused when another code of the list is already linked to the record.

**Evidence** [common_code.py L37–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L37-L59) `CommonCode.validate_distinct_references`; [common_code.py L34–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L34-L35) `CommonCode.validate`

---

<a id="e-misc-261"></a>

### E-MISC-261 · Filling a common code from a file row

`defaulting` · trigger `called-by:import_genericode` · applies to Common Code · confidence high

The code value is the SimpleValue of the chosen code column. When a title column is mapped, `title` is its value, or the code itself when the row has no such value; without a title column the title is left as it is. The description is filled the same way from the description column and becomes empty when the row has no value. The XML of the whole row is stored in `additional_data`.

**Evidence** [common_code.py L61–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L61-L82) `CommonCode.from_genericode`; [common_code.py L143–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L143-L145) `get_simple_value`

---

<a id="e-misc-262"></a>

### E-MISC-262 · Importing filtered rows as common codes

`state` · trigger `called-by:process_genericode_import` · applies to Common Code · confidence high

The stored File is loaded after a read permission check and parsed. For each row passing the filters the code is read, the existing Common Code of the list with that code is reused or a new one created, it is filled from the row and saved with normal checks, and progress is published. The result is the number of rows processed, counting updated codes as well as new ones.

**Refused when**

- Refused when the user may not read the File.

**Edge cases**

- The loop saves one record at a time and catches nothing, so one refused row ends the whole call with an error and the remaining rows are not processed; the routine itself commits nothing.

**Porting notes**

- A failing row stops the import within the same request, so the transaction is rolled back as a whole by the framework.

**Evidence** [common_code.py L89–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L89-L104) `import_genericode`

**Tests cited** `TestCodeListImport.test_process_genericode_import_reads_file_doc_content`

---

<a id="e-misc-263"></a>

### E-MISC-263 · Each imported row needs a code

`validation` · trigger `called-by:import_genericode` · applies to Common Code · confidence high

A row without a value in the code column is refused, giving its row number counted in the source file (not in the filtered set) and the column name.

**Refused when**

- Refused when a row to import has an empty code.

**Evidence** [common_code.py L107–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L107-L115) `get_row_code`

**Tests cited** `TestCodeListImport.test_process_genericode_import_refuses_a_row_without_code`, `TestCodeListImport.test_process_genericode_import_reports_the_source_row_when_filtered`

---

<a id="e-misc-264"></a>

### E-MISC-264 · Re-import updates codes matched by exact text

`calculation` · trigger `called-by:import_genericode` · applies to Common Code · confidence high

An existing Common Code is matched by `code_list` and `common_code`. The database match ignores letter case, so the candidates are compared again exactly; only an identical code is updated, otherwise a new Common Code of the list is started.

**Evidence** [common_code.py L118–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L118-L129) `get_common_code`

**Tests cited** `TestCodeListImport.test_process_genericode_import_keeps_codes_that_differ_in_case`

---

<a id="e-misc-265"></a>

### E-MISC-265 · Row filters of an import

`calculation` · trigger `called-by:import_genericode` · applies to Common Code · confidence high

Only rows of the simple code list whose value in every filtered column equals the chosen value are imported; several filters combine with AND, and without filters all rows are taken. Column names and values are passed as query variables, not spliced into the query.

**Evidence** [common_code.py L132–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L132-L140) `get_filtered_rows`

---

<a id="e-misc-266"></a>

### E-MISC-266 · Index for code lookups

`data-model` · trigger `on doctype update` · applies to Common Code · confidence high

Common Code carries a combined database index on `code_list` and `common_code`.

**Evidence** [common_code.py L148–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L148-L149) `on_doctype_update`

---

<a id="e-misc-267"></a>

### E-MISC-267 · Plaid client configuration

`integration` · trigger `called-by:PlaidConnector` · applies to Plaid Settings · confidence high

Every call to the bank data provider builds a client from the single record Plaid Settings: `plaid_client_id`, the decrypted `plaid_secret` and `plaid_env`, with API version 2020-09-14 and the product transactions. The client name shown to the user is the site name.

**Settings**

- Plaid Settings `plaid_client_id`, `plaid_secret`, `plaid_env`.

**Evidence** [plaid_connector.py L9–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L9-L21) `PlaidConnector.__init__`

---

<a id="e-misc-268"></a>

### E-MISC-268 · Exchanging the public token

`integration` · trigger `called-by:add_institution` · applies to Bank · confidence high

The one time public token from the linking dialog is exchanged for a permanent access token. A missing public token is logged but the exchange is still attempted.

**Evidence** [plaid_connector.py L23–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L23-L28) `PlaidConnector.get_access_token`

---

<a id="e-misc-269"></a>

### E-MISC-269 · Link token request contents

`integration` · trigger `called-by:get_link_token` · applies to Plaid Settings · confidence high

The link request names the site and carries a 32 character `client_user_id` made by `generate_hash`. Countries are US and CA, or with `enable_european_access` also FR, IE, NL, ES and GB. The language is the user language when it is en, fr, es or nl, else en. To update an existing link the stored access token is sent; for a new link the client id, the products and the `plaid_secret` attribute of the settings record (not the decrypted password used to build the client) are sent.

**Settings**

- Plaid Settings `enable_european_access`.

**Edge cases**

- `generate_hash` ignores the text passed to it apart from a deprecation warning and returns random characters, so the identifier differs on every request and does not identify the user.

**Evidence** [plaid_connector.py L30–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L30-L55) `PlaidConnector.get_token_request`; [__init__.py L730–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L730-L742) `generate_hash`

---

<a id="e-misc-270"></a>

### E-MISC-270 · Link token errors

`integration` · trigger `called-by:get_link_token` · applies to Plaid Settings · confidence high

The link token is requested from the provider. An invalid request is logged and the user is asked to check the client ID and secret, and no token is returned. A provider API error is logged and refused with the provider message.

**Refused when**

- Refused when the provider reports an API or authentication error.

**Evidence** [plaid_connector.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L57-L71) `PlaidConnector.get_link_token`

---

<a id="e-misc-271"></a>

### E-MISC-271 · Fetching provider transactions with paging

`integration` · trigger `called-by:get_transactions` · applies to Bank Transaction · confidence high

Transactions between a start and end date are requested, limited to one provider account when an account id is given. Further pages are requested with the same filter and an offset equal to the number already received until the reported total is reached or a page comes back empty. A linked item error is passed to the caller; any other error is logged and nothing is returned.

**Refused when**

- A linked item error from the provider is raised again to the caller.

**Evidence** [plaid_connector.py L73–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L73-L92) `PlaidConnector.get_transactions`

**Tests cited** `TestPlaidSettings.test_get_transactions_keeps_the_account_filter_on_every_page`, `TestPlaidSettings.test_get_transactions_stops_when_transactions_are_removed_between_pages`

---

<a id="e-misc-274"></a>

### E-MISC-274 · Creating or updating the Bank after linking

`state` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.add_institution` · applies to Bank · confidence high

The POST method requires permission on Plaid Settings, exchanges the public token and looks for a Bank named after the institution. A missing Bank is inserted with `plaid_access_token`; a failed insert is logged and not raised, and the unsaved record is still returned. An existing Bank gets the new token and is saved.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L59–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L59-L85) `add_institution`

**Tests cited** `TestPlaidSettings.test_access_token_is_kept_out_of_the_bank_record`

---

<a id="e-misc-275"></a>

### E-MISC-275 · Linking accounts needs a bank account group

`validation` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.add_bank_accounts` · applies to Account, Bank Account · confidence high

The POST method requires permission on Plaid Settings. The company must have at least one enabled group Account of `account_type` Bank, otherwise the request is refused; the first one found is used as the parent for new ledger accounts.

**Refused when**

- Refused when the company has no enabled group account of type Bank.
- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L89–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L89-L104) `add_bank_accounts`

---

<a id="e-misc-276"></a>

### E-MISC-276 · Creating new bank accounts from the provider

`state` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.add_bank_accounts` · applies to Bank Account, Account, Bank Account Type, Bank Account Subtype · confidence high

For each account returned by the provider, missing Bank Account Type and Bank Account Subtype records are created. When no matching Bank Account exists, a ledger Account named after the account and institution is inserted under the parent group (an existing duplicate is ignored), then a company Bank Account is inserted with the provider id as `integration_id`, the mask, type and subtype, named account and bank with a number added if taken. A uniqueness clash only shows a message and continues; any other failure is logged and refused.

**Refused when**

- Refused when creating the ledger account or bank account fails for a reason other than uniqueness.

**Evidence** [plaid_settings.py L106–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L106-L159) `add_bank_accounts`

**Tests cited** `TestPlaidSettings.test_linking_does_not_take_over_a_party_bank_account`

---

<a id="e-misc-277"></a>

### E-MISC-277 · Matching an already linked bank account

`calculation` · trigger `called-by:add_bank_accounts` · applies to Bank Account · confidence high

An account counts as already linked when the company has a Bank Account with the same `integration_id`, or else a company account (`is_company_account`) with the same name made of account and bank. Party bank accounts are not matched by name.

**Evidence** [plaid_settings.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L188-L194) `get_existing_bank_account`

---

<a id="e-misc-278"></a>

### E-MISC-278 · Updating an already linked bank account

`state` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.add_bank_accounts` · applies to Bank Account · confidence high

When a matching Bank Account exists, its bank, account name, type, subtype, mask and `integration_id` are overwritten from the provider and it is saved; its ledger account is not changed. A failure is logged and refused. The method returns the names of all created and updated accounts.

**Refused when**

- Refused when the existing Bank Account cannot be saved.

**Evidence** [plaid_settings.py L161–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L161-L185) `add_bank_accounts`

---

<a id="e-misc-279"></a>

### E-MISC-279 · Creating bank account types and subtypes

`state` · trigger `called-by:add_bank_accounts` · applies to Bank Account Type, Bank Account Subtype · confidence high

A provider account type or subtype that does not yet exist is inserted as a new record, with normal permission checks. A failure is refused with the error trace.

**Refused when**

- Refused when the account type cannot be inserted.
- Refused when the account subtype cannot be inserted.

**Evidence** [plaid_settings.py L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L197-L201) `add_account_type`; [plaid_settings.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L204-L208) `add_account_subtype`

**Tests cited** `TestPlaidSettings.test_add_account_type`, `TestPlaidSettings.test_add_account_subtype`

---

<a id="e-misc-280"></a>

### E-MISC-280 · Window of a transaction synchronisation

`calculation` · trigger `background job sync_transactions` · applies to Plaid Settings, Bank Account, Bank Transaction · confidence high

A sync of one Bank Account covers from its `last_integration_date`, or 12 months before today when empty, up to today. Errors of the whole sync are logged and not raised.

**Evidence** [plaid_settings.py L211–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L211-L226) `sync_transactions`; [plaid_settings.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L253-L254) `sync_transactions`

---

<a id="e-misc-281"></a>

### E-MISC-281 · Importing synced transactions and moving the sync date

`state` · trigger `background job sync_transactions` · applies to Plaid Settings, Bank Account, Bank Transaction · confidence high

The fetched transactions are processed in reverse order of receipt. Each is created inside its own savepoint; a failure rolls back that one, logs it against the Bank Account and continues. When at least one Bank Transaction was created, `last_integration_date` of the account is set to the date of the last one created. When nothing is created the date is left unchanged.

**Edge cases**

- The number of new transactions written to the information log is one lower than the number created, because the last entry is taken off the `result` list before it is counted.

**Porting notes**

- The log line counts one transaction fewer than were created, because the last one is removed from the list first.
- Ordering assumes the provider returns newest first; the code does not sort.

**Evidence** [plaid_settings.py L226–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L226-L252) `sync_transactions`

**Tests cited** `TestPlaidSettings.test_sync_skips_a_failing_transaction`

---

<a id="e-misc-282"></a>

### E-MISC-282 · Token and account used for a sync

`integration` · trigger `called-by:sync_transactions` · applies to Bank, Bank Account · confidence high

With a Bank Account, the access token is that of its Bank and the request is limited to its `integration_id`; without one, the token of the named Bank is used for all accounts. A missing token is not an error here. When the provider reports ITEM_LOGIN_REQUIRED an error log asks to refresh the link of the bank; other item errors are silently ignored. In both cases an empty list is returned.

**Refused when**

- Nothing is refused to the caller: the linked item error that the connector raises again at these lines is caught by this routine.

**Edge cases**

- Any other failure of the provider call is caught inside the connector, which returns no value, so this routine then returns nothing rather than an empty list.

**Evidence** [plaid_settings.py L257–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L257-L285) `get_transactions`; [plaid_connector.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L89-L92) `PlaidConnector.get_transactions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-283"></a>

### E-MISC-283 · Direction, party fields and tags of a provider transaction

`calculation` · trigger `called-by:new_bank_transaction` · applies to Bank Transaction · confidence high

The Bank Account is found by the provider account id in `integration_id`. An amount of zero or more is a `withdrawal`; a negative amount is a `deposit` of its absolute value. When the provider gives categories they become tags, plus one tag holding the category id.

**Edge cases**

- The account lookup is not limited to a company or to enabled accounts.

**Evidence** [plaid_settings.py L288–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L288-L307) `new_bank_transaction`

---

<a id="e-misc-284"></a>

### E-MISC-284 · Creating the Bank Transaction

`state` · trigger `called-by:new_bank_transaction` · applies to Bank Transaction · confidence high

Nothing is created when a Bank Transaction with the same `transaction_id` exists or the transaction is still pending. Otherwise a Bank Transaction is inserted and submitted with the date, bank account, deposit or withdrawal, `iso_currency_code` as currency, the transaction code or else payment method as type, the check number, else payment reference, else name as `reference_number`, and the name as description. The tags are attached. Any failure is refused.

**Refused when**

- Refused when the Bank Transaction cannot be created or submitted.

**Evidence** [plaid_settings.py L309–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L309-L344) `new_bank_transaction`

**Tests cited** `TestPlaidSettings.test_new_transaction`

---

<a id="e-misc-285"></a>

### E-MISC-285 · Hourly automatic bank synchronisation

`automation` · trigger `scheduler:hourly_maintenance` · applies to Plaid Settings, Bank Account, Bank Transaction · confidence high

The hourly maintenance schedule starts a synchronisation only when both `enabled` and `automatic_sync` of Plaid Settings are on.

**Settings**

- Plaid Settings `enabled` and `automatic_sync`.

**Evidence** [plaid_settings.py L347–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L347-L350) `automatic_synchronization`; [hooks.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L556-L566) `<module>`

**Tests cited** `TestPlaidSettings.test_scheduled_sync_skips_disabled_accounts`

---

<a id="e-misc-288"></a>

### E-MISC-288 · Company used when refreshing linked accounts

`defaulting` · trigger `called-by:update_bank_account_ids` · applies to Bank Account, Company · confidence high

The company is the only company when exactly one exists; otherwise the company of the Bank Account with the expected name; otherwise the user default Company. If none applies the request is refused.

**Refused when**

- Refused when no company can be determined.

**Evidence** [plaid_settings.py L386–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L386-L397) `get_company`

---

<a id="e-misc-290"></a>

### E-MISC-290 · Webhook address of a connector

`integration` · trigger `no caller found (helper function, not remotely callable)` · applies to integrations · confidence high

The helper `get_webhook_address` builds the address of a connector method. The endpoint is the dotted path `erpnext.erpnext_integrations.connectors.` followed by `connector_name`, a dot and `method`. When `exclude_uri` is true that dotted path alone is returned. Otherwise the result is the scheme, the host and port of the current request URL (or `http://localhost:8000` when there is no request), then `/api/method/` and the endpoint; `force_https` replaces the scheme with https. No caller was found in the sources.

**Edge cases**

- The query string and path of the current request URL are ignored; only its scheme and host are reused.

**Evidence** [utils.py L6–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/utils.py#L6-L23) `get_webhook_address`

---

<a id="e-misc-291"></a>

### E-MISC-291 · Translatable strings from setup data files

`automation` · trigger `translation extraction (babel_extractors.csv)` · applies to translation build · confidence high

The translation build extracts the incoterm titles from the incoterm CSV file, giving each its file line number.

**Evidence** [incoterms.py L5–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/gettext/extractors/incoterms.py#L5-L10) `extract`

---

<a id="e-misc-292"></a>

### E-MISC-292 · Translatable lines from text data files

`automation` · trigger `translation extraction` · applies to translation build · confidence high

The translation build reads a setup wizard text data file line by line and yields every line, with leading and trailing whitespace removed, as one translatable string numbered with its 1-based line number.

**Edge cases**

- A blank line yields an empty string; the extractor does not filter it out.

**Evidence** [lines_from_txt_file.py L1–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/gettext/extractors/lines_from_txt_file.py#L1-L4) `extract`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-293"></a>

### E-MISC-293 · Translatable unit of measure names

`automation` · trigger `translation extraction` · applies to translation build · confidence high

The translation build reads the unit of measure JSON data file. It yields the `uom_name` of every entry, then every distinct non-empty `category` in sorted order. When the file content is not a list, nothing is yielded.

**Edge cases**

- An entry without `uom_name` yields an empty value, because the name is read without a check.

**Evidence** [uom_data.py L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/gettext/extractors/uom_data.py#L4-L21) `extract`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-294"></a>

### E-MISC-294 · Portal role given from an existing contact

`permission` · trigger `on_update of User` · applies to User, Contact, Customer, Supplier · confidence high

When a User is updated, the system takes the first Contact whose `email_id` equals the email of the user. For each link of that contact to a Customer, the user is given the Customer role if the user did not hold it when the routine started; likewise the Supplier role for a Supplier link. Adding a role saves the User again. No role is ever removed, and no other role is handled.

**Conditions**

- The request flags `setting_role` and `in_migrate` are not set.
- A Contact with the email of the user exists and has links.

**Porting notes**

- The `setting_role` flag is set as soon as the first contact link is examined, even if no role is added, and is never reset, so later User saves in the same request skip the routine.
- Which Contact counts when several share the email depends on the default ordering of the framework lookup.
- The list of current roles is read once, so two links of the same party type each try to add the role.

**Evidence** [utils.py L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L4-L19) `set_default_role`; [hooks.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L451-L455) `<module>`

---

<a id="e-misc-295"></a>

### E-MISC-295 · Creating a party for a new website user

`automation` · trigger `on_session_creation` · applies to User, Contact, Customer, Supplier · confidence high

At session creation, a party record is created for a self-registered portal user. It runs only when the `user_type` of the user is Website User, `default_role` in Portal Settings is Customer or Supplier, the user holds that role, and `party_exists` finds no link of that party type on the contact of the user. Then a party of that type is created from the full name of the user, followed by a Contact linking the login to it. In every other case nothing happens.

**Conditions**

- The user is a Website User.
- Portal Settings `default_role` is Customer or Supplier and is one of the roles of the user.
- No party of that type is already linked through the contact of the user.

**Steps**

1. Create the party with the full name of the user.
2. If the contact of the user already links to the other party type (Supplier when creating a Customer, and the reverse), append a hyphen and the new party type to the name used for the contact.
3. Create the contact and return the party.

**Settings**

- Portal Settings `default_role`.

**Edge cases**

- The suffix is added only to the contact name, not to the party name.
- Only the first Contact found by email is examined, so a user with several contacts can receive a second party.

**Evidence** [utils.py L22–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L22-L59) `create_customer_or_supplier`; [hooks.py L121–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L121-L121) `<module>`

---

<a id="e-misc-296"></a>

### E-MISC-296 · Portal party record

`defaulting` · trigger `called-by:create_customer_or_supplier` · applies to Customer, Supplier · confidence high

The portal party record sets two fields whose identifiers are built from the lowercased document type joined by an underscore: the name field (ending in name) receives the full name of the user and the type field (ending in type) receives Individual. It is inserted ignoring permissions and mandatory fields; no parent group or other field is set here.

**Evidence** [utils.py L62–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L62-L76) `create_party`

---

<a id="e-misc-297"></a>

### E-MISC-297 · Portal contact record

`state` · trigger `called-by:create_customer_or_supplier` · applies to Contact · confidence high

The portal Contact takes the name passed by the caller as `first_name` and the login as `email_id`. It gets one link to the new party and one email row holding the login marked primary (`is_primary`). It is inserted ignoring permissions and mandatory fields.

**Evidence** [utils.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L79-L85) `create_party_contact`

---

<a id="e-misc-298"></a>

### E-MISC-298 · Whether a user already has a party

`calculation` · trigger `called-by:create_customer_or_supplier` · applies to Contact · confidence high

A user already has a party of a given type when the first Contact whose `email_id` equals the user has a link row of that document type. Without such a contact, or without such a link, the answer is no. Customer and Supplier records themselves are not searched.

**Evidence** [utils.py L88–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L88-L96) `party_exists`

---

<a id="e-misc-299"></a>

### E-MISC-299 · No deletion of submitted or cancelled documents in Nepal

`validation` · trigger `on_trash` · applies to Sales Invoice, Payment Entry · confidence high

Deleting a Sales Invoice or a Payment Entry is refused when the region of its company is Nepal and the `docstatus` of the document is not 0, which covers submitted and cancelled documents. Drafts can be deleted. The region is the `country` of the company; when the document has no company the region falls back to the company flag of the request, then the country flag, then the system country.

**Refused when**

- Deletion of a submitted or cancelled Sales Invoice or Payment Entry is refused when the region is Nepal; the user is told deletion is not permitted for that country.

**Evidence** [__init__.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L12-L15) `check_deletion_permission`; [hooks.py L473–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L490) `<module>`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="e-misc-300"></a>

### E-MISC-300 · VAT settings follow a company rename

`automation` · trigger `after_rename of Company` · applies to Company, UAE VAT Settings, South Africa VAT Settings · confidence high

After a Company is renamed, for UAE VAT Settings and South Africa VAT Settings in turn: when a record named with the old company name exists and no record with the new name exists, that record is renamed to the new name. The rename is forced, ignores permissions and shows no alert. The `merge` argument is not consulted, so on a company merge where the target already has settings, the old settings record keeps its name.

**Evidence** [__init__.py L18–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L18-L22) `rename_vat_settings`; [hooks.py L491–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L491-L493) `<module>`

**Tests cited** `TestUAEVATSettings.test_settings_follow_a_company_rename`

---

<a id="e-misc-301"></a>

### E-MISC-301 · Installing address templates

`automation` · trigger `setup wizard fixtures installation` · applies to Address Template · confidence high

The setup wizard fixtures step installs every address template shipped with the application, whatever the country being set up. The template whose country equals the chosen company country is passed as default (`is_default` 1); all others are passed with `is_default` 0.

**Evidence** [setup.py L7–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L7-L10) `set_up_address_templates`; [install_fixtures.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/install_fixtures.py#L355-L355) `<module>`

---

<a id="e-misc-302"></a>

### E-MISC-302 · Which country each template file belongs to

`calculation` · trigger `called-by:set_up_address_templates` · applies to Address Template, Country · confidence high

Each file ending in `.html` in the `templates` folder next to the module is one address template. The file name without the extension is looked up among all Country records, keyed by the scrubbed country name (spaces and hyphens replaced by underscores, lower case); when no country matches, the file stem itself is used as the country name. The template text is the whole file content.

**Evidence** [setup.py L13–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L13-L40) `get_address_templates`; [setup.py L22–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L22-L25) `get_address_templates.country`; [setup.py L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L27-L33) `get_address_templates.get_file_content`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

---

<a id="e-misc-303"></a>

### E-MISC-303 · Creating or replacing an address template

`state` · trigger `called-by:set_up_address_templates` · applies to Address Template · confidence high

For each shipped template, when no Country of that name exists an error is logged and the template is skipped. Otherwise the Address Template named after the country is loaded, or a new one created, its `country`, `template` text and `is_default` flag are overwritten, and it is saved. Saving runs the framework Address Template checks: a template saved as not default still becomes default when no other template is default, and saving a default template clears the flag on the previous default.

**Porting notes**

- Re-running the setup overwrites changes a user made to a shipped template.

**Evidence** [setup.py L43–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L43-L55) `update_address_template`; [address_template.py L24–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address_template/address_template.py#L24-L33) `AddressTemplate.validate`; [address_template.py L35–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address_template/address_template.py#L35-L37) `AddressTemplate.on_update`

**Tests cited** `TestRegionalAddressTemplate.test_update_address_template`

---

<a id="e-misc-304"></a>

### E-MISC-304 · Australian tax rules at setup

`defaulting` · trigger `setup wizard tax setup for Australia` · applies to Tax Rule · confidence high

Setting up the taxes of an Australian company inserts six Tax Rules, each with `use_for_shopping_cart` 1. Purchase rules: template AU Capital Purchase - GST, tax category Capital Goods Supplier, priority 10; Import &amp; GST-Free Purchase, Import / GST Free Supplier, 20; AU Non Capital Purchase - GST, Domestic GST Supplier, 30. Sales rules: AU Sales - GST, Domestic GST Customer, 30; Export Sales - GST Free, Export Customer, 20; AU Sales - GST Free, GST Free Customer, 10. Each template is looked up by title and company. The Australian country setup hook itself does nothing.

**Conditions**

- The tax setup found country-wise tax data for the country and a regional folder for it exists.

**Edge cases**

- A rule whose template was not found has no template, is refused by the Tax Rule check, is rolled back and logged; the other rules are still inserted.
- An identical rule that already exists is ignored.

**Porting notes**

- Each record is inserted in its own savepoint with permissions ignored; a failure of the regional step other than a missing module or function is only logged by the caller.

**Evidence** [setup.py L9–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/australia/setup.py#L9-L86) `update_regional_tax_settings`; [taxes_setup.py L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L121-L131) `update_regional_tax_settings`; [setup.py L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/australia/setup.py#L5-L6) `setup`; [taxes_setup.py L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L21-L30) `setup_taxes_and_charges`; [setup_wizard.py L706–737](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/page/setup_wizard/setup_wizard.py#L706-L737) `make_records`; [tax_rule.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L86-L87) `TaxRule.validate_tax_template`

---

<a id="e-misc-305"></a>

### E-MISC-305 · Supplier invoice import needs a default stock unit

`validation` · trigger `validate` · applies to Import Supplier Invoice · confidence high

Saving an Import Supplier Invoice is refused unless Stock Settings has a default unit of measure (`stock_uom`).

**Settings**

- Stock Settings `stock_uom` must be set.

**Refused when**

- Saving is refused when Stock Settings has no default unit of measure.

**Evidence** [import_supplier_invoice.py L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L43-L45) `ImportSupplierInvoice.validate`

---

<a id="e-misc-306"></a>

### E-MISC-306 · Name of an import run

`naming` · trigger `autoname` · applies to Import Supplier Invoice · confidence high

An import record without a name is called Import Invoice on followed by its formatted creation time, with a number appended when that name is taken.

**Evidence** [import_supplier_invoice.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L47-L51) `ImportSupplierInvoice.autoname`

**Tests cited** `TestImportSupplierInvoice.test_imports_created_in_the_same_second_get_unique_names`

---

<a id="e-misc-308"></a>

### E-MISC-308 · Outcome status of an import run

`state` · trigger `background job import_xml_data` · applies to Import Supplier Invoice · confidence high

The background run resets the in-memory counters of found documents (`file_count`) and created invoices (`purchase_invoices_count`), reads the default unit `stock_uom` from Stock Settings, and processes the archive. If processing the archive raises, the error is logged against the record and `status` is Error. Otherwise `status` is File Import Completed when the two counters are equal, including both 0, and Partially Completed - Check Error Log when they differ. The record is then saved.

**Settings**

- Stock Settings `stock_uom` is the unit used for lines without a unit.

**Edge cases**

- On status Error, invoices already created before the failure are not undone by this function.
- An archive with no invoice document at all ends as File Import Completed.

**Porting notes**

- The two counters are attributes of the running object and are not fields of the document definition.

**Evidence** [import_supplier_invoice.py L53–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L53-L75) `ImportSupplierInvoice.import_xml_data`; [import_supplier_invoice.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L33-L40) `ImportSupplierInvoice`

---

<a id="e-misc-309"></a>

### E-MISC-309 · Progress messages of an import

`integration` · trigger `called-by:import_xml_data` · applies to Import Supplier Invoice · confidence high

The run publishes three progress events named `import_invoice_update` to the user who last modified the record, each with a title, a message, a step `count` and a `total` of 3: step 1 before processing, step 2 after processing and step 3 after the record is saved.

**Evidence** [import_supplier_invoice.py L201–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L201-L206) `ImportSupplierInvoice.publish`; [import_supplier_invoice.py L53–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L53-L75) `ImportSupplierInvoice.import_xml_data`

---

<a id="e-misc-310"></a>

### E-MISC-310 · Reading the files of the archive

`integration` · trigger `called-by:import_xml_data` · applies to Import Supplier Invoice · confidence high

The run opens the File whose `file_url` equals `zip_file` and that is attached to this import record, and walks every entry of the zip archive in listed order. An entry whose name ends in `.p7m`, ignoring case, is logged as a signed file and skipped. An entry whose content cannot be read is logged as unreadable and skipped. Every other entry is parsed as XML and handed to the document import; no file name extension is required.

**Refused when**

- When no such attached File exists or the archive cannot be opened, the whole run fails and `status` becomes Error.

**Edge cases**

- An entry that is not an invoice, or XML that contains no document block, is neither counted nor reported.

**Evidence** [import_supplier_invoice.py L77–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L77-L96) `ImportSupplierInvoice.import_zip_file`

**Tests cited** `TestImportSupplierInvoice.test_a_damaged_file_does_not_stop_the_rest`, `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-311"></a>

### E-MISC-311 · Unreadable and signed files are counted and logged

`state` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice · confidence high

An unreadable entry and a signed `.p7m` entry each add 1 to the found document count without adding a created invoice, and write an error log linked to the import record; the signed file log tells the user to import the XML file instead. The run therefore ends as partially completed.

**Evidence** [import_supplier_invoice.py L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L98-L104) `ImportSupplierInvoice.log_unreadable_file`; [import_supplier_invoice.py L106–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L106-L113) `ImportSupplierInvoice.log_signed_file`

**Tests cited** `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-312"></a>

### E-MISC-312 · Decoding a file of the archive

`integration` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice · confidence high

The bytes of an archive entry are decoded as UTF-8, removing a byte order mark if present; if that fails they are decoded as UTF-16. When both decodings fail an error is logged with the file name and empty content is returned. A failure to read the entry from the archive is not caught here and reaches the caller, which counts the file as unreadable.

**Edge cases**

- Empty content contains no document, so such a file is neither counted nor imported.

**Evidence** [import_supplier_invoice.py L220–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L220-L232) `get_file_content`

---

<a id="e-misc-313"></a>

### E-MISC-313 · One purchase invoice per document block, isolated

`state` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

Each general document data block (`DatiGeneraliDocumento`) of a file is counted, then imported inside its own database savepoint: a draft Purchase Invoice is created and the file content is attached to it. If any step raises, the savepoint is rolled back, so the invoice, attachment and any supplier, contact, address or unit created for that block are undone, an error is logged against the import record, and the next block is processed. Only a success adds to the created invoice count.

**Porting notes**

- Lines, taxes, payment terms and seller data are read from the whole file, so a file with several document blocks gives each invoice all of them.

**Evidence** [import_supplier_invoice.py L115–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L115-L131) `ImportSupplierInvoice.prepare_data_for_import`

**Tests cited** `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-314"></a>

### E-MISC-314 · Header values read for an imported invoice

`defaulting` · trigger `called-by:prepare_data_for_import` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

For one document block the header takes `company`, `naming_series` from `invoice_series` and `buying_price_list` from `default_buying_price_list` of the import record, `document_type` from TipoDocumento, `bill_date` from Data and `bill_no` from Numero. `is_return` is true when the document type is TD04 or TD08. The system then reads seller, destination code, lines, taxes and payment terms, finds or creates the supplier and its address, checks for a duplicate and creates the invoice, in that order.

**Refused when**

- Refused when the Numero element is empty; the user is told the number is not set in the XML file.

**Edge cases**

- A missing TipoDocumento, Data or Numero element makes the block fail with an ordinary error, which the caller logs.

**Evidence** [import_supplier_invoice.py L133–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L133-L159) `ImportSupplierInvoice.create_invoice_from_file`; [import_supplier_invoice.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L20-L21) `<module>`

**Tests cited** `TestImportSupplierInvoice.test_credit_notes_are_imported_as_returns`

---

<a id="e-misc-315"></a>

### E-MISC-315 · Which lines become invoice items

`validation` · trigger `called-by:create_invoice_from_file` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

Every detail line block (`DettaglioLinee`) anywhere in the file that contains both a unit price element (PrezzoUnitario) and a line total element (PrezzoTotale) becomes one invoice item row, in file order. Lines lacking either element are skipped without a message.

**Evidence** [import_supplier_invoice.py L161–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L161-L164) `ImportSupplierInvoice.prepare_items_for_invoice`

---

<a id="e-misc-316"></a>

### E-MISC-316 · Quantity, rate and text of an imported line

`calculation` · trigger `called-by:prepare_items_for_invoice` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

For a line, `rate` is PrezzoUnitario and `line_total` is PrezzoTotale, read as numbers. The quantity is Quantita, or 1 when the element is absent; it is forced negative when the invoice is a return, or when both unit price and line total are negative. When the line has a discount or surcharge block (ScontoMaggiorazione) and the quantity is not zero, the rate becomes the line total divided by the quantity. The stored rate is the absolute value. In the description from Descrizione every run of characters other than A to Z, a to z and 0 to 9 becomes one hyphen, and the item name is its first 140 characters.

**Edge cases**

- On a non-return line where only one of price and total is negative, the sign is lost: the quantity stays positive and the rate is made positive.
- Accented letters are also replaced by hyphens.
- No rounding is applied here.

**Formula**

rate = abs(line_total / qty) with a discount or surcharge and qty not 0, else abs(PrezzoUnitario)

**Evidence** [import_supplier_invoice.py L166–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L166-L191) `ImportSupplierInvoice.append_item`

**Tests cited** `TestImportSupplierInvoice.test_line_surcharges_and_amount_discounts`, `TestImportSupplierInvoice.test_each_line_has_its_own_qty_and_uom`

---

<a id="e-misc-317"></a>

### E-MISC-317 · Item, unit and tax rate of an imported line

`defaulting` · trigger `called-by:prepare_items_for_invoice` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

Every imported line uses the single `item_code` chosen on the import record and `conversion_factor` 1.0. The unit is the one named in UnitaMisura, found or created by name, or else the default stock unit read at the start of the run. The `tax_rate` of the row is AliquotaIVA, or 0 when absent.

**Evidence** [import_supplier_invoice.py L166–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L166-L191) `ImportSupplierInvoice.append_item`; [import_supplier_invoice.py L58–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L58-L58) `ImportSupplierInvoice.import_xml_data`

---

<a id="e-misc-318"></a>

### E-MISC-318 · Attaching the source file to the invoice

`state` · trigger `called-by:prepare_data_for_import` · applies to File, Purchase Invoice · confidence high

After the invoice is created, the decoded file content is stored as a new File named after the archive entry, attached to the Purchase Invoice, marked private, with content decoding switched off, and inserted ignoring permissions. A failure here rolls back the invoice as part of the same block.

**Evidence** [import_supplier_invoice.py L209–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L209-L217) `attach_file_to_invoice`; [import_supplier_invoice.py L118–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L118-L123) `ImportSupplierInvoice.prepare_data_for_import`

---

<a id="e-misc-319"></a>

### E-MISC-319 · Seller data read from the file

`defaulting` · trigger `called-by:create_invoice_from_file` · applies to Supplier, Address · confidence high

Seller data come from the first seller block (CedentePrestatore). `tax_id` is the country code IdPaese joined directly to the code IdCodice. `fiscal_code` is taken from CodiceFiscale and `fiscal_regime` from RegimeFiscale when present. The supplier name is Denominazione; when a Nome element exists it is replaced by first name, a space and Cognome. The address takes street, city, province when present, postal code, and the country resolved from the Nazione code.

**Edge cases**

- A file without a seller block, or without the street, city or postal code elements, makes the document fail.

**Evidence** [import_supplier_invoice.py L235–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L235-L261) `get_supplier_details`

**Tests cited** `TestImportSupplierInvoice.test_seller_is_matched_by_vat_number_not_by_name`

---

<a id="e-misc-320"></a>

### E-MISC-320 · Country codes must be known

`validation` · trigger `called-by:get_supplier_details` · applies to Country · confidence high

The Nazione code of the seller address is matched against the `code` field of Country and replaced by the country name. When no Country has that code the document is refused.

**Refused when**

- Refused when the country code in the file matches no Country set up in the system.

**Porting notes**

- The code is compared as written in the file; whether upper and lower case match depends on the database collation.

**Evidence** [import_supplier_invoice.py L472–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L472-L477) `get_country`

**Tests cited** `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-321"></a>

### E-MISC-321 · Taxes of an imported invoice

`calculation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

Each tax summary block (DatiRiepilogo) of the file that has an AliquotaIVA element becomes one tax row with `charge_type` Actual, `account_head` equal to the `tax_account` of the import record, `tax_rate` equal to that rate, description EsigibilitaIVA or the literal text None, and `tax_amount` equal to Imposta, or 0 when absent. On a return the amount is made negative with `-abs`. Blocks without a rate are skipped. The amount is not recomputed from the lines or rounded here.

**Evidence** [import_supplier_invoice.py L264–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L264-L284) `get_taxes_from_file`

**Tests cited** `TestImportSupplierInvoice.test_credit_notes_are_imported_as_returns`, `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-322"></a>

### E-MISC-322 · Payment terms of an imported invoice

`defaulting` · trigger `called-by:create_invoice_from_file` · applies to Payment Schedule · confidence high

Each payment detail block (DettaglioPagamento) gives one term. `mode_of_payment_code` is the file code followed by a hyphen and its Italian label when the code is one of the known `mode_of_payment_codes`, else empty. `due_date` is DataScadenzaPagamento parsed to year-month-day, or today when absent. `bank_account_iban` is IBAN or empty. `payment_amount` is the text of ImportoPagamento, converted to a number later.

**Edge cases**

- A block without ModalitaPagamento or ImportoPagamento, or with an unparsable date, makes the document fail.

**Evidence** [import_supplier_invoice.py L287–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L287-L307) `get_payment_terms_from_file`; [__init__.py L32–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L32-L55) `<module>`

**Tests cited** `TestImportSupplierInvoice.test_payment_terms_use_the_italian_payment_codes`

---

<a id="e-misc-323"></a>

### E-MISC-323 · Destination code of an imported invoice

`defaulting` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The destination code is the CodiceDestinatario of the transmission data; the last block wins and it is empty without one.

**Evidence** [import_supplier_invoice.py L310–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L310-L315) `get_destination_code_from_file`

---

<a id="e-misc-324"></a>

### E-MISC-324 · Matching an existing supplier by tax id

`calculation` · trigger `called-by:create_invoice_from_file` · applies to Supplier, Contact · confidence high

The seller is matched to a Supplier by `tax_id` only, whatever its name. A matching supplier is reused and its fields are not changed. If no Contact is linked to it, a Contact is created whose first name is the first 30 characters of the seller name, linked to the supplier, inserted ignoring mandatory fields and permissions.

**Evidence** [import_supplier_invoice.py L318–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L318-L337) `create_supplier`

**Tests cited** `TestImportSupplierInvoice.test_reimporting_a_file_does_not_duplicate_the_supplier_masters`, `TestImportSupplierInvoice.test_seller_is_matched_by_vat_number_not_by_name`

---

<a id="e-misc-325"></a>

### E-MISC-325 · Creating a new supplier from the file

`state` · trigger `called-by:create_invoice_from_file` · applies to Supplier, Contact · confidence high

When no Supplier has the tax id, one is created with `supplier_name` equal to the seller name with each literal `&amp` replaced by `&`, the `supplier_group` of the import record, `tax_id`, `fiscal_code` and `fiscal_regime`, ignoring permissions. When a Supplier with that name already exists a numbered name is set; otherwise the normal naming applies. A Contact with the first 30 characters of the seller name, linked to the new supplier, is also created.

**Porting notes**

- If the file holds the full entity with its semicolon after the XML parser has run, the replacement leaves the semicolon behind.

**Evidence** [import_supplier_invoice.py L338–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L338-L355) `create_supplier`; [import_supplier_invoice.py L358–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L358-L360) `get_unique_supplier_name`

**Tests cited** `TestImportSupplierInvoice.test_accounts_user_can_import_a_file_from_a_new_supplier`

---

<a id="e-misc-326"></a>

### E-MISC-326 · Reusing or adding the supplier address

`state` · trigger `called-by:create_invoice_from_file` · applies to Address · confidence medium

An address is made only when the file gave a street line. It takes `address_line1`, `city` or the text Not Provided, and `province`, `pincode` and `country` when present. If an address already linked to the supplier has the same `address_line1` and `pincode`, nothing is created. Otherwise the new address is linked to the supplier, given `address_type` Billing and inserted ignoring mandatory fields and permissions. City, province and country are not compared.

**Edge cases**

- The standard Address definition read here has no `province` field, so the province from the file does not appear to be stored.

**Evidence** [import_supplier_invoice.py L363–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L363-L400) `create_address`

**Tests cited** `TestImportSupplierInvoice.test_reimporting_a_file_does_not_duplicate_the_supplier_masters`

---

<a id="e-misc-327"></a>

### E-MISC-327 · An invoice may not be imported twice

`validation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The document is refused when a Purchase Invoice with `docstatus` other than 2 (not cancelled, so drafts count) already exists with the same `company`, supplier, `is_return` flag, `bill_no` and `bill_date`. The same number can therefore be imported for another company, for another supplier, on another date, or once as invoice and once as credit note.

**Refused when**

- Refused when the supplier invoice has already been imported; the user is told the bill number and the existing Purchase Invoice.

**Evidence** [import_supplier_invoice.py L403–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L403-L420) `validate_invoice_not_imported`

**Tests cited** `TestImportSupplierInvoice.test_same_bill_number_is_imported_for_another_company_or_as_a_credit_note`

---

<a id="e-misc-328"></a>

### E-MISC-328 · Creating the draft purchase invoice

`state` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The Purchase Invoice is created as a draft with the company, the company default currency, the series, supplier, `is_return`, `posting_date` today, `bill_no`, `bill_date`, `buying_price_list`, `destination_code`, `document_type`, the imported items and tax rows and `disable_rounded_total` 1. Missing values are filled by the standard `set_missing_values` and the invoice is inserted ignoring mandatory fields; it is not submitted.

**Edge cases**

- A currency stated in the file is not read; amounts are taken as company currency.

**Porting notes**

- The insert does not ignore permissions, so the user running the job needs the right to create Purchase Invoices.

**Evidence** [import_supplier_invoice.py L423–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L423-L446) `create_purchase_invoice`

**Tests cited** `TestImportSupplierInvoice.test_accounts_user_can_import_a_file_from_a_new_supplier`

---

<a id="e-misc-329"></a>

### E-MISC-329 · Payment schedule reconciled to the calculated total

`calculation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence medium

After insertion the file payment amounts are added up as numbers into `calc_total`. When `calc_total` minus the invoice `grand_total` is not zero, that difference becomes an adjustment. The payment schedule is emptied and rebuilt from the file terms with code, IBAN, due date and amount; the adjustment is subtracted from the first term only. `imported_grand_total` is set to `calc_total` and the invoice is saved again, so the standard Purchase Invoice validation runs a second time.

**Edge cases**

- With no payment terms in the file the schedule is left empty here, `imported_grand_total` is 0, and any default schedule comes from the standard validation.
- No precision rounding is applied to the difference, and the first term can become zero or negative.
- On a return the invoice total is negative while the file amounts may be positive, so the whole gap falls on the first term.

**Formula**

first term amount = file amount - (calc_total - grand_total); other terms = file amount; calc_total = sum of file payment amounts

**Evidence** [import_supplier_invoice.py L448–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L448-L469) `create_purchase_invoice`

---

<a id="e-misc-330"></a>

### E-MISC-330 · Unknown units of measure are created

`defaulting` · trigger `called-by:append_item` · applies to UOM · confidence high

A unit named in a line is matched against `uom_name` of the unit of measure records and the stored name is used. When none matches, a new unit of measure with that name is inserted ignoring permissions; it is undone if the document block later fails.

**Evidence** [import_supplier_invoice.py L480–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L480-L488) `create_uom`; [import_supplier_invoice.py L118–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L118-L123) `ImportSupplierInvoice.prepare_data_for_import`

**Tests cited** `TestImportSupplierInvoice.test_each_line_has_its_own_qty_and_uom`

---

<a id="e-misc-331"></a>

### E-MISC-331 · PAN of a certificate follows the supplier

`defaulting` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

On save, the tax identity of the supplier is written into `pan_no`, overwriting what was typed, for new certificates and for existing ones not yet used. In the base application that identity is the `tax_id` of the Supplier; with the India Compliance application, in the India region, it is the `pan` of the Supplier. A used certificate keeps its PAN, and a supplier without a value leaves the typed one.

**Evidence** [lower_deduction_certificate.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L56-L62) `LowerDeductionCertificate.set_pan_from_supplier`; [tax_withholding_category.py L253–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L253-L255) `get_tax_id_for_party`; [lower_deduction_certificate.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L45-L50) `LowerDeductionCertificate.validate`; [tax_withholding_category.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/tax_withholding_category.py#L4-L9) `get_tax_id_for_party`; [hooks.py L413–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L413-L415) `<module>`

**Tests cited** `TestLowerDeductionCertificate.test_pan_follows_the_supplier`

---

<a id="e-misc-332"></a>

### E-MISC-332 · Certificate validity dates

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

On save, `valid_upto` may not be earlier than `valid_from`, and each of the two dates must lie inside the chosen `fiscal_year`, its start and end days included. The fiscal year is looked up by name among fiscal years that are not disabled, without a company restriction.

**Refused when**

- Refused when the end date is before the start date.
- Refused when the start date is outside the fiscal year.
- Refused when the end date is outside the fiscal year.
- Refused by the lookup when the chosen fiscal year is not found among the enabled ones.

**Evidence** [lower_deduction_certificate.py L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L64-L74) `LowerDeductionCertificate.validate_dates`; [utils.py L121–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L121-L143) `get_fiscal_years`; [utils.py L151–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L151-L166) `_get_fiscal_years`

---

<a id="e-misc-333"></a>

### E-MISC-333 · Certificate rate and limit

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

On save, `rate` must be at least 0 and strictly less than 100, and `certificate_limit` must be greater than 0. A missing rate or limit counts as 0, so a missing rate is accepted and a missing limit is refused by this check.

**Refused when**

- Refused when the rate is below 0 or 100 or more.
- Refused when the limit is 0 or less.

**Evidence** [lower_deduction_certificate.py L76–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L76-L80) `LowerDeductionCertificate.validate_rate_and_limit`

**Tests cited** `TestLowerDeductionCertificate.test_rate_and_limit_must_be_in_range`

---

<a id="e-misc-334"></a>

### E-MISC-334 · No overlapping certificates

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

On save, one other certificate with the same `supplier`, `tax_withholding_category` and `company` is fetched. The save is refused when its period overlaps: this certificate starts inside the other period, ends inside it (ends included), or covers the other period completely.

**Refused when**

- Refused when the fetched certificate overlaps; the user is told a valid certificate already exists for the supplier and category, with a link to it.

**Porting notes**

- Only one other certificate is compared, with no chosen ordering, so an overlap with a second one can be missed. There is no database constraint or lock against two concurrent saves.

**Evidence** [lower_deduction_certificate.py L82–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L82-L102) `LowerDeductionCertificate.validate_supplier_against_tax_category`; [lower_deduction_certificate.py L104–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L104-L113) `LowerDeductionCertificate.are_dates_overlapping`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-335"></a>

### E-MISC-335 · Used certificates are frozen

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

For an existing certificate that is used (rule [E-MISC-336](/kb/rules/e-misc-3/#e-misc-336) defines used), a save is refused when any of `company`, `supplier`, `tax_withholding_category`, `pan_no`, `rate`, `valid_from` or `valid_upto` has changed. Other fields, such as `certificate_limit`, stay editable. New and unused certificates are not restricted.

**Refused when**

- Refused when a fixed field of a used certificate is changed; the user is told the labels of the changed fields.

**Evidence** [lower_deduction_certificate.py L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L115-L127) `LowerDeductionCertificate.validate_changes_after_use`; [lower_deduction_certificate.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L13-L21) `<module>`; [lower_deduction_certificate.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L33-L33) `LowerDeductionCertificate`

**Tests cited** `TestLowerDeductionCertificate.test_used_certificate_cannot_be_changed_or_deleted`

---

<a id="e-misc-336"></a>

### E-MISC-336 · Used certificates cannot be deleted

`validation` · trigger `on_trash` · applies to Lower Deduction Certificate · India-specific · confidence high

A certificate counts as used when at least one Tax Withholding Entry with `docstatus` 1 names it in `lower_deduction_certificate`. Deleting a used certificate is refused.

**Refused when**

- Deletion is refused when Tax Withholding Entries use the certificate.

**Evidence** [lower_deduction_certificate.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L52-L54) `LowerDeductionCertificate.on_trash`; [lower_deduction_certificate.py L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L129-L134) `LowerDeductionCertificate.is_used`

**Tests cited** `TestLowerDeductionCertificate.test_used_certificate_cannot_be_changed_or_deleted`

---

<a id="e-misc-337"></a>

### E-MISC-337 · South Africa VAT settings keep their company

`validation` · trigger `validate` · applies to South Africa VAT Settings · confidence high

South Africa VAT Settings are named after the company and looked up by that name, so changing `company` on a saved record is refused. Saving then checks, in order, the unchanged company, the company country and the account rows. The UAE VAT Settings controller has no such unchanged-company check.

**Refused when**

- Refused when the company of saved settings is changed; the user is told to create settings for the other company instead.

**Evidence** [south_africa_vat_settings.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L33-L40) `SouthAfricaVATSettings.validate_company_unchanged`; [south_africa_vat_settings.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L28-L31) `SouthAfricaVATSettings.validate`; [uae_vat_settings.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L26-L28) `UAEVATSettings.validate`

**Tests cited** `TestSouthAfricaVATSettings.test_company_cannot_be_changed`

---

<a id="e-misc-338"></a>

### E-MISC-338 · South Africa VAT settings need a South African company

`validation` · trigger `validate` · applies to South Africa VAT Settings · confidence high

South Africa VAT Settings can only be saved for a company that belongs to South Africa: when a `company` is set, the region (country) of that company must be South Africa, otherwise the save is refused.

**Refused when**

- Refused when the company is not in South Africa.

**Evidence** [south_africa_vat_settings.py L42–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L42-L44) `SouthAfricaVATSettings.validate_company_region`

---

<a id="e-misc-339"></a>

### E-MISC-339 · South Africa VAT account rows

`validation` · trigger `validate` · applies to South Africa VAT Settings · confidence high

Each row of `vat_accounts` is checked in order: it must have an `account`, the account must not repeat an earlier row, the account must belong to the `company` of the settings, and it must not be a group account (`is_group`). The first failing row stops the save. The account type is not checked on the server.

**Refused when**

- Refused when a row has no account.
- Refused when an account is entered twice.
- Refused when the account belongs to another company.
- Refused when the account is a group account.

**Evidence** [south_africa_vat_settings.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L46-L55) `SouthAfricaVATSettings.validate_accounts`; [south_africa_vat_settings.py L57–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L57-L66) `SouthAfricaVATSettings.validate_account`

**Tests cited** `TestSouthAfricaVATSettings.test_settings_accept_only_ledger_accounts_of_the_company`

---

<a id="e-misc-340"></a>

### E-MISC-340 · UAE VAT settings need a UAE company

`validation` · trigger `validate` · applies to UAE VAT Settings · confidence high

When `company` is set on UAE VAT Settings, the country of that company must be United Arab Emirates. Saving checks this first and the account rows second.

**Refused when**

- Refused when the company is not in the United Arab Emirates.

**Evidence** [uae_vat_settings.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L30-L32) `UAEVATSettings.validate_company_region`; [uae_vat_settings.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L26-L28) `UAEVATSettings.validate`

**Tests cited** `TestUAEVATSettings.test_settings_accept_only_ledger_accounts_of_a_uae_company`

---

<a id="e-misc-341"></a>

### E-MISC-341 · UAE VAT account rows

`validation` · trigger `validate` · applies to UAE VAT Settings · confidence high

Each row of `uae_vat_accounts` is checked in order: it must have an `account`, the account must not repeat an earlier row, the account must belong to the `company` of the settings, and it must not be a group account (`is_group`). The first failing row stops the save.

**Refused when**

- Refused when a row has no account.
- Refused when an account is entered twice.
- Refused when the account belongs to another company.
- Refused when the account is a group account.

**Evidence** [uae_vat_settings.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L34-L43) `UAEVATSettings.validate_accounts`; [uae_vat_settings.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L45-L54) `UAEVATSettings.validate_account`

**Tests cited** `TestUAEVATSettings.test_settings_accept_only_ledger_accounts_of_a_uae_company`

---

<a id="e-misc-342"></a>

### E-MISC-342 · Italian country setup

`automation` · trigger `country fixtures installation for an Italian company` · applies to Company, Import Supplier Invoice · confidence high

When a company whose country is Italy gets its country fixtures, the Italian setup creates or updates the Italian custom fields (with field validation skipped while patches run), enables the Electronic Invoice Register report, giving it a custom role for Accounts User and Accounts Manager if it has none, and adds permissions on Import Supplier Invoice. A missing regional module is ignored silently. Those permissions are: a level 0 entry for All; level 0 with print and report for Accounts Manager, Accounts User, Purchase User and Auditor; write and create for Accounts Manager and Accounts User; delete for Accounts Manager; and level 1 write and create for Accounts Manager.

**Refused when**

- Company setup is refused when the country setup fails for any reason other than a missing module; the user is asked to contact support.

**Evidence** [setup.py L19–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L19-L22) `setup`; [setup.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L25-L26) `make_custom_fields`; [company.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L965-L977) `install_country_fixtures`; [setup.py L468–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L468-L477) `setup_report`; [setup.py L480–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L480-L496) `add_permissions`

---

<a id="e-misc-343"></a>

### E-MISC-343 · Italian electronic invoice register

`report` · trigger `called-by:erpnext.regional.italy.setup.setup; data patch v11_0 make_italian_localization_fields` · applies to Electronic Invoice Register · confidence high

The Italian setup sets the `disabled` flag of the report Electronic Invoice Register to 0, and when the report has no Custom Role record yet it creates one giving it to Accounts User and Accounts Manager. An existing Custom Role is left unchanged.

**Evidence** [setup.py L468–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L468-L477) `setup_report`

---

<a id="e-misc-344"></a>

### E-MISC-344 · Permissions on the supplier invoice import

`permission` · trigger `called-by:erpnext.regional.italy.setup.setup; data patch v12_0 set_italian_import_supplier_invoice_permissions` · applies to Import Supplier Invoice · confidence high

The Italian setup adds permissions on Import Supplier Invoice. At level 0 it adds a permission entry for All, Accounts Manager, Accounts User, Purchase User and Auditor; the last four also get print and report. Accounts Manager and Accounts User get write and create, and only Accounts Manager gets delete. Accounts Manager also gets a level 1 entry with write and create.

**Porting notes**

- The document definition itself lists no permissions, so access depends on these entries having been added.

**Evidence** [setup.py L480–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L480-L496) `add_permissions`; [import_supplier_invoice.json L101–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.json#L101-L105) `<module>`

---

<a id="e-misc-345"></a>

### E-MISC-345 · Italian e-invoicing fields on the company

`data-model` · trigger `called-by:get_custom_fields` · applies to Company · confidence high

On Company the Italian setup adds an E-Invoicing section with `fiscal_regime` (selection of RF codes), `fiscal_code`, `vat_collectability` (I immediate, D deferred, S split payment), `registrar_office_province` (length 2), `registration_number` (length 20), `share_capital_amount` (currency), `no_of_members` (SU sole member or SM several members) and `liquidation_state` (LS in liquidation or LN not in liquidation). None is marked mandatory.

**Evidence** [setup.py L103–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L103-L185) `get_custom_fields`; [__init__.py L57–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/__init__.py#L57-L57) `<module>`

---

<a id="e-misc-346"></a>

### E-MISC-346 · Italian fields on parties, addresses and taxes

`data-model` · trigger `called-by:get_custom_fields` · applies to Customer, Supplier, Address, Sales Taxes and Charges · confidence high

Customer gets `fiscal_code`, `recipient_code` (default 0000000), `pec` (certified mail address), `is_public_administration` (shown for company customers) and `italy_customer_first_name` and `italy_customer_last_name` (shown for other customers). Supplier gets read-only `fiscal_code` and `fiscal_regime` (RF01 to RF19 without RF03). Address gets `country_code`, fetched from the country and editable, and `state_code`. A Sales Taxes and Charges row gets `tax_exemption_reason` and `tax_exemption_law`, shown when `charge_type` is not Actual and `rate` is 0.

**Evidence** [setup.py L186–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L186-L254) `get_custom_fields`; [setup.py L392–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L392-L409) `get_custom_fields`; [setup.py L446–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L446-L464) `get_custom_fields`

---

<a id="e-misc-347"></a>

### E-MISC-347 · Italian payment fields

`data-model` · trigger `called-by:get_custom_fields` · applies to Mode of Payment, Payment Schedule · confidence high

Mode of Payment gets `mode_of_payment_code`, selected from the Italian payment codes. Each Payment Schedule row gets that code, read-only and fetched from its mode of payment, an editable `bank_account`, the read-only `bank_account_name`, `bank_account_no` and `bank_account_iban` fetched from that bank account, and a read-only `bank_account_swift_number` with no fetch rule.

**Evidence** [setup.py L255–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L255-L323) `get_custom_fields`

---

<a id="e-misc-348"></a>

### E-MISC-348 · Italian fields on sales invoices

`data-model` · trigger `called-by:get_custom_fields` · applies to Sales Invoice · confidence high

Sales Invoice gets `vat_collectability` (fetched from the company), read-only `company_fiscal_code` and `company_fiscal_regime` fetched from the company, read-only `customer_fiscal_code` fetched from the customer, and `type_of_document`, a selection of empty, TD01 to TD06 and TD16 to TD27.

**Evidence** [setup.py L324–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L324-L382) `get_custom_fields`

---

<a id="e-misc-349"></a>

### E-MISC-349 · Italian fields on transaction items and purchase invoices

`data-model` · trigger `called-by:get_custom_fields` · applies to transaction items, Purchase Invoice · confidence high

Purchase Invoice Item, POS Invoice Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, Quotation Item, Purchase Order Item, Purchase Receipt Item and Supplier Quotation Item get hidden read-only `tax_rate`, `tax_amount` and `total_amount`. Sales Invoice Item also gets `customer_po_no` and `customer_po_date`, fetched from the sales order when empty, read-only, not copied, and allowed to change after submit. Purchase Invoice gets read-only `document_type`, `destination_code` and `imported_grand_total`, and Purchase Taxes and Charges gets an editable `tax_rate`.

**Evidence** [setup.py L29–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L29-L101) `get_custom_fields`; [setup.py L383–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L383-L391) `get_custom_fields`; [setup.py L410–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L410-L445) `get_custom_fields`

---

<a id="e-misc-350"></a>

### E-MISC-350 · Tax rate and amount per item for Italy

`calculation` · trigger `regional override of update_itemised_tax_data` · applies to transaction items · confidence high

For an Italian company, when the itemised tax breakup of a document is built, nothing is written if the document has no taxes or is a Purchase Invoice. Otherwise each item row gets `tax_rate` as the sum of the rates of the tax entries found under its `item_code`, rounded to the field precision (0 when none). `tax_amount` is `net_amount` times that unrounded rate divided by 100, at the precision of `net_amount`, and `total_amount` is net amount plus tax amount at its own precision.

**Conditions**

- The company country is Italy, which selects this regional override.
- The document has tax rows and is not a Purchase Invoice.

**Edge cases**

- Taxes of category Valuation are left out.
- Entries are grouped by item code (or item name) and tax description, so two tax rows with the same description count one rate only.
- A row without an item code finds no rate, because the breakup files it under the item name.

**Formula**

tax_amount = net_amount x tax_rate / 100; total_amount = net_amount + tax_amount

**Evidence** [utils.py L14–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L14-L30) `update_itemised_tax_data`; [taxes_and_totals.py L1469–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1469-L1473) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`

---

<a id="e-misc-351"></a>

### E-MISC-351 · Selecting invoices for bulk e-invoice export

`report` · trigger `api:erpnext.regional.italy.utils.export_invoices` · applies to Sales Invoice · confidence high

The bulk export is called with the report filters as JSON text. It requires permission on Sales Invoice and lists, within the user restrictions, submitted invoices (`docstatus` 1) whose `company_tax_id` is not empty, filtered by `company` and `customer` when given. A from date alone means `posting_date` on or after it, a to date alone on or before it, and both together mean between them. The button Export E-Invoices on the Electronic Invoice Register calls it with the current filter values, and shows a message instead when the report has no data.

**Refused when**

- Refused when the user may not read Sales Invoices.

**Evidence** [utils.py L33–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L33-L46) `export_invoices`; [utils.py L107–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L107-L125) `get_conditions`; [electronic_invoice_register.js L35–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.js#L35-L46) `<module>`

---

<a id="e-misc-352"></a>

### E-MISC-352 · Downloading e-invoices as one archive

`integration` · trigger `called-by:export_invoices` · applies to Sales Invoice · confidence high

The selected e-invoice attachments are written into one compressed zip held in memory, each read from the public or private file store according to its `is_private` flag and stored under its `file_name`. The response is a download named with the current date and time followed by `-einvoices.zip`.

**Edge cases**

- When no attachment matches, an empty archive is still downloaded.
- A File record whose file is missing on disk makes the export fail.

**Evidence** [utils.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L128-L141) `download_zip`; [utils.py L44–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L44-L46) `export_invoices`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-353"></a>

### E-MISC-353 · Header data of an Italian e-invoice

`defaulting` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

Before rendering, the invoice object receives the progressive number, its name without the amendment suffix, and the loaded company, company address, customer, customer address and, when `shipping_address_name` is set, shipping address. When `type_of_document` is empty, a return with `return_against` gets TD04 and the unamended name of the original, and anything else (including a return without an original) gets TD01. `transmission_format_code` is FPA12 for a public administration customer and FPR12 otherwise.

**Porting notes**

- These values are set on the in-memory document for rendering and are not saved by this function.

**Evidence** [utils.py L49–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L49-L80) `prepare_invoice`

---

<a id="e-misc-354"></a>

### E-MISC-354 · Stamp duty, exemption reason and customer orders in an e-invoice

`calculation` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

The first tax row of type Actual whose `tax_amount` is exactly 2.0 is reported as stamp duty (`stamp_duty`). Each e-invoice line, including added charge lines, whose `tax_rate` and `tax_amount` are both 0.0 takes the exemption reason of the 0.0 rate summary when one exists. Customer purchase order numbers are collected once each with the date of their first line; lines lacking a number or a date are skipped.

**Evidence** [utils.py L82–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L82-L104) `prepare_invoice`

---

<a id="e-misc-355"></a>

### E-MISC-355 · VAT summary by rate

`calculation` · trigger `called-by:prepare_invoice` · applies to Sales Invoice · confidence high

The VAT summary groups the item-wise tax details of the invoice by their tax row and walks the tax rows. Rows of type Actual are left out. Each detail adds its `amount` and `taxable_amount` to the entry keyed by its rate. If the summary is still empty after handling a tax row, an entry for rate 0.0 is added with tax 0 and the row `total` as taxable amount. Each write to the 0.0 entry replaces its exemption reason and law with those of the current tax row. Nothing is rounded here.

**Evidence** [utils.py L144–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L144-L172) `get_invoice_summary`; [utils.py L175–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L175-L192) `update_summary_details`

---

<a id="e-misc-356"></a>

### E-MISC-356 · Taxes on charges appear as extra e-invoice lines

`calculation` · trigger `called-by:get_invoice_summary` · applies to Sales Invoice · confidence high

A tax row of type On Previous Row Total or On Previous Row Amount adds an extra e-invoice line for the row it refers to (the row whose `idx` equals `row_id`; nothing is added when none matches). The line has the referred row description, quantity 1, rate, amount and net amount equal to the referred `tax_amount`, the default stock unit, and is taxed at the rate of the current row. Its tax and taxable amount are added to the rate summary, after which the item-wise details of the current row are added as usual. Only the e-invoice line list changes, not the document items.

**Formula**

line tax = referenced tax amount x rate / 100

**Evidence** [utils.py L159–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L159-L163) `get_invoice_summary`; [utils.py L195–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L195-L217) `append_row_as_charges`

---

<a id="e-misc-357"></a>

### E-MISC-357 · SWIFT code on payment schedule rows

`defaulting` · trigger `regional override of validate_regional` · applies to documents with a payment schedule · confidence high

During validation of a document of an Italian company, every row of `payment_schedule` gets `bank_account_swift_number` set from the `swift_number` of the Bank of its `bank_account`. It is cleared when there is no bank account, bank or code. This happens before, and regardless of, the Sales Invoice checks.

**Evidence** [utils.py L306–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L306-L317) `set_payment_schedule_swift_number`; [utils.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L222) `sales_invoice_validate`

**Tests cited** `TestItalyUtils.test_set_payment_schedule_swift_number_reads_bank`

---

<a id="e-misc-358"></a>

### E-MISC-358 · Italian e-invoice checks: company data

`validation` · trigger `regional override of validate_regional` · applies to Sales Invoice · confidence high

The Italian checks apply only to a Sales Invoice that is not an opening entry. In order: `company_address` must be set and complete (rule [E-MISC-369](/kb/rules/e-misc-3/#e-misc-369)); the company needs a `fiscal_regime`, which is copied to `company_fiscal_regime`; then the company `tax_id` and `fiscal_code` are copied to `company_tax_id` and `company_fiscal_code` and both must be present. The first failure stops validation.

**Conditions**

- The company country is Italy (regional override).
- The document is a Sales Invoice and `is_opening` is not Yes.

**Refused when**

- Refused when the company address is missing.
- Refused when the company address lacks postal code, city or country code.
- Refused when the company has no fiscal regime.
- Refused when the company tax id or fiscal code is missing.

**Evidence** [utils.py L224–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L224-L252) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional.caller`

---

<a id="e-misc-359"></a>

### E-MISC-359 · Italian e-invoice checks: customer data

`validation` · trigger `regional override of validate_regional` · applies to Sales Invoice · confidence high

After the company checks, a customer of type Individual needs a `fiscal_code`, a public administration customer needs a `fiscal_code`, and any other customer needs a `tax_id`. The fiscal code is copied to `customer_fiscal_code`, or the tax id overwrites `tax_id` on the invoice. `customer_address` must then be set and have postal code, city and country code.

**Refused when**

- Refused when an individual has no fiscal code.
- Refused when a public administration has no fiscal code.
- Refused when a company customer has no tax id.
- Refused when the customer address is missing.
- Refused when the customer address lacks a required part.

**Evidence** [utils.py L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L253-L282) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-360"></a>

### E-MISC-360 · Italian e-invoice checks: taxes and payment codes

`validation` · trigger `regional override of validate_regional` · applies to Sales Invoice · confidence high

The invoice needs at least one tax row, and every row with both rate and amount 0 needs a tax exemption reason. Payment schedule rows that have a mode of payment but no code receive the code of the mode of payment.

**Refused when**

- Refused when there is no tax row.
- Refused when a zero tax row has no exemption reason.

**Evidence** [utils.py L284–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L284-L303) `sales_invoice_validate`

---

<a id="e-misc-361"></a>

### E-MISC-361 · Payment method codes required on submit

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

When a Sales Invoice is submitted, nothing happens for an opening entry or when the company country is not Italy, Italia, Italian Republic or Repubblica Italiana. Otherwise each `payment_schedule` row, in order, needs a `mode_of_payment` whose Mode of Payment master has a `mode_of_payment_code`; then the e-invoice is produced and attached.

**Refused when**

- Refused when a schedule row has no mode of payment.
- Refused when the mode of payment has no payment method code.

**Edge cases**

- The code is read from the Mode of Payment master, not from the schedule row.
- The submit hook accepts four country spellings, while the validation override is registered for the region Italy only.

**Evidence** [utils.py L321–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L321-L345) `sales_invoice_on_submit`; [hooks.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L481) `<module>`; [utils.py L401–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L401-L402) `get_company_country`; [hooks.py L473–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L479) `<module>`

---

<a id="e-misc-362"></a>

### E-MISC-362 · Building and attaching the e-invoice XML

`integration` · trigger `on_submit and manual generation` · applies to Sales Invoice · confidence high

The XML is rendered from the e-invoice template with the prepared invoice and the Sales Invoice Item definition. Every ampersand in the rendered text is then replaced by its XML entity, and the result is saved as a private File named after the progressive name plus `.xml`, attached to the invoice. It runs on submit without replacing, and from manual regeneration (rule [E-MISC-364](/kb/rules/e-misc-3/#e-misc-364)) with replacing.

**Edge cases**

- An ampersand that the template had already escaped would be escaped a second time.
- Manual regeneration does not check the document status or company country on the server.

**Evidence** [utils.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L348-L375) `prepare_and_attach_invoice`; [utils.py L378–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L378-L384) `generate_single_invoice`

---

<a id="e-misc-364"></a>

### E-MISC-364 · Manual regeneration of an e-invoice

`integration` · trigger `api:erpnext.regional.italy.utils.generate_single_invoice` · applies to Sales Invoice · confidence high

The method requires permission on the invoice, regenerates the e-invoice replacing the existing attachment and returns the file address. The Generate E-Invoice button offers it on submitted invoices; the server itself does not check the document status or the company country.

**Refused when**

- Refused when the user may not access the Sales Invoice.

**Evidence** [utils.py L378–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L378-L384) `generate_single_invoice`; [italy.js L3–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L3-L9) `<module>`

---

<a id="e-misc-365"></a>

### E-MISC-365 · Removing the e-invoice on cancel

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence medium

Cancelling a Sales Invoice of an Italian company that is not an opening entry removes its e-invoice attachments.

**Porting notes**

- For an invoice without a company tax id the attachment lookup returns nothing at all rather than an empty list, so iterating it would fail.

**Evidence** [utils.py L388–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L388-L398) `sales_invoice_on_cancel`; [hooks.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L481) `<module>`

---

<a id="e-misc-366"></a>

### E-MISC-366 · Which attachments are e-invoices

`calculation` · trigger `called-by:export, cancel and replace` · applies to Sales Invoice · confidence high

Among the Files attached to the given Sales Invoices, an e-invoice is one whose `file_name` ends in `.xml` and starts with the `company_tax_id` of the invoice it is attached to, prefixed with IT when it does not already start with it. A single invoice passed without a company tax id returns no value at all; a list is assumed to contain only invoices with one.

**Evidence** [utils.py L405–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L405-L436) `get_e_invoice_attachments`

**Tests cited** `TestItalyUtils.test_get_e_invoice_attachments_finds_existing_xml`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-367"></a>

### E-MISC-367 · Deprecated item detail wrappers

`automation` · trigger `called-by:legacy callers` · applies to transaction items · confidence high

Two legacy names, for POS Profile item details and for the item warehouse, forward to the current functions with the order of the first arguments exchanged, after a deprecation warning marked for removal in version 16.

**Evidence** [deprecation_dumpster.py L142–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L142-L163) `get_item_warehouse`; [deprecation_dumpster.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L102-L120) `deprecation_warning`

---

<a id="e-misc-368"></a>

### E-MISC-368 · Where Italian checks run in document validation

`automation` · trigger `validate` · applies to accounting and trading documents · confidence high

Document validation in the accounts controller sets the company into the request flags and calls the regional validation hook, which for an Italian company is the e-invoice check. It therefore runs for every document using that controller, and the check itself decides to stop after the SWIFT codes when the document is not a Sales Invoice.

**Evidence** [accounts_controller.py L393–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L394) `AccountsController.validate`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`; [utils.py L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L226) `sales_invoice_validate`

---

<a id="e-misc-369"></a>

### E-MISC-369 · Address parts required for Italian e-invoicing

`validation` · trigger `called-by:sales_invoice_validate` · applies to Address · confidence high

An address used on an Italian e-invoice must have `pincode`, `city` and `country_code`. The first missing part refuses the invoice and names the part and the address; an address that cannot be read is treated as having none of them.

**Refused when**

- Refused when the address lacks postal code, city or country code.

**Evidence** [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`

---

<a id="e-misc-370"></a>

### E-MISC-370 · Name of an invoice without its amendment suffix

`naming` · trigger `called-by:prepare_invoice` · applies to Sales Invoice · confidence high

For the e-invoice the name of an amended document (`amended_from` set) is its name without the last hyphen separated segment. A document that was not amended, or that has no naming series or amendment field, keeps its full name.

**Evidence** [utils.py L451–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L451-L460) `get_unamended_name`

---

<a id="e-misc-371"></a>

### E-MISC-371 · Progressive number of an e-invoice file

`naming` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

When replacing and an e-invoice attachment exists, the first one is removed and its name without `.xml` is reused, the number being the part after the underscore. Otherwise a new name is drawn: the company tax id, prefixed with IT when it does not start with it, an underscore and a five digit running counter kept by the naming series of that prefix. The counter part is the progressive number.

**Porting notes**

- Removing and recreating the file is not atomic; only the first matching attachment is replaced.
- Replacing on an invoice without `company_tax_id` would fail, because the attachment lookup then returns no list.

**Evidence** [utils.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L463-L474) `get_progressive_name_and_number`

---

<a id="e-misc-372"></a>

### E-MISC-372 · Country and state codes of Italian addresses

`defaulting` · trigger `validate (document event)` · applies to Address · confidence high

On saving any Address the `country_code` is upper cased. When the address has a state, belongs to Italy (under any of four country spellings) and has a `state_code` field, the province code is looked up from the state name ignoring letter case and written to `state_code`. An unknown state name leaves the code unchanged.

**Evidence** [utils.py L477–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L477-L494) `set_state_code`; [hooks.py L494–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L494-L498) `<module>`

---
