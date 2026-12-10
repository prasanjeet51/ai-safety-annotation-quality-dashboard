# AI Safety Annotation Quality Dashboard

A reproducible data-analysis project for measuring agreement and prioritising review in AI-safety annotation data.

**Live demo:** https://prasanjeet51.github.io/ai-safety-annotation-quality-dashboard/

## Problem

Annotation teams need to know more than whether annotators disagree. They need to know:

- How often all annotators agree.
- How often at least two annotators agree.
- Which categories create the most review work.
- Whether modality or conversation length affects agreement.
- Which high-severity disagreements should be reviewed first.

## Dataset

The project uses a fully synthetic dataset:

- 600 samples
- 9 categories: Jailbreak, Prompt Injection, Prompt Leakage, Violence, Insults, Hate, Misconduct, Sexual and Stereotype
- 3 annotator labels per sample
- Severity score from 0 to 5
- Modality: text only, image only, or image + text
- Conversation length: 1–5 turns

No client, customer or guideline data is included.

## Agreement definitions

- **Full agreement:** all 3 annotators choose the same category.
- **Majority agreement:** at least 2 annotators choose the same category. Severity may differ.

## Headline results

| Metric | Result |
|---|---:|
| Samples | 600 |
| Full agreement | 338 samples · 56.3% |
| Majority agreement | 567 samples · 94.5% |
| No majority | 33 samples · 5.5% |
| Largest category | Jailbreak · 110 samples |
| Highest average severity | Violence · 4.00 / 5 |

Because the data is synthetic, these numbers demonstrate the analysis workflow. They do not describe a real annotation workplace.

## What the dashboard shows

- Headline agreement metrics
- Category volume, share, average severity and agreement
- Agreement by modality
- Agreement by conversation length
- High-severity disagreement queue for reviewer triage
- Findings, method and limitations

## End-to-end dataset pipeline

`pipeline.py` prepares the synthetic records through extraction, normalization, de-identification checks, exact-record deduplication, quality validation, segmentation, deterministic versioned train/validation/evaluation splits, leakage and contamination checks, and coverage/provenance reporting.

Current pipeline output:

- Input/output rows: 600 / 600
- Exact duplicates removed: 0
- Splits: 400 train, 101 validation, 99 evaluation
- Leakage check: passed with zero sample overlap between splits
- Dataset version: 1.0.0

Generated outputs are stored in `data/processed/`; the audit report is `pipeline-report.json`.

## Tech stack

- Python standard library for reproducible analysis
- SQL for the same business questions
- HTML, CSS and JavaScript for the static dashboard
- GitHub Pages for deployment
- Unit tests for dataset size, agreement definitions, category reconciliation and review-queue rules

## Run locally

```bash
python3 analysis.py
python3 pipeline.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

Running `analysis.py` regenerates:

- `insights.json`
- `dashboard-data.js`

## Project structure

```text
.
├── analysis.py
├── pipeline.py
├── pipeline-report.json
├── app.js
├── dashboard-data.js
├── data/
│   ├── synthetic_annotations.csv
│   └── processed/
│       ├── train.csv
│       ├── validation.csv
│       └── evaluation.csv
├── index.html
├── insights.json
├── queries.sql
├── styles.css
└── tests/
    ├── test_analysis.py
    └── test_pipeline.py
```

## Limitations and next steps

- Synthetic data cannot prove real-world annotation quality.
- Agreement is measured on category labels; severity is analysed separately.
- The pipeline demonstrates deduplication, de-identification checks, leakage checks, dataset versioning, provenance and metadata on synthetic records; production use would need source-system connectors, governance approval and monitoring.

## Resume bullet

Built an end-to-end synthetic annotation-data pipeline and quality dashboard using Python and SQL, covering extraction, normalization, deduplication, segmentation, versioned splits, leakage checks and agreement analysis across 600 samples and 9 categories.
