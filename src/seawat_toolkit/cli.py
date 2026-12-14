"""Command line: seawat-toe CASE_FOLDER [--time DAYS]"""
from __future__ import annotations
import argparse
from pathlib import Path
from .ucn import read_ucn, toe_length

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Measure the saltwater toe in a SEAWAT case")
    p.add_argument("case", help="Case folder containing MT3D001.UCN, or a UCN file")
    p.add_argument("--time", type=float, default=None, help="Saved time (days); default last")
    p.add_argument("--threshold", type=float, default=18.0, help="Isochlor threshold (g/L)")
    args = p.parse_args(argv)
    path = Path(args.case)
    ucn = path if path.is_file() else path / "MT3D001.UCN"
    records = read_ucn(ucn)
    t = args.time if args.time in records else max(records)
    print(f"t = {t:g} days   L = {toe_length(records[t], threshold=args.threshold):.2f} m")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
