-- EnterprisePulse Phase 7 - Overall digital adoption
-- Business question: How many establishments in the Lean V1 L02 table reported
-- computer use and internet use?
--
-- Official codes:
-- b2i222 and b2i223: 1 = yes, 2 = no.
-- Missing values are reported separately. Any value outside 1 or 2 is invalid.
--
-- This is unweighted descriptive SQL. It is not an official population estimate.
-- Do not apply MLT here as a population-estimation method.

USE enterprisepulse_v1;

WITH digital_status AS (
    SELECT
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Computer use: Yes'
            WHEN b2i222 = '2' THEN 'Computer use: No'
            ELSE 'Computer use: Unexpected code'
        END AS computer_status,
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Internet use: Yes'
            WHEN b2i223 = '2' THEN 'Internet use: No'
            ELSE 'Internet use: Unexpected code'
        END AS internet_status
    FROM asuse_l02_v1
),
computer_summary AS (
    SELECT
        computer_status AS status,
        COUNT(*) AS record_count
    FROM digital_status
    GROUP BY computer_status
),
computer_total AS (
    SELECT SUM(record_count) AS total_count
    FROM computer_summary
)
SELECT
    computer_summary.status,
    computer_summary.record_count,
    ROUND(
        100 * computer_summary.record_count / NULLIF(computer_total.total_count, 0),
        2
    ) AS unweighted_percent
FROM computer_summary
CROSS JOIN computer_total
ORDER BY computer_summary.status;

WITH digital_status AS (
    SELECT
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Internet use: Yes'
            WHEN b2i223 = '2' THEN 'Internet use: No'
            ELSE 'Internet use: Unexpected code'
        END AS internet_status
    FROM asuse_l02_v1
),
internet_summary AS (
    SELECT internet_status AS status, COUNT(*) AS record_count
    FROM digital_status
    GROUP BY internet_status
),
internet_total AS (
    SELECT SUM(record_count) AS total_count
    FROM internet_summary
)
SELECT
    internet_summary.status,
    internet_summary.record_count,
    ROUND(
        100 * internet_summary.record_count / NULLIF(internet_total.total_count, 0),
        2
    ) AS unweighted_percent
FROM internet_summary
CROSS JOIN internet_total
ORDER BY internet_summary.status;
