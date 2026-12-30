# Experiment Log & Engineering Notes

Running log of eval runs, ablations, sanity checks, and debugging cases for `nuget-upgrade-agent`.

---

## Benchmark Suite (10 Real-World C# NuGet Breaking Upgrades)

*To be populated in Stage 1.3.*

| Task ID | Repo | Package | Upgrade | Compiler Errors | Tests |
|---|---|---|---|---:|---:|
| `t01` | `ClientPortal` | *TBD* | *TBD* | - | - |

---

## Summary Comparison (Fixed 10-Task Eval Budget)

| Stage | Setup | Model | Verified Fix Rate | Avg Steps | Avg Cost ($) | Total Cost ($) |
|---|---|---|---:|---:|---:|---:|
| Stage 1 | Baseline (No RAG) | Gemini Flash | - | - | - | - |
| Stage 2.2 | + Raw RAG (`pgvector` + BM25) | Gemini Flash | - | - | - | - |
| Stage 2.3 | + Filtered Retrieval (Structured Output) | Gemini Flash | - | - | - | - |
| Stage 2.4 | Winning RAG + Pro / Caching | Gemini Pro | - | - | - | - |

---

## Stage 0 — API Foundation & Sandbox

### 0.1 Project Skeleton & Gemini Client (`feat/gemini-client`)
- **Setup:** `src/`-layout package (`pyproject.toml`), `google-genai` SDK wrapper (`GeminiClient` + Pydantic `LLMResponse`), `.env` key loading, exponential backoff + jitter retries on transient errors (`429`, `500`, `503`, `504`).
- **Pricing config (`gemini-3.5-flash-lite`):** `$0.30 / 1M` input tokens, `$2.50 / 1M` output tokens (including thinking tokens), `$0.03 / 1M` cached input tokens.
- **Sanity check (`scripts/smoke_gemini.py`):**
  - Model: `gemini-3.5-flash-lite`, `temperature=0.8`, Spanish `system_instruction`.
  - Output: `"¡Hola! Seis más dos son ocho."`
  - Usage: `input_tokens=38`, `output_tokens=10`, `cached_tokens=0`, `latency_ms=712.6`, `estimated_cost_usd=$0.0000364` (verified by hand: `38 * 0.30e-6 + 10 * 2.50e-6 = 3.64e-5`).

---

## Stage 1 — Baseline Agent

*Log `1.1`, `1.2`, and `1.3` official baseline runs and failure taxonomy here.*

---

## Stage 2 — RAG & Context Engineering Ablations

*Log `2.1`–`2.4` retrieval metrics, ablations, and debugging notes here.*

---

## Stage 3 — Production Engineering

*Log LangGraph parity check, Langfuse tracing, FastAPI & MCP verification here.*
