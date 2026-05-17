# QueryFlow

多 Agent 协作 SQL 查询优化流水线，基于 Claude Code 开发、DeepSeek API 驱动。

## 核心架构

| Agent | 职责 | 输入 | 输出 |
|-------|------|------|------|
| SchemaAnalyzerAgent | 数据库结构分析 | Schema 文件 | 结构分析报告 |
| QueryAnalyzerAgent | 查询分析 | SQL 查询 | 查询性能分析 |
| QueryOptimizerAgent | 查询优化 | 分析结果 | 优化后 SQL + 索引建议 |
| QueryReportAgent | 优化报告生成 | 全部结果 | 综合优化报告 |

## 快速开始

```bash
pip install -r requirements.txt
copy .env.example .env
python -m src.main optimize ./schema.sql ./queries.sql -o queryflow_report.json
```

## 技术栈

- Python 3.10+ / Click / Rich / httpx / DeepSeek API

## 单次运行消耗

约 200-400 万 Token
