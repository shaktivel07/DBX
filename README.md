# DBX — Developer Layer on Top of Databases

**🚀 30-Second Quickstart:**
```bash
# 1. Install & Bootstrap
chmod +x install.sh && ./install.sh
source .venv/bin/activate

# 2. Build Frontend
cd ui && npm install && npm run build && cd ..

# 3. Connect & Launch
dbx init --url postgresql://user:pass@localhost:5432/dbname
dbx ui
```

---

DBX is a high-performance, CLI-first developer tool that bridges the gap between raw database interaction and modern developer workflows. Designed for PostgreSQL and MySQL, it provides introspection, visual schema design, AI-powered query optimization, and enterprise-grade auditing.

## Key Capabilities
- **Schema Management**: Export, visualize, and diff database schemas.
- **Auto API Generation**: Scaffolds robust, Pydantic-validated FastAPI CRUD routes.
- **Expert Analysis**: AI-powered performance diagnostics and index recommendations.
- **Enterprise Features**: RBAC permission simulation, row/column-level security, and audit logging.
- **Extensible Architecture**: A native plugin system allows you to drop in custom functionality seamlessly.

## One-Word Command Guide

| Command | Action |
| :--- | :--- |
| `dbx init` | Setup your database connection |
| `dbx export` | Snapshot your database schema |
| `dbx diff` | See what changed since last export |
| `dbx generate` | Scaffold your FastAPI CRUD app |
| `dbx analyze` | Get performance hints for a query |
| `dbx seed` | Fill your tables with fake data |
| `dbx ui` | Launch the visual dashboard |
| `dbx validate` | Check your connection & config |
| `dbx version` | Show version information |

## Installation Options

### Option A: The One-Step Installer (Recommended)
```bash
chmod +x install.sh && ./install.sh
source .venv/bin/activate
```

### Option B: Manual Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python3 scripts/init_dbx.py
```

## First Run
1. **Initialize**: `dbx init --url ...`
2. **Export Schema**: `dbx export --message "Baseline"`
3. **Launch Dashboard**: `dbx ui`

## Advanced Documentation
- [USAGE.md](USAGE.md): Detailed Command & UI Guide.
- [MANUAL.md](MANUAL.md): Expert Configuration & Plugin Development.

---
*Built for modern database development.*
