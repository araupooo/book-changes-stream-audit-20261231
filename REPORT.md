# book_changes Stream Audit

Primary sources https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/path-order-book-methods/book_changes and book_offers.

book_changes reports per-ledger order book changes by currency_pair with volume_a/volume_b and high/low/open/close rates. Consumers must validate OHLC consistency (low<=open,close<=high), non-negative volumes, deduplicate by ledger_index, and not treat aggregated changes as individual offers.

Cases aggregate_pairs, ohlc_valid, malformed_rejected, duplicate_ledger_detected, volume_sum. Synthetic, no live stream. Reproduce python3 check_book_changes.py
