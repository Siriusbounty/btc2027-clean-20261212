"""One honest, falsifiable call on Bitcoin and AI agents in 2027.

The weak point is not the cryptography; it is the human signer.
Stdlib only, no randomness, identical output on every run.
"""

from pathlib import Path

PREDICTION_2027 = (
    "By the end of 2027, the next nine-figure Bitcoin theft won't "
    "crack a key — an AI impersonating an executive will talk a human "
    "into signing the multisig transaction."
)


def publish_prediction() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PREDICTION_2027 + "\n", encoding="utf-8")
    print(PREDICTION_2027)


if __name__ == "__main__":
    publish_prediction()
