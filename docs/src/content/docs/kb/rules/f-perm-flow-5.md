---
title: "F-PERM-FLOW: rules 481 to 554"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-481"></a>

### F-PERM-FLOW-481 · Order preserving uniqueness and trimming

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Duplicates are dropped keeping the first occurrence. Trimming removes zero width marks anywhere and then the given characters from the ends.

**Evidence** [data.py L2580–2586](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2580-L2586) `unique`; [data.py L2589–2595](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2589-L2595) `strip`

---

<a id="f-perm-flow-482"></a>

### F-PERM-FLOW-482 · Text between two markers

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The longest text between the start and end patterns is returned; empty input gives empty text and no match returns the whole input. The markers are treated as patterns.

**Evidence** [data.py L2598–2604](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2598-L2604) `get_string_between`

---

<a id="f-perm-flow-483"></a>

### F-PERM-FLOW-483 · Markdown conversion

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

HTML is turned into markdown, and markdown into HTML with code blocks, tables, heading ids, a contents list and table and image classes; a conversion error gives nothing.

**Evidence** [data.py L2607–2616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2607-L2616) `to_markdown`; [data.py L2619–2636](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2619-L2636) `md_to_html`; [data.py L2639–2641](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2639-L2641) `markdown`

---

<a id="f-perm-flow-484"></a>

### F-PERM-FLOW-484 · Subset test

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

True when the number of common distinct members equals the length of the first list, so duplicates in that list make it false.

**Evidence** [data.py L2644–2646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2644-L2646) `is_subset`

---

<a id="f-perm-flow-485"></a>

### F-PERM-FLOW-485 · Random and content hashes

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A random hash is delegated to the framework generator. A SHA-256 hash of text or bytes is its hexadecimal digest, recognised as 64 hexadecimal characters.

**Evidence** [data.py L2649–2654](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2649-L2654) `generate_hash`; [data.py L2657–2661](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2657-L2661) `sha256_hash`; [data.py L2664–2666](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2664-L2666) `is_sha256_hash`

---

<a id="f-perm-flow-486"></a>

### F-PERM-FLOW-486 · Subset of a mapping

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A new mapping is built that keeps only those keys of the source that are in the given list; listed keys that are absent are not added.

**Evidence** [data.py L2669–2675](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2669-L2675) `dict_with_keys`

---

<a id="f-perm-flow-487"></a>

### F-PERM-FLOW-487 · Guessing a date format

`calculation` · trigger `called-by:data import` · applies to all documents · confidence high

A trimmed text is tried against the date formats, then the time formats, then as a date and a time split at the first space. The first format that parses wins, so ambiguous dates are read day first; nothing is returned when no form fits.

**Evidence** [data.py L2678–2761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2678-L2761) `guess_date_format`; [data.py L2718–2726](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2718-L2726) `guess_date_format._get_date_format`; [data.py L2728–2736](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2728-L2736) `guess_date_format._get_time_format`

---

<a id="f-perm-flow-488"></a>

### F-PERM-FLOW-488 · Valid JSON text

