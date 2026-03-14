import pandas as pd
import os


# -------------------------------
# Load CSV files
# -------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data")

baseline_df = pd.read_csv(
    os.path.join(data_path, "construction_topic_baselines_numeric.csv")
)

monthly_df = pd.read_csv(
    os.path.join(data_path, "construction_monthly_metrics_numeric.csv")
)


# -------------------------------
# Detect available metrics
# -------------------------------

BASELINE_METRICS = list(baseline_df.columns)
MONTHLY_METRICS = list(monthly_df.columns)

# remove non-metric columns
EXCLUDE_COLS = [
    "project_id",
    "topic_id",
    "topic_name",
    "parent_topic_id",
    "workstream",
    "period_month",
    "month_index"
]

BASELINE_METRICS = [c for c in BASELINE_METRICS if c not in EXCLUDE_COLS]
MONTHLY_METRICS = [c for c in MONTHLY_METRICS if c not in EXCLUDE_COLS]


# -------------------------------
# CSV Query Function
# -------------------------------

def query_csv(topic=None, period_month=None, metrics=None):

    result = {
        "topic": topic,
        "period_month": period_month,
        "source": None,
        "metrics": {}
    }

    # -------------------------------
    # MONTHLY QUERY
    # -------------------------------
    if period_month:

        data = monthly_df[
            (monthly_df["topic_name"] == topic) &
            (monthly_df["period_month"] == period_month)
        ]

        result["source"] = "construction_monthly_metrics_numeric.csv"

    # -------------------------------
    # BASELINE QUERY
    # -------------------------------
    else:

        data = baseline_df[
            baseline_df["topic_name"] == topic
        ]

        result["source"] = "construction_topic_baselines_numeric.csv"

    # -------------------------------
    # No data found
    # -------------------------------
    if data.empty:
        result["metrics"] = "No data found"
        return result

    row = data.iloc[0]

    # -------------------------------
    # Return requested metrics
    # -------------------------------
    if metrics:

        for metric in metrics:

            if metric in row:
                result["metrics"][metric] = row[metric]

    # -------------------------------
    # If no metrics specified
    # return all metrics
    # -------------------------------
    else:

        for col in row.index:

            if col not in EXCLUDE_COLS:
                result["metrics"][col] = row[col]

    return result