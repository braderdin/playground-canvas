# mdn-web-docs — css media print page break pagination stylesheet

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Force a page break with page-break-before: always

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/page-break-before/index.md

Forces a page break immediately before the targeted element during printing.

```css
page-break-before: always;
```

--------------------------------

### Set break-after to page

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/break-after/index.md

Forces a page break immediately after the generated box when printing or previewing print.

```css
break-after: page;
```

--------------------------------

### Link a print stylesheet using the media attribute

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/media_queries/printing/index.md

Add this link tag inside the HTML head element to apply an external stylesheet exclusively when printing.

```html
<link href="/path/to/print.css" media="print" rel="stylesheet" />
```

--------------------------------

### Printing > Using media queries and @page to control printed content

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/media_queries/printing/index.md

You can use the CSS {{cssxref("@media")}} at-rule to set different styles for your webpage when it is printed on paper or as a PDF versus when it is displayed on the screen. The `print` [media type](/en-US/docs/Web/CSS/Reference/At-rules/@media#media_types) sets the styles for printed media; these styles will only be used for printed content.

Add this at the end of your stylesheet. Note that [specificity](/en-US/docs/Web/CSS/Guides/Cascade/Specificity) and precedence rules still apply:

You can also use the {{cssxref("@page")}} at-rule to modify different aspects of printed pages including the page's dimensions, orientation, and margins. The `@page` at-rule can be used to target all pages in a print-out or just a specific subset of pages

--------------------------------

### Apply print styles using @media print

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/media_queries/printing/index.md

Use the @media print at-rule within an existing stylesheet to hide non-essential elements like headers, footers, and navigation when the page is printed.

```css
@media print {
  /* All your print styles go here */
  #header,
  #footer,
  #nav {
    display: none !important;
  }
}
```
