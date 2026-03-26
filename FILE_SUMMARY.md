# relife-agent File Summary

This document summarizes key files and directories in the project.

## Top-level files

- `.env`
  - Stores runtime secrets: `GROQ_API_KEY`, `LLM_MODEL`, Gmail and Spotify credentials, etc.
- `requirements.txt`
  - Python packages required for this project (Groq, langchain, langgraph, playwright, pydantic).
- `main_v2.py`
  - Entry point that launches the full LangGraph-based agent pipeline and demo execution.
- `demo_simple.py`
  - Lightweight demo runner for the simple agent flow (quick test without full LangGraph flow).
- `HLD_V2.txt`
  - Updated high-level design documentation showing Groq architecture and intent.
- `QUICKSTART.md`
  - Setup checklist with run commands, environment variables, and troubleshooting.
- `README_V2.md`
  - End-user manual for implemented features and usage notes for the v2 version.
- `PROJECT_OVERVIEW.md`
  - Big-picture summary of user stories, component responsibilities, and architecture.
- `RESTRUCTURING_SUMMARY.md`
  - Diff-focused notes about major rework from previous OpenAI-based structure.

## `config/`

- `config/settings.py`
  - Loads `.env`, normalizes environment values, and exposes config constants.
  - Includes `GROQ_API_KEY`, default `LLM_MODEL`, and optional tools settings.

## `agent/`

- `agent/langgraph_workflow.py`
  - Constructs the LangGraph pipeline using `ChatGroq` for LLM interaction.
  - Defines graph nodes for parsing, routing, and tool invocation.
- `agent/simple_agent.py`
  - Minimal rule-based and prompt pipeline (for quick experiments outside LangGraph).

## `tools/`

- `tools/gmail_playwright.py`
  - Automates Gmail tasks (send email, read inbox) using Playwright.
- `tools/spotify_playwright.py`
  - Automates Spotify UI actions using Playwright for the Spotify tool.
- `tools/notes.py`
  - Basic local note storage and retrieval functions via SQLite.

## `schemas/`

- Data models and validation schemas for agent inputs/output formats. (Used by Pydantic via agent/tool boundaries.)

## `tests/`

- Contains pytest tests for core modules and expected behavior.

## DB files

- `memory.db`, `notes.db`, `test.db`
  - SQLite persistence files for demo state, note storage, and tests.

---

> Note: This summary emphasizes functional areas and keys for contributors. For larger coverage, each folder can be expanded with specific source-level mapping.
