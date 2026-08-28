# Dataset Card: AIRO-Sim Synthetic Cardiac-Surgery Dataset v1.0

## 1. Summary

AIRO-Sim is a deterministic, fully synthetic dataset for a small graduate seminar on operationalized machine learning in healthcare. It represents 8,000 cardiac-surgery operations among 7,500 synthetic patients across eight synthetic years. The principal educational task is prediction of postoperative delirium during the index hospitalization.

The schema is a curated subset of the supplied Maritime Heart Centre registry materials. It includes preoperative demographics, frailty and cognition, comorbidities, cardiac status, performed procedures, cardiopulmonary-bypass and support data, complications, utilization, and discharge. A separate naturalistic-text layer contains preoperative assessments, OR-to-CVICU handoffs, POD1 notes, and discharge summaries.

## 2. Intended uses

Appropriate uses include:

- cohort construction, data-quality assessment, and missingness analysis;
- temporal feature-availability and leakage audits;
- transparent and nonlinear delirium-risk models;
- discrimination, calibration, threshold, subgroup, and error analysis;
- explanation and explanation-sanity checks;
- structured-only, text-only, and multimodal comparisons;
- clinical-concept extraction, constrained JSON extraction, and summarization evaluation;
- API, UI, model-card, monitoring, and governance prototypes;
- drift demonstrations using the synthetic 2025 shadow period.

## 3. Non-uses

The dataset must not be used:

- for clinical decision-making or patient-specific advice;
- to estimate real MHC, QEII, Nova Scotia Health, or regional frequencies;
- as evidence of the validity, safety, or fairness of a real delirium model;
- to infer real clinician behavior, documentation style, or performance;
- to claim that synthetic text reproduces actual clinical notes;
- as a privacy benchmark for a generative system trained on real patient data.

## 4. Source basis and provenance

The release design is grounded in three supplied source types:

1. the current MHC REDCap data dictionary, which defines field names, forms, codes, and branching logic;
2. the January 2023 cardiac-surgery collection form, which provides the clinical organization of demographics, frailty, history, operative data, CPB/support, complications, and discharge;
3. the AIRO delirium variable map, which organizes plausible variables by preoperative, intraoperative, postoperative 0-48-hour, and outcome stages.

No patient-level MHC data or aggregate institutional calibration table was provided. Therefore, AIRO-Sim is **schema-representative and clinically plausible**, not empirically representative of the real institution.

## 5. Composition

### Operations and patients

- 8,000 operations.
- 7,500 patients.
- 500 patients have a second operation.
- One row per operation in the core and raw tables.
- Patient and operation identifiers are synthetic.

### Structured tables

- Core: 159 fields selected for the shared project.
- Extended: 94 optional detailed fields.
- Raw: registry-style coded version of the core.
- Event log: selected synthetic events and note timestamps.

### Text

- 8,000 preoperative assessments.
- 8,000 OR-to-CVICU handoffs.
- 2,000 POD1 notes.
- 2,000 discharge summaries.
- Train/validation concept-level gold annotations are student-facing; full annotations are held by the instructor.

### Primary target

`comp_neuro_delirium` is the MHC-schema field used as the postoperative delirium label. A synthetic extension, `delirium_onset_hours`, supports landmark and leakage exercises. It is not an original registry field.

## 6. Generation approach

The generator uses correlated patient- and operation-level latent factors rather than independent column sampling. These factors represent broad constructs such as vascular burden, frailty, renal/metabolic burden, cardiac severity, cognitive vulnerability, operative complexity, acute presentation, and early postoperative instability.

Observable variables are generated conditionally. Examples:

- age, frailty, cognition, renal function, and vascular history co-vary;
- urgency co-varies with ACS, shock, preoperative intubation, and support needs;
- procedure category determines which CABG, valve, and CPB fields are applicable;
- pump time, transfusion, vasoactive support, and postoperative complications are related to procedure complexity and physiologic severity;
- delirium is generated from nonlinear combinations, interactions, and residual instability rather than from a single obvious score.

Logical constraints are enforced before a controlled anomaly layer is applied. The exact coefficients and anomaly identifiers are instructor-only.

## 7. Missingness

The release contains:

- **structural missingness**, such as CABG details for non-CABG cases;
- **workflow missingness**, with poorer frailty documentation in urgent cases and earlier years;
- **measurement missingness**, such as absent EF or lab values;
- **provider/era documentation patterns**, using synthetic provider identifiers;
- low target missingness, represented explicitly rather than silently treated as negative.

The raw table retains many dictionary-style missing codes. The core table converts most coded missing values to blank/NA.

## 8. Temporal snapshots

- **T0 - Preoperative:** information available before surgery begins. This is the primary graded model.
- **T1 - CVICU arrival:** T0 plus performed procedure, CPB/support, transfusion, and initial vasoactive support.
- **T2 - Approximately POD1:** selected early postoperative course variables and POD1 text.
- **Outcome only:** delirium, final complications, discharge, mortality, and discharge summaries.

The dictionary is the authority for allowed fields at each snapshot.

## 9. Reference splits and drift

The reference split is patient-grouped and chronological. The final synthetic year is a shadow/monitoring period with a documented shift toward valve/other procedures, improved frailty documentation, reduced transfusion, and a newer note-template family. The shift is intentionally mild.

The split is supplied for reproducibility; students may create another defensible grouped temporal split.

## 10. Known limitations

- Frequencies were not calibrated to real MHC aggregates.
- Binary sex follows the source schema and does not represent the full diversity of sex or gender.
- Race/ethnicity and several social determinants are not present in the supplied registry schema and were not invented.
- Notes are template-guided synthetic prose and may retain detectable style families.
- Some clinical concepts are simplified.
- The generator cannot reproduce all dependencies of real cardiac-surgery care.
- Subgroup analyses are demonstrations within a synthetic distribution, not fairness evidence for real deployment.
- The outcome-enriched POD1/discharge subset must not be used to estimate population prevalence.

## 11. Ethical and safety considerations

The dataset reduces privacy risk because it contains no real patients, but it does not remove risks of overclaiming, misleading clinical framing, inappropriate automation, or poor human-factors design. All demos must display a visible non-clinical-use notice. Model outputs should be framed as educational risk estimates, not recommendations.

## 12. Versioning

- Version: 1.0.0.
- Deterministic seed: 54012026.
- File hashes and counts: `dataset_manifest.json`.
