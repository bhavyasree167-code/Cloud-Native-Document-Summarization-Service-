
import os
import json

from dotenv import load_dotenv
from google import genai


# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

if not MODEL_NAME or MODEL_NAME == "your_approved_model_name":
    raise RuntimeError("Please configure GEMINI_MODEL in .env")

client = genai.Client(api_key=API_KEY)


# Maximum text size for each processing chunk
CHUNK_SIZE = 12000


def split_text(text: str) -> list[str]:
    """Split long documents into smaller chunks."""
    return [
        text[i:i + CHUNK_SIZE]
        for i in range(0, len(text), CHUNK_SIZE)
    ]


def generate_response(prompt: str) -> dict:
    """Send a prompt to Gemini and return JSON."""

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        result = response.text.strip()

        # Remove Markdown code fences if present
        if result.startswith("```"):
            result = result.replace("```json", "", 1)
            result = result.rsplit("```", 1)[0].strip()

        return json.loads(result)

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "Gemini returned an invalid JSON response."
        ) from error

    except Exception as error:
        raise RuntimeError(
            "Gemini API request failed."
        ) from error


def summarize_text(text: str) -> dict:
    """
    Generate a document summary and important key points.
    Supports long documents through chunk processing.
    """

    if not text or not text.strip():
        raise ValueError("PDF extracted text is empty.")

    chunks = split_text(text)

    chunk_summaries = []

    # Summarize each chunk
    for index, chunk in enumerate(chunks, start=1):

        prompt = f"""
        Summarize the following part of a document.

        Part: {index} of {len(chunks)}

        Return only valid JSON in this format:
        {{
            "summary": "Short summary",
            "key_points": ["Point 1", "Point 2"]
        }}

        Document text:
        {chunk}
        """

        result = generate_response(prompt)

        if not isinstance(result, dict):
            raise RuntimeError("Invalid Gemini response format.")

        if not isinstance(result.get("summary"), str):
            raise RuntimeError("Summary is missing or invalid.")

        if not isinstance(result.get("key_points"), list):
            raise RuntimeError("Key points are missing or invalid.")

        chunk_summaries.append(
            {
                "summary": result["summary"],
                "key_points": result["key_points"]
            }
        )

    # Combine all chunk summaries
    combined_content = json.dumps(chunk_summaries)

    final_prompt = f"""
    Create one meaningful overall summary of this document.

    Also generate 5 to 7 important key points.

    Return ONLY valid JSON in this exact format:
    {{
        "summary": "Short overall summary",
        "key_points": ["Point 1", "Point 2"]
    }}

    Combined document information:
    {combined_content}
    """

    final_result = generate_response(final_prompt)

    if not isinstance(final_result, dict):
        raise RuntimeError("Invalid final response.")

    if not isinstance(final_result.get("summary"), str):
        raise RuntimeError("Final summary is invalid.")

    if not isinstance(final_result.get("key_points"), list):
        raise RuntimeError("Final key points are invalid.")

    return {
        "summary": final_result["summary"],
        "key_points": final_result["key_points"]
    }
