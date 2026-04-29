import logging

logger = logging.getLogger(__name__)

class HintEngine:
    """Expert system for SQL performance optimization."""
    
    def __init__(self):
        self.rules = [
            self._check_seq_scan,
            self._check_cost_threshold,
            self._check_nested_loops
        ]

    def get_hints(self, plan_data):
        """Execute all optimization rules against the plan."""
        hints = []
        if isinstance(plan_data, list):
            for entry in plan_data:
                hints.extend(self._analyze_node(entry.get("Plan", {})))
        return list(set(hints))

    def _analyze_node(self, node):
        node_hints = []
        for rule in self.rules:
            node_hints.extend(rule(node))
            
        if "Plans" in node:
            for sub_node in node["Plans"]:
                node_hints.extend(self._analyze_node(sub_node))
        return node_hints

    def _check_seq_scan(self, node):
        if node.get("Node Type") == "Seq Scan":
            relation = node.get("Relation Name", "unknown")
            rows = node.get("Plan Rows", 0)
            if rows > 1000:
                return [f"Sequential scan on large table '{relation}' ({rows} rows). Add index."]
        return []

    def _check_cost_threshold(self, node):
        cost = node.get("Total Cost", 0)
        if cost > 5000:
            return [f"High cost node detected: {node.get('Node Type')} (Cost: {cost})"]
        return []

    def _check_nested_loops(self, node):
        if node.get("Node Type") == "Nested Loop":
            return ["Nested Loop detected on large data sets; suggest checking join conditions."]
        return []
