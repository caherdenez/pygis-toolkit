from pathlib import Path

import pytest

from pygis_toolkit import run_pipeline
from pygis_toolkit.readers import ReaderError


def test_pipeline_runs_end_to_end_on_demo_csv() -> None:
    report = run_pipeline(Path("examples/demo_dataset.csv"))

    assert not report.passed
    assert len(report.results) == 3
    assert any(result.issue_count for result in report.results)


def test_pipeline_can_select_checks() -> None:
    report = run_pipeline(
        Path("examples/demo_dataset.geojson"), checks=["duplicates"]
    )

    assert [result.check for result in report.results] == ["Duplicates"]


def test_pipeline_rejects_unknown_check() -> None:
    with pytest.raises(ValueError, match="Unknown validation"):
        run_pipeline(Path("examples/demo_dataset.csv"), checks=["topology"])


def test_pipeline_rejects_unknown_format(tmp_path: Path) -> None:
    with pytest.raises(ReaderError, match="Unsupported input format"):
        run_pipeline(tmp_path / "locations.kml")
