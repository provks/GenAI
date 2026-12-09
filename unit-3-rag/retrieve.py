from load import load_pdf
from split import split_text
from emeb import build_store


def retrieve(store, question, k=3):
    results = store.similarity_search(question, k=k)
    context = ""
    for r in results:
        context = context + r.page_content + "\n\n"
    return context


# Test this step alone: python retrieve.py
if __name__ == "__main__":
    store = build_store(split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf")))
    question = input("Question: ") 
    print(retrieve(store, question))