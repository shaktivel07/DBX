# DBX Usage Catalog

DBX is your developer layer on top of PostgreSQL and MySQL. This catalog details how to utilize the CLI and the local web UI.

---

## 1. CLI COMMAND REFERENCE

### `dbx init`
Initializes your project.
- **Action**: Prompts for your DB URL, saves it to `.dbx/config.json`.
- **Usage**: `dbx init` or set `export DBX_DATABASE_URL=...` before running.

### `dbx schema`
Manage your database structure.
- **Export**: `dbx schema export` — Introspects the database and creates `.dbx/schema.json`.
- **Diff**: `dbx schema diff` — Compares `.dbx/schema.json` against `.dbx/schema.prev.json` to highlight structural changes.

### `dbx gen api`
- **Action**: Generates a standalone FastAPI CRUD application into `/generated/api/main.py`.
- **Usage**: `dbx gen api`

### `dbx query analyze`
- **Action**: Runs `EXPLAIN ANALYZE` on your SQL to identify bottlenecks and generate optimization hints.
- **Usage**: `dbx query analyze --query "SELECT * FROM users"` or `dbx query analyze --file queries/slow_report.sql`

### `dbx seed`
- **Action**: Generates fake data using `Faker` and prints it to the console (ready for pipe/import).
- **Usage**: `dbx seed --table users --rows 50`

### `dbx ui`
- **Action**: Starts the local web dashboard on `http://localhost:7731`.
- **Usage**: `dbx ui`

---

## 2. WEB UI DASHBOARD (http://localhost:7731)

| Page | Description |
| :--- | :--- |
| **Schema View** | Visualize tables and FK relationships. Click nodes to see columns. |
| **API Explorer** | Manage and test generated CRUD endpoints for your tables. |
| **Query Analyzer** | Run ad-hoc SQL, view performance costs and optimization hints. |
| **Permission Sim** | Simulate RBAC; test role access against tables and operations. |
| **Schema Diff** | Visual comparison of your current vs. previous schema. |
| **NL to SQL** | Type in plain English (e.g., "Find active users in NYC") to get SQL. |

---

## 3. CONFIGURATION & ADVANCED SETTINGS

### `.dbx/roles.json`
Define your RBAC structure here.
```json
{
  "roles": {
    "analyst": {
      "tables": ["users", "orders"],
      "operations": ["read"]
    }
  }
}
```

### Environment Variables
- `DBX_DATABASE_URL`: Connection string (e.g., `postgresql://user:pass@localhost:5432/db`).
- `ANTHROPIC_API_KEY`: Required only for the **NL to SQL** feature.

---

## 4. TROUBLESHOOTING

- **No Schema Data**: Always ensure you run `dbx schema export` after any structural database changes.
- **Connection Issues**: Check your `DBX_DATABASE_URL` in `.dbx/config.json`.
- **API Generation**: If `generated/api/main.py` isn't updating, ensure the schema file exists and is valid.
