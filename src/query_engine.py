# src/query_engine.py
from src.unified_model import build_unified_model
from src.llm_engine import ask_llm
import re

ALLOWED_KEYWORDS = ["order", "invoice", "delivery", "payment", "product", "customer", "material", "accounting"]

def is_dataset_related(user_input: str) -> bool:
    query = user_input.lower()
    return any(k in query for k in ALLOWED_KEYWORDS)

def handle_query(user_input, data):
    user_input_lower = user_input.lower()

    if not is_dataset_related(user_input):
        return "❌ This system only answers questions related to the O2C dataset."

    df = build_unified_model(data)

    # 🔹 Hard-coded keyword detection
    if "total order" in user_input_lower:
        return f"📦 Total Orders: {df['salesOrder'].nunique()}"
    elif "not delivered" in user_input_lower:
        result = df[df['deliveryDocument'].isna()]
        return f"🚚 Orders Not Delivered: {result['salesOrder'].nunique()}"
    elif "not billed" in user_input_lower:
        result = df[df['billingDocument'].isna()]
        return f"💰 Orders Not Billed: {result['salesOrder'].nunique()}"
    elif "top product" in user_input_lower:
        top = df['material'].value_counts().head(5)
        formatted = "\n".join([f"{p}: {c}" for p, c in top.items()])
        return f"🔥 Top 5 Products by Orders:\n{formatted}"
    elif "trace flow" in user_input_lower:
        ids = re.findall(r'\d+', user_input_lower)
        if not ids:
            return "Please provide the Sales Order ID to trace."
        so_id = ids[0]
        flow = df[df['salesOrder']==so_id][['salesOrder','deliveryDocument','billingDocument','accountingDocument']].head(1)
        if flow.empty:
            return f"No complete flow found for Sales Order {so_id}"
        return f"📊 Flow for Sales Order {so_id}:\n{flow.to_string(index=False)}"

    # 🔹 LLM fallback
    intent = ask_llm(user_input_lower).lower()

    if "total_orders" in intent:
        return f"📦 Total Orders: {df['salesOrder'].nunique()}"
    elif "not_delivered" in intent:
        result = df[df['deliveryDocument'].isna()]
        return f"🚚 Orders Not Delivered: {result['salesOrder'].nunique()}"
    elif "not_billed" in intent:
        result = df[df['billingDocument'].isna()]
        return f"💰 Orders Not Billed: {result['salesOrder'].nunique()}"
    elif "top_products" in intent:
        top = df['material'].value_counts().head(5)
        formatted = "\n".join([f"{p}: {c}" for p, c in top.items()])
        return f"🔥 Top 5 Products by Orders:\n{formatted}"
    elif "trace_flow" in intent:
        ids = re.findall(r'\d+', user_input_lower)
        if not ids:
            return "Please provide the Sales Order ID to trace."
        so_id = ids[0]
        flow = df[df['salesOrder']==so_id][['salesOrder','deliveryDocument','billingDocument','accountingDocument']].head(1)
        if flow.empty:
            return f"No complete flow found for Sales Order {so_id}"
        return f"📊 Flow for Sales Order {so_id}:\n{flow.to_string(index=False)}"

    return "❌ Only O2C dataset queries allowed. Please ask about orders, deliveries, invoices, payments, products, or customers."