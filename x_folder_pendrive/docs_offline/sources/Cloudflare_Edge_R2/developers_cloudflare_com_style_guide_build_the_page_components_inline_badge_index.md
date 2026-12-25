# Reference: developers_cloudflare_com_style_guide_build_the_page_components_inline_badge_index
> Source: https://developers.cloudflare.com/style-guide/build-the-page/components/inline-badge/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Display inline status badges like Beta or New.
title: Inline badge
image: https://developers.cloudflare.com/style-guide/build-the-page/components/inline-badge/og.png?v=66332ac6a41842d0
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Inline badge

The `InlineBadge` component is used `7` times on `7` pages.

<details>

<summary>

See all examples of pages that use InlineBadge

</summary>

Used **7** times.

**Pages**

- <a href="https://developers.cloudflare.com/agents/agent-class/communication-channels/voice/">/agents/agent-class/communication-channels/voice/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/agents/agent-class/communication-channels/voice.mdx">Source</a>
- <a href="https://developers.cloudflare.com/agents/examples/voice-agent/">/agents/examples/voice-agent/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/agents/examples/voice-agent.mdx">Source</a>
- <a href="https://developers.cloudflare.com/browser-run/features/session-recording/">/browser-run/features/session-recording/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/browser-run/features/session-recording.mdx">Source</a>
- <a href="https://developers.cloudflare.com/ddos-protection/about/attack-coverage/">/ddos-protection/about/attack-coverage/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/ddos-protection/about/attack-coverage.mdx">Source</a>
- <a href="https://developers.cloudflare.com/ssl/edge-certificates/geokey-manager/setup/">/ssl/edge-certificates/geokey-manager/setup/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/ssl/edge-certificates/geokey-manager/setup.mdx">Source</a>
- <a href="https://developers.cloudflare.com/stream/stream-live/start-stream-live/">/stream/stream-live/start-stream-live/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/stream/stream-live/start-stream-live.mdx">Source</a>
- <a href="https://developers.cloudflare.com/stream/viewing-videos/using-the-stream-player/">/stream/viewing-videos/using-the-stream-player/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/stream/viewing-videos/using-the-stream-player/index.mdx">Source</a>

**Partials**

</details>

Recommendation: Avoid inline badges

Our current recommendation is to avoid inline badges, since they may hurt readability.

Guidelines:

- Mention beta/alpha/early access in the feature's main documentation page (use the [`<Badge>`](https://developers.cloudflare.com/style-guide/build-the-page/components/badges/) component for this purpose).
- If an additional reference is needed in the middle of the text, use "(beta)", with no special formatting, after the feature name.
- For instructions related to the feature (such as instructions on turning the feature on or off), you may mention again it's in beta, and also include "(beta)" in the side nav.

## Component

To adopt this styling in a React component, apply the `sl-badge` class to a `span` element.

```mdx
import { InlineBadge } from '~/components';

### Alpha <InlineBadge preset="alpha" />

### Beta <InlineBadge preset="beta" />

### Deprecated <InlineBadge preset="deprecated" />

### Early Access <InlineBadge preset="early-access" />

### Legacy <InlineBadge preset="legacy" />

### Default <InlineBadge text="Default" />
```

## Inputs

Either `preset` or `text` and `variant` must be specified.

### Presets

- `alpha`
  - **Text**: `Alpha`
  - **Variant** `success`
- `beta`
  - **Text**: `Beta`
  - **Variant** `caution`
- `deprecated`
  - **Text**: `Deprecated`
  - **Variant** `danger`
- `early-access`
  - **Text**: `Early Access`
  - **Variant** `note`
- `legacy`
  - **Text**: `Legacy`
  - **Variant** `danger`

### Text

Any string.

### Variant

- `note`
  - **Color**: Blue
- `tip`
  - **Color**: Purple
- `danger`
  - **Color**: Red
- `caution`
  - **Color**: Orange
- `success`
  - **Color**: Green

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/build-the-page/components/inline-badge/#page","headline":"Inline badge","description":"Display inline status badges like Beta or New.","url":"https://developers.cloudflare.com/style-guide/build-the-page/components/inline-badge/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/build-the-page/components/inline-badge/og.png?v=66332ac6a41842d0","dateModified":"2026-08-20","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
