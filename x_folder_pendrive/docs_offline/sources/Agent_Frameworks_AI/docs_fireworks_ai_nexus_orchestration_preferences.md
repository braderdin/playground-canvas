# Reference: docs_fireworks_ai_nexus_orchestration_preferences
> Source: https://docs.fireworks.ai/nexus/orchestration-preferences.md | Category: Agent_Frameworks_AI

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.fireworks.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.fireworks.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Effort

> Set effort in your coding harness. Nexus Auto uses that when it picks a model.

Higher effort asks for a more thorough attempt. Lower effort asks for a lighter one.

## Claude Code

In [Claude Code](https://docs.fireworks.ai/nexus/harnesses/claude-code.md), open `/model`. Effort appears under the model list, for example **High effort**. Use the left and right arrow keys to change it, then press Enter to save it as the default, or press `s` to apply it to this session only.

## Codex and the ChatGPT desktop app

Open the model picker and choose the effort. In the [Codex](https://docs.fireworks.ai/nexus/harnesses/codex.md) CLI, that is `/model`, titled **Select Model and Effort**. The ChatGPT desktop app reads the same Codex config, so the effort applies to both.

## Other harnesses

Use the harness's own effort control where it has one. Nexus CLI does not set effort.

* The old `--routing-preference` flag has no effect.
