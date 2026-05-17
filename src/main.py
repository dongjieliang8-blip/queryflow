"""QueryFlow - Multi-agent SQL query optimization pipeline."""
import asyncio
import json
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

from .config import Config
from .agents.schema_analyzer import SchemaAnalyzerAgent
from .agents.query_analyzer import QueryAnalyzerAgent
from .agents.optimizer import QueryOptimizerAgent
from .agents.reporter import QueryReportAgent

console = Console()


class QueryFlowPipeline:
    def __init__(self, config: Config):
        self.config = config
        self.schema_analyzer = SchemaAnalyzerAgent(config)
        self.query_analyzer = QueryAnalyzerAgent(config)
        self.optimizer = QueryOptimizerAgent(config)
        self.reporter = QueryReportAgent(config)

    async def run(self, schema_path: str, queries_path: str = "", output: str = "queryflow_report.json"):
        console.print(Panel("[bold cyan]QueryFlow Pipeline[/bold cyan]", title="SQL Query Optimization"))
        with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}")) as progress:
            task = progress.add_task("Loading files...", total=None)
            schema_info = Path(schema_path).read_text(encoding="utf-8")
            queries = Path(queries_path).read_text(encoding="utf-8") if queries_path and Path(queries_path).exists() else ""

            progress.update(task, description="[cyan]Agent 1/4: Analyzing schema...[/cyan]")
            schema_report = await self.schema_analyzer.analyze(schema_info)
            progress.update(task, description="[green]Agent 1/4: Schema analyzed[/green]")

            progress.update(task, description="[cyan]Agent 2/4: Analyzing queries...[/cyan]")
            query_report = await self.query_analyzer.analyze(schema_report, queries)
            progress.update(task, description="[green]Agent 2/4: Queries analyzed[/green]")

            progress.update(task, description="[cyan]Agent 3/4: Optimizing...[/cyan]")
            optimization = await self.optimizer.optimize(query_report, schema_report)
            progress.update(task, description="[green]Agent 3/4: Optimized[/green]")

            progress.update(task, description="[cyan]Agent 4/4: Generating report...[/cyan]")
            report = await self.reporter.generate(query_report, optimization)
            progress.update(task, description="[green]Agent 4/4: Report generated[/green]")

        final = {"pipeline": "QueryFlow", "schema": schema_report, "queries": query_report, "optimization": optimization, "report": report}
        Path(output).write_text(json.dumps(final, indent=2, ensure_ascii=False), encoding="utf-8")

        table = Table(title="QueryFlow Summary")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        if "total_issues" in query_report: table.add_row("Total Issues", str(query_report["total_issues"]))
        if "critical_count" in query_report: table.add_row("Critical", str(query_report["critical_count"]))
        if "overall_score" in report: table.add_row("Score", str(report["overall_score"]))
        console.print(table)
        console.print(f"\n[bold green]Report saved to {output}[/bold green]")


@click.group()
def cli():
    pass

@cli.command()
@click.argument("schema_path")
@click.option("--queries", "-q", default="", help="SQL queries file")
@click.option("--output", "-o", default="queryflow_report.json")
def optimize(schema_path, queries, output):
    config = Config()
    if not config.api_key:
        console.print("[red]Error: DEEPSEEK_API_KEY not set.[/red]"); sys.exit(1)
    asyncio.run(QueryFlowPipeline(config).run(schema_path, queries, output))

if __name__ == "__main__":
    cli()
