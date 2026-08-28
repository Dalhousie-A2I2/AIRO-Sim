# AIRO-Sim Synthetic Cardiac-Surgery Dataset v1.0.0

**DGIN 5401 - Operationalized Machine Learning in Healthcare, Fall 2026**

AIRO-Sim is a fully synthetic teaching dataset related to the AIRO cardiac-surgery applied-research program. It was built most directly around prediction of postoperative delirium during the index hospitalization. It also contains superficial and deep sternal-infection outcomes that may support SSI tasks, e.g., after a feasibility review.

The release was designed from the supplied Maritime Heart Centre data dictionary, the January 2023 data-collection form, and the AIRO delirium variable map. It does **not** contain, reproduce, or derive distributions from patient-level MHC data. Its frequencies and relationships are deliberate teaching-design choices.

> **Non-clinical-use warning:** AIRO-Sim is not a medical device, a validated risk model, or a clinical dataset. Every record and every note is synthetic. Do not use any output for patient care.

## Release at a glance

| Item | Count |
|---|---:|
| Synthetic operations | 8,000 |
| Synthetic patients | 7,500 |
| Patients with a second operation | 500 |
| Synthetic calendar years | 2018-2025 |
| Core variables | 159 |
| Optional extended variables | 94 |
| Synthetic notes | 20,000 |
| Preoperative notes | 8,000 |
| OR-to-CVICU handoffs | 8,000 |
| POD1 notes | 2,000 |
| Discharge summaries | 2,000 |
| Primary target | `comp_neuro_delirium` |
| Nonmissing target prevalence | approximately 14.4% |

## Start here

1. Read `docs/DATASET_CARD.md` and `docs/SPLIT_AND_LEAKAGE_GUIDE.md`.
2. Inspect `metadata/synthetic_data_dictionary.csv`, especially `available_snapshot` and the three `allowed_*` columns.
3. Begin the primary model with variables marked `allowed_primary_T0 = 1`.
4. Treat the supplied split as a reproducible reference, not a requirement. Any replacement split must remain patient-grouped and temporally defensible.
5. Use discharge summaries only for retrospective outcome extraction or summarization. They are never valid predictors for the primary task.

## File guide

### Data

- `data/mhc_synthetic_core.csv.gz` - analysis-oriented table; one row per operation.
- `data/mhc_synthetic_raw.csv.gz` - registry-style coding, including `99` for many missing coded values.
- `data/mhc_synthetic_extended.csv.gz` - optional CABG, valve, medication, and complication detail; join on `operation_id`.
- `data/notes.csv.gz` - long-format synthetic notes with timestamps and snapshot labels.
- `data/event_log.csv.gz` - long-format event timeline for leakage and landmark exercises.
- `data/splits_reference.csv` - patient-grouped chronological reference split.
- `data/note_concept_annotations_train_validation.csv.gz` - gold concept annotations for train and validation notes only.
- `data/sample_cases.json` - ten synthetic case bundles for API and UI development.
- `data/airo_sim.sqlite` - the principal tables in a single SQLite database.

### Metadata and documents

- `metadata/synthetic_data_dictionary.csv` - release-specific field dictionary and temporal availability.
- `metadata/source_dictionary_crosswalk.csv` - selected-field crosswalk to the supplied MHC schema.
- `metadata/note_schema.csv` - notes-table schema.
- `metadata/note_generation_metadata.csv.gz` - template family, note length, and annotation counts.
- `docs/DATASET_CARD.md` - intended use, composition, limitations, and known risks.
- `docs/SYNTHESIS_SPECIFICATION.md` - generation design at a level safe for students.
- `docs/TEXT_AND_NLP_GUIDE.md` - valid NLP/LLM exercises and text-specific leakage rules.
- `docs/SPLIT_AND_LEAKAGE_GUIDE.md` - prediction snapshots and reference split.
- `docs/LICENSE_AND_USE.md`
- `docs/RELEASE_NOTES.md`
- `starter/load_data.py`
- `starter/validate_release.py`
- `starter/requirements.txt`


## Load with pandas

```python
import pandas as pd

core = pd.read_csv("data/mhc_synthetic_core.csv.gz")
notes = pd.read_csv("data/notes.csv.gz")
dictionary = pd.read_csv("metadata/synthetic_data_dictionary.csv")

primary_features = dictionary.loc[
    (dictionary["included_in_core"] == 1)
    & (dictionary["allowed_primary_T0"] == 1)
    & (dictionary["recommended_role"] == "feature"),
    "variable_name",
].tolist()

X = core[primary_features]
y = core["comp_neuro_delirium"]
```

## Load with SQLite

```python
import sqlite3
import pandas as pd

con = sqlite3.connect("data/airo_sim.sqlite")
core = pd.read_sql_query("SELECT * FROM mhc_synthetic_core", con)
preop_notes = pd.read_sql_query(
    "SELECT * FROM notes WHERE note_type = 'preoperative_assessment'",
    con,
)
con.close()
```

## Reference split

- `train`: 5,000 operations from synthetic years 2018-2022.
- `validation`: 1,000 operations from 2023.
- `test`: 1,000 operations from 2024.
- `shadow`: 1,000 operations from 2025, with mild procedure and documentation shift.

No patient appears in more than one reference split. Students may regenerate splits, but rows from the same `patient_id` must remain together.

## Missingness and imperfections

Missingness is intentional. It includes clinical applicability, workflow-related documentation gaps, measurement availability, and era/provider patterns. A small number of controlled inconsistencies and extreme values are also present. The objective is to support a serious data audit without making the dataset unusably adversarial.

Do not equate `99` with a real category. In the core table, most coded missing values have already been converted to blank/NA. In the raw table, consult the dictionary before recoding.

## Text release

The notes are synthetic prose generated from a time-specific fact ledger. They include variable structure, abbreviations, negation, uncertainty, selective omission, and a small number of controlled inconsistencies. They are not examples of MHC documentation style and must not be described as such.

The 2,000-operation POD1/discharge subset is outcome-enriched for learning and is not prevalence-representative. Preoperative notes and OR handoffs are available for all operations.

## Reproducibility

The exact release is identified by `dataset_manifest.json`, which includes version, seed, file hashes, row counts, and the observed target prevalence.
