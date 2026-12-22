
import pymupdf
from docx import Document
from pathlib import Path


# Extract text from PDF files
def extract_pdf_text(file_path):

    pdf = pymupdf.open(file_path)

    text = ""

    for page in pdf:
        text += page.get_text("text") + "\n"

    pdf.close()

    return text


# Extract text from Word documents
def extract_docx_text(file_path):

    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    # Extract text from tables as well
    for table in document.tables:
        for row in table.rows:
            text += " | ".join(
                cell.text for cell in row.cells
            ) + "\n"

    return text


# Extract text from TXT files
def extract_txt_text(file_path):

    with open(file_path, "r", encoding="utf-8",
              errors="replace") as file:
        text = file.read()

    return text


# Main document extraction function
def extract_text(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("Document not found!")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        text = extract_pdf_text(file_path)

    elif extension == ".docx":
        text = extract_docx_text(file_path)

    elif extension == ".txt":
        text = extract_txt_text(file_path)

    else:
        raise ValueError("Unsupported file format!")

    if not text.strip():
        raise ValueError(
            "No text found in document. "
            "It may be a scanned PDF requiring OCR."
        )

    return text.strip()
