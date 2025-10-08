

from docx import Document
import fitz  # PyMuPDF

def parse_resume(file_path: str) -> str:
    text = ""
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    elif file_path.endswith(".pdf"):
        pdf_doc = fitz.open(file_path)
        for page in pdf_doc:
            text += page.get_text()
    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    print(text)
    return text
