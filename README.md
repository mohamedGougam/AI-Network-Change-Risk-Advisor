# AI Network Change Risk Advisor

This project is a proof-of-concept foundation for an AI-assisted network change risk advisor. The initial scope focuses on a modular Python architecture, clear separation of concerns, and a simple backend/frontend skeleton for future expansion.

## Purpose

The PoC will eventually help evaluate network change requests by combining structured data, graph-based analysis, and AI-driven insights. At this stage, the repository only establishes the project structure and basic application entry points.

## Structure

- backend/: API, services, graph, models, data, prompts, utilities, and configuration
- frontend/: lightweight web entry point
- docs/: project documentation
- tests/: future automated tests

## Getting started

1. Install dependencies:
   `pip install -r requirements.txt`
2. Start the backend:
   `uvicorn backend.main:app --reload`
3. Start the frontend:
   `flask --app frontend.app run`

## Neo4j with Docker Compose

How to start Neo4j:
`docker compose up -d`

How to open Neo4j Browser:
`http://localhost:7474`

Use the credentials from `.env` or `.env.example`:
- Username: `neo4j`
- Password: `password`

## Seed Neo4j graph data

Before running the seed script, ensure Neo4j is running:
`docker compose up -d`

Then run:
`python -m backend.data.seed_graph`

The script is idempotent and will not duplicate existing nodes or relationships.
