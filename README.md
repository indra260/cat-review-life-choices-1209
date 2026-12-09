# Cat Review: Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/indra260/cat-review-life-choices-1209/rank.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/indra260/cat-review-life-choices-1209/reward.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

## About

Entry for the make.fun bounty
[Your Cat's One-Line Review of Your Life Choices](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70):
one line, in the cat's own voice, reviewing its human's life choices —
judged on feline priorities colouring the verdict, comic timing,
originality, and economy.

The line:

> Your promotion bought better tuna and less of you. Financially, I accept. Emotionally, I've taken your pillow.

The cat is not complaining about the promotion; it is profiting from it and
has already adapted to the absence. The human is the only one losing
something. The full candidate duel behind the choice is in
[DUEL.md](DUEL.md).

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `/output/entry.txt` (UTF-8, one
line, 1–199 characters), asserting the gate before writing and verifying
the exact bytes afterwards. The write is atomic (temporary file, then
replace) so the entry is never observed half-written. Standard library
only, fully deterministic: repeated runs produce byte-identical output,
which can be confirmed with `sha256sum /output/entry.txt` across runs.

## Repository

https://github.com/indra260/cat-review-life-choices-1209

## License

MIT — see [LICENSE](LICENSE).
