import geopandas as gpd
import pytest
from shapely.geometry import Point

from pygis_toolkit.crs import detect_crs, reproject


def test_detect_crs() -> None:
    gdf = gpd.GeoDataFrame(geometry=[Point(0, 0)], crs="EPSG:4326")

    assert detect_crs(gdf).to_epsg() == 4326


def test_detect_crs_warns_when_unknown() -> None:
    gdf = gpd.GeoDataFrame(geometry=[Point(0, 0)])

    with pytest.warns(UserWarning, match="no CRS"):
        assert detect_crs(gdf) is None


def test_reproject_changes_crs_without_mutating_source() -> None:
    source = gpd.GeoDataFrame(geometry=[Point(-74, 4)], crs="EPSG:4326")

    result = reproject(source, 3857)

    assert result.crs.to_epsg() == 3857
    assert source.crs.to_epsg() == 4326


def test_reproject_rejects_unknown_source_crs() -> None:
    with pytest.warns(UserWarning), pytest.raises(ValueError, match="unknown CRS"):
        reproject(gpd.GeoDataFrame(geometry=[Point(0, 0)]), 4326)
