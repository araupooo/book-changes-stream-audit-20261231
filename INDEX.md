# Claim-to-Evidence Index

| Claim | Source | Case | Log line |
|---|---|---|---|
| Aggregation | xrpl.org book_changes | aggregate_pairs, volume_sum | logs/run.log lines 1,5 |
| OHLC validity | REPORT.md | ohlc_valid, malformed_rejected | lines 2-3 |
| Duplicate ledger | REPORT.md | duplicate_ledger_detected | line 4 |

ALL_CHECKS_PASSED line 6. Reproduce python3 check_book_changes.py
