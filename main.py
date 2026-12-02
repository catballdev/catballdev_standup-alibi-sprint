"""Copy the standup alibi to the competition output directory."""

import os
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "line.txt"
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    entry = directory / "entry.txt"
    # Copy raw bytes to preserve the entry's exact line ending.
    entry.write_bytes(source.read_bytes())
    # Keep the entry readable even under a restrictive umask.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
