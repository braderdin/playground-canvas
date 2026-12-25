# Reference: developers_cloudflare_com_style_guide_build_the_page_components_image_index
> Source: https://developers.cloudflare.com/style-guide/build-the-page/components/image/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Add an image, with an optional version for dark mode.
title: Image
image: https://developers.cloudflare.com/style-guide/build-the-page/components/image/og.png?v=bed181f584247fe9
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Image

The `Image` component is used `21` times on `16` pages.

<details>

<summary>

See all examples of pages that use Image

</summary>

Used **21** times.

**Pages**

- <a href="https://developers.cloudflare.com/magic-transit/reference/mtu-mss/">/magic-transit/reference/mtu-mss/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/magic-transit/reference/mtu-mss.mdx">Source</a>
- <a href="https://developers.cloudflare.com/style-guide/build-the-page/components/image/">/style-guide/build-the-page/components/image/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/style-guide/build-the-page/components/image.mdx">Source</a>
- <a href="https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/images-and-diagrams/">/style-guide/documentation-content-strategy/component-attributes/images-and-diagrams/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/style-guide/documentation-content-strategy/component-attributes/images-and-diagrams.mdx">Source</a>
- <a href="https://developers.cloudflare.com/waf/managed-rules/reference/cloudflare-managed-ruleset/">/waf/managed-rules/reference/cloudflare-managed-ruleset/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/waf/managed-rules/reference/cloudflare-managed-ruleset.mdx">Source</a>
- <a href="https://developers.cloudflare.com/waf/managed-rules/reference/owasp-core-ruleset/configure-dashboard/">/waf/managed-rules/reference/owasp-core-ruleset/configure-dashboard/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/waf/managed-rules/reference/owasp-core-ruleset/configure-dashboard.mdx">Source</a>
- <a href="https://developers.cloudflare.com/waf/managed-rules/reference/sensitive-data-detection/">/waf/managed-rules/reference/sensitive-data-detection/</a>-<a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/waf/managed-rules/reference/sensitive-data-detection.mdx">Source</a>

**Partials**

- <a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/partials/waf/managed-rules-browse-zone-new-nav-cloudflare-managed.mdx">src/content/partials/waf/managed-rules-browse-zone-new-nav-cloudflare-managed.mdx</a>
- <a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/partials/waf/managed-rules-browse-zone-new-nav-owasp.mdx">src/content/partials/waf/managed-rules-browse-zone-new-nav-owasp.mdx</a>
- <a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/partials/waf/managed-ruleset-configure-individual-rules.mdx">src/content/partials/waf/managed-ruleset-configure-individual-rules.mdx</a>
- <a href="https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/partials/waf/managed-ruleset-configure-rules-by-tag.mdx">src/content/partials/waf/managed-ruleset-configure-rules-by-tag.mdx</a>

</details>

This component adds an image from `src/assets/images/`. It can show a different file in dark mode.

For when to use an image, refer to [Images and diagrams](https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/images-and-diagrams/).

## Import

```mdx
import { Image } from "~/components";
```

## Usage

```mdx
import { Image } from "~/components";

<Image src="~/assets/images/$PRODUCT_NAME/$IMAGE_NAME.png" alt="Alt text" />
```

### Dark version

Add `dark` to show a different file in dark mode. The site's theme toggle decides which file shows.

```mdx
import { Image } from "~/components";

<Image
	src="~/assets/images/$PRODUCT_NAME/$IMAGE_NAME.png"
	dark="~/assets/images/$PRODUCT_NAME/$IMAGE_NAME-dark.png"
	alt="Alt text"
/>
```

For example, this diagram changes with the theme toggle:

![A request passes from a browser to a Worker.](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=520,height=120,format=svg/_astro/request-flow.DmT1SjSK.svg)![A request passes from a browser to a Worker.](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=520,height=120,format=svg/_astro/request-flow-dark.Cl9PKgwn.svg)

Make both files the same size, so the page does not move when a reader changes theme.

Use two files for an SVG too. Do not switch colors inside the SVG with a `prefers-color-scheme` media query. In some browsers that follows the reader's operating system, not the theme toggle.

## `<Image>` Props

### `src`

**required**

**type:** `string`

The path of the image, written as in Markdown: `~/assets/images/$PRODUCT_NAME/$IMAGE_NAME.png`.

### `alt`

**required**

**type:** `string`

Text that describes the image for screen readers.

### `dark`

**type:** `string`

The path of the image to show in dark mode. Without it, `src` shows in both themes.

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/build-the-page/components/image/#page","headline":"Image","description":"Add an image, with an optional version for dark mode.","url":"https://developers.cloudflare.com/style-guide/build-the-page/components/image/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/build-the-page/components/image/og.png?v=bed181f584247fe9","dateModified":"2026-12-17","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
