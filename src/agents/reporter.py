"""QueryFlow Agent 4: Query Report Generator."""
from .base import BaseAgent


class QueryReportAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config, "QueryReport")

    async def generate(self, query_report: dict, optimization: dict) -> dict:
        system_prompt = """You are a database performance report writer. Generate comprehensive query optimization reports.

Output JSON format:
{
    "summary": "executive summary",
    "overall_score": 0-100,
    "findings": [{"category": "index/query/schema", "count": N, "severity": "high/medium/low"}],
    "top_issues": [{"issue": "description", "impact": "impact", "fix": "fix"}],
    "estimated_improvement": {"latency": "X%", "throughput": "X%"},
    "action_items": [{"priority": "P0-P3", "action": "description"}]
}"""
        user_prompt = f"""Generate optimization report:\n\nQuery Analysis: {query_report}\nOptimization: {optimization}\n\nCreate comprehensive report."""
        return await self.call_llm(system_prompt, user_prompt)
