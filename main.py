#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Deterministic, standard library only. The line was chosen by the
internal duel recorded in DUEL.md, where it had to beat the previous
entry by a clear margin before replacing it.
"""

from pathlib import Path

LINE = (
    "You chose the promotion, the flat with no sunbeam, and the man "
    "who calls me 'it.' I've forgiven the promotion."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} outside 1-199 gate"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    payload = (LINE + "\n").encode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically so a grader never observes a partial entry file.
    tmp = OUTPUT.with_suffix(".tmp")
    tmp.write_bytes(payload)
    tmp.replace(OUTPUT)
    assert OUTPUT.read_bytes() == payload, "round-trip mismatch"
    print(f"wrote {OUTPUT}: {len(LINE)} chars, one line, {len(payload)} bytes")


if __name__ == "__main__":
    main()
