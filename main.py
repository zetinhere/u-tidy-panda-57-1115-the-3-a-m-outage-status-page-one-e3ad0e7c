"""Write the 3 A.M. outage status line to /output/entry.txt."""

import os
from pathlib import Path

# Final: name production plainly, reassure on data, show the work in
# progress (tracing the fuse), promise a timed update, and land the smile
# on the one thing every nervous reader is doing -- rattling the door
# (refreshing) -- without coffee, pager, or pajama clichés.
LINE = (
    "3 a.m.: production's lights are out, data's locked up safe, "
    "we're tracing the fuse by flashlight. Update 3:20; "
    "no door-rattling needed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
