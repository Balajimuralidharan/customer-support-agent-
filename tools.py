"""Tools the LLM agent can call. Demo order data is local and fictional."""
import json
from pathlib import Path
from langchain_core.tools import tool
from database import save_ticket

ORDERS = {
    "ORD101": {"status": "Shipped", "estimated_delivery": "Tomorrow"},
    "ORD102": {"status": "Processing", "estimated_delivery": "In 3 days"},
    "ORD103": {"status": "Delivered", "estimated_delivery": "Delivered yesterday"},
}

POLICY_FILE = Path(__file__).parent / "data" / "policies.json"

@tool
def check_order(order_id: str) -> str:
    """Look up a demo order by its order ID and return its current status."""
    order = ORDERS.get(order_id.strip().upper())
    if not order:
        return f"No demo order was found for {order_id}. Do not guess its status."
    return json.dumps({"order_id": order_id.upper(), **order})

@tool
def search_policy(topic: str) -> str:
    """Search the company's return, refund, or shipping policy."""
    with POLICY_FILE.open("r", encoding="utf-8") as file:
        policies = json.load(file)
    topic_lower = topic.lower()
    matches = {
        key: value for key, value in policies.items()
        if key in topic_lower or topic_lower in key
    }
    if not matches:
        matches = policies
    return json.dumps(matches, ensure_ascii=False)

@tool
def create_support_ticket(customer_name: str, order_id: str, issue: str) -> str:
    """Create a support ticket when the issue needs human follow-up."""
    ticket_id = save_ticket(customer_name, order_id, issue)
    return f"Support ticket #{ticket_id} created with status OPEN."

TOOLS = [check_order, search_policy, create_support_ticket]
