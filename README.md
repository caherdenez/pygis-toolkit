# pygis-toolkit

`pygis-toolkit` is an installable Python library for turning raw geospatial
files into validated GeoPandas data and concise validation reports. It is a
portfolio project focused on practical GIS automation with a small, reusable
public API.

## Installation

Install from GitHub while the package is not yet published to PyPI:

```bash
uv add git+https://github.com/caherdenez/pygis-toolkit
```

After a PyPI release, use `uv add pygis-toolkit`.

## Quick Start

```python
from pygis_toolkit import run_pipeline

report = run_pipeline("locations.csv")
print(report.summary())
```

`run_pipeline` detects CSV, XLSX, Shapefile, and GeoJSON inputs by extension.
CSV and Excel files use `lat` and `lon` columns by default. Reports are also
available as dictionaries or JSON through `report.to_dict()` and
`report.to_json()`.

Individual readers and checks can be imported when a custom workflow needs
more control:

```python
from pygis_toolkit.readers import read_points
from pygis_toolkit.validation.duplicates import check_duplicates

locations = read_points("locations.xlsx", lat_col="latitude", lon_col="longitude")
duplicates = check_duplicates(locations, tolerance=0.0001)
```

## Scope

Version 1 includes:

- CSV and XLSX point tables with latitude and longitude columns
- Shapefile and GeoJSON readers
- Geometry validity, coordinate range, and duplicate checks
- CRS detection and explicit reprojection helpers
- Dictionary, JSON, and human-readable reports

Version 1 intentionally does not include:

- PostGIS loading
- Automatic batch reprojection
- Geocoding or routing logic
- KML, GeoPackage, or other input formats

## Demo

Run the complete pipeline against synthetic logistics locations:

```bash
uv run examples/run_pipeline.py
```

The example data is entirely synthetic and contains intentional coordinate and
duplicate errors so the validation output demonstrates failed checks.

## Development

```bash
uv sync --all-extras --dev
uv run pytest
```

## License

MIT
