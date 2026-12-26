---
title: "E-MISC: rules 241 to 360"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-241"></a>

### E-MISC-241 · How deprecation severity follows the removal version

`automation` · trigger `called-by:deprecated and deprecation_warning` · applies to deprecated code paths · confidence high

A deprecated function names the version in which it will be removed. That text is upper cased, unsafe characters are replaced by underscores and the matching warning class of the module is used; an unknown version maps to the framework pending deprecation warning. A call marked for version 15 raises an error, one marked for version 16 issues a visible warning, and one marked for version 17 issues a warning that is ignored by default.

**Porting notes**

- The deprecation messages are developer facing and carry no business behaviour.

**Evidence** [deprecation_dumpster.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L65-L74) `__get_deprecation_class`; [deprecation_dumpster.py L49–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L49-L62) `<module>`; [deprecation_dumpster.py L77–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L77-L99) `deprecated`; [deprecation_dumpster.py L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L87-L97) `deprecated.decorator`

---

<a id="e-misc-242"></a>

### E-MISC-242 · Deprecated itemised taxable amount

`calculation` · trigger `called-by:get_itemised_taxable_amount alias in taxes_and_totals` · applies to transaction items · confidence high

The legacy helper totals the `net_amount` of item rows per `item_code`, or per `item_name` when a row has no code, and returns the map. It is kept only for backward compatibility; the current tax breakup takes the taxable amount from the item-wise tax details.

**Evidence** [deprecation_dumpster.py L130–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L130-L139) `taxes_and_totals_get_itemised_taxable_amount`; [taxes_and_totals.py L1557–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1557-L1559) `<module>`

---

<a id="e-misc-243"></a>

### E-MISC-243 · Projects module menu definition

`data-model` · trigger `desk module configuration` · applies to Project, Task, Timesheet · confidence high

The Projects module lists Project, Task, a Gantt chart of tasks, Project Template, Project Type and Project Update; a time tracking group with Timesheet, Activity Type and Activity Cost; and the reports Daily Timesheet Summary, Project wise Stock Tracking and Project Billing Summary. It is navigation only.

**Evidence** [projects.py L4–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/config/projects.py#L4-L100) `get_data`

---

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

<a id="e-misc-253"></a>

### E-MISC-253 · Uploading a genericode file

`integration` · trigger `api:erpnext.edi.doctype.code_list.code_list_import.import_genericode` · applies to Code List · confidence high

The POST method requires create permission on Code List before reading anything. It takes the uploaded file, imports it into the list named by the request value `docname` when given, and returns the list, the stored file and the column information. A remote file address, a file that does not match the selected list and XML that cannot be parsed are each turned into a refusal.

**Refused when**

- Refused when the user may not create a Code List.
- Refused when the file address points to a remote URL.
- Refused when the file does not match the selected Code List.
- Refused when the content is not well formed XML.

**Evidence** [code_list_import.py L26–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L26-L51) `import_genericode`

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

<a id="e-misc-258"></a>

### E-MISC-258 · Starting the import of common codes

`permission` · trigger `api:erpnext.edi.doctype.code_list.code_list_import.process_genericode_import` · applies to Common Code, Code List · confidence high

The POST method requires create permission on Common Code and permission on the named Code List. The chosen code, title and description column names and the filter columns and values arrive HTML escaped from the dialog and are unescaped before matching the raw file. A missing title or description column stays unset and missing filters mean no filtering. The number of imported rows is returned.

**Refused when**

- Refused when the user may not create Common Codes.
- Refused when the user has no permission on the Code List.

**Evidence** [code_list_import.py L160–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L160-L185) `process_genericode_import`

**Tests cited** `TestCodeListImport.test_process_genericode_import_filters_on_values_with_special_characters`

---

<a id="e-misc-259"></a>

### E-MISC-259 · Columns and example values offered for import

`calculation` · trigger `called-by:import_genericode_content` · applies to Code List · confidence medium

The columns offered are the Column identifiers declared in the file followed by any undeclared identifier found in row values, HTML escaped. For each column up to three example values are taken from the first 3 rows. A column is offered as a filter when it has at most 5 distinct values, including none. Values without a SimpleValue element are skipped.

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

The link request names the site and a hash of the session user. Countries are US and CA, or with `enable_european_access` also FR, IE, NL, ES and GB. The language is the user language when it is en, fr, es or nl, else en. To update an existing link the stored access token is sent; for a new link the client id, secret and products are sent.

**Settings**

- Plaid Settings `enable_european_access`.

**Evidence** [plaid_connector.py L30–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L30-L55) `PlaidConnector.get_token_request`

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

<a id="e-misc-272"></a>

### E-MISC-272 · Link token for a new bank link

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_link_token` · applies to Plaid Settings · confidence high

The Plaid Settings form asks for a link token for linking a new bank account. The method is exposed on the document class and itself checks no permission.

**Open questions**

- Whether the framework requires read permission on the document for this form method is decided outside this code.

**Evidence** [plaid_settings.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L34-L38) `PlaidSettings.get_link_token`

---

<a id="e-misc-273"></a>

### E-MISC-273 · Plaid configuration for clients

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_plaid_configuration` · applies to Plaid Settings · confidence high

The POST method requires permission on Plaid Settings. When `enabled` is on it returns the environment, a new link token and the site name; otherwise it returns the word disabled.

**Settings**

- Plaid Settings `enabled`.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L41–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L41-L55) `get_plaid_configuration`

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

