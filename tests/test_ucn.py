import struct
import numpy as np
from seawat_toolkit import parse_case_name, read_ucn, toe_length

def write_ucn(path, field, time=1000.0):
    nlay, ncol = field.shape
    with open(path, "wb") as fh:
        for layer in range(1, nlay + 1):
            header = bytearray(44)
            struct.pack_into("<f", header, 12, time)
            struct.pack_into("<i", header, 32, ncol)
            struct.pack_into("<i", header, 40, layer)
            fh.write(header)
            fh.write(field[layer - 1].astype("<f4").tobytes())

def test_read_and_toe(tmp_path):
    field = np.zeros((3, 400), dtype=np.float32)
    field[-1, 250:] = 36.0
    ucn = tmp_path / "MT3D001.UCN"
    write_ucn(ucn, field)
    records = read_ucn(ucn)
    assert records[1000.0].shape == (3, 400)
    # 18 g/L crossing halfway between centres 249.5 and 250.5 -> L = 50 m
    assert abs(toe_length(records[1000.0]) - 50.0) < 0.01

def test_held_at_barrier():
    field = np.zeros((2, 400))
    field[-1, 275] = -1e30
    field[-1, 276:] = 36.0
    assert toe_length(field) == 24.0

def test_parse_case_name():
    p = parse_case_name("W60_X0_D40_X25")
    assert p["wall_depth_pct"] == 60 and p["dam_height_pct"] == 40 and p["dam_x_m"] == 25
    p = parse_case_name("NW_LR100_K4")
    assert p["reclamation_m"] == 100 and p["fill_k_code"] == 4
