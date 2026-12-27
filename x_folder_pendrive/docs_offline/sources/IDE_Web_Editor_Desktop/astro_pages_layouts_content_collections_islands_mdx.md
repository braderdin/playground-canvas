# astro — pages layouts content collections islands mdx

- Category: IDE_Web_Editor_Desktop
- Library ID: /withastro/docs
- Source: Context7 MCP

### Render post content inside MarkdownPostLayout in src/pages/posts/[...slug].astro

Source: https://github.com/withastro/docs/blob/main/src/content/docs/en/tutorial/6-islands/4.mdx

Wraps the rendered <Content /> component inside MarkdownPostLayout to provide a shared layout across all collection posts.

```astro
---
import { getCollection, render } from 'astro:content';
import MarkdownPostLayout from '../../layouts/MarkdownPostLayout.astro';

export async function getStaticPaths() {
  const posts = await getCollection('blog');
  return posts.map(post => ({
    params: { slug: post.id }, props: { post },
  }));
}

const { post } = Astro.props;
const { Content } = await render(post);
---
<MarkdownPostLayout frontmatter={post.data}>
  <Content />
</MarkdownPostLayout>
```

--------------------------------

### Generate pages from a collection

Source: https://github.com/withastro/docs/blob/main/src/content/docs/en/tutorial/6-islands/4.mdx

1. Create a page file called `src/pages/posts/[...slug].astro`. Your Markdown and MDX files no longer automatically become pages using Astro's file-based routing when they are inside a collection, so you must create a page responsible for generating each individual blog post.

2. Add the following code to [query your collection](/en/guides/content-collections/#querying-build-time-collections) to make each blog post's slug and page content available to each page it will generate:

3. Render your post `<Content />` within the layout for Markdown pages. This allows you to specify a common layout for all of your posts.

4. Remove the `layout` definition in each individual post's frontmatter. Your content is now wrapped in a layout when rendered, and this property is no longer needed.

--------------------------------

### Define a build-time content collection in src/content.config.ts

Source: https://github.com/withastro/docs/blob/main/src/content/docs/en/guides/content-collections.mdx

Use this configuration file to define a build-time content collection with a loader and schema. The file must be named src/content.config.ts (or .js/.mjs) and export a collections object. The example uses the glob loader for Markdown/MDX files and a Zod schema for type safety.

```typescript
// 1. Import utilities from `astro:content`
import { defineCollection } from 'astro:content';

// 2. Import loader(s)
import { glob, file } from 'astro/loaders';

// 3. Import Zod
import { z } from 'astro/zod';

// 4. Define a `loader` and `schema` for each collection
const blog = defineCollection({
  loader: glob({ base: './src/content/blog', pattern: '**/*.{md,mdx}' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
  }),
});

// 5. Export a single `collections` object to register your collection(s)
export const collections = { blog };
```

--------------------------------

### Import and use a layout component in MDX

Source: https://github.com/withastro/docs/blob/main/src/content/docs/en/basics/layouts.mdx

Use this when you need to pass custom props to a layout that are not available in frontmatter. The layout receives props directly and does not automatically receive frontmatter or headings. The MDX content is injected into the layout's <slot />.

```mdx
---
layout: ../../layouts/BaseLayout.astro
title: 'My first MDX post'
publishDate: '21 September 2022'
---
import BaseLayout from '../../layouts/BaseLayout.astro';

export function fancyJsHelper() {
  return "Try doing that with YAML!";
}

<BaseLayout title={frontmatter.title} fancyJsHelper={fancyJsHelper}>
  Welcome to my new Astro blog, using MDX!
</BaseLayout>
```

```astro
---
const { title, fancyJsHelper } = Astro.props;
---
<html>
  <head>
    <!-- -->
    <meta charset="utf-8">
  </head>
  <body>
    <!-- -->
    <h1>{title}</h1>
    <slot /> <!-- your content is injected here -->
    <p>{fancyJsHelper()}</p>
    <!-- -->
  </body>
</html>
```

--------------------------------

### Configure Content Collection Loader for MDX Files

Source: https://github.com/withastro/docs/blob/main/src/content/docs/en/guides/integrations-guide/mdx.mdx

Configure the glob loader in your content config file to include `.mdx` files alongside `.md` files.

```js
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const blog = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/blog" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
  })
});

export const collections = { blog };
```
