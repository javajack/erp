---
title: "F-PERM-FLOW: rules 487 to 577"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-487"></a>

### F-PERM-FLOW-487 · Day bounds for a date-time between filter

`calculation` · trigger `called-by:compare` · applies to all documents · confidence high

A text bound containing a space is read as date and time, other text as a date. A bound that is then a plain date is combined with the clock time supplied by the caller; an existing date and time is kept, and other values stay as they are.

**Evidence** [data.py L2264–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2264-L2277) `convert_type_for_between_filters`

**Tests cited** `TestFilters.test_between_operator`

---

<a id="f-perm-flow-488"></a>

### F-PERM-FLOW-488 · Matching a document against filters

`validation` · trigger `called-by:document naming rules, automation conditions and scheduler, flow tools, recorder, server scripts` · applies to all documents · confidence high

The filters are normalised for the type of the document and tested one by one against the document field of the same name; the first failure ends the check with no match. A tree operator (ancestors or descendants of, their negations, or descendants inclusive) is first replaced by the related record names of the link target (or of the type itself) and becomes in or not in.

**Edge cases**

- No filters at all match.
- Child table fields are read from the top document itself.

**Evidence** [data.py L2312–2329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2312-L2329) `evaluate_filters`; [query.py L2321–2350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2321-L2350) `get_nested_set_hierarchy_result`

**Tests cited** `TestFilters.test_lt_gt`, `TestNestedSet.test_evaluate_desc_filters`

---

<a id="f-perm-flow-489"></a>

### F-PERM-FLOW-489 · Casting and operators of an in-memory comparison

`calculation` · trigger `called-by:filter evaluation, document condition and child matching code, audit trail and background job listing` · applies to all documents · confidence high

When a field type is given, `is` and `Timespan` leave both sides unchanged; `in` and `not in` cast only the left value, when present; between casts the left value when present and both bounds (date-only date-time bounds become the start and the last microsecond of the day); every other operator casts both sides. Supported operators are starts-with (`^`, treating a missing left value as empty), `in`, `not in`, the comparisons =, !=, &gt;, &lt;, &gt;= and &lt;=, the `None` and `not None` tests, `like`, `not like`, `is`, `Timespan` and `between`, which is also accepted capitalised as `Between`. Any other operator gives false.

**Edge cases**

- Operator names are case sensitive: lowercase timespan, previous and next, which filter parsing accepts, are not supported; with a field type the right side is cast first, which can raise for a date field, and otherwise the result is false.
- Starts-with treats a missing left value as empty text.
- Ordering a missing value against a number or date without a field type fails.

**Evidence** [data.py L2332–2378](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2332-L2378) `compare`; [data.py L2288–2309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2288-L2309) `<module>`

**Tests cited** `TestFilters.test_time_comparison`, `TestFilters.test_between_operator`

---

<a id="f-perm-flow-490"></a>

### F-PERM-FLOW-490 · Reading one filter

`validation` · trigger `called-by:list query building (db_query) and in-memory filter evaluation` · applies to all documents · confidence high

The filter is normalised to type, field, operator and value, and the field name is sanitised. The operator, compared without case, must be a comparison, like, in, is, between, timespan, previous, next or tree operator, or one named by the extra filter configuration passed in. For a field that is not a standard field and not on the type, the first child table that has it becomes the filter type. The field type is then looked up and stays empty when the field is not found, when no type is given, or when the field is a standard one and the type does not exist. For a field that is not a standard field on a type that does not exist, the earlier metadata load is unguarded and raises a missing-record error.

**Steps**

1. Normalise the input, taking the first filter of a collection.
2. Sanitise the field name.
3. Check the operator.
4. Resolve a child table field.
5. Look up the field type.

**Refused when**

- Refused when the operator is not in the allowed set, listing the allowed ones.
- A missing-record error is raised when the field is not a standard field and the filter type does not exist.

**Edge cases**

- A text value for in or not in is read as a JSON list, else split at commas.
- The operator keeps the letter case it was given in.

