
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()


def generate_summary(text: str):

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing in environment variables."
        )

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

    prompt = f"""
    Analyze the following document.

    Return the response in this format:

    SUMMARY:
    Write a clear and concise summary of the document.

    KEY POINTS:
    - Important point 1
    - Important point 2
    - Important point 3

    Document:
    {text}
    """

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return response.text
