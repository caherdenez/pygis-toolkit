"""Run the public pipeline against the synthetic demo dataset."""

from pathlib import Path

from pygis_toolkit import run_pipeline


dataset = Path(__file__).with_name("demo_dataset.csv")
report = run_pipeline(dataset)
print(report.summary())
