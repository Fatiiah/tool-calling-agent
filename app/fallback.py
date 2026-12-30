from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3
)

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Answer questions clearly and accurately.
When external tools are unavailable, provide
the best response you can using your knowledge.

Do not pretend that you performed an internet
search when you did not.
"""


def fallback_response(question, error=None):

    prompt = f"""
    {SYSTEM_PROMPT}

    User question: {question}

    Tool error (if any): {error}

    Provide a helpful response.
    """

    response = model.invoke(prompt)

    return response.content
