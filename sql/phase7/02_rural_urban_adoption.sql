-- EnterprisePulse Phase 7 - Rural/urban digital adoption
-- Business question: How do reported computer and internet use vary by sec?
--
-- Official sec codes: 1 = rural, 2 = urban.
-- Digital codes: b2i222/b2i223: 1 = yes, 2 = no.
--
-- Percentages are within sector and unweighted. They are descriptive only,
-- not official population estimates or evidence of causation.

USE enterprisepulse_v1;

WITH sector_computer AS (
    SELECT
        CASE
            WHEN sec IS NULL THEN 'Missing'
            WHEN sec = '1' THEN 'Rural'
            WHEN sec = '2' THEN 'Urban'
            ELSE 'Unexpected sector code'
        END AS sector,
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Yes'
            WHEN b2i222 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS computer_status
    FROM asuse_l02_v1
),
sector_computer_counts AS (
    SELECT
        sector,
        computer_status,
        COUNT(*) AS record_count
    FROM sector_computer
    GROUP BY sector, computer_status
),
sector_computer_totals AS (
    SELECT
        sector,
        SUM(record_count) AS sector_total
    FROM sector_computer_counts
    GROUP BY sector
)
SELECT
    sector_computer_counts.sector,
    sector_computer_counts.computer_status,
    sector_computer_counts.record_count,
    ROUND(
        100 * sector_computer_counts.record_count
        / NULLIF(sector_computer_totals.sector_total, 0),
        2
    ) AS unweighted_sector_percent
FROM sector_computer_counts
JOIN sector_computer_totals
    ON sector_computer_totals.sector =
       sector_computer_counts.sector
ORDER BY
    sector_computer_counts.sector,
    sector_computer_counts.computer_status;

WITH sector_internet AS (
    SELECT
        CASE
            WHEN sec IS NULL THEN 'Missing'
            WHEN sec = '1' THEN 'Rural'
            WHEN sec = '2' THEN 'Urban'
            ELSE 'Unexpected sector code'
        END AS sector,
        CASE
            WHEN b2i223 IS NULL THEN 'Missing'
            WHEN b2i223 = '1' THEN 'Yes'
            WHEN b2i223 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS internet_status
    FROM asuse_l02_v1
),
sector_internet_counts AS (
    SELECT
        sector,
        internet_status,
        COUNT(*) AS record_count
    FROM sector_internet
    GROUP BY sector, internet_status
),
sector_internet_totals AS (
    SELECT
        sector,
        SUM(record_count) AS sector_total
    FROM sector_internet_counts
    GROUP BY sector
)
SELECT
    sector_internet_counts.sector,
    sector_internet_counts.internet_status,
    sector_internet_counts.record_count,
    ROUND(
        100 * sector_internet_counts.record_count
        / NULLIF(sector_internet_totals.sector_total, 0),
        2
    ) AS unweighted_sector_percent
FROM sector_internet_counts
JOIN sector_internet_totals
    ON sector_internet_totals.sector =
       sector_internet_counts.sector
ORDER BY
    sector_internet_counts.sector,
    sector_internet_counts.internet_status;
