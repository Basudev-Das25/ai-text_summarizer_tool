#API endpoint for summarization

from app.utils.pdf_extractor import extract_text_from_pdf
from fastapi import APIRouter, UploadFile, File, Form
from app.services.summarizer import generate_summary

#Create router
router = APIRouter()

#POST endpoint
@router.post("/summarize")
async def summarize_text(
    text:str = Form(None),
    file: UploadFile = File(None),
    model: str = Form("auto"),
    preference: str = Form("balanced")
):
    """
    API endpoint to summarize text

    Workflow:
    Request -> Service Layer -> Return Response

    API supports model selection:
    - bart (default)
    - t5

    Accept either:
    -raw text
    - PDF file
    """

    #Validate input
    if not text and not file:
        return {"error": "Provide either text or a PDF file"}

    #Extract text form PDF if file provided
    if file:
        text = extract_text_from_pdf(file)

    result = generate_summary(
        text,
        model,
        preference
    )

    return result