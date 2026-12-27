---
title: "F-MODEL: rules 373 to 483"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-373"></a>

### F-MODEL-373 · Value-bearing fields

`data-model` · trigger `called-by: trimming and permissions` · applies to all documents · confidence high

A field holds a value when its type is not a layout or table type and it is not virtual, unless virtual ones are requested.

**Evidence** [meta.py L654–662](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L654-L662) `Meta.get_fieldnames_with_value`; [meta.py L655–657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L655-L657) `Meta.get_fieldnames_with_value.is_value_field`

---

<a id="f-model-374"></a>

### F-MODEL-374 · Fields checked against user permissions

`permission` · trigger `called-by: field-level write protection and report filtering (get_high_permlevel_fields); no server caller found for get_fields_to_check_permissions` · applies to all documents · confidence high

The fields checked against user permissions are the Link fields whose `parent` is this type, whose target type is in the given list of restricted types and whose `ignore_user_permissions` is not 1. When the type itself is restricted, a pseudo field for `name` pointing at the type is added. Separately, the high permission level fields of a type are those whose `permlevel` is greater than 0.

**Evidence** [meta.py L664–678](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L664-L678) `Meta.get_fields_to_check_permissions`; [meta.py L680–682](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L680-L682) `Meta.get_high_permlevel_fields`; [meta.py L684–686](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L684-L686) `Meta.high_permlevel_fields`

---

<a id="f-model-375"></a>

### F-MODEL-375 · Which field names a user may read

`permission` · trigger `called-by: queries and serialisation (get_permitted_fieldnames)` · applies to all documents · confidence high

For a child type with no parent type given, no field is permitted. An empty permission type becomes `select` when the user has only select permission, else `read`; `select` uses the select-only list. When the type (or parent type) has no permission rows, every non-virtual value field is returned. Otherwise the value fields whose `permlevel` the user holds for the permission type are returned; for read, when level 0 is not held but at least one record of the type (parent type for a child) is shared with the user for reading, level 0 is added.

**Edge cases**

- Virtual fields are included only in the level-based and select branches, according to `with_virtual_fields` (on by default).

**Evidence** [meta.py L688–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L688-L730) `Meta.get_permitted_fieldnames`; [meta.py L653–662](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L653-L662) `Meta.get_fieldnames_with_value`

---

<a id="f-model-376"></a>

### F-MODEL-376 · Fields visible with select-only permission

`permission` · trigger `called-by: Meta.get_permitted_fieldnames` · applies to all documents · confidence high

With select-only permission the visible fields are the search fields of the type. Only when the type shows its title in links (`show_title_field_in_link`) and has a configured `title_field`: the title is removed from the list if its `permlevel` is above 0, or it is virtual and virtual fields are excluded; otherwise it is added if missing. Search fields themselves are not filtered by permission level.

**Evidence** [meta.py L732–744](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L732-L744) `Meta.get_select_fieldnames`; [meta.py L330–336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L330-L336) `Meta.get_search_fields`

---

<a id="f-model-377"></a>

### F-MODEL-377 · Permission levels held for a type

`permission` · trigger `called-by: field restrictions` · applies to all documents · confidence high

The permission levels held are the distinct `permlevel` values of the permission rows whose role the given user (by default the session user) has and which grant the permission type (read by default). A child type given its parent type uses the permission rows of the parent; otherwise its own.

**Evidence** [meta.py L746–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L746-L754) `Meta.get_permlevel_access`; [meta.py L756–763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L756-L763) `Meta.get_permissions`

---

<a id="f-model-378"></a>

### F-MODEL-378 · Dashboard data of a type

`integration` · trigger `called-by: form metadata loading and notification counts (get_dashboard_data)` · applies to all documents · confidence high

For a non-custom type the dashboard data starts from `get_data` of its `_dashboard` module; a missing module (import error) gives empty data. The configured links are then added, and for non-custom types each `override_doctype_dashboards` hook for the type is called in turn and replaces the data with its result.

**Evidence** [meta.py L765–787](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L765-L787) `Meta.get_dashboard_data`

---

<a id="f-model-379"></a>

### F-MODEL-379 · Grouping dashboard links

`data-model` · trigger `called-by: Meta.get_dashboard_data` · applies to all documents · confidence high

Hidden links are skipped. A link is added to every existing transaction group whose translated label equals its translated group label, with the parent type (for a child table link) or else the linked type as item, added once. If none matches, a new group is made with that label and item. For a direct link the field name is recorded under `fieldnames` of the group by linked type.

**Edge cases**

