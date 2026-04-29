import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

class PermissionSimulator:
    """Enterprise-grade RBAC simulator with row and column level support."""
    def __init__(self, roles_path: str = ".dbx/roles.json"):
        self.roles_path = Path(roles_path)

    def _load_roles(self):
        try:
            if not self.roles_path.exists():
                return {}
            with open(self.roles_path, "r") as f:
                return json.load(f).get("roles", {})
        except Exception as e:
            logger.error(f"Failed to load roles: {e}")
            return {}

    def get_access_profile(self, role_name, table):
        """Returns the full access profile for a role on a table."""
        roles = self._load_roles()
        role = roles.get(role_name, {})
        
        # Check if table is permitted
        allowed_tables = role.get("tables", [])
        if allowed_tables != "*" and table not in allowed_tables:
            return {"allowed": False}
            
        return {
            "allowed": True,
            "mask_columns": role.get("column_blacklist", {}).get(table, []),
            "row_filter": role.get("row_filter", {}).get(table, None)
        }

    def can_perform(self, role_name, table, operation):
        """Evaluate if a role can perform an operation on a table."""
        roles = self._load_roles()
        role = roles.get(role_name)
        if not role: return False
        
        allowed_tables = role.get("tables", [])
        if allowed_tables != "*" and table not in allowed_tables: return False
        
        return operation in role.get("operations", [])