**Evidence** [data.py L2381–2450](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2381-L2450) `get_filter`; [filter.py L113–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/filter.py#L113-L124) `FilterTuple.__new__`

---

<a id="f-perm-flow-491"></a>

### F-PERM-FLOW-491 · Filter shapes

`data-model` · trigger `called-by:data export, desk search, knowledge ingestion, background job listing and server scripts` · applies to all documents · confidence high

A key and value become a row of type, key, operator and value, where a list or tuple supplies operator and value and a plain value means equals. A list of such rows becomes a map from field to the pair of operator and value, a later row for the same field replacing the earlier one.

**Evidence** [data.py L2453–2458](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2453-L2458) `make_filter_tuple`; [data.py L2461–2469](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2461-L2469) `make_filter_dict`

---

<a id="f-perm-flow-492"></a>

### F-PERM-FLOW-492 · Sanitising a column name

`validation` · trigger `called-by:get_filter and server scripts` · applies to all documents · confidence high

Comments are stripped and keywords lowercased, and on MariaDB hash comments are removed too. A name containing a comma, quote, parenthesis, semicolon, backtick or line break is refused, except that a name mentioning `ifnull` is refused only when it also contains one of the words select, create, insert, delete, drop, update, case, and, or. Results are cached by name and database type.

**Refused when**

- Refused as an invalid field name when the disallowed characters or words are present.

**Porting notes**

- This is a text blacklist, not a parser; a port should use an allowlist of column names.

**Evidence** [data.py L2472–2473](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2472-L2473) `sanitize_column`; [data.py L2477–2521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2477-L2521) `_sanitize_column`; [data.py L2499–2500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2499-L2500) `_sanitize_column._raise_exception`; [data.py L85–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L85-L85) `<module>`

---

<a id="f-perm-flow-493"></a>

### F-PERM-FLOW-493 · Making relative links absolute

`report` · trigger `called-by:e-mail body, print and PDF generation, server scripts` · applies to all documents · confidence high

The site address without a trailing slash is put in front of every `href` and `src` value that does not start with http and of every relative style `url` value, adding a leading slash when missing. Values starting with mailto, data: or tel: are not expanded. A style `url` match written with parentheses also gets an important flag appended for print.

**Edge cases**

- A protocol-relative address or a page anchor is also prefixed with the site address.

**Evidence** [data.py L2524–2530](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2524-L2530) `scrub_urls`; [data.py L2533–2560](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2533-L2560) `expand_relative_urls`; [data.py L2544–2556](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2544-L2556) `expand_relative_urls._expand_relative_urls`; [data.py L77–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L77-L82) `<module>`

**Tests cited** `TestDataManipulation.test_scrub_urls`

---

<a id="f-perm-flow-494"></a>

### F-PERM-FLOW-494 · Encoding addresses in markup

`report` · trigger `called-by:portal and web page code, erpnext and server scripts` · applies to all documents · confidence high

An address is percent encoded, leaving the characters ~@#$&amp;()*!+=:;,.?/' unencoded. The markup variant encodes only `href` and `src` values that start with http.

**Edge cases**

- An already encoded address is encoded a second time, because the percent sign is not kept.

**Evidence** [data.py L2563–2568](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2563-L2568) `quoted`; [data.py L2571–2577](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2571-L2577) `quote_urls`; [data.py L2572–2575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2572-L2575) `quote_urls._quote_url`; [data.py L74–76](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L74-L76) `<module>`

---

<a id="f-perm-flow-495"></a>

### F-PERM-FLOW-495 · Order-preserving uniqueness and trimming

`calculation` · trigger `called-by:tags, notifications, search, e-mail and file code` · applies to all documents · confidence high

Duplicates are removed from a sequence, keeping the first occurrence of each value. Trimming treats a missing value as empty text, removes zero-width no-break and zero-width space characters anywhere, then strips the given characters (whitespace when none are given) from both ends.

**Evidence** [data.py L2580–2586](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2580-L2586) `unique`; [data.py L2589–2595](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2589-L2595) `strip`

---

<a id="f-perm-flow-496"></a>

### F-PERM-FLOW-496 · Text between two markers

`calculation` · trigger `called-by:e-mail receiving and queue code, erpnext` · applies to all documents · confidence high

Empty input gives empty text. The two markers are used as regular expression patterns and the longest stretch between them on one line is returned; when there is no match the whole input is returned.

**Evidence** [data.py L2598–2604](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2598-L2604) `get_string_between`

---

<a id="f-perm-flow-497"></a>

### F-PERM-FLOW-497 · Markdown conversion

`report` · trigger `called-by:print view, e-mail receiving and body, formatters, web pages, help articles and server scripts` · applies to all documents · confidence high

HTML is turned into markdown text, a missing input counting as empty. Markdown is turned into HTML with fenced code blocks, tables, heading ids, a contents list, code highlighting classes and fixed classes for tables and images; a markdown error gives nothing.

**Open questions**

- The exception class caught by the HTML to markdown helper is not known to exist on the current parser.

**Evidence** [data.py L2607–2616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2607-L2616) `to_markdown`; [data.py L2619–2636](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2619-L2636) `md_to_html`; [data.py L2639–2641](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2639-L2641) `markdown`

---

<a id="f-perm-flow-498"></a>

### F-PERM-FLOW-498 · Subset test

`calculation` · trigger `called-by:server scripts` · applies to all documents · confidence high

The answer is true when the number of distinct values common to both lists equals the length of the first list.

**Edge cases**

- Duplicates in the first list make the answer false.

**Evidence** [data.py L2644–2646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2644-L2646) `is_subset`

---

<a id="f-perm-flow-499"></a>

### F-PERM-FLOW-499 · Random and content hashes

`calculation` · trigger `called-by:naming, authentication, sessions, invitations and code across applications` · applies to all documents · confidence high

A random hash is produced by the framework generator with whatever arguments are passed. A SHA-256 hash of text (encoded first) or bytes is its hexadecimal digest. A value looks like such a digest when it is 64 characters long and every character is hexadecimal in either case.

**Evidence** [data.py L2649–2654](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2649-L2654) `generate_hash`; [data.py L2657–2661](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2657-L2661) `sha256_hash`; [data.py L2664–2666](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2664-L2666) `is_sha256_hash`

---

<a id="f-perm-flow-500"></a>

### F-PERM-FLOW-500 · Subset of a mapping

`data-model` · trigger `called-by:web form code` · applies to all documents · confidence high

A new mapping keeps the entries of the source whose key is in the given list; listed keys that the source lacks are not added.

**Evidence** [data.py L2669–2675](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2669-L2675) `dict_with_keys`

---

<a id="f-perm-flow-501"></a>

### F-PERM-FLOW-501 · Guessing a date format

`defaulting` · trigger `called-by:data import and erpnext bank statement and date handling` · applies to all documents · confidence high

The trimmed text is tried as a date against a fixed list of formats, then as a time, and then, if it contains a space, as a date and a time split at the first space, where both parts must be recognised. The first format that parses wins, so where day and month are ambiguous the day-first form is tried before the month-first form. Nothing is returned when no form fits.

**Edge cases**

- The guess is per value; a column of mixed day and month orders is resolved by the caller.

**Evidence** [data.py L2678–2761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2678-L2761) `guess_date_format`; [data.py L2718–2726](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2718-L2726) `guess_date_format._get_date_format`; [data.py L2728–2736](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2728-L2736) `guess_date_format._get_time_format`

---

<a id="f-perm-flow-502"></a>

### F-PERM-FLOW-502 · Valid JSON text

`validation` · trigger `no caller found in the searched sources` · applies to all documents · confidence high

A value that the JSON parser rejects raises a validation error without any message.

**Refused when**

- Refused when the value is not valid JSON or is not of a readable type.

**Evidence** [data.py L2764–2768](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2764-L2768) `validate_json_string`

---

<a id="f-perm-flow-503"></a>

### F-PERM-FLOW-503 · Reading and writing JSON

`data-model` · trigger `called-by:request and settings handling across the framework and applications` · applies to all documents · confidence high

Parsing reads text as JSON and leaves other values as they are; a resulting object becomes an attribute dictionary. Writing always adds the framework default options (dates are passed to the fallback converter and non-text keys are allowed) to any given options, returns text unless bytes are asked, and uses the standard library encoder when the fast encoder raises an encoding error.

**Edge cases**

- Invalid JSON text raises the parser error to the caller.

**Evidence** [data.py L2771–2779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2771-L2779) `parse_json`; [data.py L2782–2798](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2782-L2798) `orjson_dumps`; [data.py L94–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L94-L94) `<module>`

---

<a id="f-perm-flow-504"></a>

### F-PERM-FLOW-504 · Avatar information of a user

`data-model` · trigger `called-by:avatar template and server scripts` · applies to User · confidence high

The result holds the e-mail, image and full name from the cached user record. For a user that does not exist, the identifier is used as both e-mail and name with an empty image, and the not-found message is cleared.

**Evidence** [data.py L2807–2822](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2807-L2822) `get_user_info_for_avatar`

---

<a id="f-perm-flow-505"></a>

### F-PERM-FLOW-505 · Python code fields

`validation` · trigger `called-by:document validation of code fields whose language option is Python or PythonExpression` · applies to all documents · confidence medium

Empty code passes. Otherwise it is compiled, as a single expression or as a script, without being run. A syntax error refuses the save, naming the field, the line and a marker under the column. Any other compile problem only shows a warning.

**Refused when**

- Refused with a syntax error message when the code does not compile.

**Edge cases**

- The warning branch fails itself when the field has no label.

**Porting notes**

- The compiler used is the interactive one, which by its library behaviour can accept incomplete input without error.

**Evidence** [data.py L2825–2853](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2825-L2853) `validate_python_code`; [document.py L3397–3406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3397-L3406) `Document._validate_code_fields`

**Tests cited** `TestPythonExpressions.test_validation_for_bad_python_expression`

---

<a id="f-perm-flow-506"></a>

### F-PERM-FLOW-506 · Rich text result

`data-model` · trigger `called-by:markdown conversion` · applies to all documents · confidence high

The converted text carries the contents list and the metadata of the converter result.

**Evidence** [data.py L2857–2859](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2857-L2859) `UnicodeWithAttrs.__init__`

---

<a id="f-perm-flow-507"></a>

### F-PERM-FLOW-507 · Duration as hours, minutes and seconds

`report` · trigger `called-by:value formatters, JSON responses, query terms and the SQLite layer` · applies to all documents · confidence high

A duration is taken in total seconds and any other value is read as a whole number of seconds (0 when unreadable). It is written as hours (not capped at a day), two-digit minutes and two-digit seconds; a fraction of a second is kept to 6 decimals.

**Edge cases**

- A clock-style text such as hours and minutes is not parsed and reads as 0.
- Negative durations give a negative hour with non-negative minutes and seconds.

**Evidence** [data.py L2862–2879](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2862-L2879) `format_timedelta`

**Tests cited** `TestTimeDeltaUtils.test_format_timedelta`

---

<a id="f-perm-flow-508"></a>

### F-PERM-FLOW-508 · Parsing duration text

`calculation` · trigger `called-by:get_timedelta and get_time` · applies to all documents · confidence high

Text mentioning a day is matched as a day count (possibly negative), hours, minutes and seconds; other text as hours, minutes and seconds. The match is anchored at the start of the text only, and text matching neither is not handled and fails.

**Evidence** [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`; [data.py L70–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L70-L73) `<module>`

**Tests cited** `TestTimeDeltaUtils.test_parse_timedelta`

---

<a id="f-perm-flow-509"></a>

### F-PERM-FLOW-509 · Background job name

`naming` · trigger `called-by:background job listing and e-mail queue` · applies to all documents · confidence high

The name is the key, followed by an underscore and the type and by an underscore and the document name when each is given.

**Evidence** [data.py L2892–2898](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2892-L2898) `get_job_name`

---

<a id="f-perm-flow-510"></a>

### F-PERM-FLOW-510 · Invisible tracking pixel

`integration` · trigger `called-by:e-mail read tracking` · applies to all documents · confidence high

The result is a binary response named `imaginary_pixel.png` holding a PNG image of one pixel.

**Evidence** [data.py L2901–2911](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2901-L2911) `get_imaginary_pixel_response`

---

<a id="f-perm-flow-511"></a>

### F-PERM-FLOW-511 · Is a link on this site

`validation` · trigger `called-by:web page view tracking` · applies to all documents · confidence high

An empty link is not a site link. A link starting with a slash is one. Any other link counts when its host and port equal those of the site address.

**Edge cases**

- A link starting with two slashes names another host but is accepted by the slash test.

**Evidence** [data.py L2914–2919](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2914-L2919) `is_site_link`

---

<a id="f-perm-flow-512"></a>

### F-PERM-FLOW-512 · Bold markup and tolerant text conversion

`data-model` · trigger `called-by:messages and file, e-mail, settings and API code` · applies to all documents · confidence high

Bold wraps a value in strong tags. Encoding returns the input unchanged when it cannot be encoded. Decoding returns the input unchanged when it fails, and for an unknown encoding first retries with a mapped encoding, utf-8 by default. Conversion to text returns text as is, a missing value as empty text, decodes bytes and converts anything else.

**Evidence** [data.py L2922–2924](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2922-L2924) `bold`; [data.py L2927–2932](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2927-L2932) `safe_encode`; [data.py L2935–2953](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2935-L2953) `safe_decode`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

---

<a id="f-perm-flow-513"></a>

### F-PERM-FLOW-513 · Fake test data

`data-model` · trigger `no caller found in the searched sources` · applies to all documents · confidence high

The named generator of the fake data library (locale en by default) is called the requested number of times, once by default; a single result is returned on its own, otherwise the list.

**Refused when**

- Refused when the generator name is not known.

**Evidence** [data.py L2968–2982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2968-L2982) `mock`; [__init__.py L1173–1177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L1173-L1177) `squashify`

---

<a id="f-perm-flow-514"></a>

### F-PERM-FLOW-514 · Nested default maps and memory use

`data-model` · trigger `called-by:database caches (nested maps); memory helper used only by tests` · applies to all documents · confidence high

One helper creates a map whose missing keys create further such maps. Another returns the resident memory of the process in whole mebibytes.

**Evidence** [data.py L2986–2987](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2986-L2987) `recursive_defaultdict`; [data.py L2991–2995](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2991-L2995) `_get_rss_memory_usage`

---

<a id="f-perm-flow-515"></a>

### F-PERM-FLOW-515 · Adding campaign tracking to a link

`integration` · trigger `called-by:server scripts` · applies to all documents · confidence medium

A mail link is returned unchanged. Source, medium and campaign are each replaced by the slug of the UTM record of that name when it has one, and the three looked-up values are cached and shared. `utm_source` is always set; `utm_medium`, `utm_campaign` and `utm_content` only when a value exists. These override parameters of the same name already in the link, and the query is re-encoded.

**Edge cases**

- Re-encoding drops existing parameters without a value and keeps only the last of repeated parameters.

**Evidence** [data.py L2998–3035](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2998-L3035) `add_trackers_to_url`; [data.py L3005–3009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3005-L3009) `add_trackers_to_url.get_utm_values`

**Tests cited** `TestURLTrackers.test_add_trackers_to_url`

---

<a id="f-perm-flow-516"></a>

### F-PERM-FLOW-516 · Reading campaign tracking from a link

`integration` · trigger `called-by:server scripts` · applies to all documents · confidence high

The query parameters of the link are read and mapped to tracker records, creating missing records only when asked (not by default).

**Evidence** [data.py L3038–3043](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3038-L3043) `parse_and_map_trackers_from_url`

**Tests cited** `TestURLTrackers.test_parse_and_map_trackers_from_url`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-517"></a>

### F-PERM-FLOW-517 · Mapping tracker values to UTM records

`integration` · trigger `called-by:parse_and_map_trackers_from_url and server scripts` · applies to UTM Source, UTM Medium, UTM Campaign · confidence high

For source, medium and campaign the `utm_` parameter is taken, or the short name when that parameter is absent. The value becomes the name of the UTM record whose slug matches, else stays as given. When creation is asked, the value found no record by slug and no record has that name, a record of that name is saved ignoring permissions with an autogenerated description. Content is passed through unchanged, and absent or empty values are left out of the result.

**Conditions**

- Records are created only when the caller asks.

**Evidence** [data.py L3046–3079](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3046-L3079) `map_trackers`

---

<a id="f-perm-flow-518"></a>

### F-PERM-FLOW-518 · Expanding linked records in results

`data-model` · trigger `called-by:list reads with an expand argument (client get_list) and table rows in the REST document API` · applies to all documents · confidence high

Only requested fields that are link or dynamic link fields of the type are handled. The non-empty linked values of all rows are collected per target type and read in one query per type with the permissions of the user applied, all fields. Each value is then replaced by the full record when it was returned; records the user may not see and missing ones keep the plain name.

**Refused when**

- The read of a target type is refused with a permission error when the user may not read or select that type at all.

**Edge cases**

- No requested fields means nothing is changed.
- A dynamic link field uses its `options` as the target type, although for such fields it names another field.
- On a list read, fields not among the selected fields are not expanded unless all fields were selected.

**Evidence** [data.py L3082–3154](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L3082-L3154) `attach_expanded_links`; [client.py L70–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/client.py#L70-L73) `get_list`; [db_query.py L637–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L637-L646) `DatabaseQuery._set_permission_map`

---

<a id="f-perm-flow-519"></a>

### F-PERM-FLOW-519 · Keeping tree positions on save

`automation` · trigger `called-by:NestedSet.on_update and on_trash, erpnext tree controllers` · applies to tree document types · confidence high

The parent field is `parent_` plus the scrubbed type name and the previous-parent field is `old_parent`, unless the document names others. Client tree values are first replaced by the saved ones. A document with neither left nor right number is inserted into the tree; otherwise it is moved when its parent differs from the previous one. The previous parent is then set to the current one without touching the modified time, the cached documents of the type are cleared and the document is reloaded.

**Evidence** [nestedset.py L41–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L41-L65) `update_nsm`

---

<a id="f-perm-flow-520"></a>

### F-PERM-FLOW-520 · Tree numbers sent by the client are ignored

`validation` · trigger `called-by:update_nsm` · applies to tree document types · confidence high

Before positioning, the left and right numbers and the previous parent are replaced by the saved values, with zero numbers and no previous parent for a document being inserted, and the numbers are written back to the database. When there is no earlier saved copy outside an insert, as on deletion, nothing is replaced.

**Evidence** [nestedset.py L68–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L68-L77) `restore_nsm_fields`

**Tests cited** `TestNestedSet.test_save_ignores_client_tree_fields`, `TestNestedSet.test_insert_ignores_client_tree_fields`

---

<a id="f-perm-flow-521"></a>

### F-PERM-FLOW-521 · Inserting a node

`calculation` · trigger `called-by:update_nsm` · applies to tree document types · confidence high

A child goes just before the right number of its parent, whose row is locked and checked against loops. A root goes after the highest right number among existing roots, starting at 1. Every left and right number at or after that position is raised by 2, and the node takes that position and the next number.

**Steps**

1. Find the insert position.
2. Shift numbers at or after it by 2.
3. Check that the two numbers are free.
4. Write them to the node.

**Refused when**

- Refused with a tree error when the two numbers are not free after shifting.

**Porting notes**

- Only the parent row is locked; concurrent inserts rewrite numbers across the whole table.

**Formula**

left = position; right = position + 1

**Evidence** [nestedset.py L80–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L80-L111) `update_add_node`

**Tests cited** `TestNestedSet.test_basic_tree`

---

<a id="f-perm-flow-522"></a>

### F-PERM-FLOW-522 · Moving a subtree

`calculation` · trigger `called-by:update_nsm` · applies to tree document types · confidence high

With a new parent, its row is locked and the move is refused if it lies inside the node. The subtree is set aside by negating its numbers, and the gap of width right minus left plus 1 is closed. With a new parent, room of that width is opened at the end of that parent, widening its ancestors and shifting later nodes; without one, the position is just after the highest right number. The subtree is then restored there with its internal shape.

**Edge cases**

- A moved subtree always becomes the last child of its new parent.

**Formula**

width = right - left + 1

**Evidence** [nestedset.py L114–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L114-L177) `update_move_node`

**Tests cited** `TestNestedSet.test_move_group_into_another`, `TestNestedSet.test_recursion`

---

<a id="f-perm-flow-523"></a>

### F-PERM-FLOW-523 · Rebuilding a tree on request

`permission` · trigger `api:frappe.utils.nestedset.rebuild_tree_for_doctype (tree view action)` · applies to tree document types · confidence high

Only a user with the role System Manager may rebuild the tree of a type on request; anyone else is stopped before any renumbering.

**Refused when**

- Refused for users without the System Manager role.

**Evidence** [nestedset.py L180–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L180-L184) `rebuild_tree_for_doctype`

---

<a id="f-perm-flow-524"></a>

### F-PERM-FLOW-524 · Renumbering a whole tree

`calculation` · trigger `called-by:rebuild_tree_for_doctype, merge rename of a tree node and erpnext code` · applies to tree document types · confidence high

A type without both left and right fields is refused. The parent field is the one the type names, else `parent_` plus the type name. Records with an empty or missing parent are taken as roots in ascending name order and numbered one after another starting at 1, with automatic commits during large writes switched on for the run.

**Refused when**

- Refused when the type does not support tree rebuilding.

**Edge cases**

- Nodes not reachable from a root keep their old numbers.
- Sibling order becomes name order.

**Porting notes**

- A rebuild may be committed partially if it fails midway.

**Evidence** [nestedset.py L187–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L187-L214) `rebuild_tree`

**Tests cited** `TestNestedSet.test_rebuild_tree`

---

<a id="f-perm-flow-525"></a>

### F-PERM-FLOW-525 · Numbering one branch

`calculation` · trigger `called-by:rebuild_tree` · applies to tree document types · confidence high

A node takes the given left number, its children are numbered next in ascending name order, and its right number is the first free number after the last child. Both are written without changing the modified time, and the next free number is returned.

**Porting notes**

- One query and one update per node, recursively.

**Evidence** [nestedset.py L217–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L217-L242) `rebuild_node`

---

<a id="f-perm-flow-526"></a>

### F-PERM-FLOW-526 · Loop prevention

`validation` · trigger `called-by:parent validation, node insert and node move` · applies to tree document types · confidence high

The records that enclose or equal the target numbers are listed; if the document itself is among them it cannot be placed there.

**Refused when**

- Refused when the document would become its own descendant.

**Evidence** [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`

**Tests cited** `TestNestedSet.test_recursion`

---

<a id="f-perm-flow-527"></a>

### F-PERM-FLOW-527 · Removing a whole branch

`automation` · trigger `no caller found in the searched sources besides tests` · applies to tree document types · confidence high

Delete permission on the type is checked, then the node and every node within its numbers are deleted directly from the table without any document hooks. All left and right numbers greater than the right number of the removed node are reduced by the branch width, and cached documents of the type are cleared.

**Refused when**

- Refused when the user lacks delete permission on the type and throwing is on (the default).

**Edge cases**

- With throwing switched off the permission answer is ignored and the deletion still happens.
- Links to the deleted records are not checked.

**Formula**

width = right - left + 1

**Evidence** [nestedset.py L251–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L251-L275) `remove_subtree`

**Tests cited** `TestNestedSet.test_remove_subtree`

---

<a id="f-perm-flow-528"></a>

### F-PERM-FLOW-528 · Parent field from the type definition

`defaulting` · trigger `called-by:construction of a tree document` · applies to tree document types · confidence high

A tree document takes its parent field name from `nsm_parent_field` of the type definition when that is set.

**Evidence** [nestedset.py L279–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L279-L281) `NestedSet.__setup__`

---

<a id="f-perm-flow-529"></a>

### F-PERM-FLOW-529 · Access to a newly created node

`permission` · trigger `after_insert of a tree document` · applies to tree document types · confidence high

Outside import, patch, migration and installation, when the creating session user has any user permission on this type, the cached user permissions of that user are cleared so that descendants granted through an ancestor include the new node.

**Edge cases**

- Cached permissions of other users are not cleared here.

**Evidence** [nestedset.py L283–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L283-L294) `NestedSet.after_insert`

---

<a id="f-perm-flow-530"></a>

### F-PERM-FLOW-530 · Tree hooks on save

`automation` · trigger `validation and on_update of a tree document` · applies to tree document types · confidence high

During validation, after the standard checks, the parent is validated. On update the tree numbers are updated and then the rule that a leaf may have no children is applied.

**Edge cases**

- A subclass that overrides on_update without calling this one does not keep the tree numbers.

**Evidence** [nestedset.py L296–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L296-L298) `NestedSet._validate`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`

---

<a id="f-perm-flow-531"></a>

### F-PERM-FLOW-531 · Valid parent node

`validation` · trigger `validation of a tree document` · applies to tree document types · confidence high

The check runs only when a parent is set, it has changed and the parent record exists. The parent must not be the document or one of its descendants, and when the type has an `is_group` field the parent must be a group.

**Refused when**

- Refused when the parent is not a group node.

**Evidence** [nestedset.py L304–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L304-L323) `NestedSet.validate_nsm_parent`

**Tests cited** `TestNestedSet.test_insert_under_leaf`, `TestNestedSet.test_move_under_leaf`, `TestNestedSet.test_save_existing_node_under_leaf`

---

<a id="f-perm-flow-532"></a>

### F-PERM-FLOW-532 · Deleting a tree node

`state` · trigger `on_trash of a tree document` · applies to tree document types · confidence medium

When the document names no parent field, the scrubbed type name followed by `_parent` is assumed (unlike the `parent_` prefix used elsewhere). A node without a parent is protected only when the document attribute `allow_root_deletion` is false; the attribute defaults to true and the argument of the same name is not used. A node with children cannot be deleted. Otherwise its parent is cleared and the tree updated, which moves a former child to a new root position at the end before the record is deleted. A missing record is tolerated only during a rollback.

**Refused when**

- Refused when a root is deleted and the document disallows it.
- A missing-record error from the tree update is passed on unless a rollback is in progress.

**Edge cases**

- Deleting a node that was already a root does not renumber the other nodes, leaving a gap.

**Evidence** [nestedset.py L325–350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L325-L350) `NestedSet.on_trash`

**Tests cited** `TestNestedSet.test_delete_leaf`, `TestNestedSet.test_root_deletion`

---

<a id="f-perm-flow-533"></a>

### F-PERM-FLOW-533 · Children block deletion

`validation` · trigger `called-by:NestedSet.on_trash` · applies to tree document types · confidence high

Records of the type whose parent field names the node are counted; if there is any, the node cannot be deleted.

**Refused when**

- Refused when the node has child nodes.

**Evidence** [nestedset.py L352–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L352-L357) `NestedSet.validate_if_child_exists`

**Tests cited** `TestNestedSet.test_delete_group`

---

<a id="f-perm-flow-534"></a>

### F-PERM-FLOW-534 · Merging tree nodes

`validation` · trigger `before_rename with merge` · applies to tree document types · confidence high

Only a merge is checked. When the target has no left number (it does not exist), nothing is checked here. A target lying strictly inside the node being merged is refused. When the document has the group field (`is_group` by default), the node and the target must both be groups or both be leaves.

**Refused when**

- Refused when the target is a descendant of the node.
- Refused when one of the two is a group and the other a leaf.

**Evidence** [nestedset.py L359–377](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L359-L377) `NestedSet.before_rename`

**Tests cited** `TestNestedSet.test_merge_into_descendant`, `TestNestedSet.test_merge_leaf_into_group`, `TestNestedSet.test_merge_group_into_leaf`

---

<a id="f-perm-flow-535"></a>

### F-PERM-FLOW-535 · Tree upkeep after rename

`automation` · trigger `after_rename of a tree document` · applies to tree document types · confidence high

Every record whose parent is the new name gets the new name as previous parent (`old_parent`) without touching the modified time. The parent field is the one the document names, else `parent_` plus the type name with spaces as underscores in lower case. After a merge the whole tree is renumbered.

**Edge cases**

- The previous-parent field name is fixed here even if the document names another.

**Evidence** [nestedset.py L379–394](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L379-L394) `NestedSet.after_rename`

**Tests cited** `TestNestedSet.test_merge_groups`, `TestNestedSet.test_merge_leaves`

---

<a id="f-perm-flow-536"></a>

### F-PERM-FLOW-536 · Single root check

`validation` · trigger `called-by:erpnext Sales Person, Territory, Supplier Group and other tree controllers that call it` · applies to tree document types · confidence high

For a document without a parent, records with an empty parent field are counted; more than one is refused. The check runs only where a controller calls it.

**Refused when**

- Refused when more than one root node exists.

**Edge cases**

- Records whose parent is missing rather than empty text may not be counted, depending on the database filter layer.

**Evidence** [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`; [nestedset.py L401–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L401-L402) `NestedSet.get_root_node_count`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-537"></a>

### F-PERM-FLOW-537 · A node that is not a group may not have children

`validation` · trigger `on_update` · applies to Tree documents · confidence high

After a tree document is saved and the tree has been renumbered, the save is refused when the document has a group flag (`is_group` by default), that flag is empty or zero, and at least one record of the same type names it as parent and is not cancelled (`docstatus` other than 2).

**Conditions**

- The document has the attribute named by `group_identifier`; a type without it is never checked.
- The group flag is false.

**Steps**

1. Renumber the tree (`update_nsm`).
2. Call `validate_ledger`.

**Refused when**

- A document that is not a group still has children that are not cancelled; the user is told that the named record cannot be a leaf node because it has children.

**Edge cases**

- Children in draft or submitted status block the change; cancelled children do not.

**Porting notes**

- The child lookup uses `get_all`, so user permissions do not hide children. The refusal comes after the renumbering and relies on the transaction rolling it back.

**Evidence** [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`

---

<a id="f-perm-flow-538"></a>

### F-PERM-FLOW-538 · Parent, children and ancestors of a tree document

`data-model` · trigger `called-by:controllers of tree documents` · applies to Tree documents · confidence high

A tree document can return the names of its ancestors (through `get_ancestors_of`), its parent document and its child documents. The parent is loaded only when the parent field (`nsm_parent_field`) holds a name; otherwise nothing is returned. The children are the records whose parent field equals this document name and that the current user is allowed to list; they are loaded and handed out one at a time.

**Edge cases**

- A root node has no parent and the parent lookup returns nothing.
- Children that the user may not list are silently left out of `get_children`, while the ancestor lookup is not permission filtered (rule [F-PERM-FLOW-540](/kb/rules/f-perm-flow-5/#f-perm-flow-540)).

**Porting notes**

- The children query sets no page limit and no explicit order, so the default ordering of the document type applies.

**Evidence** [nestedset.py L411–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L411-L412) `NestedSet.get_ancestors`; [nestedset.py L414–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L414-L418) `NestedSet.get_parent`; [nestedset.py L420–424](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L420-L424) `NestedSet.get_children`

---

<a id="f-perm-flow-539"></a>

### F-PERM-FLOW-539 · Finding the root of a tree

`calculation` · trigger `called-by:get_root_of callers (ERPNext setup, defaults and forms; India Compliance test setup)` · applies to Tree documents · confidence high

The root of a tree type is found from the tree numbers: a record qualifies when no record has a smaller `lft` together with a larger `rgt`, and its own `rgt` is greater than its `lft`. The name of the first qualifying record is returned; when none qualifies, nothing is returned.

**Edge cases**

- When the tree has several roots, the query has no ordering, so which root is returned is not defined.
- Records whose tree numbers are not filled in (`rgt` not greater than `lft`) are never returned.

**Porting notes**

- The query is built directly and applies no user permissions.

**Evidence** [nestedset.py L427–438](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L427-L438) `get_root_of`

---

<a id="f-perm-flow-540"></a>

### F-PERM-FLOW-540 · Ancestors of a tree node

`calculation` · trigger `called-by:NestedSet.get_ancestors, permission checks on a parent node, ERPNext and HRMS business logic` · applies to Tree documents · confidence high

The ancestors of a node are all records whose `lft` is smaller than the node `lft` and whose `rgt` is larger than the node `rgt`. Only names are returned, ordered by `lft` descending by default, so the nearest parent comes first and the root last; a caller may pass another order and a maximum count. No user permissions are applied.

**Edge cases**

- The node itself is not included.
- A permission check on a parent value walks the parent itself followed by these ancestors.
- The code unpacks `lft` and `rgt` of the named record directly, so a name that does not exist raises a runtime error instead of returning an empty list.

**Formula**

ancestors(n) = &#123; a : a.lft &lt; n.lft and a.rgt &gt; n.rgt &#125;

**Evidence** [nestedset.py L441–452](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L441-L452) `get_ancestors_of`; [permissions.py L973–978](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L973-L978) `_get_parent_and_ancestors`

---

<a id="f-perm-flow-541"></a>

### F-PERM-FLOW-541 · Descendants of a tree node

`calculation` · trigger `called-by:database descendant lookup, ERPNext and HRMS reports, filters and business logic` · applies to Tree documents · confidence high

The descendants of a node are all records whose `lft` is larger than the node `lft` and whose `rgt` is smaller than the node `rgt`. When `rgt` minus `lft` is 1 or less, the node is a leaf and an empty list is returned without a second query. Otherwise names are returned ordered by `lft` descending unless the caller gives another order, limited by `limit` when given, and filtered by the current user permissions unless the caller sets `ignore_permissions`.

**Edge cases**

- The node itself is not included; callers that want it add it themselves.
- The database-level `get_descendants` helper calls this with permissions ignored and returns an empty list on any error, for example a name that does not exist.

**Porting notes**

- The permission filter is on by default, so two users can get different subtrees from the same call. Re-implementations must keep each caller choice.

**Formula**

descendants(n) = &#123; d : d.lft &gt; n.lft and d.rgt &lt; n.rgt &#125;

**Evidence** [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`; [database.py L1484–1492](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1484-L1492) `Database.get_descendants`

---

<a id="f-perm-flow-542"></a>

### F-PERM-FLOW-542 · What saving and deleting a workflow does

`automation` · trigger `validate, on_update, on_trash` · applies to Workflow · confidence high

When a workflow is saved, two steps run before it is stored: if it is active, other workflows of the same document type are deactivated (rule [F-PERM-FLOW-547](/kb/rules/f-perm-flow-5/#f-perm-flow-547)), and then its states and transitions are checked (rules [F-PERM-FLOW-545](/kb/rules/f-perm-flow-5/#f-perm-flow-545) and [F-PERM-FLOW-546](/kb/rules/f-perm-flow-5/#f-perm-flow-546)). After it is stored, the workflow state field is created on the target type if missing (rule [F-PERM-FLOW-543](/kb/rules/f-perm-flow-5/#f-perm-flow-543)) and existing documents without a state receive one (rule [F-PERM-FLOW-544](/kb/rules/f-perm-flow-5/#f-perm-flow-544)). Neither of the two later steps checks whether the workflow is active. When a workflow is deleted, the cache of its target document type is cleared, which includes the cached name of the active workflow.

**Edge cases**

- Deleting a workflow removes neither the state field nor the values already written to documents.

**Porting notes**

- The active workflow name is cached per document type under the `workflow` key, so any change to workflows must invalidate that cache.

**Evidence** [workflow.py L36–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L36-L38) `Workflow.validate`; [workflow.py L40–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L40-L42) `Workflow.on_update`; [workflow.py L44–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L44-L45) `Workflow.on_trash`; [cache_manager.py L81–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L81-L85) `<module>`

**Tests cited** `TestWorkflow.test_deleting_workflow_clears_cached_name`

---

<a id="f-perm-flow-543"></a>

### F-PERM-FLOW-543 · Creating the workflow state field

`automation` · trigger `on_update` · applies to Workflow · confidence high

After a workflow is saved, the cache of the target document type is cleared and the type definition is read again. When it has no field with the name in `workflow_state_field`, a Custom Field of that name is added: type Link to Workflow State, label made from the field name with underscores replaced by spaces and title-cased, hidden, editable after submission (`allow_on_submit`), not copied to duplicates (`no_copy`), owned by Administrator. The user is then told that the field was created in that type.

**Conditions**

- The target type has no field named `workflow_state_field`.

**Edge cases**

- An existing field of that name is used as it is, whatever its type or options.
- The field is also created for a workflow saved as inactive.

**Porting notes**

- The custom field is saved without an explicit permission bypass, so the normal permission checks on creating it apply to the user who saves the workflow.

**Evidence** [workflow.py L47–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L47-L70) `Workflow.create_custom_field_for_workflow_state`

---

<a id="f-perm-flow-544"></a>

### F-PERM-FLOW-544 · Giving existing documents their initial state

`state` · trigger `on_update` · applies to Workflow · confidence high

On every save of a workflow, the state rows are taken in table order, and for each distinct document status (`doc_status`) only the first row with that status is used. All existing documents of the target type that have that `docstatus` and whose state field is null or empty are set to that row state. The values are written by a direct database update, so no document hooks run and no validation is applied.

**Conditions**

- The state field of the document is null or an empty string.
- The document `docstatus` equals the `doc_status` of the state row.

**Steps**

1. Loop over `states` in table order.
2. Skip a row whose `doc_status` was already handled.
3. Update the matching documents to the row `state`.

**Edge cases**

- Documents that already hold any state, including one that is no longer in the workflow, are not changed.
- A document status with no state row leaves its documents without a state.
- Runs for inactive workflows too.

**Porting notes**

- This is one bulk update per document status on the whole table; on large tables it is slow and takes row locks within the saving transaction.

**Evidence** [workflow.py L72–88](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L72-L88) `Workflow.update_default_workflow_status`; [workflow.py L40–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L40-L42) `Workflow.on_update`

---

<a id="f-perm-flow-545"></a>

### F-PERM-FLOW-545 · Allowed document status changes in transitions

`validation` · trigger `validate` · applies to Workflow · confidence high

Each transition row of a workflow is checked in table order. Both its current state and its next state must appear in the state rows of the workflow; when a state is listed more than once, the first row decides its document status. A transition is refused if it starts from a cancelled state (status 2), if it goes from a submitted state (1) back to a draft state (0), or if it goes from a draft state (0) directly to a cancelled state (2).

**Steps**

1. Look up the row of `state`, then of `next_state`.
2. Read `doc_status` of both as integers (missing counts as 0).
3. Apply the three checks in the order above.

**Refused when**

- A transition names a current or next state that is not listed in the state table; the user is told that the value is not a valid state.
- A transition starts from a cancelled state; the message says the state of a cancelled document cannot change and gives the row number.
- A transition goes from a submitted state to a draft state; the message says a submitted document cannot be turned back into a draft and gives the row number.
- A transition goes from a draft state to a cancelled state; the message says a document cannot be cancelled before it is submitted and gives the row number.

**Edge cases**

- Draft to draft, draft to submitted, submitted to submitted and submitted to cancelled are allowed.
- A transition from a cancelled state is refused even when the next state is also cancelled.

**Evidence** [workflow.py L90–130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L90-L130) `Workflow.validate_docstatus`; [workflow.py L91–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L91-L96) `Workflow.validate_docstatus.get_state`

---

<a id="f-perm-flow-546"></a>

### F-PERM-FLOW-546 · Non-submittable types allow only draft states

`validation` · trigger `validate` · applies to Workflow · confidence high

When the target document type of a workflow is not submittable, every state row must have document status 0. This is checked for all state rows before any transition is checked.

**Conditions**

- The target type is not submittable (`is_submittable`).

**Refused when**

- A state row has a document status other than 0 while the target type is not submittable; the message names the state, its status and the type and says only draft status is allowed.

**Evidence** [workflow.py L90–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L90-L109) `Workflow.validate_docstatus`

---

<a id="f-perm-flow-547"></a>

### F-PERM-FLOW-547 · Only one active workflow per document type

`state` · trigger `validate` · applies to Workflow · confidence high

When a workflow marked active (`is_active`) is saved, a direct database update first sets `is_active` to 0 on every stored workflow with the same target document type. The workflow being saved is then stored as active. Saving an inactive workflow changes no other workflow.

**Conditions**

- `is_active` of the saved workflow is non-zero.

**Porting notes**

- The deactivation is a bulk update without hooks or cache clearing of its own. No lock or unique constraint in these lines prevents two concurrent saves from both ending active.
- It runs before the state and transition checks, so a refused save depends on transaction rollback to restore the other workflows.

**Evidence** [workflow.py L132–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L132-L139) `Workflow.set_active`; [workflow.py L36–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L36-L38) `Workflow.validate`

---

<a id="f-perm-flow-548"></a>

### F-PERM-FLOW-548 · Counting documents left in states outside the workflow

`report` · trigger `api:frappe.workflow.doctype.workflow.workflow.get_workflow_state_count, client` · applies to Workflow · confidence high

The caller passes a document type, the name of its state field and a list of state names. The user needs read permission on that type and write permission on Workflow. When the field is a stored column of the type, documents whose value is not in the list are counted per value, and groups with an empty value are dropped from the result. When the field is not a column, nothing is returned. The workflow form calls this to show orphaned states, only for a saved workflow that the user may write.

**Conditions**

- Read permission on the document type.
- Write permission on Workflow.
- The state field is among the valid columns of the type.

**Refused when**

- The user lacks read permission on the document type; a permission error is raised.
- The user lacks write permission on Workflow; a permission error is raised.

**Edge cases**

- The count uses `get_all`, so it includes documents the user could not list individually.

**Evidence** [workflow.py L143–155](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L143-L155) `get_workflow_state_count`; [workflow.js L208–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L208-L221) `<module>`

**Tests cited** `TestWorkflow.test_get_workflow_state_count_requires_workflow_permission`

---

<a id="f-perm-flow-549"></a>

### F-PERM-FLOW-549 · Listing the available transition tasks

`integration` · trigger `api:frappe.workflow.doctype.workflow.workflow.get_workflow_methods, client` · applies to Workflow, Workflow Transition Tasks · confidence high

A read-only call, accepted only as a GET request (`methods`), returns the task names that a transition can run: the `name` of every entry that installed applications register under the `workflow_methods` hook, followed by the two built-in tasks Webhook and Server Script. Each time a `Workflow Transition Tasks` form refreshes, it loads this list from `get_workflow_methods` as the choices of its `task` column.

**Edge cases**

- Task names are not de-duplicated.

**Evidence** [workflow.py L158–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L158-L160) `get_workflow_methods`; [workflow.py L20–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L20-L20) `<module>`; [workflow_transition_tasks.js L4–19](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.js#L4-L19) `<module>`; [workflow_transition_tasks.js L5–18](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.js#L5-L18) `<module>`

---

<a id="f-perm-flow-550"></a>

### F-PERM-FLOW-550 · Database index on workflow actions

`data-model` · trigger `called-by:schema synchronisation of Workflow Action` · applies to Workflow Action · confidence high

Workflow Action records carry a composite database index on `reference_name`, `reference_doctype` and `status`, in that order, so that the actions of one document can be found quickly with or without a status filter.

**Evidence** [workflow_action.py L52–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L52-L56) `on_doctype_update`

---

<a id="f-perm-flow-551"></a>

### F-PERM-FLOW-551 · Which workflow actions appear in lists

`permission` · trigger `called-by:list and report queries on Workflow Action (permission_query_conditions hook)` · applies to Workflow Action · confidence high

For list queries, Administrator gets no extra restriction. Every other user (the session user when none is given) sees only workflow actions that have status Open and whose permitted roles include at least one of the user roles.

**Conditions**

- The user is not Administrator.

**Edge cases**

- Completed actions never appear in lists for users other than Administrator.
- Visibility depends on roles only, not on a named user or on permission to read the referenced document.

**Evidence** [workflow_action.py L59–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L59-L81) `get_permission_query_conditions`; [hooks.py L156–156](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L156-L156) `<module>`

---

<a id="f-perm-flow-552"></a>

### F-PERM-FLOW-552 · Access to a single workflow action

`permission` · trigger `called-by:permission check on one Workflow Action (has_permission hook)` · applies to Workflow Action · confidence high

Access to one workflow action record is granted to Administrator, and to any other user only if at least one role in `permitted_roles` of the action is among the user roles. The status of the action is not considered, so a completed action stays accessible to those roles even though lists hide it (rule [F-PERM-FLOW-551](/kb/rules/f-perm-flow-5/#f-perm-flow-551)).

**Edge cases**

- An action with no permitted roles is accessible only to Administrator.

**Evidence** [workflow_action.py L84–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L84-L89) `has_permission`; [hooks.py L186–186](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L186-L186) `<module>`

---

<a id="f-perm-flow-553"></a>

### F-PERM-FLOW-553 · Which document events refresh workflow actions

`automation` · trigger `on_update, on_cancel, on_update_after_submit, on_trash` · applies to Workflow Action · confidence high

For documents of every type, the workflow action handler runs after a save, a cancellation, an update after submission and before deletion. It does nothing when the document type has no active workflow. On deletion (`on_trash`) it removes all actions of the document and stops. On the other events it also stops, changing and sending nothing, when an open action already exists for the document in its current state (rule [F-PERM-FLOW-572](/kb/rules/f-perm-flow-5/#f-perm-flow-572)).

**Conditions**

- An active workflow exists for the document type.

**Edge cases**

- A submission runs the save event before the submit event, so it is covered by `on_update`.
- When the workflow of a type has been deactivated or deleted, deleting a document leaves its old actions in place.

**Evidence** [workflow_action.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L92-L102) `process_workflow_actions`; [hooks.py L222–255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L222-L255) `<module>`; [document.py L1795–1804](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1804) `Document.run_post_save_methods`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`

**Tests cited** `TestWorkflow.test_workflow_action_not_duplicated_on_resave`

---

<a id="f-perm-flow-554"></a>

### F-PERM-FLOW-554 · Moving workflow actions on to the new state

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

When the document is in a state that has no open action, the handler first completes a previous open action (rule [F-PERM-FLOW-561](/kb/rules/f-perm-flow-5/#f-perm-flow-561)) and clears the desk notification counts for Workflow Action. It then works out which transitions leave the current state (rule [F-PERM-FLOW-563](/kb/rules/f-perm-flow-5/#f-perm-flow-563)). When there is none, it stops. Otherwise it opens one new action for the set of distinct roles allowed on those transitions (rule [F-PERM-FLOW-566](/kb/rules/f-perm-flow-5/#f-perm-flow-566)) and then decides about emails (rule [F-PERM-FLOW-555](/kb/rules/f-perm-flow-5/#f-perm-flow-555)).

**Conditions**

- No open action exists for the document and its current state.

**Steps**

1. Complete a previous action.
2. Clear notification counts.
3. Compute the possible transitions; stop if empty.
4. Open the action for the union of the `allowed` roles.
5. Queue the email if enabled.

**Edge cases**

- A document entering a final state gets no new action; only the earlier one may be completed.
- At most one earlier action is completed per event, so other open actions of the document can remain.

**Evidence** [workflow_action.py L101–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L101-L113) `process_workflow_actions`

---

<a id="f-perm-flow-555"></a>

### F-PERM-FLOW-555 · When approvers are emailed

`automation` · trigger `called-by:process_workflow_actions` · applies to Workflow · confidence high

After a new action is opened, an email job is queued only if the workflow has `send_email_alert` set and the row of the current state in that workflow has `send_email` set. The job is placed on the short queue and released only after the database transaction commits; during tests it runs immediately.

**Conditions**

- At least one transition is possible from the current state.
- Workflow `send_email_alert` is set.
- State row `send_email` is set.

**Settings**

- Workflow `send_email_alert` (default off) switches emails on for the workflow.
- Workflow Document State `send_email` (default on) switches them per state.

**Evidence** [workflow_action.py L115–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L115-L127) `process_workflow_actions`; [workflow.json L60–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L60-L65) `<module>`; [workflow_document_state.json L113–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L113-L118) `<module>`

---

<a id="f-perm-flow-556"></a>

### F-PERM-FLOW-556 · Following an action link from an email

`permission` · trigger `api:frappe.workflow.doctype.workflow_action.workflow_action.apply_action` · applies to Workflow Action · confidence high

The link may be opened without logging in. After the signature check (rule [F-PERM-FLOW-571](/kb/rules/f-perm-flow-5/#f-perm-flow-571)), the document is loaded and its current workflow state is compared with the state carried in the link (`current_state`). If they are equal, a confirmation page is shown with a new signed confirmation link; no transition is applied yet. The page warns that the document changed when the link carries a modification time that differs from the current `modified` value. If the states differ, the expired-link page is shown.

**Conditions**

- The request passes `verify_request`; otherwise the call returns without doing anything further.

**Edge cases**

- A link without `last_modified` shows the page without the warning.
- No read permission on the document is checked here; possession of a validly signed link is enough to see the confirmation page.

**Evidence** [workflow_action.py L130–154](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L130-L154) `apply_action`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-557"></a>

### F-PERM-FLOW-557 · Confirming an emailed action

`state` · trigger `api:frappe.workflow.doctype.workflow_action.workflow_action.confirm_action` · applies to Workflow Action · confidence high

Only a logged-in user can call the confirmation. After the signature check, the document is loaded and the named action is applied through the normal workflow transition as the session user, so the state, role, condition and self-approval checks of that routine apply. The change is committed explicitly and a success page is shown for the returned document. The `user` value carried in the link is not used.

**Conditions**

- The request passes `verify_request`.
- The caller is not a guest.

**Refused when**

- The action is not among the transitions currently allowed to the session user for the document state; the transition is refused as not a valid workflow action.
- The session user owns the document, is not Administrator and the transition does not allow self approval; the user is told self approval is not allowed.

**Edge cases**

- The confirmation link does not carry the state it was made for. If the document moved in the meantime, the action of that name is applied from the new state when it is valid there.
- When several allowed transitions share the action name, the last one in the list is applied.

**Porting notes**

- The call is made as a GET request, which the framework would otherwise roll back; the explicit commit is what persists the transition.

**Evidence** [workflow_action.py L157–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L157-L165) `confirm_action`; [workflow.py L125–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L125-L143) `run_workflow_transition`; [app.py L447–451](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/app.py#L447-L451) `sync_database`

**Tests cited** `TestWorkflowFieldLevelRead.test_confirm_action_page_sees_workflow_state_of_unreadable_field`

---

<a id="f-perm-flow-558"></a>

### F-PERM-FLOW-558 · Confirmation and success pages of an emailed action

`report` · trigger `called-by:apply_action and confirm_action` · applies to Workflow Action · confidence high

The confirmation page is titled with the document name and offers the action as a button, a cancel button leading to the site root, a link to a PDF of the document in the Standard print format with letterhead, and a note when the document changed since the email. A visitor who is not logged in (session user Guest) gets the action button as a link to the login page that redirects to the confirmation link afterwards. The success page shows, in green, the document type, the document name and the state the document is now in.

**Edge cases**

- The success page reads the state from the document returned by the transition, including when the user has no permission to read the state field.

**Evidence** [workflow_action.py L168–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L168-L175) `return_success_page`; [workflow_action.py L178–197](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L178-L197) `return_action_confirmation_page`; [confirm_workflow_action.html L6–19](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/confirm_workflow_action.html#L6-L19) `<module>`; [utils.py L169–173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/utils.py#L169-L173) `get_pdf_link`

---

<a id="f-perm-flow-559"></a>

### F-PERM-FLOW-559 · Expired action link page

`report` · trigger `called-by:apply_action` · applies to Workflow Action · confidence high

When the document is no longer in the state the email link was made for, a page reports the link as expired and states the document name, its current state and the full name of the person who set that state (rule [F-PERM-FLOW-560](/kb/rules/f-perm-flow-5/#f-perm-flow-560)). When that cannot be determined, the full name of the last modifier of the document (`modified_by`) is shown instead. Nothing is changed.

**Evidence** [workflow_action.py L200–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L200-L216) `return_link_expired_page`

---

<a id="f-perm-flow-560"></a>

### F-PERM-FLOW-560 · Who set the current workflow state

`calculation` · trigger `called-by:return_link_expired_page` · applies to Workflow Action · confidence high

The workflow transitions whose next state is the current state give a set of predecessor states. Among the completed actions of the document whose `workflow_state` is one of those, the one modified most recently is taken and the full name of its `completed_by` user is returned. Nothing is returned when the type has no active workflow, no transition leads into the state, no such action exists, or the latest one has no `completed_by`.

**Steps**

1. Get the active workflow of the type.
2. Collect `state` of transitions with `next_state` equal to the current state.
3. Take the latest Completed action of the document in those states.

**Edge cases**

- The result is only an inference: an older action is reported when the last change to the state was made without completing an action.

**Evidence** [workflow_action.py L219–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L219-L253) `get_user_who_set_workflow_state`

---

<a id="f-perm-flow-561"></a>

### F-PERM-FLOW-561 · Choosing which earlier action to complete

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

The roles named as `allowed` on any transition of the workflow that leads into the new state are intersected with the roles of the acting user (the session user unless one is passed). When the intersection is empty, nothing is completed. Otherwise the open actions of the document that permit one of these roles are searched, and only one is picked: the first when ordered by permitted role name.

**Conditions**

- The acting user holds a role allowed on a transition into the new state.
- An open action of the document permits such a role.

**Steps**

1. Compute the allowed roles.
2. Select one matching open action and the matching role.
3. Mark it completed (rule [F-PERM-FLOW-562](/kb/rules/f-perm-flow-5/#f-perm-flow-562)).

**Edge cases**

- A new state that no transition leads into completes nothing.
- If the person changing the state holds none of those roles, the earlier action stays open.
- The search does not filter by the state of the open action.

**Evidence** [workflow_action.py L256–263](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L256-L263) `update_completed_workflow_actions`; [workflow_action.py L266–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L266-L277) `get_allowed_roles`; [workflow_action.py L280–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L280-L296) `get_workflow_action_by_role`

**Tests cited** `TestWorkflow.test_if_workflow_actions_were_processed_using_role`

---

<a id="f-perm-flow-562"></a>

### F-PERM-FLOW-562 · Recording completion of a workflow action

`state` · trigger `called-by:update_completed_workflow_actions` · applies to Workflow Action · confidence high

The picked action is set to status Completed, with `completed_by` the acting user (the session user by default), `completed_by_role` the matched role, and the modification time and modifier set to now and that user. The write is a direct database update, so no document hooks run. When no action was picked, nothing happens.

**Evidence** [workflow_action.py L299–314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L299-L314) `update_completed_workflow_actions_using_role`

**Tests cited** `TestWorkflow.test_if_workflow_actions_were_processed_using_role`

---

<a id="f-perm-flow-563"></a>

### F-PERM-FLOW-563 · Which transitions call for an approval

`calculation` · trigger `called-by:process_workflow_actions` · applies to Workflow · confidence high

All transitions of the workflow whose starting state is the current state are read, without filtering by the current user. A transition is dropped when the row of its next state is marked optional (`is_optional_state`), or when it has a condition that evaluates to false for the document. A transition without a condition passes. The condition is a restricted expression that sees the document as a dictionary and a small set of read and date functions.

**Steps**

1. Query transitions by workflow and `state`.
2. Skip those leading to an optional state.
3. Skip those whose condition is not satisfied.

**Edge cases**

- A state whose only transitions lead to optional states gets no workflow action and no email.

**Porting notes**

- An error raised by evaluating a condition is not caught here, so it fails the document save that triggered the handler.

**Evidence** [workflow_action.py L317–335](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L317-L335) `get_next_possible_transitions`; [workflow_action.py L544–547](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L544-L547) `get_state_optional_field_value`; [workflow.py L97–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L97-L101) `is_transition_condition_satisfied`; [workflow.py L81–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L81-L94) `get_workflow_safe_globals`

---

<a id="f-perm-flow-564"></a>

### F-PERM-FLOW-564 · Which users are emailed for a transition

`permission` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

For each possible transition, the candidates are all enabled users other than Administrator who hold the allowed role. A candidate is kept only if two tests pass: approval access, meaning the transition allows self approval or the user is not the document owner; and read permission on this document. The permission answer is computed once per user and request.

**Conditions**

- User is enabled and has the transition role.
- Self approval allowed, or user differs from the document `owner`.
- User has permission on the document.

**Edge cases**

- A role held only by Administrator or by disabled users produces no email, although the workflow action is still opened.

**Evidence** [workflow_action.py L338–351](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L338-L351) `get_users_next_action_data`; [workflow_action.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L342-L345) `get_users_next_action_data.user_has_permission`; [workflow.py L307–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L307-L308) `has_approval_access`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`; [permissions.py L116–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L116-L119) `has_permission`

---

<a id="f-perm-flow-565"></a>

### F-PERM-FLOW-565 · Excluding the creator and collecting each user actions

`automation` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

After filtering, the document owner is removed from the recipients of a transition unless the transition has `send_email_to_creator` set. Each remaining user gets one entry holding the email address from the user record and a list to which one action name and signed link is added per transition that the user qualifies for.

**Edge cases**

- The transitions are queried without the `send_email_to_creator` field, so on this path the value is always missing and the owner is removed even when the transition asks for the creator to be emailed and allows self approval.
- A user who qualifies through several transitions gets several entries in one list (merged by rule [F-PERM-FLOW-568](/kb/rules/f-perm-flow-5/#f-perm-flow-568)).

**Open questions**

- Whether leaving `send_email_to_creator` out of the queried transition fields is intended.

**Evidence** [workflow_action.py L352–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L352-L371) `get_users_next_action_data`; [workflow_action.py L318–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L318-L322) `get_next_possible_transitions`

---

<a id="f-perm-flow-566"></a>

### F-PERM-FLOW-566 · Opening a workflow action

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

When at least one role is given, one Workflow Action is inserted for the document with status Open and the current workflow state, and each role is listed in `permitted_roles`. The insert ignores permissions. No particular user is assigned. With no roles, nothing is created.

**Edge cases**

- The action is shared by all roles of all transitions from the state; one completion closes it for everyone.

**Evidence** [workflow_action.py L374–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L374-L390) `create_workflow_actions_for_roles`

**Tests cited** `TestWorkflow.test_workflow_action_recreated_when_state_is_re_entered`

---

<a id="f-perm-flow-567"></a>

### F-PERM-FLOW-567 · Sending the approval emails

`integration` · trigger `called-by:background job queued by process_workflow_actions` · applies to Workflow Action · confidence high

The job builds the recipient list (filtered as in [F-PERM-FLOW-564](/kb/rules/f-perm-flow-5/#f-perm-flow-564) and [F-PERM-FLOW-565](/kb/rules/f-perm-flow-5/#f-perm-flow-565)) and the common content once, then sends one email per user to that user address, with the user de-duplicated actions, the message and a reference to the document. If sending raises an outgoing email error, the failure is logged and no email is sent to the remaining users.

**Edge cases**

- Any other error is not caught and stops the job.
- With no qualifying user, nothing is sent; the common content is still built.

**Evidence** [workflow_action.py L393–410](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L393-L410) `send_workflow_action_email`

---

<a id="f-perm-flow-568"></a>

### F-PERM-FLOW-568 · One button per action name in an approval email

`calculation` · trigger `called-by:send_workflow_action_email` · applies to Workflow Action · confidence high

In the list of actions for one recipient, entries with the same action name are reduced to the first one; the order of first appearance is kept.

**Edge cases**

- Two transitions that share an action name but lead to different states show as a single button.

**Evidence** [workflow_action.py L413–419](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L413-L419) `deduplicate_actions`

---

<a id="f-perm-flow-569"></a>

### F-PERM-FLOW-569 · Contents of the action link in an email

`integration` · trigger `called-by:get_users_next_action_data` · applies to Workflow Action · confidence high

The link in an email points to the method that opens the confirmation page and carries the document type, document name, action, the current workflow state, the recipient user and the document modification time. The whole query string is signed and the address is made absolute for the site.

**Edge cases**

- No expiry time is put in the link; it stops working for applying an action once the document leaves the recorded state.

**Evidence** [workflow_action.py L422–434](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L422-L434) `get_workflow_action_url`

---

<a id="f-perm-flow-570"></a>

### F-PERM-FLOW-570 · Contents of the confirmation link

`integration` · trigger `called-by:apply_action` · applies to Workflow Action · confidence high

The confirmation link points to the method that applies the action and carries only the action, the document type, the document name and the user from the original link. It is signed in the same way as the email link and contains neither the expected state nor the modification time.

**Evidence** [workflow_action.py L437–449](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L437-L449) `get_confirm_workflow_action_url`

---

<a id="f-perm-flow-571"></a>

### F-PERM-FLOW-571 · Verifying a signed action link

`permission` · trigger `called-by:apply_action and confirm_action` · applies to Workflow Action · confidence high

A signed request is accepted only when its query string contains the signature parameter, the signature equals an HMAC with SHA-512 of the preceding parameters under the site secret, the request method is GET and the request has no form or body data. The secret is the configured `secret`, or the site encryption key when none is configured. In every other case a page saying the link is invalid or expired is shown and the caller does nothing further.

**Refused when**

- The signature is missing or does not match, the request is not a GET, or it carries form or body data; the visitor is told the link is invalid or expired.

**Edge cases**

- Changing any signed parameter invalidates the link. Signatures do not expire.
- Changing the secret invalidates all links already sent.

**Evidence** [verified_command.py L29–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/verified_command.py#L29-L52) `verify_request`; [verified_command.py L55–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/verified_command.py#L55-L56) `_sign_message`; [verified_command.py L23–26](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/verified_command.py#L23-L26) `get_secret`; [workflow_action.py L139–140](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L139-L140) `apply_action`

---

<a id="f-perm-flow-572"></a>

### F-PERM-FLOW-572 · Only an open action blocks a new one

`validation` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

Before creating anything, the handler checks for a Workflow Action of the same document, in the current workflow state, with status Open. Only such a record counts as already created. Completed actions for the same state do not block, so a document that returns to a state it left gets a new action and a new notification.

**Evidence** [workflow_action.py L452–463](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L452-L463) `is_workflow_action_already_created`; [workflow_action.py L101–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L101-L102) `process_workflow_actions`

**Tests cited** `TestWorkflow.test_workflow_action_recreated_when_state_is_re_entered`, `TestWorkflow.test_workflow_action_not_duplicated_on_resave`

---

<a id="f-perm-flow-573"></a>

### F-PERM-FLOW-573 · Removing the actions of a deleted document

`state` · trigger `called-by:process_workflow_actions` · applies to Workflow Action · confidence high

All Workflow Action records that reference the given document type and name, open and completed alike, are deleted by a direct database delete. When the type or the name is missing, nothing is deleted.

**Conditions**

- Both `doctype` and `name` are non-empty.

**Edge cases**

- No hooks of the deleted action records run.

**Evidence** [workflow_action.py L466–475](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L466-L475) `clear_workflow_actions`

---

<a id="f-perm-flow-574"></a>

### F-PERM-FLOW-574 · Reading the current workflow state of a document

`calculation` · trigger `called-by:workflow action functions` · applies to Workflow · confidence high

The current state of a document is the value of the field named in `workflow_state_field` of the active workflow of its type. The field name therefore differs from one workflow to another.

**Evidence** [workflow_action.py L478–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L478-L481) `get_doc_workflow_state`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`; [workflow.py L311–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L311-L312) `get_workflow_state_field`

---

<a id="f-perm-flow-575"></a>

### F-PERM-FLOW-575 · Subject and message of an approval email

`integration` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

When the current state has an email template (rule [F-PERM-FLOW-577](/kb/rules/f-perm-flow-5/#f-perm-flow-577)), its subject and message are used. Otherwise the subject reads Workflow Action on the document type and name, and the message is a link to the document form. The email uses the `workflow_action` template with the header Workflow Action.

**Edge cases**

- A template that is configured replaces both parts.

**Evidence** [workflow_action.py L484–495](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L484-L495) `get_common_email_args`; [workflow_action.py L517–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L517-L523) `get_common_email_args`

---

<a id="f-perm-flow-576"></a>

### F-PERM-FLOW-576 · Printed copy attached to an approval email

`integration` · trigger `called-by:send_workflow_action_email` · applies to Workflow · confidence high

The document is attached as a print in the default print format of its type, named after the document. The language is the document `language` value if set, otherwise the default print language of that print format when there is one, otherwise none. When printing raises a permission error, the email is sent without attachment.

**Conditions**

- A permission error from printing is caught; other errors are not.

**Settings**

- Print Settings `allow_print_for_draft` and `allow_print_for_cancelled`: when off, a draft or cancelled submittable document may be refused for printing, so no attachment is added.

**Evidence** [workflow_action.py L497–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L497-L515) `get_common_email_args`; [printview.py L597–609](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/printview.py#L597-L609) `validate_print_for_docstatus`

**Tests cited** `TestWorkflow.test_workflow_action_email_leaves_out_a_draft_print_when_drafts_cannot_print`

---

<a id="f-perm-flow-577"></a>

### F-PERM-FLOW-577 · Email template of a workflow state

`integration` · trigger `called-by:get_common_email_args` · applies to Workflow, Email Template · confidence high

The `next_action_email_template` of the row for the current state in the active workflow is looked up. When none is set, nothing is returned. Otherwise the subject and the body of that Email Template are rendered with the document data as the template context, using the HTML body when the template is set to use HTML.

**Edge cases**

- For HTML templates, email account details are added to the context before rendering.

**Evidence** [workflow_action.py L526–541](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L526-L541) `get_email_template_from_workflow`; [email_template.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/doctype/email_template/email_template.py#L42-L52) `EmailTemplate.get_formatted_email`; [email_template.py L29–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/doctype/email_template/email_template.py#L29-L30) `EmailTemplate.response_`

---
