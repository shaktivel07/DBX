GET_TABLES_QUERY = """
SELECT table_name, table_schema 
FROM information_schema.tables 
WHERE table_schema NOT IN ('information_schema', 'pg_catalog');
"""

GET_COLUMNS_QUERY = """
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_name = :table_name;
"""
