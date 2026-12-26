---
title: "I-REST: rules 121 to 240"
description: "Rule catalogue for Income tax, audit trail, VAT and remaining India compliance modules, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Income tax, audit trail, VAT and remaining India compliance modules](/kb/india-gst/i-rest/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-rest-121"></a>

### I-REST-121 · Withholding defaults for Business Trust - Rental Income

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Business Trust - Rental Income` use section `393(1) [Table: Sl. No. 4(ii)] - 1016` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L542–559](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L542-L559) `<module>`; [tds_details.json L560–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L560-L577) `<module>`; [tds_details.json L578–595](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L578-L595) `<module>`

---

<a id="i-rest-122"></a>

### I-REST-122 · Withholding defaults for Income from Units of Investment Fund

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Income from Units of Investment Fund` use section `393(1) [Table: Sl. No. 4(iii)] - 1017` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L596–613](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L596-L613) `<module>`; [tds_details.json L614–631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L614-L631) `<module>`; [tds_details.json L632–649](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L632-L649) `<module>`

---

<a id="i-rest-123"></a>

### I-REST-123 · Withholding defaults for Income from Securitisation Trust

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Income from Securitisation Trust` use section `393(1) [Table: Sl. No. 4(iv)] - 1018` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L650–667](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L650-L667) `<module>`; [tds_details.json L668–685](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L668-L685) `<module>`; [tds_details.json L686–703](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L686-L703) `<module>`

---

<a id="i-rest-124"></a>

### I-REST-124 · Withholding defaults for Interest on Securities

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Interest on Securities` use section `393(1) [Table: Sl. No. 5(i)] - 1019` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L704–721](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L704-L721) `<module>`; [tds_details.json L722–739](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L722-L739) `<module>`; [tds_details.json L740–757](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L740-L757) `<module>`

---

<a id="i-rest-125"></a>

### I-REST-125 · Withholding defaults for Interest - Senior Citizen

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Interest - Senior Citizen` use section `393(1) [Table: Sl. No. 5(ii).D(a)] - 1020` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 100000 and cumulative threshold to 100000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L758–775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L758-L775) `<module>`; [tds_details.json L776–793](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L776-L793) `<module>`; [tds_details.json L794–811](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L794-L811) `<module>`

---

<a id="i-rest-126"></a>

### I-REST-126 · Withholding defaults for Interest - Bank / Post Office

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Interest - Bank / Post Office` use section `393(1) [Table: Sl. No. 5(ii).D(b)] - 1021` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 50000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L812–829](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L812-L829) `<module>`; [tds_details.json L830–847](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L830-L847) `<module>`; [tds_details.json L848–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L848-L865) `<module>`

---

<a id="i-rest-127"></a>

### I-REST-127 · Withholding defaults for Interest Other than Securities

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Interest Other than Securities` use section `393(1) [Table: Sl. No. 5(iii)] - 1022` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L866–883](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L866-L883) `<module>`; [tds_details.json L884–901](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L884-L901) `<module>`; [tds_details.json L902–919](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L902-L919) `<module>`

---

<a id="i-rest-128"></a>

### I-REST-128 · Withholding defaults for Payment to Contractors (Individual / HUF)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Payment to Contractors (Individual / HUF)` use section `393(1) [Table: Sl. No. 6(i).D(a)] - 1023` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 1 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 30000 and cumulative threshold to 100000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L920–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L920-L937) `<module>`; [tds_details.json L938–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L938-L955) `<module>`

---

<a id="i-rest-129"></a>

### I-REST-129 · Withholding defaults for Payment to Contractors (Others)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Payment to Contractors (Others)` use section `393(1) [Table: Sl. No. 6(i).D(b)] - 1024` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 30000 and cumulative threshold to 100000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L956–973](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L956-L973) `<module>`; [tds_details.json L974–991](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L974-L991) `<module>`

---

<a id="i-rest-130"></a>

### I-REST-130 · Withholding defaults for Technical Fees

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Technical Fees` use section `393(1) [Table: Sl. No. 6(iii).D(a)] - 1026` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 50000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L992–1009](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L992-L1009) `<module>`; [tds_details.json L1010–1027](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1010-L1027) `<module>`; [tds_details.json L1028–1045](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1028-L1045) `<module>`

---

<a id="i-rest-131"></a>

### I-REST-131 · Withholding defaults for Professional Fees

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Professional Fees` use section `393(1) [Table: Sl. No. 6(iii).D(b)] - 1027` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 50000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1046–1063](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1046-L1063) `<module>`; [tds_details.json L1064–1081](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1064-L1081) `<module>`; [tds_details.json L1082–1099](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1082-L1099) `<module>`

---

<a id="i-rest-132"></a>

### I-REST-132 · Withholding defaults for Director Remuneration

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Director Remuneration` use section `393(1) [Table: Sl. No. 6(iii).D(b)] - 1028` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1100–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1100-L1117) `<module>`; [tds_details.json L1118–1135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1118-L1135) `<module>`; [tds_details.json L1136–1153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1136-L1153) `<module>`

---

<a id="i-rest-133"></a>

### I-REST-133 · Withholding defaults for Dividends

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Dividends` use section `393(1) [Table: Sl. No. 7] - 1029` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1154–1171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1154-L1171) `<module>`; [tds_details.json L1172–1189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1172-L1189) `<module>`; [tds_details.json L1190–1207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1190-L1207) `<module>`

---

<a id="i-rest-134"></a>

### I-REST-134 · Withholding defaults for Life Insurance Policy Payout

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Life Insurance Policy Payout` use section `393(1) [Table: Sl. No. 8(i)] - 1030` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 100000 and cumulative threshold to 100000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1208–1225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1208-L1225) `<module>`; [tds_details.json L1226–1243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1226-L1243) `<module>`; [tds_details.json L1244–1261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1244-L1261) `<module>`

---

<a id="i-rest-135"></a>

### I-REST-135 · Withholding defaults for TDS on Purchase of Goods

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `TDS on Purchase of Goods` use section `393(1) [Table: Sl. No. 8(ii)] - 1031` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment enabled. For `Individual` use 0.1 percent. For `Company` use 0.1 percent. For `No PAN / Invalid PAN` use 5 percent. Set the single threshold to 5000000 and cumulative threshold to 5000000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1262–1279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1262-L1279) `<module>`; [tds_details.json L1280–1297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1280-L1297) `<module>`; [tds_details.json L1298–1315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1298-L1315) `<module>`

---

<a id="i-rest-136"></a>

### I-REST-136 · Withholding defaults for Benefit or Perquisite

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Benefit or Perquisite` use section `393(1) [Table: Sl. No. 8(iv)] - 1033` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1316–1333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1316-L1333) `<module>`; [tds_details.json L1334–1351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1334-L1351) `<module>`; [tds_details.json L1352–1369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1352-L1369) `<module>`

---

<a id="i-rest-137"></a>

### I-REST-137 · Withholding defaults for Benefit or Perquisite (Not Wholly in Cash)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Benefit or Perquisite (Not Wholly in Cash)` use section `393(1) [Table: Sl. No. 8(iv)] Note 6 - 1034` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1370–1387](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1370-L1387) `<module>`; [tds_details.json L1388–1405](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1388-L1405) `<module>`; [tds_details.json L1406–1423](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1406-L1423) `<module>`

---

<a id="i-rest-138"></a>

### I-REST-138 · Withholding defaults for E-Commerce Participant

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `E-Commerce Participant` use section `393(1) [Table: Sl. No. 8(v)] - 1035` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 0.1 percent. For `Company` use 0.1 percent. For `No PAN / Invalid PAN` use 5 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1424–1441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1424-L1441) `<module>`; [tds_details.json L1442–1459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1442-L1459) `<module>`; [tds_details.json L1460–1477](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1460-L1477) `<module>`

---

<a id="i-rest-139"></a>

### I-REST-139 · Withholding defaults for Virtual Digital Asset Transfer

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Virtual Digital Asset Transfer` use section `393(1) [Table: Sl. No. 8(vi)] - 1037` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 1 percent. For `Company` use 1 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1478–1495](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1478-L1495) `<module>`; [tds_details.json L1496–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1496-L1513) `<module>`; [tds_details.json L1514–1531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1514-L1531) `<module>`

---

<a id="i-rest-140"></a>

### I-REST-140 · Withholding defaults for Virtual Digital Asset Transfer (Not Wholly in Cash)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Virtual Digital Asset Transfer (Not Wholly in Cash)` use section `393(1) [Table: Sl. No. 8(vi)] Note 6 - 1038` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 1 percent. For `Company` use 1 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1532–1549](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1532-L1549) `<module>`; [tds_details.json L1550–1567](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1550-L1567) `<module>`; [tds_details.json L1568–1585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1568-L1585) `<module>`

---

<a id="i-rest-141"></a>

### I-REST-141 · Withholding defaults for Lottery / Gambling Winnings

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Lottery / Gambling Winnings` use section `393(3) [Table: Sl. No. 1] - 1058` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 30 percent. For `Company` use 30 percent. For `No PAN / Invalid PAN` use 30 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1586–1603](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1586-L1603) `<module>`; [tds_details.json L1604–1621](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1604-L1621) `<module>`; [tds_details.json L2198–2215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2198-L2215) `<module>`

---

<a id="i-rest-142"></a>

### I-REST-142 · Withholding defaults for Lottery / Gambling Winnings (Not Wholly in Cash)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Lottery / Gambling Winnings (Not Wholly in Cash)` use section `393(3) [Table: Sl. No. 1] Note 2 - 1059` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 30 percent. For `Company` use 30 percent. For `No PAN / Invalid PAN` use 30 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1622–1639](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1622-L1639) `<module>`; [tds_details.json L1640–1657](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1640-L1657) `<module>`; [tds_details.json L2216–2233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2216-L2233) `<module>`

---

<a id="i-rest-143"></a>

### I-REST-143 · Withholding defaults for Online Game Winnings

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Online Game Winnings` use section `393(3) [Table: Sl. No. 2] - 1060` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 30 percent. For `Company` use 30 percent. For `No PAN / Invalid PAN` use 30 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1658–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1658-L1675) `<module>`; [tds_details.json L1676–1693](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1676-L1693) `<module>`; [tds_details.json L2234–2251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2234-L2251) `<module>`

---

<a id="i-rest-144"></a>

### I-REST-144 · Withholding defaults for Online Game Winnings (Not Wholly in Cash)

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Online Game Winnings (Not Wholly in Cash)` use section `393(3) [Table: Sl. No. 2] Note 2 - 1061` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 30 percent. For `Company` use 30 percent. For `No PAN / Invalid PAN` use 30 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1694–1711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1694-L1711) `<module>`; [tds_details.json L1712–1729](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1712-L1729) `<module>`; [tds_details.json L2252–2269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2252-L2269) `<module>`

---

<a id="i-rest-145"></a>

### I-REST-145 · Withholding defaults for Horse Race Winnings

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Horse Race Winnings` use section `393(3) [Table: Sl. No. 3] - 1062` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 30 percent. For `Company` use 30 percent. For `No PAN / Invalid PAN` use 30 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1730–1747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1730-L1747) `<module>`; [tds_details.json L1748–1765](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1748-L1765) `<module>`; [tds_details.json L2270–2287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2270-L2287) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-146"></a>

### I-REST-146 · Withholding defaults for Lottery Commission

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Lottery Commission` use section `393(3) [Table: Sl. No. 4] - 1063` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1766–1783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1766-L1783) `<module>`; [tds_details.json L1784–1801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1784-L1801) `<module>`; [tds_details.json L1802–1819](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1802-L1819) `<module>`

---

<a id="i-rest-147"></a>

