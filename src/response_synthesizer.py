from src.config import get_llm

llm = get_llm()


def synthesize_response(question, txt_docs=None, csv_result=None):

    txt_context = ""
    csv_context = ""

    # Build TXT context
    if txt_docs:
        txt_context = "\n\n".join(
            [doc.page_content[:500] for doc in txt_docs]
        )

    # Build CSV context
    if csv_result:
        csv_context = str(csv_result)

    prompt = f"""
You are a safety assistant.

Use the provided evidence to answer the user question.

Rules:

1. Procedural guidance must come from TXT evidence.
2. Numeric values must come ONLY from CSV evidence.
3. If both sources exist, combine them logically.
4. Always mention the data source.
5. Do not invent numbers.

Question:
{question}

TXT Evidence:
{txt_context}

CSV Evidence:
{csv_context}

Provide a clear conversational answer.
"""

    response = llm.invoke(prompt)

    return response.content