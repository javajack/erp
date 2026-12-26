---
title: "F-MODEL: rules 361 to 480"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-361"></a>

### F-MODEL-361 · Which field names a user may read

`permission` · trigger `called-by: queries and serialisation (get_permitted_fieldnames)` · applies to all documents · confidence high

A child type needs a parent type or nothing is permitted. An empty permission type means select if the user only has select, else read; select uses the select list. A type with no permission rows allows all value fields. Otherwise fields whose level the user holds; if level 0 is missing for read or select but some record of the type is shared with the user for read, level 0 is added.

**Evidence** [meta.py L700–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L700-L730) `Meta.get_permitted_fieldnames`

---

<a id="f-model-362"></a>

### F-MODEL-362 · Fields visible with select-only permission

`permission` · trigger `called-by: Meta.get_permitted_fieldnames` · applies to all documents · confidence high

Search fields are allowed; if links show titles and a title field exists, it is added when at level 0 (and not excluded virtual), otherwise removed.

**Evidence** [meta.py L734–744](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L734-L744) `Meta.get_select_fieldnames`

---

<a id="f-model-363"></a>

### F-MODEL-363 · Permission levels held for a type

`permission` · trigger `called-by: field restrictions` · applies to all documents · confidence high

The distinct levels of permission rows (of the parent type for child tables) matching the user's roles and the permission type, read by default.

**Evidence** [meta.py L747–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L747-L754) `Meta.get_permlevel_access`; [meta.py L757–763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L757-L763) `Meta.get_permissions`

---

<a id="f-model-364"></a>

### F-MODEL-364 · Dashboard data of a type

`integration` · trigger `called-by: form dashboard` · applies to all documents · confidence high

Non-custom types start from their dashboard module's data; configured links are added, then `override_doctype_dashboards` hooks transform the data.

**Evidence** [meta.py L772–787](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L772-L787) `Meta.get_dashboard_data`

---

<a id="f-model-365"></a>

### F-MODEL-365 · Grouping dashboard links

`data-model` · trigger `called-by: Meta.get_dashboard_data` · applies to all documents · confidence high

Hidden links are skipped. Each link joins the group with the same translated label or creates one; its item is the parent type for child links, else the linked type, with the field name recorded for direct links. Direct links become non-standard field names, child links internal links; the first link field name becomes the default.

**Evidence** [meta.py L793–844](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L793-L844) `Meta.add_doctype_links`

---

<a id="f-model-366"></a>

### F-MODEL-366 · Templates and tree detection

`data-model` · trigger `called-by: website and tree views` · applies to all documents · confidence high

Row and list templates are used when the template file exists. A type is a tree when it has both `lft` and `rgt` fields.

**Evidence** [meta.py L854–861](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L854-L861) `Meta.get_web_template`; [meta.py L847–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L847-L847) `Meta.get_row_template`; [meta.py L850–850](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L850-L850) `Meta.get_list_template`; [meta.py L863–864](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L863-L864) `Meta.is_nested_set`

---

<a id="f-model-367"></a>

### F-MODEL-367 · Parent type of a child type and renaming a field record

`data-model` · trigger `called-by: tooling` · applies to all documents · confidence high

For a child type the first type with a table field pointing at it is returned, else empty. A field definition record's field name can be overwritten directly.

**Evidence** [meta.py L871–881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L871-L881) `get_parent_dt`; [meta.py L885–885](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L885-L885) `set_fieldname`

---

<a id="f-model-368"></a>

### F-MODEL-368 · Currency of a money field

`calculation` · trigger `called-by: precision (get_field_currency)` · applies to all documents · confidence high

Without field options or a document, there is none. An option of the form type:link:field reads that field of the linked record. Otherwise the option names a currency field on the row, else on the parent record (stored value, then in-memory parent). Results are cached per request by document.

**Evidence** [meta.py L892–937](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L892-L937) `get_field_currency`

---

<a id="f-model-369"></a>

### F-MODEL-369 · Precision of numeric fields

`calculation` · trigger `called-by: Document.precision and reports` · applies to all documents · confidence high

