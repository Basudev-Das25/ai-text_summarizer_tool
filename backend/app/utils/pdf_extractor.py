#Extract text from PDF files
import PyPDF2

def extract_text_from_pdf(file):
    """
    Extract text from uploaded PDF file

    Args:
        file: UploadFile object

    Returns:
        str: extracted text
    """

    reader = PyPDF2.PdfReader(file.file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""
    
    return text.strip()