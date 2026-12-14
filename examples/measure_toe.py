"""Example: measure the toe in a finished SEAWAT case folder."""
import sys
from seawat_toolkit import read_ucn, toe_length

records = read_ucn(f"{sys.argv[1]}/MT3D001.UCN")
for t in sorted(records):
    print(f"{t:8.0f} d   L = {toe_length(records[t]):7.2f} m")
