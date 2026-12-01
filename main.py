"""Housecat one-line apology (make.fun rebuild r2).

Writes the entry line to /output/entry.txt. Deterministic, stdlib only.
Gate: the line must be one single sentence of 1-200 UTF-8 chars.
"""

import os

LINE = "Apologies \u2014 the mouse hid behind the coffee mug; the keyboard took the hit."


def main():
    text = LINE
    if text != text.strip():
        raise SystemExit("gate failed: entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if not (1 <= len(text.encode("utf-8")) <= 200):
        raise SystemExit("gate failed: entry must be 1-200 UTF-8 chars")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        raise SystemExit("gate failed: written file does not match the entry line")
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
