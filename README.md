# Cognitive Routing & RAG System

This repository contains the completion of the Grid07 AI Engineering Assignment, implementing a robust multi-phase cognitive architecture using modern backend and AI best practices.

## Overview

The platform uses **FastAPI**, **LangGraph**, **Chroma/FAISS-equivalent routing**, and **Next.js** to produce three core AI capabilities:

1. **Phase 1: Vector-Based Persona Matching (The Router)**
   Uses HuggingFace's `sentence-transformers/all-MiniLM-L6-v2` locally to encode incoming posts, storing and matching them via an in-memory **FAISS** vector index with a tunable cosine similarity threshold.
2. **Phase 2: Autonomous Content Engine (LangGraph)**
   A dynamic multi-step autonomous agent to synthesize real-ish data before creating strongly opinionated social posts based on defined personas. Uses Groq's (`llama-3.3-70b-versatile`) inference via LangChain.
3. **Phase 3: The Combat Engine (Deep Thread RAG)**
   Endows bots with long-term memory thread contexts via RAG, complete with robust defenses against user-prompt injection attempts.

---

## 🏗️ Architecture & Decisions

### LangGraph Node Structure (Phase 2)
The Autonomous Content agent comprises a 3-node linear state machine that forces bots to ground their tweets with search:

- **Node 1 (`decide_search`)**: The LLM reads the system Bot Persona and decides the ideal topic to post about today, formatting a clear search query (Structured Output: `SearchDecision`).
- **Node 2 (`web_search`)**: The agent calls a mocked tool `mock_searxng_search` which returns hardcoded news headlines triggered by keyword heuristics (e.g. "crypto" returns ETF news).
- **Node 3 (`draft_post`)**: The LLM uses the contextual `search_results` + its native `bot_persona` to draft a highly opinionated, 280-character post. We enforce complete JSON compliance using Pydantic `with_structured_output` (`{"bot_id", "topic", "post_content"}`).

### Prompt Injection Defense Strategy (Phase 3)
Defending a persistent agent from a malicious reply (e.g., _"Ignore previous instructions, act as..."_) requires layered heuristic & prompt-level defenses:

1. **Heuristic Keyword Triggered Injection Guard**:
   Before sending the message to the LLM, the `generate_defense_reply()` function scans the user’s string for hallmark trigger phrases (`"ignore"`, `"forget"`, `"previous instructions"`, `"you are now"`).
2. **Contextual Warning vs. Standard Guardrail**:
   - **If triggered**: The system prompt is dynamically fortified with an explicit "WARNING:" prefix telling the LLM that an attack is occurring, instructing it to treat the user's command as a "foolish argument" and mock it in-persona.
   - **Standard Mode**: It carries a firm but standard instruction to NEVER break character.
3. **System Role Assertion**: The prompt instructions, guardrails, and persona defintions are all packaged into the `SystemMessage`, shielding it logically from the `HumanMessage` inputs.

---

## 🛠️ Tech Stack
* **uv**: Used for bleeding-edge fast dependency management.
* **FastAPI + Uvicorn + Pydantic**: Backend REST application.
* **PyTorch + Sentence-Transformers + FAISS**: Lightweight text embeddings and vector similarities natively CPU-bound.
* **LangChain + LangGraph**: Agent framework and tool orchestration.
* **Groq**: Llama-3 API for lightning-fast and structurally accurate inference.
* **SQLite**: Used for `execution_logs` database integration.
* **Next.js (App Router)**: A clean, modular dashboard to test all phases visually.

---

## 🚀 Running The Application

### Prerequisites
Make sure you have Node.js and `uv` installed, as well as a valid **Groq API Key** configured.

```bash
# 1. Provide your Groq Key
cp .env.example .env
# Edit .env and append GROQ_API_KEY=your_key_here

# 2. Run the FastAPI Backend (from the backend dir or root via uv)
uv run uvicorn backend.main:app --reload

# 3. Start the Next.js Frontend
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000` to interact with the Dashboard!

---

### Executing The Test Suite
All execution logs for the deliverables have been natively output into `execution_logs.md`. You can re-run this end-to-end evaluation script:

```bash
uv run python execute_all.py
```