**Evidence** [plaid_settings.py L257–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L257-L285) `get_transactions`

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

<a id="e-misc-286"></a>

### E-MISC-286 · Queueing a synchronisation per linked account

`automation` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.enqueue_synchronization` · applies to Plaid Settings, Bank Account, Bank Transaction · confidence high

The POST method, also used by the Sync Now button and the scheduler, requires permission on Plaid Settings. One background job is queued for every company Bank Account with a non-empty `integration_id` that is not disabled.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L353–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L353-L368) `enqueue_synchronization`

**Tests cited** `TestPlaidSettings.test_scheduled_sync_skips_disabled_accounts`

---

<a id="e-misc-287"></a>

### E-MISC-287 · Link token for repairing a bank link

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_link_token_for_update` · applies to Bank · confidence medium

The POST method requires permission on Plaid Settings and read permission on the Bank. A Bank without an access token is refused. Otherwise a link token in update mode is returned.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.
- Refused when the user may not read the Bank.
- Refused when the Bank is not linked with the provider.

**Porting notes**

- The Bank form calls this method with the GET verb while the server accepts POST only.
- That client code also treats the pending request object as the token.

**Evidence** [plaid_settings.py L371–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L371-L383) `get_link_token_for_update`

---

<a id="e-misc-288"></a>

### E-MISC-288 · Company used when refreshing linked accounts

`defaulting` · trigger `called-by:update_bank_account_ids` · applies to Bank Account, Company · confidence high

The company is the only company when exactly one exists; otherwise the company of the Bank Account with the expected name; otherwise the user default Company. If none applies the request is refused.

**Refused when**

- Refused when no company can be determined.

**Evidence** [plaid_settings.py L386–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L386-L397) `get_company`

---

<a id="e-misc-289"></a>

### E-MISC-289 · Refreshing account ids after a link repair

