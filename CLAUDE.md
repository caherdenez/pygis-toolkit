# pygis-toolkit

## Purpose

This repository is a generic GIS validation library. Its public workflow is
raw geospatial file -> reader -> GeoDataFrame -> validations -> Report.

## Architecture

- `readers/` converts supported files into `GeoDataFrame` instances and wraps
  backend failures in package-specific exceptions.
- `validation/` contains independent checks. Every check returns
  `ValidationResult`, the shared contract for report aggregation.
- `crs.py` detects CRS metadata and performs explicit reprojection.
- `report.py` aggregates results and provides dictionary, JSON, and text output.
- `pipeline.py` dispatches readers and checks. `run_pipeline` is the primary
  public API.

## Invariants

- Readers preserve source attributes and provide contextual errors.
- Tabular point data is interpreted as WGS84.
- Validation issues identify the source row index and include a description.
- Coordinate ranges are evaluated in WGS84; projected input is transformed on
  a temporary copy for that check.
- Validation does not mutate the source GeoDataFrame.
- Demo data must remain synthetic.

## Do Not Add

- Domain-specific logistics business rules.
- Database loading or persistence.
- Geocoding, routing, or optimization logic.
- Support for additional formats without an explicit scope decision.

## Commands

- Install: `uv sync --all-extras --dev`
- Test: `uv run pytest`
- Demo: `uv run examples/run_pipeline.py`

## Known Gaps

- PostGIS integration is deferred to a future version.
- KML, GeoPackage, and other formats are not supported.
- Batch reprojection is not automated.
