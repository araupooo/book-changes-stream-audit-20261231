# Threat Model

| Threat | Mitigation | Case |
|---|---|---|
| Inconsistent OHLC | Validate ranges | ohlc_valid, malformed_rejected |
| Double counting | Dedupe ledger_index | duplicate_ledger_detected |
| Volume misaggregation | Pair aggregation checks | aggregate_pairs, volume_sum |
