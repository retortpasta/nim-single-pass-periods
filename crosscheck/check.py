"""Check the published periods by an independent unordered-matching algorithm."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import zlib


def main():
    here = Path(__file__).resolve().parent
    data = json.loads((here.parent / "data" / "rows.json").read_text())
    fields = ("a", "onset", "period", "sorted_onset", "sorted_period")
    table = "".join(" ".join(str(row[k]) for k in fields) + "\n" for row in data["rows"])
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp) / "check-matching"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O2", "-Wall",
                        "-Wextra", "-Wpedantic", str(here / "check.cpp"), "-o", str(binary)],
                       check=True)
        independently_derived = Path(temp) / "offsets.bin"
        subprocess.run([str(binary), str(independently_derived)], input=table, text=True, check=True)
        packed = zlib.decompress((here.parent / "data" / "offsets.zlib").read_bytes())
        if independently_derived.read_bytes() != packed:
            raise ValueError("the published displacement table differs from the independent pairs")
        offset = 0
        for row in data["rows"]:
            if row["byte_offset"] != offset:
                raise ValueError("incorrect displacement index")
            offset += row["onset"] + row["period"]
        print(f"All {len(packed):,} displacement bytes independently reproduced.")


if __name__ == "__main__":
    main()
