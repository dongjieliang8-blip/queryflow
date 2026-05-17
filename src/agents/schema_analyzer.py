"""QueryFlow Agent 1: Database Schema Analyzer."""
from .base import BaseAgent


class SchemaAnalyzerAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config, "SchemaAnalyzer")

    async def analyze(self, schema_info: str) -> dict:
        system_prompt = """You are a database schema analysis expert. Analyze schema for query optimization opportunities.

Output JSON format:
{
    "tables": [{"name": "table", "columns": [{"name": "col", "type": "type", "indexed": true}], "row_estimate": N}],
    "indexes": [{"table": "t", "columns": ["c"], "type": "btree/hash"}],
    "missing_indexes": [{"table": "t", "columns": ["c"], "reason": "why needed", "priority": "P0-P3"}],
    "relationships": [{"from": "t1.c1", "to": "t2.c2", "type": "one-to-many"}],
    "anti_patterns": [{"issue": "description", "severity": "high/medium/low"}]
}"""
        user_prompt = f"""Analyze this database schema:\n\n{schema_info}\n\nIdentify optimization opportunities."""
        return await self.call_llm(system_prompt, user_prompt)
