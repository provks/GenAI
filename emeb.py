from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()  # reads GOOGLE_API_KEY from the .env file

def build_store(chunks):
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    store = InMemoryVectorStore.from_documents(chunks, embeddings)
    return store


# Test this step alone: python embed.py
if __name__ == "__main__":
    chunks = split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf"))
    store = build_store(chunks)
    print("Stored", len(chunks), "chunks in the vector store")