# ai_helpers.py
from google.genai import Client

# Initialize the client with your API key
client = Client(api_key="AIzaSyCkQHML4ms54sZJQ-aOO9bU5eBBzID2tv8")

def generate_extra_content(text: str) -> str:
    """
    Generates summary, flashcards, and multiple-choice quiz from the given text.
    """
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",  # Use Gemini 2 model
            contents=f"""
            Please do the following for this text:
            1. Summarize in 3-4 sentences.
            2. Create 5 flashcards (Q&A format).
            3. Create 5 multiple-choice quiz questions with answers.

            Text: {text}
            """
        )
        return response.text
    except Exception as e:
        return f"❌ Error generating extra content: {e}"
