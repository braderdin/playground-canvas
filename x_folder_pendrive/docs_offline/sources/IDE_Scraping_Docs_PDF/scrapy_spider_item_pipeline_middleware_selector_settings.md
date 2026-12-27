# scrapy — Spider Item Pipeline Middleware Selector settings

- Category: IDE_Scraping_Docs_PDF
- Library ID: /scrapy/scrapy
- Source: Context7 MCP

### Activate a custom spider middleware with SPIDER_MIDDLEWARES

Source: https://github.com/scrapy/scrapy/blob/master/docs/topics/spider-middleware.rst

Add the middleware class path and order to the SPIDER_MIDDLEWARES setting. The order determines execution sequence: process_spider_input runs in increasing order, process_spider_output in decreasing order.

```python
SPIDER_MIDDLEWARES = {
    "myproject.middlewares.CustomSpiderMiddleware": 543,
}
```

--------------------------------

### Configure ITEM_PIPELINES with order values

Source: https://github.com/scrapy/scrapy/blob/master/docs/topics/settings.rst

Sets the item pipelines to use and their execution order. Lower order values process before higher ones; customary range is 0-1000.

```python
ITEM_PIPELINES = {
    "mybot.pipelines.validate.ValidateMyItem": 300,
    "mybot.pipelines.validate.StoreMyItem": 800,
}
```

--------------------------------

### Activate Item Pipeline with ITEM_PIPELINES setting

Source: https://github.com/scrapy/scrapy/blob/master/docs/topics/item-pipeline.rst

Add pipeline classes to the ITEM_PIPELINES setting to activate them. Integer values determine execution order, from lower to higher values, typically in the 0-1000 range.

```python
ITEM_PIPELINES = {
    "myproject.pipelines.PricePipeline": 300,
    "myproject.pipelines.JsonWriterPipeline": 800,
}
```

--------------------------------

### Spider Middleware > Activating a spider middleware

Source: https://github.com/scrapy/scrapy/blob/master/docs/topics/spider-middleware.rst

To activate a spider middleware component, add it to the
[`SPIDER_MIDDLEWARES`](settings.md#std-setting-SPIDER_MIDDLEWARES) setting, which is a dict whose keys are the
middleware class paths and whose values are the middleware orders.

Here’s an example:

```python
SPIDER_MIDDLEWARES = {
    "myproject.middlewares.CustomSpiderMiddleware": 543,
}
```

The [`SPIDER_MIDDLEWARES`](settings.md#std-setting-SPIDER_MIDDLEWARES) setting is merged with the
[`SPIDER_MIDDLEWARES_BASE`](settings.md#std-setting-SPIDER_MIDDLEWARES_BASE) setting defined in Scrapy (and not meant to
be overridden) and then sorted by order to get the final sorted list of enabled
middlewares: the first middleware is the one closer to the engine and the last
is the one closer to the spider. In other words, the
[`process_spider_input()`](#scrapy.spidermiddlewares.SpiderMiddleware.process_spider_input) method of each middleware will
be invoked in increasing middleware order (100, 200, 300, …), and the
[`process_spider_output()`](#scrapy.spidermiddlewares.SpiderMiddleware.process_spider_output) method of each middleware will
be invoked in decreasing order.

To decide which order to assign to your middleware see the
[`SPIDER_MIDDLEWARES_BASE`](settings.md#std-setting-SPIDER_MIDDLEWARES_BASE) setting and pick a value according to where
you want to insert the middleware. The order does matter because each
middleware performs a different action and your middleware could depend on some
previous (or subsequent) middleware being applied.

If you want to disable a built-in middleware (the ones defined in
[`SPIDER_MIDDLEWARES_BASE`](settings.md#std-setting-SPIDER_MIDDLEWARES_BASE) and enabled by default) you must define it
in your project [`SPIDER_MIDDLEWARES`](settings.md#std-setting-SPIDER_MIDDLEWARES) setting and assign `None` as
its value. For example, if you want to disable the referer middleware:

```python
SPIDER_MIDDLEWARES = {
    "scrapy.spidermiddlewares.referer.RefererMiddleware": None,
    "myproject.middlewares.CustomRefererSpiderMiddleware": 700,
}
```

Finally, keep in mind that some middlewares may need to be enabled through a
particular setting. See each middleware documentation for more info.

--------------------------------

### Spider Middleware

Source: https://github.com/scrapy/scrapy/blob/master/docs/topics/spider-middleware.rst

Spider middleware is a framework of hooks into Scrapy’s spider processing
mechanism where you can plug in custom functionality to process the responses
that are sent to [Spiders](spiders.md#topics-spiders) for processing, and to process the
requests and items that come out of a spider’s callback. See [Scrapy’s building blocks](concepts.md#concepts)
for a rundown of other alternatives.
