import pdfplumber
import docx
from io import BytesIO
import logging
from src.utils.errors import InputProcessingError
from src.config import MAX_CHARS_PER_DOC

def extract_text_from_pdf(file_obj) -> str:
    try:
        text = ""
        with pdfplumber.open(file_obj) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()
    except Exception as e:
        logging.error(f"Error extracting PDF: {e}")
        return ""

def extract_text_from_docx(file_obj) -> str:
    try:
        doc = docx.Document(file_obj)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text.strip()
    except Exception as e:
        logging.error(f"Error extracting DOCX: {e}")
        return ""

def process_uploaded_file(uploaded_file) -> str:
    """Dispatches to the correct extractor based on file type."""
    try:
        content = ""
        if uploaded_file.type == "application/pdf":
            content = extract_text_from_pdf(uploaded_file)
        elif uploaded_file.type in ["application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/msword"]:
            content = extract_text_from_docx(uploaded_file)
        elif uploaded_file.type in ["text/plain", "text/markdown"]:
            content = str(uploaded_file.read(), "utf-8")
        else:
            return f"[Unsupported file type: {uploaded_file.type}]"

        if len(content) > MAX_CHARS_PER_DOC:
            return content[:MAX_CHARS_PER_DOC] + f"\n... [Truncated after {MAX_CHARS_PER_DOC} chars]"
        
        return content
    except Exception as e:
        raise InputProcessingError(f"Failed to process {uploaded_file.name}: {str(e)}")