### I-REST-147 · Withholding defaults for Cash Withdrawal - Co-operative Society

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Cash Withdrawal - Co-operative Society` use section `393(3) [Table: Sl. No. 5.D(a)] - 1064` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 30000000 and cumulative threshold to 30000000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1820–1837](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1820-L1837) `<module>`; [tds_details.json L1838–1855](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1838-L1855) `<module>`; [tds_details.json L1856–1873](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1856-L1873) `<module>`

---

<a id="i-rest-148"></a>

### I-REST-148 · Withholding defaults for Cash Withdrawal

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Cash Withdrawal` use section `393(3) [Table: Sl. No. 5.D(b)] - 1065` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 10000000 and cumulative threshold to 10000000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1874–1891](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1874-L1891) `<module>`; [tds_details.json L1892–1909](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1892-L1909) `<module>`; [tds_details.json L1910–1927](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1910-L1927) `<module>`

---

<a id="i-rest-149"></a>

### I-REST-149 · Withholding defaults for NSS Payments

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `NSS Payments` use section `393(3) [Table: Sl. No. 6] - 1066` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 2500 and cumulative threshold to 2500.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1928–1945](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1928-L1945) `<module>`; [tds_details.json L1946–1963](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1946-L1963) `<module>`; [tds_details.json L1964–1981](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1964-L1981) `<module>`

---

<a id="i-rest-150"></a>

### I-REST-150 · Withholding defaults for Partner Remuneration

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Partner Remuneration` use section `393(3) [Table: Sl. No. 7] - 1067` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L1982–1999](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L1982-L1999) `<module>`; [tds_details.json L2000–2017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2000-L2017) `<module>`; [tds_details.json L2018–2035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2018-L2035) `<module>`

---

<a id="i-rest-151"></a>

### I-REST-151 · Withholding defaults for Rent by Individual / HUF

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Rent by Individual / HUF` use section `393(1) Sl.2(i)` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 600000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L2036–2053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2036-L2053) `<module>`; [tds_details.json L2054–2071](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2054-L2071) `<module>`; [tds_details.json L2072–2089](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2072-L2089) `<module>`

---

<a id="i-rest-152"></a>

### I-REST-152 · Withholding defaults for Payment for Transfer of Immovable Property

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Payment for Transfer of Immovable Property` use section `393(1) Sl.3(i)` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 1 percent. For `Company` use 1 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 5000000 and cumulative threshold to 5000000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L2090–2107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2090-L2107) `<module>`; [tds_details.json L2108–2125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2108-L2125) `<module>`; [tds_details.json L2126–2143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2126-L2143) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-153"></a>

### I-REST-153 · Withholding defaults for Payment to Contractors and Professionals by Individual / HUF

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Payment to Contractors and Professionals by Individual / HUF` use section `393(1) Sl.6(ii)` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment enabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 5000000 and cumulative threshold to 5000000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L2144–2161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2144-L2161) `<module>`; [tds_details.json L2162–2179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2162-L2179) `<module>`; [tds_details.json L2180–2197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2180-L2197) `<module>`

---

<a id="i-rest-154"></a>

### I-REST-154 · Project sparse or complete records

`integration` · trigger `called-by:pick / pick_back / take` · applies to GST returns · India-specific · confidence high

Walk the translation table in its own order, excluding unlisted fields. Sparse `pick` emits mapped fields only for present input keys, keeping explicit blanks. Reverse `pick_back` writes original keys where their mapped names are present. Complete `take` emits all mapped fields, using null for absent input so a later download can clear earlier data.

**Conditions**

- Callers: the GSTR-1 section mappers import `pick` and `pick_back` from the shared step module, and the inward-supply mappers (for example the invoice management mapper) import `take`.

**Evidence** [steps.py L13–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L15) `pick`; [steps.py L18–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L18-L20) `pick_back`; [steps.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L23-L25) `take`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`; [ims.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L25-L25) `<module>`

**Tests cited** `TestReadStyles.test_pick_drops_what_the_portal_did_not_send`, `TestReadStyles.test_take_lands_every_field_absent_as_none`, `TestReadStyles.test_take_keeps_table_order`

---

<a id="i-rest-155"></a>

### I-REST-155 · Reverse a key map safely

`validation` · trigger `called-by:invert` · applies to GST returns · India-specific · confidence high

Swap each key with its value, with the last key winning on collisions in `flip`. The checked inverse compares the resulting size with the original and returns the reverse only if equal.

**Conditions**

- The caller requests checked inversion.
- Callers: the GSTR-1 section mappers import `flip` and `invert`.

**Refused when**

- If duplicate destinations reduce the key count raise a value error indicating that inversion would lose information.

**Evidence** [steps.py L28–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L28-L30) `flip`; [steps.py L33–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L33-L39) `invert`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

---

<a id="i-rest-156"></a>

### I-REST-156 · Overlay return defaults

`defaulting` · trigger `called-by:with_defaults` · applies to GST returns · India-specific · confidence high

Start a fresh mapping with only truthy defaults and values equal to zero, including false. Overlay the whole supplied row, so even explicit blank inputs override a default.

**Conditions**

- Callers: the GSTR-1 section mappers import `with_defaults`.

**Evidence** [steps.py L42–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L42-L44) `with_defaults`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

---

<a id="i-rest-157"></a>

### I-REST-157 · Transform a nonblank value

`integration` · trigger `called-by:convert` · applies to GST returns · India-specific · confidence high

Apply the caller's transformation in place to an existing field unless its value is null, empty text, an empty mapping or an empty list. Zero, false and whitespace are eligible. Return the same row even when unchanged.

**Conditions**

- The field is present and outside the four blank cases.
- Callers: the GSTR-1 section mappers import `convert`.

**Evidence** [steps.py L47–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L47-L52) `convert`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-158"></a>

### I-REST-158 · Preserve unfamiliar codes

`integration` · trigger `called-by:remap` · applies to GST returns · India-specific · confidence high

When a field is present replace its code in place by the table value if mapped. Preserve an unknown code and leave an absent key absent. Return the row.

**Conditions**

- The field exists, including an explicit null.
- Callers: the GSTR-1 section mappers import `remap`.

**Evidence** [steps.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L55-L60) `remap`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

**Tests cited** `TestReadStyles.test_remap_keeps_an_unknown_code`

---

<a id="i-rest-159"></a>

### I-REST-159 · Decode missing and unknown codes

`integration` · trigger `called-by:decode` · applies to GST returns · India-specific · confidence high

Always write the lookup result back into the field, treating absence as a null lookup key and unmapped inputs as null. Return the same row. For differential rates one stays one, 0.65 stays 0.65 and a missing or null input becomes one.

**Conditions**

- Callers: the GSTR-2A and 2B section mappers import `decode`.

**Evidence** [steps.py L63–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L63-L67) `decode`; [gstr2.py L252–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L252-L265) `<module>`; [b2b.py L19–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L19-L19) `<module>`

**Tests cited** `TestReadStyles.test_decode_reads_an_unknown_code_as_none`, `TestReadStyles.test_decode_maps_a_missing_value_through_the_none_key`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-160"></a>

### I-REST-160 · Accumulate invoice amounts

`calculation` · trigger `called-by:add_item_totals` · applies to GST returns · India-specific · confidence high

For each item and each mapped amount field skip missing or blank values under [I-REST-157](/kb/rules/i-rest-2/#i-rest-157). Add all other values, including negatives and zero, into the destination on the same invoice, starting from its current value or zero if false. A false item collection acts as empty and untouched totals stay absent or unchanged. No rounding or conversion occurs.

**Conditions**

- An item has a nonblank mapped field.
- Callers: the GSTR-1 section mappers import `add_item_totals`.

**Edge cases**

- Running twice adds amounts twice.

**Formula**

New total = (existing total or zero) + item amount, repeated in iteration order.

**Evidence** [steps.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L73-L80) `add_item_totals`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

**Tests cited** `TestItemTotals.test_add_item_totals_accumulates_instead`

---

<a id="i-rest-161"></a>

### I-REST-161 · Replace invoice amounts

`calculation` · trigger `called-by:set_item_totals` · applies to GST returns · India-specific · confidence high

For each requested name overwrite the same field on the invoice with the sum of truthy item values for that name, retaining negative amounts. Write zero even when no item contributes. Return the modified invoice. No currency conversion or rounding occurs.

**Conditions**

- Callers: the inward-supply download handler and the GSTR-2 export import `set_item_totals`.

**Edge cases**

- The item collection must be iterable for each requested field.

**Formula**

Field total = sum of truthy item values starting at zero.

**Evidence** [steps.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L83-L88) `set_item_totals`; [gstr.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L12-L12) `<module>`; [gstr_2_export.py L41–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L41-L41) `<module>`

**Tests cited** `TestItemTotals.test_set_item_totals_replaces_what_the_row_had`, `TestItemTotals.test_set_item_totals_with_no_amounts_writes_zero`

---

<a id="i-rest-162"></a>

### I-REST-162 · Group rows for export

`integration` · trigger `called-by:groups_from_rows` · applies to GST returns · India-specific · confidence high

Compute the grouping key and candidate header per row. Keep the first header per key, initializing the designated child field to an empty list even if present in the header. Append the writer's result for every row to its group in input order. Return groups by first encounter.

**Conditions**

- Callers: the GSTR-1 section mappers import `groups_from_rows`.

**Evidence** [steps.py L94–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L94-L102) `groups_from_rows`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

---

<a id="i-rest-163"></a>

### I-REST-163 · Expand grouped downloads

`integration` · trigger `called-by:rows_from_groups` · applies to GST returns · India-specific · confidence high

Derive one header per group, then yield each reader result with that child and the shared header in group and child order. A missing or false child collection yields nothing for that group.

**Conditions**

- Callers: the GSTR-1 section mappers import `rows_from_groups`.

**Evidence** [steps.py L105–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L105-L111) `rows_from_groups`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`

---

<a id="i-rest-164"></a>

### I-REST-164 · Strip blank mapping members

`integration` · trigger `called-by:strip_empty` · applies to GST returns · India-specific · confidence high

Recursively omit dictionary entries whose original values are null, empty text, an empty dictionary or an empty list. Retain zero and false. Recurse through lists without dropping elements and return other values unchanged. A retained nested dictionary that becomes empty is not filtered again.

**Conditions**

- Callers: the GSTR-1 section mappers import `strip_empty`, and the GSTR-1 export imports it through the sections package.

**Evidence** [steps.py L114–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L114-L122) `strip_empty`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [_shared.py L19–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L19-L33) `<module>`; [gstr_1_export.py L42–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L42-L42) `<module>`

---

<a id="i-rest-165"></a>

### I-REST-165 · Map outward categories and sheets

`data-model` · trigger `called-by:return mapping` · applies to GSTR-1 · India-specific · confidence high

Group regular and reverse B2B, both SEZ variants and deemed exports into `b2b`. Both export tax variants share `exp`. Large and other consumer, registered and unregistered note, nil, advance, advance adjustment and document issue sections map to `b2cl`, `b2cs`, `cdnr`, `cdnur`, `nil`, `at`, `txpd` and `doc_issue` respectively. Both HSN subdivisions and legacy combined HSN use `hsn`, and both operator liability subdivisions use `supeco`.

**Steps**

1. Use the JSON key as sheet name except `b2b` becomes `b2b,sez,de`, `nil` becomes `exemp`, `txpd` becomes `atadj`, `doc_issue` becomes `docs` and `supeco` becomes `eco`. Split `hsn_b2b` and `hsn_b2c` use `hsn(b2b)` and `hsn(b2c)`.
2. Distinguish regular, special-zone with and without payment and deemed exports with R, SEWP, SEWOP and DE. Separate interstate and intrastate nil supplies by registration.

**Evidence** [gstr1.py L6–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L6-L44) `<module>`; [gstr1.py L219–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L279) `<module>`; [gstr1.py L298–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L365) `<module>`; [gstr1.py L173–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L173-L174) `<module>`

---

<a id="i-rest-166"></a>

### I-REST-166 · Exclude duplicate outward totals

`calculation` · trigger `called-by:return summary` · applies to GSTR-1 · India-specific · confidence high

