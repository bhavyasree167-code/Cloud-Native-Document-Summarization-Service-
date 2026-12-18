
import fitz


def extract_text_from_pdf(file_content: bytes) -> str:
    """
    Extract text from an uploaded PDF file.
    """

    try:
        document = fitz.open(
            stream=file_content,
            filetype="pdf"
        )

        extracted_text = []

        for page in document:
            page_text = page.get_text()
            extracted_text.append(page_text)

        document.close()

        full_text = "\n".join(extracted_text).strip()

        if not full_text:
            raise ValueError(
                "No readable text found in this PDF."
            )

        return full_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "Unable to read the PDF document."
        ) from error
