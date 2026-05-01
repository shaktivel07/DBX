# DBX Usage Catalog

DBX is your developer layer on top of PostgreSQL and MySQL. This catalog details how to utilize the simplified "One-Word" commands and the local web UI.

---

## 1. SIMPLIFIED COMMAND REFERENCE

### `dbx init`
Initializes your project.
- **Action**: Prompts for your DB URL, saves it to `.dbx/config.json`.
- **Usage**: `dbx init` or `dbx init --url postgresql://...`

### `dbx export`
- **Action**: Introspects the database and creates `.dbx/schema.json`.
- **Usage**: `dbx export` or `dbx export --message "Updated users table"`

### `dbx diff`
- **Action**: Compares current schema against the previous snapshot.
- **Usage**: `dbx diff`

### `dbx generate`
- **Action**: Generates a standalone FastAPI CRUD application into `/generated/api/main.py`.
- **Usage**: `dbx generate`

### `dbx analyze`
- **Action**: Runs performance diagnostics on your SQL.
- **Usage**: `dbx analyze --query "SELECT * FROM users"`

### `dbx seed`
- **Action**: Generates fake data for a specific table.
- **Usage**: `dbx seed --table users --rows 50`

### `dbx ui`
- **Action**: Starts the local web dashboard on `http://localhost:7731`.
- **Usage**: `dbx ui`

### `dbx validate`
- **Action**: Checks your `.dbx/config.json` and tests the DB connection.
- **Usage**: `dbx validate`

---

## 2. WEB UI DASHBOARD

| Page | Description |
| :--- | :--- |
| **Schema View** | Visualize tables and FK relationships. |
| **Table Builder** | Create new tables without writing SQL. |
| **API Explorer** | Test generated CRUD endpoints. |
| **Query Analyzer** | Ad-hoc SQL analysis with optimization hints. |
| **Permission Sim** | Test RBAC role access. |
| **Schema Diff** | Visual structural comparison. |
| **NL to SQL** | Plain English to SQL conversion. |

---

## 3. ADVANCED CONFIGURATION

### `.dbx/roles.json`
Define RBAC here:
```json
{
  "roles": {
    "admin": { "tables": "*", "operations": ["read", "write", "delete"] }
  }
}
```

### Environment Variables
- `DBX_DATABASE_URL`: Connection string.
- `ANTHROPIC_API_KEY`: For AI features.
