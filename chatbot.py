import sys
sys.stdout.reconfigure(encoding="utf-8")

from src.workflow import run_workflow

print("\nConstruction Safety RAG Chatbot")
print("Type 'exit' to quit\n")

while True:

    question = input("\nUser: ")

    if question.lower() == "exit":
        break

    answer = run_workflow(question)

    print("\nBot:\n")
    print(answer)