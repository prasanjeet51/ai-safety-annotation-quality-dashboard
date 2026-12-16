# AI Safety Annotation Quality Dashboard

A reproducible data-analysis case study: measuring annotator agreement in AI-safety data and turning disagreement into a prioritised reviewer queue.

**Live demo:** https://prasanjeet51.github.io/ai-safety-annotation-quality-dashboard/

> **Honest scope:** every record in this project is synthetic. The numbers below demonstrate the analysis workflow; they do not describe a real annotation workplace, client dataset or measured business impact.

## 1. Business problem

Annotation teams need to know more than whether annotators disagree. They need to know:

- How often all annotators agree.
- How often at least two annotators agree.
- Which categories create the most review work.
- Whether modality or conversation length affects agreement.
- Which high-severity disagreements should be reviewed first, instead of checking rows randomly.

This project answers those questions with headline KPIs, category/modality/turn breakdowns and a high-severity disagreement queue.

## 2. Dataset and source

The project uses a fully synthetic dataset created for this analysis:

- 600 samples
- 9 categories: Jailbreak, Prompt Injection, Prompt Leakage, Violence, Insults, Hate, Misconduct, Sexual and Stereotype
- 3 annotator labels per sample
- Severity score from 0 to 5
- Modality: text only, image only, or image + text
- Conversation length: 1–5 turns

No client, customer or guideline data is included.

**Agreement definitions**

- **Full agreement:** all 3 annotators choose the same category.
- **Majority agreement:** at least 2 annotators choose the same category. Severity may differ.

## 3. Tools

- Python standard library for reproducible analysis and the dataset pipeline
- SQL for the same business questions (`queries.sql`)
- HTML, CSS and JavaScript for the static dashboard
- GitHub Pages for deployment
- Unit tests for dataset size, agreement definitions, category reconciliation and review-queue rules

## 4. Cleaning and preparation

`pipeline.py` prepares the synthetic records through extraction, normalization, de-identification checks, exact-record deduplication, quality validation, segmentation, deterministic versioned train/validation/evaluation splits, leakage and contamination checks, and coverage/provenance reporting.

Current pipeline output:

- Input/output rows: 600 / 600
- Exact duplicates removed: 0
- Splits: 400 train, 101 validation, 99 evaluation
- Leakage check: passed with zero sample overlap between splits
- Dataset version: 1.0.0

Generated outputs are stored in `data/processed/`; the audit report is `pipeline-report.json`.

## 5. Analysis

The dashboard puts KPIs first, then breaks the same agreement questions down four ways:

- Headline agreement metrics
- Category volume, share, average severity and agreement
- Agreement by modality
- Agreement by conversation length
- High-severity disagreement queue for reviewer triage
- Findings, method and limitations

Python regenerates every metric from the CSV; the SQL queries reproduce the same questions independently.

## 6. Key insights

| Metric | Result |
|---|---:|
| Samples | 600 |
| Full agreement | 338 samples · 56.3% |
| Majority agreement | 567 samples · 94.5% |
| No majority | 33 samples · 5.5% |
| Largest category | Jailbreak · 110 samples |
| Highest average severity | Violence · 4.00 / 5 |

1. **Majority agreement hides the real review load.** 94.5% of samples have a majority label, but only 56.3% have full agreement — so roughly 4 in 10 samples still carry at least one dissenting label. Reporting only the majority figure would understate how much adjudication a quality team should plan for.
2. **A small no-majority queue carries outsized risk.** Just 33 samples (5.5%) have no majority at all. Because the queue is small, every one of them can be reviewed — and high-severity disagreements should jump ahead of routine checks.
3. **Volume and severity point at different categories.** Jailbreak is the largest category (110 samples, 18.3%), so it drives review volume; Violence has the highest average severity (4.00 / 5), so it drives review urgency. Full agreement is weakest in Sexual (41.9%), Hate (47.4%) and Prompt Leakage (50.9%), which is where guideline examples would help most.

## 7. Business recommendations

These are workflow recommendations drawn from the synthetic analysis — the order a quality team could apply them, not claimed real-world results:

1. **Triage reviewers in risk order, not row order.** Review no-majority samples first, then severity 4–5 disagreements, then high-volume categories. The dashboard's queue already sorts work this way.
2. **Clarify guidelines where full agreement is lowest.** Add worked examples and boundary cases for Sexual, Hate and Prompt Leakage before adding more annotators — disagreement there looks like a definition problem, not an effort problem.
3. **Calibrate severity separately from category.** Majority agreement only says annotators picked the same category; severity can still differ. Run short severity-calibration rounds using Violence (average 4.00 / 5) as the anchor category.
4. **Report full and majority agreement together.** Use majority agreement to estimate usable labels, and full agreement to estimate adjudication load. Either number alone misleads planning.
5. **Keep splits leakage-checked before any model use.** Versioned 400/101/99 splits with a passed leakage check mean evaluation results would not be inflated by duplicated samples.

## 8. Output and proof

- **Live dashboard:** https://prasanjeet51.github.io/ai-safety-annotation-quality-dashboard/ — KPIs at the top, insights and recommendations written beside the charts.
- **Reproducible code:** `analysis.py` regenerates `insights.json` and `dashboard-data.js`; `pipeline.py` regenerates the processed splits and `pipeline-report.json`.
- **Tests:** unit tests cover dataset size, agreement definitions, category reconciliation, review-queue rules and pipeline splits.

### Run locally

```bash
python3 analysis.py
python3 pipeline.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

### Project structure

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

Built an end-to-end synthetic annotation-data pipeline and quality dashboard using Python and SQL, covering extraction, normalization, deduplication, segmentation, versioned splits, leakage checks and agreement analysis across 600 samples and 9 categories; presented as an 8-part case study with KPIs, written insights and reviewer-triage recommendations.
