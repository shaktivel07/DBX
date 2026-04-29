import json
import os
from pathlib import Path

def create_default_roles():
    dbx_dir = Path(".dbx")
    dbx_dir.mkdir(exist_ok=True)
    roles_path = dbx_dir / "roles.json"
    
    if not roles_path.exists():
        default_roles = {
            "roles": {
                "admin": {
                    "tables": "*",
                    "operations": ["read", "write", "delete"]
                },
                "analyst": {
                    "tables": ["users", "orders", "products"],
                    "operations": ["read"],
                    "column_blacklist": {"users": ["password_hash"]}
                }
            }
        }
        with open(roles_path, "w") as f:
            json.dump(default_roles, f, indent=2)

if __name__ == "__main__":
    create_default_roles()