`state` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.update_bank_account_ids` · applies to Bank Account · confidence high

The POST method requires permission on Plaid Settings. It loads the Bank named after the institution, derives the company from the account name joined with the institution name, and runs the same account linking as for a new link.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L400–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L400-L408) `update_bank_account_ids`

---

<a id="e-misc-290"></a>

### E-MISC-290 · Webhook address of a connector

`integration` · trigger `called-by:get_webhook_address` · applies to integrations · confidence high

The address of a connector method is its dotted path under erpnext.erpnext_integrations.connectors. On request only that path is returned. Otherwise it is a URL of the current request host, or localhost port 8000 outside a request, with the request scheme or https when forced. No caller was found in the application.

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

Every line of a setup wizard text data file becomes one translatable string with surrounding blanks removed.

**Evidence** [lines_from_txt_file.py L1–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/gettext/extractors/lines_from_txt_file.py#L1-L4) `extract`

---

<a id="e-misc-293"></a>

### E-MISC-293 · Translatable unit of measure names

`automation` · trigger `translation extraction` · applies to translation build · confidence high

From the unit of measure data file each `uom_name` is extracted, then every distinct non-empty category in sorted order. Content that is not a list yields nothing.

**Evidence** [uom_data.py L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/gettext/extractors/uom_data.py#L4-L21) `extract`

---

<a id="e-misc-294"></a>

### E-MISC-294 · Portal role given from an existing contact

`permission` · trigger `on_update of User` · applies to User, Contact, Customer, Supplier · confidence high

When a User is saved, the first Contact with the same email address is looked up. For each of its links to a Customer or a Supplier, the user gets the matching role if the user did not already have it. Nothing happens during migration or while this routine itself is setting roles.

**Porting notes**

- The guard flag is set and never reset, so later User saves in the same request are skipped.

**Evidence** [utils.py L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L4-L19) `set_default_role`; [hooks.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L451-L455) `<module>`

---

<a id="e-misc-295"></a>

### E-MISC-295 · Creating a party for a new website user

`automation` · trigger `on_session_creation` · applies to User, Contact, Customer, Supplier · confidence high

At login of a Website User, when `default_role` of Portal Settings is Customer or Supplier, the user holds that role and no such party is linked to their contact, a party of that type is created from the full name of the user together with a Contact. In every other case nothing happens. When the user already has a party of the other kind, a suffix with the party type is added to the contact name to keep it unique.

**Settings**

- Portal Settings `default_role`.

**Evidence** [utils.py L22–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L22-L59) `create_customer_or_supplier`; [hooks.py L121–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L121-L121) `<module>`

---

<a id="e-misc-296"></a>

### E-MISC-296 · Portal party record

`defaulting` · trigger `called-by:create_customer_or_supplier` · applies to Customer, Supplier · confidence high

The new party takes the full name as its name field and Individual as its type. It is inserted ignoring permissions and mandatory fields.

**Evidence** [utils.py L62–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L62-L76) `create_party`

---

<a id="e-misc-297"></a>

### E-MISC-297 · Portal contact record

`state` · trigger `called-by:create_customer_or_supplier` · applies to Contact · confidence high

A Contact is created with the full name as first name, the login as email address and primary email, and a link to the new party, ignoring permissions and mandatory fields.

**Evidence** [utils.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L79-L85) `create_party_contact`

---

<a id="e-misc-298"></a>

### E-MISC-298 · Whether a user already has a party

`calculation` · trigger `called-by:create_customer_or_supplier` · applies to Contact · confidence high

A user has a party of a type when the first Contact with their email address has a link of that document type. Without a contact the answer is no.

**Evidence** [utils.py L88–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/utils.py#L88-L96) `party_exists`

---

<a id="e-misc-299"></a>

### E-MISC-299 · No deletion of submitted or cancelled documents in Nepal

`validation` · trigger `on_trash` · applies to Sales Invoice, Payment Entry · confidence high

For a company whose country is Nepal, deleting a Sales Invoice or Payment Entry whose `docstatus` is not 0 is refused.

**Refused when**

- Deletion is refused for a non-draft document of a company in Nepal.

**Evidence** [__init__.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L12-L15) `check_deletion_permission`; [hooks.py L473–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L490) `<module>`

---

<a id="e-misc-300"></a>

### E-MISC-300 · VAT settings follow a company rename

`automation` · trigger `after_rename of Company` · applies to Company, UAE VAT Settings, South Africa VAT Settings · confidence high

When a Company is renamed, the UAE VAT Settings and South Africa VAT Settings named after the old name are renamed to the new name, ignoring permissions, unless a record with the new name already exists.

**Evidence** [__init__.py L18–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L18-L22) `rename_vat_settings`; [hooks.py L491–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L491-L493) `<module>`

**Tests cited** `TestUAEVATSettings.test_settings_follow_a_company_rename`

---

<a id="e-misc-301"></a>

### E-MISC-301 · Installing address templates

`automation` · trigger `setup wizard fixtures installation` · applies to Address Template · confidence high

During setup every address template file shipped with the application is installed; the one whose country equals the company country chosen in setup is marked default.

**Evidence** [setup.py L7–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L7-L10) `set_up_address_templates`; [install_fixtures.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/install_fixtures.py#L355-L355) `<module>`

---

<a id="e-misc-302"></a>

### E-MISC-302 · Which country each template file belongs to

`calculation` · trigger `called-by:set_up_address_templates` · applies to Address Template, Country · confidence high

Every file ending in .html in the templates folder is a template. Its file name without the extension is matched with the scrubbed names of the Country records; when no country matches, the file stem itself is used as the country name.

**Evidence** [setup.py L13–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L13-L40) `get_address_templates`; [setup.py L22–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L22-L25) `get_address_templates.country`; [setup.py L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L27-L33) `get_address_templates.get_file_content`

---

<a id="e-misc-303"></a>

### E-MISC-303 · Creating or replacing an address template

`state` · trigger `called-by:set_up_address_templates` · applies to Address Template · confidence high

When the Country does not exist the template is skipped with an error log. Otherwise the Address Template of that country is created or overwritten with the shipped text and the default flag, and saved.

**Porting notes**

- Re-running setup overwrites user changes to a shipped template.

**Evidence** [setup.py L43–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/address_template/setup.py#L43-L55) `update_address_template`

---

<a id="e-misc-304"></a>

### E-MISC-304 · Australian tax rules at setup

`defaulting` · trigger `setup wizard tax setup for Australia` · applies to Tax Rule · confidence high

Setting up an Australian company creates six Tax Rules, all used for the shopping cart. Purchase rules: AU Capital Purchase - GST for category Capital Goods Supplier with priority 10, Import &amp; GST-Free Purchase for Import / GST Free Supplier with 20, and AU Non Capital Purchase - GST for Domestic GST Supplier with 30. Sales rules: AU Sales - GST for Domestic GST Customer with 30, Export Sales - GST Free for Export Customer with 20, and AU Sales - GST Free for GST Free Customer with 10. Templates are found by title and company.

**Porting notes**

- A failure is only logged by the caller; the country setup routine for Australia does nothing.

**Evidence** [setup.py L9–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/australia/setup.py#L9-L86) `update_regional_tax_settings`; [taxes_setup.py L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L121-L131) `update_regional_tax_settings`; [setup.py L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/australia/setup.py#L5-L6) `setup`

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

<a id="e-misc-307"></a>

### E-MISC-307 · Starting the background import

`state` · trigger `api:process_file_data (import_invoices button)` · applies to Import Supplier Invoice · confidence high

The POST document method requires write permission. It sets `status` to Processing File Data, commits it, and queues the XML import on the long queue with a timeout of 3600 seconds.

**Refused when**

- Refused when the user may not write the import record.

**Evidence** [import_supplier_invoice.py L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L193-L199) `ImportSupplierInvoice.process_file_data`

---

<a id="e-misc-308"></a>

### E-MISC-308 · Outcome status of an import run

`state` · trigger `background job import_xml_data` · applies to Import Supplier Invoice · confidence high

The run counts found documents (`file_count`) and created invoices (`purchase_invoices_count`). If reading the archive raises, the error is logged and the status is Error. Otherwise the status is File Import Completed when both counts are equal, including when both are 0, and Partially Completed - Check Error Log when they differ. The record is saved and progress messages are sent.

**Evidence** [import_supplier_invoice.py L53–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L53-L75) `ImportSupplierInvoice.import_xml_data`

---

<a id="e-misc-309"></a>

### E-MISC-309 · Progress messages of an import

`integration` · trigger `called-by:import_xml_data` · applies to Import Supplier Invoice · confidence high

Progress is published in real time, with a title, message, step and total, to the user who last modified the import record.

**Evidence** [import_supplier_invoice.py L201–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L201-L206) `ImportSupplierInvoice.publish`

---

<a id="e-misc-310"></a>

### E-MISC-310 · Reading the files of the archive

`integration` · trigger `called-by:import_xml_data` · applies to Import Supplier Invoice · confidence high

The attached `zip_file` of the record is opened and every entry is processed. Entries ending in .p7m, ignoring case, are signed files and are not supported. An entry that cannot be read is skipped. Every other entry is parsed as XML and imported.

**Evidence** [import_supplier_invoice.py L77–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L77-L96) `ImportSupplierInvoice.import_zip_file`

**Tests cited** `TestImportSupplierInvoice.test_a_damaged_file_does_not_stop_the_rest`, `TestImportSupplierInvoice.test_bad_files_are_logged_and_the_rest_imported`

---

<a id="e-misc-311"></a>

### E-MISC-311 · Unreadable and signed files are counted and logged

`state` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice · confidence high

An unreadable entry and a signed entry each increase the found document count and write an error log against the import record, so the run ends as partially completed.

**Evidence** [import_supplier_invoice.py L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L98-L104) `ImportSupplierInvoice.log_unreadable_file`; [import_supplier_invoice.py L106–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L106-L113) `ImportSupplierInvoice.log_signed_file`

---

<a id="e-misc-312"></a>

### E-MISC-312 · Decoding a file of the archive

`integration` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice · confidence high

A file is decoded as UTF-8 with an optional byte order mark, else as UTF-16. When both fail an error is logged and empty content is returned.

**Edge cases**

- Empty content contains no document, so such a file is neither counted nor imported.

**Evidence** [import_supplier_invoice.py L220–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L220-L232) `get_file_content`

---

<a id="e-misc-313"></a>

### E-MISC-313 · One purchase invoice per document block, isolated

`state` · trigger `called-by:import_zip_file` · applies to Import Supplier Invoice, Purchase Invoice · confidence medium

Each general document data block (`DatiGeneraliDocumento`) of a file is counted and imported inside a savepoint: a draft Purchase Invoice is created and the source XML attached to it. Any failure rolls back that block, logs it and continues with the next; only successes increase the invoice count.

**Porting notes**

- Line items, taxes and payment terms are read from the whole file, so a file with several document blocks gives each invoice all of them.

**Evidence** [import_supplier_invoice.py L115–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L115-L131) `ImportSupplierInvoice.prepare_data_for_import`

---

<a id="e-misc-314"></a>

### E-MISC-314 · Header values read for an imported invoice

`defaulting` · trigger `called-by:prepare_data_for_import` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

From the XML the company and series of the import record are combined with the document type (TipoDocumento), the bill date (Data), the bill number (Numero) and the buying price list of the record. The invoice is a return when the document type is TD04 or TD08. Then supplier, destination code, lines, taxes and terms are read, the supplier and address are ensured, a duplicate check runs and the invoice is created.

**Refused when**

- The document is refused when it has no bill number.

**Evidence** [import_supplier_invoice.py L133–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L133-L159) `ImportSupplierInvoice.create_invoice_from_file`; [import_supplier_invoice.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L20-L21) `<module>`

**Tests cited** `TestImportSupplierInvoice.test_credit_notes_are_imported_as_returns`

---

<a id="e-misc-315"></a>

### E-MISC-315 · Which lines become invoice items

`validation` · trigger `called-by:create_invoice_from_file` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

Only detail lines that carry both a unit price (PrezzoUnitario) and a line total (PrezzoTotale) become items.

**Evidence** [import_supplier_invoice.py L161–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L161-L164) `ImportSupplierInvoice.prepare_items_for_invoice`

---

<a id="e-misc-316"></a>

### E-MISC-316 · Quantity, rate and text of an imported line

`calculation` · trigger `called-by:prepare_items_for_invoice` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

The quantity is Quantita, or 1 when absent. It is made negative when the invoice is a return or both unit price and line total are negative. When the line carries a discount or surcharge block and the quantity is not zero, the rate is the line total divided by the quantity; otherwise it is the unit price. The absolute rate is stored. The description has every run of non alphanumeric characters replaced by a hyphen, and the item name is its first 140 characters.

**Formula**

rate = |line total / quantity| with discount or surcharge, else |unit price|

**Evidence** [import_supplier_invoice.py L166–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L166-L191) `ImportSupplierInvoice.append_item`

**Tests cited** `TestImportSupplierInvoice.test_line_surcharges_and_amount_discounts`, `TestImportSupplierInvoice.test_each_line_has_its_own_qty_and_uom`

---

<a id="e-misc-317"></a>

### E-MISC-317 · Item, unit and tax rate of an imported line

`defaulting` · trigger `called-by:prepare_items_for_invoice` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

Every imported line uses the single `item_code` chosen on the import record, conversion factor 1, the unit of measure from UnitaMisura (created when unknown) or else the default stock unit, and the VAT percentage AliquotaIVA or 0.

**Evidence** [import_supplier_invoice.py L166–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L166-L191) `ImportSupplierInvoice.append_item`; [import_supplier_invoice.py L58–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L58-L58) `ImportSupplierInvoice.import_xml_data`

---

<a id="e-misc-318"></a>

### E-MISC-318 · Attaching the source file to the invoice

`state` · trigger `called-by:prepare_data_for_import` · applies to File, Purchase Invoice · confidence high

The source XML is stored as a private File attached to the new Purchase Invoice under its archive name, ignoring permissions.

**Evidence** [import_supplier_invoice.py L209–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L209-L217) `attach_file_to_invoice`

---

<a id="e-misc-319"></a>

### E-MISC-319 · Seller data read from the file

`defaulting` · trigger `called-by:create_invoice_from_file` · applies to Supplier, Address · confidence high

The seller block gives the `tax_id` as country code followed by the identification code, the fiscal code and fiscal regime when present, the name from Denominazione or from first and last name, street, city, province when present, postal code and country.

**Evidence** [import_supplier_invoice.py L235–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L235-L261) `get_supplier_details`

**Tests cited** `TestImportSupplierInvoice.test_seller_is_matched_by_vat_number_not_by_name`

---

<a id="e-misc-320"></a>

### E-MISC-320 · Country codes must be known

`validation` · trigger `called-by:get_supplier_details` · applies to Country · confidence high

The country code of the seller address is matched with the `code` of a Country; an unknown code refuses the document.

**Refused when**

- Refused when the country code matches no Country.

**Evidence** [import_supplier_invoice.py L472–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L472-L477) `get_country`

---

<a id="e-misc-321"></a>

### E-MISC-321 · Taxes of an imported invoice

`calculation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

