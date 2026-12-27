# Sweep audit E4: SEC4 records not covered by audit B

Date: 27 December 2026. Records: the 31 named records in sweep-SEC4.jsonl.

## Counts

- Records sampled: 31
- ok: 25
- problem: 6 (firm point 1, case 1, law unchanged 3, matches 1)
- fixed: 6

## Problems

- SWEEP-SEC4-7 (firm points): Retail R-043 let a serial already sold and not returned be sold again at warn; that unit now counts once and the line goes through with the serial to be confirmed.
- SWEEP-SEC4-21 (case right): Month or part of a month is a statutory test, not a business rule; case h changed to c and the consequence added to brokers scenario 15.
- SWEEP-SEC4-25 (law unchanged): Retail R-007 dropped the legal limit at the rule and said only that the portal may not accept it (unsupported); now states the sixteen-character law (S-RET-014).
- SWEEP-SEC4-29 (law unchanged): Retail R-028 and wholesale R-023 showed the legal bar only as a default with no consequence; the check now states it (S-RET-023, S-WHL-003).
- SWEEP-SEC4-31 (matches): Salons R-019 did not say the same redemption is never counted twice, which the record promises for that page; added.
- SWEEP-SEC4-41 (law unchanged): Salons R-042 turned must into should without showing the issuer notice rule in the check; 24-hour notice added (S-MEM-026).

Record lines updated for SEC4-7, 21 and 25. Their rows in product/flexibility-register.md were updated to match; SEC4-21 moved from business rule to statutory check, so the register counts are now 170 statutory and 95 business rule.

## Outside the sample

No change needed. A script comparison of claim ids, rupee amounts, percentages, years and section, rule, form and table names on the five pages, old against new with decision tags removed, differs only by the citations added here (02-027, S-RET-014, S-RET-023, S-MEM-026, S-WHL-003). No hunk read altered a statement of law beyond the items above.

## Not settled

- modules/inventory and modules/point-of-sale [decision INV-1] mark any serial not on hand "not yet received", without separating a serial already sold and not returned. The retail pack now does. Not edited (outside this audit).
- SEC-MEM-R-021 lets a gift card be redeemed for cash at ask for a reason. The reviewer recalls, without checking, that the RBI closed system instrument does not permit cash withdrawal. The page and S-MEM-028 do not say so. Verify before relying on the rule.
- Wholesale R-010 and agri R-044 warn and show e-invoice pending but do not say, as retail R-013 does, that the bill is not yet a valid e-invoice. Accepted as written.

## Checks and coverage

check_page is OK on the five SEC4 pages (with their claims files) and on the flexibility register. The git diff from 5351d26 was read in full for all five pages (word diff, changed lines, no context lines). The pages themselves were not read in full; surrounding text was read or searched where a record needed it.
