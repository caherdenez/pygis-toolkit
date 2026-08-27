"""Read GeoJSON files."""

from pathlib import Path

import geopandas as gpd

from pygis_toolkit.readers.exceptions import GeoJSONReadError


def read_geojson(path: str | Path) -> gpd.GeoDataFrame:
    """Read a GeoJSON file with a contextual error on failure."""
    source = Path(path)
    if source.suffix.lower() not in {".geojson", ".json"}:
        raise GeoJSONReadError(
            f"Expected a .geojson or .json file, got '{source.suffix}'"
        )
    if not source.is_file():
        raise GeoJSONReadError(f"GeoJSON file does not exist: '{source}'")

    try:
        return gpd.read_file(source)
    except Exception as exc:
        raise GeoJSONReadError(f"Could not read GeoJSON '{source}': {exc}") from exc
