"""End-to-end synthetic dataset preparation pipeline.

Stages: extraction, normalization, de-identification checks, deduplication,
quality validation, segmentation, deterministic versioned splits, leakage and
contamination checks, coverage reporting, and provenance metadata.

Only synthetic records are processed. No client or customer data is used.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "synthetic_annotations.csv"
OUTPUT_DIR = ROOT / "data" / "processed"
REPORT_PATH = ROOT / "pipeline-report.json"
DATASET_VERSION = "1.0.0"
SPLIT_SEED = "ai-safety-annotation-v1"

EMAIL_PATTERN = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_PATTERN = re.compile(r"(?:\+?\d[\s-]?){10,}")


def extract(path: Path = SOURCE) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def normalize(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    normalized = []
    for row in rows:
        item = {key: value.strip() for key, value in row.items()}
        item["modality"] = item["modality"].title().replace("Image + Text", "Image + Text")
        item["true_category_synthetic"] = item["true_category_synthetic"].title()
        for field in ("annotator_1", "annotator_2", "annotator_3"):
            item[field] = item[field].title()
        normalized.append(item)
    return normalized


def deidentification_findings(rows: list[dict[str, str]]) -> list[str]:
    findings = []
    for row in rows:
        joined = " ".join(row.values())
        if EMAIL_PATTERN.search(joined) or PHONE_PATTERN.search(joined):
            findings.append(row["sample_id"])
    return findings


def deduplicate(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], int]:
    seen: set[tuple[str, ...]] = set()
    unique = []
    for row in rows:
        fingerprint = tuple(row[field] for field in sorted(row))
        if fingerprint not in seen:
            seen.add(fingerprint)
            unique.append(row)
    return unique, len(rows) - len(unique)


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors = []
    ids = [row["sample_id"] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate sample_id values found")
    for row in rows:
        if not 0 <= int(row["severity_0_5"]) <= 5:
            errors.append(f"Severity out of range: {row['sample_id']}")
        if int(row["turns"]) < 1:
            errors.append(f"Invalid turn count: {row['sample_id']}")
    return errors


def segment(row: dict[str, str]) -> str:
    severity = int(row["severity_0_5"])
    if severity >= 4:
        return "high_severity"
    if row["majority_agreement"] != "True":
        return "no_majority_review"
    if row["full_agreement"] != "True":
        return "partial_agreement"
    return "full_agreement"


def assign_split(sample_id: str) -> str:
    digest = hashlib.sha256(f"{SPLIT_SEED}:{sample_id}".encode()).hexdigest()
    bucket = int(digest[:8], 16) % 100
    if bucket < 70:
        return "train"
    if bucket < 85:
        return "validation"
    return "evaluation"


def prepare(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    prepared = []
    for row in rows:
        item = dict(row)
        item["segment"] = segment(row)
        item["split"] = assign_split(row["sample_id"])
        item["dataset_version"] = DATASET_VERSION
        item["source"] = "synthetic_annotations.csv"
        item["provenance"] = "synthetic; generated for portfolio analysis"
        prepared.append(item)
    return prepared


def leakage_check(rows: list[dict[str, str]]) -> dict[str, object]:
    split_ids = {
        split: {row["sample_id"] for row in rows if row["split"] == split}
        for split in ("train", "validation", "evaluation")
    }
    overlaps = {
        "train_validation": len(split_ids["train"] & split_ids["validation"]),
        "train_evaluation": len(split_ids["train"] & split_ids["evaluation"]),
        "validation_evaluation": len(split_ids["validation"] & split_ids["evaluation"]),
    }
    return {"overlaps": overlaps, "passed": all(value == 0 for value in overlaps.values())}


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build_report(raw: list[dict[str, str]], prepared: list[dict[str, str]], duplicates: int) -> dict[str, object]:
    return {
        "dataset_version": DATASET_VERSION,
        "source": "data/synthetic_annotations.csv",
        "synthetic": True,
        "stages": [
            "extraction",
            "normalization",
            "de-identification check",
            "deduplication",
            "quality validation",
            "segmentation",
            "deterministic versioned splits",
            "leakage and contamination check",
            "coverage and provenance reporting",
        ],
        "input_rows": len(raw),
        "output_rows": len(prepared),
        "duplicates_removed": duplicates,
        "deidentification_findings": deidentification_findings(prepared),
        "validation_errors": validate(prepared),
        "split_counts": dict(Counter(row["split"] for row in prepared)),
        "segment_counts": dict(Counter(row["segment"] for row in prepared)),
        "category_coverage": dict(Counter(row["true_category_synthetic"] for row in prepared)),
        "modality_coverage": dict(Counter(row["modality"] for row in prepared)),
        "complexity_coverage_by_turns": dict(Counter(row["turns"] for row in prepared)),
        "failure_patterns": {
            "no_majority": sum(row["majority_agreement"] != "True" for row in prepared),
            "partial_agreement": sum(
                row["full_agreement"] != "True" and row["majority_agreement"] == "True"
                for row in prepared
            ),
            "high_severity_disagreement": sum(
                int(row["severity_0_5"]) >= 4 and row["full_agreement"] != "True"
                for row in prepared
            ),
        },
        "leakage_check": leakage_check(prepared),
    }


def main() -> None:
    raw = extract()
    normalized = normalize(raw)
    unique, duplicates = deduplicate(normalized)
    prepared = prepare(unique)
    report = build_report(raw, prepared, duplicates)

    for split in ("train", "validation", "evaluation"):
        write_csv(OUTPUT_DIR / f"{split}.csv", [row for row in prepared if row["split"] == split])
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"Input rows: {report['input_rows']}")
    print(f"Output rows: {report['output_rows']}")
    print(f"Duplicates removed: {report['duplicates_removed']}")
    print(f"Splits: {report['split_counts']}")
    print(f"Leakage check passed: {report['leakage_check']['passed']}")


if __name__ == "__main__":
    main()