`validation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Text that cannot be parsed as JSON raises a validation error.

**Refused when**

- The text is not valid JSON.

**Evidence** [data.py L2764–2768](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2764-L2768) `validate_json_string`

---

<a id="f-perm-flow-489"></a>

### F-PERM-FLOW-489 · Reading and writing JSON

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Text is parsed, a resulting object becomes an attribute dictionary and other values pass through. Writing uses the framework default options and falls back to the standard library when the fast encoder fails.

**Evidence** [data.py L2771–2779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2771-L2779) `parse_json`; [data.py L2782–2798](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2782-L2798) `orjson_dumps`

---

<a id="f-perm-flow-490"></a>

### F-PERM-FLOW-490 · Avatar information of a user

`report` · trigger `called-by:avatar template` · applies to User · confidence high

Email, image and full name of the user; a missing user yields the identifier as email and name with an empty image.

**Evidence** [data.py L2807–2822](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2807-L2822) `get_user_info_for_avatar`

---

<a id="f-perm-flow-491"></a>

### F-PERM-FLOW-491 · Python code fields

`validation` · trigger `called-by:document code field validation` · applies to all documents · confidence high

Empty code passes. Code is compiled, as an expression or a script; a syntax error is refused with the line and position, and any other compile problem only warns.

**Refused when**

- The code has a syntax error.

**Evidence** [data.py L2825–2853](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2825-L2853) `validate_python_code`

---

<a id="f-perm-flow-492"></a>

### F-PERM-FLOW-492 · Rich text result

`data-model` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The converted text keeps the contents list and metadata of the source.

**Evidence** [data.py L2857–2859](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2857-L2859) `UnicodeWithAttrs.__init__`

---

<a id="f-perm-flow-493"></a>

### F-PERM-FLOW-493 · Duration as hours, minutes and seconds

`report` · trigger `called-by:formatters and JSON responses` · applies to all documents · confidence high

A duration, or a number of seconds, is written as hours, two digit minutes and seconds, with hours not capped at a day and fractional seconds kept to 6 decimals.

**Evidence** [data.py L2862–2879](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2862-L2879) `format_timedelta`

---

<a id="f-perm-flow-494"></a>

### F-PERM-FLOW-494 · Parsing duration text

`calculation` · trigger `called-by:get_timedelta and get_time` · applies to all documents · confidence high

Text with a day count is read as days, hours, minutes and seconds, otherwise as hours, minutes and seconds; text matching neither is not handled and fails.

**Evidence** [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`; [data.py L70–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L70-L73) `<module>`

---

<a id="f-perm-flow-495"></a>

### F-PERM-FLOW-495 · Background job name

`naming` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The key, with the type and document name appended by underscores when given.

**Evidence** [data.py L2892–2898](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2892-L2898) `get_job_name`

---

<a id="f-perm-flow-496"></a>

### F-PERM-FLOW-496 · Invisible tracking pixel

`integration` · trigger `called-by:email read tracking` · applies to all documents · confidence high

The read tracking request is answered with a binary response holding a PNG file of one pixel, named as an imaginary pixel image.

**Evidence** [data.py L2901–2911](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2901-L2911) `get_imaginary_pixel_response`

---

<a id="f-perm-flow-497"></a>

### F-PERM-FLOW-497 · Is a link on this site

`validation` · trigger `called-by:web page view tracking` · applies to all documents · confidence high

A link starting with a slash, or whose host equals the site host, counts; an empty one does not.

**Edge cases**

- A link starting with two slashes points to another host but is accepted by the first test.

**Evidence** [data.py L2914–2919](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2914-L2919) `is_site_link`

---

<a id="f-perm-flow-498"></a>

### F-PERM-FLOW-498 · Bold markup and safe byte conversion

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Bold wraps text in strong tags. Encoding and decoding return the input unchanged when they fail, decoding first trying a fallback for an unknown encoding.

**Evidence** [data.py L2922–2924](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2922-L2924) `bold`; [data.py L2927–2932](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2927-L2932) `safe_encode`; [data.py L2935–2953](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2935-L2953) `safe_decode`

---

<a id="f-perm-flow-499"></a>

### F-PERM-FLOW-499 · Fake test data

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A named fake data generator produces the requested count, one by default, and a single item is unwrapped; an unknown generator name is refused.

**Refused when**

- The generator name is not known.

**Evidence** [data.py L2968–2982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2968-L2982) `mock`

---

<a id="f-perm-flow-500"></a>

### F-PERM-FLOW-500 · Nested default maps and memory use

`data-model` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

One helper builds a dictionary that creates further levels on access; another reports the resident memory of the process in MB.

**Evidence** [data.py L2986–2987](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2986-L2987) `recursive_defaultdict`; [data.py L2991–2995](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2991-L2995) `_get_rss_memory_usage`

---

<a id="f-perm-flow-501"></a>

### F-PERM-FLOW-501 · Adding campaign tracking to a link

`integration` · trigger `called-by:server scripts` · applies to all documents · confidence high

A mail link is returned unchanged. Source, medium and campaign are replaced by the slug of the matching UTM record when it has one, the lookups being cached. `utm_source` is always set; medium, campaign and content only when present. They override parameters of the same name already in the link.

