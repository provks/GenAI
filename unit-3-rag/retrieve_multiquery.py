from ask import llm

def generate_queries(question, n=3):
    text = llm.invoke(f"Rewrite this question in {n} different ways, one per line, no numbering:\n{question}").content
    variants = [line.strip() for line in text.split("\n") if line.strip()]
    return [question] + variants[:n]


def retrieve_multiquery(store, question, k=4, n=3):
    seen = {}
    for q in generate_queries(question, n):
        for doc in store.similarity_search(q, k=k):
            seen[doc.page_content] = doc
    return list(seen.values())[:k]


if __name__ == "__main__":
    from load import load_pdf
    from split import split_text
    from emeb import build_store

    store = build_store(split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf")))
    question = input("Question: ")
    for c in retrieve_multiquery(store, question):
        print(c.page_content, "\n---")
