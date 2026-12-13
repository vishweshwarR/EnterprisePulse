-- EnterprisePulse Phase 7 - Computer vs internet comparison
-- Business question: How do the two digital indicators occur together?
--
-- b2i222 = computer use: 1 yes, 2 no.
-- b2i223 = internet use: 1 yes, 2 no.
-- Missing and unexpected values are shown transparently.
--
-- This is an unweighted contingency table. It does not estimate causal effects
-- or official population proportions.

USE enterprisepulse_v1;

WITH digital_pair AS (
    SELECT
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Computer: Yes'
            WHEN b2i222 = '2' THEN 'Computer: No'
            ELSE 'Computer: Unexpected'
        END AS computer_status,
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Internet: Yes'
            WHEN b2i223 = '2' THEN 'Internet: No'
            ELSE 'Internet: Unexpected'
        END AS internet_status
    FROM asuse_l02_v1
),
pair_counts AS (
    SELECT
        computer_status,
        internet_status,
        COUNT(*) AS record_count
    FROM digital_pair
    GROUP BY computer_status, internet_status
),
pair_total AS (
    SELECT SUM(record_count) AS total_count
    FROM pair_counts
)
SELECT
    pair_counts.computer_status,
    pair_counts.internet_status,
    pair_counts.record_count,
    ROUND(
        100 * pair_counts.record_count / NULLIF(pair_total.total_count, 0),
        2
    ) AS unweighted_percent
FROM pair_counts
CROSS JOIN pair_total
ORDER BY
    pair_counts.computer_status,
    pair_counts.internet_status;
