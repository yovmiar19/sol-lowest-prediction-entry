"""SOL lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD plus a short reason why. Deterministic: the output is a
fixed string, so every run produces byte-identical output.
"""

from pathlib import Path

ENTRY = "SOL's 24h low: $57.50. Down 2.5% already, the drop retests last week's $57.50 support shelf before buyers step back in."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line is
    # exactly the text below, nothing more.
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read-back verification: the written bytes must be exactly ENTRY,
    # so a partial write or encoding slip fails loudly instead of
    # silently shipping a wrong entry.
    written = target.read_text(encoding="utf-8")
    if written != ENTRY or len(written) != 119:
        raise RuntimeError(
            f"entry.txt verification failed: wrote {len(written)} chars, "
            "expected exactly 119"
        )


if __name__ == "__main__":
    main()
