from src.router import route_question
from src.rag_retriever import retrieve_txt
from src.csv_engine import query_csv
from src.response_synthesizer import synthesize_response


def run_workflow(question):

    print("\n--- ROUTING ---")

    routing = route_question(question)

    route = routing["route"]
    topic = routing["topic"]
    month = routing["period_month"]
    metrics = routing["metrics"]   # <-- updated

    print("Route:", route)
    print("Topic:", topic)
    print("Month:", month)
    print("Metrics:", metrics)

    txt_docs = None
    csv_result = None

    # -----------------------------
    # TXT retrieval
    # -----------------------------
    if route in ["TXT", "HYBRID"]:

        print("\nRetrieving TXT documents...")

        txt_docs = retrieve_txt(question)

    # -----------------------------
    # CSV query
    # -----------------------------
    if route in ["CSV", "HYBRID"]:

        print("\nQuerying CSV metrics...")

        csv_result = query_csv(
            topic=topic,
            period_month=month,
            metrics=metrics
        )

    # -----------------------------
    # Final synthesis
    # -----------------------------
    answer = synthesize_response(
        question,
        txt_docs,
        csv_result
    )

    return answer