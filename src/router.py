import re
import os
import pandas as pd


# -----------------------------
# Load topic list from dataset
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data")

monthly_df = pd.read_csv(
    os.path.join(data_path, "construction_monthly_metrics_numeric.csv")
)

baseline_df = pd.read_csv(
    os.path.join(data_path, "construction_topic_baselines_numeric.csv")
)

TOPICS = monthly_df["topic_name"].unique().tolist()


# -----------------------------
# Detect available metrics
# -----------------------------

EXCLUDE_COLS = [
    "project_id",
    "topic_id",
    "topic_name",
    "parent_topic_id",
    "workstream",
    "period_month",
    "month_index"
]

ALL_METRICS = [c for c in monthly_df.columns if c not in EXCLUDE_COLS]


# -----------------------------
# Extract Topic
# -----------------------------

def extract_topic(question):

    q = question.lower()

    for topic in TOPICS:
        if topic.lower() in q:
            return topic

    return None


# -----------------------------
# Extract Month
# -----------------------------

def extract_month(question):

    match = re.search(r"\d{4}-\d{2}", question)

    if match:
        return match.group()

    return None


# -----------------------------
# Extract Metrics
# -----------------------------

def extract_metrics(question):

    q = question.lower()

    found_metrics = []

    for metric in ALL_METRICS:

        if metric.lower() in q:
            found_metrics.append(metric)

    return found_metrics


# -----------------------------
# Determine Route
# -----------------------------

def determine_route(metrics, month, question):

    q = question.lower()

    # keywords indicating textual explanation
    text_keywords = [
        "typical data",
        "fields",
        "guidance",
        "owners",
        "process",
        "procedure"
    ]

    txt_needed = any(k in q for k in text_keywords)

    csv_needed = bool(metrics or month)

    if txt_needed and csv_needed:
        return "HYBRID"

    if csv_needed:
        return "CSV"

    return "TXT"


# -----------------------------
# Main Router
# -----------------------------

def route_question(question):

    topic = extract_topic(question)

    month = extract_month(question)

    metrics = extract_metrics(question)

    route = determine_route(metrics, month, question)

    return {
        "route": route,
        "topic": topic,
        "period_month": month,
        "metrics": metrics
    }