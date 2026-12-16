# Remote Lunch

A deterministic Python 3.13 (stdlib-only) entry that writes one one-line excuse for missing a 9 AM call.

## How it works

`main.py` defines a single constant excuse and writes it to `OUT_DIR/entry.txt` (defaults to `/output/entry.txt`) as UTF-8 text. No randomness, no network, no external dependencies.

## Run

```bash
OUT_DIR=./out python3 main.py
```

## License

MIT License. See `LICENSE` if present; otherwise this project is provided under the MIT license.
