# Split, Prediction-Time, and Leakage Guide

## Primary task

Predict `comp_neuro_delirium` before surgery begins.

The primary feature set is the set of release-dictionary rows satisfying:

```text
included_in_core == 1
allowed_primary_T0 == 1
recommended_role == feature
```

Identifiers, split labels, outcomes, performed intraoperative values, and later notes are not predictors.

## Secondary task

A secondary CVICU-arrival model may use T0 and T1 features. It may add the OR-to-CVICU handoff, performed procedure, pump/clamp time, transfusion, IABP, and arrival vasoactive support.

## POD1 landmark task

A POD1 task must define a landmark hour, such as 24 hours, and predict delirium beginning after that landmark. Use `event_log.csv.gz` and `delirium_onset_hours` to exclude cases with delirium already present. This is a synthetic extension and must be described as such.

## Reference split

| Split | Synthetic period | Operations | Intended role |
|---|---|---:|---|
| train | 2018-2022 | 5,000 | Model fitting and internal resampling |
| validation | 2023 | 1,000 | Hyperparameters, thresholds, calibration decisions |
| test | 2024 | 1,000 | Frozen held-out evaluation |
| shadow | 2025 | 1,000 | Monitoring and drift demonstration |

No patient crosses a split.

## Common leakage traps

- Including `comp_neuro_delirium`, `delirium_onset_hours`, other final complications, discharge destination, mortality, or length of stay.
- Using `proc_category` in a preoperative model instead of `planned_procedure_group` without justifying when the performed value became known.
- Including CPB, transfusion, vasoactive, or IABP variables at T0.
- Joining a discharge summary or POD1 note to a preoperative row.
- Randomly splitting operations without grouping by `patient_id`.
- Imputing or normalizing using the full dataset before splitting.
- Choosing thresholds on the held-out test set.
- Treating target-missing rows as target-negative.
- Using the outcome-enriched rich-note subset indicator as a predictor.

## Student-generated splits

A replacement split should document:

- patient grouping;
- chronology;
- repeat-operation handling;
- target prevalence and subgroup sizes;
- whether the shadow year remains untouched;
- the random seed or deterministic rule.
