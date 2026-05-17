"""QueryFlow Agent 3: Query Optimizer."""
from .base import BaseAgent


class QueryOptimizerAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config, "QueryOptimizer")

    async def optimize(self, query_report: dict, schema_report: dict) -> dict:
        system_prompt = """You are a query optimization expert. Generate optimized queries and index recommendations.

Output JSON format:
{
    "optimized_queries": [
        {
            "original": "original SQL",
            "optimized": "optimized SQL",
            "changes": ["change 1", "change 2"],
            "estimated_improvement": "X% faster"
        }
    ],
    "index_recommendations": [
        {
            "sql": "CREATE INDEX ...",
            "benefits": ["benefit 1"],
            "estimated_impact": "description"
        }
    ],
    "schema_changes": [{"change": "ALTER TABLE ...", "reason": "why"}]
}"""
        user_prompt = f"""Generate optimizations:\n\nQuery Report: {query_report}\nSchema Report: {schema_report}\n\nProvide optimized queries and indexes."""
        return await self.call_llm(system_prompt, user_prompt)
