import os
import json
import httpx

class NLToSQLConverter:
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = httpx.AsyncClient()

    async def convert(self, prompt, schema):
        """Convert natural language to SQL using Claude API."""
        if not self.api_key:
            return {"error": "ANTHROPIC_API_KEY not set."}

        system_prompt = f"""You are a SQL expert. The user is querying a database.
Here is the schema: {json.dumps(schema)}
Generate a safe, optimized SQL query for the user's request.
Return JSON: {{ "sql": "...", "explanation": "...", "warnings": [...] }}
Never generate DROP, TRUNCATE, or DELETE without a WHERE clause."""

        response = await self.client.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json"
            },
            json={
                "model": "claude-3-5-sonnet-20240620",
                "max_tokens": 1024,
                "system": system_prompt,
                "messages": [{"role": "user", "content": prompt}]
            }
        )
        
        data = response.json()
        try:
            content = data['content'][0]['text']
            # Attempt to strip potential markdown code blocks
            content = content.replace("```json", "").replace("```", "").strip()
            return json.loads(content)
        except Exception as e:
            return {"error": f"Failed to parse response: {str(e)}"}
