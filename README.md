# SEAWAT Coastal Toolkit

Small, dependency-light tools for working with [SEAWAT](https://www.usgs.gov/software/seawat)
seawater-intrusion model results in coastal aquifers: read binary concentration
(UCN) output, measure the saltwater toe, parse barrier case names, and plot
salinity sections in a consistent publication style.

Built from a research workflow studying cut-off walls, subsurface dams and land
reclamation against seawater intrusion, where hundreds of cases must be measured
the same way every time. The toe rule is explicit and reproducible: bottom layer,
18 g/L isochlor (50% seawater), linear interpolation between cell centres, and a
defined result when the wedge is held at a barrier face.

## Install

```bash
pip install -e ".[plot]"
```

## Use

```bash
seawat-toe path/to/case_folder
# t = 1000 days   L = 25.00 m
```

```python
from seawat_toolkit import read_ucn, toe_length, parse_case_name

records = read_ucn("case/MT3D001.UCN")
print(toe_length(records[max(records)]))
print(parse_case_name("W60_X0_D40_X25"))
```

## What it does not do

It does not run SEAWAT and does not change model files. It only reads results,
so measurements are traceable to the saved output.

## Development

```bash
pip install -e ".[test]"
pytest
```

## License

MIT. See [LICENSE](LICENSE).
