# DBX — Project Roadmap & Requirements

This document tracks the complete requirements for building DBX.

## Core Concept
DBX is a CLI-first developer tool with a local web UI that acts as a "developer layer on top of databases". It connects to PostgreSQL/MySQL and provides schema visualization, auto API generation, query analysis, permission simulation, and intelligent upgrades like natural language to SQL and schema diffing.

## Tech Stack
- CLI: Python 3.11+, Typer, Rich
- Backend: FastAPI, Uvicorn, SQLAlchemy (core), asyncpg, PyMySQL
- Frontend: React 18 + Vite, Tailwind CSS, React Flow, Axios
- DB Support: PostgreSQL (primary), MySQL (secondary)
- AI: Anthropic Claude API (optional, flag-gated), python-dotenv

## CLI Commands
1. `dbx init`: Setup DB config, test connection, run schema snapshot.
2. `dbx schema export`: Introspect and save schema.
3. `dbx schema diff`: Compare schema snapshots.
4. `dbx gen api`: Generate FastAPI CRUD routes.
5. `dbx query analyze`: Analyze query performance with EXPLAIN ANALYZE.
6. `dbx seed`: Generate realistic data using Faker.
7. `dbx ui`: Start web UI on localhost:7731.

## Upgrade Tiers
- **Tier 1:** Schema diff, MySQL parity, Migration generator.
- **Tier 2:** NL to SQL, Seed data generator, Slow query monitor.
- **Tier 3:** VS Code extension, CI/CD hook, Config as code.
- **Tier 4:** Multi-DB sessions, Audit log viewer, SDK codegen.
- **Tier 5:** Cloud sync, Plugin system, Team mode.

## Project Deliverables Sequence
1. pyproject.toml + requirements.txt
2. cli/main.py
3. cli/commands/
4. core/config.py
5. core/db/connector.py + introspect.py
6. core/db/dialects/postgres.py + mysql.py
7. core/api_generator/builder.py
8. core/analyzer/explain.py + hints.py
9. core/permissions/simulator.py
10. core/diff/schema_diff.py
11. core/seed/generator.py
12. core/nl_sql/converter.py
13. server/main.py + routes
14. ui/ (React + Vite)
15. .env.example + .gitignore + README.md
16. Example .dbx/roles.json
17. Setup instructions

## Constraints (Hard Rules)
- No pseudocode (runnable MVP).
- Modules < 200 lines.
- CLI startup < 2 seconds.
- No internet required for UI.
- API generation writes to disk.
- Credentials via env vars only.
