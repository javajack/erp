# Sweep audit A (SEC1, SEC2, SEC3), 27 December 2026

## Counts

- Records sampled: 53 of 191 (every 4th from the 2nd, plus every "kept"; 9 are "kept").
- ok: 51. Problems: 2 (LEVEL WORDING 1, MATCHES 1). Both fixed.
- Per-record verdicts: sweep-audit-A.jsonl.

## Problems in the sample

1. SWEEP-SEC2-22, LEVEL WORDING. Education edge case 3 called the check "a warning". Now "a check at level warn"; record line corrected too.
2. SWEEP-SEC3-30, MATCHES. Manufacturing SEC-MFG-R-012 did not show the statutory condition the record promises. Added.

## Found outside the sample, fixed

1. Hotels SEC-HTL-R-052 (tag SEC1-5): "A composition lodge must be issued a bill of supply" reversed who issues the bill. Now "For a composition lodge the system must issue a bill of supply".
2. Hotels SEC-HTL-R-020 (tag SEC1-27): a statement of when a status change takes effect had become only a default. The statement is restored; another date stays a warn check that says the law does not provide for it.
3. Pharmacy edge case 11 (tag SEC2-40): "Do not add ... without a document" contradicted the next sentence. Reworded.
4. Travel SEC-TRV-R-019 (tag SEC2-60): "also a warning" now "also a check at level warn".

## Could not settle (owner to decide)

1. SWEEP-SEC2-47 (restaurants): a payout statement that does not add up is not loaded. This follows rule 4 of the external sub-ledger contract, which is not one of the five firm points. Ecommerce SEC-ECM-R-007 lets a user post a settlement that does not add up, with the difference on unassigned postings. The two should probably match. Left as written.
2. SWEEP-SEC1-50 (societies): kept as an access right. "Authorised signatories for the amount" could also be read as an approval the product requires (case f).

## Coverage

- The diff against 5351d26 of all 15 sector pages was read in full, as a word diff with one line of context. The pages themselves were not read in full.
- A count of claim ids, rupee amounts, percentages and years before and after showed no change. SEC-TEX-R-028 newly cites gst.jobwork.residual_rate, which the page's rate table already had.
- check_page.py returns OK for the five pages edited.
