import json

from pygis_toolkit.report import build_report
from pygis_toolkit.validation import ValidationResult


def test_report_serializes_to_json() -> None:
    report = build_report(
        [ValidationResult("Geometry validity", True, 0, total_count=2)]
    )

    payload = json.loads(report.to_json())

    assert payload["passed"] is True
    assert payload["checks_run"] == 1


def test_report_summary_includes_failed_check() -> None:
    report = build_report(
        [
            ValidationResult(
                "Duplicates",
                False,
                1,
                [{"index": 1, "description": "duplicate"}],
                total_count=2,
            )
        ]
    )

    assert "[FAIL] Duplicates: 1/2 valid (1 issues)" in report.summary()
