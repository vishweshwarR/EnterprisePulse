-- EnterprisePulse Phase 7 - Industry digital adoption
-- Business question: How do computer and internet use vary across major industry?
--
-- b2i202a = major activity NIC 2008 2-digit code.
-- b2i202b = major activity NIC 2008 5-digit code.
-- NIC code names are not included because no complete local NIC lookup was
-- validated in Phase 4.
--
-- This query reports the 2-digit industry result. Digital codes are transparent:
-- 1 = yes, 2 = no; NULL and unexpected values are retained as categories.
-- Percentages are unweighted and within each 2-digit industry.

USE enterprisepulse_v1;

WITH industry_digital AS (
    SELECT
        CASE
            WHEN b2i202a IS NULL THEN 'Missing'
            ELSE b2i202a
        END AS major_industry_2digit,
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Yes'
            WHEN b2i222 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS computer_status,
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Yes'
            WHEN b2i223 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS internet_status,
        b2i202b
    FROM asuse_l02_v1
),
computer_counts AS (
    SELECT
        major_industry_2digit,
        computer_status,
        COUNT(*) AS record_count
    FROM industry_digital
    GROUP BY major_industry_2digit, computer_status
),
computer_totals AS (
    SELECT
        major_industry_2digit,
        SUM(record_count) AS industry_total
    FROM computer_counts
    GROUP BY major_industry_2digit
)
SELECT
    computer_counts.major_industry_2digit,
    computer_counts.computer_status,
    computer_counts.record_count,
    ROUND(
        100 * computer_counts.record_count
        / NULLIF(computer_totals.industry_total, 0),
        2
    ) AS unweighted_industry_percent
FROM computer_counts
JOIN computer_totals
    ON computer_totals.major_industry_2digit =
       computer_counts.major_industry_2digit
ORDER BY
    computer_counts.major_industry_2digit,
    computer_counts.computer_status;

WITH industry_digital AS (
    SELECT
        CASE
            WHEN b2i202a IS NULL THEN 'Missing'
            ELSE b2i202a
        END AS major_industry_2digit,
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Yes'
            WHEN b2i223 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS internet_status
    FROM asuse_l02_v1
),
internet_counts AS (
    SELECT
        major_industry_2digit,
        internet_status,
        COUNT(*) AS record_count
    FROM industry_digital
    GROUP BY major_industry_2digit, internet_status
),
internet_totals AS (
    SELECT
        major_industry_2digit,
        SUM(record_count) AS industry_total
    FROM internet_counts
    GROUP BY major_industry_2digit
)
SELECT
    internet_counts.major_industry_2digit,
    internet_counts.internet_status,
    internet_counts.record_count,
    ROUND(
        100 * internet_counts.record_count
        / NULLIF(internet_totals.industry_total, 0),
        2
    ) AS unweighted_industry_percent
FROM internet_counts
JOIN internet_totals
    ON internet_totals.major_industry_2digit =
       internet_counts.major_industry_2digit
ORDER BY
    internet_counts.major_industry_2digit,
    internet_counts.internet_status;

-- Optional 5-digit detail: return the five-digit code distribution by industry
-- and digital status. This can be large and should be reviewed before execution.
WITH industry_digital_detail AS (
    SELECT
        CASE WHEN b2i202a IS NULL THEN 'Missing' ELSE b2i202a END AS major_industry_2digit,
        CASE WHEN b2i202b IS NULL THEN 'Missing' ELSE b2i202b END AS major_industry_5digit,
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Yes'
            WHEN b2i222 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS computer_status
    FROM asuse_l02_v1
)
SELECT
    major_industry_2digit,
    major_industry_5digit,
    computer_status,
    COUNT(*) AS record_count
FROM industry_digital_detail
GROUP BY
    major_industry_2digit,
    major_industry_5digit,
    computer_status
ORDER BY
    major_industry_2digit,
    major_industry_5digit,
    computer_status;
