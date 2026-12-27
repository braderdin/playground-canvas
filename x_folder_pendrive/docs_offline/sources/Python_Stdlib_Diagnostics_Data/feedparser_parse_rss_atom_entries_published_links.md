# feedparser — parse rss atom entries published links

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /kurtmckee/feedparser
- Source: Context7 MCP

### Accessing Common Entry Elements

Source: https://github.com/kurtmckee/feedparser/blob/main/docs/common-atom-elements.rst

Demonstrates how to access entry-specific elements such as title, link, ID, dates, summary, and content from the first entry in the feed.

```pycon
>>> import feedparser
>>> d = feedparser.parse('https://domain.example/examples/atom10.xml')
>>> d.entries[0].title
'First entry title'
>>> d.entries[0].link
'http://example.org/entry/3
>>> d.entries[0].id
'tag:feedparser.org,2005-11-09:/docs/examples/atom10.xml:3'
>>> d.entries[0].published
'2005-11-09T00:23:47Z'
>>> d.entries[0].published_parsed
(2005, 11, 9, 0, 23, 47, 2, 313, 0)
>>> d.entries[0].updated
'2005-11-09T11:56:34Z'
>>> d.entries[0].updated_parsed
(2005, 11, 9, 11, 56, 34, 2, 313, 0)
>>> d.entries[0].summary
'Watch out for nasty tricks'
>>> d.entries[0].content
[{'type': 'application/xhtml+xml',
'base': 'http://example.org/entry/3',
'language': 'en-US',
'value': '<div>Watch out for <span>nasty tricks</span></div>'}]
```

--------------------------------

### Accessing multiple links in Atom feeds

Source: https://github.com/kurtmckee/feedparser/blob/main/docs/uncommon-atom.rst

Shows how to access multiple links associated with an Atom entry, which are distinguished by their rel and type attributes.

```pycon
>>> import feedparser
>>> d = feedparser.parse('https://domain.example/examples/atom10.xml')
>>> e = d.entries[0]
>>> len(e.links)
4
>>> e.links[0]
{'rel': 'alternate',
'type': 'text/html',
'href': 'http://example.org/entry/3'}
>>> e.links[1]
{'rel': 'related',
'type': 'text/html',
'href': 'http://search.example.com/'}
>>> e.links[2]
{'rel': 'via',
'type': 'text/html',
'href': 'http://toby.example.com/examples/atom10'}
>>> e.links[3]
{'rel': 'enclosure',
'type': 'video/mpeg4',
'href': 'http://www.example.com/movie.mp4',
'length': '42301'}
```

--------------------------------

### entries[i].published_parsed > Comes from

Source: https://github.com/kurtmckee/feedparser/blob/main/docs/reference-entry-published_parsed.rst

### Comes from

* /atom10:feed/atom10:entry/atom10:published
* /atom03:feed/atom03:entry/atom03:issued
* /rss/channel/item/dcterms:issued
* /rdf:RDF/rdf:item/dcterms:issued
* /rss/channel/item/pubDate

--------------------------------

### Access common item elements with feedparser

Source: https://github.com/kurtmckee/feedparser/blob/main/docs/common-rss-elements.rst

Python console session showing how to access item-level attributes from d.entries[0]: title, link, description, published, published_parsed, and id. The description is sanitized to remove scripts.

```pycon
>>> import feedparser
>>> d = feedparser.parse('https://domain.example/examples/rss20.xml')
>>> d.entries[0].title
'First item title'
>>> d.entries[0].link
'http://example.org/item/1'
>>> d.entries[0].description
'Watch out for <span>nasty tricks</span>'
>>> d.entries[0].published
'Thu, 05 Sep 2002 00:00:01 GMT'
>>> d.entries[0].published_parsed
(2002, 9, 5, 0, 0, 1, 3, 248, 0)
>>> d.entries[0].id
'http://example.org/guid/1'
```

--------------------------------

### entries[i].published

Source: https://github.com/kurtmckee/feedparser/blob/main/docs/reference-entry-published.rst

The date this entry was first published, as a string in the same format as it was published in the original feed.

This element is [parsed as a date](date-parsing.md#advanced-date) and stored in [entries[i].published_parsed](reference-entry-published_parsed.md#reference-entry-published-parsed).
