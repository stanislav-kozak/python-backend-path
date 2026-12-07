# Python Backend Path — Curriculum

Goal: from experienced JS/TS full-stack developer to **Middle Python Backend Engineer** with practical **AI engineering** skills, ready for the English-speaking job market.

Rules:
- Lessons go strictly in this order. Every lesson depends only on lessons above it.
- `C#` = checkpoint (small graded task). `P#` = portfolio project (separate GitHub repo).
- A project starts only after all lessons listed before it are done.
- Lesson file name: `<ID>-<short-slug>.html`, for example `M01-L03-collections.html`.

---

## M00 — Kickoff & Tooling
- M00-L01 Environment setup: Python, uv, VS Code, first script
- M00-L02 Git & GitHub workflow for this course (branches, PRs, conventional commits)
- M00-L03 Working with an AI coding agent: Claude Code, CLAUDE.md, specs, review discipline

## M01 — Python Core for JS Developers
- M01-L01 Syntax, variables and the Python mental model (vs JavaScript)
- M01-L02 Strings, f-strings, numbers, booleans, None
- M01-L03 Collections: list, tuple, set, dict
- M01-L04 Control flow, loops, comprehensions, match statement
- M01-L05 Functions: parameters, *args/**kwargs, defaults pitfalls, lambdas
- M01-L06 Scope, closures, mutability and references
- M01-L07 Errors and exceptions
- M01-L08 Modules, packages, imports, project layout
- **C1** CLI tool: expense tracker with JSON storage

## M02 — Pythonic & Advanced Python
- M02-L01 OOP: classes, instances, properties
- M02-L02 Inheritance, composition, ABCs and Protocols
- M02-L03 The data model: dunder methods
- M02-L04 dataclasses and enums
- M02-L05 Iterators and generators
- M02-L06 Decorators
- M02-L07 Context managers
- M02-L08 Type hints in depth: generics, TypedDict, Literal, mypy
- M02-L09 Pydantic v2: validation and serialization

## M03 — Professional Tooling
- M03-L01 pytest: tests, fixtures, assertions
- M03-L02 Mocking, parametrization, coverage, TDD
- M03-L03 Code quality: Ruff, mypy, pre-commit
- M03-L04 Logging and debugging
- M03-L05 Files, pathlib, JSON/CSV, settings with pydantic-settings
- **C2** Refactor C1: typed, tested (90%+ coverage), linted, logged

## M04 — Concurrency
- M04-L01 Processes, threads, the GIL (and free-threaded Python)
- M04-L02 concurrent.futures and multiprocessing
- M04-L03 asyncio fundamentals: event loop (compared with Node.js)
- M04-L04 asyncio in practice: TaskGroup, timeouts, semaphores, async httpx

## M05 — Web, HTTP & Docker Basics
- M05-L01 HTTP deep dive: methods, status codes, headers, caching, CORS
- M05-L02 REST API design: resources, pagination, versioning, idempotency, error format (RFC 9457)
- M05-L03 Other API styles: WebSockets, SSE, GraphQL, gRPC (overview)
- M05-L04 Docker essentials for developers

## M06 — Databases
- M06-L01 Relational modeling and normalization; PostgreSQL in Docker
- M06-L02 SQL I: CRUD, joins, aggregations
- M06-L03 SQL II: subqueries, CTEs, window functions
- M06-L04 Indexes, EXPLAIN ANALYZE, query performance
- M06-L05 Transactions, isolation levels, locking
- M06-L06 SQLAlchemy 2.0 ORM (sync and async)
- M06-L07 Alembic migrations
- M06-L08 Redis: caching, TTL, rate limiting, pub/sub

## M07 — FastAPI
- M07-L01 First API: routing, path/query params, OpenAPI docs
- M07-L02 Request and response models with Pydantic
- M07-L03 Dependency injection
- M07-L04 Project structure and app settings
- M07-L05 Database integration: async sessions, repository layer
- M07-L06 Error handling, validation, middleware
- M07-L07 Auth I: password hashing, JWT, OAuth2 password flow
- M07-L08 Auth II: roles and permissions, refresh tokens
- M07-L09 Testing FastAPI apps: httpx client, test database, factories
- M07-L10 Background tasks, streaming responses, WebSockets

## M08 — AI Engineering I: LLM APIs
- M08-L01 How LLMs work (developer view): tokens, context window, cost, limits
- M08-L02 Calling LLM APIs from Python: Anthropic SDK, streaming, structured output
- M08-L03 Prompt engineering for developers; testing LLM features

### ★ P1 — AI-powered Knowledge API ("NoteMind")
FastAPI + PostgreSQL + Redis + Docker Compose. Users, JWT auth, notes CRUD. LLM features: auto-summary, auto-tags, "ask about my notes" (simple, without RAG). Tests, Ruff/mypy, GitHub Actions CI. Built with an AI coding agent (spec → tasks → agent implements → I review).

## M09 — Architecture & Design
- M09-L01 SOLID in Python
- M09-L02 Design patterns that matter in backend work
- M09-L03 Layered, Clean and Hexagonal architecture
- M09-L04 Domain modeling (DDD-lite)
- M09-L05 Monolith, modular monolith, microservices

## M10 — Async Processing & Messaging
- M10-L01 Task queues: Celery with Redis
- M10-L02 Message brokers: RabbitMQ
- M10-L03 Kafka basics and event-driven architecture
- M10-L04 Reliability: retries, idempotency, outbox pattern

## M11 — DevOps & Production
- M11-L01 Docker in depth: multi-stage builds, Compose for dev
- M11-L02 CI/CD with GitHub Actions
- M11-L03 Configuration, secrets, 12-factor apps
- M11-L04 Deployment: VPS/cloud, Nginx, Uvicorn/Gunicorn
- M11-L05 Observability: structured logs, metrics, tracing (OpenTelemetry), Sentry
- M11-L06 Kubernetes concepts (overview)

## M12 — Security & Performance
- M12-L01 OWASP API Security Top 10
- M12-L02 Profiling and optimization
- M12-L03 Caching strategies
- M12-L04 Load testing with Locust

## M13 — Django & DRF (market essentials)
- M13-L01 Django fundamentals: project, apps, ORM, admin
- M13-L02 Django REST Framework: serializers, viewsets, permissions
- M13-L03 Django in production; FastAPI vs Django — when to choose what

## M14 — AI Engineering II: RAG & Evals
- M14-L01 Embeddings and semantic search
- M14-L02 Vector databases: pgvector, Qdrant
- M14-L03 RAG pipeline: chunking, retrieval, reranking, citations
- M14-L04 Evaluating LLM applications (evals)
- M14-L05 Tool use / function calling
- M14-L06 Guardrails, cost, latency, prompt caching

### ★ P2 — RAG Document Assistant ("DocuChat")
Upload PDFs/Markdown → background ingestion (Celery) → chunks + embeddings in pgvector → chat with citations, streamed via SSE. Eval suite, observability, CI/CD, Docker, deployed demo. Built with an AI coding agent.

## M15 — AI Engineering III: Agents & MCP
- M15-L01 The agent loop and agent architectures
- M15-L02 Building an agent from scratch (no framework)
- M15-L03 Agent frameworks: Claude Agent SDK, LangGraph (overview)
- M15-L04 MCP: building an MCP server in Python
- M15-L05 Multi-agent systems, memory, human-in-the-loop, agent observability

### ★ P3 — AI Agent Service ("JobHunter Agent")
An agent that searches job postings through tools, scores them against a CV, drafts cover letters, with human approval steps. FastAPI + WebSocket streaming, task queue, PostgreSQL, own MCP server. Built with an AI coding agent.

## M16 — Machine Learning Foundations
- M16-L01 NumPy and vectorized thinking
- M16-L02 Practical math for ML: vectors, matrices, derivatives
- M16-L03 Linear and logistic regression from scratch; gradient descent
- M16-L04 A neural network from scratch: forward pass and backpropagation
- M16-L05 Training: loss, overfitting, regularization, metrics

## M17 — Deep Learning with PyTorch
- M17-L01 Tensors and autograd
- M17-L02 nn.Module, training loop, DataLoader
- M17-L03 Convolutional neural networks
- M17-L04 Saving, exporting (ONNX) and serving models with FastAPI

### ★ P4 — Own Neural Network ("Cyrillic Handwriting Recognizer")
Version 1: MLP written from scratch in NumPy. Version 2: CNN in PyTorch. Dataset of handwritten Cyrillic letters, experiment tracking, model card, FastAPI inference service + small web demo (draw a letter → prediction). Docker, CI.

## M18 — Building Your Own LLM
- M18-L01 Tokenization: BPE from scratch
- M18-L02 Embeddings and positional encoding
- M18-L03 Attention and self-attention from scratch
- M18-L04 The Transformer block and GPT architecture
- M18-L05 Pretraining a small GPT: data, training loop, sampling
- M18-L06 Fine-tuning open models: LoRA/QLoRA, quantization, serving (Ollama / llama.cpp / vLLM)

### ★ P5 — Own LLM ("mini-GPT")
Part A: a small GPT trained from scratch (own BPE tokenizer) on an English + Ukrainian text corpus (free GPU: Colab/Kaggle). Part B: LoRA fine-tune of a small open model for one narrow task. Served through an OpenAI-compatible API with streaming; report with training curves and comparisons.

## M19 — Career: System Design & Interviews
- M19-L01 System design fundamentals: scalability, CAP, load balancing, sharding
- M19-L02 Design practice: URL shortener and rate limiter
- M19-L03 Design practice: chat and notification system
- M19-L04 Python & backend interview questions (technical English)
- M19-L05 Portfolio, GitHub profile, CV and English mock interviews
