# CodeSage Project Roadmap

This roadmap outlines the systematic development of **CodeSage**, a self-healing agentic developer assistant. The project is broken down into logical phases, starting from foundational infrastructure and building up to complex agent interactions and observability.

---

## Phase 1: Foundation and Infrastructure Setup
**Goal:** Establish the development environment, project structure, and core infrastructure.

- [x] Set up the project directory structure as outlined in the design.
- [x] Initialize dependency management with `uv` and configure `pyproject.toml`.
- [x] Set up `pydantic-settings` for environment configuration (`.env` loading).
- [x] Configure linting (`ruff`), type checking (`mypy` in strict mode), and testing (`pytest`).
- [x] Create the `docker-compose.yml` and `Dockerfile` for the core infrastructure (PostgreSQL, Jaeger).
- [x] Set up database connections (`asyncpg`, `SQLAlchemy 2.0`).
- [x] Initialize Alembic and create initial migration scripts.


---

## Phase 2: Memory & Retrieval System (Layer 4)
**Goal:** Build the persistent memory architecture that allows the agent to learn and retrieve context.

- [ ] Set up the PGVector extension in PostgreSQL.
- [ ] Implement the shared embedding client using local `nomic-embed-text` via `sentence-transformers`.
- [ ] **Episodic Memory:** Create tables and implement read/write operations for past issues and resolutions.
- [ ] **Semantic Memory:** Create tables and implement read/write operations for codebase facts and patterns.
- [ ] **Failure Memory:** Create tables and implement read/write operations for logging failed agent attempts.
- [ ] Develop the standalone `scripts/embed_repo.py` to chunk and embed target repositories.
- [ ] Develop the `scripts/seed_memory.py` script.

---

## Phase 3: Tool Registry & Execution Environment (Layer 2)
**Goal:** Equip the agent with the exact 6 tools required to interact with the environment safely.

- [ ] Build the central Tool Registry and routing mechanism.
- [ ] Implement **File Tools:** `read_file` (with line numbers/encoding handling) and `write_file`.
- [ ] Implement **Execution Tools:** `run_tests` running `pytest` in a sandboxed subprocess with timeout enforcement.
- [ ] Implement **Search Tools:** `search_codebase` (using PGVector) and `web_search` (Tavily/DuckDuckGo).
- [ ] Implement **GitHub Tools:** Issue ingestion and `open_pr` (branch creation, commit, push, PR).

---

## Phase 4: Core Agent Logic & Self-Healing Loop (Layers 1, 2, 3)
**Goal:** Develop the LangGraph state machine and the individual reasoning agents.

- [ ] Define the Pydantic schemas for structured outputs (Plan, PlanStep, ReflectionResult, FailureReport).
- [ ] Implement **Layer 7 (Reliability):** Build the Corrective Retry Pattern for malformed LLM JSON outputs.
- [ ] Define the `LangGraph` state machine (`agent/graph.py` and `agent/state.py`).
- [ ] **Layer 1 (Planning Agent):** Implement issue ingestion, context retrieval (semantic + memory), and structured plan generation.
- [ ] **Layer 2 (Execution Agent):** Implement tool execution loop with the 5-retry iteration logic.
- [ ] **Layer 3 (Reflection Agent):** Implement failure analysis, approach correction, and replanning triggers.
- [ ] Implement the Failure Exit mechanism to write structured failure reports after exhausting replans.

---

## Phase 5: Routing, Cost Management, and Observability (Layers 5, 6)
**Goal:** Ensure the system is economically viable to run at scale and fully observable.

- [ ] **Layer 5 (Model Router):** Implement the `TaskComplexity` router to dynamically assign tasks to Claude Sonnet/Haiku or GPT-4o/mini based on required capability.
- [ ] Develop the `CostTracker` to log tokens, models, latency, and calculate USD cost per call.
- [ ] Generate the end-of-run `CostReport`.
- [ ] **Layer 6 (Observability):** Integrate the OpenTelemetry SDK.
- [ ] Instrument agent sessions, tool calls, LLM calls, and memory ops with spans and attributes.
- [ ] Configure Jaeger local tracing and import the Grafana dashboard (`observability/grafana_dashboard.json`).

---

## Phase 6: Interfaces, Testing, and Deployment
**Goal:** Expose the agent via API/CLI, ensure reliability through testing, and validate with real-world demos.

- [ ] Build the FastAPI asynchronous endpoints (e.g., `/resolve`).
- [ ] Build the CLI interface for resolving issues locally.
- [ ] **Unit Testing:** Write comprehensive tests for planner, reflector, model router, and structured output logic.
- [ ] **Integration Testing:** Write tests covering the tool layer, memory layer, and full end-to-end agent runs.
- [ ] Run the system against the 3 planned demos (Simple KeyError, Logic Error, Retry Cap Failure).
- [ ] Document setup, configurations, and known limitations in the final README.
