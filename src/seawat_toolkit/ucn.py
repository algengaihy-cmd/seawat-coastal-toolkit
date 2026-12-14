"""Read SEAWAT/MT3DMS binary concentration (UCN) files and measure the saltwater toe.

The reader handles the standard unformatted record layout used by MT3D001.UCN:
a 44-byte header per layer record followed by float32 concentrations.
"""
from __future__ import annotations
import re
from pathlib import Path
import numpy as np

HEADER_BYTES = 44
INACTIVE = -1e29

def read_ucn(path: str | Path) -> dict[float, np.ndarray]:
    """Return {time: concentration array shaped (nlay, ncol)} from a UCN file."""
    data = Path(path).read_bytes()
    if len(data) < HEADER_BYTES:
        raise ValueError("UCN file too small to contain a record header")
    ncol = int(np.frombuffer(data, "<i4", 1, 32)[0])
    if ncol <= 0:
        raise ValueError(f"Invalid column count in UCN header: {ncol}")
    record = HEADER_BYTES + ncol * 4
    if len(data) % record:
        raise ValueError("UCN file size is not a whole number of records")
    out: dict[float, dict[int, np.ndarray]] = {}
    for i in range(len(data) // record):
        off = i * record
        t = round(float(np.frombuffer(data, "<f4", 1, off + 12)[0]), 3)
        layer = int(np.frombuffer(data, "<i4", 1, off + 40)[0])
        out.setdefault(t, {})[layer] = np.frombuffer(data, "<f4", ncol, off + HEADER_BYTES).copy()
    return {t: np.array([layers[k] for k in sorted(layers)]) for t, layers in out.items()}

def toe_length(field: np.ndarray, *, shoreline_x: float = 300.0, model_length: float = 400.0,
               threshold: float = 18.0) -> float:
    """Intrusion length L (m) landward of the shoreline at the threshold isochlor.

    Measured on the bottom layer, scanning inland to sea, linearly interpolated
    between cell centres. If the wedge is held at an inactive barrier column,
    L is the distance to that barrier's seaward face.
    """
    row = np.asarray(field, dtype=float)[-1]
    ncol = row.size
    dx = model_length / ncol
    centres = (np.arange(ncol) + 0.5) * dx
    above = np.where(row >= threshold)[0]
    if above.size == 0:
        return 0.0
    j = int(above[0])
    if j == 0:
        return float(shoreline_x)
    if row[j - 1] < INACTIVE:  # held at a barrier face
        return float(shoreline_x - j * dx)
    frac = (threshold - row[j - 1]) / (row[j] - row[j - 1])
    x = centres[j - 1] + frac * dx
    return float(shoreline_x - x)

def parse_case_name(name: str) -> dict:
    """Parse barrier/reclamation parameters from a case name.

    Examples: W60_X25 (60% cut-off wall, 25 m inland),
    D40_X25 (40% subsurface dam), NW_LR100_K4 (100 m reclamation).
    """
    result = {"wall_depth_pct": None, "wall_x_m": None, "dam_height_pct": None,
              "dam_x_m": None, "reclamation_m": 0, "fill_k_code": None}
    m = re.search(r"W(\d+)_X(\d+)", name)
    if m:
        result["wall_depth_pct"], result["wall_x_m"] = int(m.group(1)), int(m.group(2))
    m = re.search(r"(?:^|_)D(\d+)_X(\d+)", name)
    if m:
        result["dam_height_pct"], result["dam_x_m"] = int(m.group(1)), int(m.group(2))
    m = re.search(r"LR(\d+)_K(\d+)", name)
    if m:
        result["reclamation_m"], result["fill_k_code"] = int(m.group(1)), int(m.group(2))
    return result
