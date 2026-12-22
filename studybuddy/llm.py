
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

MODEL_NAME = "openai/gpt-oss-120b"

def get_llm(temperature: float = 0.0) -> ChatGroq:
    """Create a Groq chat model using the API key from the local .env file."""
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Add your key to a .env file in the project folder."
        )

    return ChatGroq(
        model=MODEL_NAME,
        temperature=temperature,
        groq_api_key=api_key,
    )