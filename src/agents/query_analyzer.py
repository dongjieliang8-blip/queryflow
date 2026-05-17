"""QueryFlow Agent 2: Query Pattern Analyzer."""
from .base import BaseAgent


class QueryAnalyzerAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config, "QueryAnalyzer")

    async def analyze(self, schema_report: dict, queries: str) -> dict:
        system_prompt = """You are a SQL query optimization expert. Analyze queries for performance issues.

Output JSON format:
{
    "queries": [
        {
            "original": "SQL query",
            "issues": ["N+1 query", "missing index", "full table scan", "SELECT *", "Cartesian product"],
            "severity": "critical/high/medium/low",
            "estimated_impact": "description"
        }
    ],
    "patterns": {"anti_patterns": ["pattern 1"], "good_patterns": ["pattern 2"]},
    "total_issues": N,
    "critical_count": N
}"""
        user_prompt = f"""Analyze these SQL queries:\n\nSchema Report: {schema_report}\n\nQueries:\n{queries}\n\nIdentify performance issues."""
        return await self.call_llm(system_prompt, user_prompt)