Each VAT summary block (DatiRiepilogo) with a rate becomes a tax row of type Actual on the `tax_account` of the import record. The description is EsigibilitaIVA or the text None, the rate is AliquotaIVA, and the amount is Imposta or 0; for a return it is made negative.

**Evidence** [import_supplier_invoice.py L264–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L264-L284) `get_taxes_from_file`

---

<a id="e-misc-322"></a>

### E-MISC-322 · Payment terms of an imported invoice

`defaulting` · trigger `called-by:create_invoice_from_file` · applies to Payment Schedule · confidence high

Each payment detail gives a term. The payment method code is kept with its Italian label as code-label when known, else empty. The due date is the one in the file or today. The IBAN is taken when present, and the amount is ImportoPagamento.

**Evidence** [import_supplier_invoice.py L287–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L287-L307) `get_payment_terms_from_file`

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

A Supplier with the same `tax_id` is reused, whatever its name. When it has no Contact, one is created whose first name is the first 30 characters of the seller name.

**Evidence** [import_supplier_invoice.py L318–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L318-L337) `create_supplier`

**Tests cited** `TestImportSupplierInvoice.test_reimporting_a_file_does_not_duplicate_the_supplier_masters`

---

<a id="e-misc-325"></a>

### E-MISC-325 · Creating a new supplier from the file

