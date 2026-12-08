#!/usr/bin/env python3
"""BTC Tomorrow price call entry.

Deterministic, stdlib only, no network. Writes the one-sentence
prediction to /output/entry.txt and prints it to stdout.
"""

import os

ENTRY = "Bitcoin will close tomorrow at $48,200 as the rebound from the $40,832 low extends higher, invalidated if BTC breaks back below $45,000."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Verify the bytes on disk are exactly the entry before printing.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
