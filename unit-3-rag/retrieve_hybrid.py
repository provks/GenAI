def keyword_search(chunks, question, k=4):
    words = question.lower().split()
    scored = [(sum(w in c.page_content.lower() for w in words), c) for c in chunks]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for score, c in scored[:k] if score > 0]


def retrieve_hybrid(store, chunks, question, k=4):
    vector_hits = store.similarity_search(question, k=k)
    keyword_hits = keyword_search(chunks, question, k=k)
    seen = {}
    for c in vector_hits + keyword_hits:
        seen[c.page_content] = c
    return list(seen.values())[:k]


if __name__ == "__main__":
    from load import load_pdf
    from split import split_text
    from emeb import build_store

    chunks = split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf"))
    store = build_store(chunks)
    question = input("Question: ")
    for c in retrieve_hybrid(store, chunks, question):
        print(c.page_content, "\n---")
