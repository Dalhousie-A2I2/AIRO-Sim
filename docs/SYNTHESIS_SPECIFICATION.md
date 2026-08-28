# AIRO-Sim Synthesis Specification v1.0.0

## Purpose

This document describes the public design of AIRO-Sim. It is detailed enough for students to audit the release but intentionally omits exact coefficients, latent values, and anomaly identifiers.

## Unit of analysis

The principal unit is a cardiac-surgery operation. Each `operation_id` belongs to one `patient_id`. Five hundred patients have two operations, making patient-grouped splitting necessary.

## Schema policy

The current supplied CSV data dictionary is treated as the field-name and coding authority. The collection form and PDF codebook are used to interpret clinical grouping and older/ambiguous fields. The student-facing schema is curated rather than a flat copy of all 561 dictionary rows.

Fields are classified as:

- **MHC-schema field** - name and basic meaning come from the supplied dictionary;
- **synthetic extension** - added for temporal control, reproducibility, or NLP evaluation;
- **derived field** - computed from other synthetic variables.

The release-specific dictionary documents every included field.

## Generative structure

### Patient-level factors

Each synthetic patient has correlated baseline factors representing:

- vascular burden;
- frailty;
- renal burden;
- metabolic burden;
- cardiac functional severity;
- cognitive vulnerability;
- documentation tendency.

Repeat operations share these patient-level factors, with age and operation history updated over time.

### Operation-level factors

Each operation adds:

- planned and performed procedure category;
- acute presentation and status;
- operative complexity;
- CPB/support characteristics;
- an early postoperative-instability component.

These factors induce clinically coherent correlation without copying real records.

## Clinical dependencies

Examples of enforced dependencies include:

- dementia is generated within the broader cognitive-impairment group;
- diabetes control depends on diabetes;
- renal flags are linked to creatinine and dialysis;
- EF bands are derived from numeric EF before the anomaly layer;
- CABG fields are applicable only to CABG-containing procedures;
- valve details are applicable only to valve disease/procedures;
- CPB time is absent for off-pump/endovascular cases;
- child complication flags normally imply their parent category;
- in-hospital death implies no routine discharge destination.

## Delirium target

The target is generated from a combination of:

- age and cognitive vulnerability;
- frailty and dementia;
- prior cerebrovascular disease;
- alcohol use, COPD, renal dysfunction, anemia, and cardiac functional class;
- urgency and procedure complexity;
- pump time, transfusion, IABP, and vasoactive support;
- residual early postoperative instability;
- selected interactions and random variation.

The overall nonmissing prevalence is a design target near 14-15%, not an institutional estimate.

## Missingness design

Frailty and cognitive documentation are less complete in urgent/emergent cases and earlier synthetic years, then improve in the shadow period. EF, lab, medication, and support fields have smaller workflow-related gaps. Structural absence is common in the optional extended table.

## Controlled imperfections

The release includes a limited number of:

- chronology errors;
- parent-child contradictions;
- numeric/category mismatches;
- extreme but allowable values;
- note-timestamp errors;
- note/structured-data contradictions.

These are intended for audit, error analysis, and governance exercises. They are sparse and deterministic.

## Text generation

Notes are produced from a time-specific fact ledger. The generator varies note family, organization, author role, phrasing, abbreviations, negation, uncertainty, and omission. The preoperative generator cannot access intraoperative or outcome facts; the handoff generator cannot access later outcomes; POD1 text sees only events available at its landmark time.

## Drift design

The 2025 shadow period contains:

- more valve and other procedures and fewer isolated CAB cases;
- improved frailty documentation;
- modestly reduced transfusion;
- a larger share of a newer structured note-template family;
- a small outcome-risk shift.

The drift is designed to be detectable but not catastrophic.
