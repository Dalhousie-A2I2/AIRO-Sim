# Text, NLP, and LLM Guide

## What the text is

`notes.csv.gz` contains synthetic clinical-style documents generated from the structured fact ledger. They are suitable for teaching text processing, but they are not actual notes and do not reproduce a named institution's writing style.

## Note types and valid use

| Note type | Coverage | Snapshot | Valid predictive use |
|---|---:|---|---|
| `preoperative_assessment` | 8,000 | T0 | Primary text predictor |
| `or_to_cvicu_handoff` | 8,000 | T1 | CVICU-arrival update |
| `postoperative_day1` | 2,000 | T2 | POD1 landmark exercises only |
| `discharge_summary` | 2,000 | outcome only | Outcome extraction and summarization; never primary prediction |

## Suggested exercises

- TF-IDF plus logistic regression as a transparent text baseline.
- Negation-aware concept extraction.
- LLM-to-JSON extraction with a strict schema.
- Structured-only versus text-only versus multimodal comparison.
- Evidence-span extraction and factuality checking.
- Preoperative risk-summary generation.
- Discharge-summary outcome extraction.
- Template-family and note-length drift monitoring.

## Gold annotations

The student release includes concept annotations for train and validation notes. Each annotation contains:

- `gold_value` - the synthetic fact-ledger value;
- `mention_status` - affirmed, negated, uncertain, or not mentioned;
- `text_value` - what the note says;
- `surface_form` - the phrase expressing the concept;
- `is_contradictory` - whether the text conflicts with the underlying fact.

Full test/shadow annotations are held by the instructor.

## Leakage rules

A note is usable only when its `available_snapshot` is valid for the prediction task. File order is not a substitute for timestamp checking.

For the primary preoperative task:

- use only `preoperative_assessment`;
- exclude OR handoffs, POD1 notes, and discharge summaries;
- exclude note text that was deliberately mis-timestamped after detecting the issue;
- do not use `note_type`, a future note count, or note availability as a proxy for outcome.

For a CVICU-arrival model, preoperative notes and OR handoffs are valid. POD1 and discharge notes remain invalid.

## NLP-specific monitoring

Candidate monitoring signals include:

- note length and section-frequency shift;
- template-family mix;
- vocabulary or embedding shift;
- extraction parse failures;
- concept-not-mentioned rates;
- negation and uncertainty rates;
- extraction accuracy with delayed gold labels;
- contradiction and unsupported-claim rates.
