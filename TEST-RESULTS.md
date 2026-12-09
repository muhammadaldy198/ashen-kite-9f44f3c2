# Test results

Run on 2026-12-09 at about 07:43 UTC, Python 3, from `/data/home/mf-solcall-20261209`.

## Clean run

```
$ rm -f /output/entry.txt && echo "ls -A /output: [$(ls -A /output)]"
ls -A /output: []
$ python3 main.py && cat /output/entry.txt
Next-24h SOL low: $57.93. From $60.19 spot, a repeat of Dec 7's $2.26 open-to-low flush cracks Dec 8's $58.54 wick. Short the bounce; it fails.
$ wc -c /output/entry.txt
143 /output/entry.txt
$ sha256sum /output/entry.txt
f7da6803c7786cdd5ad5712157cd459c00d64101521042cd511bc48c6d800c6c  /output/entry.txt
```

143 bytes (ASCII only, so 143 characters), inside the 1–180 limit. No trailing newline.

## Unit tests

```
$ python3 -m unittest -v test_main.py
test_forward_call_below_spot ... ok
test_length_and_single_line ... ok
test_no_network_imports ... ok
test_one_exact_price_no_range ... ok
----------------------------------------------------------------------
Ran 5 tests in 0.079s

OK
```

`test_forward_call_below_spot` checks that the line leads with "Next-24h SOL low: $X.XX.",
that X is below the $60.19 spot and below the already-printed $58.54 Dec 8 low, and that
X equals $60.19 − $2.26.

## Rationale source (public Coinbase Exchange SOL-USD daily candles)

- Spot $60.19 at 07:40 UTC (re-checked $60.245 at 07:42 UTC).
- Dec 7: open $61.15, low $58.89, so the open-to-low drop was $2.26.
- Dec 8: low $58.54 at the 15:00 UTC hourly candle.
- $60.19 − $2.26 = $57.93.

## Revision history

- Draft 1 (139 bytes): "SOL low: $58.54. Yesterday's 15:00 UTC wick is the floor; ..."
  Relative date and a wrong count of higher lows.
- Draft 2 (145 bytes): "SOL low: $58.54. Dec 8's 15:00 UTC wick is the floor; ... Buy it, it holds."
  Rejected in review: it named a low that had already printed, not a future 24-hour low.
- Final (143 bytes): forward call of $57.93, below spot, derived from a measured recent move.
