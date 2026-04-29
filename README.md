# DBX — Developer Layer on Top of Databases

DBX is a high-performance, CLI-first developer tool that bridges the gap between raw database interaction and modern developer workflows. Designed for PostgreSQL and MySQL, it provides introspection, visual schema design, AI-powered query optimization, and enterprise-grade auditing.

## Key Capabilities
- **Schema Management**: Export, visualize, and diff database schemas.
- **Auto API Generation**: Scaffolds robust, Pydantic-validated FastAPI CRUD routes.
- **Expert Analysis**: AI-powered performance diagnostics and index recommendations.
- **Enterprise Features**: RBAC permission simulation, row/column-level security, and audit logging.
- **Extensible Architecture**: A native plugin system allows you to drop in custom functionality seamlessly.

## Quick Start

1. **Environment Setup**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Initialize**:
   ```bash
   dbx init
   ```
3. **Export Schema & Versioning**:
   ```bash
   dbx schema export --message "Initial baseline"
   ```
4. **Launch Dashboard**:
   ```bash
   dbx ui
   ```

## Architecture Overview
- **Core Engine**: A lightweight, decoupled set of services (Introspector, Seed Generator, Permission Simulator).
- **Service Registry**: Manages dependencies and supports dynamic plugin loading (drop modules in `core/plugins/` to extend).
- **Frontend**: React 18 + Vite + Tailwind, providing a responsive visual management dashboard.

## Advanced Usage
For detailed instructions on command usage, configuration (`.dbx/roles.json`), and advanced API building, please refer to the [USAGE.md](USAGE.md) guide.

## Plugins
To extend DBX, create a new file in `core/plugins/`. Ensure you implement `register_plugin(registry)` to hook your functionality into the system.

---
*Built for modern database development.*
