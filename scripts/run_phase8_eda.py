from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PARQUET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "enterprisepulse"
    / "v1"
    / "asuse_l02_v1.parquet"
)
CHART_DIR = PROJECT_ROOT / "reports" / "phase8" / "charts"
REPORT_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "08_Exploratory_Data_Analysis"
    / "eda_completion_report.md"
)

plt.style.use("seaborn-v0_8-whitegrid")

def status(series: pd.Series, yes_column: str) -> pd.Series:
    return series.map(
        {"1": "Yes", "2": "No"}
    ).fillna("Missing/Unexpected")


def percent(series: pd.Series) -> pd.Series:
    return series / series.sum() * 100


def save_bar_chart(
    frame: pd.DataFrame,
    category_column: str,
    value_column: str,
    title: str,
    ylabel: str,
    filename: str,
    top: int | None = None,
) -> None:
    counts = frame.groupby(category_column)[value_column].sum().sort_values(ascending=False)
    if top is not None:
        counts = counts.head(top)
    percentages = percent(counts)

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(counts.index.astype(str), counts.values, color="#2F6BCE")
    ax.set_title(title)
    ax.set_xlabel(category_column)
    ax.set_ylabel(ylabel)
    ax.set_xticklabels(counts.index.astype(str), rotation=45, ha="right")

    for bar, count, pct in zip(bars, counts.values, percentages.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{count:,}\n({pct:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    fig.tight_layout()
    fig.savefig(CHART_DIR / filename, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    if not PARQUET_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 Parquet: {PARQUET_PATH}")

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(PARQUET_PATH)
    if len(df) != 712_651:
        raise ValueError(f"Unexpected row count: {len(df)}")

    computer = status(df["b2i222"], "computer")
    internet = status(df["b2i223"], "internet")

    computer_counts = computer.value_counts().sort_index()
    internet_counts = internet.value_counts().sort_index()

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, counts, title in (
        (axes[0], computer_counts, "Computer Usage"),
        (axes[1], internet_counts, "Internet Usage"),
    ):
        bars = ax.bar(counts.index, counts.values, color=["#D55E00", "#2F6BCE", "#7A7A7A"])
        ax.set_title(title)
        ax.set_xlabel("Response")
        ax.set_ylabel("Establishment records")
        for bar, count in zip(bars, counts.values):
            pct = count / counts.sum() * 100
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{count:,}\n({pct:.1f}%)",
                ha="center",
                va="bottom",
                fontsize=9,
            )
    fig.suptitle("ASUSE 2025 Lean V1 - Digital Adoption", fontsize=14)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "01_computer_internet_usage.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    combo = pd.crosstab(computer, internet)
    combo_percent = combo / combo.values.sum() * 100
    fig, ax = plt.subplots(figsize=(8, 6))
    from matplotlib.colors import LinearSegmentedColormap

    cmap = LinearSegmentedColormap.from_list("enterprise", ["#F5F7FA", "#2F6BCE"])
    image = ax.imshow(combo_percent.values, cmap=cmap)
    ax.set_xticks(range(len(combo.columns)))
    ax.set_xticklabels(combo.columns)
    ax.set_yticks(range(len(combo.index)))
    ax.set_yticklabels(combo.index)
    ax.set_xlabel("Internet usage")
    ax.set_ylabel("Computer usage")
    ax.set_title("Computer and Internet Adoption Combination")
    for i in range(combo.shape[0]):
        for j in range(combo.shape[1]):
            count = combo.iloc[i, j]
            pct = combo_percent.iloc[i, j]
            ax.text(j, i, f"{count:,}\n({pct:.1f}%)", ha="center", va="center", fontsize=9)
    fig.colorbar(image, ax=ax, label="Percent of records")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "02_computer_internet_combination.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    rural_urban = df["sec"].map({"1": "Rural", "2": "Urban"}).fillna("Missing/Unexpected")
    sector_table = pd.crosstab(rural_urban, computer, normalize="index") * 100
    sector_counts = pd.crosstab(rural_urban, computer)
    fig, ax = plt.subplots(figsize=(9, 6))
    sector_table.plot(kind="bar", ax=ax, color={"Yes": "#2F6BCE", "No": "#D55E00", "Missing/Unexpected": "#7A7A7A"})
    ax.set_title("Computer Usage by Rural/Urban Sector")
    ax.set_xlabel("Sector")
    ax.set_ylabel("Percent within sector")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    ax.legend(title="Computer usage")
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", label_type="edge", fontsize=8)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "03_rural_urban_computer_usage.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    internet_sector = pd.crosstab(rural_urban, internet, normalize="index") * 100
    fig, ax = plt.subplots(figsize=(9, 6))
    internet_sector.plot(kind="bar", ax=ax, color={"Yes": "#2F6BCE", "No": "#D55E00", "Missing/Unexpected": "#7A7A7A"})
    ax.set_title("Internet Usage by Rural/Urban Sector")
    ax.set_xlabel("Sector")
    ax.set_ylabel("Percent within sector")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    ax.legend(title="Internet usage")
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", label_type="edge", fontsize=8)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "04_rural_urban_internet_usage.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    industry = df[["b2i202a", "b2i222", "b2i223"]].copy()
    industry["computer_yes"] = industry["b2i222"].eq("1")
    industry["internet_yes"] = industry["b2i223"].eq("1")
    industry_summary = (
        industry.groupby("b2i202a", dropna=False)
        .agg(
            records=("b2i202a", "size"),
            computer_yes_count=("computer_yes", "sum"),
            internet_yes_count=("internet_yes", "sum"),
        )
        .reset_index()
    )
    industry_summary["computer_yes_percent"] = (
        industry_summary["computer_yes_count"] / industry_summary["records"] * 100
    )
    industry_summary["internet_yes_percent"] = (
        industry_summary["internet_yes_count"] / industry_summary["records"] * 100
    )
    top_industries = industry_summary.sort_values("records", ascending=False).head(20)

    fig, ax = plt.subplots(figsize=(12, 7))
    x = range(len(top_industries))
    width = 0.38
    ax.bar(
        [i - width / 2 for i in x],
        top_industries["computer_yes_percent"],
        width,
        label="Computer: Yes",
        color="#2F6BCE",
    )
    ax.bar(
        [i + width / 2 for i in x],
        top_industries["internet_yes_percent"],
        width,
        label="Internet: Yes",
        color="#D55E00",
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels(top_industries["b2i202a"].fillna("Missing").astype(str), rotation=45, ha="right")
    ax.set_xlabel("NIC 2008 2-digit code")
    ax.set_ylabel("Percent with Yes response")
    ax.set_title("Digital Adoption by Top 20 Industries by Record Count")
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHART_DIR / "05_industry_digital_adoption.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    region = (
        df.assign(computer_yes=df["b2i222"].eq("1"), internet_yes=df["b2i223"].eq("1"))
        .groupby("nssreg", dropna=False)
        .agg(
            records=("nssreg", "size"),
            computer_yes_count=("computer_yes", "sum"),
            internet_yes_count=("internet_yes", "sum"),
        )
        .reset_index()
    )
    region["computer_yes_percent"] = region["computer_yes_count"] / region["records"] * 100
    region["internet_yes_percent"] = region["internet_yes_count"] / region["records"] * 100
    region = region.sort_values("nssreg")

    fig, ax = plt.subplots(figsize=(14, 7))
    x = range(len(region))
    width = 0.38
    ax.bar(
        [i - width / 2 for i in x],
        region["computer_yes_percent"],
        width,
        label="Computer: Yes",
        color="#2F6BCE",
    )
    ax.bar(
        [i + width / 2 for i in x],
        region["internet_yes_percent"],
        width,
        label="Internet: Yes",
        color="#D55E00",
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels(region["nssreg"].fillna("Missing").astype(str), rotation=45, ha="right")
    ax.set_xlabel("NSS-region code")
    ax.set_ylabel("Percent with Yes response")
    ax.set_title("Digital Adoption by NSS Region")
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHART_DIR / "06_region_digital_adoption.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    characteristic_specs = [
        ("b2i204", "Ownership Category"),
        ("b2i213", "Establishment Type"),
        ("b2i216", "Nature of Operation"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    for ax, (column, title) in zip(axes, characteristic_specs):
        summary = (
            df.assign(computer_yes=df["b2i222"].eq("1"))
            .groupby(column, dropna=False)
            .agg(records=(column, "size"), computer_yes=("computer_yes", "sum"))
            .reset_index()
        )
        summary["percent"] = summary["computer_yes"] / summary["records"] * 100
        summary = summary.sort_values(column)
        bars = ax.bar(summary[column].fillna("Missing").astype(str), summary["percent"], color="#2F6BCE")
        ax.set_title(f"Computer Use - {title}")
        ax.set_xlabel(title)
        ax.set_ylabel("Percent Computer: Yes")
        ax.set_xticks(range(len(summary)))
        ax.set_xticklabels(summary[column].fillna("Missing").astype(str), rotation=45, ha="right")
        ax.bar_label(bars, fmt="%.1f%%", padding=2, fontsize=8)
    fig.suptitle("Available Establishment Characteristics and Computer Usage", fontsize=14)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "07_establishment_characteristics.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    weighted_computer = df.assign(final_weight=df["mlt"].astype(float) / 100)
    weighted_computer_yes = weighted_computer.loc[
        weighted_computer["b2i222"].eq("1"), "final_weight"
    ].sum()
    weighted_computer_total = weighted_computer["final_weight"].sum()
    weighted_internet_yes = weighted_computer.loc[
        weighted_computer["b2i223"].eq("1"), "final_weight"
    ].sum()
    weighted_internet_total = weighted_computer["final_weight"].sum()

    computer_yes_pct = computer_counts.get("Yes", 0) / computer_counts.sum() * 100
    computer_no_pct = computer_counts.get("No", 0) / computer_counts.sum() * 100
    internet_yes_pct = internet_counts.get("Yes", 0) / internet_counts.sum() * 100
    internet_no_pct = internet_counts.get("No", 0) / internet_counts.sum() * 100
    neither_count = int(combo.loc["No", "No"])
    both_count = int(combo.loc["Yes", "Yes"])
    computer_only_count = int(combo.loc["Yes", "No"])
    internet_only_count = int(combo.loc["No", "Yes"])
    sector_computer_yes = sector_table["Yes"].to_dict()
    sector_internet_yes = internet_sector["Yes"].to_dict()
    region_min = region.loc[region["computer_yes_percent"].idxmin()]
    region_max = region.loc[region["computer_yes_percent"].idxmax()]
    top_industry_computer = top_industries.loc[
        top_industries["computer_yes_percent"].idxmax()
    ]

    report = (
        "# EnterprisePulse Phase 8 EDA Completion Report\n\n"
        "## Dataset and method\n\n"
        "- Source: `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`\n"
        "- Rows: 712,651\n"
        "- Columns read: all 23 L02 V1 fields\n"
        "- Missing values in the loaded V1 quality profile: zero across 23 fields\n"
        "- No raw CSV file or original Parquet file was modified.\n"
        "- No MySQL warehouse modification or SQL write operation was performed.\n"
        "- The EDA used pandas and matplotlib in one full read of the small Parquet extract.\n\n"
        "## Official code interpretation\n\n"
        "- `b2i222=1` means computer use; `b2i222=2` means no computer use.\n"
        "- `b2i223=1` means internet use; `b2i223=2` means no internet use.\n"
        "- `sec=1` means rural; `sec=2` means urban.\n"
        "- `b2i202a` and `b2i202b` are NIC 2008 codes. Code names are not displayed.\n"
        "- `nssreg` is an NSS-region code. State names are not inferred.\n"
        "- `b2i204`, `b2i213`, and `b2i216` are ownership, establishment type, and operation-nature codes.\n\n"
        "## Main findings\n\n"
        f"- Computer use: {computer_counts.get('Yes', 0):,} records "
        f"({computer_yes_pct:.2f}% unweighted); "
        f"{computer_counts.get('No', 0):,} records "
        f"({computer_no_pct:.2f}% unweighted).\n"
        f"- Internet use: {internet_counts.get('Yes', 0):,} records "
        f"({internet_yes_pct:.2f}% unweighted); "
        f"{internet_counts.get('No', 0):,} records "
        f"({internet_no_pct:.2f}% unweighted).\n"
        f"- Computer/internet combination: neither={neither_count:,}; "
        f"both={both_count:,}; computer only={computer_only_count:,}; "
        f"internet only={internet_only_count:,}.\n"
        f"- Rural computer Yes={sector_computer_yes.get('Rural', 0):.2f}%; "
        f"urban computer Yes={sector_computer_yes.get('Urban', 0):.2f}%.\n"
        f"- Rural internet Yes={sector_internet_yes.get('Rural', 0):.2f}%; "
        f"urban internet Yes={sector_internet_yes.get('Urban', 0):.2f}%.\n"
        f"- Within the top 20 industries by record count, NIC code "
        f"{top_industry_computer['b2i202a']} had the highest unweighted "
        f"computer-Yes share ({top_industry_computer['computer_yes_percent']:.2f}%).\n"
        f"- NSS-region computer-Yes share ranged from "
        f"{region_min['computer_yes_percent']:.2f}% (region "
        f"{region_min['nssreg']}) to {region_max['computer_yes_percent']:.2f}% "
        f"(region {region_max['nssreg']}).\n"
        "- Charts show the rural/urban, industry, NSS-region, and establishment-characteristic "
        "differences as unweighted descriptive distributions in this L02 extract.\n"
        "- The computer/internet combination chart distinguishes establishments reporting "
        "both, neither, or one of the two indicators.\n"
        "- These findings are associations/descriptive patterns only. They do not demonstrate causation.\n\n"
        "## Supplemental weighted calculation\n\n"
        "- README methodology defines final weight as `MLT / 100`.\n"
        f"- Supplemental weighted share for computer Yes: "
        f"{weighted_computer_yes / weighted_computer_total * 100:.2f}%.\n"
        f"- Supplemental weighted share for internet Yes: "
        f"{weighted_internet_yes / weighted_internet_total * 100:.2f}%.\n"
        "- These are simple weighted percentages for context only. They are not official "
        "national estimates, ratio estimates, or uncertainty-adjusted survey estimates.\n\n"
        "## Charts created\n\n"
        "- `01_computer_internet_usage.png`\n"
        "- `02_computer_internet_combination.png`\n"
        "- `03_rural_urban_computer_usage.png`\n"
        "- `04_rural_urban_internet_usage.png`\n"
        "- `05_industry_digital_adoption.png`\n"
        "- `06_region_digital_adoption.png`\n"
        "- `07_establishment_characteristics.png`\n\n"
        "## Data limitations\n\n"
        "- Percentages are based on 712,651 loaded L02 records, not official population estimates.\n"
        "- MLT is available, but the required survey variance and ratio-estimation inputs are not fully implemented.\n"
        "- Cross-level workforce and financial levels are absent.\n"
        "- NIC code names and state names have not been locally resolved to descriptive labels.\n"
        "- EDA does not establish causal effects of digital adoption.\n"
        "- No GVA or financial performance measure was calculated.\n"
    )
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(f"Rows analyzed: {len(df):,}")
    print(f"Charts: {len(list(CHART_DIR.glob('*.png')))}")
    print(f"Report: {REPORT_PATH}")


if __name__ == "__main__":
    main()
