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

> You chose the promotion, the flat with no sunbeam, and the man who calls me 'it.' I've forgiven the promotion.

The cat audits three choices at once — career, home, partner — by
feline standards: a flat with no sunbeam, a man who calls the cat
"it." Then it forgives exactly one choice. The laugh is the selective
pardon; the worry is everything left unpardoned. This revision
replaced the round-1 line only after beating it by the full 1.5-point
margin set for the polish wave (23.5 vs 22 of 25), at the same 110
characters. The full candidate duel behind the choice is in
[DUEL.md](DUEL.md).

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `/output/entry.txt` (UTF-8,
one line, 1–199 characters), asserting the gate before writing and
verifying the exact bytes afterwards. The write is atomic (temporary
file, then replace) so the entry is never observed half-written.
Standard library only, fully deterministic: repeated runs produce
byte-identical output, which can be confirmed with
`sha256sum /output/entry.txt` across runs.

## Repository

https://github.com/indra260/cat-review-life-choices-1209

## License

MIT — see [LICENSE](LICENSE).