- A matching group that had no `fieldnames` entry yet gets it on a temporary copy of the group, so the field name is not kept on the group (the per-type default of [F-MODEL-404](/kb/rules/f-model-4/#f-model-404) still records it).

**Evidence** [meta.py L789–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L789-L836) `Meta.add_doctype_links`

---

<a id="f-model-380"></a>

### F-MODEL-380 · Templates and tree detection

`data-model` · trigger `called-by: website and tree views` · applies to all documents · confidence high

Row and list templates are used when the template file exists. A type is a tree when it has both `lft` and `rgt` fields.

**Evidence** [meta.py L852–861](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L852-L861) `Meta.get_web_template`; [meta.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L846-L847) `Meta.get_row_template`; [meta.py L849–850](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L849-L850) `Meta.get_list_template`; [meta.py L863–864](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L863-L864) `Meta.is_nested_set`

---

<a id="f-model-381"></a>

### F-MODEL-381 · Parent type of a child type and renaming a field record

`data-model` · trigger `called-by: form loading with parent (get_parent_dt); no caller found for the module function set_fieldname` · applies to all documents · confidence high

The parent type of a child type is the `parent` of a DocField whose type is a table type and whose options name it, whichever the database returns first; it is empty for a non-child type or when none is found. A separate helper writes a new `fieldname` directly onto a DocField record by its identifier.

**Evidence** [meta.py L870–881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L870-L881) `get_parent_dt`; [meta.py L884–885](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L884-L885) `set_fieldname`

---

<a id="f-model-382"></a>

### F-MODEL-382 · Currency of a money field

`calculation` · trigger `called-by: field precision and formatting (get_field_currency)` · applies to all documents · confidence high

Without field options or a document there is no currency. An option of the form type:link:field reads that field from the cached record of the type named by the value of the link field, only when that value is filled; any other option containing a colon gives nothing. A plain option names a field read from the row. For a child row where it is empty, and only when the parent type has that field, it is read from the stored parent record and, failing that, from the in-memory parent document. Child-row results are remembered per request ([F-MODEL-405](/kb/rules/f-model-4/#f-model-405)).

**Evidence** [meta.py L888–937](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L888-L937) `get_field_currency`

---

<a id="f-model-383"></a>

### F-MODEL-383 · Precision of numeric fields

`calculation` · trigger `called-by: Document.precision, formatting and reports (get_field_precision)` · applies to all documents · confidence high

The precision of a numeric field is its own `precision` when set. Otherwise a Currency field uses the configured currency precision when one is set (zero included), else the decimals of the number format for the currency passed in or resolved from the document; other field types use the default `float_precision`, or 3 when that is empty or zero. When `use_number_format_from_currency` is on and the currency has its own `number_format`, that format supplies the decimals.

**Settings**

- Default `currency_precision`: decimals of Currency fields.
- Default `float_precision`: decimals of other numeric fields.
- System Settings `use_number_format_from_currency`: use the currency number format.

**Evidence** [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1412–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1412-L1413) `get_currency_precision`

---

<a id="f-model-384"></a>

### F-MODEL-384 · Standard definitions for system fields

`data-model` · trigger `called-by: formatting and fetching` · applies to all documents · confidence high

System fields have implied types: creation and modified are Datetime, idx and docstatus Int, owner and modified_by links to User, the others Data.

**Evidence** [meta.py L971–981](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L971-L981) `get_default_df`

---

<a id="f-model-385"></a>

### F-MODEL-385 · Dropping unused database columns

`data-model` · trigger `api: Customize Form trim_table and get_orphaned_columns (the latter for System Manager, dry run); called-by: the trim_tables site command` · applies to all documents · confidence high

Trimming a type compares its database columns with the value-holding non-virtual fields of freshly built metadata and drops the columns that match none, except default, optional and parent linkage columns, names starting with an underscore and generated columns. A dry run only returns the list. The column cache of the table is cleared. Trimming all types covers those that are neither Single nor virtual (or the one named); a failing type is skipped, with a message unless quiet.

**Porting notes**

- Dropping a column destroys its data and cannot be undone by rolling the definition back.

**Evidence** [meta.py L984–1012](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L984-L1012) `trim_tables`; [meta.py L1015–1038](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1015-L1038) `trim_table`; [meta.py L1028–1029](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1028-L1029) `trim_table.is_internal`

---

<a id="f-model-386"></a>

### F-MODEL-386 · Serialising metadata

`data-model` · trigger `called-by: Meta.as_dict` · applies to all documents · confidence high

Serialising metadata omits cached properties at the top level and turns each list whose first element is a document into a list of serialised documents; other lists, including empty ones, are left out. A value is kept when it is text, a number or a datetime, or when it is null and nulls were not excluded; anything else is dropped. Finally the five DocType table lists are present as empty lists when unset.

**Evidence** [meta.py L1077–1099](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1077-L1099) `_serialize`; [meta.py L45–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L45-L46) `<module>`; [document.py L93–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L93-L101) `<module>`

---

<a id="f-model-387"></a>

### F-MODEL-387 · Naming series without digits gets five

`naming` · trigger `called-by: NamingSeries` · applies to all documents · confidence high

A series pattern containing no hash sign has a dot and five hash signs appended.

**Evidence** [naming.py L52–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L52-L56) `NamingSeries.__init__`

---

<a id="f-model-388"></a>

### F-MODEL-388 · Naming series syntax validation

`validation` · trigger `called-by: generate_next_name and naming settings` · applies to all documents · confidence high

A series must contain a dot, use only word characters, spaces, hyphen, slash, dot, hash and braces, and have a dot before its hash signs.

**Refused when**

- No dot.
- Disallowed characters.
- Hashes not preceded by a dot.

**Evidence** [naming.py L59–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L59-L79) `NamingSeries.validate`; [naming.py L24–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L24) `<module>`

---

<a id="f-model-389"></a>

### F-MODEL-389 · Generating a name from a series

`naming` · trigger `called-by: make_autoname` · applies to all documents · confidence high

Unless validation is disabled the series is validated, split at dots and parsed with the document.

**Evidence** [naming.py L82–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L82-L86) `NamingSeries.generate_next_name`

---

<a id="f-model-390"></a>

### F-MODEL-390 · Counter prefix of a series

`naming` · trigger `called-by: counter maintenance` · applies to all documents · confidence high

The prefix under which a series counter is stored is the text built before the first group of hash signs, after date parts, custom tokens and field values are resolved; no counter is read or changed to find it. The series is not syntax-checked here.

**Refused when**

- The series yields no counter part: refused as invalid.

**Evidence** [naming.py L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L88-L110) `NamingSeries.get_prefix`; [naming.py L96–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L96-L99) `NamingSeries.get_prefix.fake_counter_backend`

---

<a id="f-model-391"></a>

### F-MODEL-391 · Series preview, reading and setting the counter

`naming` · trigger `api: Document Naming Settings get_current, update_series_start and preview_series` · applies to all documents · confidence high

A preview builds three names using the numbers 1 to 3, padded to the hash length, without touching counters. Reading the current value takes a row lock on the counter of the prefix and returns 0 when there is none. Setting the counter creates the row with 0 if it does not exist and then writes the new value converted to a whole number.

**Conditions**

- Setting the counter through the settings screen requires the System Manager role and a selected prefix, and records the old and new value in a Version entry.

**Refused when**

- No prefix is selected when setting the counter: refused.

**Evidence** [naming.py L112–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L112-L124) `NamingSeries.get_preview`; [naming.py L126–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L126-L135) `NamingSeries.update_counter`; [naming.py L137–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L137-L139) `NamingSeries.get_current_value`; [document_naming_settings.py L205–220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L205-L220) `DocumentNamingSettings.update_series_start`

---

<a id="f-model-392"></a>

### F-MODEL-392 · Name assignment: event, clearing, sequence and UUID

`naming` · trigger `called-by: Document.set_new_name, child naming` · applies to all documents · confidence high

The `before_naming` hook runs first. A name already on the document is cleared unless the naming rule, ignoring case, is `prompt` or `uuid`, or data is being imported. A non-Single type with rule `autoincrement` takes the next database sequence value and nothing else happens. A type whose rule is exactly `UUID` gets a version 7 UUID when it has no name, has a UUID object turned into text, or has a text name validated, and nothing else happens.

**Refused when**

- A supplied text name for a UUID type is not a valid UUID: refused.

**Edge cases**

- Neither the autoincrement nor the UUID branch runs the general name validation.

**Evidence** [naming.py L142–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L142-L176) `set_new_name`; [naming.py L202–208](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L202-L208) `is_autoincremented`

---

<a id="f-model-393"></a>

### F-MODEL-393 · Name assignment precedence

`naming` · trigger `called-by: Document.set_new_name, child row naming and row insert (set_new_name)` · applies to all documents · confidence high

For other types, an amended document first takes the amendment name if one results; otherwise, only for a document that is not amended, a Single takes its type name. While still unnamed, the Document Naming Rules, then the controller `autoname` hook, then the naming rule of the type are tried, and finally a random hash. The result of this path is validated and trimmed, except for an amendment name, which is returned at once.

**Conditions**

- Document.set_new_name skips a document whose name was already set unless forced; a `__newname` under the prompt rule or an explicit name is validated and used instead of this procedure, and in that explicit-name case children are still named.

**Porting notes**

- A Single with amended_from would skip the Single branch.

**Evidence** [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [document.py L985–1009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L985-L1009) `Document.set_new_name`

---

<a id="f-model-394"></a>

### F-MODEL-394 · Naming options of a type

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

The naming rule of the type is tested in this order, ignoring case: a `field:` prefix takes the trimmed text of the named field and refuses if empty; a `naming_series:` prefix uses the naming series; a `prompt` prefix requires a name already set; a `format:` prefix builds the name from the pattern; otherwise a rule containing a hash is used as a series. A rule matching none leaves the name empty, so a hash is assigned afterwards.

**Refused when**

- The `field:` source field is empty: refused saying the field is required.

**Evidence** [naming.py L211–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L211-L234) `set_name_from_naming_options`; [naming.py L584–590](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L584-L590) `_field_autoname`

---

<a id="f-model-395"></a>

### F-MODEL-395 · Configurable naming rules by priority

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

Log types, the definition types, DefaultValue and Patch Log are never named by rules. For other types the enabled Document Naming Rule records for the type are listed by `priority` descending (the list is cached) and applied one by one until a name results. A rule with conditions applies only when all match the document; its name is the parsed `prefix` followed by the next number of the counter for that prefix, padded to `prefix_digits`.

**Evidence** [naming.py L237–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L237-L258) `set_naming_from_document_naming_rule`; [document_naming_rule.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L92-L102) `DocumentNamingRule.apply`; [cache_manager.py L247–251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L247-L251) `get_doctype_map`

---

<a id="f-model-396"></a>

### F-MODEL-396 · Naming series property

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

When the document has no `naming_series`, the first non-empty option of that field is written into it. The name is then generated from the series with a dot and five hash signs appended; because only the first hash group takes a number, the appended group matters only for a series without hashes of its own.

**Refused when**

- No series value and no non-empty option: refused saying the naming series is mandatory.

**Evidence** [naming.py L261–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L261-L269) `set_name_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`; [naming.py L356–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L356-L360) `parse_naming_series`

---

<a id="f-model-397"></a>

### F-MODEL-397 · Random hash names

`naming` · trigger `called-by: make_autoname with key hash` · applies to all documents · confidence high

The hash name is the last character of the request trace identifier (nothing when there is none), then 3 base-32 characters of the time in tenths of a second, wrapping every 32 to the power 4, then 7 random base-32 characters, the whole cut to 10 characters. Base-32 text is lower case. Any other key is handled as a naming series, generated with the document.

**Evidence** [naming.py L290–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L294) `make_autoname`; [naming.py L297–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L297-L308) `_get_timestamp_prefix`; [naming.py L311–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L311-L324) `_generate_random_string`

---

<a id="f-model-398"></a>

### F-MODEL-398 · Parsing series parts

`naming` · trigger `called-by: all series naming` · applies to all documents · confidence high

A series is split at dots and empty parts are skipped. The first part starting with a hash takes the next counter value, keyed by the text built so far and padded to the number of characters in that part; later hash parts add nothing. Otherwise the first registered `naming_series_variables` hook for the token is used; else `YY`, `MM`, `DD`, `YYYY`, `JJJ` give the current two-digit year, month, day, four-digit year and day of year, `WW` the week, `timestamp` the current time; else, with a document, a part that starts with a brace or names a value on the document takes that value; else the part is literal. A whole decimal number is written without decimals, other supported values as trimmed text, and a missing value adds nothing.

**Porting notes**

- Dates come from the current time, not the posting date, unless a custom parser uses the document.

**Evidence** [naming.py L327–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L327-L390) `parse_naming_series`; [naming.py L393–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L393-L395) `has_custom_parser`; [naming.py L29–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L29-L37) `<module>`

---

<a id="f-model-399"></a>

### F-MODEL-399 · Week number at year boundaries

`calculation` · trigger `called-by: parse_naming_series` · applies to all documents · confidence high

The ISO week is used, except that in January a week of 52 or more becomes 00 and in December a week of 1 becomes 53.

**Evidence** [naming.py L400–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L400-L408) `determine_consecutive_week_number`

---

<a id="f-model-400"></a>

### F-MODEL-400 · Series counter increment

`naming` · trigger `called-by: parse_naming_series` · applies to all documents · confidence high

The counter for a prefix is locked and incremented, or created at 1 (sqlite uses a single upsert), and zero-padded to the hash length; longer numbers are not cut.

**Porting notes**

- The counter row stays locked until the transaction ends, so concurrent creations of one prefix are serialised and a rollback also returns the number.
- Two transactions creating the first number of a new prefix at once are not protected by the row lock outside SQLite.

**Evidence** [naming.py L412–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L412-L435) `getseries`

---

<a id="f-model-401"></a>

### F-MODEL-401 · Name validity

`validation` · trigger `called-by: set_new_name, explicit naming on insert and rename (validate_name)` · applies to all documents · confidence high

A name must be truthy. An integer is accepted only for an autoincrement type, after which the database sequence is set so that this value counts as used. A text name may not begin with the word New, a space and the type name (tested before trimming); it is then trimmed, may not equal the type name unless the type is Single or the name is DocType, and may not contain an angle bracket.

**Refused when**

- No name: refused.
- An integer name for a type with a text key: refused.
- The name starts like a temporary New name: refused as a naming error.
- The name equals the type name of a non-Single type other than DocType: refused.
- The name contains `<` or `>`: refused.

**Edge cases**

- A name of only spaces passes the emptiness test and is returned empty.

**Evidence** [naming.py L504–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L504-L531) `validate_name`

---

<a id="f-model-402"></a>

### F-MODEL-402 · Making a value unique by suffix

`naming` · trigger `called-by: controllers naming contacts, cards, charts and reports (append_number_if_name_exists)` · applies to all documents · confidence high

If a record matches the value in the given field (plus any extra filters), a suffix is added; otherwise the value is returned unchanged. The records whose field is the value, the separator (default a hyphen) and digits are searched, taking the longest and then greatest; the next number is its suffix plus 1, or 1 if none. The number is raised while a record with that value exists, ignoring the extra filters, and appended after the separator.

**Evidence** [naming.py L534–561](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L534-L561) `append_number_if_name_exists`

---

<a id="f-model-403"></a>

### F-MODEL-403 · Name of an amendment

`naming` · trigger `called-by: set_new_name` · applies to all documents · confidence high

The amendment naming rule is the `action` of Amended Document Naming Settings for the type, else Document Naming Settings `default_amend_naming`. Under Default Naming no amendment name is produced and normal naming follows. Otherwise, if the cancelled original was not itself an amendment, the name is its name followed by -1; if it was, the last hyphen part is read as a number (non-numeric counts as 0), increased by 1 and replaces that part.

**Settings**

- Amended Document Naming Settings `action`: per-type rule.
- Document Naming Settings `default_amend_naming`: global fallback.

**Evidence** [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`

---

<a id="f-model-404"></a>

### F-MODEL-404 · Defaults and default field of dashboard links

`defaulting` · trigger `called-by: Meta.get_dashboard_data` · applies to all documents · confidence high

Missing transaction groups, non-standard field names and internal links start empty. For each visible link, the data's default field name is set from the first link that has one; a direct link records its field name by linked type, while a child link records the parent type with the table field and link field.

**Evidence** [meta.py L789–804](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L789-L804) `Meta.add_doctype_links`; [meta.py L838–844](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L838-L844) `Meta.add_doctype_links`

---

<a id="f-model-405"></a>

### F-MODEL-405 · Caching of resolved field currency

`data-model` · trigger `called-by: get_field_currency` · applies to all documents · confidence high

A resolved currency is cached for the request under the document type and the record name, or under the parent name when the value came from the parent rather than the row itself; later calls reuse it even if the field has since changed.

**Evidence** [meta.py L898–908](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L898-L908) `get_field_currency`; [meta.py L930–937](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L930-L937) `get_field_currency`

---

<a id="f-model-406"></a>

### F-MODEL-406 · Giving back the last series number on delete

`naming` · trigger `called-by: delete_doc (update_naming_series)` · applies to all documents · confidence high

For a key containing `.#`, the part after the last dot is treated as the hash group; if it has no hash, the first hash group anywhere in the key is removed from the prefix and that trailing text is removed from the name, and with no hash at all nothing happens. A key without `.#` is all prefix. When the prefix still contains dots, it is parsed only to learn its length, and the actual prefix and number are cut from the name of the document; otherwise the number is the name with the prefix removed. The counter row is locked and reduced by 1 only if its value equals that number.

**Conditions**

- The type has a naming rule.
- For a `naming_series:` rule the document has a `naming_series`, which is the key.
- Otherwise the text of the rule before the first colon is not exactly Prompt, field, hash or autoincrement, and the whole rule is the key.

**Edge cases**

- The exclusion list is case sensitive, so a lower-case prompt rule is still processed; its counter normally does not match.
- Only the latest number is ever returned; deleting an older document leaves a gap.

**Evidence** [naming.py L438–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L438-L490) `revert_series_if_last`; [delete_doc.py L264–270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L264-L270) `update_naming_series`; [delete_doc.py L204–204](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L204-L204) `delete_doc`

**Tests cited** `TestNaming.test_revert_series_date_based_cross_date`

---

<a id="f-model-407"></a>

### F-MODEL-407 · Field and prompt naming

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

A `field:` naming rule takes the value of the field named after the prefix, converted to text and trimmed; a missing value becomes an empty string, which the caller refuses. A prompt rule generates nothing and only requires that a name has already been set.

**Refused when**

- A prompt rule and the document has no name: refused, asking the user to set the document name.

**Evidence** [naming.py L584–590](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L584-L590) `_field_autoname`; [naming.py L593–600](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L593-L600) `_prompt_autoname`

---

<a id="f-model-408"></a>

### F-MODEL-408 · Format naming

`naming` · trigger `called-by: set_name_from_naming_options` · applies to all documents · confidence high

In the text after the first colon, each braced item made of word characters, spaces, `|` or `#` is replaced by parsing its inner text as a single series part (date code, custom token, document field, hash counter or literal); everything else is literal. Each item is parsed on its own, so a braced counter such as `{#####}` is keyed by an empty prefix: all format rules that use a braced counter draw from the same counter row whatever their literal text or type.

**Edge cases**

- A braced item containing other characters, such as a hyphen, is left as written.
- The counter runs again for every braced hash item in the pattern.

**Porting notes**

- Do not assume per-prefix counters for format naming; reproduce or deliberately change the shared counter.

**Formula**

name = pattern with each &#123;part&#125; replaced by parse(part)

**Evidence** [naming.py L603–621](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L603-L621) `_format_autoname`; [naming.py L614–616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L614-L616) `_format_autoname.get_param_value_for_match`; [naming.py L25–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L25-L25) `<module>`; [naming.py L356–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L356-L360) `parse_naming_series`

---

<a id="f-model-409"></a>

### F-MODEL-409 · Argument normalisation of queries

`data-model` · trigger `called-by: frappe.get_list and the list view report endpoints (DatabaseQuery.execute)` · applies to all documents · confidence high

If the fields argument is a mapping, or a list whose first element is a list, it is treated as filters and the two arguments are swapped; they are also swapped when fields is given and filters is a list of two or more items beginning with text. With no fields, the plucked column or `name` is selected. The deprecated `limit_start`, `limit_page_length`, `start` and `page_length` fill `offset` or `limit` only when still unset, in that order, with a deprecation warning.

**Evidence** [qb_query.py L107–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L107-L121) `DatabaseQuery.execute`; [qb_query.py L154–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L154-L181) `DatabaseQuery.execute`; [qb_query.py L23–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L23-L24) `DatabaseQuery.__init__`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-410"></a>

### F-MODEL-410 · Virtual type queries need permission

`permission` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

A query on a virtual type is handed to the type controller before any database work. Unless permissions are ignored, the user must first have the select permission when that is all they have, else read, on the type (in the context of the parent type when given).

**Refused when**

- The user lacks the permission: refused.

**Evidence** [qb_query.py L123–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L123-L152) `DatabaseQuery.execute`

---

<a id="f-model-411"></a>

### F-MODEL-411 · Query execution and missing tables

`data-model` · trigger `called-by: get_list style callers` · applies to all documents · confidence high

Before building the query the table columns are read; a missing table gives an empty result when `ignore_ddl` is set and an error otherwise. The query builder receives fields, filters, `or_filters`, grouping, order, limit and offset (converted to whole numbers, so none becomes 0), distinct and the permission options. With `run` false the query object is returned unexecuted. A plucked query returns a list of values; otherwise rows are mappings, or lists with `as_list`, merged with `update`.

**Refused when**

- The table is missing and `ignore_ddl` is not set: the error propagates.

**Evidence** [qb_query.py L183–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L183-L216) `DatabaseQuery.execute`; [qb_query.py L229–233](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L229-L233) `DatabaseQuery.execute`

---

<a id="f-model-412"></a>

### F-MODEL-412 · Comment counts in list results

`data-model` · trigger `called-by: list views` · applies to all documents · confidence high

Comment counts are attached only when requested, rows are not lists, and the query is either not distinct or selects the document name itself. The stored `_comments` column is added to the query only when the query is not grouped and the table has it. Each mapping row then gets `_comment_count` equal to the length of that JSON list, or 0 when it is missing, not a list or unreadable, and the raw column is removed.

**Evidence** [qb_query.py L218–236](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L218-L236) `DatabaseQuery.execute`; [qb_query.py L249–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L249-L268) `DatabaseQuery._add_comment_count`

---

<a id="f-model-413"></a>

### F-MODEL-413 · Saving list settings

`data-model` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

When saving list settings is requested, the current user settings of the type are read, updated with the supplied ones (JSON text is decoded first), and the selected fields are recorded only when saving fields was also asked. The result is stored only if not empty. Any failure while saving is silently ignored so the query result is still returned.

**Evidence** [qb_query.py L238–247](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L238-L247) `DatabaseQuery.execute`; [qb_query.py L270–306](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L270-L306) `DatabaseQuery._save_user_settings`

---

<a id="f-model-414"></a>

### F-MODEL-414 · Delegating to a virtual controller

`integration` · trigger `called-by: DatabaseQuery.execute` · applies to all documents · confidence high

A virtual controller without `get_list` yields an empty list. Otherwise filters and `or_filters` are turned into filter objects (JSON text decoded), the page length is the first set of `page_length`, `limit` and `limit_page_length`, else 20, the start is the first set of `start`, `offset` and `limit_start`, else 0, and the controller receives the arguments its signature accepts.

**Evidence** [qb_query.py L339–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L339-L374) `DatabaseQuery._handle_virtual_doctype`

---

<a id="f-model-415"></a>

### F-MODEL-415 · Rename or retitle endpoint

`state` · trigger `api: frappe.model.rename_doc.update_document_title (POST; the form toolbar calls it with queuing requested)` · applies to all documents · confidence high

The endpoint accepts `new_title`/`title` and `new_name`/`name`, the former of each pair winning. Write permission on the document is required. The title changes only when a title is given, the title field is not `name` and the value differs; the name changes only when a new name is given and differs. `merge` and `enqueue` are read as booleans. It returns the name held by the document, which is the old name when the rename was queued.

**Refused when**

- The document name, title or new name is not text or empty: refused.
- No write permission: refused.

**Evidence** [rename_doc.py L23–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L23-L67) `update_document_title`; [rename_doc.py L106–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L106-L106) `update_document_title`

---

<a id="f-model-416"></a>

### F-MODEL-416 · Queued or immediate rename from the form

`automation` · trigger `called-by: update_document_title` · applies to all documents · confidence high

A rename is queued only when requested and the scheduler is active. In that case `before_rename` is run first and may replace the target name (a returned mapping gives it under `new`; an empty result keeps the requested name), then the document is locked and the rename queued on the given queue (default long) with a timeout of 36000 seconds. Otherwise the rename runs immediately and the document is reloaded.

**Edge cases**

- Rename validation is not run at request time for a queued rename; it runs inside the job, where `before_rename` is called again on the already transformed name.

**Evidence** [rename_doc.py L57–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L57-L81) `update_document_title`; [document.py L1676–1683](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1676-L1683) `Document._rename`

---

<a id="f-model-417"></a>

### F-MODEL-417 · Title change with or after rename

`state` · trigger `called-by: update_document_title` · applies to all documents · confidence high

When the title changes and a rename was queued, a separate job sets the title field on the record named by the requested new name. Otherwise the title field is set on the document and the document is saved normally, with a Saved notice.

**Refused when**

- Saving the title hits a duplicate entry: refused saying the record already exists, naming the original name.

**Edge cases**

- The title job uses the requested name, not the name `before_rename` may have substituted, and it is not ordered after the rename job by these lines.

**Evidence** [rename_doc.py L83–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L83-L104) `update_document_title`; [rename_doc.py L69–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L69-L79) `update_document_title`

---

<a id="f-model-418"></a>

### F-MODEL-418 · Rename entry arguments and validation step

`state` · trigger `called-by: Document._rename, frappe.rename_doc, bulk rename and controllers (rename_doc)` · applies to all documents · confidence high

A rename needs either type, old name and new name, or a document and new name. `force` and `merge` are read as booleans. For a type with naming rule Autoincrement both names are converted to whole numbers. When validation is on, `before_rename` may replace the target (a mapping result under `new`, any other non-empty result as the name itself) and the rename checks of [F-MODEL-425](/kb/rules/f-model-4/#f-model-425) and [F-MODEL-426](/kb/rules/f-model-4/#f-model-426) then run.

**Refused when**

- Neither argument combination is complete: a type error.

**Evidence** [rename_doc.py L109–168](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L109-L168) `rename_doc`

---

<a id="f-model-419"></a>

### F-MODEL-419 · Order of rename effects

`state` · trigger `called-by: rename_doc` · applies to all documents · confidence high

Without merge, the record, its naming field and its child rows are renamed; with merge only the assignments are combined at this point. Then, in order, static link values, dynamic link values and saved list settings are repointed; for a DocType rename, field options, row parent types and custom permissions; then file attachments and version history.

**Edge cases**

- A merge does not move the child rows of the old record; they go when the old record is deleted at the end.

**Evidence** [rename_doc.py L170–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L170-L190) `rename_doc`

---

<a id="f-model-420"></a>

### F-MODEL-420 · Events and cleanup after rename

`automation` · trigger `called-by: rename_doc` · applies to all documents · confidence high

After repointing, the record is loaded under its new name and its `after_rename` hook runs. Without merge the stored passwords move to the new name. A comment records the rename or the merge. With merge the old record is then deleted through the normal delete (honouring `ignore_permissions`, not forced). The document and global caches are cleared, a search index rebuild of the type is queued unless disabled, the user is alerted unless disabled, and watchers of the old name are notified after commit. The new name is returned.

**Porting notes**

- Everything runs in the surrounding transaction; no commit is made here.

**Evidence** [rename_doc.py L192–233](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L192-L233) `rename_doc`; [password.py L188–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L188-L192) `rename_password`

---

<a id="f-model-421"></a>

### F-MODEL-421 · Merging assignments

`data-model` · trigger `called-by: rename_doc with merge` · applies to all documents · confidence high

On merge, users listed in `_assign` of both records have the ToDo records on the old record that they own (`owner`) force-deleted. The surviving record then gets the union of both assignment lists, without a defined order.

**Edge cases**

- The ToDo filter uses the owner of the ToDo, which may differ from the assigned user.

**Evidence** [rename_doc.py L236–257](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L236-L257) `update_assignments`

---

<a id="f-model-422"></a>

### F-MODEL-422 · Updating saved list settings on rename

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence medium

Cached user settings are first written to the database. If the type has link fields, settings rows of the non-Single types holding them are selected where the whole stored text matches the old name (a `like` without wildcards), and in those, filter values equal to the old name under a matching link field name are replaced in the list, report and other views.

**Edge cases**

- Because the pattern has no wildcards and the stored value is a JSON document, the selection ordinarily matches nothing, so saved filters keep the old name.

**Open questions**

- Whether the missing wildcards are intended.

**Evidence** [rename_doc.py L260–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L260-L296) `update_user_settings`; [user_settings.py L89–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L89-L116) `update_user_settings_data`; [user_settings.py L58–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L58-L74) `sync_user_settings`

---

<a id="f-model-423"></a>

### F-MODEL-423 · Repointing permissions, attachments and versions

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

For a DocType rename, Custom DocPerm rows are repointed to the new parent without changing their modification time. For any type other than DocType, File rows attached to the old record are repointed. Version rows of the old record are always repointed.

**Evidence** [rename_doc.py L299–300](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L299-L300) `update_customizations`; [rename_doc.py L303–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L303-L309) `update_attachments`; [rename_doc.py L312–317](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L312-L317) `rename_versions`; [rename_doc.py L184–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L184-L190) `rename_doc`

---

<a id="f-model-424"></a>

### F-MODEL-424 · Renaming the record, autoname field and child rows

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

The name column is updated directly in the database. When the naming rule begins with `field:`, the named column is set to the new name. In each non-computed child table of the type, rows whose parent is the old name and whose `parenttype` is the type get the new parent. No events or validations of the record run for these writes, and the modification time is not set.

**Evidence** [rename_doc.py L320–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L320-L324) `rename_parent_and_child`; [rename_doc.py L327–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L327-L332) `update_autoname_field`; [rename_doc.py L409–416](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L409-L416) `update_child_docs`

---

<a id="f-model-425"></a>

### F-MODEL-425 · Rename refusals: target and source

`validation` · trigger `called-by: rename_doc` · applies to all documents · confidence high

Checks run in order: the type is not Single; the target row is looked up with a lock; the source exists; the names differ; a target found that differs from the new name only as the database compares text (case or accents) is treated as absent; a merge needs an existing target; a plain rename needs no existing target unless `ignore_if_exists` is set.

**Refused when**

- The type is Single: refused.
- The source record does not exist: refused.
- Old and new names are equal: refused.
- Merging and the target does not exist: refused.
- Not merging and the target already exists (without `ignore_if_exists`): refused.

**Evidence** [rename_doc.py L335–372](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L335-L372) `validate_rename`

---

<a id="f-model-426"></a>

### F-MODEL-426 · Rename permissions and allow-rename

`permission` · trigger `called-by: rename_doc and pre-checks` · applies to all documents · confidence high

Unless `ignore_permissions` is set, write permission on the old record is required, and on a merge also on the target. Unless `force` or `ignore_permissions` is set, the type must have `allow_rename`. The new name is then validated and trimmed by the general name rules. When a savepoint was requested, the work is rolled back to it at the end so the row lock is not kept.

**Refused when**

- No write permission on the record: refused.
- Merging without write permission on the target: refused.
- The type does not allow renaming: refused.

**Evidence** [rename_doc.py L374–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L374-L395) `validate_rename`; [rename_doc.py L351–353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L351-L353) `validate_rename`

---

<a id="f-model-427"></a>

### F-MODEL-427 · Type rename updates field options

`data-model` · trigger `called-by: rename_doc of a DocType` · applies to all documents · confidence high

When a DocType is renamed, field definitions of type Link, Table and Table MultiSelect that point at the old name are repointed, and then the `parenttype` of child rows is updated.

**Evidence** [rename_doc.py L398–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L398-L406) `rename_doctype`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`

---

<a id="f-model-428"></a>

### F-MODEL-428 · Updating link values

`data-model` · trigger `called-by: rename_doc and merge (update_link_field_values)` · applies to all documents · confidence high

For each link field, a Single holder is loaded and, if its value equals the old name, set and saved with mandatory and link checks and permissions off; an import error is ignored. For other holders the column is updated directly from the old to the new value as text, without changing the modification time. When a DocType is renamed and the holder is that type, its table is still addressed by the old name, and the cached field list is then re-labelled with the new name.

**Evidence** [rename_doc.py L419–455](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L419-L455) `update_link_field_values`

---

<a id="f-model-431"></a>

### F-MODEL-431 · Field options follow a type rename

`data-model` · trigger `called-by: rename_doctype` · applies to all documents · confidence high

When the server is in developer mode, every other type with a field whose `options` is the old name is loaded, repointed and saved. Then, in all modes, standard and custom field definitions of the given field type with that option, and every property setter of `options` with the old value, are rewritten directly.

**Settings**

- Site configuration `developer_mode`.

**Evidence** [rename_doc.py L529–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L529-L558) `update_options_for_fieldtype`

---

<a id="f-model-432"></a>

### F-MODEL-432 · Select fields listing a type name

`data-model` · trigger `called-by: available helper (get_select_fields)` · applies to all documents · confidence high

Returns Select fields (standard, custom and property setter) whose options contain the old name, excluding the new type itself (and the field named fieldtype for standard fields).

**Evidence** [rename_doc.py L572–608](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L572-L608) `get_select_fields`

---

<a id="f-model-433"></a>

### F-MODEL-433 · Rewriting a type name in select options

`data-model` · trigger `called-by: available helper (update_select_field_values)` · applies to all documents · confidence high

Select options (standard, custom, property setter) outside the new type that contain the old name next to a line break have every occurrence of the old text replaced; a sole option without line break is not matched.

**Evidence** [rename_doc.py L618–635](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L618-L635) `update_select_field_values`

---

<a id="f-model-434"></a>

### F-MODEL-434 · Row parent type follows a type rename

`data-model` · trigger `called-by: rename_doctype` · applies to all documents · confidence high

The child types are collected from the table fields of the renamed type (standard and custom), plus the values of `options` property setters on those field names. For each distinct non-virtual child type, rows whose `parenttype` is the old name get the new one.

**Evidence** [rename_doc.py L638–667](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L638-L667) `update_parenttype_values`

---

<a id="f-model-435"></a>

### F-MODEL-435 · Dynamic links follow a rename

`data-model` · trigger `called-by: rename_doc` · applies to all documents · confidence high

For every dynamic link field known to point at the type (virtual holders skipped), rows whose type column is the type and whose value is the old name get the new name. For a Single holder both stored values are checked first. When the holder is the record type itself under its new name, its table is still addressed by the old name.

**Edge cases**

- The list of holders comes from the cached dynamic link map ([F-MODEL-324](/kb/rules/f-model-3/#f-model-324), [F-MODEL-114](/kb/rules/f-model-1/#f-model-114)), so a holder not yet in that cache is missed.

**Evidence** [rename_doc.py L670–689](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L670-L689) `rename_dynamic_links`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-436"></a>

### F-MODEL-436 · Bulk rename limits and input

`validation` · trigger `called-by: bulk rename tool and command line (bulk_rename)` · applies to all documents · confidence high

Bulk renaming requires a non-empty list of rows. When it is not run from the console, a list of more than 500 rows is refused.

**Refused when**

- No rows.
- More than 500 rows from the interface.

**Evidence** [rename_doc.py L697–703](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L697-L703) `bulk_rename`

---

<a id="f-model-437"></a>

### F-MODEL-437 · Bulk rename processing

`automation` · trigger `called-by: the bulk rename command line and server code (bulk_rename)` · applies to all documents · confidence high

Each row with a non-empty old and new name is renamed in turn, merging when its third value is the text 1 or true (any case), without rebuilding search per row. A success is committed; any exception is rolled back and logged, and processing continues. Rows lacking either name are skipped silently. One search rebuild for the type is queued at the end. From the console messages are printed; otherwise the log is returned.

**Edge cases**

- Renames committed before a later failure stay.

**Evidence** [rename_doc.py L705–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L705-L729) `bulk_rename`

---

<a id="f-model-438"></a>

### F-MODEL-438 · Making one record the default

`state` · trigger `called-by: ERPNext BOM default handling and Item Manufacturer default handling (set_default)` · applies to all documents · confidence medium

The helper is meant to leave one record as default among those sharing a key value: if the record is not flagged `is_default` it is flagged through `frappe.db.set`, then `is_default` is set to 0 on every other record of the type with the same value of the key column, by direct update.

**Edge cases**

- No method named `set` is defined by the database layer for the main databases, so the flagging step would fail if reached; the known callers call the helper only for records already flagged.

**Evidence** [__init__.py L26–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L26-L35) `set_default`; [bom.py L813–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L813-L817) `BOM.manage_default_bom`; [item_manufacturer.py L60–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L60-L62) `ItemManufacturer.manage_default_item_manufacturer`

---

<a id="f-model-439"></a>

### F-MODEL-439 · Setting a property on matching fields

`data-model` · trigger `no caller found in the framework application (set_field_property)` · applies to all documents · confidence high

For every DocField row matching the filters, its DocType is loaded; the first field of that type matching the same filters gets the property set to the value and the type is saved. The transaction is committed at the end. No permission check is made here.

**Evidence** [__init__.py L38–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L38-L50) `set_field_property`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-440"></a>

### F-MODEL-440 · Script include expansion and path safety

`validation` · trigger `called-by: page script loading, form metadata scripts, query report scripts and message extraction (render_include)` · applies to all documents · confidence high

Include directives of the form app/path in script text are replaced by the file content, repeating for up to 5 passes while the include marker remains; directives nested deeper stay in the text. The resolved real path must lie inside the folder of the named application. An HTML file is converted to a script template before insertion.

**Refused when**

- The include marker is present but no directive matches the pattern: refused as an invalid include path.
- A resolved path lies outside the application folder: refused as unsafe.

**Evidence** [__init__.py L57–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L57-L92) `render_include`; [__init__.py L23–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L23-L23) `<module>`

---

<a id="f-model-441"></a>

### F-MODEL-441 · Values to fetch when a link is chosen

`defaulting` · trigger `no caller found in the framework application (get_fetch_values)` · applies to all documents · confidence high

For each field fetched through the link, the result starts as None; if a value was chosen and exists, the source values are filled. With no fetch fields the result is empty. No permission check is made here.

**Evidence** [__init__.py L103–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L103-L137) `get_fetch_values`

---

<a id="f-model-442"></a>

### F-MODEL-442 · Dispatch on the first argument type

`data-model` · trigger `called-by: get_doc` · applies to all documents · confidence high

A function registry keyed by type picks the implementation for the first positional argument by walking its class ancestry, falling back to the base function, which also serves calls without positional arguments.

**Evidence** [__init__.py L207–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L207-L229) `simple_singledispatch`; [__init__.py L210–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L210-L213) `simple_singledispatch.dispatch`; [__init__.py L215–220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L215-L220) `simple_singledispatch.register`; [__init__.py L223–226](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L223-L226) `simple_singledispatch.wrapper`

---

<a id="f-model-443"></a>

### F-MODEL-443 · Sampling link usage

`automation` · trigger `called-by: link validation for targets that are not child tables (notify_link_count)` · applies to all documents · confidence high

Link usage is counted only during a web request and for about one call in ten, chosen at random. Nothing is counted for DocType, Print Format, Role, Module Def, Communication, ToDo, Version, Error Log, Scheduled Job Log, Event Sync Log, Event Update Log, Access Log, View Log, Activity Log, Notification Log, Email Queue, DocShare, Document Follow, Console Log or User. Counts are held per request and handed to the shared buffer after commit.

**Evidence** [link_count.py L36–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L36-L46) `notify_link_count`; [link_count.py L9–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L9-L30) `<module>`; [document.py L3163–3164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3163-L3164) `Document.get_invalid_links`

---

<a id="f-model-444"></a>

### F-MODEL-444 · Buffering link counts

`automation` · trigger `called-by: after commit` · applies to all documents · confidence high

After commit, the counts of the request are added to a buffer in the shared cache keyed by type and name. A record already buffered always accumulates; a new record is added only while the buffer holds fewer than 256 entries, otherwise its count is discarded.

**Porting notes**

- The buffer is read and rewritten without a lock, so concurrent requests can lose counts.

**Evidence** [link_count.py L49–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L49-L69) `flush_local_link_count`; [link_count.py L33–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L33-L33) `<module>`

---

<a id="f-model-445"></a>

### F-MODEL-445 · Applying link counts to records

`automation` · trigger `scheduler: every 15 minutes (update_link_count)` · applies to all documents · confidence high

Each buffered count is added to the `idx` column of its target record and committed on its own. A missing table is skipped; any other error is raised at once, leaving the buffer in place. After all entries the buffer is deleted.

**Refused when**

- A database error other than a missing table while adding a count is raised again.

**Edge cases**

- After an error, counts already committed are applied again on the next run.
- Counts buffered between the read and the deletion are lost.

**Porting notes**

- Counts added between read and delete are lost.

**Evidence** [link_count.py L72–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L72-L86) `update_link_count`; [hooks.py L288–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L288-L295) `<module>`

---

<a id="f-model-447"></a>

### F-MODEL-447 · Masking patterns by field type

`calculation` · trigger `called-by: mask_pluck_results, mask_dict_results, mask_list_results, Document.mask_fields and report data filtering` · applies to all document types with masked fields · confidence high

`mask_field_value` returns a falsy value (empty string, missing value or zero) unchanged. A Data field whose options are Phone keeps its first 3 characters followed by six X characters when the value is longer than 3 characters; otherwise every character becomes X. A Data field whose options are Email is split at the at sign: the result is six X characters, an at sign and the second part, or only six X characters when there is no at sign. Date, Time and Datetime fields become fixed X patterns shaped like a date, a time of hours and minutes, or both. Every other field type, including numeric, Link and Data without those options, becomes eight X characters.

**Conditions**

- The caller has already decided that the field is masked for the current user.

**Edge cases**

- A value with several at signs keeps only the part between the first and the second one.
- A numeric value of zero is shown as zero, while any other number becomes a text of X characters.
- `Document.mask_fields` records the masked field names in `masked_fieldnames` on the document and on each masked child row, so that serialization does not turn the text back into a number.

**Porting notes**

- The result is always text, whatever the column type was.

**Evidence** [mask.py L6–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L6-L42) `mask_field_value`; [document.py L564–589](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L564-L589) `Document.mask_fields`; [query_report.py L1016–1023](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1016-L1023) `get_filtered_data`

**Tests cited** `TestMaskFieldValue.test_data_field_masked_as_xxxxxxxx`, `TestMaskFieldValue.test_phone_field_shows_prefix`, `TestMaskFieldValue.test_phone_field_short_value`, `TestMaskFieldValue.test_email_field_shows_domain`, `TestMaskFieldValue.test_datetime_field_masked`, `TestMaskFieldValue.test_none_value_is_not_masked`

---

<a id="f-model-448"></a>

### F-MODEL-448 · Masking plucked query values

`permission` · trigger `called-by: query builder result masking when results are plucked` · applies to all document types with masked fields · confidence high

When a query returns a flat list of values from its first selected expression, `mask_pluck_results` checks whether that expression refers to any masked field. For an expression object it looks at every field referenced anywhere inside it, so wrappers such as fallbacks, aggregates or arithmetic are still caught; for a plain item it compares only its `name`. On a match every value in the list is replaced using the pattern ([F-MODEL-447](/kb/rules/f-model-4/#f-model-447)) of the first matching masked field; otherwise the list is returned unchanged.

**Conditions**

- The queried document type is not a core type and has masked fields for the user.
- The query asked for plucked results.

**Edge cases**

- With no selected fields the result is returned as it is.
- Only the first selected expression is examined.
- An aggregate over a masked field, such as a count, is masked too.

**Open questions**

- If one expression references several masked fields, which pattern is used depends on the iteration order of the references returned by `fields_`.

**Evidence** [mask.py L67–87](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L67-L87) `mask_pluck_results`; [utils.py L122–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L122-L128) `mask_fields`

---

<a id="f-model-449"></a>

### F-MODEL-449 · Masking dictionary and tuple results

`permission` · trigger `called-by: query builder, child queries and list queries (DatabaseQuery) after fetching` · applies to all document types with masked fields · confidence high

`mask_dict_results` replaces, in every dictionary row, the value of each masked field whose field name is a key of the row; rows are changed in place. `mask_list_results` converts each tuple row to a list, masks the position recorded for each masked field name in the position map, and returns a new list of tuples. In both cases the pattern is that of [F-MODEL-447](/kb/rules/f-model-4/#f-model-447). The position map is keyed by the column alias when there is one and by the column name otherwise.

**Conditions**

- The query has masked fields for the current user.

**Edge cases**

- A masked column selected under a different alias is not recognised and is returned unmasked.
- A different column selected under the name of a masked field is masked.
- Fields that are not selected are ignored.
- In the list-query path the alias is split off only on a lower-case ` as `, and a backtick-quoted alias keeps its backticks, so its column is not recognised and stays unmasked; an upper-case AS fails as described in [F-MODEL-033](/kb/rules/f-model-1/#f-model-033).

**Porting notes**

- Masking is applied to the fetched result, so filtering and sorting still work on the real values.

**Evidence** [mask.py L100–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L100-L104) `mask_dict_results`; [mask.py L118–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L118-L126) `mask_list_results`; [utils.py L130–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L130-L142) `mask_fields`; [db_query.py L260–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L260-L279) `DatabaseQuery.mask_fields`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-model-450"></a>

### F-MODEL-450 · Propagating a changed master value to linked records

`automation` · trigger `called-by: Customer.update_customer_groups through update_linked_doctypes` · applies to Customer, all types linking to both the master and the linked type · confidence medium

`update_linked_doctypes` copies a changed value of a master onto every record that links to that master. For each pair found by [F-MODEL-451](/kb/rules/f-model-4/#f-model-451) it writes the new value into the column linking to the second type, on all rows whose column linking to the master equals the master name and whose current value differs from the new one. The only caller in ERPNext is the customer: when the customer group was detected as changed on an existing customer, the new group is pushed to linked records, skipping Lead, Opportunity, POS Profile, Tax Rule and Pricing Rule.

**Conditions**

- The caller sets the flag only when the saved customer group differs from the stored one and the customer is not new.

**Edge cases**

- Rows are changed whatever their document status, including submitted and cancelled documents.
- Rows whose current value is NULL are not matched by the not-equal filter, because the legacy NULL fallback applies only when `db_query_compat` is on and `set_value` does not turn it on.
- The write bypasses document events and validations of the changed records.

**Open questions**

- Whether the database layer updates the modification timestamp of these rows depends on the `set_value` defaults outside the cited lines.

**Evidence** [rename_doc.py L18–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L18-L29) `update_linked_doctypes`; [customer.py L366–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L366-L371) `Customer.update_customer_groups`; [customer.py L269–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L269-L273) `Customer.check_customer_group_change`; [database.py L1008–1023](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1008-L1023) `Database.set_value`; [query.py L2058–2059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2058-L2059) `Engine._should_apply_ifnull`

---

<a id="f-model-451"></a>

### F-MODEL-451 · Finding the types that link to both masters

`data-model` · trigger `called-by: update_linked_doctypes` · applies to all document types · confidence high

`get_fetch_fields` takes the link fields pointing to the first type and those pointing to the second type (from `get_link_fields`) and returns every combination in which both fields belong to the same document type. Each entry gives that type, the field linking to the first type and the field linking to the second. Types named in `ignore_doctypes` are left out, and so are Single types.

**Edge cases**

- A type with several link fields to either master yields one entry per combination.
- Link fields come from standard fields, custom fields and property setters that change the options of a field; virtual types and virtual fields are excluded.
- Child table types are included when both fields are on the same child type.

**Porting notes**

- `get_link_fields` caches its result per type in request flags.

**Evidence** [rename_doc.py L32–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L32-L63) `get_fetch_fields`; [rename_doc.py L469–480](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L469-L480) `get_link_fields`; [rename_doc.py L464–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L464-L515) `get_link_fields`

---

<a id="f-model-452"></a>

### F-MODEL-452 · Moving data when a field is renamed

`data-model` · trigger `called-by: data migration patches calling rename_field (after the new schema is synchronised)` · applies to all document types · confidence high

`rename_field` moves stored data from an old field name to a new one, using uncached metadata. With validation on (the default) it prints a notice and does nothing when the new field does not exist, or when the type is not Single and has no column with the old name. For a field type that holds a value, a Single type has its stored entry renamed in the singles table; any other type has the new column overwritten with the old column on every row. It then updates saved reports ([F-MODEL-454](/kb/rules/f-model-4/#f-model-454)), list column preferences ([F-MODEL-456](/kb/rules/f-model-4/#f-model-456)) and, for Password fields, the stored secret. Property setters ([F-MODEL-457](/kb/rules/f-model-4/#f-model-457)) and saved filters ([F-MODEL-458](/kb/rules/f-model-4/#f-model-458)) are updated for every field type.

**Conditions**

- The document type has already been synchronised to the new definition.

**Steps**

1. Load fresh metadata and the new field.
2. Apply the two validation checks when `validate` is on.
3. Move data according to the kind of field.
4. Update property setters and then saved user settings.

**Edge cases**

- The old column is not dropped or cleared.
- Layout fields without a value move no data.
- The column copy has no condition and does not touch modification timestamps.
- With `validate` off and no new field, the routine fails with an error.

**Porting notes**

- All writes are direct SQL; no document events run and no cache is cleared here.

**Evidence** [rename_field.py L11–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L11-L56) `rename_field`; [password.py L196–198](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L196-L198) `rename_password_field`; [__init__.py L53–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L53-L66) `<module>`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`

---

<a id="f-model-453"></a>

### F-MODEL-453 · Renaming a child table field re-points its rows

`data-model` · trigger `called-by: rename_field` · applies to document types with Table or Table MultiSelect fields · confidence high

When the renamed field is a Table or Table MultiSelect field, `rename_field` rewrites `parentfield` from the old name to the new name in the child table named by the first line of the field options. No value column is copied, and saved reports and list column preferences are not updated for table fields.

**Edge cases**

- The update is not limited by parent type, so rows of other parent types that use the same child table with the same old field name are re-pointed as well.

**Evidence** [rename_field.py L11–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L11-L33) `rename_field`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`

---

<a id="f-model-454"></a>

### F-MODEL-454 · Saved report definitions follow a field rename

`data-model` · trigger `called-by: rename_field for value fields` · applies to Report · confidence high

`update_reports` selects non-standard Report Builder reports whose stored JSON text contains both the old field name and the type name. A filter whose first element is the type and second the old field is rewritten to the new field, keeping its third and fourth elements. A column pair of old field and type becomes new field and type. Other entries are kept as they are. A report is written back only if a filter, column or sort key ([F-MODEL-455](/kb/rules/f-model-4/#f-model-455)) changed.

**Edge cases**

- A rewritten report keeps only filters, columns, both sort keys and both sort orders; any other key stored in its JSON is lost.
- A rewritten filter keeps only four elements.
- Standard reports and other report types are not touched.

**Porting notes**

- The write is direct SQL, so the report is not revalidated and its modification time does not change.

**Evidence** [rename_field.py L59–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L59-L124) `update_reports`; [rename_field.py L60–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L60-L75) `update_reports._get_new_sort_by`

---

<a id="f-model-455"></a>

### F-MODEL-455 · Sort keys of saved reports follow a field rename

`data-model` · trigger `called-by: update_reports for sort_by and sort_by_next` · applies to Report · confidence high

For each of the two sort keys `sort_by` and `sort_by_next`, an empty key stays an empty text. A key written as type, dot, field is rewritten when both parts match the renamed type and old field. A key without a dot is rewritten only when the report is based on that type (`ref_doctype`) and the key equals the old field; the result is then the qualified form of type, dot and new field. Every other key is kept.

**Edge cases**

- A rewrite of a sort key alone is enough to save the report.

**Evidence** [rename_field.py L60–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L60-L75) `update_reports._get_new_sort_by`; [rename_field.py L108–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L108-L121) `update_reports`

---

<a id="f-model-456"></a>

### F-MODEL-456 · Saved list column preferences follow a field rename

`data-model` · trigger `called-by: rename_field for value fields` · applies to all document types · confidence high

`update_users_report_view_settings` reads every default value whose key starts with the list-settings prefix. Each value is a list of pairs of field name and type. Pairs matching both the old field name and the renamed type get the new name; other pairs are kept in order. Only values in which something changed are written back.

**Edge cases**

- A stored value that is not a list of two-element pairs makes the rename fail.
- Entries of all users are processed.

**Evidence** [rename_field.py L127–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L127-L147) `update_users_report_view_settings`

---

<a id="f-model-457"></a>

### F-MODEL-457 · Property setters and custom field positions follow a field rename

`data-model` · trigger `called-by: rename_field for every field type` · applies to Property Setter, Custom Field · confidence high

`update_property_setters` changes the field name of every property setter of the type that targets the old field. It also changes the insert-after reference (`insert_after`) of every custom field of the type that was positioned after the old field. Both use the new name.

**Evidence** [rename_field.py L151–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L151-L161) `update_property_setters`; [rename_field.py L52–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L52-L53) `rename_field`

---

<a id="f-model-458"></a>

### F-MODEL-458 · Saved view filters follow a field rename

`data-model` · trigger `called-by: rename_field for every field type` · applies to all document types · confidence high

After a field rename the cached user settings of all users are first flushed to the database ([F-MODEL-461](/kb/rules/f-model-4/#f-model-461)). The stored settings of the renamed type whose text contains the old field name are then selected, and in their view filters the field-name position equal to the old name is replaced with the new name ([F-MODEL-463](/kb/rules/f-model-4/#f-model-463)).

**Edge cases**

- Settings stored under other document types are not searched.
- Only the filters are rewritten; saved column lists and other preferences keep the old name.

**Evidence** [rename_field.py L166–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L166-L176) `update_user_settings`; [rename_field.py L55–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L55-L56) `rename_field`

---

<a id="f-model-459"></a>

### F-MODEL-459 · Reading a user's list settings

`data-model` · trigger `api: frappe.model.utils.user_settings.get; also form loading and list queries` · applies to all document types · confidence high

Settings are stored per user and document type. `get_user_settings` first reads the cache entry for the type and session user. On a miss it reads the database row, and uses the text of an empty object when there is none. Unless the caller reads for update, the value read is also put into the cache. The result is returned as JSON text, never empty.

**Edge cases**

- With `for_update` on, a database read does not fill the cache.
- A cached empty value is returned as the text of an empty object.

**Porting notes**

- The endpoint takes any document type name and checks no permission beyond the login required for the call; data is always limited to the session user.

**Evidence** [user_settings.py L14–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L14-L27) `get_user_settings`; [user_settings.py L84–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L84-L86) `get`

---

<a id="f-model-460"></a>

### F-MODEL-460 · Saving a user's list settings

`data-model` · trigger `api: frappe.model.utils.user_settings.save; also list queries and Event deletion` · applies to all document types · confidence high

`update_user_settings` writes only to the cache. Normally it reads the current settings and merges the new top-level keys over them, replacing each given key completely; if the current value decodes to a text (corrupt data from old code) it is treated as empty. When the caller passes `for_update`, the given JSON text replaces the whole settings without merging. The `save` endpoint parses the JSON it receives (an empty input means an empty object), merges it and returns the parsed input, not the merged result.

**Edge cases**

- The database is updated only by a later sync ([F-MODEL-461](/kb/rules/f-model-4/#f-model-461)).
- When an Event is deleted, its name is removed from the completed-events list in the deleting user's notification settings, the whole settings text is stored back with `for_update` and a sync runs at once.

**Evidence** [user_settings.py L33–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L33-L43) `update_user_settings`; [user_settings.py L79–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L79-L81) `save`; [event.py L225–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/event/event.py#L225-L239) `Event.remove_event_from_user_settings`

---

<a id="f-model-461"></a>

### F-MODEL-461 · Persisting cached user settings

`automation` · trigger `scheduler: hourly_maintenance; also before renames and on Event deletion` · applies to all document types · confidence high

`sync_user_settings` writes every cached settings entry to the database. The cache key is split at the double colon into document type and user, and the row for that user and type is inserted, or its data overwritten if it already exists. Entries stay in the cache and no database row is deleted.

**Edge cases**

- A cache entry that was set to an empty value after a rename ([F-MODEL-463](/kb/rules/f-model-4/#f-model-463)) is still returned by the cache scan, so a sync that runs before the user reads again would write that empty value over the stored data.

**Porting notes**

- Recent settings changes exist only in the cache until the next sync; losing the cache loses them.
- A type name or user name containing a double colon would break the key split.

**Open questions**

- Whether the data column accepts the empty value in the case above depends on the database schema.

**Evidence** [user_settings.py L60–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L60-L74) `sync_user_settings`; [hooks.py L326–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L326-L327) `<module>`; [redis_wrapper.py L260–262](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L260-L262) `RedisWrapper.hgetall`; [redis_wrapper.py L235–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L235-L239) `RedisWrapper.hset`

---

<a id="f-model-462"></a>

### F-MODEL-462 · Clearing cached settings of one type

`automation` · trigger `called-by: KanbanBoard.on_change` · applies to Kanban Board · confidence high

`clear_user_settings_cache` removes from the cache the settings entries of one document type for all users, chosen by the key prefix of type and double colon. Database rows are not touched. A Kanban board calls it for its reference type whenever it changes, after clearing that type's metadata cache.

**Edge cases**

- Changes that had not yet been synced to the database are lost for that type.
- With no matching key nothing is deleted.

**Evidence** [user_settings.py L48–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L48-L55) `clear_user_settings_cache`; [kanban_board.py L81–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/kanban_board/kanban_board.py#L81-L83) `KanbanBoard.on_change`

**Tests cited** `TestKanbanBoard.test_on_change_clears_only_reference_doctype_user_settings`

---

<a id="f-model-463"></a>

### F-MODEL-463 · Replacing values inside saved view filters

`data-model` · trigger `called-by: record rename (update_user_settings in rename_doc) and field rename (update_user_settings in rename_field)` · applies to all document types · confidence high

A saved view filter is a list whose positions are `doctype` 0, `docfield` 1, `operator` 2 and `value` 3. `update_user_settings_data` looks at the filters of the List, Gantt, Kanban, Calendar, Image, Inbox and Report views of one stored settings row. A filter part equal to the old value is replaced by the new one. When a condition position is given, filters whose part at that position differs from the condition value are skipped; a record rename uses this to replace the value only in filters on a particular field. If anything changed, the row is written back and its cache entry is set to an empty value so that the next read comes from the database.

**Edge cases**

- Rows without data, and views without filters, are left unchanged.
- Comparison is exact equality, so a list-valued filter containing the old name is not rewritten.

**Evidence** [user_settings.py L10–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L10-L10) `<module>`; [user_settings.py L92–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L92-L116) `update_user_settings_data`; [rename_doc.py L272–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L272-L294) `update_user_settings`; [rename_field.py L175–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_field.py#L175-L176) `update_user_settings`

---

<a id="f-model-464"></a>

### F-MODEL-464 · Active workflow of a document type

`data-model` · trigger `called-by: Meta.get_workflow, get_transitions, validate_workflow and workflow actions` · applies to all document types · confidence high

`get_workflow_name` returns the Workflow whose `document_type` is the type and whose `is_active` is 1. The answer is cached per type, with an empty text standing for no workflow. `get_workflow` loads that workflow document from the document cache.

**Edge cases**

- The first lookup of a type without a workflow returns no value, later ones the empty text; both mean no workflow.

**Evidence** [workflow.py L36–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L36-L41) `get_workflow_name`; [workflow.py L304–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L304-L304) `get_workflow`; [meta.py L396–397](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L396-L397) `Meta.get_workflow`

**Tests cited** `TestWorkflow.test_deleting_workflow_clears_cached_name`

---

<a id="f-model-465"></a>

### F-MODEL-465 · Available workflow transitions

`permission` · trigger `api: frappe.model.workflow.get_transitions; called-by: run_workflow_transition, validate_workflow, get_common_transition_actions` · applies to document types with an active workflow · confidence high

`get_transitions` returns the transitions of the workflow that start at the document's current state, whose allowed role is one of the session user's roles and whose condition ([F-MODEL-466](/kb/rules/f-model-4/#f-model-466)) is true, in the order of the workflow table. A document passed as a name-carrying dictionary or JSON is loaded and then re-read from the database first. A new document has no transitions. The user needs read permission on the document. Self-approval is not checked here; callers apply [F-MODEL-476](/kb/rules/f-model-4/#f-model-476).

**Steps**

1. Reload the document unless a document object was passed.
2. Return an empty list for a new document.
3. Check read permission.
4. Require a current state.
5. Filter the transitions by state, role and condition.

**Refused when**

- Refused when the user has no read permission on the document.
- Refused when the state field of the document is empty; with `raise_exception` the workflow state error is raised without a message, otherwise the user is told that the workflow state is not set.

**Porting notes**

- The form shows these actions only for a saved, unchanged document and repeats the role and self-approval checks in the browser.

**Evidence** [workflow.py L45–78](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L45-L78) `get_transitions`

---

<a id="f-model-466"></a>

### F-MODEL-466 · Transition condition expressions

`calculation` · trigger `called-by: get_transitions and workflow action notifications` · applies to document types with an active workflow · confidence high

A transition without a `condition` is always allowed. Otherwise the condition is evaluated in a restricted sandbox with the document available as `doc` (as a dictionary). The sandbox offers only `get_value` and `get_list` database reads, the session, and the date helpers `now_datetime`, `add_to_date`, `get_datetime` and `now`. The truth of the result decides.

**Edge cases**

- An error inside the expression is not caught here and aborts the operation.

**Evidence** [workflow.py L98–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L98-L101) `is_transition_condition_satisfied`; [workflow.py L83–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L83-L94) `get_workflow_safe_globals`

**Tests cited** `TestWorkflow.test_workflow_condition`

---

<a id="f-model-467"></a>

### F-MODEL-467 · Value written by a workflow state

`calculation` · trigger `called-by: run_workflow_transition` · applies to document types with an active workflow · confidence high

`evaluate_workflow_value` computes the value a workflow state writes into its update field. An empty configured value gives no value. With `evaluate_as_expression` on, the text is evaluated in the same sandbox as transition conditions with the document as `doc`. With it off, the configured text is used literally.

**Settings**

- Workflow state row `evaluate_as_expression`: evaluate the update value or take it literally.

**Refused when**

- Refused when evaluating the expression raises any error; the user is told the workflow update value is an invalid expression and why.

**Evidence** [workflow.py L104–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L104-L116) `evaluate_workflow_value`; [workflow.py L83–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L83-L94) `get_workflow_safe_globals`

**Tests cited** `TestWorkflow.test_dynamic_update_value_expression`, `TestWorkflow.test_static_value_when_expression_disabled`, `TestWorkflow.test_invalid_expression_raises_error`

---

<a id="f-model-468"></a>

### F-MODEL-468 · Applying a workflow action

`permission` · trigger `api: frappe.model.workflow.apply_workflow; called-by: bulk approval, the email action confirmation (confirm_action) and other server code` · applies to document types with an active workflow · confidence high

`run_workflow_transition` builds the document from the input and re-reads it from the database, so unsaved client changes are discarded. It takes the transitions available to the user ([F-MODEL-465](/kb/rules/f-model-4/#f-model-465)); the requested action must be among them, and if several rows carry that action the last one wins. The self-approval rule ([F-MODEL-476](/kb/rules/f-model-4/#f-model-476)) must allow the user. `apply_workflow` returns a copy of the resulting document without the values the user may not read.

**Refused when**

- Refused with a workflow transition error when the action is not among the available transitions.
- Refused when self-approval is not allowed for this user and transition.

**Edge cases**

- The email confirmation endpoint runs the same transition and commits.

**Evidence** [workflow.py L119–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L119-L122) `apply_workflow`; [workflow.py L127–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L127-L143) `run_workflow_transition`; [workflow_action.py L157–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L157-L165) `confirm_action`

**Tests cited** `TestWorkflow.test_approve`, `TestWorkflow.test_wrong_action`, `TestWorkflowFieldLevelRead.test_whitelisted_apply_workflow_omits_unreadable_fields`

---

<a id="f-model-469"></a>

### F-MODEL-469 · State change and field update of a transition

`state` · trigger `called-by: run_workflow_transition` · applies to document types with an active workflow · confidence high

The workflow state field of the document is set to the transition's `next_state`. The first state row of the workflow with that name is then taken. If it names an `update_field`, that field of the document is set to the value computed by [F-MODEL-467](/kb/rules/f-model-4/#f-model-467), which is evaluated after the state has already changed.

**Edge cases**

- An empty configured update value clears the update field.
- These changes are only in memory until the save, submit or cancel of [F-MODEL-472](/kb/rules/f-model-4/#f-model-472).

**Evidence** [workflow.py L145–156](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L145-L156) `run_workflow_transition`

**Tests cited** `TestWorkflow.test_approve`, `TestWorkflow.test_dynamic_update_value_with_doc_field`

---

<a id="f-model-470"></a>

### F-MODEL-470 · Transition tasks

`automation` · trigger `called-by: run_workflow_transition` · applies to document types with an active workflow · confidence high

If the transition names a set of transition tasks, its enabled rows are read in row order. Each task is either a built-in one ([F-MODEL-471](/kb/rules/f-model-4/#f-model-471)) or one that an application registers under `workflow_methods`. All tasks are resolved before any is run. Those not marked `asynchronous` then run at once, in order, with the document, in the same transaction and before the document is saved. Those marked asynchronous are queued afterwards to run as background jobs after the commit.

**Refused when**

- Refused when a task name is neither built in nor registered by an application.

**Edge cases**

- Changes a synchronous task makes to the document are part of what is saved next.
- Tasks also run when the document is then queued for submission or cancellation.

**Porting notes**

- When two applications register the same task name, the later entry wins.

**Evidence** [workflow.py L158–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L158-L209) `run_workflow_transition`

**Tests cited** `TestWorkflow.test_sync_tasks`

---

<a id="f-model-471"></a>

### F-MODEL-471 · Built-in workflow tasks

`integration` · trigger `called-by: run_workflow_transition` · applies to document types with an active workflow · confidence high

Two transition tasks are built in. The Webhook task sends the linked Webhook for the document immediately: up to 3 attempts, each with the webhook's `timeout` or 5 seconds, every attempt logged; a failure of the last attempt that is not a read timeout is raised only when the webhook event is `workflow_transition`. The Server Script task runs the linked script with the document available as `doc`, and requires the script type Workflow Task.

**Refused when**

- The Server Script task is refused as not found when the script type is not Workflow Task.

**Edge cases**

- An error while building the request is logged and the webhook is silently skipped.
- Read timeouts are retried without a pause and never raised; other failures pause for 3 times the attempt index plus 1 second before the next attempt.

**Porting notes**

- A synchronous webhook task performs the network call inside the database transaction of the transition.

**Evidence** [workflow.py L20–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L20-L20) `<module>`; [workflow.py L182–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L182-L190) `run_workflow_transition`; [webhook.py L76–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/webhook/webhook.py#L76-L77) `Webhook.execute_for_doc`; [webhook.py L167–197](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/webhook/webhook.py#L167-L197) `enqueue_webhook`; [server_script.py L232–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/server_script/server_script.py#L232-L243) `ServerScript.execute_workflow_task`

**Tests cited** `TestWorkflow.test_sync_tasks`

---

<a id="f-model-472"></a>

### F-MODEL-472 · Document operation performed by a transition

`state` · trigger `called-by: run_workflow_transition` · applies to document types with an active workflow · confidence high

The new state's `doc_status` (empty means 0) is compared with the document's current status. Draft to draft saves the document. Draft to submitted submits it. Submitted to submitted saves it as an update after submission. Submitted to cancelled cancels it. Every other combination is refused. Submission and cancellation may instead be queued ([F-MODEL-473](/kb/rules/f-model-4/#f-model-473)). After the operation a comment of type Workflow holding the translated state name is added to the document, and the document is returned.

**Refused when**

- Refused with an illegal document status message when the status change is not one of the four allowed, for example draft to cancelled, submitted to draft, or any action on a cancelled document.

**Edge cases**

- The save, submit or cancel runs the usual permission checks and validations, including [F-MODEL-475](/kb/rules/f-model-4/#f-model-475).
- The comment is inserted without a permission check.

**Evidence** [workflow.py L214–236](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L214-L236) `run_workflow_transition`; [document.py L2098–2108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2098-L2108) `Document.add_comment`

**Tests cited** `TestWorkflow.test_approve`

---

<a id="f-model-473"></a>

### F-MODEL-473 · Workflow submission and cancellation in the background

`automation` · trigger `called-by: run_workflow_transition` · applies to submittable document types with a workflow · confidence high

When a transition would submit or cancel a document whose type has `queue_in_background` set and the scheduler is active, a submission queue entry is created instead and the document is returned at once, with no workflow comment. The queued job receives the in-memory document, so the new state and update field are saved when the job submits or cancels it. If an entry with status Queued already exists for the document, no second one is created and the user is only told it is already queued.

**Settings**

- Document type `queue_in_background`: submit and cancel run as a background job.
- System setting `submission_queue_timeout`: job timeout in seconds, 600 when unset.

**Edge cases**

- With the scheduler inactive the operation runs immediately.
- The returned document shows the new state although the database is not changed yet.
- In the already-queued case the change made in memory by this call is discarded.

**Evidence** [workflow.py L217–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L217-L230) `run_workflow_transition`; [submission_queue.py L167–191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L167-L191) `queue_submission`; [submission_queue.py L78–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L78-L84) `SubmissionQueue.after_insert`; [submission_queue.py L45–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L45-L46) `SubmissionQueue.queued_doc`

**Tests cited** `TestWorkflow.test_queued_workflow_action_returns_doc`

---

<a id="f-model-474"></a>

### F-MODEL-474 · Whether a submitted document may be cancelled directly

`permission` · trigger `api: frappe.model.workflow.can_cancel_document; client: form toolbar` · applies to document types with an active workflow · confidence high

`can_cancel_document` collects the workflow states whose `doc_status` is 2. With none, direct cancellation is allowed. Otherwise it is disallowed if any transition of the workflow leads into one of those states, whatever its starting state or role. The form of a type with a workflow shows the Cancel button only when the answer is yes.

**Edge cases**

- A cancelling state that no transition reaches still allows direct cancellation.

**Porting notes**

- This only controls the button; the cancel operation on the server does not call it.

**Evidence** [workflow.py L241–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L241-L249) `can_cancel_document`; [toolbar.js L861–870](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/toolbar.js#L861-L870) `<module>`

---

<a id="f-model-475"></a>

### F-MODEL-475 · Workflow state validation on save

`validation` · trigger `validate (Document.validate_workflow, not for cancel)` · applies to document types with an active workflow · confidence high

On save, submit and update after submission, `validate_workflow` reads the old state from the document as it was before saving and the new state from the document. An empty new state is set to the first state of the workflow; an empty or absent old state is taken as the first state. The old state must exist in the workflow. If old and new differ, the document must already exist, and one of the transitions available to the user from the stored document ([F-MODEL-465](/kb/rules/f-model-4/#f-model-465)) must lead to the new state.

**Conditions**

- The type has an active workflow and the framework is not being installed.

**Refused when**

- Refused when the old state is not a state of the workflow.
- Refused when a new document is placed in a state other than the first.
- Refused when no available transition leads from the old state to the new one.

**Edge cases**

- Self-approval is not checked here, so a direct change of the state field by the owner is accepted if role and condition allow the transition.
- The transition condition is evaluated against the stored document, not the values being saved.
- If the stored state is empty and the new state is not the first, the lookup of transitions fails because the stored document has no state.
- No check of who may edit in the current state is made here.

**Evidence** [workflow.py L258–300](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L258-L300) `validate_workflow`; [document.py L1154–1158](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1154-L1158) `Document.validate_workflow`; [document.py L1098–1098](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1098-L1098) `Document._validate`

**Tests cited** `TestWorkflow.test_if_workflow_set_on_action`

---

<a id="f-model-476"></a>

### F-MODEL-476 · Self approval rule

`permission` · trigger `called-by: run_workflow_transition, get_common_transition_actions and workflow action notifications` · applies to document types with an active workflow · confidence high

A user has approval access to a transition when the user is Administrator, or the transition has `allow_self_approval` set, or the user is not the `owner` of the document.

**Settings**

- Workflow transition `allow_self_approval`: lets the creator of the document perform the transition.

**Evidence** [workflow.py L308–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L308-L308) `has_approval_access`

---

<a id="f-model-477"></a>

### F-MODEL-477 · Workflow field lookups

`data-model` · trigger `called-by: cancel from the form, workflow action notifications and other server code` · applies to Workflow · confidence high

`get_workflow_state_field` and `send_email_alert` return the fields `workflow_state_field` and `send_email_alert` of a named workflow. Both read them through the cached-value lookup `get_workflow_field_value`.

**Evidence** [workflow.py L311–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L311-L312) `get_workflow_state_field`; [workflow.py L316–316](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L316-L316) `send_email_alert`; [workflow.py L320–320](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L320-L320) `get_workflow_field_value`

---

<a id="f-model-478"></a>

### F-MODEL-478 · Bulk workflow action size limits

`validation` · trigger `api: frappe.model.workflow.bulk_workflow_approval (POST only); client: list view workflow actions` · applies to document types with an active workflow · confidence high

The endpoint takes a JSON list of document names, a type and an action. Fewer than 20 names are processed within the request. From 20 up to 500 names the work is queued on the short queue with a timeout of 1000 seconds, placed at the front when the queue is starved, and the user is told it was queued. More than 500 names are refused.

**Refused when**

- Refused when more than 500 documents are given, with a too-many-documents message.

**Evidence** [workflow.py L325–340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L325-L340) `bulk_workflow_approval`; [list_view.js L3117–3122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/list/list_view.js#L3117-L3122) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-479"></a>

### F-MODEL-479 · Bulk workflow action execution

`automation` · trigger `called-by: bulk_workflow_approval` · applies to document types with an active workflow · confidence high

Collected messages are cleared first. Each document is loaded and put through the full single transition ([F-MODEL-468](/kb/rules/f-model-4/#f-model-468)), so all its checks apply per document. A success is committed at once. On any exception the failing document is rolled back and an error log entry referring to the Workflow and the action is written, and processing continues with the next name.

**Edge cases**

- Documents committed earlier stay committed when a later one fails.
- If the exception came without any collected message, the document is recorded as failed with the exception class and its first argument.

**Evidence** [workflow.py L348–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L348-L369) `_bulk_workflow_action`

---

<a id="f-model-480"></a>

### F-MODEL-480 · Classification and report of bulk workflow results

`automation` · trigger `called-by: _bulk_workflow_action` · applies to document types with an active workflow · confidence medium

After each document, unless a failure was already recorded for it, its collected messages are removed from the message log. A message with `raise_exception` set, or whose text contains the word Error, counts the document as failed; any other message counts it as successful. A document without messages is successful. At the end the failed and then the successful documents are each shown, only if non-empty, as a minimizable real-time message listing a link to every document and its messages. The indicator is orange when there are both, red when all failed and green otherwise.

**Edge cases**

- A document that failed with an exception after only an informational message was logged is classified from that message and can be listed as successful.
- Each message of a document is recorded as its own entry.

**Evidence** [workflow.py L370–393](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L370-L393) `_bulk_workflow_action`; [workflow.py L397–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L397-L412) `print_workflow_log`; [messages.py L131–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/messages.py#L131-L131) `get_message_log`

---

<a id="f-model-481"></a>

### F-MODEL-481 · Actions common to several documents

`permission` · trigger `api: frappe.model.workflow.get_common_transition_actions; client: list view selection` · applies to document types with an active workflow · confidence high

For each selected document (given as a list or JSON, with the type filled in when missing) the actions are those of the available transitions ([F-MODEL-465](/kb/rules/f-model-4/#f-model-465)) for which the self-approval rule ([F-MODEL-476](/kb/rules/f-model-4/#f-model-476)) allows the session user. The result is the intersection over all documents. As soon as a document offers no action, or the intersection becomes empty, an empty list is returned. A missing workflow state ends the loop and returns what had been collected up to then.

**Edge cases**

- The owner used for the self-approval check is the one in the data passed by the caller, not the one re-read from the database.
- An empty selection gives an empty list.
- Other errors, such as a missing read permission, are not caught.

**Evidence** [workflow.py L417–437](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L417-L437) `get_common_transition_actions`

**Tests cited** `TestWorkflow.test_get_common_transition_actions`

---

<a id="f-model-482"></a>

### F-MODEL-482 · Progress for bulk work

`automation` · trigger `called-by: _bulk_workflow_action` · applies to document types with an active workflow · confidence high

`show_progress` publishes a progress message only when the batch holds 5 or more documents. The percentage is the position of the current document, counted from the first, times 100 divided by the number of documents.

**Edge cases**

- The message is published before the current document is processed.

**Evidence** [workflow.py L441–443](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L441-L443) `show_progress`; [workflow.py L349–352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L349-L352) `_bulk_workflow_action`

---

<a id="f-model-483"></a>

### F-MODEL-483 · State forced to match a submit or cancel

`state` · trigger `before_submit and before_update_after_submit (Document.validate_workflow) and cancel (set_workflow_state_on_cancel)` · applies to submittable document types with a workflow · confidence high

After validation of a submit or update after submission, and during a cancel, `set_workflow_state_on_action` leaves the state unchanged if the current state is a workflow state whose `doc_status` equals the document status. Otherwise it sets the first workflow state whose `doc_status` is 1 for submit and update after submission, or 2 for cancel.

**Edge cases**

- If the workflow has no state with the needed status, the state stays as it is.
- The forced state is not checked against the transitions or the user's roles, and the state's update field is not written.

**Evidence** [workflow.py L447–460](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L447-L460) `set_workflow_state_on_action`; [document.py L1159–1160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1159-L1160) `Document.validate_workflow`; [document.py L1165–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1165-L1166) `Document.set_workflow_state_on_cancel`; [document.py L848–851](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L848-L851) `Document._save`; [document.py L1163–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1163-L1166) `Document.set_workflow_state_on_cancel`

**Tests cited** `TestWorkflow.test_if_workflow_set_on_action`, `TestWorkflow.test_workflow_state_set_on_cancel_from_code`

---
