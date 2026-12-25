# Reference: developer_mozilla_org_en_US_docs_Web_API_TextDecoderStream
> Source: https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream | Category: Web_Frontend_TS_MDN

TextDecoderStream - Web APIs | MDN
-  Skip to main content
-  Skip to search

# TextDecoderStream

 Baseline

Widely available

This feature is well established and works across many devices and browser versions. It’s been available across browsers since September 2022.
-   See full compatibility
-   Learn more

Note: This feature is available in Web Workers.

The `TextDecoderStream` interface of the Encoding API converts a stream of text in a binary encoding, such as UTF-8 etc., to a stream of strings. It is the streaming equivalent of `TextDecoder`. It implements the same shape as a `TransformStream`, allowing it to be used in `ReadableStream.pipeThrough()` and similar methods.

## Constructor
  `TextDecoderStream()`

Creates a new `TextDecoderStream` object.

## Instance properties
  `TextDecoderStream.encoding` Read only

An encoding.  `TextDecoderStream.fatal` Read only

A `Boolean` indicating if the error mode is fatal.  `TextDecoderStream.ignoreBOM` Read only

A `Boolean` indicating whether the byte order mark is ignored.  `TextDecoderStream.readable` Read only

Returns the `ReadableStream` instance controlled by this object.  `TextDecoderStream.writable` Read only

Returns the `WritableStream` instance controlled by this object.

## Examples

Examples of streaming structured data and HTML

## Specifications

|   Specification  |
|  Encoding
# interface-textdecoderstream |

## Browser compatibility

## See also

- `TextEncoderStream`
- `TextDecoder`
- `TransformStream`
- Streams API Concepts
- Experimenting with the Streams API
- Streaming requests with the fetch API, developer.chrome.com (2020)

##  Help improve MDN
  Was this page helpful to you?

    Yes     No    Learn how to contribute

 This page was last modified on May 21, 2026 by MDN contributors.

 View this page on GitHub • Report a problem with this content
