# Validation

Complete test_results.csv and add five manual source spot checks with source row, calculation, expected and actual. Record all issues in outputs/quality_log.csv.

T1 — Only 2025 dates and unique recall IDs in base.

T2 — Bridge keys unique; missing tags explicitly Unknown.

T3 — Tag counts distinct recall ID and ≤ overall count individually.

T4 — Monthly unique recall totals reconcile; five source checks.

T5 — No hazard occurrence rate, casualty statistics or risk ranking without exposure denominator.
