# Reference: svelte_dev_docs_ai_overview
> Source: https://svelte.dev/docs/ai/overview | Category: Modern_Web_JS_Runners

Overview • Svelte AI Docs

  Skip to main content

The following pages will help you set up and use the AI tools officially maintained by the Svelte team.

There are four tools, designed to help your agent write correct, robust Svelte code. They are designed to work together, but each can be used individually:
- Instructions: small prompt always injected into your session to make your agent more aware of the available tools
- MCP Server: with tools, prompts and resources to give your agent more context, by pulling directly from the official Svelte documentation and using static analysis to correct common generative AI pitfalls
- Skills: lazy-loaded descriptions that teach your agent Svelte best practices, and how to use the `@sveltejs/mcp` cli
- Subagents: focused agents that can be invoked in parallel to execute atomic operations in a separate context window

 Edit this page on GitHub  View as Markdown

previous next

 AGENTS.md
