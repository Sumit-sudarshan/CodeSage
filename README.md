# 🧠 CodeSage: Autonomous Self-Healing Developer Agent

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111+-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/Framework-LangGraph-orange.svg)](https://python.langchain.com/docs/langgraph)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL%20%7C%20PGVector-336791.svg?logo=postgresql)](https://www.postgresql.org/)
[![OpenTelemetry](https://img.shields.io/badge/Observability-OpenTelemetry-purple.svg)](https://opentelemetry.io/)

> *A production-grade, autonomous AI agent that resolves GitHub issues end-to-end. It reads issues, plans fixes, writes code, runs tests, observes failures, corrects its own mistakes, and opens pull requests — powered by persistent memory, cost-aware model routing, and full observability.*

---

## 🎯 Project Highlights for Recruiters
This project demonstrates advanced software engineering and AI system design:
- **Agentic AI Architecture**: Built a multi-layer ReAct loop using **LangGraph** to handle complex planning, tool execution, and self-reflection without infinite looping.
- **Persistent Memory (RAG)**: Implemented Episodic, Semantic, and Failure memory layers using **PostgreSQL** and **PGVector** for cosine similarity search over local `sentence-transformers` embeddings.
- **Resilient System Design**: Engineered a "Corrective Retry Pattern" with **Pydantic** to guarantee 100% structured JSON outputs from LLMs, gracefully handling malformed data.
- **Cost Optimization**: Built a dynamic model router that evaluates task complexity and assigns the cheapest capable model (e.g., Claude Haiku vs. Sonnet), cutting inference costs significantly.
- **Production Observability**: Fully instrumented the agentic loop with **OpenTelemetry** and Jaeger to trace reasoning paths, tool latency, and token costs at a granular level.

---

## 📖 Table of Contents

- [What Is CodeSage](#what-is-codesage)
- [Engineering Challenges Solved](#engineering-challenges-solved)
- [Architecture Overview](#architecture-overview)
- [Layer-by-Layer Breakdown](#layer-by-layer-breakdown)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Running CodeSage](#running-codesage)

---

## 🤖 What Is CodeSage

CodeSage is a production-grade autonomous AI agent that resolves GitHub issues end-to-end without human intervention.

**Input:** A GitHub issue URL + repository URL
**Output:** A working code fix committed to a branch and a pull request opened — or a structured failure report explaining exactly where and why it got stuck, with all intermediate reasoning logged and traced.

This is not a simple wrapper around a code generation API. CodeSage implements a **full agentic loop**: it plans, acts, observes test results, reflects on whether its approach is correct, replans when necessary, and learns across sessions via a persistent three-tier memory system.

---

## 🛠 Engineering Challenges Solved

Most LLM-based "coding assistants" do one thing: generate code given a description. CodeSage operates in a continuous feedback loop with real execution environments, solving the following core challenges:

1. **Agent Drift:** Without structured reflection, agents patch symptoms rather than fixing root causes. CodeSage uses a dedicated Reflection Agent to analyze test failures and adjust its strategy before trying again.
2. **Unpredictable Tool Outputs:** Test runners crash, files have encoding issues, and APIs rate-limit. CodeSage handles partial failures gracefully, ensuring the agent doesn't silently continue with broken state.
3. **Malformed LLM Outputs:** Every plan, tool call, and reflection is strictly schema-validated via Pydantic and automatically retried/corrected on failure—never passed downstream as raw strings.
4. **Stateless Inefficiency:** Every session starting from zero is wasteful. CodeSage remembers what worked, what failed, and what the codebase looks like to get better over time.
5. **Exploding Inference Costs:** Multi-step agentic loops can cost 10-50x more than single-shot generation. CodeSage features intelligent model routing to make autonomous runs economically viable.

---

## 🏗 Architecture Overview

```text
GitHub Issue URL
       │
       ▼
┌──────────────────────────────────────────────────────┐
│                   PLANNING AGENT                     │
│  - Reads issue + comments                            │
│  - Semantic search over embedded codebase            │
│  - Retrieves relevant episodic memories              │
│  - Produces typed Plan object                        │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│              EXECUTION AGENT (ReAct Loop)            │
│  - 6 tools: read, write, test, search, web, PR       │
│  - Max 5 retry iterations per plan                   │
│  - Structured tool calls via Pydantic schemas        │
│  - Every call traced via OpenTelemetry               │
└────────────────────────┬─────────────────────────────┘
                         │
                    Test Failure?
                    /          \
                  Yes           No
                  │              │
                  ▼              ▼
       ┌──────────────┐    ┌──────────────┐
       │  REFLECTION  │    │   OPEN PR    │
       │    AGENT     │    │  + Log Win   │
       │ (Was approach│    │  to Memory   │
       │  wrong?)     │    └──────────────┘
       └──────┬───────┘
              │
         Wrong approach?
         /            \
       Yes             No
        │               │
        ▼               ▼
   Replan (max 2)   Retry fix
        │
        ▼
  Failure Report
  + Log to Failure Memory
```

---

## 🔍 Layer-by-Layer Breakdown

### Layer 1: Planning Agent
The agent never writes code immediately. It first reads the GitHub issue, performs a semantic search over the locally embedded codebase (PGVector), and retrieves past issues from Episodic Memory to inform its strategy. It outputs a strictly typed `Plan` object.

### Layer 2: Execution Agent & Tool Registry
The execution agent operates as a LangGraph state machine with **exactly 6 tools** (Read, Write, Run Tests, Search Codebase, Web Search, Open PR). By strictly limiting the tool registry, the agent avoids hallucinating tool calls. It executes the plan with a maximum of 5 retries per step.

### Layer 3: Self-Healing Loop (Reflection)
If a test fails, a lightweight **Reflection Agent** analyzes the test output against the original plan to determine if the implementation was wrong or if the entire approach is flawed. It can trigger a full Replan (max 2 cycles) or instruct the Execution Agent to retry with a corrected implementation.

### Layer 4: Persistent Memory System
Powered by PostgreSQL and PGVector:
- **Episodic Memory**: Stores past issue resolutions to improve future performance.
- **Semantic Memory**: Stores architectural facts and constraints discovered about the codebase.
- **Failure Memory**: Logs retry cap failures to prevent the agent from repeating known dead-ends.

### Layer 5: Cost-Aware Model Router
Every LLM call goes through a central router that assigns the cheapest model capable of handling the task (e.g., using `Claude Haiku` for simple text formatting and `Claude Sonnet` for complex planning), logging tokens, latency, and exact USD cost per run.

### Layer 6 & 7: Observability and Reliability
Every action emits a structured OpenTelemetry trace visible in Jaeger. Every LLM output is validated against Pydantic models with a Corrective Retry loop to fix malformed JSON automatically.

---

## 💻 Tech Stack

| Category | Technologies Used | Reason |
|---|---|---|
| **Agent Orchestration** | LangGraph 0.2+, Anthropic SDK | Explicit state machine execution, cycle handling, and high-quality reasoning. |
| **Backend & APIs** | FastAPI, Python 3.11+, Pydantic v2 | High-performance async APIs and strict JSON schema validation. |
| **Data & Vector Store** | PostgreSQL 16, PGVector, SQLAlchemy 2.0 | Unified relational and vector storage using asyncpg for high performance. |
| **AI / Embeddings** | `sentence-transformers`, `nomic-embed-text` | Fast, private, and local vector embeddings for codebase search. |
| **Observability** | OpenTelemetry, Jaeger, Grafana | Production-grade tracing of agent paths, tool latency, and token costs. |
| **DevOps & Tooling** | Docker, `uv`, `pytest`, `ruff`, `mypy` | Reproducible builds, sandboxed test execution, and strict type checking. |

---

<!-- ## 🚀 Setup & Installation

### Prerequisites
- Python 3.11+
- Docker and Docker Compose
- `uv` package manager (`pip install uv`)

### 1. Clone & Install
```bash
git clone https://github.com/yourusername/codesage.git
cd codesage
uv sync
```

### 2. Configure Environment
```bash
cp .env.example .env
```
Add your API keys (`ANTHROPIC_API_KEY`, `GITHUB_TOKEN`, etc.) to the `.env` file.

### 3. Start Infrastructure & Database
```bash
# Starts PostgreSQL (with pgvector) and Jaeger
docker-compose up -d

# Run database migrations
uv run alembic upgrade head
```

### 4. Embed a Target Repository
```bash
uv run python scripts/embed_repo.py --repo-url https://github.com/owner/repo --local-path /tmp/repo
```

---

## ⚡ Running CodeSage

**Trigger an Agent Run via API:**
```bash
curl -X POST http://localhost:8000/resolve \
  -H "Content-Type: application/json" \
  -d '{
    "issue_url": "https://github.com/owner/repo/issues/42",
    "repo_url": "https://github.com/owner/repo"
  }'
```

**Monitor Traces in Real-Time:**
Open `http://localhost:16686` (Jaeger) to see the full execution trace, including tool inputs/outputs, model reasoning, and token costs. -->
