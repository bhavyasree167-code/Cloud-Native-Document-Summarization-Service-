
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.pdf_service import extract_text_from_pdf
from app.services.ai_service import generate_summary

from app.database import (
    save_summary,
    get_all_summaries,
    save_document,
    get_all_documents,
    get_document_by_id
)

from app.schemas import SummaryCreate


router = APIRouter()


# ==========================================
# PDF EXTRACTION
# ==========================================

@router.post("/api/extract-pdf")
async def extract_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        extracted_text = extract_text_from_pdf(contents)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF."
            )

        document_id = save_document(
            file.filename,
            extracted_text
        )

        return {
            "document_id": document_id,
            "filename": file.filename,
            "extracted_text": extracted_text,
            "status": "success",
            "message": "PDF extracted and saved successfully."
        }

    except HTTPException:
        raise

    except Exception as error:
        print(f"PDF extraction error: {error}")

        raise HTTPException(
            status_code=500,
            detail="PDF extraction failed."
        )


# ==========================================
# GET ALL DOCUMENTS
# ==========================================

@router.get("/api/documents")
def get_documents():

    try:
        documents = get_all_documents()

        return documents

    except Exception as error:
        print(f"Document retrieval error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve documents."
        )


# ==========================================
# GET DOCUMENT BY ID
# ==========================================

@router.get("/api/documents/{document_id}")
def get_document(document_id: int):

    try:
        document = get_document_by_id(document_id)

        if document is None:
            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        return document

    except HTTPException:
        raise

    except Exception as error:
        print(f"Document retrieval error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve document."
        )


# ==========================================
# GENERATE AI SUMMARY USING GEMINI
# ==========================================

@router.post("/api/generate-summary/{document_id}")
def generate_document_summary(document_id: int):

    document = get_document_by_id(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    try:
        result = generate_summary(
            document["extracted_text"]
        )

        summary_text = result
        key_points = ""

        if "KEY POINTS:" in result:
            parts = result.split("KEY POINTS:", 1)

            summary_text = (
                parts[0]
                .replace("SUMMARY:", "")
                .strip()
            )

            key_points = parts[1].strip()

        summary_id = save_summary(
            document["filename"],
            summary_text,
            key_points
        )

        return {
            "document_id": document_id,
            "summary_id": summary_id,
            "filename": document["filename"],
            "generated_summary": summary_text,
            "key_points": key_points,
            "status": "success",
            "message": "Summary generated and saved successfully."
        }

    except Exception as error:
        print(f"Summary generation error: {error}")

        raise HTTPException(
            status_code=500,
            detail="AI summary generation failed. Please try again."
        )


# ==========================================
# SAVE SUMMARY MANUALLY
# ==========================================

@router.post("/api/save-summary")
def create_summary(summary: SummaryCreate):

    try:
        summary_id = save_summary(
            summary.filename,
            summary.summary,
            summary.key_points
        )

        return {
            "summary_id": summary_id,
            "status": "success",
            "message": "Summary saved successfully."
        }

    except Exception as error:
        print(f"Save summary error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to save summary."
        )


# ==========================================
# GET ALL SAVED SUMMARIES
# ==========================================

@router.get("/api/summaries")
def get_summaries():

    try:
        summaries = get_all_summaries()

        return summaries

    except Exception as error:
        print(f"Summary retrieval error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve summaries."
        )
