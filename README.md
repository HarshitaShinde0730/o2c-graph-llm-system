# 🔥 O2C Graph + LLM Query System

## 📌 Overview

This project builds a **Graph-Based Data Modeling and Query System** for Order-to-Cash (O2C) business processes.

In real-world systems, data is fragmented across multiple tables such as:

* Orders
* Deliveries
* Invoices
* Payments

This project unifies that data into a **connected graph** and provides a **natural language query interface powered by an LLM**.

---

## 🧠 Architecture

The system follows a modular architecture:

### 1️⃣ Data Layer

* Raw CSV/JSON datasets are loaded
* Cleaned and normalized using a unified schema

### 2️⃣ Graph Layer

* Nodes represent business entities:

  * Orders
  * Deliveries
  * Invoices
  * Payments
  * Products
  * Customers
* Edges represent relationships:

  * Order → Delivery
  * Delivery → Invoice
  * Invoice → Payment

### 3️⃣ Unified Model

* Data is merged into a single dataframe
* Enables fast querying and analytics

### 4️⃣ Query Engine

* Hybrid approach:

  * Rule-based intent detection
  * LLM-assisted understanding
* Converts natural language → structured operations

### 5️⃣ UI Layer

* Built using Streamlit
* Features:

  * Interactive graph visualization (Pyvis)
  * Chat interface for queries
  * Metrics dashboard

---

## 🚀 Features

* 📊 Graph-based visualization of O2C flow
* 🔗 End-to-end traceability (Order → Payment)
* 💬 Natural language query interface
* ⚡ Fast query execution using pandas
* 🛡️ Guardrails to restrict out-of-domain queries
* 🎨 Clean and interactive UI

---

## 💬 Example Queries

* "total orders"
* "top products"
* "not delivered orders"
* "not billed orders"
* "trace flow"

---

## 🛡️ Guardrails

The system is restricted to O2C dataset queries only.

Example:

> Input: "Who is the Prime Minister of India?"
> Output: "This system is designed to answer dataset-related queries only."

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pyvis (Graph Visualization)
* Pandas
* LLM API (Gemini / Groq / OpenRouter)

---

## ⚙️ How to Run

### 1️⃣ Clone repository

```bash
git clone https://github.com/HarshitaShinde0730/o2c-graph-llm-system.git
cd o2c-graph-llm-system
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run application

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
├── app.py
├── src/
│   ├── data_loader.py
│   ├── graph_builder.py
│   ├── unified_model.py
│   ├── query_engine.py
│   ├── llm_engine.py
├── data/
├── requirements.txt
├── README.md
```

---

## 🤖 LLM Strategy

* Used LLM for intent detection
* Combined with rule-based mapping for reliability
* Ensures:

  * deterministic outputs
  * no hallucination
  * fast execution

---

## 📈 Design Decisions

* **Graph model** → better relationship tracing
* **Pandas over DB** → faster prototyping
* **Hybrid query system** → balance of flexibility + control
* **Streamlit UI** → rapid development

---

## ⚠️ Limitations

* Limited query coverage (can be extended)
* Works on structured dataset only
* No real-time data ingestion

---

## 🚀 Future Improvements

* Full NL → SQL/Graph query generation
* Node highlighting in graph
* Advanced graph analytics
* Streaming LLM responses
* Conversation memory

---

## 📸 Demo

👉 https://drive.google.com/file/d/1saqBtvpaGhQwmUyYBCuZEAuI3zvYWHac/view?usp=sharing

---

## 📜 AI Usage

AI tools were used for:

* Code generation
* Debugging
* UI improvements
* Query logic refinement

---

## 🙌 Conclusion

This project demonstrates how fragmented enterprise data can be unified into a **graph system** and queried using **natural language interfaces**, enabling better visibility and decision-making.

---
