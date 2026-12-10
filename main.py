"""FastAPI entry point."""

import traceback
from fastapi import FastAPI, HTTPException

from schemas import CustomerRequest, ChatResponse
from database import create_database, list_tickets
from agent import ask_agent

api = FastAPI(
    title="Agentic AI Customer Support",
    description="A beginner learning project using LangGraph, tools, Pydantic and SQLite.",
    version="1.0.0"
)


@api.on_event("startup")
def startup():
    create_database()


@api.get("/")
def home():
    return {
        "message": "Customer Support Agent API is running"
    }


@api.get("/health")
def health():
    return {"status": "ok"}


@api.post("/chat", response_model=ChatResponse)
def chat(customer: CustomerRequest):
    try:
        print("Customer request received")

        answer = ask_agent(
            customer.customer_name,
            customer.order_id,
            customer.message
        )

        print("Agent response generated successfully")

        return ChatResponse(
            customer=customer.customer_name,
            order_id=customer.order_id,
            answer=answer
        )

    except Exception as exc:
        print("\nERROR IN CHAT ENDPOINT:")
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )


@api.get("/tickets")
def tickets():
    return {"tickets": list_tickets()}