**Evidence** [data.py L2998–3035](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2998-L3035) `add_trackers_to_url`; [data.py L3005–3009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3005-L3009) `add_trackers_to_url.get_utm_values`

---

<a id="f-perm-flow-502"></a>

### F-PERM-FLOW-502 · Reading campaign tracking from a link

`integration` · trigger `called-by:server code outside safe scripts` · applies to all documents · confidence high

The query parameters of the link are read and mapped to tracker records, optionally creating missing ones.

**Evidence** [data.py L3038–3043](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3038-L3043) `parse_and_map_trackers_from_url`

---

<a id="f-perm-flow-503"></a>

### F-PERM-FLOW-503 · Mapping tracker values to records

`automation` · trigger `called-by:parse_and_map_trackers_from_url` · applies to UTM Source, UTM Medium, UTM Campaign · confidence high

For source, medium and campaign the `utm_` parameter is preferred over the short name, and the record with a matching slug is used, else the raw value. With creation requested and no record of that name, one is saved ignoring permissions with an autogenerated description. Content is passed through; absent values are omitted.

**Evidence** [data.py L3046–3079](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3046-L3079) `map_trackers`

---

<a id="f-perm-flow-504"></a>

### F-PERM-FLOW-504 · Expanding linked records in results

`integration` · trigger `called-by:list REST endpoint and document API` · applies to all documents · confidence high

For the requested link fields, the linked names of all rows are collected per target type and read with the user permissions applied. Each value is replaced by the full record when it was returned; unreadable or missing ones keep the name. Other fields are ignored.

**Edge cases**

- A dynamic link field uses its `options` as the target type, although for such fields that names another field.

