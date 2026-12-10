"""Optional Streamlit chat interface. Start the FastAPI server first."""
import requests
import streamlit as st

st.set_page_config(page_title="AI Customer Support", page_icon="🤖")
st.title("🤖 Agentic AI Customer Support")
st.caption("Learning demo: fictional sample orders and policies.")

API_URL = st.sidebar.text_input("API URL", "http://127.0.0.1:8000")

name = st.text_input("Customer name", "Balaji")
order_id = st.text_input("Order ID", "ORD101")
message = st.text_area("How can we help?", "Where is my order?")

if st.button("Ask support agent", type="primary"):
    if not name.strip() or not order_id.strip() or not message.strip():
        st.warning("Please complete all fields.")
    else:
        try:
            response = requests.post(
                f"{API_URL}/chat",
                json={
                    "customer_name": name,
                    "order_id": order_id,
                    "message": message
                },
                timeout=90
            )
            response.raise_for_status()
            st.success(response.json()["answer"])
        except requests.RequestException as exc:
            st.error(f"Could not contact the API: {exc}")

if st.button("View support tickets"):
    try:
        response = requests.get(f"{API_URL}/tickets", timeout=15)
        response.raise_for_status()
        st.json(response.json())
    except requests.RequestException as exc:
        st.error(f"Could not retrieve tickets: {exc}")
