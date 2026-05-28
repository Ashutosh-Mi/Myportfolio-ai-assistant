from pathlib import Path
from pypdf import PdfReader


# READ TEXT FROM PDF OR TXT FILE
def extract_text(file_path):
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text

    if suffix == ".txt":
        return file_path.read_text(encoding="utf-8")

    raise ValueError(f"Unsupported file type: {suffix}")


# SPLIT TEXT INTO SMALL CHUNKS
def split_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)

    return chunks