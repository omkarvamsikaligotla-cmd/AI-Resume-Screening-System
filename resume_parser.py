

import os
import pymupdf
from docx import Document


def extract_text_from_pdf(file_path):

    text = ""

    with pymupdf.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()

    return text


def extract_text_from_docx(file_path):

    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_resume_text(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError("Resume file not found!")

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