The taxable-value exclusion list contains combined and both split HSN summaries, issued documents and operator collection under section 52. The tax exclusion list also contains reverse-charge B2B and operator liability under section 9(5). Keep separate quarterly keys for already included and excluded documents.

**Formula**

Tax exclusions = taxable exclusions plus the two reverse-liability groups.

**Evidence** [gstr1.py L23–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L23-L44) `<module>`; [gstr1.py L362–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L379) `<module>`

---

<a id="i-rest-167"></a>

### I-REST-167 · Distinguish inward codes

`data-model` · trigger `called-by:return mapping` · applies to GST Inward Supply · India-specific · confidence high

Map Y and N to one and zero for check fields or Yes and No for text. C and D denote credit and debit notes. For distributor credit and invoice use ISDCN and ISD in 2A, ISDC and ISDI in 2B. Amendment codes R, N and D indicate changed receiver registration, invoice number or other details. Keep separate source flags and original document identities.

**Steps**

1. For 2A use `itms` with `itm_det`, `txval`, `iamt`, `camt`, `samt` and `csamt`, with distributor cess under `cess`.
2. For 2B use `items`, `txval`, `igst`, `cgst`, `sgst` and `cess`. Distinguish invoice type from note supply type `suptyp`.

**Evidence** [gstr2.py L6–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L6-L86) `<module>`; [gstr2.py L89–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L161) `<module>`; [gstr2.py L164–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L164-L265) `<module>`

---

<a id="i-rest-168"></a>

### I-REST-168 · Classify invoice management records

`data-model` · trigger `called-by:IMS mapping` · applies to GST Inward Supply · India-specific · confidence high

B2B and B2BA retain classification and use Invoice type. B2BCN and B2BDN become CDNR, with amended B2BCNA and B2BDNA becoming CDNRA. CN denotes credit and DN debit. Extend inward data with source, action and prior action, pending permission, supplier filing flag and form, credit reduction requirement and block, declared component amounts, remarks and remarks block.

**Evidence** [ims.py L6–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L6-L75) `<module>`

---

<a id="i-rest-169"></a>

### I-REST-169 · Separate job work return shapes

`data-model` · trigger `called-by:return mapping` · applies to ITC-04 · India-specific · confidence high

Finished goods receipts use `table5A`, `items`, `o_chnum` and `o_chdt`. Raw material dispatch uses `m2jw`, `itms`, `chnum` and `chdt`. Retain worker registration and state, worker challan and original challan identities, work nature, unit, quantity, description, goods type and lost quantity and unit. Treat integrated, central and state tax fields as rates and cess as an amount, with separate document totals.

**Evidence** [itc04.py L6–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L76) `<module>`

---

<a id="i-rest-170"></a>

### I-REST-170 · Validate PAN text

`validation` · trigger `client` · applies to Customer, Supplier, Company · India-specific · confidence high

Ignore a false PAN. Trim and uppercase any other input and return that normalized value only if it passes the length and character tests.

**Conditions**

- A PAN value is supplied.

**Refused when**

- Reject a normalized length other than 10 and state the required length.
- Reject a sequence other than five uppercase letters, four digits and one uppercase letter as malformed.

**Evidence** [utils.js L401–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L401-L415) `<module>`; [regex_constants.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L22-L22) `<module>`

---

<a id="i-rest-171"></a>

### I-REST-171 · Validate GSTIN syntax and check digit

`validation` · trigger `client` · applies to GST parties · India-specific · confidence high

