class SchemaDiffer:
    def diff(self, schema_prev, schema_curr):
        """Compare two schema snapshots."""
        prev_tables = {t['table_name']: t for t in schema_prev.get('tables', [])}
        curr_tables = {t['table_name']: t for t in schema_curr.get('tables', [])}
        
        diff_result = {
            "added_tables": [],
            "removed_tables": [],
            "modified_tables": []
        }
        
        for name, table in curr_tables.items():
            if name not in prev_tables:
                diff_result["added_tables"].append(name)
            else:
                # Basic column comparison
                prev_cols = {c['column_name']: c for c in prev_tables[name].get('columns', [])}
                curr_cols = {c['column_name']: c for c in table.get('columns', [])}
                
                if prev_cols != curr_cols:
                    diff_result["modified_tables"].append(name)
                    
        for name in prev_tables:
            if name not in curr_tables:
                diff_result["removed_tables"].append(name)
                
        return diff_result
