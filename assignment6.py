# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "datawrapper>=2.1.0",
#   "pandas>=2.0.0",
# ]
# ///

"""Create and publish Datawrapper bar charts for bill categories in the CSV."""

from pathlib import Path

import datawrapper as dw
import pandas as pd


STATUSES = [
    "New",
    "Under Council Review",
    "Enacted",
    "Under Congressional Review",
    "Official Law",
]
CATEGORIES = ["Housing", "Education", "Business"]
CHART_TEXT = {
    "Housing": {
        "title": "Housing bills by legislative status",
        "intro": "Number of D.C. Council bills matching housing keywords, counted by current legislative status.",
    },
    "Education": {
        "title": "Education bills are more likely than housing or business bills to become D.C. law",
        "intro": "Number of D.C. Council bills matching education keywords, counted by current legislative status.",
    },
    "Business": {
        "title": "Business is the only policy area with bills before Congress",
        "intro": "Number of D.C. Council bills matching business keywords, counted by current legislative status.",
    },
}
CHART_NOTE = (
    "Categories overlap: a bill that matched keywords in more than one policy area "
    "appears in each of those charts, so the three charts shouldn't be added together. "
    "Withdrawn bills are not shown."
)
BYLINE = "Taylor Grabowski"
SOURCE_NAME = "D.C. Council"


def create_category_chart(
    category: str,
    bills: pd.DataFrame,
    api_key: str,
    shared_axis_max: int,
) -> str:
    """Count one category's bills, create and publish its chart, return its URL."""
    category_is_true = (
        bills[category].astype(str).str.strip().str.lower().eq("true")
    )
    category_bills = bills.loc[
        category_is_true & bills["Status"].ne("Withdrawn"), "Status"
    ]

    # Reindex supplies every requested status, including statuses with zero bills.
    counts = category_bills.value_counts().reindex(STATUSES, fill_value=0)
    chart_data = pd.DataFrame({"Status": STATUSES, "Bills": counts.to_list()})

    if category == "Housing":
        official_law_count = int(counts["Official Law"])
        housing_total = len(category_bills)
        headline = (
            f"Only {official_law_count} of D.C.'s {housing_total} housing bills "
            "have become law"
        )
    else:
        headline = CHART_TEXT[category]["title"]

    print(f"\n{category} counts:")
    for status, count in counts.items():
        print(f"  {status}: {count}")

    # Datawrapper's bar chart uses uploaded row order unless sort_bars is enabled.
    chart = dw.BarChart(
        title=headline,
        intro=CHART_TEXT[category]["intro"],
        notes=CHART_NOTE,
        byline=BYLINE,
        source_name=SOURCE_NAME,
        data=chart_data,
        label_column="Status",
        label_alignment="left",
        bar_column="Bills",
        custom_range=[0, shared_axis_max],
        show_value_labels=True,
        sort_bars=False,
        base_color="#bf7836",
    )
    chart.create(access_token=api_key)
    chart.publish(access_token=api_key)
    return f"https://www.datawrapper.de/_/{chart.chart_id}/"


def main() -> None:
    """Read the adjacent CSV, prompt for a key, and create all three charts."""
    csv_path = Path(__file__).resolve().parent / "bill_categories_sample.csv"
    bills = pd.read_csv(csv_path)

    # Calculate every category's counts up front to give all charts one x-axis range.
    category_counts = {}
    for category in CATEGORIES:
        category_is_true = (
            bills[category].astype(str).str.strip().str.lower().eq("true")
        )
        category_bills = bills.loc[
            category_is_true & bills["Status"].ne("Withdrawn"), "Status"
        ]
        category_counts[category] = category_bills.value_counts().reindex(
            STATUSES, fill_value=0
        )
    shared_axis_max = max(
        1, max(int(counts.max()) for counts in category_counts.values())
    )

    # input() intentionally displays the API key as it is typed, as requested.
    api_key = input("Datawrapper API key: ").strip()
    if not api_key:
        raise SystemExit("An API key is required to create the charts.")

    public_links = []
    for category in CATEGORIES:
        public_links.append(
            (category, create_category_chart(category, bills, api_key, shared_axis_max))
        )

    print("\nPublic chart links:")
    for category, link in public_links:
        print(f"  {category}: {link}")


if __name__ == "__main__":
    main()
