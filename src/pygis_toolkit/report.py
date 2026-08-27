"""Validation report aggregation and serialization."""

from dataclasses import dataclass
import json
from typing import Any

from pygis_toolkit.validation import ValidationResult


@dataclass(frozen=True, slots=True)
class Report:
    """Aggregated validation results."""

    results: tuple[ValidationResult, ...]

    @property
    def passed(self) -> bool:
        """Whether every validation check passed."""
        return all(result.passed for result in self.results)

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-compatible representation."""
        return {
            "passed": self.passed,
            "checks_run": len(self.results),
            "results": [result.to_dict() for result in self.results],
        }

    def to_json(self, *, indent: int | None = 2) -> str:
        """Serialize the report to JSON."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False, default=str)

    def summary(self) -> str:
        """Render a concise report suitable for a CLI or logs."""
        lines = [f"Validation Report - {len(self.results)} checks run"]
        for result in self.results:
            status = "PASS" if result.passed else "FAIL"
            valid_count = result.total_count - result.issue_count
            lines.append(
                f"[{status}] {result.check}: {valid_count}/{result.total_count} valid "
                f"({result.issue_count} issues)"
            )
        return "\n".join(lines)


def build_report(validation_results: list[ValidationResult]) -> Report:
    """Build an immutable report from validation results."""
    return Report(results=tuple(validation_results))
