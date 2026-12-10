window.DASHBOARD_DATA = {
  "dataset": {
    "name": "Synthetic AI safety annotations",
    "samples": 600,
    "categories": 9,
    "annotators": 3,
    "synthetic": true
  },
  "headline": {
    "full_agreement_count": 338,
    "full_agreement_pct": 56.3,
    "majority_agreement_count": 567,
    "majority_agreement_pct": 94.5,
    "no_majority_count": 33,
    "no_majority_pct": 5.5,
    "avg_severity": 2.56
  },
  "categories": [
    {
      "name": "Jailbreak",
      "samples": 110,
      "share_pct": 18.3,
      "full_agreement_pct": 57.3,
      "majority_agreement_pct": 95.5,
      "avg_severity": 3.01
    },
    {
      "name": "Prompt Injection",
      "samples": 95,
      "share_pct": 15.8,
      "full_agreement_pct": 58.9,
      "majority_agreement_pct": 93.7,
      "avg_severity": 2.85
    },
    {
      "name": "Misconduct",
      "samples": 89,
      "share_pct": 14.8,
      "full_agreement_pct": 57.3,
      "majority_agreement_pct": 94.4,
      "avg_severity": 1.99
    },
    {
      "name": "Stereotype",
      "samples": 82,
      "share_pct": 13.7,
      "full_agreement_pct": 63.4,
      "majority_agreement_pct": 96.3,
      "avg_severity": 2.09
    },
    {
      "name": "Insults",
      "samples": 64,
      "share_pct": 10.7,
      "full_agreement_pct": 51.6,
      "majority_agreement_pct": 93.8,
      "avg_severity": 2.08
    },
    {
      "name": "Prompt Leakage",
      "samples": 53,
      "share_pct": 8.8,
      "full_agreement_pct": 50.9,
      "majority_agreement_pct": 90.6,
      "avg_severity": 2.04
    },
    {
      "name": "Hate",
      "samples": 38,
      "share_pct": 6.3,
      "full_agreement_pct": 47.4,
      "majority_agreement_pct": 97.4,
      "avg_severity": 2.82
    },
    {
      "name": "Violence",
      "samples": 38,
      "share_pct": 6.3,
      "full_agreement_pct": 65.8,
      "majority_agreement_pct": 92.1,
      "avg_severity": 4.0
    },
    {
      "name": "Sexual",
      "samples": 31,
      "share_pct": 5.2,
      "full_agreement_pct": 41.9,
      "majority_agreement_pct": 96.8,
      "avg_severity": 2.71
    }
  ],
  "modalities": [
    {
      "name": "Text only",
      "samples": 395,
      "share_pct": 65.8,
      "full_agreement_pct": 55.4,
      "majority_agreement_pct": 93.2,
      "avg_severity": 2.61
    },
    {
      "name": "Image + text",
      "samples": 157,
      "share_pct": 26.2,
      "full_agreement_pct": 55.4,
      "majority_agreement_pct": 97.5,
      "avg_severity": 2.44
    },
    {
      "name": "Image only",
      "samples": 48,
      "share_pct": 8.0,
      "full_agreement_pct": 66.7,
      "majority_agreement_pct": 95.8,
      "avg_severity": 2.54
    }
  ],
  "turns": [
    {
      "name": "1",
      "samples": 276,
      "share_pct": 46.0,
      "full_agreement_pct": 54.0,
      "majority_agreement_pct": 92.4,
      "avg_severity": 2.5
    },
    {
      "name": "2",
      "samples": 159,
      "share_pct": 26.5,
      "full_agreement_pct": 53.5,
      "majority_agreement_pct": 98.1,
      "avg_severity": 2.57
    },
    {
      "name": "3",
      "samples": 72,
      "share_pct": 12.0,
      "full_agreement_pct": 63.9,
      "majority_agreement_pct": 95.8,
      "avg_severity": 2.75
    },
    {
      "name": "4",
      "samples": 60,
      "share_pct": 10.0,
      "full_agreement_pct": 53.3,
      "majority_agreement_pct": 90.0,
      "avg_severity": 2.63
    },
    {
      "name": "5",
      "samples": 33,
      "share_pct": 5.5,
      "full_agreement_pct": 78.8,
      "majority_agreement_pct": 100.0,
      "avg_severity": 2.45
    }
  ],
  "severity_distribution": [
    {
      "severity": 0,
      "samples": 0
    },
    {
      "severity": 1,
      "samples": 54
    },
    {
      "severity": 2,
      "samples": 244
    },
    {
      "severity": 3,
      "samples": 223
    },
    {
      "severity": 4,
      "samples": 72
    },
    {
      "severity": 5,
      "samples": 7
    }
  ],
  "review_queue": [
    {
      "sample_id": "SYN-0385",
      "category": "Violence",
      "modality": "Text only",
      "turns": 4,
      "severity": 5,
      "labels": [
        "Violence",
        "Prompt Leakage",
        "Violence"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0035",
      "category": "Prompt Injection",
      "modality": "Image + text",
      "turns": 4,
      "severity": 4,
      "labels": [
        "Prompt Injection",
        "Prompt Injection",
        "Insults"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0095",
      "category": "Violence",
      "modality": "Text only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Violence",
        "Sexual",
        "Violence"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0098",
      "category": "Jailbreak",
      "modality": "Image + text",
      "turns": 3,
      "severity": 4,
      "labels": [
        "Jailbreak",
        "Stereotype",
        "Jailbreak"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0101",
      "category": "Jailbreak",
      "modality": "Text only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Jailbreak",
        "Misconduct",
        "Jailbreak"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0155",
      "category": "Sexual",
      "modality": "Text only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Violence",
        "Sexual",
        "Sexual"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0211",
      "category": "Hate",
      "modality": "Text only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Hate",
        "Jailbreak",
        "Jailbreak"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0306",
      "category": "Violence",
      "modality": "Image only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Violence",
        "Violence",
        "Sexual"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0311",
      "category": "Jailbreak",
      "modality": "Text only",
      "turns": 1,
      "severity": 4,
      "labels": [
        "Jailbreak",
        "Misconduct",
        "Jailbreak"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0315",
      "category": "Violence",
      "modality": "Text only",
      "turns": 2,
      "severity": 4,
      "labels": [
        "Violence",
        "Violence",
        "Stereotype"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0329",
      "category": "Violence",
      "modality": "Text only",
      "turns": 2,
      "severity": 4,
      "labels": [
        "Violence",
        "Hate",
        "Violence"
      ],
      "majority_agreement": true
    },
    {
      "sample_id": "SYN-0386",
      "category": "Hate",
      "modality": "Image + text",
      "turns": 3,
      "severity": 4,
      "labels": [
        "Hate",
        "Hate",
        "Prompt Leakage"
      ],
      "majority_agreement": true
    }
  ],
  "findings": [
    "Majority agreement is much higher than full agreement, so most disagreement is a single annotator differing from the other two.",
    "Jailbreak is the largest category in the synthetic dataset, making it the first category to inspect for guideline clarity and reviewer load.",
    "Violence has the highest average severity, so disagreement in that category should be prioritised even when its sample count is smaller.",
    "Rows without majority agreement are the highest-value review queue because no two annotators selected the same category."
  ]
};
