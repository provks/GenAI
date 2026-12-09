from ask import llm

def llm_score(question, chunk_text):
    resp = llm.invoke(f"Question: {question}\nChunk: {chunk_text}\nRate how relevant this chunk is to answering the question, from 0 to 10. Reply with just the number.").content.strip()
    try:
        return float(resp.split()[0])
    except ValueError:
        return 0


def retrieve_rerank(store, question, k=4, fetch_k=8):
    candidates = store.similarity_search(question, k=fetch_k)
    scored = [(llm_score(question, c.page_content), c) for c in candidates]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for score, c in scored[:k]]


if __name__ == "__main__":
    from load import load_pdf
    from split import split_text
    from emeb import build_store

    store = build_store(split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf")))
    question = input("Question: ")
    for c in retrieve_rerank(store, question):
        print(c.page_content, "\n---")