`state` · trigger `called-by:create_invoice_from_file` · applies to Supplier, Contact · confidence high

When no supplier has the tax id, a Supplier is created with the seller name, the `supplier_group` of the import record, tax id, fiscal code and fiscal regime, ignoring permissions, and a Contact is created for it. When the name is already taken a numbered name is used.

**Porting notes**

- The intended unescaping of the ampersand entity in the name replaces only its first four characters and leaves the semicolon.

**Evidence** [import_supplier_invoice.py L338–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L338-L355) `create_supplier`; [import_supplier_invoice.py L358–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L358-L360) `get_unique_supplier_name`

---

<a id="e-misc-326"></a>

### E-MISC-326 · Reusing or adding the supplier address

`state` · trigger `called-by:create_invoice_from_file` · applies to Address · confidence high

Without a street line no address is made. Otherwise an address is built with the city or Not Provided and with province, postal code and country when present. An existing address of the supplier with the same street line and postal code is reused; else the new one is linked to the supplier as a Billing address, ignoring permissions and mandatory fields.

**Evidence** [import_supplier_invoice.py L363–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L363-L400) `create_address`

---

<a id="e-misc-327"></a>

### E-MISC-327 · An invoice may not be imported twice

`validation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The document is refused when a Purchase Invoice that is not cancelled already exists with the same company, supplier, return flag, `bill_no` and `bill_date`.

**Refused when**

- Refused when the supplier invoice has already been imported.

**Evidence** [import_supplier_invoice.py L403–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L403-L420) `validate_invoice_not_imported`

**Tests cited** `TestImportSupplierInvoice.test_same_bill_number_is_imported_for_another_company_or_as_a_credit_note`

---

<a id="e-misc-328"></a>

### E-MISC-328 · Creating the draft purchase invoice

`state` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The invoice is created as a draft in the company currency with today as posting date, the series, supplier, return flag, bill number and date, price list, destination code, document type, items and taxes, and with rounded total disabled. Missing values are filled by the standard routine and it is inserted ignoring mandatory fields.

**Evidence** [import_supplier_invoice.py L423–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L423-L446) `create_purchase_invoice`

**Tests cited** `TestImportSupplierInvoice.test_accounts_user_can_import_a_file_from_a_new_supplier`

---

<a id="e-misc-329"></a>

### E-MISC-329 · Payment schedule reconciled to the calculated total

`calculation` · trigger `called-by:create_invoice_from_file` · applies to Purchase Invoice · confidence high

The file payment amounts are added up and stored as `imported_grand_total`. The payment schedule is rebuilt from the file terms; when the sum differs from the calculated `grand_total`, the whole difference is subtracted from the first term so that the schedule matches the invoice. The invoice is saved again.

**Formula**

first term = first file amount - (sum of file amounts - grand total)

**Evidence** [import_supplier_invoice.py L448–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L448-L469) `create_purchase_invoice`

---

<a id="e-misc-330"></a>

### E-MISC-330 · Unknown units of measure are created

`defaulting` · trigger `called-by:append_item` · applies to UOM · confidence high

A unit named in the file is matched by `uom_name`; when none matches a new unit of measure is created ignoring permissions.

**Evidence** [import_supplier_invoice.py L480–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L480-L488) `create_uom`

---

<a id="e-misc-331"></a>

### E-MISC-331 · PAN of a certificate follows the supplier

`defaulting` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

When the supplier has a `tax_id`, it is written into `pan_no` of the certificate on save, both for new and for unused certificates. A certificate already used keeps its PAN, and a supplier without a tax id leaves the typed value.

**Evidence** [lower_deduction_certificate.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L56-L62) `LowerDeductionCertificate.set_pan_from_supplier`; [tax_withholding_category.py L253–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L253-L255) `get_tax_id_for_party`; [lower_deduction_certificate.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L45-L50) `LowerDeductionCertificate.validate`

**Tests cited** `TestLowerDeductionCertificate.test_pan_follows_the_supplier`

---

<a id="e-misc-332"></a>

### E-MISC-332 · Certificate validity dates

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

`valid_upto` may not be earlier than `valid_from`, and both dates must lie inside the chosen `fiscal_year`, its start and end days included.

**Refused when**

- Refused when the end date is before the start date.
- Refused when the start date is outside the fiscal year.
- Refused when the end date is outside the fiscal year.

**Evidence** [lower_deduction_certificate.py L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L64-L74) `LowerDeductionCertificate.validate_dates`

---

<a id="e-misc-333"></a>

### E-MISC-333 · Certificate rate and limit

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

The `rate` must be at least 0 and less than 100, and `certificate_limit` must be greater than 0; missing values count as 0.

**Refused when**

- Refused when the rate is below 0 or 100 or more.
- Refused when the limit is 0 or less.

**Evidence** [lower_deduction_certificate.py L76–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L76-L80) `LowerDeductionCertificate.validate_rate_and_limit`

**Tests cited** `TestLowerDeductionCertificate.test_rate_and_limit_must_be_in_range`

---

<a id="e-misc-334"></a>

### E-MISC-334 · No overlapping certificates

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

A certificate is refused when another certificate of the same supplier, `tax_withholding_category` and company has an overlapping period: its start or end falls within the other period, ends included, or it contains the other period completely.

**Refused when**

- Refused when an overlapping certificate exists.

**Porting notes**

- Only one other certificate is fetched and compared, so an overlap with a second one can be missed.

**Evidence** [lower_deduction_certificate.py L82–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L82-L102) `LowerDeductionCertificate.validate_supplier_against_tax_category`; [lower_deduction_certificate.py L104–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L104-L113) `LowerDeductionCertificate.are_dates_overlapping`

---

<a id="e-misc-335"></a>

### E-MISC-335 · Used certificates are frozen

`validation` · trigger `validate` · applies to Lower Deduction Certificate · India-specific · confidence high

Once a certificate is used, its company, supplier, tax withholding category, PAN, rate and validity dates cannot be changed. Other fields, such as the certificate limit, stay editable.

**Refused when**

- Refused when a fixed field of a used certificate is changed, naming the fields.

**Evidence** [lower_deduction_certificate.py L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L115-L127) `LowerDeductionCertificate.validate_changes_after_use`; [lower_deduction_certificate.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L13-L21) `<module>`; [lower_deduction_certificate.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L33-L33) `LowerDeductionCertificate`

**Tests cited** `TestLowerDeductionCertificate.test_used_certificate_cannot_be_changed_or_deleted`

---

<a id="e-misc-336"></a>

### E-MISC-336 · Used certificates cannot be deleted

`validation` · trigger `on_trash` · applies to Lower Deduction Certificate · India-specific · confidence high

A certificate counts as used when a submitted Tax Withholding Entry names it. A used certificate cannot be deleted.

**Refused when**

- Deletion is refused when tax withholding entries use the certificate.

**Evidence** [lower_deduction_certificate.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L52-L54) `LowerDeductionCertificate.on_trash`; [lower_deduction_certificate.py L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L129-L134) `LowerDeductionCertificate.is_used`

**Tests cited** `TestLowerDeductionCertificate.test_used_certificate_cannot_be_changed_or_deleted`

---

<a id="e-misc-337"></a>

### E-MISC-337 · South Africa VAT settings keep their company

`validation` · trigger `validate` · applies to South Africa VAT Settings · confidence high

The settings are looked up by company name, so the `company` of an existing record cannot be changed. The validation then checks the region and the accounts.

**Refused when**

- Refused when the company of saved settings is changed.

**Evidence** [south_africa_vat_settings.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L33-L40) `SouthAfricaVATSettings.validate_company_unchanged`; [south_africa_vat_settings.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L28-L31) `SouthAfricaVATSettings.validate`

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

Every row of `vat_accounts` needs an account, no account may appear twice, and each account must belong to the settings company and not be a group account.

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

When a company is set, its country must be United Arab Emirates.

**Refused when**

- Refused when the company is not in the United Arab Emirates.

**Evidence** [uae_vat_settings.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L30-L32) `UAEVATSettings.validate_company_region`; [uae_vat_settings.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L26-L28) `UAEVATSettings.validate`

**Tests cited** `TestUAEVATSettings.test_settings_accept_only_ledger_accounts_of_a_uae_company`

---

<a id="e-misc-341"></a>

### E-MISC-341 · UAE VAT account rows

`validation` · trigger `validate` · applies to UAE VAT Settings · confidence high

Every row of `uae_vat_accounts` needs an account, no account may appear twice, and each account must belong to the settings company and not be a group account.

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

Setting up a company whose country is Italy creates or updates the Italian custom fields, enables the electronic invoice register report and grants permissions on Import Supplier Invoice.

**Refused when**

- Company setup is refused when the country setup routine fails for any reason other than a missing module.

**Evidence** [setup.py L19–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L19-L22) `setup`; [setup.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L25-L26) `make_custom_fields`; [company.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L965-L977) `install_country_fixtures`

---

<a id="e-misc-343"></a>

### E-MISC-343 · Italian electronic invoice register

`report` · trigger `called-by:setup` · applies to Electronic Invoice Register · confidence high

Setup enables the report Electronic Invoice Register and, when it has no custom role record yet, gives it to Accounts User and Accounts Manager.

**Evidence** [setup.py L468–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L468-L477) `setup_report`

---

<a id="e-misc-344"></a>

### E-MISC-344 · Permissions on the supplier invoice import

`permission` · trigger `called-by:setup` · applies to Import Supplier Invoice · confidence high

Italian setup adds level 0 permissions for All, Accounts Manager, Accounts User, Purchase User and Auditor. The last four may print and report; Accounts Manager and Accounts User may also write and create; only Accounts Manager may delete. Accounts Manager also receives write and create at permission level 1.

**Evidence** [setup.py L480–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L480-L496) `add_permissions`

---

<a id="e-misc-345"></a>

### E-MISC-345 · Italian e-invoicing fields on the company

`data-model` · trigger `called-by:get_custom_fields` · applies to Company · confidence high

The company gets `fiscal_regime`, `fiscal_code`, `vat_collectability`, the registrar office province (length 2), registration number (length 20), share capital, number of members (SU sole member or SM several) and liquidation state (LS in liquidation or LN not).

**Evidence** [setup.py L103–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L103-L185) `get_custom_fields`

---

<a id="e-misc-346"></a>

### E-MISC-346 · Italian fields on parties, addresses and taxes

`data-model` · trigger `called-by:get_custom_fields` · applies to Customer, Supplier, Address, Sales Taxes and Charges · confidence high

Customer gets fiscal code, recipient code (default 0000000), certified mail address, a public administration flag for companies and first and last name for non companies. Supplier gets read-only fiscal code and fiscal regime RF01 to RF19 without RF03. Address gets `country_code`, fetched from the country, and `state_code`. A sales tax row gets an exemption reason and law, shown when its type is not Actual and its rate is 0.

**Evidence** [setup.py L186–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L186-L254) `get_custom_fields`; [setup.py L392–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L392-L409) `get_custom_fields`; [setup.py L446–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L446-L464) `get_custom_fields`

---

<a id="e-misc-347"></a>

### E-MISC-347 · Italian payment fields

`data-model` · trigger `called-by:get_custom_fields` · applies to Mode of Payment, Payment Schedule · confidence high

Mode of Payment gets a payment method code. Each Payment Schedule row gets that code fetched from its mode of payment and read-only, a bank account, the bank name, account number and IBAN fetched from it, and a read-only SWIFT code.

**Evidence** [setup.py L255–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L255-L323) `get_custom_fields`

---

<a id="e-misc-348"></a>

### E-MISC-348 · Italian fields on sales invoices

`data-model` · trigger `called-by:get_custom_fields` · applies to Sales Invoice · confidence high

Sales Invoice gets VAT collectability fetched from the company, read-only company fiscal code and regime, a read-only customer fiscal code fetched from the customer, and a type of document chosen from TD01 to TD06 and TD16 to TD27.

**Evidence** [setup.py L324–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L324-L382) `get_custom_fields`

---

<a id="e-misc-349"></a>

### E-MISC-349 · Italian fields on transaction items and purchase invoices

`data-model` · trigger `called-by:get_custom_fields` · applies to transaction items, Purchase Invoice · confidence high

The item rows of purchase and sales documents get hidden read-only `tax_rate`, `tax_amount` and `total_amount`. Sales Invoice items also get customer purchase order number and date fetched from the sales order when empty and editable after submit. Purchase Invoice gets read-only `document_type`, `destination_code` and `imported_grand_total`, and purchase tax rows get `tax_rate`.

**Evidence** [setup.py L29–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L29-L101) `get_custom_fields`; [setup.py L383–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L383-L391) `get_custom_fields`; [setup.py L410–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/setup.py#L410-L445) `get_custom_fields`

---

<a id="e-misc-350"></a>

### E-MISC-350 · Tax rate and amount per item for Italy

`calculation` · trigger `regional override of update_itemised_tax_data` · applies to transaction items · confidence high

For an Italian company, when the itemised tax breakup is built, each item row of a document with taxes, except Purchase Invoice, gets `tax_rate` as the sum of the rates of all taxes that apply to its `item_code`, rounded to the field precision (0 when none). `tax_amount` is the net amount times that rate divided by 100 at net amount precision, and `total_amount` is net amount plus tax.

**Edge cases**

- Valuation only taxes are left out, and a row without an item code finds no rate.

**Formula**

tax_amount = net_amount x tax_rate / 100; total_amount = net_amount + tax_amount

**Evidence** [utils.py L14–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L14-L30) `update_itemised_tax_data`; [taxes_and_totals.py L1469–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1469-L1473) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`

