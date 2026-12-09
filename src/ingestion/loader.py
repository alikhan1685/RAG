from pathlib import Path
from pypdf import PdfReader
from docx import Document as DocxDocument
def load_pdf(file_path):  # -> Loads a PDF document.
    documents = []  # -> Creates an empty list to store extracted pages.
    reader = PdfReader(file_path)  # -> Opens the PDF file.
    for page_number, page in enumerate(reader.pages, start=1):  # -> Loops through pages, starting from page 1.
        text = page.extract_text() or ""  # -> Extracts text; uses empty string if None.
        if text.strip():  # -> Checks whether the page contains text.
            documents.append({  # -> Adds extracted text and metadata to the list.
                "text": text,  # -> Stores page content.
                "metadata": {  # -> Stores page information.
                    "source": Path(file_path).name,  # -> Gets PDF filename.
                    "page": page_number,  # -> Stores current page number.
                    "file_type": "pdf"  # -> Identifies file format.
                }
            })
    return documents  # -> Returns all extracted pages with metadata.
def load_docx(file_path):  # -> Loads a Word document.
    doc = DocxDocument(file_path)  # -> Opens the DOCX file.
    text = "\n".join(  # -> Combines paragraphs with line breaks.
        paragraph.text  # -> Extracts paragraph text.
        for paragraph in doc.paragraphs  # -> Loops through all paragraphs.
        if paragraph.text.strip()  # -> Skips empty paragraphs.
    )
    if not text.strip():  # -> Checks if extracted text is empty.
        return []  # -> Returns an empty list.
    return [{  # -> Returns text and metadata.
        "text": text,  # -> Stores extracted content.
        "metadata": {  # -> Stores document information.
            "source": Path(file_path).name,  # -> Gets filename.
            "page": None,  # -> Page number is unavailable.
            "file_type": "docx"  # -> Identifies file format.
        }
    }]
def load_text(file_path):  # -> Loads TXT or Markdown files.
    text = Path(file_path).read_text(encoding="utf-8")  # -> Reads file content.

    if not text.strip():  # -> Checks whether the file is empty.
        return []  # -> Returns an empty list.

    return [{  # -> Returns extracted text with metadata.
        "text": text,  # -> Stores file content.
        "metadata": {  # -> Stores file information.
            "source": Path(file_path).name,  # -> Gets filename.
            "page": None,  # -> Page number is unavailable.
            "file_type": Path(file_path).suffix[1:].lower()  # -> Gets file extension.
        }
    }]
def load_document(file_path):  # -> Loads a document based on its file extension.
    extension = Path(file_path).suffix.lower()  # -> Gets the file extension.
    if extension == ".pdf":  # -> Checks if the file is PDF.
        return load_pdf(file_path)  # -> Calls PDF loader.
    elif extension == ".docx":  # -> Checks if the file is DOCX.
        return load_docx(file_path)  # -> Calls Word loader.
    elif extension in [".txt", ".md"]:  # -> Checks if the file is TXT or Markdown.
        return load_text(file_path)  # -> Calls text loader.
    else:  # -> Handles unsupported file formats.
        raise ValueError(f"Unsupported file format: {extension}")  # -> Raises an error.