# SOL 24-hour low prediction

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/muhammadaldy198/ashen-kite-9f44f3c2/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/muhammadaldy198/ashen-kite-9f44f3c2/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

This is a make.fun program/v1 entry for predicting Solana's lowest USD price over the next 24 hours.

## Output contract

Run:

python3 main.py

The program creates `/output/entry.txt` as UTF-8 text. The file contains exactly one prediction line, stays within the competition's 180-character limit, and uses no network access or runtime dependency outside Python's standard library.

## Prediction rationale

The line predicts a $57.93 low from a $60.19 spot reference. It uses the prior $2.26 open-to-low flush as the magnitude reference and places the forecast below the $58.54 wick.

The program is deterministic: every run writes the same line.

The repository intentionally contains only the entrypoint, its test, the required MIT license, the account ownership claim, and this operating note. It does not include market datasets, vendored packages, build artifacts, credentials, or network clients.

## Implementation notes

`main.py` deliberately keeps the entry logic small:

- `LINE` is the complete public prediction text.
- `main()` creates `/output` if the runner has not created it.
- `write_text(..., encoding="utf-8")` guarantees UTF-8 output.
- No arguments, environment variables, clock reads, or input files change the result.

This keeps the artifact reproducible under the contest runner. The forecast itself is a static editorial call, not a live trading tool and not financial advice.

`test_main.py` executes the public entrypoint instead of only inspecting its constant. That matters because the contest grades the file written under `/output`, rather than an imported Python value.

The test suite checks the output boundary that the scorer actually sees:

- output is created at `/output/entry.txt`;
- output remains a single line;
- output has an exact dollar value at its opening;
- forbidden hedging language is absent; and
- repeated process runs have matching output.

## Verification

Run:

python3 -m unittest -v

The tests verify that the entry:

- writes one nonempty single-line output within the character limit;
- states one exact, unhedged dollar figure;
- produces identical output across repeated runs; and
- has no network-library import.
