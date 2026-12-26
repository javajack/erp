# I-EINV-EWB audit 3

Audited 26 December 2026 against sources/india-compliance (read only, nothing executed).

## Counts

Rules sampled: 30.

| Verdict | Count |
| --- | --- |
| faithful | 26 |
| incomplete | 3 |
| inaccurate | 1 |
| wrong-citation | 0 |

| Severity | Count |
| --- | --- |
| high | 0 |
| medium | 0 |
| low | 4 |
| none | 26 |

Dispositions sampled: 0 (the input list is empty).

Functions checked: 4. One minor uncaptured behaviour (fetch_transporter_id_status); none in the other three. The "behaviours found" figures are my own grouping of each function and are approximate as a measure.

## High-severity findings

None.

## Low-severity findings

- I-EINV-EWB-099 (inaccurate): reports a defect in the duplicate account type message that the code does not have. The company name is passed to its own placeholder (gst_settings.py 238-241).
- I-EINV-EWB-233, 042, 006 (incomplete): each omits something inside its own cited lines that another rule of the package states (243, 043, 007 respectively).

## Patterns

- Three of the four findings are citation ranges wider than the statement: the extra lines carry behaviour that the author placed in a neighbouring rule.
- The one factual error is a claimed code quirk in an error message. Other "the code does X wrongly" claims in the package are worth re-reading against the source; this sample does not show how common the problem is.
- Some trigger fields say "called-by:" followed by the function the rule itself describes (for example 295). I read this as an entry-point convention and did not count it against a verdict.

## Limits

- Judged by reading code only; no tests were run.
- Rules referred to by id inside a sampled rule (for example "I-EINV-EWB-231") were consulted only where needed to judge the sampled text, not audited.
