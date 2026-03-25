import google.generativeai as genai
import os
from dotenv import load_dotenv

# 🔑 Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 🔥 Model
model = genai.GenerativeModel("gemini-1.5-flash")


def ask_llm(user_query):

    prompt = f"""
    You are a data assistant for an Order-to-Cash system.

    Convert the user query into ONE of these intents:

    1. total_orders
    2. not_delivered
    3. not_billed
    4. top_products
    5. trace_flow

    Only return the intent name. No explanation.

    Query: {user_query}
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip().lower()

    except Exception as e:
        return f"error: {str(e)}"