# 🤖 AI Coding Logs

## 📌 Overview

This document captures how AI tools were used throughout the development of the **O2C Graph + LLM Query System**.

The goal was not just to generate code, but to iteratively refine architecture, debug issues, and improve system design.

---

## 🧠 Approach to Using AI

AI was used as a **collaborative assistant** for:

* Breaking down the problem
* Designing architecture
* Debugging errors
* Improving UI/UX
* Refining query logic

A structured iteration approach was followed:

> Problem → Prompt → Output → Evaluation → Refinement

---

## 🔹 Phase 1: Problem Understanding

### Prompt

* "How to model O2C data as a graph?"
* "Best way to connect orders, deliveries, invoices, payments?"

### Outcome

* Identified entities as nodes
* Defined relationships as edges
* Decided to use a graph-based representation instead of flat tables

---

## 🔹 Phase 2: Graph Construction

### Prompt

* "How to build a graph using Python for relational data?"
* "Best library for graph visualization in Streamlit?"

### Outcome

* Used NetworkX for graph modeling
* Used Pyvis for visualization
* Designed node types and relationships

---

## 🔹 Phase 3: Data Modeling

### Prompt

* "How to combine multiple datasets into a unified model?"
* "Efficient way to join orders, deliveries, invoices?"

### Outcome

* Built a unified dataframe using pandas
* Enabled efficient querying and filtering
* Reduced complexity in query execution

---

## 🔹 Phase 4: Query Engine Development

### Prompt

* "How to convert natural language to structured queries?"
* "How to map user intent to dataframe operations?"

### Outcome

* Implemented hybrid approach:

  * Rule-based intent mapping
  * LLM-assisted interpretation
* Created query handlers for:

  * total orders
  * top products
  * incomplete flows

---

## 🔹 Phase 5: LLM Integration

### Prompt

* "How to use LLM for intent detection?"
* "How to restrict hallucination in LLM responses?"

### Outcome

* LLM used only for intent classification
* Final answers generated from actual data
* Avoided direct LLM-generated answers

---

## 🔹 Phase 6: Guardrails

### Prompt

* "How to restrict irrelevant queries?"

### Outcome

* Added domain validation
* Rejected out-of-scope questions with a fixed response:

  > "This system is designed to answer dataset-related queries only."

---

## 🔹 Phase 7: UI Development

### Prompt

* "How to build a clean UI in Streamlit?"
* "How to improve visual appeal?"

### Outcome

* Built dashboard layout
* Added metrics cards
* Integrated graph + chat interface

---

## 🔹 Phase 8: Debugging & Optimization

### Issues Faced

* UI not visible due to CSS conflicts
* Graph overlap and poor colors
* GitHub push failures due to large files

### Prompts Used

* "Why is Streamlit UI not rendering properly?"
* "How to fix Git large file push issue?"

### Fixes

* Simplified CSS and improved contrast
* Adjusted graph physics and styling
* Removed venv and large files from git

---

## 🔹 Phase 9: Iteration Strategy

Instead of relying on one-shot prompts:

* Broke problems into smaller parts
* Tested each component independently
* Iteratively refined outputs

---

## 📈 Key Learnings

* Hybrid systems (rule-based + LLM) are more reliable
* Graph modeling improves data traceability
* Clean architecture is more important than complex features
* AI is most effective when used iteratively, not blindly

---

## 🚀 Conclusion

AI significantly accelerated development by:

* Reducing implementation time
* Improving debugging efficiency
* Enhancing design decisions

However, final control and validation were always handled manually to ensure correctness and reliability.

---
