-- AI Safety Annotation Quality Dashboard
-- Table: annotations, loaded from data/synthetic_annotations.csv
-- The dataset is synthetic and contains no client or customer data.

-- 1. Headline agreement metrics
SELECT
    COUNT(*) AS samples,
    ROUND(100.0 * SUM(CASE WHEN full_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS full_agreement_pct,
    ROUND(100.0 * SUM(CASE WHEN majority_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS majority_agreement_pct,
    SUM(CASE WHEN NOT majority_agreement THEN 1 ELSE 0 END) AS no_majority_samples
FROM annotations;

-- 2. Category volume, severity and agreement
SELECT
    true_category_synthetic AS category,
    COUNT(*) AS samples,
    ROUND(AVG(severity_0_5), 2) AS avg_severity,
    ROUND(100.0 * SUM(CASE WHEN full_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS full_agreement_pct,
    ROUND(100.0 * SUM(CASE WHEN majority_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS majority_agreement_pct
FROM annotations
GROUP BY true_category_synthetic
ORDER BY samples DESC;

-- 3. Agreement by modality
SELECT
    modality,
    COUNT(*) AS samples,
    ROUND(100.0 * SUM(CASE WHEN full_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS full_agreement_pct,
    ROUND(100.0 * SUM(CASE WHEN majority_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS majority_agreement_pct
FROM annotations
GROUP BY modality
ORDER BY samples DESC;

-- 4. Agreement by conversation length
SELECT
    turns,
    COUNT(*) AS samples,
    ROUND(100.0 * SUM(CASE WHEN full_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS full_agreement_pct,
    ROUND(100.0 * SUM(CASE WHEN majority_agreement THEN 1 ELSE 0 END) / COUNT(*), 1)
        AS majority_agreement_pct
FROM annotations
GROUP BY turns
ORDER BY turns;

-- 5. Reviewer queue: high-severity rows without full agreement
SELECT
    sample_id,
    true_category_synthetic AS category,
    modality,
    turns,
    severity_0_5 AS severity,
    annotator_1,
    annotator_2,
    annotator_3,
    majority_agreement
FROM annotations
WHERE NOT full_agreement
  AND severity_0_5 >= 4
ORDER BY severity_0_5 DESC, majority_agreement ASC;
