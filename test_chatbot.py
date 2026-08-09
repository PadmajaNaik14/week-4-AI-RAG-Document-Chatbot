from src.rag_chatbot import ask_question

while True:

    q = input("\nYou: ")

    if q.lower() == "exit":
        break

    result = ask_question(q)

    print("\nBot:\n")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(
            f"{source['source']} | Page {source['page']}"
        )