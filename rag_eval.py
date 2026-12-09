import time
from load import load_pdf
from split import split_text
from emeb import build_store
from ask import ask, llm

PDF_PATH = "/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf"

# question, reference answer, a short phrase expected in the right chunk
GOLDEN_SET = [
    ("What is Artificial Intelligence?",
     "AI is the ability of a computer to perform tasks that normally need human intelligence.",
     "ability of a"),
    ("What is Narrow AI?",
     "Narrow AI is good at one task, for example a spam filter.",
     "good at one task"),
    ("What is Generative AI?",
     "Generative AI creates new text, images or code.",
     "creates new text"),
]

store = build_store(split_text(load_pdf(PDF_PATH)))

hits, rrs, grounded_list, correct_list, times = [], [], [], [], []

for question, reference, keyword in GOLDEN_SET:
    start = time.time()
    chunks = store.similarity_search(question, k=4)
    context = "\n\n".join(c.page_content for c in chunks)
    answer = ask(question, context)
    times.append(time.time() - start)

    rank = next((i for i, c in enumerate(chunks, 1) if keyword.lower() in c.page_content.lower()), None)
    hits.append(1 if rank else 0)
    rrs.append(1 / rank if rank else 0)

    grounded_list.append(llm.invoke(f"Context:\n{context}\nAnswer:\n{answer}\nIs the answer backed by the context? YES or NO.").content.strip().lower().startswith("yes"))
    correct_list.append(llm.invoke(f"Reference:\n{reference}\nAnswer:\n{answer}\nDo they match? YES or NO.").content.strip().lower().startswith("yes"))

n = len(GOLDEN_SET)
print("Hit@4:  ", sum(hits) / n)
print("MRR:    ", sum(rrs) / n)
print("Grounded:", sum(grounded_list) / n)
print("Correct: ", sum(correct_list) / n)
print("Avg cost/question (sec):", sum(times) / n)