A field precision wins. Currency fields use the currency precision setting, else the number format (the currency's own format if `use_number_format_from_currency`). Others use `float_precision`, or 3.

**Settings**

- `float_precision`, `use_number_format_from_currency`.

**Evidence** [meta.py L942–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L942-L954) `get_field_precision`; [meta.py L962–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L962-L967) `get_precision_from_currency_format`

---

<a id="f-model-370"></a>

### F-MODEL-370 · Standard definitions for system fields

`data-model` · trigger `called-by: formatting and fetching` · applies to all documents · confidence high

System fields have implied types: creation and modified are Datetime, idx and docstatus Int, owner and modified_by links to User, the others Data.

**Evidence** [meta.py L971–981](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L971-L981) `get_default_df`

---

<a id="f-model-371"></a>

### F-MODEL-371 · Dropping unused database columns

`data-model` · trigger `called-by: maintenance command (trim_tables)` · applies to all documents · confidence high

For each non-Single, non-virtual type (or one given), columns without a value-bearing field are removed, keeping standard, optional and child linkage columns, names starting with an underscore and generated columns. A dry run only lists. Missing tables and other errors are reported and skipped.

**Evidence** [meta.py L993–1012](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L993-L1012) `trim_tables`; [meta.py L1016–1038](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1016-L1038) `trim_table`; [meta.py L1029–1029](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1029-L1029) `trim_table.is_internal`

---

<a id="f-model-372"></a>

### F-MODEL-372 · Serialising metadata

`data-model` · trigger `called-by: Meta.as_dict` · applies to all documents · confidence high

Cached properties are omitted; lists of documents are serialised recursively; other values are kept when serialisable (nulls kept unless excluded); the DocType table lists default to empty.

**Evidence** [meta.py L1078–1099](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1078-L1099) `_serialize`

---

<a id="f-model-373"></a>

### F-MODEL-373 · Naming series without digits gets five

`naming` · trigger `called-by: NamingSeries` · applies to all documents · confidence high

A series pattern containing no hash sign has a dot and five hash signs appended.

**Evidence** [naming.py L52–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L52-L56) `NamingSeries.__init__`

---

<a id="f-model-374"></a>

### F-MODEL-374 · Naming series syntax validation

`validation` · trigger `called-by: generate_next_name and naming settings` · applies to all documents · confidence high

A series must contain a dot, use only word characters, spaces, hyphen, slash, dot, hash and braces, and have a dot before its hash signs.

**Refused when**

- No dot.
- Disallowed characters.
- Hashes not preceded by a dot.

**Evidence** [naming.py L59–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L59-L79) `NamingSeries.validate`; [naming.py L24–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L24) `<module>`

---

<a id="f-model-375"></a>

### F-MODEL-375 · Generating a name from a series

`naming` · trigger `called-by: make_autoname` · applies to all documents · confidence high

Unless validation is disabled the series is validated, split at dots and parsed with the document.

**Evidence** [naming.py L82–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L82-L86) `NamingSeries.generate_next_name`

---

<a id="f-model-376"></a>

### F-MODEL-376 · Counter prefix of a series

`naming` · trigger `called-by: counter maintenance` · applies to all documents · confidence high

The prefix under which the counter is stored is what precedes the first hash group after all date and field parts are resolved.

**Refused when**

- The series yields no counter part: refused as invalid.

**Evidence** [naming.py L94–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L94-L110) `NamingSeries.get_prefix`; [naming.py L97–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L97-L99) `NamingSeries.get_prefix.fake_counter_backend`

---

<a id="f-model-377"></a>

### F-MODEL-377 · Series preview, reading and setting the counter

`naming` · trigger `api/called-by: document naming settings` · applies to all documents · confidence high

Preview shows three names with counts 1 to 3 without touching counters. The current value is read with a row lock. Setting the counter creates the row with 0 if missing, then writes the new integer.

**Evidence** [naming.py L114–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L114-L124) `NamingSeries.get_preview`; [naming.py L128–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L128-L135) `NamingSeries.update_counter`; [naming.py L138–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L138-L139) `NamingSeries.get_current_value`

---

<a id="f-model-378"></a>

### F-MODEL-378 · Name assignment: event, clearing, sequence and UUID

`naming` · trigger `called-by: Document.set_new_name, child naming` · applies to all documents · confidence high

`before_naming` runs. Any preset name is cleared unless the rule is prompt or uuid or data is being imported. Autoincrement types take the next sequence value and stop. UUID types generate a version 7 UUID when empty, stringify a UUID object, or validate a string, and stop.

**Refused when**

- A supplied string is not a UUID: refused.

**Evidence** [naming.py L154–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L176) `set_new_name`; [naming.py L205–208](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L205-L208) `is_autoincremented`

---

<a id="f-model-379"></a>

### F-MODEL-379 · Name assignment precedence

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

Then: an amended document takes the amendment name if one results; otherwise a Single takes its type name. If still unnamed, naming rules are tried, then the controller `autoname`, then the type's naming option, then a random hash. The result is validated.

**Porting notes**

- A Single with amended_from would skip the Single branch.

**Evidence** [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`

---

<a id="f-model-380"></a>

### F-MODEL-380 · Naming options of a type

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

The option is matched case-insensitively by prefix: field:, naming_series:, prompt, format:; any other containing a hash is a series pattern. A field: rule that yields nothing is refused.

**Refused when**

- The naming source field is empty: it is required.

**Evidence** [naming.py L216–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L216-L234) `set_name_from_naming_options`

---

<a id="f-model-381"></a>

### F-MODEL-381 · Field and prompt naming

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

A field rule uses the trimmed string value of the field after the prefix. A prompt rule requires the name to be already set.

**Refused when**

- Prompt type with no name: the user is asked to set it.

**Evidence** [naming.py L589–590](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L589-L590) `_field_autoname`; [naming.py L599–600](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L599-L600) `_prompt_autoname`

---

<a id="f-model-382"></a>

### F-MODEL-382 · Format naming

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

In the pattern after the first colon, each braced item is replaced by parsing it as a series part (date code, field or counter); other text is literal.

**Evidence** [naming.py L611–621](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L611-L621) `_format_autoname`; [naming.py L615–616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L615-L616) `_format_autoname.get_param_value_for_match`; [naming.py L25–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L25-L25) `<module>`

---

<a id="f-model-383"></a>

### F-MODEL-383 · Configurable naming rules by priority

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

Log types, DocType row types, DefaultValue and Patch Log are excluded. Enabled Document Naming Rules of the type are applied from highest priority until one yields a name.

**Evidence** [naming.py L243–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L243-L258) `set_naming_from_document_naming_rule`

---

<a id="f-model-384"></a>

### F-MODEL-384 · Naming series property

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

An empty `naming_series` takes the first non-empty option of the field. The name is generated from the series with a dot and five hashes appended (only the first hash group is used).

**Refused when**

- No series available: naming series is mandatory.

**Evidence** [naming.py L263–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L263-L269) `set_name_by_naming_series`; [naming.py L495–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L495-L501) `get_default_naming_series`; [naming.py L356–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L356-L360) `parse_naming_series`

---

<a id="f-model-385"></a>

### F-MODEL-385 · Random hash names

`naming` · trigger `called-by: make_autoname with key hash` · applies to all documents · confidence high

The 10-character name is a session character, three base-32 characters of the time in tenths of a second wrapping every 32 to the fourth power, and seven random base-32 characters, cut to 10. Series keys go to the series generator.

**Evidence** [naming.py L290–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L294) `make_autoname`; [naming.py L298–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L298-L308) `_get_timestamp_prefix`; [naming.py L322–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L322-L324) `_generate_random_string`

---

<a id="f-model-386"></a>

### F-MODEL-386 · Parsing series parts

`naming` · trigger `called-by: all series naming` · applies to all documents · confidence high

Parts are concatenated; empty parts skipped. The first hash group takes a counter keyed by the text so far, later hash groups yield nothing. Apps may register custom parsers per token (the hooks take precedence). YY, MM, DD, YYYY, JJJ are current-date codes, WW the week, timestamp the current time; a braced or existing field name takes the document value; anything else is literal. Whole floats are written without decimals.

**Porting notes**

- Dates come from the current time, not the posting date, unless a custom parser uses the document.

**Evidence** [naming.py L346–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L346-L390) `parse_naming_series`; [naming.py L395–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L395-L395) `has_custom_parser`; [naming.py L29–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L29-L37) `<module>`

---

<a id="f-model-387"></a>

### F-MODEL-387 · Week number at year boundaries

`calculation` · trigger `called-by: parse_naming_series` · applies to all documents · confidence high

The ISO week is used, except that in January a week of 52 or more becomes 00 and in December a week of 1 becomes 53.

**Evidence** [naming.py L400–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L400-L408) `determine_consecutive_week_number`

---

<a id="f-model-388"></a>

### F-MODEL-388 · Series counter increment

`naming` · trigger `called-by: parse_naming_series` · applies to all documents · confidence high

The counter for a prefix is locked and incremented, or created at 1 (sqlite uses a single upsert), and zero-padded to the hash length; longer numbers are not cut.

**Porting notes**

- The row lock serialises concurrent naming until commit; rollback returns the number.

**Evidence** [naming.py L412–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L412-L435) `getseries`

---

<a id="f-model-389"></a>

### F-MODEL-389 · Giving back the last series number

`naming` · trigger `called-by: delete of the latest document (update_naming_series)` · applies to all documents · confidence high

The counter is decremented only if the deleted name holds the current highest number. The prefix and count are derived from the key; when the prefix has placeholders only its resolved length is used, slicing the document's name. A key with hashes in the middle and no hash pattern does nothing.

**Evidence** [naming.py L463–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L463-L490) `revert_series_if_last`; [delete_doc.py L265–270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L265-L270) `<module>`

---

<a id="f-model-390"></a>

### F-MODEL-390 · Name validity

`validation` · trigger `called-by: set_new_name, rename` · applies to all documents · confidence high

A name must be non-empty; an integer is allowed only for autoincrement types (the sequence is moved past it). Strings are trimmed.

**Refused when**

- No name.
- Integer name for a text key.
- Starts with New and the type name.
- Equals the type name on a non-Single type other than DocType.
- Contains an angle bracket.

**Evidence** [naming.py L505–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L505-L531) `validate_name`

---

<a id="f-model-391"></a>

### F-MODEL-391 · Making a value unique by suffix

`naming` · trigger `called-by: controllers` · applies to all documents · confidence high

If the value exists (under optional filters), the next number is one above the longest then greatest existing suffix (else 1), increased while taken, and appended after the separator.

**Evidence** [naming.py L535–561](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L535-L561) `append_number_if_name_exists`

---

<a id="f-model-392"></a>

### F-MODEL-392 · Name of an amendment

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

The rule comes from Amended Document Naming Settings for the type, else the global `default_amend_naming`. Default Naming falls through to normal naming. Otherwise the name is the original plus -1, or, if the original was itself amended, its last hyphen number plus 1.

**Settings**

- Document Naming Settings `default_amend_naming` and per-type action.

**Evidence** [naming.py L565–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L565-L581) `_set_amended_name`

---

<a id="f-model-393"></a>

### F-MODEL-393 · Argument normalisation of queries

`data-model` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

Swapped filters and fields are detected and exchanged; fields default to the plucked column or name. Deprecated paging names (`limit_start`, `limit_page_length`, `start`, `page_length`) fill offset and limit when unset.

**Evidence** [qb_query.py L109–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L109-L121) `DatabaseQuery.execute`; [qb_query.py L154–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L154-L181) `DatabaseQuery.execute`; [qb_query.py L24–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L24-L24) `DatabaseQuery.__init__`

---

<a id="f-model-394"></a>

### F-MODEL-394 · Virtual type queries need permission

`permission` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

For a virtual type, unless permissions are ignored, select or read permission is required before delegating.

**Refused when**

- No permission: refused.

**Evidence** [qb_query.py L124–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L124-L152) `DatabaseQuery.execute`

---

<a id="f-model-395"></a>

### F-MODEL-395 · Query execution and missing tables

`data-model` · trigger `called-by: get_list style callers` · applies to all documents · confidence high

A missing table returns empty only with `ignore_ddl`. The query builder is given the filters, grouping, order, limits and permission options; with `run` false the query object is returned. Plucked results are a list; `update` merges into dictionary rows.

**Refused when**

- Table missing without ignore_ddl: the error propagates.

**Evidence** [qb_query.py L186–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L186-L234) `DatabaseQuery.execute`

---

<a id="f-model-396"></a>

### F-MODEL-396 · Comment counts and remembered settings

`data-model` · trigger `called-by: list views` · applies to all documents · confidence high

Comment counts are added when requested, rows are dictionaries, results are not distinct without own name and the table has `_comments` (column read only when not grouped). Settings are saved if asked.

**Evidence** [qb_query.py L218–247](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L218-L247) `DatabaseQuery.execute`; [qb_query.py L258–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L258-L268) `DatabaseQuery._add_comment_count`

---

<a id="f-model-397"></a>

### F-MODEL-397 · Saving list settings

`data-model` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

Current settings of the type are updated with the given ones and optionally the field list, and saved if non-empty; errors are ignored.

**Evidence** [qb_query.py L286–306](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L286-L306) `DatabaseQuery._save_user_settings`

---

<a id="f-model-398"></a>

### F-MODEL-398 · Delegating to a virtual controller

`integration` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

Without `get_list` the result is empty. Filters are normalised, page length defaults to 20 and offset to 0, and the controller is called with the arguments it accepts.

**Evidence** [qb_query.py L339–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L339-L374) `DatabaseQuery._handle_virtual_doctype`

---

<a id="f-model-399"></a>

### F-MODEL-399 · Rename title or name from the form

`state` · trigger `api: frappe.model.rename_doc.update_document_title (POST)` · applies to all documents · confidence high

Inputs must be text or empty. Write permission on the document is required. Changes apply only when the new title differs (and the title is not the name) or the new name differs. Returns the document name.

**Refused when**

- A value is not text.
- No write permission.

**Evidence** [rename_doc.py L46–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L46-L67) `update_document_title`; [rename_doc.py L106–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L106-L106) `update_document_title`; [rename_doc.py L23–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L23-L23) `<module>`

---

<a id="f-model-400"></a>

### F-MODEL-400 · Queued or immediate rename from the form

`automation` · trigger `called-by: update_document_title` · applies to all documents · confidence high

Queuing happens only if requested and the scheduler is active: `before_rename` may transform the name, then the rename is queued (long queue by default, 36000 second timeout) without validation here. Otherwise it renames immediately.

**Evidence** [rename_doc.py L55–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L55-L81) `update_document_title`

---

<a id="f-model-401"></a>

### F-MODEL-401 · Title change with or after rename

`state` · trigger `called-by: update_document_title` · applies to all documents · confidence high

If the rename was queued, the title is set by a separate job on the new name; otherwise the title field is set and saved.

**Refused when**

- Duplicate value on save: reported as already existing.

**Evidence** [rename_doc.py L83–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L83-L104) `update_document_title`

---

<a id="f-model-402"></a>

### F-MODEL-402 · Rename entry arguments and validation step

`state` · trigger `called-by: Document._rename, frappe.rename_doc` · applies to all documents · confidence high

Either type, old and new, or a document and new must be given. Autoincrement names are cast to integers. When validating, `before_rename` may change the target and the rename rules are checked.

**Refused when**

- Required arguments missing: a type error.

**Evidence** [rename_doc.py L136–168](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L136-L168) `rename_doc`

---

<a id="f-model-403"></a>

### F-MODEL-403 · Order of rename effects

`state` · trigger `called-by: rename_doc` · applies to all documents · confidence high

Without merge the row, its autoname field and child rows are renamed; with merge only assignments are combined. Then link fields, dynamic links, saved settings, (for DocType) type options and custom permissions, attachments and versions are repointed.

**Evidence** [rename_doc.py L170–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L170-L190) `rename_doc`

---

<a id="f-model-404"></a>

### F-MODEL-404 · Events and cleanup after rename

`automation` · trigger `called-by: rename_doc` · applies to all documents · confidence high

`after_rename` runs on the reloaded document. Without merge stored passwords move. A comment records the rename or merge. On merge the old record is deleted. Caches are cleared, optionally the search index rebuild is queued and the user alerted, and watchers are told after commit.

**Evidence** [rename_doc.py L193–233](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L193-L233) `rename_doc`

---

<a id="f-model-405"></a>

### F-MODEL-405 · Merging assignments

`data-model` · trigger `called-by: rename_doc with merge` · applies to all documents · confidence high

Users assigned to both lose their ToDos on the old record (matched by ToDo owner); the target gets the union of assignments.

**Evidence** [rename_doc.py L237–257](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L237-L257) `update_assignments`

---

<a id="f-model-406"></a>

### F-MODEL-406 · Updating saved list settings on rename

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

Cached settings are flushed; for linked non-Single types, settings containing the old name have matching filter values replaced.

**Evidence** [rename_doc.py L266–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L266-L296) `update_user_settings`

---

<a id="f-model-407"></a>

### F-MODEL-407 · Repointing permissions, attachments and versions

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

Custom DocPerm parents are renamed for a type rename. Files (except when renaming a DocType) and Versions are repointed to the new name.

**Evidence** [rename_doc.py L299–300](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L299-L300) `update_customizations`; [rename_doc.py L304–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L304-L309) `update_attachments`; [rename_doc.py L313–317](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L313-L317) `rename_versions`

---

<a id="f-model-408"></a>

### F-MODEL-408 · Renaming the record, autoname field and child rows

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

The name column is updated directly; a field-based naming source column is set to the new name; child rows of each table get the new parent.

**Evidence** [rename_doc.py L321–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L321-L324) `rename_parent_and_child`; [rename_doc.py L329–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L329-L332) `update_autoname_field`; [rename_doc.py L411–416](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L411-L416) `update_child_docs`

---

<a id="f-model-409"></a>

### F-MODEL-409 · Rename refusals: target and source

`validation` · trigger `called-by: rename_doc` · applies to all documents · confidence high

The target row is locked while checking; a match differing only in case or accents does not count as existing.

**Refused when**

- Single types cannot be renamed.
- The source does not exist.
- Old and new are equal.
- Merge target does not exist.
- Target already exists without merge or ignore_if_exists.

**Evidence** [rename_doc.py L347–372](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L347-L372) `validate_rename`

---

<a id="f-model-410"></a>

### F-MODEL-410 · Rename permissions and allow-rename

`permission` · trigger `called-by: rename_doc and pre-checks` · applies to all documents · confidence high

Unless permissions are ignored, write on the old record (and on the target when merging) is required; unless forced or permissions ignored, the type must allow renaming. The new name is validated. With a save point, locks are released by rolling back.

**Refused when**

- No write permission to rename.
- No write permission on the merge target.
- Type does not allow renaming.

**Evidence** [rename_doc.py L374–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L374-L395) `validate_rename`; [rename_doc.py L351–353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L351-L353) `validate_rename`

---

<a id="f-model-411"></a>

### F-MODEL-411 · Type rename updates field options

`data-model` · trigger `called-by: rename_doc of a DocType` · applies to all documents · confidence high

Options of Link and table fields naming the old type, and `parenttype` values of rows, are updated.

**Evidence** [rename_doc.py L400–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L400-L406) `rename_doctype`

---

<a id="f-model-412"></a>

### F-MODEL-412 · Updating link values

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

For Single holders, a matching field is set and saved ignoring mandatory, links and permissions (import errors ignored). For tables, matching values are rewritten as text without changing modification time; when renaming a type its own table is still addressed by the old name during the first pass and the cached parent is updated.

**Evidence** [rename_doc.py L420–455](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L420-L455) `update_link_field_values`

---

<a id="f-model-413"></a>

### F-MODEL-413 · Defaults and default field of dashboard links

`defaulting` · trigger `called-by: Meta.get_dashboard_data` · applies to all documents · confidence high

Missing transaction groups, non-standard field names and internal links start empty. For each visible link, the data's default field name is set from the first link that has one; a direct link records its field name by linked type, while a child link records the parent type with the table field and link field.

**Evidence** [meta.py L793–809](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L793-L809) `Meta.add_doctype_links`; [meta.py L838–844](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L838-L844) `Meta.add_doctype_links`

---

<a id="f-model-414"></a>

### F-MODEL-414 · Caching of resolved field currency

`data-model` · trigger `called-by: get_field_currency` · applies to all documents · confidence high

A resolved currency is cached for the request under the document type and the record name, or under the parent name when the value came from the parent rather than the row itself; later calls reuse it even if the field has since changed.

**Evidence** [meta.py L898–908](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L898-L908) `get_field_currency`; [meta.py L930–937](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L930-L937) `get_field_currency`

---

<a id="f-model-415"></a>

### F-MODEL-415 · Which fields link to a type

`data-model` · trigger `called-by: rename and fetch propagation (get_link_fields)` · applies to all documents · confidence high

The link fields of a type are all non-virtual Link fields of non-virtual types, plus non-virtual custom Link fields and property setters changing a field's options to it. The result is cached in request flags.

**Evidence** [rename_doc.py L460–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L460-L515) `get_link_fields`

---

<a id="f-model-416"></a>

### F-MODEL-416 · Customisations of dropped types are ignored

`data-model` · trigger `called-by: get_link_fields` · applies to all documents · confidence high

A custom or property-setter field is kept only if its type record exists (Single flag known) or its table exists, checked uncached.

**Evidence** [rename_doc.py L522–526](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L522-L526) `skip_dropped_doctypes`

---

<a id="f-model-417"></a>

### F-MODEL-417 · Field options follow a type rename

`data-model` · trigger `called-by: rename_doctype` · applies to all documents · confidence high

In developer mode each other type with a field whose options is the old name is updated and saved. Stored field and custom field options of the given field type, and option property setters, are rewritten directly.

**Settings**

- Site configuration `developer_mode`.

**Evidence** [rename_doc.py L533–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L533-L558) `update_options_for_fieldtype`

---

<a id="f-model-418"></a>

### F-MODEL-418 · Select fields listing a type name

`data-model` · trigger `called-by: available helper (get_select_fields)` · applies to all documents · confidence high

Returns Select fields (standard, custom and property setter) whose options contain the old name, excluding the new type itself (and the field named fieldtype for standard fields).

**Evidence** [rename_doc.py L572–608](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L572-L608) `get_select_fields`

---

<a id="f-model-419"></a>

### F-MODEL-419 · Rewriting a type name in select options

`data-model` · trigger `called-by: available helper (update_select_field_values)` · applies to all documents · confidence high

Select options (standard, custom, property setter) outside the new type that contain the old name next to a line break have every occurrence of the old text replaced; a sole option without line break is not matched.

**Evidence** [rename_doc.py L618–635](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L618-L635) `update_select_field_values`

---

<a id="f-model-420"></a>

### F-MODEL-420 · Row parent type follows a type rename

`data-model` · trigger `called-by: rename_doctype` · applies to all documents · confidence high

For each non-virtual child type used by table fields of the renamed type (standard, custom or retargeted by property setter), rows with the old `parenttype` get the new one.

**Evidence** [rename_doc.py L639–667](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L639-L667) `update_parenttype_values`

---

<a id="f-model-421"></a>

### F-MODEL-421 · Dynamic links follow a rename

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

For every dynamic link field pointing at the type (virtual holders skipped), values equal to the old name where the type column matches are set to the new name; Single values are updated in the singles store, and a self-referencing type is still addressed by its old name.

**Evidence** [rename_doc.py L671–689](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L671-L689) `rename_dynamic_links`

---

<a id="f-model-422"></a>

### F-MODEL-422 · Bulk rename limits and input

`validation` · trigger `called-by: bulk rename tool and command line (bulk_rename)` · applies to all documents · confidence high

Bulk renaming requires a non-empty list of rows. When it is not run from the console, a list of more than 500 rows is refused.

**Refused when**

- No rows.
- More than 500 rows from the interface.

**Evidence** [rename_doc.py L697–703](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L697-L703) `bulk_rename`

---

<a id="f-model-423"></a>

### F-MODEL-423 · Bulk rename processing

`automation` · trigger `called-by: bulk_rename` · applies to all documents · confidence high

Rows with both names are renamed one at a time (merge when the third column is 1 or true), each committed, or rolled back with a failure message; search is rebuilt once afterwards. The log is returned or printed.

**Evidence** [rename_doc.py L705–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L705-L729) `bulk_rename`

---

<a id="f-model-424"></a>

### F-MODEL-424 · Making one record the default

`state` · trigger `called-by: controller code (set_default)` · applies to all documents · confidence high

If the record is not flagged default it is flagged; all other records sharing the same key value are unflagged.

**Evidence** [__init__.py L28–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L28-L35) `set_default`

---

<a id="f-model-425"></a>

### F-MODEL-425 · Setting a property on matching fields

`data-model` · trigger `called-by: maintenance (set_field_property)` · applies to all documents · confidence high

Each type holding a matching field has the first match changed and is saved; the transaction is committed.

**Evidence** [__init__.py L40–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L40-L50) `set_field_property`

---

<a id="f-model-426"></a>

### F-MODEL-426 · Script include expansion and path safety

`validation` · trigger `called-by: form and page script loading` · applies to all documents · confidence high

Include directives are expanded up to 5 levels, HTML files converted to script templates; included paths must stay inside the named app.

**Refused when**

- An include marker that does not match the directive pattern.
- A path escaping the app folder.

**Evidence** [__init__.py L64–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L64-L92) `render_include`; [__init__.py L23–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L23-L23) `<module>`

---

<a id="f-model-427"></a>

### F-MODEL-427 · Values to fetch when a link is chosen

`defaulting` · trigger `called-by: link fetch helpers (get_fetch_values)` · applies to all documents · confidence high

For each field fetched through the link, the result starts as None; if a value was chosen and exists, the source values are filled. With no fetch fields the result is empty. No permission check is made here.

**Evidence** [__init__.py L103–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L103-L137) `get_fetch_values`

---

<a id="f-model-428"></a>

### F-MODEL-428 · Whether a type is virtual or Single

`data-model` · trigger `called-by: loading and linking` · applies to all documents · confidence high

Both answers are cached per site, read from the database during install or migrate and from metadata otherwise; DocType and its row types are never Single.

**Evidence** [__init__.py L140–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L140-L149) `is_virtual_doctype`; [__init__.py L152–162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L152-L162) `is_single_doctype`

---

<a id="f-model-429"></a>

### F-MODEL-429 · Dispatch on the first argument type

`data-model` · trigger `called-by: get_doc` · applies to all documents · confidence high

A function registry keyed by type picks the implementation for the first positional argument by walking its class ancestry, falling back to the base function, which also serves calls without positional arguments.

**Evidence** [__init__.py L207–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L207-L229) `simple_singledispatch`; [__init__.py L210–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L210-L213) `simple_singledispatch.dispatch`; [__init__.py L215–220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L215-L220) `simple_singledispatch.register`; [__init__.py L223–226](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L223-L226) `simple_singledispatch.wrapper`

---

<a id="f-model-430"></a>

### F-MODEL-430 · Sampling link usage

`automation` · trigger `called-by: link validation (notify_link_count)` · applies to all documents · confidence high

Only in web requests, about 10 percent of link uses (excluding listed system types and User) are counted in memory and flushed after commit.

**Evidence** [link_count.py L39–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L39-L46) `notify_link_count`; [link_count.py L9–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L9-L30) `<module>`

---

<a id="f-model-431"></a>

### F-MODEL-431 · Buffering link counts

`automation` · trigger `called-by: after commit` · applies to all documents · confidence high

Counts are added to the cached buffer; new keys are accepted only while it holds fewer than 256 entries.

**Evidence** [link_count.py L51–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L51-L69) `flush_local_link_count`; [link_count.py L33–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L33-L33) `<module>`

---

<a id="f-model-432"></a>

### F-MODEL-432 · Applying link counts to records

`automation` · trigger `scheduler: every 15 minutes (update_link_count)` · applies to all documents · confidence high

Each buffered count is added to the target record's `idx` column and committed; missing tables are skipped, other errors raised; then the buffer is deleted.

**Refused when**

- A database error other than a missing table while adding a count is raised again.

**Porting notes**

- Counts added between read and delete are lost.

**Evidence** [link_count.py L74–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L74-L86) `update_link_count`; [hooks.py L289–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L289-L294) `<module>`

---

<a id="f-model-433"></a>

### F-MODEL-433 · Masking pattern per field type

`calculation` · trigger `called-by: query and document masking` · applies to all documents · confidence high

Empty values stay. Phone data keeps 3 characters plus six X (or all X if 3 or shorter); Email keeps the domain; Date, Time and Datetime become fixed patterns; others become eight X.

**Evidence** [mask.py L24–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L24-L42) `mask_field_value`

---

<a id="f-model-434"></a>

### F-MODEL-434 · Masking plucked query values

`permission` · trigger `called-by: query result masking` · applies to all documents · confidence high

If the first selected expression references a masked field anywhere in it, every returned value is masked with that field's pattern.

**Evidence** [mask.py L67–87](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L67-L87) `mask_pluck_results`; [utils.py L127–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L127-L128) `<module>`

---

<a id="f-model-435"></a>

### F-MODEL-435 · Masking dictionary and tuple results

`permission` · trigger `called-by: query result masking` · applies to all documents · confidence high

Dictionary rows have masked keys replaced; tuple rows have masked positions replaced using the field position map. Rows are matched by field name only.

**Evidence** [mask.py L100–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L100-L104) `mask_dict_results`; [mask.py L118–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L118-L126) `mask_list_results`

---

<a id="f-model-436"></a>

### F-MODEL-436 · When query results are masked

`permission` · trigger `called-by: query builder and legacy list query` · applies to all documents · confidence high

Results of core types are not masked; otherwise masked fields for the type (using the parent type) are applied, with aliases resolving positions for tuple rows.

**Evidence** [utils.py L119–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L119-L142) `<module>`; [db_query.py L260–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L260-L279) `DatabaseQuery.mask_fields`

---

<a id="f-model-437"></a>

### F-MODEL-437 · Propagating a changed master value

`automation` · trigger `called-by: controller code (update_linked_doctypes)` · applies to all documents · confidence high

For every type that links to both the master and the other type, rows pointing at the master record whose linked value differs are updated to the new value.

**Evidence** [rename_doc.py L18–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L18-L29) `update_linked_doctypes`

---

<a id="f-model-438"></a>

### F-MODEL-438 · Finding types that link to both

`data-model` · trigger `called-by: update_linked_doctypes` · applies to all documents · confidence high

All combinations of link fields of the two targets that share a holding type are returned, excluding ignored types and Singles.

**Evidence** [rename_doc.py L46–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L46-L63) `get_fetch_fields`

---

<a id="f-model-439"></a>

### F-MODEL-439 · Moving data when a field is renamed

`data-model` · trigger `called-by: migration patches (rename_field)` · applies to all documents · confidence high

With validation, nothing happens if the new field is missing or (non-Single) the old column is absent. Table fields re-point row `parentfield`; value fields rename singles entries or copy the old column over the new, then update reports, list columns and, for passwords, stored secrets. Property setters and saved settings are updated for every field type. The old column is kept.

**Evidence** [rename_field.py L14–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L14-L56) `rename_field`

---

<a id="f-model-440"></a>

### F-MODEL-440 · Saved report definitions follow a field rename

`data-model` · trigger `called-by: rename_field` · applies to all documents · confidence high

Custom Report Builder reports mentioning both have matching filters, columns and both sort keys rewritten, and are saved only if something changed.

**Evidence** [rename_field.py L77–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L77-L124) `update_reports`; [rename_field.py L60–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L60-L75) `update_reports._get_new_sort_by`

---

<a id="f-model-441"></a>

### F-MODEL-441 · List columns, overrides and settings follow a field rename

`data-model` · trigger `called-by: rename_field` · applies to all documents · confidence high

Stored list column preferences, property setter field names, custom field insert positions and saved view filters are updated to the new name.

**Evidence** [rename_field.py L128–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L128-L147) `update_users_report_view_settings`; [rename_field.py L151–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L151-L161) `update_property_setters`; [rename_field.py L166–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L166-L176) `update_user_settings`

---

<a id="f-model-442"></a>

### F-MODEL-442 · Reading a user list settings

`data-model` · trigger `api: frappe.model.utils.user_settings.get` · applies to all documents · confidence high

Settings are kept per user and type: cache first, else database (empty object if none), caching the result unless reading for update.

**Evidence** [user_settings.py L14–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L14-L27) `get_user_settings`; [user_settings.py L84–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L84-L86) `get`

---

<a id="f-model-443"></a>

### F-MODEL-443 · Saving a user list settings

`data-model` · trigger `api: frappe.model.utils.user_settings.save` · applies to all documents · confidence high

New keys are merged over current settings and cached; corrupt string data is reset. The save endpoint parses JSON and returns it.

**Evidence** [user_settings.py L33–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L33-L43) `update_user_settings`; [user_settings.py L79–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L79-L81) `save`

---

<a id="f-model-444"></a>

### F-MODEL-444 · Persisting and clearing cached settings

`automation` · trigger `scheduler: hourly maintenance; kanban changes` · applies to all documents · confidence high

Every cached entry is upserted into the database; clearing removes cached entries of one type for all users.

**Evidence** [user_settings.py L60–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L60-L74) `sync_user_settings`; [user_settings.py L48–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L48-L55) `clear_user_settings_cache`; [hooks.py L326–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L326-L327) `<module>`

---

<a id="f-model-445"></a>

### F-MODEL-445 · Replacing values inside saved filters

`data-model` · trigger `called-by: record and field rename` · applies to all documents · confidence high

Across List, Gantt, Kanban, Calendar, Image, Inbox and Report views, filter parts equal to the old value (optionally only for a given field) are replaced, saved and the cache entry cleared.

**Evidence** [user_settings.py L92–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L92-L116) `update_user_settings_data`; [user_settings.py L10–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L10-L10) `<module>`

---

<a id="f-model-446"></a>

### F-MODEL-446 · Active workflow lookup

`data-model` · trigger `called-by: save and workflow actions` · applies to all documents · confidence high

The type's active Workflow name is cached (empty string if none); the workflow document is read from cache.

**Evidence** [workflow.py L36–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L36-L41) `get_workflow_name`; [workflow.py L304–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L304-L304) `get_workflow`

---

<a id="f-model-447"></a>

### F-MODEL-447 · Available workflow transitions

`permission` · trigger `api: frappe.model.workflow.get_transitions` · applies to all documents · confidence high

A passed dictionary is reloaded from the database. New documents have none. Read permission is required and a current state must be set. Transitions from that state whose allowed role the user holds and whose condition is true are returned.

**Refused when**

- No read permission.
- Workflow state not set.

**Evidence** [workflow.py L51–78](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L51-L78) `get_transitions`

---

<a id="f-model-448"></a>

### F-MODEL-448 · Condition and value expressions

`calculation` · trigger `called-by: transitions and state updates` · applies to all documents · confidence high

An empty condition is true; otherwise it is evaluated in a sandbox limited to some read functions, session and date helpers with the document as data. An update value is literal unless flagged as an expression; empty gives None.

**Refused when**

- Invalid update expression.

**Evidence** [workflow.py L98–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L98-L101) `is_transition_condition_satisfied`; [workflow.py L105–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L105-L116) `evaluate_workflow_value`; [workflow.py L83–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L83-L94) `get_workflow_safe_globals`

---

<a id="f-model-449"></a>

### F-MODEL-449 · Applying a workflow action

`permission` · trigger `api: frappe.model.workflow.apply_workflow` · applies to all documents · confidence high

The document is reloaded from the database; the action must be among the available transitions (the last match wins) and self-approval rules apply. The result is returned with restricted fields removed.

**Refused when**

- Action not valid.
- Self approval not allowed.

**Evidence** [workflow.py L122–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L122-L122) `apply_workflow`; [workflow.py L127–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L127-L143) `run_workflow_transition`

---

<a id="f-model-450"></a>

### F-MODEL-450 · State change and field update

`state` · trigger `called-by: run_workflow_transition` · applies to all documents · confidence high

The state field takes the transition's next state; if that state names an update field, it is set to the evaluated value.

**Evidence** [workflow.py L145–156](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L145-L156) `run_workflow_transition`

---

<a id="f-model-451"></a>

### F-MODEL-451 · Transition tasks

`automation` · trigger `called-by: run_workflow_transition` · applies to all documents · confidence high

Enabled tasks in order are Webhook, Server Script or app tasks from `workflow_methods`. Synchronous ones run at once in the same transaction before the document is saved; asynchronous ones are queued after commit.

**Refused when**

- Unknown app task.

**Evidence** [workflow.py L158–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L158-L209) `run_workflow_transition`

---

<a id="f-model-452"></a>

### F-MODEL-452 · Document status action of a transition

`state` · trigger `called-by: run_workflow_transition` · applies to all documents · confidence high

By the current and new status: draft to draft saves; draft to submitted submits; submitted to submitted saves; submitted to cancelled cancels; others refused. Submit and cancel are queued for `queue_in_background` types when the scheduler runs (returning without comment). Then a comment with the state is added.

**Refused when**

- Illegal document status.

**Evidence** [workflow.py L214–236](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L214-L236) `run_workflow_transition`

---

<a id="f-model-453"></a>

### F-MODEL-453 · Whether a submitted document may be cancelled directly

`permission` · trigger `api: frappe.model.workflow.can_cancel_document` · applies to all documents · confidence high

Direct cancel is allowed unless a transition leads to a cancelling state (status 2).

**Evidence** [workflow.py L241–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L241-L249) `can_cancel_document`

---

<a id="f-model-454"></a>

### F-MODEL-454 · Workflow state validation on save

`validation` · trigger `called-by: Document.validate_workflow` · applies to all documents · confidence high

A missing state defaults to the first state, as does a missing previous state. The previous state must exist. A change requires a previous document and a transition available to the user from the stored document.

**Refused when**

- Current state not in workflow.
- New document placed in a later state.
- No allowed transition to the new state.

**Evidence** [workflow.py L258–300](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L258-L300) `validate_workflow`

---

<a id="f-model-455"></a>

### F-MODEL-455 · Self approval rule

`permission` · trigger `called-by: transitions` · applies to all documents · confidence high

Allowed for Administrator, when the transition allows self approval, or when the user is not the owner.

**Evidence** [workflow.py L308–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L308-L308) `has_approval_access`

---

<a id="f-model-456"></a>

### F-MODEL-456 · Workflow settings lookups

`data-model` · trigger `called-by: save, cancel, mail` · applies to all documents · confidence high

The state field name and the email alert flag are read from the cached workflow.

**Evidence** [workflow.py L312–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L312-L312) `get_workflow_state_field`; [workflow.py L316–316](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L316-L316) `send_email_alert`; [workflow.py L320–320](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L320-L320) `get_workflow_field_value`

---

<a id="f-model-457"></a>

### F-MODEL-457 · Bulk approval size limits

`validation` · trigger `api: frappe.model.workflow.bulk_workflow_approval` · applies to all documents · confidence high

Fewer than 20 documents are processed immediately, up to 500 queued (short queue, 1000 second timeout), more are refused.

**Refused when**

- More than 500 documents.

**Evidence** [workflow.py L325–340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L325-L340) `bulk_workflow_approval`

---

<a id="f-model-458"></a>

### F-MODEL-458 · Bulk approval execution and reporting

`automation` · trigger `called-by: bulk_workflow_approval` · applies to all documents · confidence high

Each document is transitioned and committed, or rolled back and logged. Messages raised or containing Error count as failures, others successes; both lists are reported with a colour indicator, progress being shown.

**Evidence** [workflow.py L345–393](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L345-L393) `_bulk_workflow_action`; [workflow.py L397–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L397-L412) `print_workflow_log`

---

<a id="f-model-459"></a>

### F-MODEL-459 · Actions common to several documents

`permission` · trigger `api: frappe.model.workflow.get_common_transition_actions` · applies to all documents · confidence high

The intersection of actions each document offers the user (self-approval applied) is returned; any document with none gives empty. A missing state stops the loop and returns what was collected.

**Evidence** [workflow.py L417–437](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L417-L437) `get_common_transition_actions`

---

<a id="f-model-460"></a>

### F-MODEL-460 · Progress for bulk work

`automation` · trigger `called-by: _bulk_workflow_action` · applies to all documents · confidence high

While bulk workflow work runs, a progress message with the percentage done is published only when there are 5 or more documents.

**Evidence** [workflow.py L441–443](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L441-L443) `show_progress`

---

<a id="f-model-461"></a>

### F-MODEL-461 · State that matches a submit or cancel

`state` · trigger `called-by: Document.validate_workflow, cancel` · applies to all documents · confidence high

If the current state already matches the status nothing changes; else submit and update-after-submit pick the first state with status 1 and cancel the first with 2.

**Evidence** [workflow.py L447–460](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L447-L460) `set_workflow_state_on_action`

---

<a id="f-model-462"></a>

### F-MODEL-462 · Arguments and batch handling of delete

`data-model` · trigger `called-by: frappe.delete_doc, Document.delete, bulk and linked-document deletion, REST and client API, framework and application code` · applies to all documents · confidence high

The delete routine takes a document type and either one name (text or integer) or a list of names, plus the switches `force`, `for_reload`, `ignore_permissions`, `ignore_on_trash`, `delete_permanently` (all off by default), `ignore_missing` (on by default), `ignore_doctypes` (child types to leave alone, empty by default) and extra document `flags`. A single name is wrapped into a list and the names are processed one after another in the given order; an empty or missing name does nothing. When no document type is passed, both the type and the name are taken from the request parameters `dt` and `dn`, replacing any name the caller gave.

**Edge cases**

- An exception on one name stops the loop; the routine itself does not roll back names already processed.

**Evidence** [delete_doc.py L24–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L24-L35) `delete_doc`; [delete_doc.py L78–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L78-L92) `delete_doc`

---

<a id="f-model-463"></a>

### F-MODEL-463 · All entry points share the same delete routine

`integration` · trigger `called-by: frappe.delete_doc, Document.delete` · applies to all documents · confidence high

The public helper `frappe.delete_doc` hands every argument unchanged to the delete routine. Deleting a loaded document object calls that helper with the document's own type and name, its current flags, and the caller's `ignore_permissions`, `force` and `delete_permanently` choices, all off by default; `for_reload`, `ignore_on_trash` and `ignore_missing` cannot be set this way.

**Evidence** [__init__.py L770–795](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L770-L795) `delete_doc`; [document.py L1722–1731](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1722-L1731) `Document.delete`; [delete_doc.py L24–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L24-L35) `delete_doc`

---

<a id="f-model-464"></a>

### F-MODEL-464 · Virtual document types delete through their own method

`state` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For a virtual document type, each name is loaded, the caller's flags are applied, and the delete permission and submitted-state checks run. The request is refused unless the type's class replaces the standard `delete` method; otherwise that method is called and the routine moves to the next name. None of the other steps run here: no existence check, no `on_trash` or link checks, no child-row, attachment, search, tag, password or recycle-bin handling, and `force`, `for_reload` and `ignore_on_trash` have no effect.

**Refused when**

- Refused when a virtual type has not implemented its own delete method.

**Evidence** [delete_doc.py L86–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L86-L106) `delete_doc`; [__init__.py L141–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L141-L149) `is_virtual_doctype`; [delete_doc.py L180–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L188) `delete_doc`

---

<a id="f-model-465"></a>

### F-MODEL-465 · Deleting a document that is already gone

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For a non-virtual type the routine first checks that the record exists. If it does not and `ignore_missing` is on (the default), the whole call returns false immediately, so any names still waiting in the list are not processed. If `ignore_missing` is off, a does-not-exist error is raised.

**Refused when**

- Refused with a does-not-exist error when the record is missing and `ignore_missing` is off.

**Evidence** [delete_doc.py L92–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L92-L113) `delete_doc`

---

<a id="f-model-466"></a>

### F-MODEL-466 · Standard document types are protected

`permission` · trigger `called-by: delete_doc` · applies to DocType · confidence high

When a document type definition (`DocType`) is deleted outside a reload, deletion is refused unless the type is custom, or developer mode is on, or a patch is running, or `force` is set. After that the caller's flags are applied and the delete permission and submitted-state checks run.

**Conditions**

- The type being deleted is `DocType` and `for_reload` is off.

**Settings**

- Site configuration `developer_mode` allows deleting standard types.

**Refused when**

- Refused when a standard document type is deleted without developer mode, a running patch or `force`.

**Evidence** [delete_doc.py L115–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L115-L132) `delete_doc`

---

<a id="f-model-467"></a>

### F-MODEL-467 · Reload deletion of a type definition

`automation` · trigger `called-by: delete_doc` · applies to DocType · confidence high

When a `DocType` is deleted for reload, the existing definition is loaded and its `before_reload` method is run; if loading reports that it does not exist, this is silently skipped. No standard-type guard, permission check or submitted check is made, and custom table fields and global search rows of the type are left in place.

**Conditions**

- `for_reload` is on.

**Open questions**

- If a reload finds that the definition cannot be loaded although the existence check passed, the later cache clearing is called on no document and would fail; whether this can occur was not established.

**Evidence** [delete_doc.py L115–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L115-L142) `delete_doc`

---

<a id="f-model-468"></a>

### F-MODEL-468 · Custom table fields and search rows of a deleted type are removed

`data-model` · trigger `called-by: delete_doc` · applies to DocType, Custom Field · confidence high

Outside a reload, before a document type's own records are removed, the parent types of all custom fields of kind Table or Table MultiSelect that point at the deleted type are noted, those custom field rows are deleted directly in the database (without running their hooks), and all global search rows for the deleted type are removed. At the end the cache of the deleted type is cleared, then the cache of every noted parent type.

**Conditions**

- The deletion is of a `DocType` and `for_reload` is off.

**Evidence** [delete_doc.py L133–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L133-L142) `delete_doc`; [delete_doc.py L162–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L162-L164) `delete_doc`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`; [delete_doc.py L118–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L118-L118) `delete_doc`

---

<a id="f-model-469"></a>

### F-MODEL-469 · Type definitions skip the document delete lifecycle

`state` · trigger `called-by: delete_doc` · applies to DocType · confidence high

Deleting a `DocType` removes its definition record and child rows straight from the database. The `on_trash`, `on_change` and `after_delete` methods are not run, no link checks are made, the naming counter is not reverted, attachments are not removed and dynamic-link cleanup is not queued. The common tail steps still run: password, cache, global search, tag, recycle bin and notification.

**Open questions**

- The DocType class defines an `after_delete` method, which this path does not call; no other caller was established.

**Evidence** [delete_doc.py L116–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L116-L145) `delete_doc`; [delete_doc.py L166–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L166-L206) `delete_doc`; [delete_doc.py L227–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L227-L249) `delete_doc`; [doctype.py L737–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L737-L739) `DocType.after_delete`

---

<a id="f-model-470"></a>

### F-MODEL-470 · Controller folder removal in developer mode

`automation` · trigger `called-by: delete_doc` · applies to DocType · confidence high

In developer mode, deleting a standard (not custom) document type also deletes that type's whole folder under its module's `doctype` directory, including all code files, unless the call is a reload or a migration, installation or uninstallation is running. An `OSError` or `KeyError` raised while doing so (for example no folder or unknown module or app) is ignored.

**Settings**

- Site configuration `developer_mode`.

**Edge cases**

- The custom flag is read from the loaded definition; folder removal is only attempted in developer mode.

**Porting notes**

- The files are removed immediately and are not restored if the database transaction is later rolled back.

**Evidence** [delete_doc.py L146–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L146-L161) `delete_doc`; [delete_doc.py L617–624](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L617-L624) `delete_controllers`

---

<a id="f-model-471"></a>

### F-MODEL-471 · Row lock before deleting a document

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Before an ordinary document is deleted, its row is locked for update without waiting. If the lock times out or deadlocks, deletion is refused with a message that another user is modifying the document, keeping the original error class (a deadlock has already rolled the transaction back). The document is then loaded. The lock is also taken for reload deletions.

**Refused when**

- Refused when the row cannot be locked at once because someone else is changing the document.

**Evidence** [delete_doc.py L166–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L166-L178) `delete_doc`

**Tests cited** `TestConcurrency.test_delete_race_condition`

---

<a id="f-model-472"></a>

### F-MODEL-472 · Delete permission check

`permission` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Unless the document carries the `ignore_permissions` flag or the session user is `Administrator`, the user must have delete permission on the document. For a standard (not custom) `DocType` record the refusal is absolute: only the Administrator may delete it, whatever role permissions say.

**Refused when**

- Refused when a non-Administrator deletes a standard document type.
- Refused by the permission system when the user lacks delete permission on the document.

**Evidence** [delete_doc.py L306–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L306-L312) `check_permission_and_not_submitted`

---

<a id="f-model-473"></a>

### F-MODEL-473 · Submitted documents cannot be deleted

`state` · trigger `called-by: delete_doc` · applies to submittable documents · confidence high

If the document's type is submittable and the document is submitted, deletion is refused and the user is told to cancel it first, with a help link. This holds for the Administrator and even when permissions are ignored or `force` is used. Drafts and cancelled documents pass.

**Conditions**

- The type is submittable and the document status is submitted.

**Refused when**

- Refused when the document is submitted.

**Evidence** [delete_doc.py L314–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L314-L324) `check_permission_and_not_submitted`; [delete_doc.py L180–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L183) `delete_doc`

---

<a id="f-model-474"></a>

### F-MODEL-474 · Caller flags applied to the document

`defaulting` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Before the delete checks, any `flags` passed by the caller are merged into the document's flags, overriding same-named ones. When `ignore_permissions` is on, it is added to those flags (into the caller's own dictionary when one was passed, which therefore changes). When it is off, nothing is added, so an existing flag on the document stays as it was.

**Evidence** [delete_doc.py L296–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L296-L303) `update_flags`

---

<a id="f-model-475"></a>

### F-MODEL-475 · Trash hooks run before the link checks

`automation` · trigger `on_trash` · applies to all documents · confidence high

Outside a reload, after the permission checks the document's `force_delete` flag is set to the value of `force`. Unless `ignore_on_trash` is on, the `on_trash` method and its hooks run, then the `in_delete` flag is set and the `on_change` method and hooks run. This happens before links are checked, so a hook may remove or clear blocking links, and a later refusal depends on the transaction being rolled back to undo the hooks' writes. With `ignore_on_trash` or on reload neither method runs.

**Porting notes**

- Hooks registered for all types on `on_trash` include clearing notification counts, workflow action processing, search index removal, attachment queue unlinking and flow triggers.

**Evidence** [delete_doc.py L180–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L194) `delete_doc`; [hooks.py L239–252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L239-L252) `<module>`

---

<a id="f-model-476"></a>

### F-MODEL-476 · Link checks and the force switch

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside a reload and when `force` is off, deletion first checks static links and then dynamic links to the document, and is refused at the first blocker found. If the document's type has a field named `enabled` or `disabled`, the refusal keeps the link-exists error type but the message suggests disabling the record instead of deleting it; otherwise the detailed blocker message is passed on. With `force` on, or during a reload, no link check is made and links are left pointing at the deleted name.

**Refused when**

- Refused with a suggestion to disable the record when it is linked and the type has an enabled or disabled field.
- Refused with the blocker message when it is linked and the type has neither field.

**Evidence** [delete_doc.py L180–202](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L202) `delete_doc`

**Tests cited** `TestDynamicLinks.test_delete_normal`

---

<a id="f-model-477"></a>

### F-MODEL-477 · Which static link fields are searched

`data-model` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

Static links to a type are the non-virtual Link fields of non-virtual types whose options is that type, plus non-virtual custom Link fields and property setters that set a field's options to it (the latter two only if their type record or table exists). A field is skipped if its type cannot be loaded any more (the message raised by that attempt is cleared). The result of the field lookup is cached for the request.

**Evidence** [delete_doc.py L336–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L336-L357) `get_linked_docs`; [rename_doc.py L460–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L460-L515) `get_link_fields`; [rename_doc.py L522–526](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L522-L526) `skip_dropped_doctypes`

---

<a id="f-model-478"></a>

### F-MODEL-478 · Linking types that are ignored

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

When checking before deletion, link fields of types listed in the `ignore_links_on_delete` hook of any installed application are skipped, and so are child rows whose parent type is listed; the document's own `ignore_linked_doctypes` is not used. When checking before cancellation, the hook is not used; instead the types in the document's `ignore_linked_doctypes` are skipped, and every field named `amended_from` is skipped.

**Porting notes**

- The framework lists, among others, `Communication`, `ToDo`, `File`, `Comment`, `Version`, `DocShare`, `Workspace` and sidebar types; other applications add their own log and bookkeeping types.

**Evidence** [delete_doc.py L336–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L336-L349) `get_linked_docs`; [delete_doc.py L386–392](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L386-L392) `get_linked_docs`; [hooks.py L500–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L500-L531) `<module>`

---

<a id="f-model-479"></a>

### F-MODEL-479 · Static links held in single settings records

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

For a linking field on a single (one-record) type, the stored value of that field is compared with the document's name; if equal, the single type itself is reported as the blocker. No document status is considered, so this blocks both deletion and cancellation.

**Evidence** [delete_doc.py L359–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L359-L364) `get_linked_docs`

---

<a id="f-model-480"></a>

### F-MODEL-480 · Which linking rows block deletion or cancellation

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

For other linking types, all rows whose link field equals the document's name are read, unordered. A child-table row is attributed to its parent document and parent type. On deletion every such row blocks, whatever its document status, including rows of cancelled documents. On cancellation only rows that are themselves submitted block; with any other method value nothing is reported. A row is not counted when the linking type is the document's own type and the row's parent name (or own name) equals the document's name.

**Edge cases**

- The self-link exclusion compares the type holding the field, so a document's own child-table row pointing back at it is not excluded, because the child type differs from the parent type.

**Evidence** [delete_doc.py L366–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L366-L409) `get_linked_docs`

---
