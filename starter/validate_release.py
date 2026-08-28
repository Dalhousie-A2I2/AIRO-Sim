"""Compact integrity checks for the AIRO-Sim student release."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
core = pd.read_csv(ROOT / "data" / "mhc_synthetic_core.csv.gz")
splits = pd.read_csv(ROOT / "data" / "splits_reference.csv")
notes = pd.read_csv(ROOT / "data" / "notes.csv.gz")

assert len(core) == 8000
assert core["operation_id"].is_unique
assert core["patient_id"].nunique() == 7500
assert core.groupby("patient_id")["split_reference"].nunique().max() == 1
assert set(core["operation_id"]) == set(splits["operation_id"])
assert (notes["note_type"] == "preoperative_assessment").sum() == 8000
assert (notes["note_type"] == "or_to_cvicu_handoff").sum() == 8000
assert core["comp_neuro_delirium"].notna().mean() > 0.98

print("Core release checks passed.")
print("Controlled audit anomalies are expected; see the dataset card.")
