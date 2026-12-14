"""Deliver the finished picture once a small sanity gate approves it.

The artwork itself is prepared ahead of time and stored next to this
script.  Before anything is handed over, the gate confirms the file is
present, sits inside the allowed weight range, really carries PNG
markings, and reports the square dimensions the brief calls for.  Only
then is a copy placed in the output folder for collection.
"""

import shutil
import struct
from pathlib import Path

SIDE_PIXELS = 1024
HEAVIEST_ALLOWED = 1048576
PNG_OPENING = b"\x89PNG\r\n\x1a\n"
HEADER_BYTES = 24


def halt(reason):
    """Stop the run with a plain explanation of what went wrong."""
    raise SystemExit("artwork gate refused the file: " + reason)


def examine(candidate):
    """Check the candidate picture and hand back its measured facts."""
    if not candidate.is_file():
        halt("no picture was found beside this script")
    weight = candidate.stat().st_size
    if weight < 1:
        halt("the picture is empty")
    if weight > HEAVIEST_ALLOWED:
        halt("the picture weighs %d bytes, above the ceiling" % weight)
    with candidate.open("rb") as stream:
        opening = stream.read(HEADER_BYTES)
    if len(opening) < HEADER_BYTES:
        halt("the file ends before its opening block is complete")
    if opening[:8] != PNG_OPENING:
        halt("the opening bytes do not identify a PNG")
    if opening[12:16] != b"IHDR":
        halt("the first chunk is not the image header chunk")
    across, down = struct.unpack(">II", opening[16:24])
    if across != SIDE_PIXELS or down != SIDE_PIXELS:
        halt("dimensions read %dx%d instead of a 1024 square" % (across, down))
    return weight, across, down


def main():
    """Run the gate, then place the approved picture in /output."""
    home = Path(__file__).resolve().parent
    source = home / "entry.png"
    weight, across, down = examine(source)
    landing = Path("/output")
    landing.mkdir(parents=True, exist_ok=True)
    target = landing / "entry.png"
    shutil.copyfile(source, target)
    print(
        "ready: %s now holds the approved picture, %s bytes at %d by %d pixels"
        % (target, format(weight, ","), across, down)
    )


if __name__ == "__main__":
    main()
