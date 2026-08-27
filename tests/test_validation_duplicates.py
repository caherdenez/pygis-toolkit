import geopandas as gpd
import pytest
from shapely.geometry import Point

from pygis_toolkit.validation.duplicates import check_duplicates


def test_exact_duplicates_are_reported() -> None:
    result = check_duplicates(
        gpd.GeoDataFrame(geometry=[Point(0, 0), Point(1, 1), Point(0, 0)])
    )

    assert result.issue_count == 1
    assert result.issues[0]["duplicate_of"] == 0


def test_near_duplicates_respect_tolerance() -> None:
    gdf = gpd.GeoDataFrame(geometry=[Point(0, 0), Point(0.01, 0.01)])

    assert check_duplicates(gdf, tolerance=0.02).issue_count == 1
    assert check_duplicates(gdf, tolerance=0.001).passed


def test_negative_tolerance_is_rejected() -> None:
    with pytest.raises(ValueError, match="tolerance"):
        check_duplicates(gpd.GeoDataFrame(geometry=[]), tolerance=-1)
