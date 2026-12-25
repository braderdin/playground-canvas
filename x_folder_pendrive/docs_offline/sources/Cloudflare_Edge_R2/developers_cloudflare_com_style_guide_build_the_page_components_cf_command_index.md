# Reference: developers_cloudflare_com_style_guide_build_the_page_components_cf_command_index
> Source: https://developers.cloudflare.com/style-guide/build-the-page/components/cf-command/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Display a single Cloudflare CLI command with details.
title: CfCommand
image: https://developers.cloudflare.com/style-guide/build-the-page/components/cf-command/og.png?v=bdcd4fdd54919fe6
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# CfCommand

The `CfCommand` component is used `36` times on `6` pages.

<details>

<summary>

See all examples of pages that use CfCommand

</summary>

Used **36** times.

**Pages**

- <a href="https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/cli-commands/">/cloudflare-one/integrations/identity-providers/cli-commands/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/cloudflare-one/integrations/identity-providers/cli-commands.mdx">Source</a>
- <a href="https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cli-commands/">/cloudflare-one/team-and-resources/devices/cli-commands/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/cloudflare-one/team-and-resources/devices/cli-commands.mdx">Source</a>
- <a href="https://developers.cloudflare.com/cloudflare-one/team-and-resources/users/cli-commands/">/cloudflare-one/team-and-resources/users/cli-commands/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/cloudflare-one/team-and-resources/users/cli-commands.mdx">Source</a>
- <a href="https://developers.cloudflare.com/cloudflare-one/traffic-controls/cli-commands/">/cloudflare-one/traffic-controls/cli-commands/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/cloudflare-one/traffic-controls/cli-commands.mdx">Source</a>
- <a href="https://developers.cloudflare.com/secrets-store/cli-commands/">/secrets-store/cli-commands/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/secrets-store/cli-commands.mdx">Source</a>

**Partials**

- <a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/partials/workers/wrangler-commands/kv.mdx">src/content/partials/workers/wrangler-commands/kv.mdx</a>

</details>

The `CfCommand` component documents one Cloudflare CLI command using metadata from the version of `cf` installed in the [`cloudflare-docs` repository ↗︎](https://github.com/cloudflare/cloudflare-docs/blob/production/package.json).

## Import

```mdx
import { CfCommand } from "~/components";
```

## Usage

```mdx
import { CfCommand } from "~/components";

<CfCommand command="deploy" />
<CfCommand command="auth whoami" headingLevel={3} />
```

## Arguments

`command` `string` required is the command without the `cf` prefix, such as `deploy` or `auth whoami`.

`headingLevel` `number` (default: 2) optional sets the heading level for the command name.

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/build-the-page/components/cf-command/#page","headline":"CfCommand","description":"Display a single Cloudflare CLI command with details.","url":"https://developers.cloudflare.com/style-guide/build-the-page/components/cf-command/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/build-the-page/components/cf-command/og.png?v=bdcd4fdd54919fe6","dateModified":"2026-09-23","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
