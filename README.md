# AUTOMIND — Business automation templates

Practical starter templates for small business automation. / Шаблоны автоматизации малого бизнеса.

https://automind.kz/

| Template | Purpose |
|---|---|
| `python/metrics.py` | Calculate lead conversion, CPL and CPA from a CSV |
| `n8n/lead-validation.json` | Validate sample incoming leads without network calls |
| `agents/support-agent.md` | Bilingual customer support agent instructions |
| `make/lead-routing.md` | Manual setup recipe for a lead-routing scenario |
| `mcp/approval-pattern.md` | Safe design pattern for agents using business tools |

Python: run `python python/metrics.py python/sample.csv` from the repository root. Run `python -m unittest discover -s python` for tests. Python 3.10+, no dependencies.

n8n: import the JSON from file, execute manually, inspect sample outputs, then replace the sample input with your own approved source. No credentials are included. The JSON is an illustrative workflow; runtime compatibility must be verified in your n8n instance.

Make and MCP documents are design recipes, not importable scenarios or deployed MCP servers. All examples use synthetic data. Do not publish personal information, credentials, or confidential customer records. Review before connecting production systems.

Документация n8n: https://docs.n8n.io/workflows/ ; Code node: https://docs.n8n.io/code/cookbook/code-node/
