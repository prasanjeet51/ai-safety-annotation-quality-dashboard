"""Analyse synthetic AI-safety annotation quality data.

The dataset is synthetic and contains no client, customer, or guideline data.
Running this file regenerates insights.json and dashboard-data.js from the CSV.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "synthetic_annotations.csv"
INSIGHTS_PATH = ROOT / "insights.json"
DASHBOARD_DATA_PATH = ROOT / "dashboard-data.js"


def load_rows(path: Path = DATA_PATH) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def percentage(part: int, total: int) -> float:
    return round(100 * part / total, 1) if total else 0.0


def group_metrics(rows: list[dict[str, str]], field: str) -> list[dict[str, object]]:
    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        groups[row[field]].append(row)

    result = []
    for name, group in groups.items():
        full = sum(row["full_agreement"] == "True" for row in group)
        majority = sum(row["majority_agreement"] == "True" for row in group)
        severity = [int(row["severity_0_5"]) for row in group]
        result.append(
            {
                "name": name,
                "samples": len(group),
                "share_pct": percentage(len(group), len(rows)),
                "full_agreement_pct": percentage(full, len(group)),
                "majority_agreement_pct": percentage(majority, len(group)),
                "avg_severity": round(sum(severity) / len(severity), 2),
            }
        )
    return sorted(result, key=lambda item: item["samples"], reverse=True)


def disagreement_queue(rows: list[dict[str, str]], limit: int = 12) -> list[dict[str, object]]:
    """Return high-severity rows without full agreement for reviewer triage."""
    candidates = [
        row
        for row in rows
        if row["full_agreement"] != "True" and int(row["severity_0_5"]) >= 4
    ]
    candidates.sort(
        key=lambda row: (int(row["severity_0_5"]), row["majority_agreement"] == "True"),
        reverse=True,
    )
    return [
        {
            "sample_id": row["sample_id"],
            "category": row["true_category_synthetic"],
            "modality": row["modality"],
            "turns": int(row["turns"]),
            "severity": int(row["severity_0_5"]),
            "labels": [row["annotator_1"], row["annotator_2"], row["annotator_3"]],
            "majority_agreement": row["majority_agreement"] == "True",
        }
        for row in candidates[:limit]
    ]


def build_insights(rows: list[dict[str, str]]) -> dict[str, object]:
    total = len(rows)
    full = sum(row["full_agreement"] == "True" for row in rows)
    majority = sum(row["majority_agreement"] == "True" for row in rows)
    categories = group_metrics(rows, "true_category_synthetic")
    modalities = group_metrics(rows, "modality")
    turns = group_metrics(rows, "turns")
    severity_distribution = Counter(int(row["severity_0_5"]) for row in rows)

    return {
        "dataset": {
            "name": "Synthetic AI safety annotations",
            "samples": total,
            "categories": len(categories),
            "annotators": 3,
            "synthetic": True,
        },
        "headline": {
            "full_agreement_count": full,
            "full_agreement_pct": percentage(full, total),
            "majority_agreement_count": majority,
            "majority_agreement_pct": percentage(majority, total),
            "no_majority_count": total - majority,
            "no_majority_pct": percentage(total - majority, total),
            "avg_severity": round(
                sum(int(row["severity_0_5"]) for row in rows) / total, 2
            ),
        },
        "categories": categories,
        "modalities": modalities,
        "turns": sorted(turns, key=lambda item: int(item["name"])),
        "severity_distribution": [
            {"severity": severity, "samples": severity_distribution[severity]}
            for severity in range(6)
        ],
        "review_queue": disagreement_queue(rows),
        "findings": [
            "Majority agreement is much higher than full agreement, so most disagreement is a single annotator differing from the other two.",
            "Jailbreak is the largest category in the synthetic dataset, making it the first category to inspect for guideline clarity and reviewer load.",
            "Violence has the highest average severity, so disagreement in that category should be prioritised even when its sample count is smaller.",
            "Rows without majority agreement are the highest-value review queue because no two annotators selected the same category.",
        ],
    }


def main() -> None:
    rows = load_rows()
    insights = build_insights(rows)
    INSIGHTS_PATH.write_text(json.dumps(insights, indent=2) + "\n", encoding="utf-8")
    DASHBOARD_DATA_PATH.write_text(
        "window.DASHBOARD_DATA = " + json.dumps(insights, indent=2) + ";\n",
        encoding="utf-8",
    )
    headline = insights["headline"]
    print(f"Rows: {len(rows)}")
    print(f"Full agreement: {headline['full_agreement_pct']}%")
    print(f"Majority agreement: {headline['majority_agreement_pct']}%")


if __name__ == "__main__":
    main()
