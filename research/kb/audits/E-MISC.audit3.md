# E-MISC audit 3

## Rules (30 sampled)

| Verdict | Count |
|---|---|
| faithful | 25 |
| incomplete | 5 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 2 (E-MISC-416, E-MISC-553) |
| low | 3 (E-MISC-393, E-MISC-606, E-MISC-607) |
| none | 25 |

## Dispositions

None were sampled.

## Functions (4 listed)

Two have no uncaptured behaviour (transaction_processing, new_bank_transaction). Two have one minor gap each: the booking verification saves the Appointment ignoring permissions, and the support home page is marked as not cached.

## High-severity findings

None.

## Pattern

All five errors are omissions; no rule stated something the code does not do. The usual gap is a guard or exclusion that narrows when a behaviour applies: a tax category skipped in a called helper (416), the return exception on a sign flip (553), report filters applied by a helper (393), a settings flag or single-occurrence option in client code (606, 607).
