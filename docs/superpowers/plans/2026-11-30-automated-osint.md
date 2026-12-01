# Automated OSINT‑style research pipeline – implementation plan

> **For agentic workers:** REQUIRED SUB‑SKILL: Use superpowers:subagent‑driven‑development (recommended) or superpowers:executing‑plans to implement this plan task‑by‑task. Steps use checkbox 
``` 
- [ ]
``` syntax for tracking.

**Goal:** Build a Python‑based toolchain that, given a user‑supplied source record, classifies it (Original/Derivative/Authored) and information (Primary/Secondary/Indeterminate) under the GPS method, records a claim in the ledger, and produces a draft proof statement ready for human verification.

**Architecture:** 

| Layer | Responsibility | Files (example) |
|-------|----------------|-----------------|
| **Data Ingestion** | Scans `data/sources/`, extracts raw text, parses metadata | `src/ingest.py` |
| **Analysis (gra)** | Runs the `gra` skill to classify and emit a claim JSON | `src/analyze.py`, `skills/gra` |
| **Ledger** | Writes claim to GEDCOM‑compatible ledger via `scripts/ledger.py` | `scripts/ledger.gy` |
| **Proof Renderer** | Generates a Markdown proof with citation placeholders | `output/proofs/`, `Artifact` |
| **Web UI (Streamlit)** | Front‑end for adding sources, viewing claims, approving proofs | `ui/app.steam` |

**Tech stack** – Python 3.11, `venv` (no system changes), `pandas`, `requests`, `gedcom` (or custom), `streamlit`.

**Global constraints** – Source files read‑only; living‑person privacy (≤100 yr → no personal details); all claims require citation templates; code must be TDD.

**Review focus** – 1) Unclear source lineage, 2) Ambiguous dates, 3) Shared‑surname clues, 4) DNA‑cM without docs, 5) Negative evidence from single‑county absence.

--- 

## Global constraints (verbatim from spec)

- All source records are *read‑only*; never edit `data/sources/*`.
- Living‑person privacy: anyone plausibly alive or death unconfirmed is living; no addresses, occupations, health data may be written.
- Every claim must be cited with `[ADAPT] / [VERIFY]` templates; no unverified facts.

--- 

## Task 1: Scaffold the repo  (Files: `src/ingest.gy`, `tests/test_ingest.gy`)  (Cost: free, Channel: online)

**Files to create / modify**

- **Create:** `src/ingest.py` – placeholder that raises `NotImplementedError` for `parse_census`.
- **Create:** `tests/test_ingest.py` – a failing test that imports the placeholder and expects it to return a dict with a `first_name` key.

**Interface to later tasks**

- Consumes: – (none yet)
- Produces: placeholder for later parsing layer.

**Step granularity**

1. Write the failing test.
2. Verify it fails (expected).
3. Implement minimal code to make it pass (later task).
4. Run tests and ensure they pass.
5. Commit.
