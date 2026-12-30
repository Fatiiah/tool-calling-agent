import re
import logging

from app.tools import calculator, search_tool
from app.fallback import fallback_response


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def run_agent(question):

    question_lower = question.lower()

    # Direct LLM questions
    if any(word in question_lower for word in [
        "who are you",
        "what are you",
        "explain",
        "define"
    ]):
        logging.info("Route: Direct LLM")

        return fallback_response(question)

    # Calculator route
    if any(word in question_lower for word in [
        "calculate", "sqrt", "plus", "minus",
        "multiply", "divide"
    ]) or re.search(r"\d+\s*[\+\-*/]\s*\d+", question):

        try:
            expression = question_lower

            expression = expression.replace("what is", "")
            expression = expression.replace("calculate", "")
            expression = expression.replace("?", "")
            expression = expression.replace("sqrt", "sqrt")

            result = calculator(expression.strip())

            logging.info("Route: Calculator Tool")

            return f"Calculator result: {result}"

        except Exception as error:

            logging.warning(
                f"Calculator failed: {error}. Using fallback."
            )

            logging.info("Route: LLM Fallback")

            return fallback_response(question, str(error))

    # Search route
    if any(word in question_lower for word in [
        "search", "latest", "news", "current",
        "recent", "find information"
    ]):

        try:
            result = search_tool(question)

            # Confidence check: insufficient search output
            if len(result.strip()) < 100:
                raise ValueError("Search output is insufficient.")

            logging.info("Route: Search Tool")

            return result

        except Exception as error:

            logging.warning(
                f"Search failed: {error}. Using fallback."
            )

            logging.info("Route: LLM Fallback")

            return fallback_response(question, str(error))

    # General questions
    logging.info("Route: Direct LLM")

    return fallback_response(question)
