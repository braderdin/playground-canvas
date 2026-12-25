# Reference: developers_cloudflare_com_style_guide_build_the_page_components_icons_index
> Source: https://developers.cloudflare.com/style-guide/build-the-page/components/icons/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Browse available product and UI icons.
title: Icons
image: https://developers.cloudflare.com/style-guide/build-the-page/components/icons/og.png?v=42c9b960a5808d8c
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Icons

There are two icon components which pull from two different icon sets.

## Icon

The `Icon` component from Nimbus is available as a standalone component.

Primarily, this is used for Cloudflare product icons which are stored in `/src/icons/*.svg`.

```mdx
import { Icon } from "~/components";

<Icon name="workers" class="text-5xl text-orange-400" />
```

## Card and LinkCard

Components like `Card` and `LinkCard` accept a plain `icon` string prop — any [iconify ↗︎](https://icon-sets.iconify.design/) icon name.

```mdx
import { Card, LinkCard } from "~/components";

<Card title="Example" icon="ph:rocket-launch" />
<LinkCard title="Example" href="/workers/" icon="ph:rocket-launch" />
```

Content authored before the Nimbus migration may still use Starlight-style icon names (for example `icon="ph:terminal-window"`). These are automatically mapped to an equivalent iconify icon at build time. New content should use iconify names directly.

## Icon library

Optionally, you can choose a corresponding icon from Starlight’s [Icons ↗︎](https://starlight.astro.build/reference/icons/#all-icons) for cards or tabs.

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/build-the-page/components/icons/#page","headline":"Icons","description":"Browse available product and UI icons.","url":"https://developers.cloudflare.com/style-guide/build-the-page/components/icons/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/build-the-page/components/icons/og.png?v=42c9b960a5808d8c","dateModified":"2026-08-20","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
