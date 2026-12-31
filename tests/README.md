# Tests

Run structural check with `python scripts/check_inputs.py` from repo root. It is not a substitute for analytical validation. Perform and record:

T1 — Only 2025 dates and unique recall IDs in base.

T2 — Bridge keys unique; missing tags explicitly Unknown.

T3 — Tag counts distinct recall ID and ≤ overall count individually.

T4 — Monthly unique recall totals reconcile; five source checks.

T5 — No hazard occurrence rate, casualty statistics or risk ranking without exposure denominator.

Record five independent source spot checks and document any discrepancy before submission.