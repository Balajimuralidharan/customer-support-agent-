# 🤖 Agentic AI Customer Support System

A beginner-friendly **Agentic AI Customer Support System** built with Python, LangGraph, LangChain, FastAPI, OpenAI, and SQLite.

This project demonstrates how AI agents can understand customer requests, call tools, retrieve information, and create support tickets.

## 🚀 Key Features

- Python modules and functions
- Pydantic request validation
- LLM tool calling
- LangGraph agent and tool routing
- In-memory conversation checkpointing
- FastAPI REST API endpoints
- SQLite support-ticket storage
- Optional Streamlit user interface

## ⚠️ Important Demo Limitations

- Uses fictional local order records (`ORD101`–`ORD103`) and sample policy data.
- Not connected to any real retailer or live order-management system.
- Requires an OpenAI API key, and API usage may incur charges.
- Never use real customer information or commit API keys and secrets to this learning project.

## 1. Requirements

- Python 3.11 or newer
- OpenAI API key with access to the model configured in `.env`

## 2. Installation and Setup

### Windows PowerShell

Run these commands one by one:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Configure your API key:**

Open `.env` and add your OpenAI API key.

```env
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4o-mini
```

Keep `.env` private. Never upload it to GitHub.

## 3. Run the Backend

Start the FastAPI server:

```bash
uvicorn main:api --reload
```

Open the interactive API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 4. Test the API

Use the `POST /chat` endpoint.

**Example 1: Order Tracking**

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD101",
  "message": "Where is my order?"
}
```

**Example 2: Policy Search**

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD101",
  "message": "What is your return policy?"
}
```

**Example 3: Create a Support Ticket**

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD999",
  "message": "My order is missing. Please create a support ticket for a human."
}
```

Use `GET /tickets` to view saved support tickets.

## 5. Run the Optional Streamlit UI

Keep the FastAPI server running in the first terminal.

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

## 6. Project Structure

```text
customer-support-agent/
│
├── data/
│   └── policies.json
│
├── .env.example
├── .gitignore
├── README.md
├── agent.py
├── app.py
├── config.py
├── database.py
├── main.py
├── requirements.txt
├── schemas.py
├── test_openai.py
└── tools.py
```

## 7. Understand the Main Files

| File | Description |
|---|---|
| `config.py` | Loads application configuration and environment variables. |
| `schemas.py` | Validates incoming API requests using Pydantic. |
| `database.py` | Creates and queries the SQLite support-ticket database. |
| `tools.py` | Defines tools the AI agent can execute. |
| `agent.py` | Implements the LangGraph agent and tool-routing workflow. |
| `main.py` | Exposes the FastAPI REST API endpoints. |
| `app.py` | Provides the optional Streamlit frontend. |
| `data/policies.json` | Contains sample company policy information. |

## 8. AI Agent Workflow

```text
Customer Request
       ↓
Pydantic Validation
       ↓
FastAPI Backend
       ↓
LangGraph Agent
       ↓
LLM Decides Whether a Tool Is Needed
       ↓
ToolNode Executes the Tool
       ↓
Agent Processes Tool Results
       ↓
Final Customer Response
```

## 9. Future Production Improvements

- Integrate authenticated order-service APIs instead of fictional sample records.
- Implement authentication, authorization, rate limiting, and input/output safeguards.
- Add persistent checkpoint storage instead of in-memory `MemorySaver`.
- Introduce human approval before refunds or other consequential actions.
- Add automated tests and structured logging.
- Implement a document retrieval pipeline for larger policy collections.

## 🎯 Project Objective

The objective of this project is to understand how **Agentic AI systems** work by combining LLMs, tool calling, LangGraph workflows, REST APIs, and database operations in a practical customer-support application.

---

**Built with Python, LangGraph, LangChain, FastAPI, OpenAI, and SQLite.**