Require exactly 15 characters before trimming and uppercasing. Accept only a shape in [I-REST-172](/kb/rules/i-rest-2/#i-rest-172) with a matching check character. Return the normalized number on success, otherwise no value. Suppressing messages does not relax validation.

**Conditions**

- The caller requests GSTIN validation. Messages default on unless `show_msg` is false.

**Steps**

1. Use digits then uppercase letters indexed from zero. Starting just before the last character and working left, multiply indices alternately by two and one.
2. Sum the floor quotient plus remainder of each product by alphabet length. Compare the character at index 14 with the alphabet character at the modular negative sum.

**Refused when**

- Missing or incorrectly sized input prompts for the required length when messages are enabled.
- Bad shape or check digit produces an invalid-registration warning when messages are enabled.

**Evidence** [utils.js L417–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L417-L441) `<module>`; [utils.js L838–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L838-L865) `<module>`; [regex_constants.js L3–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L3-L18) `<module>`

---

<a id="i-rest-172"></a>

### I-REST-172 · Classify GSTIN patterns

`defaulting` · trigger `client` · applies to GST parties · India-specific · confidence high

Without GSTIN select Overseas for a supplied non-India country and Unregistered otherwise. For a supplied code test in order using uppercase letters and decimal digits. The following descriptions use alphanumeric for either and nonzero alphanumeric to exclude digit zero. Leave unmatched input without a suggested category.

**Steps**

1. Tax Deductor uses two digits, four letters, one alphanumeric, four digits, a letter, a nonzero alphanumeric, D and an alphanumeric. Tax Collector uses five letters instead of four plus the alphanumeric and C instead of D.
2. Registered Regular accepts the collector shape replacing C by Z, a nonzero digit, A, B or D through J. Also accept two digits, four letters, five digits, a letter, digit, Z and digit.
3. For UIN Holders use four digits, three letters, five digits, U or O, N and an alphanumeric. Overseas uses the same prefix with NR before the final alphanumeric, or OS when the first two digits are both nine.

**Evidence** [utils.js L442–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L442-L454) `<module>`; [regex_constants.js L3–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L3-L18) `<module>`

---

<a id="i-rest-173"></a>

### I-REST-173 · Warn of duplicate registrations

`validation` · trigger `client` · applies to Company, Customer, Supplier · India-specific · confidence high

For a boot GST party type request duplicate checks only for nonempty GSTIN of length 15 or PAN of length 10. Require party-type access and uppercase and trim the query. Match PAN directly, or combine direct GSTIN matches with Address matches joined to Dynamic Link by parent and type. Exclude the supplied party if any. Sort direct matches before address matches, keep the first per name and warn with party and applicable address links, without blocking duplicates.

**Conditions**

- The type is Customer, Supplier or Company and the corresponding input length matches.

**Refused when**

- The service denies the search if the user lacks party-type permission.

**Evidence** [utils.js L115–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L115-L133) `<module>`; [__init__.py L1649–1752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1649-L1752) `<module>`; [__init__.py L31–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L31-L31) `<module>`

---

<a id="i-rest-174"></a>

### I-REST-174 · Offer party registrations

`defaulting` · trigger `client` · applies to Address, Company · India-specific · confidence high

Default the type to Company and distributor exclusion to false. Require access to the selected party, fetch distinct set registrations on linked addresses and prepend its own default GSTIN only when present and absent from the results. Optional distributor exclusion removes those addresses and prevents prepending a distributor default. Use an empty result for a missing response. The form helper sets company registration choices on a present response, optionally prepending All.

**Conditions**

- The caller selects a party and optionally requests distributor exclusion or an all option.

**Refused when**

- A missing party triggers a selection warning and yields no query. The option wrapper assumes a query exists.
- A denied party permission stops the lookup.

**Evidence** [utils.js L135–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L157) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

---

<a id="i-rest-175"></a>

### I-REST-175 · Preserve report selection across requests

`defaulting` · trigger `client` · applies to GST reports · India-specific · confidence high

Load [I-REST-174](/kb/rules/i-rest-2/#i-rest-174) for the company or use no options without it. Ignore the response if company changed. Keep a still-valid GSTIN, otherwise use the sole option or clear. Write changes through the report filter, refreshing an unchanged choice only when refresh was requested, by default true. The general multi-filter helper sets all supplied values if any differs by deep comparison, otherwise refreshes unless suppressed.

**Conditions**

- The company at response time matches the company used to request options.

**Evidence** [utils.js L159–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L159-L193) `<module>`

---

<a id="i-rest-176"></a>

### I-REST-176 · Present GSTIN status and permit refresh

`integration` · trigger `client` · applies to GST parties · India-specific · confidence high

Clear the description when GSTIN is absent or length differs from 15. Otherwise request status with registration, optional document type, name, status and posting or transaction date, and a force flag initially false. Substitute unavailable for a missing response. Show Active green, Cancelled red, unavailable grey and other states orange with sync time. Add a single forced-refresh control only for live API access outside sandbox with autofill or status validation. Send transporter validation with the same document context only for a 15-character ID.

**Conditions**

- Status calls require the appropriate length. The refresh button also requires no existing control.

**Settings**

- GST Settings `enable_api` requires `api_secret` or the boot site-secret flag. `sandbox_mode` blocks refresh and `autofill_party_info` or `validate_gstin_status` must be active.

**Evidence** [utils.js L211–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L211-L231) `<module>`; [utils.js L281–344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L281-L344) `<module>`; [utils.js L827–836](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L827-L836) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-rest-177"></a>

### I-REST-177 · Show PAN status

`integration` · trigger `client` · applies to GST parties · India-specific · confidence high

Clear the description before checking. For a PAN of length 10 request status without force by default. Skip display if no response, otherwise show the returned timestamp and Valid in green, Invalid or Not Linked in red, other statuses in orange. A refresh click repeats with force.

**Conditions**

- A nonempty ten-character PAN is supplied.

**Evidence** [utils.js L233–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L233-L279) `<module>`

---

<a id="i-rest-178"></a>

### I-REST-178 · Identify electronic self-invoices

`defaulting` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Classify a document as a reverse-charge self-invoice only with enabled API and a document or site secret, enabled electronic invoicing, reverse charge selected, no supplier GSTIN and no GST exclusion. Any missing prerequisite makes the classification false.

**Conditions**

- All five eligibility checks must pass.

**Settings**

- GST Settings `enable_e_invoice` defaults off and additionally requires `enable_api` and a secret.

**Evidence** [utils.js L378–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L399) `<module>`; [gst_settings.json L261–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L261-L262) `<module>`

---

<a id="i-rest-179"></a>

### I-REST-179 · Gate movement waybills

`validation` · trigger `client` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Require a company in the boot registered list, API and waybills switched on and the applicable origin switch. Asset Movement uses its own switch. Subcontracting documents pass after the common checks, except Stock Entry additionally requires Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer. Only the last two count as inward subcontracting. These gates do not inspect secret availability.

**Conditions**

- The origin, company, purpose where applicable and feature checks pass.

**Settings**

- GST Settings `enable_api` and `enable_e_waybill` are required. `enable_e_waybill_for_sc` and `enable_e_waybill_from_asset_movement` default off.

**Evidence** [utils.js L55–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L55-L76) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [gst_settings.json L579–588](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L579-L588) `<module>`

---

<a id="i-rest-180"></a>

### I-REST-180 · Suggest HSN and item-group defaults

`defaulting` · trigger `client` · applies to Item, Item Group · India-specific · confidence high

With HSN validation enabled and the field present, restrict name suggestions by a wildcard per required character followed by any suffix. Item quick entry installs this query, then on group change fetches the group's `gst_hsn_code` and assigns it even if blank. The grid autocomplete instead uses the HSN list service and skips local validation on that child field.

**Conditions**

- The minimum-length filter requires a field and enabled validation. Group change triggers assignment independently.

**Settings**

- GST Settings `validate_hsn_code` starts enabled on installation with `min_hsn_digits` six.

**Evidence** [utils.js L456–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L456-L475) `<module>`; [quick_entry.js L378–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L378-L400) `<module>`; [__init__.py L214–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L214-L218) `<module>`

---

<a id="i-rest-181"></a>

### I-REST-181 · Follow posting month for ITC

`defaulting` · trigger `client` · applies to GST purchases · India-specific · confidence high

Query claim period choices using company GSTIN and posting date, disabling local field validation and displaying the plain period in the input. On a draft with posting date, retain Deferred or a period already matching the posting month. Otherwise assign two-digit month followed by four-digit year and alert for seven seconds. Leave submitted, cancelled and undated records unchanged. The Purchase Invoice, Bill of Entry and ISD Recipient Invoice forms install the query at form setup and rerun this update whenever `posting_date` changes.

**Conditions**

- `docstatus` equals zero, `posting_date` exists and `itc_claim_period` is neither Deferred nor the target value.

**Evidence** [utils.js L477–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L510) `<module>`; [purchase_invoice.js L22–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L22-L41) `<module>`; [bill_of_entry.js L5–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L5-L17) `<module>`; [isd_recipient_invoice.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L5-L7) `<module>`; [isd_recipient_invoice.js L34–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L34-L36) `<module>`

---

<a id="i-rest-182"></a>

### I-REST-182 · Check GST invoice naming

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · India-specific · confidence high

The number validator independently collects length and character warnings using the supplied label or transaction name. The banner clears the headline first, then advises on the 16-character cap for Sales Invoice always and other supported types when the matching waybill switch is set, taking transaction type before document type.

**Conditions**

- Validation runs on request. The banner requires the specified type and corresponding switch except on Sales Invoice.

**Settings**

- GST Settings `enable_e_waybill_from_pi`, `enable_e_waybill_from_dn` and `enable_e_waybill_from_pr` each default off.

**Refused when**

- Return a warning for length above 16.
- Return a warning for an empty value, a first character outside ASCII letters and digits or any later character outside letters, digits, hyphen and slash.

**Evidence** [utils.js L537–554](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L537-L554) `<module>`; [utils.js L807–825](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L807-L825) `<module>`; [regex_constants.js L20–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L20-L21) `<module>`; [gst_settings.json L273–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L273-L275) `<module>`; [gst_settings.json L300–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L300-L302) `<module>`; [gst_settings.json L439–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L439-L441) `<module>`

---

<a id="i-rest-183"></a>

### I-REST-183 · Default filing periods

`defaulting` · trigger `client` · applies to GST returns · India-specific · confidence high

Read a portal period as the month name indexed by its first two digits and the remaining year string. Encode a month or the second part of a hyphenated quarter as its two-digit month followed by year. Default monthly ranges to the entire preceding calendar month from framework today, and offer years descending from current through 2017. Missing or malformed JSON defaults yield null. The HSN split date constant is 2025-05-01.

**Steps**

1. For the previous half year in January through March select April through September of the previous year. In April through September use previous October through current March, otherwise current April through September. Return the first day for start and last day otherwise.

**Evidence** [utils.js L36–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L36-L53) `<module>`; [utils.js L78–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L78-L113) `<module>`; [utils.js L582–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L582-L642) `<module>`

---

<a id="i-rest-184"></a>

### I-REST-184 · Limit month pickers

`defaulting` · trigger `client` · applies to GST reports · India-specific · confidence high

Fiscal start is April first of the same year for April onward, otherwise the previous year. Parse month-year or ISO date strictly into the month's first ISO date, returning blank on failure. Display month-year. Constrain start from optional earliest date to selected end or latest, and end from selected start or earliest to latest. Latest defaults to today.

**Evidence** [utils.js L784–805](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L784-L805) `<module>`

---

<a id="i-rest-185"></a>

### I-REST-185 · Net visible inward amounts

`calculation` · trigger `client` · applies to GST returns · India-specific · confidence high

Flatten the selected section's configured subcategories, using none for unknown sections. Section four includes available imports of goods and services, reverse charge, distributor and other credits, statutory and other reversals, reclaim and place-of-supply restrictions. Section five includes composition, exempt, nil and non-GST. For totals use filtered rows only. Record voucher numbers for visible available-credit Journal Entries. Skip reclaimed rows sharing such a number, subtract reversed values and add other values, defaulting false amounts to zero.

**Conditions**

- A visible row contributes unless it is a duplicate reclaim.

**Formula**

Total = sum of included non-reversed amounts − sum of reversals.

**Evidence** [utils.js L13–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L13-L29) `<module>`; [utils.js L760–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L760-L782) `<module>`

---

<a id="i-rest-186"></a>

### I-REST-186 · Build quick-entry party records

`defaulting` · trigger `client` · applies to Customer, Supplier · India-specific · confidence high

Preload Address metadata, suppress error redirects and place GSTIN before ordinary fields, followed by contact and address fields. Show contact first and last name only for company-type parties and include hidden POS ID for Customer. Default billing and shipping preferences off and country to the user's default. Use unvalidated postcode and state suggestions, populating states from boot only for India on render and country change.

**Steps**

1. Copy `_pincode` and `_gstin` to their ordinary fields. Move the first address line to `_address_line1` and remove its original key.
2. Copy temporary email, mobile and mapped contact names to `email_id`, `mobile_no`, `first_name` and `last_name`.

**Evidence** [quick_entry.js L1–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L1-L85) `<module>`; [quick_entry.js L124–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L124-L231) `<module>`; [utils.js L360–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L360-L369) `<module>`

---

<a id="i-rest-187"></a>

### I-REST-187 · React to quick registration changes

`defaulting` · trigger `client` · applies to Customer, Supplier, Address · India-specific · confidence high

Check duplicate registration as in [I-REST-173](/kb/rules/i-rest-2/#i-rest-173). For Customer and Supplier the sixth character F selects Partnership and C selects Company, otherwise use Individual. With API access and autofill outside sandbox follow [I-REST-188](/kb/rules/i-rest-2/#i-rest-188) and stop. Otherwise for a supplied registration and state control use the first two characters in the boot state map, then infer category per [I-REST-172](/kb/rules/i-rest-2/#i-rest-172).

**Conditions**

- The quick GSTIN control changes. API mode is captured at construction.

**Settings**

- GST Settings `autofill_party_info` and active API enable lookup unless `sandbox_mode` is set.

**Edge cases**

- Outside the live lookup branch the category suggestion is also recomputed when the registration has been cleared.

**Evidence** [quick_entry.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L1-L9) `<module>`; [quick_entry.js L88–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L88-L129) `<module>`; [utils.js L360–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L360-L385) `<module>`

---

<a id="i-rest-188"></a>

### I-REST-188 · Autofill quick entries and alternate addresses

`defaulting` · trigger `client` · applies to Customer, Supplier, Address · India-specific · confidence high

With live autofill, a missing or non-15-character registration resets postcode suggestions, change callback and GSTIN guidance only. Otherwise fetch details with document type and errors enabled by default. Display returned status, copy registration and category and use the business name as Address title or recognized party name. Apply a permanent address when present, including the temporary postcode, then refresh.

**Conditions**

- The live branch of [I-REST-187](/kb/rules/i-rest-2/#i-rest-187) applies. Alternate suggestions require `all_addresses`.

**Steps**

1. Offer each address by index and postcode with its nonblank lines, city and state. Show only postcode in the input and remember the parsed index.
2. On change consume and reset the index, applying its matching address. With no index use the first loosely matching address for a six-character postcode. Ignore unmatched addresses and refresh.

**Edge cases**

- With autofill configured but sandbox mode on, the registration guidance states that autofill is not supported in the sandbox.

**Evidence** [quick_entry.js L402–473](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L402-L473) `<module>`; [quick_entry.js L475–533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L475-L533) `<module>`

---

<a id="i-rest-189"></a>

### I-REST-189 · Link addresses from quick entry

`defaulting` · trigger `client` · applies to Address · India-specific · confidence high

Merge missing postcode attributes from metadata and replace duplicate ordinary address fields with custom controls. Query link types by HTML field `address_html`. Changing type clears the dynamic name before other work. A named GST party loads nonempty registration suggestions using [I-REST-174](/kb/rules/i-rest-2/#i-rest-174). Default title from the document and require it without a linked name. On save copy title, postcode and GSTIN and append a Dynamic Link only for a complete pair.

**Conditions**

- A current sales or purchase document, Customer, Supplier, Company or Lead permits link defaulting.

**Steps**

1. Use current type and name unless a dynamic link refers to the same document, in which case use its type and selected field value. With a party, set type before name.

**Refused when**

- Require an address title if no link name is present.

**Evidence** [quick_entry.js L233–335](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L233-L335) `<module>`; [quick_entry.js L338–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L338-L376) `<module>`; [quick_entry.js L124–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L124-L129) `<module>`

---

<a id="i-rest-190"></a>

### I-REST-190 · Authenticate and retry taxpayer requests

`integration` · trigger `client` · applies to GST API · India-specific · confidence high

Return ordinary responses unchanged. For `otp_requested` or `invalid_otp` prompt for a required password for the returned GSTIN, distinguishing invalid input. Trim on submit. Resend requests a new code and disables that button after the callback. Authenticate repeatedly while either code recurs, then retry the original request with identical arguments. EVC requests also use this wrapper with company registration, PAN and request type.

**Conditions**

- The wrapper sees one of the two authentication response codes.

**Edge cases**

- Authentication treats even an empty message as completion. Closing the static prompt has no explicit promise resolution. There is no retry cap.

**Evidence** [gst_api_handler.js L1–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L1-L89) `<module>`

---

<a id="i-rest-191"></a>

### I-REST-191 · Wrap form calls

`integration` · trigger `client` · applies to GST API · India-specific · confidence high

Replace the form class with a subclass that passes the current document, method and arguments. Taxpayer calls use [I-REST-190](/kb/rules/i-rest-2/#i-rest-190) and refresh fields on responses without exceptions. The separate ordinary wrapper snapshots `data_state` and restores it only on responses without exceptions. Both invoke a supplied callback afterward.

**Evidence** [gst_api_handler.js L92–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L92-L132) `<module>`

---

<a id="i-rest-192"></a>

### I-REST-192 · Regenerate inward returns

`automation` · trigger `client` · applies to GSTR-2B · India-specific · confidence high

Request regeneration through the taxpayer wrapper using registration, return period and type. Stop the callback on exception or requested password. Without a message deliver null, otherwise poll by registration, reference and type. Delay attempts successively by 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000 milliseconds. IP schedules another attempt. Other results return status and error. Call the optional completion callback with result and original arguments.

**Conditions**

- Polling requires an initial response message without a reported error.

**Refused when**

- Any initial error type other than requested password throws the returned error message.
- Exhaustion attempts to resolve an ER failure.

**Porting notes**

- On IP the callback resolves with a recursive scheduling function's undefined return. The first such call can settle the promise prematurely while timers continue. A polling exception returns without resolving.

**Evidence** [gstr_2b.js L5–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gstr_2b.js#L5-L75) `<module>`; [gst_api_handler.js L4–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L4-L11) `<module>`

---

<a id="i-rest-193"></a>

### I-REST-193 · Wire GST changes

`automation` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

On the eight sales and purchase types, subcontracting types, Stock Entry and Asset Movement listen for tax category, company GSTIN, place of supply, reverse charge and GST exclusion. Also listen on sales for customer and shipping addresses and export-with-tax, on Stock Entry for billing origin and destination, on Asset Movement for both billing addresses, shipping destination and purpose, on subcontracting orders and receipts for supplier GSTIN and on other purchases for supplier address. Sales Invoice and Delivery Note ignore port validation on load. All these except Asset Movement plus Material Request and POS Invoice set up item HSN suggestions.

**Conditions**

- Form setup and field changes use the listed per-type registrations.

**Edge cases**

- POS Invoice does not receive the ordinary GST change listeners.

**Evidence** [transaction.js L5–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L5-L84) `<module>`; [utils.js L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L207-L209) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-194"></a>

### I-REST-194 · Coalesce transaction lookups

`automation` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Skip while party details are updating, company is missing, or a place-of-supply, billing origin, billing destination or shipping destination event occurs while applying GST details. Resolve party from customer on sales and supplier otherwise, using party name for Quotation. Require it except on Asset Movement and non-return Stock Entry for Material Transfer or Material Issue. Request place refresh for company GSTIN, billing-origin GSTIN, billing or shipping destination, customer, shipping or supplier address changes. Record that request before suppressing a duplicate pending call.

**Conditions**

- [I-REST-193](/kb/rules/i-rest-2/#i-rest-193) triggers an eligible change and no call is pending for a new request.

**Steps**

1. Capture type, company and party, wait for pending network work, reset the pending flag and consume the place refresh flag. Omit the party key for non-Customer quotations.

**Edge cases**

- The refresh list names `bill_from_gstin` while the origin address event is `bill_from_address`.

**Evidence** [transaction.js L86–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L86-L146) `<module>`; [utils.js L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L207-L209) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-195"></a>

### I-REST-195 · Fetch and apply transaction tax fields

`state` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence medium

Send serialized party data with tax and GST categories, company GSTIN, place, reverse flag, exclusion flag and reason. Include customer and shipping addresses, billing GSTIN and export flag on sales. Stock and asset movements include both billing addresses and registrations and purpose, plus return flag for stock or shipping destination for assets. Other types send supplier address and GSTIN. Skip absent responses. For submitted status one apply only `gst_category`, `place_of_supply`, `billing_address_gstin` and `supplier_gstin`. For other statuses apply the entire response while marking GST update in progress until assignment finishes.

**Conditions**

- A coalesced request in [I-REST-194](/kb/rules/i-rest-2/#i-rest-194) completes. An explicit method overrides the ordinary GST endpoint.

**Steps**

1. The default service returns empty without company GSTIN or registered Indian company. It fills missing party address context, retains an existing place unless refresh requested and consults supplier reverse-charge defaults only on nonsales when the flag is absent.
2. Clear template and taxes for user exclusions, disallowed equal registrations, sales exports without payment or nonsales composition or missing party registration without reverse charge. System opening and same-registration reasons are excluded from the user test.
3. Otherwise prefer a category template, then when place and company registration exist try interstate and reverse-charge defaults. Use sales templates also for subcontracting and custom-address types.

**Edge cases**

- A user exclusion also clears `is_reverse_charge` and `is_export_with_gst` in the returned values, for whichever of those fields the document type has, before the template and tax rows are emptied.

**Open questions**

- Which site-specific address priorities and category templates will the target GST service provide?

**Evidence** [transaction.js L18–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L18-L18) `<module>`; [transaction.js L141–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L141-L216) `<module>`; [transaction.py L844–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L844-L972) `get_gst_details`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [transaction.py L2080–2087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2080-L2087) `untick_gst_payment`

---

<a id="i-rest-196"></a>

### I-REST-196 · Restrict overseas categories

`validation` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

On category change for [I-REST-193](/kb/rules/i-rest-2/#i-rest-193)'s eight ordinary transaction types, treat SEZ as overseas. When the boot sales list exists, regardless of membership, Overseas additionally requires place `96-Other Countries`. Without that list Overseas alone qualifies. Skip unregistered companies or enabled overseas support.

**Conditions**

- The selected category meets this overseas test, the company appears in registered boot companies and overseas support is off.

**Settings**

- GST Settings `enable_overseas_transactions` defaults off.

**Refused when**

- Block and advise enabling overseas and special-zone transactions.

**Evidence** [transaction.js L5–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L5-L32) `<module>`; [transaction.js L218–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L218-L240) `<module>`; [transaction.js L258–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L258-L260) `<module>`; [utils.js L717–721](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L717-L721) `<module>`; [gst_settings.json L280–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L280-L282) `<module>`

---

<a id="i-rest-197"></a>

### I-REST-197 · Cache and check party registration

`validation` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

Use billing address GSTIN for sales and supplier GSTIN otherwise. Refresh displays an existing value's status only. Changes to registration, posting date or transaction date with its control present also validate. Cache the [I-REST-176](/kb/rules/i-rest-2/#i-rest-176) result by GSTIN on the form and reuse its description and timestamp. Without a result stop. Compare posting date if its field exists, otherwise transaction date. Transporter changes request the separate length-gated validation.

**Conditions**

- Date and status refusals require a result, registered Indian company and GST Settings `validate_gstin_status` enabled.

**Settings**

- Installation sets `validate_gstin_status` off.

**Refused when**

- Missing registration date or a transaction earlier than registration is refused with the required earliest date.
- Cancelled registrations reject transactions on or after cancellation and require an earlier date.
- Refuse any status outside Active and Cancelled and identify that status.

**Porting notes**

- The cache key omits company and date.

**Evidence** [transaction.js L5–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L5-L32) `<module>`; [transaction.js L262–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L262-L355) `<module>`; [utils.js L211–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L211-L231) `<module>`; [utils.js L717–721](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L717-L721) `<module>`; [__init__.py L232–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L232-L235) `<module>`

---

<a id="i-rest-198"></a>

### I-REST-198 · Display scope and virtual fields

`state` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, POS Invoice, Stock Entry, Asset Movement · India-specific · confidence high

On refresh copy every supplied `ic_virtual_fields` entry directly onto the document and refresh that field. Missing on-load values leave fields unchanged. On the eight ordinary transaction forms also refresh GST exclusion guidance on load refresh and exclusion changes, showing the saved reason or user-selection fallback when checked and clearing it otherwise.

**Conditions**

- The on-load virtual mapping exists, or the ordinary form refreshes exclusion guidance.

**Evidence** [transaction.js L5–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L5-L32) `<module>`; [transaction.js L53–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L53-L55) `<module>`; [transaction.js L357–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L357-L382) `<module>`

---

<a id="i-rest-199"></a>

### I-REST-199 · Infer operator liability

`defaulting` · trigger `client` · applies to Sales Invoice, Sales Order, Delivery Note · India-specific · confidence high

On operator registration or reverse-charge change do nothing when operator sales are disabled. Otherwise clear `ecommerce_supply_type` without an operator GSTIN, choose tax payment under section 9(5) with reverse charge and tax collection under section 52 otherwise.

**Conditions**

- Operator sales are enabled and either input changes.

**Settings**

- GST Settings `enable_sales_through_ecommerce_operators` defaults off.

**Evidence** [transaction.js L49–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L49-L51) `<module>`; [transaction.js L384–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L384-L407) `<module>`; [gst_settings.json L549–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L549-L550) `<module>`

---

<a id="i-rest-200"></a>

### I-REST-200 · Defer subcontractor details

`automation` · trigger `client` · applies to Stock Entry, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

On supplier change defer work to a zero-delay timer. Send supplier, purpose, return flag, posting date falling back to transaction date and company GSTIN. Stock Entry uses billing-origin registration instead, switching to billing destination for a returned Material Transfer. Temporarily skip supplier-address link validation until the callback. The service fetches the default supplier address for billing origin on inward stock or destination on outward stock, supplier address otherwise, then adds dependent values and requests place refresh.

**Conditions**

- The supplier changes on a listed form.

**Refused when**

- The server refuses lookup without Supplier read rights.

**Edge cases**

- The name of the registration field to send is remembered per registered document type for as long as the page stays loaded and is never reset. After a returned Material Transfer switches the Stock Entry choice to `bill_to_gstin`, later supplier changes on other Stock Entry forms in the same page keep using `bill_to_gstin`, even when they are not returns.

**Porting notes**

- The selected registration field persists in the handler closure. It is not reset after the return case.

**Evidence** [transaction.js L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L16-L16) `<module>`; [transaction.js L38–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L38-L41) `<module>`; [transaction.js L409–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L409-L456) `<module>`; [transaction.py L817–839](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L817-L839) `get_party_details_for_subcontracting`

---

<a id="i-rest-201"></a>

### I-REST-201 · Configure movement tax lookups

`defaulting` · trigger `client` · applies to Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Use assets for Asset Movement and items otherwise, defaulting missing lists empty. Restrict tax accounts to non-group accounts of this company. With no item code limit template suggestions only by available company. Otherwise request enabled templates by item, group, base net rate and validity starting no later than transaction, bill or posting date in that priority, adding company and tax category when present.

**Conditions**

- On setup, fetch rounding accounts only for status zero with a company. Apply a truthy response to the shared rounding account list.

**Settings**

- GST Settings `round_off_gst_values` defaults off. For India with it enabled, include nonempty central, state, integrated, cess and non-ad-valorem cess accounts of every matching company row unless numeric conversion rate is nonzero and differs from one.

**Porting notes**

- The shared list can be stale until the asynchronous call returns.

**Evidence** [taxes_controller.js L4–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L4-L52) `<module>`; [utils.js L748–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L748-L758) `<module>`; [transaction.js L3283–3303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3283-L3303) `<module>`; [taxes_and_totals.py L1487–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1497) `<module>`; [transaction.py L785–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L809) `<module>`; [__init__.py L906–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L906-L917) `get_all_gst_accounts`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [gst_settings.json L108–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L108-L110) `<module>`

---

<a id="i-rest-202"></a>

### I-REST-202 · Round browser monetary inputs

`calculation` · trigger `client` · applies to Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Null or empty values become zero. For nonnumbers discard a nonnumeric space-separated currency prefix by taking the last token, remove configured grouping, normalize decimal separator and parse a numeric prefix with zero on failure. Apply rounding only when precision is supplied. With a form prefer truthy field precision, then for currency a defined nonempty currency precision or currency number-format decimal count, otherwise float precision falling back to three. Without a form use boot float precision.

**Conditions**

- The tax calculator requests numeric conversion and optional field precision.

**Steps**

1. Scale magnitude by ten raised to precision. Legacy rounding fixes the scaled magnitude to eight places then rounds nearest with exact halves upward except at false precision where ties go to even.
2. Modern banker's rounding chooses even for distances from half strictly below epsilon when epsilon is below half, or exact halves otherwise. Commercial rounding adds epsilon when below 0.25 then rounds magnitude with halves upward. Restore sign and divide by scale.

**Settings**

- Boot `rounding_method` defaults to legacy banker's. Currency number formats depend on `use_number_format_from_currency`.

**Refused when**

- An unrecognized rounding method raises an error naming the method.

**Formula**

Epsilon = two raised to (base two logarithm of absolute scaled value minus 52.0). Zero remains zero.

**Evidence** [taxes_controller.js L132–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L132-L155) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L182–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L182-L265) `<module>`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `<module>`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`

---

<a id="i-rest-203"></a>

### I-REST-203 · Compute movement taxable amounts

`calculation` · trigger `client` · applies to Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

On quantity or item code change parse operands and round products by [I-REST-202](/kb/rules/i-rest-2/#i-rest-202). Asset Movement uses one times existing taxable value at taxable-value precision. Stock Entry uses transfer quantity times basic rate at basic-amount precision plus separately rounded additional taxable value at that same precision. Other rows use quantity times rate at amount precision. Write `taxable_value`, refresh the appropriate grid and recompute taxes. Removing an item recomputes taxes only.

**Conditions**

- The registered item handler fires.

**Formula**

Stock taxable value = rounded transfer product + rounded additional amount. Other taxable values are the rounded products.

**Evidence** [taxes_controller.js L132–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L132-L157) `<module>`; [taxes_controller.js L248–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L248-L260) `<module>`; [utils.js L748–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L748-L758) `<module>`

---

<a id="i-rest-204"></a>

### I-REST-204 · Maintain per-item tax rates

`state` · trigger `client` · applies to India Compliance Taxes and Charges · India-specific · confidence high

With a selected charge template fetch taxes by linked master type and name, replace rows on success, await rates then recompute. Template selection on an item fetches rates for that item. Account change or non-Actual charge selection fetches for that tax. Skip fetching with no taxes. The server filters supplied items and taxes by requested names, reads template details matching selected parents and accounts, and writes a JSON rate by item name using the template/account pair or row rate if absent. After the rates have been fetched for an item template selection, a tax account change or a change to a non-Actual charge type, the form also recomputes the tax amounts and totals as [I-REST-205](/kb/rules/i-rest-2/#i-rest-205) describes.

**Conditions**

- A template, account, rate or charge type changes.

**Steps**

1. With no selected accounts return early. For Actual set rate zero and initialize only missing maps. With no selected items clear other maps. Return the updated document.
2. On removing an item template or editing a non-Actual rate, reset rates for all untemplated items across all taxes or the edited tax respectively, preserving other keys, then recalculate.
3. For blank or Actual charge changes zero the rate, clear the map and refresh without recomputing. A rate event in those modes only zeros the rate.

**Evidence** [taxes_controller.js L54–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L54-L130) `<module>`; [taxes_controller.js L240–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L240-L246) `<module>`; [taxes_controller.js L263–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L263-L287) `<module>`; [taxes_controller.py L91–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L91-L99) `set_item_wise_tax_rates`; [taxes_controller.py L126–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L126-L161) `CustomTaxController.set_item_wise_tax_rates`; [taxes_controller.py L226–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L226-L258) `<module>`

---

<a id="i-rest-205"></a>

### I-REST-205 · Compute charge and running totals

`calculation` · trigger `client` · applies to India Compliance Taxes and Charges · India-specific · confidence high

When recomputing, sum item taxable values starting at zero, falling back to zero for a false sum. Skip rows without charge type. For Actual parse the supplied tax amount without precision. Otherwise sum each item's quantity for On Item Quantity or taxable value divided by 100 for other charges, multiplied by its truthy mapped rate or the row rate. Default a false sum to zero and round listed accounts to nearest integer with ties toward positive infinity. A mapped zero therefore falls back to the row rate.

**Conditions**

- A tax recomputation event occurs. Whole-unit rounding requires a non-Actual row with account in [I-REST-201](/kb/rules/i-rest-2/#i-rest-201)'s list.

**Steps**

1. Write tax amounts and each processed row's `base_total` as taxable sum plus taxes through that row. Write mapped `total_taxes` and, when the mapped field exists, `base_grand_total` as taxable sum plus mapped taxes or zero for missing taxes. Refresh taxes.
2. Direct amount edits recompute. Removing a tax instead writes the raw sum of remaining amounts to unmapped `total_taxes` only.

**Formula**

Tax per calculated row = sum of item multiplier × effective rate, with optional integer rounding after summation.

**Evidence** [taxes_controller.js L159–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L159-L237) `<module>`; [taxes_controller.js L263–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L263-L292) `<module>`

---

<a id="i-rest-206"></a>

### I-REST-206 · Offer branch distribution and compute availability

`calculation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Offer bulk distribution only for a submitted ISD purchase with no place-of-supply restriction, distributed percentage below 100 and authority to create distribution invoices. Require a posting date defaulting to today. Initially show zero amounts, then show supplier and company-currency summary on response. Sum each GST head over all purchase items and separately over source items joined to submitted distributions of this purchase, treating missing sums as zero. Display the distributed percentage with two decimals.

**Conditions**

- All offer conditions must hold and the user opens the dialog.

**Refused when**

- Without purchase read permission the summary request fails for insufficient access.

**Formula**

Available = purchase tax − distributed tax. Percentage = 100 × distributed / purchase tax, or zero for zero purchase tax.

**Evidence** [isd.js L16–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L16-L47) `<module>`; [isd.js L259–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L259-L287) `<module>`; [isd.js L305–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L305-L310) `<module>`; [purchase_invoice.js L84–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L84-L98) `<module>`; [isd.py L440–484](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L440-L484) `get_purchase_invoice_distribution_summary`

---

<a id="i-rest-207"></a>

### I-REST-207 · Select branch addresses and turnover

`defaulting` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

On opening or changing date use the selected date or today to find the previous fiscal year by shifting both fiscal bounds back a year. Get non-distributor addresses dynamically linked to the invoice company, left joining overlapping turnover records by company and state with null state equivalent to blank. Use inclusive overlap and zero for missing amounts. Only a changed period string with nonempty rows replaces the grid, caching even empty periods. Party controls start hidden with Company and the invoice company selected. Toggling party mode shows or hides both and resets the grid. Customer and Supplier choices are internal only, company unrestricted.

**Conditions**

- Request a party type and name. Require a linked address per row.

**Steps**

1. On changing a nonempty address repeat the lookup restricted to that address and row owner.
2. Ignore absent first results and responses for a since-changed address. Otherwise copy GSTIN, category, state and turnover from the first row and recalculate.

**Refused when**

- Missing party type or name prevents lookup and prompts for both.
- Insufficient read rights on the party, Address or Turnover Record prevent lookup with an access error.

**Edge cases**

- There is no explicit sorting, distinct selection or disabled-address filter.

**Evidence** [isd.js L6–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L6-L14) `<module>`; [isd.js L36–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L36-L123) `<module>`; [isd.js L312–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L312-L341) `<module>`; [isd.js L359–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L359-L360) `<module>`; [isd.py L390–437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L390-L437) `get_distribution_addresses`; [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `get_relevant_period`

---

<a id="i-rest-208"></a>

### I-REST-208 · Recompute branch proportions

`calculation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Turnover amounts are in company currency and default to zero. Sum all parsed row values after prefill, address response, amount edit, deletion or explicit recalculation. Set the required total, recompute each read-only ratio and refresh. Editing the denominator directly only recomputes ratios. Treat invalid floats as zero and apply no explicit rounding.

**Porting notes**

- Deletion temporarily replaces a global serial task runner to append both calculations.

**Formula**

Ratio percent = 100 × branch turnover / total turnover, or zero for a zero denominator.

**Evidence** [isd.js L141–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L141-L187) `<module>`; [isd.js L289–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L289-L303) `<module>`; [isd.js L330–357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L330-L357) `<module>`; [isd.js L117–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L117-L119) `<module>`

---

<a id="i-rest-209"></a>

### I-REST-209 · Submit selected branches

`validation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Stop if dialog values cannot be collected. Keep rows whose turnover is truthy and reject an empty selection or any parsed negative. Otherwise hide the dialog and freeze interaction during bulk creation. Send invoice name, date, total and each selected address, GSTIN, state and parsed turnover or zero, with party type and name null outside party mode. Show draft count with list navigation restricted to created names and identify failed addresses with a log referral. Show nothing if both lists are empty.

**Conditions**

- The user invokes creation.

**Refused when**

- With no retained row prompt for branch turnover and stop.
- With any negative amount advise that negative turnover is forbidden and stop.

**Evidence** [isd.js L189–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L189-L256) `<module>`

---

<a id="i-rest-210"></a>

### I-REST-210 · Check server acceptance of bulk input

`validation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Before building distributions require create access to ISD Distribution Invoice and Turnover Record and read access to this purchase. Decode string tables as JSON, parse the date, drop numerically zero rows and require a positive numeric total. Load the purchase and require existence, submission, ISD applicability and no place-of-supply restriction. The server filter alone retains negative nonzero branches.

**Conditions**

- The bulk dialog sends a creation request.

**Refused when**

- Missing any required permission denies the operation for insufficient access.
- No nonzero rows prompts for distributable turnover.
- A nonpositive total prompts for a positive total.
- Missing purchase identifier prompts for a purchase invoice.
- Missing or unsubmitted purchase is reported as lacking submission.
- An unmarked purchase is reported outside ISD.
- A restricted purchase is refused because place of supply prevents distribution.

**Evidence** [isd.js L216–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L216-L224) `<module>`; [isd.py L487–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L487-L515) `bulk_create_isd_distribution_invoices`; [isd.py L198–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L198-L234) `get_purchase_doc`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-211"></a>

### I-REST-211 · Create separate drafts by credit eligibility

`automation` · trigger `client` · applies to Purchase Invoice, ISD Distribution Invoice · India-specific · confidence high

For every retained branch and each nonempty purchase item group, eligible then ineligible, insert one draft. Use [I-REST-217](/kb/rules/i-rest-2/#i-rest-217) for item mapping. Set purchase company, purchase name and billing address, requested date, recipient address, turnovers, percentage, eligibility flag and credit-note flag from purchase return status. Retain party mode and both identifiers only for a specified non-company type and named party. Accumulate successful names and distinct failed addresses separately.

**Conditions**

- The request passes [I-REST-210](/kb/rules/i-rest-2/#i-rest-210).

**Steps**

1. Collect turnover once per branch before attempting inserts.
2. Use a savepoint for each insert. On exception roll back that insert, log it, record the failed address and continue.
3. Queue turnover writes after commit even for branches with failed drafts.

**Refused when**

- A failed insert leaves no draft for that attempt and the dialog directs the user to the error log.

**Formula**

Percentage = turnover / total × 100, falling back to zero for zero total.

**Evidence** [isd.js L216–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L216-L255) `<module>`; [isd.py L510–570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L510-L570) `bulk_create_isd_distribution_invoices`; [isd.py L167–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L167-L194) `_get_source_items_from_purchase_invoice`

---

<a id="i-rest-212"></a>

### I-REST-212 · Persist branch turnover after commit

`automation` · trigger `called-by:bulk_create_isd_distribution_invoices` · applies to Turnover Record · India-specific · confidence high

For each queued branch use the purchase posting date to compute the preceding fiscal year. Derive state from the first two registration characters when present, otherwise use the supplied state. Round turnover with server numeric conversion at amount field precision. Look up a record by company, state and inclusive period overlap. Change only amount if found, otherwise insert with both dates, company, registration, state and amount. Bypass permissions for either write and log save or insert exceptions without rethrowing.

**Conditions**

- Bulk creation queued data and the transaction committed.

**Porting notes**

- Multiple addresses in a state can overwrite one another. The lookup and write are separate.

**Evidence** [isd.js L216–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L216-L224) `<module>`; [isd.py L519–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L519-L525) `bulk_create_isd_distribution_invoices`; [isd.py L564–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L564-L582) `bulk_create_isd_distribution_invoices`; [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `get_relevant_period`; [turnover_record.py L78–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L78-L116) `upsert_turnover_record`

---

<a id="i-rest-213"></a>

### I-REST-213 · Initialize distributor accounts and expense fields

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

On load set up queries and load company defaults, assigning the user's default company on new blank forms. Reload on company change. With a company, fetch input GST accounts then company cost center and expense default, caching an empty account map or null defaults if absent. On new forms, for each configured boot GST type overwrite the last matching tax row's account or add a zero row. Fill blank source expense heads only when expense distribution is on, also on recipient row addition. On refresh show total expense and source total, distributed expense and head only when enabled.

**Conditions**

- The form initializes, changes company or refreshes, or a recipient adds a row.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` defaults on.

**Refused when**

- Lack of company access denies the input account request.

**Edge cases**

- Without a company both lookup routines return without clearing cached defaults.

**Evidence** [isd.js L363–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L363-L433) `<module>`; [isd.js L735–753](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L735-L753) `<module>`; [gst_settings.json L391–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L391-L397) `<module>`; [isd_distribution_invoice.js L4–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L4-L16) `<module>`; [isd_recipient_invoice.js L9–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L9-L27) `<module>`; [isd_recipient_invoice.js L101–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L101-L105) `<module>`; [isd.py L252–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L252-L255) `get_input_gst_accounts`

---

<a id="i-rest-214"></a>

### I-REST-214 · Constrain ISD links

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Restrict parties to internal Customers or Suppliers, tax accounts to truthy configured values and provisional account, cost centers and expense heads to company leaves. Both credit-note links require submitted same-company non-credit invoices. Distribution purchases must be submitted same-company ISD purchases without place-of-supply restriction. Recipient references require submitted distributions with company and party GSTINs exchanged. Require the distributor category on the distributing address only. Link both addresses to company unless in party mode where the party address must belong to the selected party.

**Conditions**

- Address and reference queries run on link search.

**Refused when**

- Missing company prompts for it and returns blank owner filters.
- Missing party type or party for a party-owned search prompts for both and returns blank owner filters.

**Evidence** [isd.js L6–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L6-L14) `<module>`; [isd.js L455–533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L455-L533) `<module>`

---

<a id="i-rest-215"></a>

### I-REST-215 · Resolve party and provisional defaults

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence medium

Request defaults after company or party-mode changes, type changes in party mode and nonempty party changes in party mode. Skip while applying a response or without company. Pass type, changed field, company, mode or zero and nullable party details, party address, posting date and branch turnover. In that order of company, mode, type and party, reassign only downstream type and party. In party mode default to Customer when distributing and Supplier when receiving, then first enabled internal name in ascending order. Otherwise clear downstream selections. Use company default ISD provisional account outside party mode and the ERP party account in party mode with type set, else null.

**Conditions**

- A change in the party chain requests defaults.

**Steps**

1. Apply nonempty responses as a batch while suppressing recursive requests. Release the flag even on failure.

**Refused when**

- An unsupported document type is rejected as outside ISD.
- Insufficient document type or company permission denies access.

**Open questions**

- Which ERP party-account fallback wins with conflicting party and group defaults?

**Evidence** [isd.js L536–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L536-L565) `<module>`; [isd_distribution_invoice.js L47–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L47-L66) `<module>`; [isd_recipient_invoice.js L29–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L29-L52) `<module>`; [isd.py L260–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L260-L282) `_resolve_isd_party_type`; [isd.py L305–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L305-L318) `_resolve_isd_provisional_account`; [isd.py L351–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L351-L386) `get_isd_autofill_values`

---

<a id="i-rest-216"></a>

### I-REST-216 · Resolve address, turnover and place of supply

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

For [I-REST-215](/kb/rules/i-rest-2/#i-rest-215) return the party address and only on company change also the company address. Match the owner and category in [I-REST-214](/kb/rules/i-rest-2/#i-rest-214), exclude disabled addresses, prefer primary then ascending name and take one or null. Distributions also request defaults on party address change and receive branch turnover from the company and address state for any inclusive overlap with the prior fiscal year, retaining supplied turnover without address or company. On address edits update the formatted display and corresponding place of supply, joining state number and state by hyphen or clearing without address or state. Mirror the recipient address into its copy field. On the distribution form these address events also rebuild the tax rows and recalculate, as [I-REST-217](/kb/rules/i-rest-2/#i-rest-217) describes: every party address change does so, including one made by automatic application, while a company address change does so only when it is not made by automatic application.

**Conditions**

- Party defaults or address events fire. Suppress repeat autofill during batch application.

**Refused when**

- Insufficient address read access denies the place-of-supply request.

**Edge cases**

- With an address and company present but no matching turnover record, the returned turnover is empty and replaces any value already typed.

**Evidence** [isd.js L536–583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L536-L583) `<module>`; [isd.py L285–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L285-L302) `_fetch_isd_address`; [isd.py L321–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L321-L348) `_resolve_isd_addresses`; [isd.py L368–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L368-L386) `get_isd_autofill_values`; [isd.py L237–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L237-L249) `get_isd_place_of_supply`; [turnover_record.py L56–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L75) `get_turnover_amount`; [isd_distribution_invoice.js L68–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L68-L85) `<module>`; [isd_recipient_invoice.js L54–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L54-L65) `<module>`; [isd_distribution_invoice.js L143–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L143-L149) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-rest-217"></a>

### I-REST-217 · Rebuild source rows and reseed taxes

`defaulting` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

On purchase change set the company address from a different nonempty billing address, then reload items. On eligibility change also reload. Clear sources first. For a selected purchase read its items ordered by index and filtered by integer ineligibility when supplied. Copy row name as purchase item link, code, name, HSN, cost center, project, expense account as expense head, base net as total expense and each GST amount as its source total. Ignore responses for a changed purchase. Refresh, clear taxes, seed configured heads and recalculate.

**Conditions**

- Also rebuild the tax rows and recalculate when a source row is removed, on every party address change (including one made while automatic defaults are being applied), and on a company address change that is not made by automatic application.

**Refused when**

- Missing purchase read permission blocks retrieval with an access error.

**Evidence** [isd.js L414–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L414-L433) `<module>`; [isd.js L655–666](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L655-L666) `<module>`; [isd_distribution_invoice.js L68–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L68-L105) `<module>`; [isd_distribution_invoice.js L113–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L113-L153) `<module>`; [isd.py L158–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L158-L194) `get_source_items_from_purchase_invoice`

---

<a id="i-rest-218"></a>

### I-REST-218 · Validate and sign turnover shares

`calculation` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

When either turnover changes reject negative parsed inputs, then reject a computed share above 100 percent. Otherwise store the unrounded positive-direction percentage. On credit-note toggle clear an existing reference when leaving credit mode. Distribution forms recalculate amounts on these edits. Recipient turnover is informational and the toggle does not recompute amounts there.

**Conditions**

- The denominator test uses raw truthiness before numeric conversion.

**Refused when**

- Negative branch or total prompts for nonnegative turnover.
- A share above 100 is refused as excessive.

**Formula**

Displayed percent = 100 × branch / total. Distribution multiplier = branch / total, negated for a credit note. Both are zero for a falsy total.

**Evidence** [isd.js L435–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L435-L439) `<module>`; [isd.js L603–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L603-L626) `<module>`; [isd_distribution_invoice.js L97–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L97-L110) `<module>`; [isd_recipient_invoice.js L71–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L71-L83) `<module>`

---

<a id="i-rest-219"></a>

### I-REST-219 · Preview distributed credit and expenses

`calculation` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

For distribution forms with sources classify an Overseas or SEZ recipient as interstate. Otherwise require both places of supply and a difference for interstate preview. Apply the signed share in [I-REST-218](/kb/rules/i-rest-2/#i-rest-218) to absolute source amounts. Interstate preview combines integrated, central and state tax before multiplication into integrated tax and zeros the latter two. Otherwise preserve all heads separately. Always keep both cesses separate and write zero expense when disabled.

**Conditions**

- Recalculation runs with source rows on the distribution side.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` defaults on.

**Edge cases**

- The server compares even missing places directly and combines separately rounded head amounts, rounding the sum again. Preview may differ.

**Formula**

Round each result by [I-REST-202](/kb/rules/i-rest-2/#i-rest-202) at distributed integrated-tax precision except expense at its own distributed precision.

**Evidence** [isd.js L586–601](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L586-L601) `<module>`; [isd.js L618–666](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L618-L666) `<module>`; [gst_settings.json L391–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L391-L397) `<module>`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [isd.py L83–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L83-L92) `is_inter_state_distribution`; [isd.py L127–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L127-L155) `calculate_distribution`; [isd.py L111–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L111-L124) `get_row_itc`

---

<a id="i-rest-220"></a>

### I-REST-220 · Balance ISD preview totals

`calculation` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Sum distributed amounts over all source rows and boot tax types for total tax and distributed expenses for total expense, with missing amounts zero. For the tax grid on distributions instead sum each original absolute head times signed share rounded per row at distributed integrated-tax precision. On recipients use entered distributed values directly. Update the last matching tax row at its amount precision and add missing rows only with configured account and nonzero total. Keep other rows. Round header tax, expense and provisional amount separately at their own precisions using [I-REST-202](/kb/rules/i-rest-2/#i-rest-202).

**Conditions**

- Every recalculation runs totals even with no rows. Recipient distributed field edits, additions and removals trigger this calculation.

**Edge cases**

- Distribution refresh also recalculates grand total.

**Formula**

Provisional amount = sum of all resulting tax row amounts + unrounded expense sum. Grand total = rounded header tax + rounded header expense without further rounding.

**Evidence** [isd.js L655–733](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L655-L733) `<module>`; [isd_recipient_invoice.js L85–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L85-L106) `<module>`; [isd_distribution_invoice.js L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L12-L17) `<module>`

---

<a id="i-rest-221"></a>

### I-REST-221 · Inspect ISD vouchers

`integration` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

On refresh label accounts and amounts by party mode and distinguish eligible and ineligible tax. Both forms also relabel as soon as the party mode (`is_against_party`) or the `is_ineligible_for_itc` flag changes, including a party mode change made by automatic application. From status at least 1 offer consolidated General Ledger by company and voucher limited to posting day, including cancelled entries only for status 2. Only submitted distributions offer mapped recipient creation with recipient create access and mapped credit notes with distribution create access when the source is not a credit note.

**Conditions**

- Drafts have no ledger action.

**Evidence** [isd.js L441–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L441-L452) `<module>`; [isd.js L755–774](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L755-L774) `<module>`; [isd_distribution_invoice.js L12–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L12-L44) `<module>`; [isd_recipient_invoice.js L16–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L16-L27) `<module>`; [isd_distribution_invoice.js L52–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L52-L57) `<module>`; [isd_distribution_invoice.js L92–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L92-L95) `<module>`; [isd_recipient_invoice.js L38–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L38-L43) `<module>`; [isd_recipient_invoice.js L67–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L67-L69) `<module>`

---

<a id="i-rest-222"></a>

### I-REST-222 · Validate editable declarations

`validation` · trigger `client` · applies to GST return action tables · India-specific · confidence high

Apply constant or row-dependent bounds as input attributes. Parse integer, float, currency and percent controls numerically using [I-REST-202](/kb/rules/i-rest-2/#i-rest-202) without explicit rounding and keep text otherwise. Return only editable values in original row order. At initialization, edits and programmatic assignment, overlay current editable values on original row data and run each editable column's supplied validator. Full validity requires every row to pass.

**Conditions**

- Only editable fields with a validator participate in the explicit validity check.

**Refused when**

- A failed check marks its control in red and returns invalid without an explanatory dialog.

**Evidence** [action_table.js L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L3-L3) `<module>`; [action_table.js L80–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L80-L89) `<module>`; [action_table.js L105–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L105-L120) `<module>`; [action_table.js L134–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L134-L181) `<module>`

---

<a id="i-rest-223"></a>

### I-REST-223 · Match local return filters

`validation` · trigger `client` · applies to GST returns, Purchase Reconciliation Tool · India-specific · confidence high

Require all filters, substituting empty strings for falsy expected and actual values. Support loose equality and inequality, ordered comparisons, inclusion and exclusion by collection membership, and presence by truthiness for set or falsiness otherwise. For pattern matching lowercase both strings and remove a single percent sign at each end. A leading wildcard alone tests suffix, trailing alone tests prefix, both or neither test containment. Negated patterns invert the result.

**Conditions**

- Without filters retain all available rows. Only supported operators are offered, with pattern matching retained across types.

**Steps**

1. Toggle existing filters by removing matches on the first four components or just type and field for a two-component request. Clearing all signals a change.

**Refused when**

- Creating the filter group without a parent fails and identifies the missing container.

**Evidence** [filter_group.js L3–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L3-L21) `<module>`; [filter_group.js L47–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L47-L127) `<module>`; [filter_group.js L129–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L129-L142) `<module>`; [return_tabs.js L281–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L281-L290) `<module>`; [tabs.js L131–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L131-L149) `<module>`

---

<a id="i-rest-224"></a>

### I-REST-224 · Open return detail from summary

`state` · trigger `client` · applies to GST returns · India-specific · confidence high

Start with tree summary and detail disabled. A category click trims the description, enables detail, and selects detail for a nonempty category or summary otherwise. With category fields available select the first filter field and clear existing filters on category change, suppressing the corresponding change callback once. Refresh only shown tabs and send filters only in detail. Clicking a filterable value toggles trimmed equality. Back returns to summary.

**Conditions**

- Ignore disabled view clicks and transitions out of summary without a category. Skip detail without category or columns and use empty rows for missing data.

**Edge cases**

- On data replacement store raw data, status, summary and the first rounding adjustment, rebuild actions and show summary data.

**Evidence** [return_tabs.js L13–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L13-L33) `<module>`; [return_tabs.js L87–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L87-L199) `<module>`; [return_tabs.js L227–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L227-L290) `<module>`; [return_tabs.js L341–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L341-L409) `<module>`; [return_tabs.js L482–517](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L482-L517) `<module>`; [view_group.js L51–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/view_group.js#L51-L81) `<module>`

---

<a id="i-rest-225"></a>

### I-REST-225 · Render supplemental totals and dates

`report` · trigger `client` · applies to GST return tables · India-specific · confidence high

Initially turn keyed data into its values and optionally map rows. Compare dates numerically only for populated cells and full ISO-length search terms, parsing the search in user format and cell in system format. Rebuild extra footer rows in supplied order from static or computed data. Leave excluded cells empty, put the label in its specified column, default float values to zero and use other values only when supplied.

**Conditions**

- Skip rows with a false visibility callback or missing data. Only show summary cards for a nonempty collection.

**Evidence** [data_table_manager.js L59–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/data_table_manager.js#L59-L104) `<module>`; [data_table_manager.js L107–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/data_table_manager.js#L107-L125) `<module>`; [data_table_manager.js L149–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/data_table_manager.js#L149-L258) `<module>`; [number_card.js L3–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/number_card.js#L3-L31) `<module>`

---

<a id="i-rest-226"></a>

### I-REST-226 · Refresh reconciliation dimensions and sorting

`report` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Start filtering on supplier name and add cost center and project autocomplete options from distinct truthy values in original data order. Apply [I-REST-223](/kb/rules/i-rest-2/#i-rest-223) with any extra supplier constraint. Sort match groups as exact, suggested, mismatch, manual, matched outside 2B, portal only, books only, suggested pending and then unlisted. Supplier ordering compares registration, bill date then number as locale strings ascending with empty fallback.

**Conditions**

- Reuse identical filter objects unless forced and skip rerender for identical filtered data. New data refreshes fields and forces filtering.

**Porting notes**

- The asynchronous dimension query asks for fieldname but reads document_type after returning the initial options. Additional filters may never appear.

**Evidence** [tabs.js L3–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L3-L17) `<module>`; [tabs.js L53–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L53-L79) `<module>`; [tabs.js L100–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L100-L161) `<module>`; [tabs.js L206–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L206-L231) `<module>`; [tabs.js L272–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L272-L280) `<module>`

---

<a id="i-rest-227"></a>

### I-REST-227 · Evaluate supplier status at bill date

`state` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Treat a cancelled registration as active only when both dates exist and the bill strictly predates cancellation. Show current cancellation date alongside historical status and suppress redundant or absent GSTIN in detail. Use green for active, red for cancelled, orange for suspended and grey otherwise. A supplier return indicator on a populated value is green if filed and red otherwise. Offer available refresh control only for unknown suppliers with registration.

**Conditions**

- On refresh force a portal lookup for the trimmed number. Without response change nothing.

**Steps**

1. Replace status and cancellation date on all rows with exactly that registration. Replace only unknown names, preferring legal then trade name. Invalidate rendered data and refilter.

**Evidence** [tabs.js L19–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L19-L36) `<module>`; [tabs.js L182–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L182-L204) `<module>`; [tabs.js L240–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L240-L270) `<module>`; [tabs.js L361–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L361-L386) `<module>`

---

<a id="i-rest-228"></a>

### I-REST-228 · Expand reconciliation selections

`state` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Map checked indices to active table rows. On the invoice tab return them directly. On a summary tab include each filtered detail row matching at least one checked summary according to the tool's matcher. With no matcher return an empty list.

**Conditions**

- The action has no explicit row selection.

**Evidence** [actions.js L6–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L6-L18) `<module>`; [data_table_manager.js L117–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/data_table_manager.js#L117-L125) `<module>`

---

<a id="i-rest-229"></a>

### I-REST-229 · Unlink selected pairs

`state` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Use supplied rows or [I-REST-228](/kb/rules/i-rest-2/#i-rest-228). Retain only pairs with both names, report skipped count and ask whether to exclude future automatic matching, default off. Closing cancels. On confirmation send retained rows with exclusion flag. Remove all cached rows whose purchase or inward name occurs anywhere among the removed names, append returned rows, refresh, uncheck and acknowledge.

**Conditions**

- There must be a complete pair to confirm.

**Refused when**

- With no pair stop and request linked rows.

**Evidence** [actions.js L20–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L20-L66) `<module>`; [actions.js L147–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L147-L181) `<module>`; [actions.js L267–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L267-L273) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-230"></a>

### I-REST-230 · Copy reported bill details

`state` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Keep complete pairs from an explicit selection or [I-REST-228](/kb/rules/i-rest-2/#i-rest-228). With no fields supplied ask which portal values to copy to books, initially selecting bill number and date. Closing cancels. Send pairs and chosen fields. Without returned data leave the table unchanged. Otherwise replace rows sharing returned inward names, append returned copies, refresh, uncheck and report fields and success count out of attempted pairs.

**Conditions**

- Only pairs with both document names can be sent.

**Refused when**

- No complete pair prompts for matches.
- An empty confirmed selection prompts for a field.

**Evidence** [actions.js L4–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L4-L4) `<module>`; [actions.js L68–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L68-L145) `<module>`; [actions.js L267–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L267-L273) `<module>`

---

<a id="i-rest-231"></a>

### I-REST-231 · Choose missing reconciliation document

`defaulting` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence medium

Show search fields only when a tool identifies a missing type. Default to that type, locked for a single option, and current supplier registration. Query on initialization and type, date range, registration or matched-scope edits when a type exists. Pass purchase type and leave absent endpoints unspecified. Show returned choices and effective scope and dates, including empty results. Changing selection enables linking only for a nonempty value and replaces the inward name for GST Inward Supply or purchase name otherwise, then reloads both documents.

**Conditions**

- The tool supplies its missing type and options.

**Open questions**

- What time window does each external tool apply to omitted dates?

**Evidence** [tabs.js L388–483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L388-L483) `<module>`; [tabs.js L540–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L540-L553) `<module>`; [tabs.js L312–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L312-L330) `<module>`

---

<a id="i-rest-232"></a>

### I-REST-232 · Compare paired documents for copy

`validation` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Convert defined reverse-charge values to affirmative or negative by truthiness. With both names show server tax and taxable differences in system currency, treating only strict numeric zero as success. For compared fields use equality after numeric conversion to two places by [I-REST-202](/kb/rules/i-rest-2/#i-rest-202) if either side is numeric and loose equality otherwise. Offer copy only for marked mismatches with a truthy reported value and an available copy action. Start with empty selection, allow selecting all eligible fields and return selected bill number then date.

**Conditions**

- Hide copy without candidates and disable it without selection. Reload comparison after copy. Other custom actions close the dialog.

**Refused when**

- Differences highlight disputed values and indicate disagreement without blocking linking.

**Evidence** [tabs.js L283–331](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L283-L331) `<module>`; [tabs.js L485–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L485-L509) `<module>`; [tabs.js L560–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L560-L661) `<module>`; [actions.js L4–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L4-L4) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-233"></a>

### I-REST-233 · Link one reconciliation pair

`state` · trigger `client` · applies to Purchase Reconciliation Tool, Invoice Management System · India-specific · confidence high

Only from invoice detail send purchase name, inward name and link type. Remove cached rows matching either respective identifier, append returned rows and refresh. By default clear checks and report success. Suppressing the alert also skips clearing checks.

**Conditions**

- Other tabs return without a server call.

**Evidence** [actions.js L183–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L183-L206) `<module>`; [actions.js L267–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L267-L273) `<module>`

---

<a id="i-rest-234"></a>

### I-REST-234 · Prepare purchase from portal-only row

`defaulting` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Only for a supplier-only entry in 2A/2B find a company address by matching company GSTIN and own-address flag. Open a new purchase and set changed fields only, including company, bill number and date, supplier and that address as both shipping and billing. Reverse charge is true for Yes or numeric 1. Only Credit Note sets return mode. Retain a temporary comparison record with bill and company values, inward identity, both registrations, supply place, source document and signed amounts.

**Conditions**

- Skip all other match statuses.

**Formula**

Multiply central, state, integrated tax, cess and taxable value by −1 for credit notes and +1 otherwise.

**Evidence** [actions.js L208–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L208-L265) `<module>`

---

<a id="i-rest-235"></a>

### I-REST-235 · Display reconciliation state across statuses

`state` · trigger `client` · applies to ISD Recipient Invoice, Purchase Invoice · India-specific · confidence high

Skip the status description only when reconciliation status is absent. The negated document status is a Boolean and can never strictly equal numeric 1. Show reconciled green, unreconciled red, ignored or inapplicable grey and found matches yellow. On recipient invoices attach to the distribution reference if present and otherwise to the external number.

**Conditions**

- A caller supplies the target field. Draft and cancelled forms can also receive the indicator.

**Evidence** [utils.js L518–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L518-L535) `<module>`; [isd_recipient_invoice.js L16–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L16-L26) `<module>`

---

<a id="i-rest-236"></a>

### I-REST-236 · List company tax accounts

`defaulting` · trigger `client` · applies to GST transactions · India-specific · confidence high

Without a company the browser returns without a request. Otherwise scan cached GST Settings account rows for that company and append each populated GST head in field order, retaining duplicates. There is no server permission check here. Return an empty list on a falsy response.

**Conditions**

- The account selector requests choices.

**Refused when**

- A direct call without company fails with a request to select one.

**Evidence** [utils.js L195–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L195-L205) `<module>`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`; [__init__.py L13–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L13-L23) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-237"></a>

### I-REST-237 · Refresh movement address descriptions

`automation` · trigger `client` · applies to Stock Entry, Asset Movement · India-specific · confidence high

On changes to billing or shipping address at origin or destination request the ERP address display for that address and its corresponding display field. Other fields receive no handler from this helper.

**Conditions**

- The document type registers address display events.

**Evidence** [utils.js L732–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L732-L746) `<module>`

---

<a id="i-rest-238"></a>

### I-REST-238 · Resolve confirmation and cancellation actions

`state` · trigger `client` · applies to GST forms · India-specific · confidence high

A warning resolves when hidden and authorizes continuation only on affirmative confirmation. Declining or closing resolves false. The cancellation banner invokes its supplied callback only when clicked and suppresses ordinary link navigation.

**Conditions**

- The caller requests a warning or cancellation headline.

**Evidence** [utils.js L644–664](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L644-L664) `<module>`

---

<a id="i-rest-239"></a>

### I-REST-239 · Deliver exported file data

`integration` · trigger `client` · applies to GST return exports · India-specific · confidence high

For a filename ending in lowercase .json send the supplied content as UTF-8 JSON. Otherwise use a generic binary stream. Start a local download with the supplied filename and defer revoking the temporary object URL and removing the link until the next timer.

**Conditions**

- The caller supplies file content and filename.

**Evidence** [utils.js L556–580](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L556-L580) `<module>`

---

<a id="i-rest-240"></a>

### I-REST-240 · Authorize account credentials and verification session

`permission` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

All local session and secret operations require account page access. Combine page role assignments with custom allowed roles. Allow any overlap with user roles or unrestricted access for an empty list. The shipped page specifies System Manager. Read the decrypted GST Settings secret without raising on absence. Saving a truthy secret encrypts it, writes a mask of 8 through 16 asterisks, clears global verification session and dismisses API promotion. A falsy secret removes encrypted and visible values.

**Conditions**

- The account client requests session or secret storage or retrieval.

**Steps**

1. Store a falsy session as null, preserve a string and serialize other data as JSON in the global `ic_auth_session` value. Decode a present value on fetch.
2. The silent browser adapter substitutes null on error or missing message.

**Refused when**

- Missing page permission denies the server request with an access error.

**Porting notes**

- Global session storage is shared. The client session setter starts the request without returning its promise.

**Evidence** [AuthService.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L1-L9) `<module>`; [AuthService.js L32–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance_account/services/AuthService.js#L32-L57) `<module>`; [__init__.py L13–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L13-L77) `<module>`; [__init__.py L1634–1645](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1634-L1645) `has_permission_of_page`; [page.py L225–240](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/page/page.py#L225-L240) `Page.is_permitted`; [india_compliance_account.json L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/india_compliance_account.json#L10-L18) `<module>`

---
