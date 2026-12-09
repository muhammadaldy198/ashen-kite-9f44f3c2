# SOL 24h low call (make.fun program/v1)

Competition: *Prediction: Solana's Lowest Price in the Next 24 Hours*
(window 2026-12-08T14:10Z to 2026-12-09T14:10Z).

`python3 main.py` writes one UTF-8 line to `/output/entry.txt`. No network, inputs,
secrets, or dependencies. Output is a fixed string, so it is deterministic.

## Market data used (public, Coinbase Exchange SOL-USD, checked 2026-12-09 07:40 UTC)

- Spot: $60.19.
- Lowest hourly low since the window opened: $58.54 (Dec 8, 15:00 UTC candle).
- Dec 4 crash: $69.76 high to $52.10 low. Daily lows since: $52.97, $56.43, $58.89, $58.54, $58.85.

## Candidate lines considered

The call is for the low over the next 24 hours from 07:40 UTC Dec 9, below the $60.19 spot.

1. `Next-24h SOL low: $58.54. ...` A retest of the Dec 8 wick. Rejected: that level already
   printed, so it adds no forward information.
2. `Next-24h SOL low: $56.43. ...` A retest of the Dec 6 low. Rejected: it needs a $3.76 drop,
   bigger than any open-to-low move since Dec 5.
3. `Next-24h SOL low: $57.93. ...` Spot $60.19 minus Dec 7's $2.26 open-to-low drop
   ($61.15 to $58.89). It breaks the $58.54 wick, a concrete short-side call. **Chosen.**

## Final line

```
Next-24h SOL low: $57.93. From $60.19 spot, a repeat of Dec 7's $2.26 open-to-low flush cracks Dec 8's $58.54 wick. Short the bounce; it fails.
```

## Test

```
python3 -m unittest -v test_main.py
```
