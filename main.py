#!/usr/bin/env python3
"""Excuse second contingency, cold-written in session."""
import os

LISTING = """ExcuseMe Proof writes your late message from the real delay, attaches the live transit alert, and moves your first meeting before anyone asks. One tap sends proof, not promises.
- Live route delay matched to your commute
- Timestamped alert screenshot attached
- Calendar shift suggested with the message
- Believability score on every draft
Download ExcuseMe Proof and arrive late, receipts attached."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LISTING)


if __name__ == "__main__":
    main()
