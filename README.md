# Agentic AI Customer Support System

A beginner-friendly learning project demonstrating:
- Python modules and functions
- Pydantic request validation
- LLM tool calling
- LangGraph agent/tool routing
- In-memory conversation checkpointing
- FastAPI REST endpoints
- SQLite support-ticket storage
- Optional Streamlit UI

## Important demo limitations

This project uses fictional local order records (`ORD101`–`ORD103`) and sample policy data. It is not connected to a real retailer. The LLM API requires an API key and may incur usage charges. Never put real customer data or secrets in this learning project.

## 1. Requirements

- Python 3.11 or newer
- An OpenAI API key with access to the model configured in `.env`

## 2. Setup

### Windows PowerShell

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

Edit `.env` and add your API key. Do not commit `.env`.

## 3. Run the backend

```bash
uvicorn main:api --reload
```

Open http://127.0.0.1:8000/docs

## 4. Test the API

POST `/chat` with:

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD101",
  "message": "Where is my order?"
}
```

Try a policy question:

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD101",
  "message": "What is your return policy?"
}
```

Try a ticket request:

```json
{
  "customer_name": "Balaji",
  "order_id": "ORD999",
  "message": "My order is missing. Please create a support ticket for a human."
}
```

GET `/tickets` lists saved support tickets.

## 5. Run the optional UI

Keep the API server running in one terminal. In a second terminal:

```bash
streamlit run app.py
```

## 6. Understand the files

- `config.py`: reads environment configuration.
- `schemas.py`: validates incoming API data.
- `database.py`: creates and queries SQLite tickets.
- `tools.py`: defines functions the LLM can call.
- `agent.py`: defines the LangGraph agent and tool-routing workflow.
- `main.py`: exposes REST API endpoints.
- `app.py`: optional Streamlit frontend.
- `data/policies.json`: sample company policy knowledge.

## 7. Learning flow

Customer request -> Pydantic validation -> FastAPI -> LangGraph agent ->
LLM decides whether a tool is needed -> ToolNode executes the tool ->
agent reads tool result -> final answer.

## 8. Production improvements to study next

- Replace sample order dictionary with an authenticated order-service API.
- Add authentication, authorization, rate limiting and input/output safeguards.
- Add persistent checkpoint storage instead of in-memory MemorySaver.
- Add human approval before refunds or other consequential actions.
- Add automated tests and structured logging.
- Use a proper document retrieval pipeline for larger policy collections.
