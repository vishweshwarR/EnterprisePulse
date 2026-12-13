-- EnterprisePulse Lean V1
-- L02 source-preserving table
-- Design-only: does not load ASUSE records.

USE enterprisepulse_v1;

CREATE TABLE IF NOT EXISTS asuse_l02_v1 (
    -- Surrogate database key; not an ASUSE identifier.
    source_record_id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,

    -- Candidate 13-field composite business key for L02.
    fsu CHAR(5) NOT NULL COMMENT 'FSU serial number',
    sch CHAR(3) NOT NULL COMMENT 'Schedule',
    sec CHAR(1) NOT NULL COMMENT 'Sector: 1 rural, 2 urban',
    nssreg CHAR(3) NOT NULL COMMENT 'NSS region',
    dist CHAR(2) NOT NULL COMMENT 'District',
    strm CHAR(2) NOT NULL COMMENT 'Stratum',
    sstrm CHAR(2) NOT NULL COMMENT 'Sub-stratum',
    subrnd CHAR(1) NOT NULL COMMENT 'Sub-round',
    sro CHAR(4) NOT NULL COMMENT 'FOD sub-region',
    segno CHAR(1) NOT NULL COMMENT 'Segment number',
    sss CHAR(2) NOT NULL COMMENT 'Second-stage-stratum number',
    estno CHAR(3) NOT NULL COMMENT 'Sample establishment number',
    level CHAR(2) NOT NULL COMMENT 'L02 level',

    -- Establishment and digital-use source codes.
    b2i201 CHAR(1) NULL COMMENT 'Mixed activity: 1 yes, 2 no',
    b2i202a CHAR(2) NULL COMMENT 'Major activity NIC 2008: 2-digit code',
    b2i202b CHAR(5) NULL COMMENT 'Major activity NIC 2008: 5-digit code',
    b2i204 CHAR(1) NULL COMMENT 'Type of ownership',
    b2i213 CHAR(1) NULL COMMENT 'Establishment type: 1 hired worker, 2 own account',
    b2i216 CHAR(1) NULL COMMENT 'Nature of operation: 1 perennial, 2 seasonal, 3 casual',
    b2i217 TINYINT UNSIGNED NULL COMMENT 'Months operated during last 365 days',
    b2i222 CHAR(1) NULL COMMENT 'Computer use: 1 yes, 2 no',
    b2i223 CHAR(1) NULL COMMENT 'Internet use: 1 yes, 2 no',

    -- Survey multiplier/weight, not an identifier.
    mlt DECIMAL(20, 0) UNSIGNED NOT NULL COMMENT 'MLT; final weight = MLT / 100',

    PRIMARY KEY (source_record_id),

    CONSTRAINT uq_asuse_l02_candidate_business_key UNIQUE (
        fsu,
        sch,
        sec,
        nssreg,
        dist,
        strm,
        sstrm,
        subrnd,
        sro,
        segno,
        sss,
        estno,
        level
    ),

    CONSTRAINT chk_l02_level CHECK (level = '02'),
    CONSTRAINT chk_l02_sector CHECK (sec IN ('1', '2')),
    CONSTRAINT chk_l02_mixed_activity CHECK (b2i201 IS NULL OR b2i201 IN ('1', '2')),
    CONSTRAINT chk_l02_ownership CHECK (
        b2i204 IS NULL OR b2i204 IN ('1', '2', '3', '4', '5', '6', '7', '8', '9')
    ),
    CONSTRAINT chk_l02_establishment_type CHECK (b2i213 IS NULL OR b2i213 IN ('1', '2')),
    CONSTRAINT chk_l02_nature_operation CHECK (
        b2i216 IS NULL OR b2i216 IN ('1', '2', '3')
    ),
    CONSTRAINT chk_l02_operating_months CHECK (
        b2i217 IS NULL OR (b2i217 BETWEEN 1 AND 12)
    ),
    CONSTRAINT chk_l02_computer_use CHECK (b2i222 IS NULL OR b2i222 IN ('1', '2')),
    CONSTRAINT chk_l02_internet_use CHECK (b2i223 IS NULL OR b2i223 IN ('1', '2')),
    CONSTRAINT chk_l02_mlt_positive CHECK (mlt > 0),

    INDEX idx_l02_sector (sec),
    INDEX idx_l02_nss_region (nssreg),
    INDEX idx_l02_industry (b2i202a, b2i202b),
    INDEX idx_l02_digital (b2i222, b2i223),
    INDEX idx_l02_sector_digital (sec, b2i222, b2i223),
    INDEX idx_l02_region_digital (nssreg, b2i222, b2i223)
) ENGINE = InnoDB
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci
  ROW_FORMAT = Dynamic
  COMMENT = 'Validated Lean V1 source-preserving ASUSE L02 establishment records';
