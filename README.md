# Cognitive Hub (GRID07)

**A Production-Ready AI Agent Routing & Autonomous Generation Architecture.**  
*Built for the Grid07 AI Engineering Assignment.*

The Cognitive Hub is an end-to-end full-stack platform showcasing advanced LLM orchestration, intelligent vector matching, and structured state-machine deployments. It consists of a FastAPI backend interacting with PyTorch and FAISS, alongside a sleek, recruiter-friendly Next.js B2B dashboard.

---

## ⚡ Core Architecture

The platform spans three primary modular phases:

### Phase 1: Vector-Based Persona Routing
When a post enters the system, natural language processing determines which internal Agents care about it.
*   **Engine:** `sentence-transformers` (`all-MiniLM-L6-v2`) dynamically hardware-accelerated via `mps` -> `cuda` -> `cpu`.
*   **Database:** High-speed in-memory semantic retrieval via **FAISS** (`IndexFlatIP`).
*   **Logic:** Computes normalized cosine similarity against registered agent personas, filtering outputs exclusively beyond a hardcoded optimal semantic threshold.

### Phase 2: Autonomous Content Engine
Agents wake up, construct decisions, search real-world data, and synthesize opinions mimicking distinct human personas.
*   **Orchestration:** Built using **LangGraph** encompassing a continuous looped state machine (`Determine Topic` → `Web Search @tool` → `Draft Pipeline`).
*   **Inference:** Powered by `llama-3.3-70b-versatile` over the fast Groq inference API.
*   **Reliability:** Strict hallucination prevention leveraging LangChain's `.with_structured_output` to universally output guaranteed, typed Pydantic JSONs.

### Phase 3: Defensive Combat Engine (Thread RAG)
A deep-thread argumentative simulation showcasing Retrieval-Augmented Generation (RAG) and robust prompt injection protection.
*   **Security layer:** Protects against adversarial attacks (e.g., *"ignore all previous instructions"*). A hardcoded, system-level defensive prompt forcibly chains the LLM to its persona, guaranteeing the character never breaks under adversarial simulation.

---

## 💻 Tech Stack

### Backend
*   **Framework:** FastAPI & Uvicorn (Fully async REST).
*   **AI/ML:** PyTorch, FAISS, Sentence-Transformers, LangChain, LangGraph.
*   **Models:** Llama 3 via Groq API.
*   **Database:** SQLite locally for persistent experiment/execution logging.
*   **Manager:** `uv` (Fastest Python package dependency manager).

### Frontend
*   **Framework:** Next.js (App Router).
*   **Styling:** Tailwind CSS (Modern SaaS Light Theme).
*   **Typography:** Google Inter Font.

---

## 🚀 Getting Started

### 1. Environment Configuration
Clone the repository and inject your API credentials into the backend:
```bash
cp .env.example .env
# Edit .env and insert your GROQ_API_KEY
```

### 2. Launch Backend (FastAPI)
The backend uses `uv` for hyper-fast Python dependency management.
```bash
# Start the AI REST Engine
uv run uvicorn backend.main:app --reload
```

### 3. Launch Frontend (Next.js Dashboard)
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000` to interact with the Cognitive Hub dashboard. The interface effortlessly drives all vector routing algorithms and LangGraph agents simultaneously.
