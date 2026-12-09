import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from load import load_pdf
from split import split_text
from emeb import build_store
from retrieve import retrieve

load_dotenv()

llm = ChatOllama(model="qwen2.5:1.5b")


def ask(question, context):
    prompt = f"Answer only from this context.\n\nContext:\n{context}\nQuestion: {question}"
    answer = llm.invoke(prompt)
    return answer.content


# Full RAG chatbot: python ask.py
if __name__ == "__main__":
    text = load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf")  # 1. Load
    chunks = split_text(text)            # 2. Split
    store = build_store(chunks)          # 3. Embed + store
    print("Chat with your PDF! Type 'exit' to stop.")
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.strip("'\"").lower() in ("exit", "quit", "q"):
            break
        if not question:
            continue
        context = retrieve(store, question)    # 4. Retrieve
        print("Bot:", ask(question, context))  # 5. Generate