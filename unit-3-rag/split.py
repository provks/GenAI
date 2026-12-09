from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=5)
    chunks = splitter.create_documents([text])
    return chunks


# Test this step alone: python split.py
if __name__ == "__main__":
    chunks = split_text(load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf"))
    print("Number of chunks:", len(chunks))
    print(chunks[0].page_content)