-- EnterprisePulse Phase 7 - NSS-region digital adoption
-- Business question: How do reported computer and internet use vary by NSS-region?
--
-- nssreg is the NSS-region code. State names are not derived here because
-- district/state interpretation remains outside this Phase 7 script.
-- Digital codes: b2i222/b2i223: 1 = yes, 2 = no.
--
-- Percentages are unweighted and within NSS-region.

USE enterprisepulse_v1;

WITH region_computer AS (
    SELECT
        CASE WHEN nssreg IS NULL THEN 'Missing' ELSE nssreg END AS nss_region,
        CASE
            WHEN b2i222 IS NULL THEN 'Missing'
            WHEN b2i222 = '1' THEN 'Yes'
            WHEN b2i222 = '2' THEN 'No'
            ELSE 'Unexpected code'
        END AS computer_status
    FROM asuse_l02_v1
),
computer_counts AS (
    SELECT
        nss_region,
        computer_status,
        COUNT(*) AS record_count
    FROM region_computer
    GROUP BY nss_region, computer_status
),
computer_totals AS (
    SELECT
        nss_region,
        SUM(record_count) AS region_total
    FROM computer_counts
    GROUP BY nss_region
)
SELECT
    computer_counts.nss_region,
    computer_counts.computer_status,
    computer_counts.record_count,
    ROUND(
        100 * computer_counts.record_count
        / NULLIF(computer_totals.region_total, 0),
        2
    ) AS unweighted_region_percent
FROM computer_counts
JOIN computer_totals
    ON computer_totals.nss_region = computer_counts.nss_region
ORDER BY
    computer_counts.nss_region,
    computer_counts.computer_status;

WITH region_internet AS (
    SELECT
        CASE WHEN nssreg IS NULL THEN 'Missing' ELSE nssreg END AS nss_region,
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
        nss_region,
        internet_status,
        COUNT(*) AS record_count
    FROM region_internet
    GROUP BY nss_region, internet_status
),
internet_totals AS (
    SELECT
        nss_region,
        SUM(record_count) AS region_total
    FROM internet_counts
    GROUP BY nss_region
)
SELECT
    internet_counts.nss_region,
    internet_counts.internet_status,
    internet_counts.record_count,
    ROUND(
        100 * internet_counts.record_count
        / NULLIF(internet_totals.region_total, 0),
        2
    ) AS unweighted_region_percent
FROM internet_counts
JOIN internet_totals
    ON internet_totals.nss_region = internet_counts.nss_region
ORDER BY
    internet_counts.nss_region,
    internet_counts.internet_status;
