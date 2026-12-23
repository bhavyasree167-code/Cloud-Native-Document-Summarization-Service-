
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.pdf_service import extract_text_from_pdf
from app.database import (
    save_summary,
    get_all_summaries,
    save_document,
    get_all_documents,
    get_document_by_id
)

from app.schemas import SummaryCreate

router = APIRouter()


@router.post("/api/extract-pdf")
async def extract_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be smaller than 10 MB."
        )

    try:
        extracted_text = extract_text_from_pdf(content)

        document_id = save_document(
            file.filename or "Untitled.pdf",
            extracted_text
        )

        return {
            "document_id": document_id,
            "filename": file.filename,
            "extracted_text": extracted_text,
            "status": "success",
            "message": "PDF extracted and saved successfully."
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.get("/api/documents")
def document_history():
    return get_all_documents()

@router.get("/api/documents/{document_id}")
def get_document_details(document_id: int):

    document = get_document_by_id(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return document


@router.post("/api/save-summary")
def create_summary(data: SummaryCreate):

    summary_id = save_summary(
        data.filename,
        data.summary,
        data.key_points
    )

    return {
        "message": "Summary saved successfully",
        "id": summary_id
    }


@router.get("/api/summaries")
def summary_history():
    return get_all_summaries()
