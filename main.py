"""The funniest thing your washing machine would say.

Writes one short first-person line in the machine's voice to
/output/entry.txt: an indignant drum that over-sudsed for an hour
because its owner poured in half the bottle, then got blamed for
the spin cycle anyway. Stdlib only, no network, no randomness,
deterministic: the same bytes on every run.
"""

import os

LINE = (
    "You poured in half the bottle, I foamed at the mouth for an hour, "
    "and you still blamed the spin cycle."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)
MAX_CHARS = 280


def main() -> None:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1 to 280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch after writing entry.txt")


if __name__ == "__main__":
    main()
