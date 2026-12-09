from pypdf import PdfReader


def load_pdf(path):
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


# Test this step alone: python load.py
if __name__ == "__main__":
    text = load_pdf("/Users/abhijain/Desktop/langchain/sample.pdf/digital.pdf")
    print("Characters extracted:", len(text))
    print(text[:500])
