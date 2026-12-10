"""LangGraph agent: LLM decides whether to answer or call a tool."""
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

from config import OPENAI_API_KEY, MODEL_NAME
from tools import TOOLS

SYSTEM_PROMPT = """You are a friendly customer-support agent for a fictional online shop.
The customer name, order ID, and message are included in the user's message.
Rules:
- Use check_order when the customer asks about an order's status or delivery.
- Use search_policy for return, refund, or shipping policy questions.
- If the order is missing, the issue is unresolved, or the customer explicitly asks
  for a human, use create_support_ticket. Pass the customer's name and order ID
  from the conversation, and briefly describe the issue.
- Never invent order details or policy information.
- Do not claim a ticket was created unless the ticket tool confirms it.
- Explain the result clearly and politely.
- Tools in this demo use fictional sample order data; do not imply access to a
  real retailer's systems.
"""

def build_agent():
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. Configure your .env file.")

    model = ChatOpenAI(
        model=MODEL_NAME,
        api_key=OPENAI_API_KEY,
        temperature=0
    ).bind_tools(TOOLS)

    def agent_node(state: MessagesState):
        response = model.invoke(
            [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
        )
        return {"messages": [response]}

    graph = StateGraph(MessagesState)
    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(TOOLS))
    graph.add_edge(START, "agent")
    graph.add_conditional_edges("agent", tools_condition)
    graph.add_edge("tools", "agent")

    return graph.compile(checkpointer=MemorySaver())

# Build lazily when the API first needs it.
_agent = None

def get_agent():
    global _agent
    if _agent is None:
        _agent = build_agent()
    return _agent

def ask_agent(customer_name: str, order_id: str, message: str) -> str:
    agent = get_agent()
    user_message = (
        f"Customer name: {customer_name}\n"
        f"Order ID: {order_id}\n"
        f"Customer message: {message}"
    )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_message}]},
        config={"configurable": {"thread_id": f"{customer_name}:{order_id}"}}
    )
    return str(result["messages"][-1].content)