---

<a id="e-misc-351"></a>

### E-MISC-351 · Selecting invoices for bulk e-invoice export

`report` · trigger `api:erpnext.regional.italy.utils.export_invoices` · applies to Sales Invoice · confidence high

The export requires permission on Sales Invoice and lists, within the user restrictions, submitted invoices (`docstatus` 1) with a company tax id, filtered by company and customer when given. A from date alone means posting date on or after it, a to date alone on or before it, and both mean between them.

**Refused when**

- Refused when the user may not read Sales Invoices.

**Evidence** [utils.py L33–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L33-L46) `export_invoices`; [utils.py L107–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L107-L125) `get_conditions`; [electronic_invoice_register.js L42–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.js#L42-L47) `<module>`

---

<a id="e-misc-352"></a>

### E-MISC-352 · Downloading e-invoices as one archive

`integration` · trigger `called-by:export_invoices` · applies to Sales Invoice · confidence high

The e-invoice attachments of the selected invoices are zipped from the file store, using their file name and privacy flag, and returned as a download named with the current date and time followed by -einvoices.zip.

**Evidence** [utils.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L128-L141) `download_zip`; [utils.py L44–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L44-L46) `export_invoices`

---

<a id="e-misc-353"></a>

### E-MISC-353 · Header data of an Italian e-invoice

`defaulting` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

The invoice is given the progressive number, its name without the amendment suffix, the company and its address, the customer, customer address and shipping address. Without a `type_of_document` a return with `return_against` is TD04 and carries the original name, and anything else is TD01. The transmission format is FPA12 for a public administration and FPR12 otherwise.

**Evidence** [utils.py L49–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L49-L80) `prepare_invoice`

---

<a id="e-misc-354"></a>

### E-MISC-354 · Stamp duty, exemption reason and customer orders in an e-invoice

`calculation` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

The first tax row of type Actual with an amount of exactly 2.0 is reported as stamp duty. An item with zero tax rate and amount takes the exemption reason of the 0.0 rate summary. Customer purchase order numbers with their dates are collected once each.

**Evidence** [utils.py L82–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L82-L104) `prepare_invoice`

---

<a id="e-misc-355"></a>

### E-MISC-355 · VAT summary by rate

`calculation` · trigger `called-by:prepare_invoice` · applies to Sales Invoice · confidence high

Item-wise tax details are grouped by tax row. Tax rows of type Actual are left out of the summary. Each detail adds its amount and taxable amount to the entry of its rate. While the summary is still empty after a tax row, a zero rate entry is added with amount 0 and the row total as taxable amount. The zero rate entry carries the exemption reason and law of the last tax row written to it.

**Evidence** [utils.py L144–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L144-L172) `get_invoice_summary`; [utils.py L175–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L175-L192) `update_summary_details`

---

<a id="e-misc-356"></a>

### E-MISC-356 · Taxes on charges appear as extra e-invoice lines

`calculation` · trigger `called-by:get_invoice_summary` · applies to Sales Invoice · confidence high

A tax of type On Previous Row Total or On Previous Row Amount adds a line representing the referenced tax row, found by its position `row_id`: quantity 1, rate and net amount equal to the referenced tax amount, taxed at the rate of the current tax. The resulting tax amount and taxable amount are added to the summary. The line exists only in the e-invoice data.

**Formula**

line tax = referenced tax amount x rate / 100

**Evidence** [utils.py L159–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L159-L163) `get_invoice_summary`; [utils.py L195–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L195-L217) `append_row_as_charges`

---

<a id="e-misc-357"></a>

### E-MISC-357 · SWIFT code on payment schedule rows

`defaulting` · trigger `regional override of validate_regional` · applies to documents with a payment schedule · confidence high

On validation of documents of an Italian company, each payment schedule row gets the `swift_number` of the Bank behind its bank account, or nothing when there is no account or bank.

**Evidence** [utils.py L306–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L306-L317) `set_payment_schedule_swift_number`; [utils.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L222) `sales_invoice_validate`

**Tests cited** `TestItalyUtils.test_set_payment_schedule_swift_number_reads_bank`

---

<a id="e-misc-358"></a>

### E-MISC-358 · Italian e-invoice checks: company data

`validation` · trigger `regional override of validate_regional` · applies to Sales Invoice · confidence high

For a Sales Invoice that is not an opening entry, an Italian company needs a company address with postal code, city and country code, a fiscal regime, and both tax id and fiscal code. The regime, tax id and fiscal code are copied onto the invoice.

**Refused when**

- Refused when the company address is missing.
- Refused when the company has no fiscal regime.
- Refused when the company tax id or fiscal code is missing.
- Refused when the company address lacks a required part.

**Evidence** [utils.py L224–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L224-L252) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional.caller`

---

<a id="e-misc-359"></a>

### E-MISC-359 · Italian e-invoice checks: customer data

`validation` · trigger `regional override of validate_regional` · applies to Sales Invoice · confidence high

An individual customer needs a fiscal code, a public administration customer needs a fiscal code, and any other customer needs a tax id; the value is copied onto the invoice. A customer address with postal code, city and country code is also required.

**Refused when**

- Refused when an individual has no fiscal code.
- Refused when a public administration has no fiscal code.
- Refused when a company customer has no tax id.
- Refused when the customer address is missing.
- Refused when the customer address lacks a required part.

**Evidence** [utils.py L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L253-L282) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`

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
