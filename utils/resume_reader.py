
import pymupdf
from docx import Document
from pathlib import Path


def extract_text_from_pdf(resume_path):
    text = ""

    with pymupdf.open(resume_path) as pdf:
        for page in pdf:
            text += page.get_text()

    return text


def extract_text_from_docx(resume_path):
    document = Document(resume_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_resume_text(resume_path):

    file_extension = Path(resume_path).suffix.lower()

    if file_extension == ".pdf":
        return extract_text_from_pdf(resume_path)

    elif file_extension == ".docx":
        return extract_text_from_docx(resume_path)

    else:
        raise ValueError("Unsupported resume format")
