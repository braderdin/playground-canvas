# Reference: developers_cloudflare_com_style_guide_style_and_grammar_formatting_example_values_index
> Source: https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/example-values/index.md | Category: Cloudflare_Edge_R2

---
agent:
  instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
  endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}"
  method: "GET"
  documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
description: Use consistent example values in documentation.
title: Example values
image: https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/example-values/og.png?v=d6cced7470c19db0
---

[Skip to content](#main-content)

> Documentation Index  
> Fetch the complete documentation index at: https://developers.cloudflare.com/style-guide/llms.txt  
> Use this file to discover all available pages before exploring further.

# Example values

## DNS Domains

As described in [RFC 2606 ↗︎](https://datatracker.ietf.org/doc/html/rfc2606) and [RFC 6761 ↗︎](https://datatracker.ietf.org/doc/html/rfc6761), a number of domains such as `example.com` and `example.org` are maintained for documentation purposes. Sometimes you also need to differentiate between a customer domain and your own application domain, so Cloudflare has also registered some domains for you to use.

Examples:

- `example.com`
- `example.org`
- `myappexample.com`
- `mycustomerexample.com`

IANA also maintains more example domains in their [domain names documentation ↗︎](https://www.iana.org/domains/reserved).

## IPv4 ranges

According to the Internet Engineering Task Force (IETF), there are specific [IPv4 ranges used for documentation ↗︎](https://datatracker.ietf.org/doc/html/rfc5737):

Examples:

- `192.0.2.0/24`
- `198.51.100.0/24`
- `203.0.113.0/24`

These IP addresses are reserved and will not take anyone to live origins.

## Autonomous System Numbers (ASNs)

According to the Internet Assigned Numbers Authority (IANA), there are specific [ASN ranges reserved for documentation ↗︎](https://datatracker.ietf.org/doc/html/rfc5398):

- `64496-64511` (16-bit ASN range)
- `65536-65551` (32-bit ASN range)

Was this helpful?

YesNo

## On this page

[![](https://developers.cloudflare.com/_astro/logo.te5VL_aD.svg)Docs](https://developers.cloudflare.com/)

```json
{"@context":"https://schema.org","@type":"TechArticle","@id":"https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/example-values/#page","headline":"Example values","description":"Use consistent example values in documentation.","url":"https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/example-values/","inLanguage":"en","image":"https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/example-values/og.png?v=d6cced7470c19db0","dateModified":"2026-08-20","publisher":{"@type":"Organization","name":"Cloudflare","description":"One platform for your apps, agents, and workforce. Build, secure, and scale without managing infrastructure","url":"https://www.cloudflare.com/","sameAs":["https://github.com/cloudflare","https://www.linkedin.com/company/cloudflare","https://x.com/cloudflare"],"logo":{"@type":"ImageObject","url":"https://developers.cloudflare.com/logo.svg"},"address":{"@type":"PostalAddress","streetAddress":"101 Townsend St","addressLocality":"San Francisco","addressRegion":"CA","postalCode":"94107","addressCountry":"US"},"contactPoint":[{"@type":"ContactPoint","contactType":"Customer Support","url":"https://support.cloudflare.com/","availableLanguage":["English"]},{"@type":"ContactPoint","contactType":"Sales","url":"https://www.cloudflare.com/contact/","availableLanguage":["English"]}]},"isPartOf":{"@type":"WebSite","@id":"https://developers.cloudflare.com/#website","name":"Cloudflare Docs","url":"https://developers.cloudflare.com/"}}
```
