# DBX Advanced Technical Manual

DBX is an enterprise-grade developer layer designed to modernize database management, API scaffolding, and performance optimization. This manual provides deep-dive instructions for power users and architects.

---

## 1. CORE ARCHITECTURE & LIFECYCLE

### The `.dbx/` Directory
All project state is local.
- `config.json`: Database credentials and active dialect.
- `schema.json`: Current snapshot of your database metadata.
- `schema.prev.json`: Used by the Diff Engine to detect structural drift.
- `versions/`: Historical snapshots (Git-like schema commits).
- `audit.log`: Append-only record of all schema and system modifications.
- `roles.json`: RBAC and security policy definitions.

---

## 2. COMMAND LINE INTERFACE (CLI)

### System Management
- `dbx system validate`: Performs a "pre-flight" check. It verifies your credentials, tests the async connection pool, and ensures all core services (Audit, Versioner) are healthy.
- `dbx system version`: Detailed telemetry of your environment.

### Schema Ops
- `dbx schema export [--message "commit msg"]`: The foundation of DBX. It performs a deep introspection of `information_schema` and `pg_catalog`, capturing tables, columns, constraints, and indexes. It also auto-rotates snapshots and creates a timestamped version in `.dbx/versions/`.
- `dbx schema diff`: Compares current vs. previous state. Useful for CI/CD pipelines to detect un-migrated changes.

### Code Generation
- `dbx gen-api`: Reads your `schema.json` and uses Jinja2 templates to scaffold a production-ready FastAPI application in `/generated/api/main.py`. The output includes:
  - Pydantic models with auto-mapped types.
  - Async CRUD endpoints for every table.
  - Standardized pagination and filtering logic.

---

## 3. ADVANCED SECURITY: RBAC & RLS

DBX supports sophisticated access control via `.dbx/roles.json`.

### Configuration Example
```json
{
  "roles": {
    "support_tier_1": {
      "tables": ["users", "tickets", "products"],
      "operations": ["read", "write"],
      "column_blacklist": {
        "users": ["password_hash", "mfa_secret"]
      },
      "row_filter": {
        "tickets": "assigned_to = :current_user_id"
      }
    }
  }
}
```

- **Operations**: `read`, `write`, `delete`.
- **Column Blacklist**: Specific columns are stripped from the response in the UI and API Generator.
- **Row Filter (RLS)**: Defines a SQL snippet that is automatically appended to queries (conceptually) during simulation.

---

## 4. EXPERT QUERY DIAGNOSTICS

The `dbx query analyze` command uses a rules-based expert system to evaluate execution plans.

### Diagnostic Rules
1. **Sequential Scan Detection**: Triggers if a table with >1000 estimated rows is scanned without an index.
2. **Cost Thresholds**: Flags any plan node with a total cost > 5000 units.
3. **Nested Loop Warning**: Alerts when nested loops are used on potentially large datasets, suggesting a hash join or missing index.

---

## 5. EXTENSIBILITY: THE PLUGIN SYSTEM

DBX is built on a Service Registry pattern. You can add new capabilities without touching the core code.

### Creating a Plugin
1. Create a file in `core/plugins/my_plugin.py`.
2. Implement the `register_plugin(registry)` hook.

```python
# core/plugins/slack_notifier.py
class SlackNotifier:
    def notify(self, message):
        print(f"Sending to Slack: {message}")

def register_plugin(registry):
    registry.register("notifier", SlackNotifier())
```

### Using Plugins
Once registered, the service is available via `registry.get("notifier")` throughout the application.

---

## 6. DEVELOPMENT WORKFLOW

### Typical Sequence
1. `dbx init --url postgresql://...`
2. `dbx system validate`
3. `dbx schema export --message "Baseline"`
4. `dbx ui` (to visualize and build tables)
5. `dbx gen-api` (to scaffold your service)
6. `dbx seed --table users --rows 100` (to generate test data)

---

## 7. FRONTEND DASHBOARD

| Page | Technical Function |
| :--- | :--- |
| **Schema View** | React Flow visualization of the `.dbx/schema.json` graph. |
| **Table Builder** | No-Code DDL generator that executes directly on your DB. |
| **API Explorer** | Live testing harness for the generated routes in `/generated`. |
| **Query Analyzer** | Visual plan tree and expert optimization tips. |
| **Permission Sim** | Real-time evaluation of the `.dbx/roles.json` logic. |
| **NL to SQL** | Schema-aware prompt engineering using Claude 3.5 Sonnet. |