**Evidence** [data.py L3082–3154](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3082-L3154) `attach_expanded_links`; [client.py L65–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/client.py#L65-L73) `<module>`; [v1.py L106–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/api/v1.py#L106-L111) `<module>`

---

<a id="f-perm-flow-505"></a>

### F-PERM-FLOW-505 · Keeping tree positions on save

`state` · trigger `called-by:NestedSet.on_update, on_trash and ERPNext controllers` · applies to Tree documents · confidence high

The parent field is `parent_` plus the type, and the old parent field `old_parent`, unless the document names others. A document without left and right numbers is inserted; one whose parent changed is moved. The old parent is then stored without touching the modified time, cached documents of the type are cleared and the document reloaded.

**Evidence** [nestedset.py L41–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L41-L65) `update_nsm`

---

<a id="f-perm-flow-506"></a>

### F-PERM-FLOW-506 · Client tree numbers are ignored

`validation` · trigger `called-by:update_nsm` · applies to Tree documents · confidence high

Before positioning, left, right and old parent are reset to the saved values (zero and no old parent for a new document) and written back. Without a previous saved copy, as on deletion, nothing is reset.

**Evidence** [nestedset.py L68–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L68-L77) `restore_nsm_fields`

---

<a id="f-perm-flow-507"></a>

### F-PERM-FLOW-507 · Inserting a node

`calculation` · trigger `called-by:update_nsm` · applies to Tree documents · confidence high

A child is placed just before its parent right number, the parent row being locked and checked against loops. A root goes after the highest right number of the existing roots. All numbers from that position shift by 2, an inconsistency is refused, and the node gets the two free numbers.

**Refused when**

- The tree numbers are inconsistent after shifting.

**Evidence** [nestedset.py L80–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L80-L111) `update_add_node`

---

<a id="f-perm-flow-508"></a>

### F-PERM-FLOW-508 · Moving a subtree

`calculation` · trigger `called-by:update_nsm` · applies to Tree documents · confidence high

The new parent is locked and checked so a node cannot move under its own descendant. The subtree is parked with negated numbers, the gap is closed, room is opened at the end of the new parent (or after the highest number for a new root), and the subtree is restored there with its internal shape.

**Evidence** [nestedset.py L114–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L114-L177) `update_move_node`

---

<a id="f-perm-flow-509"></a>

### F-PERM-FLOW-509 · Rebuilding a tree on request

`permission` · trigger `api:frappe.utils.nestedset.rebuild_tree_for_doctype` · applies to Tree documents · confidence high

Rebuilding the tree of a type from the tree view is allowed only to users with the System Manager role; anyone else is stopped before any renumbering.

**Evidence** [nestedset.py L181–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L181-L184) `rebuild_tree_for_doctype`

---

<a id="f-perm-flow-510"></a>

### F-PERM-FLOW-510 · Renumbering a whole tree

`calculation` · trigger `called-by:rebuild_tree_for_doctype, merge rename and ERPNext setup` · applies to Tree documents · confidence high

Types without left and right fields are refused. Roots (empty or missing parent) are numbered in name order, with automatic commits during large writes; nodes not reachable from a root keep their old numbers.

**Refused when**

- The type does not support tree rebuilding.

**Evidence** [nestedset.py L187–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L187-L214) `rebuild_tree`

---

<a id="f-perm-flow-511"></a>

### F-PERM-FLOW-511 · Numbering one branch

`calculation` · trigger `called-by:rebuild_tree` · applies to Tree documents · confidence high

A node takes the given left number, its children are numbered next in name order, and its right number follows the last child; the modified time is unchanged.

**Evidence** [nestedset.py L217–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L217-L242) `rebuild_node`

---

<a id="f-perm-flow-512"></a>

### F-PERM-FLOW-512 · Loop prevention

`validation` · trigger `called-by:parent validation, insert and move` · applies to Tree documents · confidence high

A document cannot be placed where it already encloses or equals the target position, which would make it its own ancestor.

**Refused when**

- The document would become a descendant of itself.

**Evidence** [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`

---

<a id="f-perm-flow-513"></a>

### F-PERM-FLOW-513 · Removing a whole branch

`state` · trigger `called-by:server code` · applies to Tree documents · confidence high

Delete permission on the type is checked, then the node and all its descendants are deleted directly, without any document hooks. Left and right numbers beyond the removed branch are reduced by its width (right minus left plus 1) to keep the tree compact.

**Edge cases**

- When called with throwing switched off, the permission result is ignored and deletion still happens.

**Evidence** [nestedset.py L251–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L251-L275) `remove_subtree`

---

<a id="f-perm-flow-514"></a>

### F-PERM-FLOW-514 · Parent field from the type definition

`data-model` · trigger `called-by:document construction` · applies to Tree documents · confidence high

A tree document takes its parent field name from the type definition when that sets `nsm_parent_field`.

**Evidence** [nestedset.py L279–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L279-L281) `NestedSet.__setup__`

---

<a id="f-perm-flow-515"></a>

### F-PERM-FLOW-515 · Access to a newly created node

`automation` · trigger `called-by:document insert` · applies to Tree documents · confidence high

Outside import, patch, migration and installation, if the creating user has user permissions on this type, their cached user permissions are cleared so the new node is visible.

**Evidence** [nestedset.py L283–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L283-L294) `NestedSet.after_insert`

---

<a id="f-perm-flow-516"></a>

### F-PERM-FLOW-516 · Tree hooks on save

`automation` · trigger `called-by:document save` · applies to Tree documents · confidence high

Saving validates the parent, then updates tree positions and checks that a leaf has no children.

**Evidence** [nestedset.py L296–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L296-L298) `NestedSet._validate`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`

---

<a id="f-perm-flow-517"></a>

### F-PERM-FLOW-517 · Valid parent node

`validation` · trigger `called-by:document validation` · applies to Tree documents · confidence high

Only when a parent is set and changed, and exists: it must not be the document or a descendant, and where the type has `is_group` the parent must be a group.

**Refused when**

- The parent is not a group node.

**Evidence** [nestedset.py L304–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L304-L323) `NestedSet.validate_nsm_parent`

---

<a id="f-perm-flow-518"></a>

### F-PERM-FLOW-518 · Deleting a tree node

`validation` · trigger `called-by:document delete` · applies to Tree documents · confidence high

A missing parent field name defaults to the type name followed by `_parent`. A root is protected only when the document sets `allow_root_deletion` to false. A node with children cannot be deleted. Otherwise its parent is cleared and positions updated before deletion; a missing record is tolerated only during rollback.

**Refused when**

- A protected root node is being deleted.

**Evidence** [nestedset.py L325–350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L325-L350) `NestedSet.on_trash`

---

<a id="f-perm-flow-519"></a>

### F-PERM-FLOW-519 · Children block deletion

`validation` · trigger `called-by:NestedSet.on_trash` · applies to Tree documents · confidence high

Any record pointing at the node as parent stops its deletion.

**Refused when**

- The node has child nodes.

**Evidence** [nestedset.py L352–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L352-L357) `NestedSet.validate_if_child_exists`

---

<a id="f-perm-flow-520"></a>

### F-PERM-FLOW-520 · Merging tree nodes

`validation` · trigger `called-by:rename with merge` · applies to Tree documents · confidence high

On a merge rename, nothing is checked when the target has no left number. Merging a node into its own descendant is refused, and both nodes must be of the same group or leaf kind.

**Refused when**

- The target lies inside the node being merged.
- A group and a leaf node cannot be merged.

**Evidence** [nestedset.py L359–377](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L359-L377) `NestedSet.before_rename`

---

<a id="f-perm-flow-521"></a>

### F-PERM-FLOW-521 · Tree upkeep after rename

`state` · trigger `called-by:document rename` · applies to Tree documents · confidence high

Children of the renamed node get the new name as old parent; after a merge the whole tree is rebuilt.

**Evidence** [nestedset.py L379–394](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L379-L394) `NestedSet.after_rename`

---

<a id="f-perm-flow-522"></a>

### F-PERM-FLOW-522 · Single root check

`validation` · trigger `called-by:ERPNext item, territory, customer and supplier groups and sales person` · applies to Tree documents · confidence high

A document without parent is refused when the type then has more than one root. It runs only where a controller calls it, as several ERPNext trees do.

**Refused when**

- More than one root node exists.

**Evidence** [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`; [nestedset.py L401–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L401-L402) `NestedSet.get_root_node_count`

---

<a id="f-perm-flow-523"></a>

### F-PERM-FLOW-523 · Leaf nodes may not have children

`validation` · trigger `called-by:NestedSet.on_update and controllers` · applies to Tree documents · confidence high

A document that is not a group is refused when it has children that are not cancelled.

**Refused when**

- A leaf node has children.

**Evidence** [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`

---

<a id="f-perm-flow-524"></a>

### F-PERM-FLOW-524 · Navigating from a tree document

`data-model` · trigger `called-by:tree document users` · applies to Tree documents · confidence high

Ancestors come from the tree numbers; the parent document is loaded when there is a parent name; children are yielded one by one from those the user may list.

**Evidence** [nestedset.py L411–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L411-L412) `NestedSet.get_ancestors`; [nestedset.py L414–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L414-L418) `NestedSet.get_parent`; [nestedset.py L420–424](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L420-L424) `NestedSet.get_children`

---

<a id="f-perm-flow-525"></a>

### F-PERM-FLOW-525 · Finding a root

`calculation` · trigger `called-by:ERPNext defaults and setup` · applies to Tree documents · confidence high

The first record that no other node encloses and whose right number exceeds its left is returned, or nothing.

**Evidence** [nestedset.py L427–438](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L427-L438) `get_root_of`

---

<a id="f-perm-flow-526"></a>

### F-PERM-FLOW-526 · Ancestors and descendants

`calculation` · trigger `called-by:queries over trees` · applies to Tree documents · confidence high

Ancestors are all records enclosing the node, nearest first, without permission filtering. Descendants are those inside it, filtered by permissions unless switched off, and a leaf has none.

**Evidence** [nestedset.py L441–452](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L441-L452) `get_ancestors_of`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

---

<a id="f-perm-flow-527"></a>

### F-PERM-FLOW-527 · Saving a workflow

`automation` · trigger `called-by:workflow save and delete` · applies to Workflow · confidence high

On save the workflow is made the only active one if active and its states are checked; after saving, the state field is created if needed and empty states are filled. Deleting it clears the cache of the target type.

**Evidence** [workflow.py L36–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L36-L38) `Workflow.validate`; [workflow.py L40–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L40-L42) `Workflow.on_update`; [workflow.py L44–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L44-L45) `Workflow.on_trash`

---

<a id="f-perm-flow-528"></a>

### F-PERM-FLOW-528 · Creating the workflow state field

`automation` · trigger `called-by:Workflow.on_update` · applies to Workflow · confidence high

When the target type lacks the state field, a hidden custom Link field to Workflow State is added, editable after submission and not copied, and the user is told.

**Evidence** [workflow.py L47–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L47-L70) `Workflow.create_custom_field_for_workflow_state`

---

<a id="f-perm-flow-529"></a>

### F-PERM-FLOW-529 · Filling initial states

`state` · trigger `called-by:Workflow.on_update` · applies to Workflow · confidence high

For each document status, the first workflow state with that status is written to all existing records of that status that have no state, by direct update without document hooks.

**Evidence** [workflow.py L72–88](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L72-L88) `Workflow.update_default_workflow_status`

---

<a id="f-perm-flow-530"></a>

### F-PERM-FLOW-530 · Consistency of states and transitions

`validation` · trigger `called-by:Workflow.validate` · applies to Workflow · confidence high

A type that is not submittable allows only draft states. Each transition must join listed states; nothing may leave a cancelled state, a submitted state may not return to draft, and a draft may not go straight to cancelled.

**Refused when**

- A transition refers to an unlisted state.
- A non submittable type has a non draft state.
- A transition leaves a cancelled state.
- A transition returns a submitted document to draft.
- A transition cancels a draft.

**Evidence** [workflow.py L90–130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L90-L130) `Workflow.validate_docstatus`; [workflow.py L91–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L91-L96) `Workflow.validate_docstatus.get_state`

---

<a id="f-perm-flow-531"></a>

### F-PERM-FLOW-531 · One active workflow per type

`state` · trigger `called-by:Workflow.validate` · applies to Workflow · confidence high

Saving an active workflow first deactivates every workflow of the same target type.

**Evidence** [workflow.py L132–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L132-L139) `Workflow.set_active`

---

<a id="f-perm-flow-532"></a>

### F-PERM-FLOW-532 · Records left in removed states

`report` · trigger `api:frappe.workflow.doctype.workflow.workflow.get_workflow_state_count` · applies to Workflow · confidence high

For a user who may read the type and write workflows, records whose state is not among the listed ones are counted per state, ignoring empty states. Nothing is returned if the state field is not a column.

**Evidence** [workflow.py L143–155](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L143-L155) `get_workflow_state_count`

---

<a id="f-perm-flow-533"></a>

### F-PERM-FLOW-533 · Available transition tasks

`integration` · trigger `api:frappe.workflow.doctype.workflow.workflow.get_workflow_methods` · applies to Workflow · confidence high

The names registered through the `workflow_methods` hooks plus the built in tasks (Webhook and Server Script) are listed.

**Evidence** [workflow.py L159–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L159-L160) `get_workflow_methods`; [workflow.py L20–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L20-L20) `<module>`

---

<a id="f-perm-flow-534"></a>

### F-PERM-FLOW-534 · Index of workflow actions

`data-model` · trigger `called-by:schema sync` · applies to Workflow Action · confidence high

Actions are indexed by reference name, reference type and status.

**Evidence** [workflow_action.py L52–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L52-L56) `on_doctype_update`

---

<a id="f-perm-flow-535"></a>

### F-PERM-FLOW-535 · Who sees workflow actions

`permission` · trigger `called-by:list queries and permission hooks` · applies to Workflow Action · confidence high

Administrator is unrestricted. Others list only open actions that permit one of their roles, and may access an action when a permitted role is theirs.

**Evidence** [workflow_action.py L59–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L59-L81) `get_permission_query_conditions`; [workflow_action.py L84–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L84-L89) `has_permission`; [hooks.py L156–156](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L156-L156) `<module>`; [hooks.py L186–186](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L186-L186) `<module>`

---

<a id="f-perm-flow-536"></a>

### F-PERM-FLOW-536 · Refreshing workflow actions after document events

`automation` · trigger `called-by:document event hooks` · applies to Workflow, Workflow Action · confidence high

Runs for every type on update, cancel, delete and update after submit, only with an active workflow. Deletion removes the actions. If an open action already exists for the current state nothing happens. Otherwise the previous action is completed, the action notifications cleared and, if transitions are possible, one action opened for their roles.

**Evidence** [workflow_action.py L92–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L92-L113) `process_workflow_actions`; [hooks.py L224–251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L224-L251) `<module>`

---

<a id="f-perm-flow-537"></a>

### F-PERM-FLOW-537 · When approvers are emailed

`automation` · trigger `called-by:document event hooks` · applies to Workflow · confidence high

An email job is queued after commit on the short queue only if the workflow has `send_email_alert` and the current state has `send_email` on.

**Settings**

- Workflow `send_email_alert`; state row `send_email`.

**Evidence** [workflow_action.py L115–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L115-L127) `process_workflow_actions`

---

<a id="f-perm-flow-538"></a>

### F-PERM-FLOW-538 · Opening an action link from email

`permission` · trigger `api:frappe.workflow.doctype.workflow_action.workflow_action.apply_action` · applies to Workflow Action · confidence high

Guests may follow the link; the signature must be valid. If the document is still in the state the link was made for, a confirmation page is shown, with a warning when the document was modified since; otherwise the link is reported expired.

**Evidence** [workflow_action.py L131–154](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L131-L154) `apply_action`

---

<a id="f-perm-flow-539"></a>

### F-PERM-FLOW-539 · Confirming an emailed action

`state` · trigger `api:frappe.workflow.doctype.workflow_action.workflow_action.confirm_action` · applies to Workflow Action · confidence high

With a valid signed link and a logged in user, the transition is applied as the session user, committed and a success page shown. The user carried in the link is not used.

**Evidence** [workflow_action.py L158–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L158-L165) `confirm_action`; [workflow.py L125–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L125-L131) `run_workflow_transition`

---

<a id="f-perm-flow-540"></a>

### F-PERM-FLOW-540 · Result and confirmation pages

`report` · trigger `called-by:apply_action and confirm_action` · applies to Workflow Action · confidence high

Success shows the type, name and new state. The confirmation page shows the action with its link, a PDF link, whether the visitor is a guest and whether the document changed.

**Evidence** [workflow_action.py L168–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L168-L175) `return_success_page`; [workflow_action.py L178–197](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L178-L197) `return_action_confirmation_page`

---

<a id="f-perm-flow-541"></a>

### F-PERM-FLOW-541 · Expired link page

`report` · trigger `called-by:apply_action` · applies to Workflow Action · confidence high

The page names the document, its state and who set it, falling back to the last modifier.

**Evidence** [workflow_action.py L200–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L200-L216) `return_link_expired_page`

---

<a id="f-perm-flow-542"></a>

### F-PERM-FLOW-542 · Who set the current state

`calculation` · trigger `called-by:return_link_expired_page` · applies to Workflow Action · confidence high

Among completed actions of the document in states that have a transition into the current one, the most recently modified gives the completer full name; nothing without a workflow, such states or a completer.

**Evidence** [workflow_action.py L219–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L219-L253) `get_user_who_set_workflow_state`

---

<a id="f-perm-flow-543"></a>

### F-PERM-FLOW-543 · Completing the previous action

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

The user roles that lead into the new state are found; without any nothing is completed. One open action of the document permitted for these roles is picked, first by role name.

**Evidence** [workflow_action.py L256–263](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L256-L263) `update_completed_workflow_actions`; [workflow_action.py L266–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L266-L277) `get_allowed_roles`; [workflow_action.py L280–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L280-L296) `get_workflow_action_by_role`

---

<a id="f-perm-flow-544"></a>

### F-PERM-FLOW-544 · Recording completion

`state` · trigger `called-by:update_completed_workflow_actions` · applies to Workflow Action · confidence high

The action is set to Completed with the user (session user by default), the role used and the time, by direct update; without an action nothing happens.

**Evidence** [workflow_action.py L299–314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L299-L314) `update_completed_workflow_actions_using_role`

---

<a id="f-perm-flow-545"></a>

### F-PERM-FLOW-545 · Transitions that need approval

`calculation` · trigger `called-by:process_workflow_actions` · applies to Workflow · confidence high

Transitions from the current state are kept unless their next state is marked optional or their condition is not met.

**Evidence** [workflow_action.py L317–335](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L317-L335) `get_next_possible_transitions`; [workflow_action.py L544–547](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L544-L547) `get_state_optional_field_value`; [workflow.py L97–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L97-L101) `is_transition_condition_satisfied`

---

<a id="f-perm-flow-546"></a>

### F-PERM-FLOW-546 · Choosing approvers to email

`permission` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

For each transition, enabled users with the role (never Administrator) who have approval access and read permission on the document are taken; the document owner is removed unless the transition asks to email the creator. Each user collects one signed link per transition.

**Edge cases**

- The transitions passed by the only caller do not include the creator email flag, so the owner is always removed.

**Open questions**

- Whether omitting `send_email_to_creator` from the queried fields is intended.

**Evidence** [workflow_action.py L338–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L338-L371) `get_users_next_action_data`; [workflow_action.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L342-L345) `get_users_next_action_data.user_has_permission`; [workflow.py L307–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L307-L308) `has_approval_access`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`; [workflow_action.py L317–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L317-L322) `get_next_possible_transitions`

---

<a id="f-perm-flow-547"></a>

### F-PERM-FLOW-547 · Opening a workflow action

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

With at least one role, a single open action for the document and its current state is inserted ignoring permissions, listing all the roles.

**Evidence** [workflow_action.py L374–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L374-L390) `create_workflow_actions_for_roles`

---

<a id="f-perm-flow-548"></a>

### F-PERM-FLOW-548 · Sending approval emails

`integration` · trigger `called-by:background job after process_workflow_actions` · applies to Workflow Action · confidence high

Each approver gets one email with their actions, repeated action names merged keeping the first. An outgoing email configuration error is logged and stops sending to the remaining users.

**Evidence** [workflow_action.py L393–410](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L393-L410) `send_workflow_action_email`; [workflow_action.py L413–419](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L413-L419) `deduplicate_actions`

---

<a id="f-perm-flow-549"></a>

### F-PERM-FLOW-549 · Signed action links

`integration` · trigger `called-by:approval email and confirmation page` · applies to Workflow Action · confidence high

The link from an email carries type, name, action, current state, user and modification time; the confirmation link carries action, type, name and user. Both are signed.

**Evidence** [workflow_action.py L422–434](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L422-L434) `get_workflow_action_url`; [workflow_action.py L437–449](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L437-L449) `get_confirm_workflow_action_url`

---

<a id="f-perm-flow-550"></a>

### F-PERM-FLOW-550 · Open action already exists

`validation` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

Only an open action for the document and current state counts; completed ones do not stop a new one when the document returns to a state.

**Evidence** [workflow_action.py L452–463](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L452-L463) `is_workflow_action_already_created`

---

<a id="f-perm-flow-551"></a>

### F-PERM-FLOW-551 · Removing actions of a document

`state` · trigger `called-by:process_workflow_actions on deletion` · applies to Workflow Action · confidence high

All actions of the document are deleted when both type and name are given.

**Evidence** [workflow_action.py L466–475](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L466-L475) `clear_workflow_actions`

---

<a id="f-perm-flow-552"></a>

### F-PERM-FLOW-552 · Current state of a document

`calculation` · trigger `called-by:workflow action functions` · applies to Workflow · confidence high

The state is the value of the field configured by the active workflow of the type.

**Evidence** [workflow_action.py L478–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L478-L481) `get_doc_workflow_state`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`; [workflow.py L311–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L311-L312) `get_workflow_state_field`

---

<a id="f-perm-flow-553"></a>

### F-PERM-FLOW-553 · Content of an approval email

`integration` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

Subject and message come from the state email template, else a default naming the document with a link. The document is attached in the default print format and language; lacking print permission it is sent without attachment.

**Evidence** [workflow_action.py L484–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L484-L523) `get_common_email_args`

---

<a id="f-perm-flow-554"></a>

### F-PERM-FLOW-554 · State email template

`integration` · trigger `called-by:get_common_email_args` · applies to Workflow, Email Template · confidence high

The `next_action_email_template` of the current state row, filled with the document data, or nothing when unset.

**Evidence** [workflow_action.py L526–541](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L526-L541) `get_email_template_from_workflow`

---
