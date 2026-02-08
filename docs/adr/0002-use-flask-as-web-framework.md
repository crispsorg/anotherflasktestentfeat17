# 2. Use Flask as web framework

**Date:** 2026-02-08

**Status:** Accepted

**Deciders:** CRISP Agent (AI-assisted)

## Context and Problem Statement

We need a lightweight Python web framework for building a REST API.

## Decision

Use Flask as the web framework for the REST API.

## Rationale

Flask is minimalist and flexible, allowing custom architecture decisions. Good for smaller APIs or when maximum control is needed.

## Alternatives Considered

| Alternative | Reason Not Chosen |
|---|---|
| FastAPI | Flask chosen for its simplicity and flexibility |
| Django | Flask is more lightweight for simple APIs |

## Consequences

- API follows framework conventions and patterns
- Route definitions use framework-specific syntax
- Middleware pipeline follows framework architecture

## Related

- **Files:** `app`, `app/__init__.py`, `app/config.py`

