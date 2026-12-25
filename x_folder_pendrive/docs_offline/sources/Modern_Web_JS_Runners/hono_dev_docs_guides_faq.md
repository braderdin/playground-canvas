# Reference: hono_dev_docs_guides_faq
> Source: https://hono.dev/docs/guides/faq | Category: Modern_Web_JS_Runners

Frequently Asked Questions - Hono

Skip to content

# Frequently Asked Questions ​

This guide is a collection of frequently asked questions (FAQ) about Hono and how to resolve them.

## Is there an official Renovate config for Hono? ​

The Hono team does not currently maintain Renovate Configuration. Therefore, please use third-party renovate-config as follows.

In your `renovate.json` :

json

```
// renovate.json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": [
    "github>shinGangan/renovate-config-hono"
  ]
}
```

see renovate-config-hono repository for more details.
