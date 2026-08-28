"""Minimal AIRO-Sim loader.

Run from the student-release root:
    python starter/load_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

core = pd.read_csv(ROOT / "data" / "mhc_synthetic_core.csv.gz")
notes = pd.read_csv(ROOT / "data" / "notes.csv.gz")
dictionary = pd.read_csv(ROOT / "metadata" / "synthetic_data_dictionary.csv")

primary_features = dictionary.loc[
    (dictionary["included_in_core"] == 1)
    & (dictionary["allowed_primary_T0"] == 1)
    & (dictionary["recommended_role"] == "feature"),
    "variable_name",
].tolist()

print(f"Operations: {len(core):,}")
print(f"Patients: {core['patient_id'].nunique():,}")
print(f"Primary T0 features: {len(primary_features):,}")
print(f"Notes: {len(notes):,}")
print(core.groupby("split_reference")["comp_neuro_delirium"].agg(["count", "mean"]))
