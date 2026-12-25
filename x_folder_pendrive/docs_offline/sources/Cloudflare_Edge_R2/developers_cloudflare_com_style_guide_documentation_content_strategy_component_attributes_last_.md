# Reference: developers_cloudflare_com_style_guide_documentation_content_strategy_component_attributes_last_
> Source: https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/last-updated/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Show when content was last reviewed.
title: Last updated
image: https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/last-updated/og.png?v=76ebd851dcd19bd8
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Last updated

## Definition

A date displayed at the bottom of each page that shows when the content on the page was last modified. This date is pulled from the page's Git history and does not account for modifications to embedded content such as partials.

The Last Updated date will be refreshed for any change to a page's content, while the [Reviewed](https://developers.cloudflare.com/style-guide/build-the-page/frontmatter/custom-properties/#reviewed) property indicates when the page was last explicitly reviewed from beginning to end.

## Used in

All page types.

## Structure

Mon DD, YYYY

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/last-updated/#page","headline":"Last updated","description":"Show when content was last reviewed.","url":"https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/last-updated/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/last-updated/og.png?v=76ebd851dcd19bd8","dateModified":"2026-08-20","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
