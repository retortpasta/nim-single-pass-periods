"""Verify the additive periods of the losing partners in three-heap Nim with a pass."""

import argparse
import json
import zlib
from functools import lru_cache
from pathlib import Path

MAX_HEAP = 38
BOUNDARY = 261_359
SHIFT = 230_400
DATA = Path(__file__).resolve().parent / "data"


def compute_row(a, lower, radius):
    """Return signed-byte displacements and the two complete normalized histories.

    At column b, bit i denotes the prospective partner b-radius+i. Lower-row
    entries at this column are collected in lower[b]; each completed row adds
    one bit there. History holds positions already used in the current row.
    """
    # The virtual negative positions are forbidden; real positions start at 0.
    history = (1 << radius) - 1
    row = bytearray(len(lower))
    at_boundary = None
    for b, lower_forbidden in enumerate(lower):
        if b == BOUNDARY:
            at_boundary = history
        blocked = history | lower_forbidden
        if a or b:
            blocked |= 1 << (radius + (a ^ b) - b)
        first_free = (~blocked) & (blocked + 1)
        displacement = first_free.bit_length() - 1 - radius
        if abs(displacement) > a + 1:
            raise ValueError(f"Displacement outside the game bound at ({a}, {b})")
        row[b] = displacement & 255
        lower[b] |= first_free
        updated = history | first_free
        if not updated & 1:
            raise ValueError(f"Unfilled value would leave the mex window at ({a}, {b})")
        history = updated >> 1
    return bytes(row), at_boundary, history


def period_and_onset(row, start_domain):
    """Find the shortest cyclic period and the last mismatch before the tail."""
    block = row[BOUNDARY:BOUNDARY + SHIFT]
    period = (block + block).find(block, 1)
    if period < 1:
        raise ValueError("The shift block does not close")
    for b in range(BOUNDARY - 1, start_domain - 1, -1):
        if row[b] != row[b + period]:
            return period, b + 1
    return period, start_domain


def regenerate():
    if SHIFT % (1 << MAX_HEAP.bit_length()):
        raise ValueError("Shift must preserve all heap bits used by XOR")
    radius = MAX_HEAP + 1
    lower = [0] * (BOUNDARY + SHIFT)
    # For the sorted (a <= b <= c) view, all negative displacements denote a blank.
    sorted_symbols = bytes(i if i < 128 else 255 for i in range(256))
    metadata, packed = [], bytearray()
    for a in range(MAX_HEAP + 1):
        row, earlier, later = compute_row(a, lower, radius)
        if earlier is None or earlier != later:
            raise ValueError(f"Translated history identity failed for row {a}")
        period, onset = period_and_onset(row, 0)
        sorted_period, sorted_onset = period_and_onset(row.translate(sorted_symbols), a)
        metadata.append({
            "a": a, "onset": onset, "period": period,
            "sorted_onset": sorted_onset, "sorted_period": sorted_period,
            "byte_offset": len(packed),
        })
        packed.extend(row[:onset + period])
    return {"boundary": BOUNDARY, "shift": SHIFT, "rows": metadata}, bytes(packed)


@lru_cache(maxsize=1)
def stored_data():
    metadata = json.loads((DATA / "rows.json").read_text(encoding="utf-8"))
    offsets = zlib.decompress((DATA / "offsets.zlib").read_bytes())
    return metadata, offsets


def partner(a, b):
    """Unique losing third heap for 0 <= a <= 38 and any b >= 0, pass available."""
    if not 0 <= a <= MAX_HEAP or b < 0:
        raise ValueError(f"Require 0 <= a <= {MAX_HEAP} and b >= 0")
    metadata, offsets = stored_data()
    row = metadata["rows"][a]
    onset = row["onset"]
    index = b if b < onset else onset + (b - onset) % row["period"]
    value = offsets[row["byte_offset"] + index]
    return b + (value if value < 128 else value - 256)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partner", type=int, nargs=2, metavar=("A", "B"),
                        help="look up a losing third heap instead of verifying")
    args = parser.parse_args()
    if args.partner is not None:
        try:
            print(partner(*args.partner))
        except ValueError as exc:
            parser.error(str(exc))
        return
    expected, offsets = regenerate()
    stored, stored_offsets = stored_data()
    if stored != expected or offsets != stored_offsets:
        raise ValueError("Recomputed period, onset or displacement data do not match")
    print(f"Verified {len(expected['rows'])} full histories at B={BOUNDARY} and B+Q={BOUNDARY + SHIFT}.")
    print(f"Verified all {len(offsets):,} signed displacements in the lookup table.")
    print("fixed heap   onset   period   sorted onset   sorted period")
    for row in expected["rows"]:
        print(f"{row['a']:10d} {row['onset']:7d} {row['period']:8d}"
              f" {row['sorted_onset']:14d} {row['sorted_period']:15d}")


if __name__ == "__main__":
    main()
