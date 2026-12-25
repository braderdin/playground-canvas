# Reference: developers_cloudflare_com_style_guide_build_the_page_components_product_availability_text_index
> Source: https://developers.cloudflare.com/style-guide/build-the-page/components/product-availability-text/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Show product availability by plan type.
title: Product availability text
image: https://developers.cloudflare.com/style-guide/build-the-page/components/product-availability-text/og.png?v=78e799bdde824554
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Product availability text

The `ProductAvailabilityText` component is used `1` times on `1` pages.

<details>

<summary>

See all examples of pages that use ProductAvailabilityText

</summary>

Used **1** times.

**Pages**

- <a href="https://developers.cloudflare.com/rules/simulator/">/rules/simulator/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/rules/simulator/index.mdx">Source</a>

**Partials**

</details>

The `ProductAvailabilityText` component dynamically renders a product's lifecycle status (such as "Beta" or "Alpha") inline with the product name. It renders nothing for generally available (GA) products, so it is safe to leave in place as a product matures.

The `product` prop must match a file in `src/content/directory/`.

```mdx
import { ProductAvailabilityText } from "~/components";

Cloud Connector <ProductAvailabilityText product="cloud-connector" /> allows you to route matching traffic to a public cloud provider.
```

## Props

| Prop | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `product` | `string` | Yes | — | Product slug matching a file in `src/content/directory/`. |
| `parentheses` | `string` | No | `"true"` | When `"true"`, wraps the output in parentheses (for example, `(Beta)`). Set to `"false"` for the raw text. |

## Behavior

- If the product availability is **GA**, the component renders nothing.
- If the product or its availability data is not found, the component renders nothing (and logs a warning at build time).

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/build-the-page/components/product-availability-text/#page","headline":"Product availability text","description":"Show product availability by plan type.","url":"https://developers.cloudflare.com/style-guide/build-the-page/components/product-availability-text/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/build-the-page/components/product-availability-text/og.png?v=78e799bdde824554","dateModified":"2026-08-20","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
