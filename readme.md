# AI Tool-Calling Agent with Fallback Logic

## Overview

A simple AI agent built with Python, LangChain, and Google Gemini. The agent uses external tools to handle user queries and implements fallback logic to ensure reliable responses when tools fail or are unavailable.

## Features

- **Calculator Tool:** Performs mathematical calculations.
- **Search Tool:** Retrieves relevant information from the internet.
- **Tool Selection:** Routes user queries to appropriate tools.
- **Fallback Logic:** Uses the LLM to generate alternative responses when a tool fails.
- **Error Handling:** Handles tool execution errors.
- **Logging:** Records whether responses come from an external tool or LLM fallback.

## Technologies Used

- Python
- Google Gemini API
- LangChain
- DuckDuckGo Search
- Python Logging

## Project Structure

```text
tool-calling-agent/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── tools.py
│   ├── agent.py
│   └── fallback.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd tool-calling-agent
   ```

2. Create and activate a virtual environment.

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key
   ```

5. Run the application:

   ```bash
   python -m app.main
   ```

## Testing

The agent can be tested with the following queries:

| Test Query | Expected Behaviour |
|---|---|
| What is sqrt(144) + 5? | Calculator returns 17 |
| Search for AI trends in 2026 | Search tool retrieves information |
| Search 404 test | Simulated tool failure triggers LLM fallback |
| Who are you? | LLM responds directly |

## Fallback Mechanism

When a tool encounters an error or returns insufficient results, the agent catches the exception and switches to the Gemini LLM to generate an alternative response.

The application also logs the execution route, making it easier to monitor tool usage and fallback behaviour.

## Conclusion

This project demonstrates how external tools can extend AI agent capabilities and how fallback mechanisms improve reliability. It introduces important concepts in tool integration, agent routing, error handling, and LLM-based response generation.
