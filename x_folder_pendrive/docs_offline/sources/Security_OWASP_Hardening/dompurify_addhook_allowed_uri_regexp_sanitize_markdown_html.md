# dompurify — addHook ALLOWED_URI_REGEXP sanitize markdown html

- Category: Security_OWASP_Hardening
- Library ID: /cure53/dompurify
- Source: Context7 MCP

### DOMPurify hook to allowlist safe URI schemes

Source: https://github.com/cure53/dompurify/blob/main/demos/hooks-scheme-allowlist.html

This snippet defines a dirty HTML string with various secure and insecure URI examples, an allowlist of schemes (http, https, ftp), and a regex to match them. It then adds an 'afterSanitizeAttributes' hook that checks href, action, and xlink:href attributes, removing those with protocols not in the allowlist. Finally, it sanitizes the dirty HTML and writes the result to an element with id 'sanitized'.

```javascript
'use strict'; // Specify dirty HTML const dirty = ` <a href="foo:?a">INSECURE</a> <a href="ftp://abc.de?a">SECURE</a> <a href="https://abc.de?a">SECURE</a> <a href="?a">SECURE</a> <svg><a href="ms-appx://some/app/test.html"><circle r=40 fill=red></a></svg> <svg><a href="http://benign.com/"><circle r=40 fill=green></a></svg> <svg><a href="#123"><circle r=40 fill=green></a></svg> <form action="?form"><input type="submit" value="safe"></form> <form action="bingweather:?lat=1&long=2"><input type="submit" value="unsafe"></form> <img src="404" width="200" height="200" usemap="#test"> <map name="test"><area href="skype://123456?call" shape="rect" coords="0,0,200,200"></area></map> <img src="404" width="200" height="200" usemap="#test"> <map name="test"><area href="http://test.com/" shape="rect" coords="0,0,200,200"></area></map> <math href="http://test.com/">SECURE</math> <math href="calculator:">INSECURE</math> <math><mi target="xxx" href="http://test.com/">SECURE</mi></math> <math><mi href="javascript:alert(1)">INSECURE</mi></math> <math><mi target="xxx" href="aim:1111111?call">INSECURE</mi></math> <svg xmlns:xlink="http://www.w3.org/1999/xlink"><a xlink:href="https://test.com/"><circle r=40 fill=green></a></svg> <svg xmlns:xlink="http://www.w3.org/1999/xlink"><a xlink:href="telnet:1.1.1.1"><circle r=40 fill=red></a></svg> <svg xmlns:xlink="http://www.w3.org/1999/xlink"><a xlink:href="?secure"><circle r=40 fill=green></a></svg> `; // Allowed URI schemes const allowlist = ['http', 'https', 'ftp']; // Build fitting regex const regex = RegExp(`^(${allowlist.join('|')}):`, 'im'); // Add a hook to enforce URI scheme allow-list DOMPurify.addHook('afterSanitizeAttributes', node => { // Build an anchor to map URLs to const anchor = document.createElement('a'); // Check all href attributes for validity if (node.hasAttribute('href')) { anchor.href = node.getAttribute('href'); if (anchor.protocol && !anchor.protocol.match(regex)) { node.removeAttribute('href'); } } // Check all action attributes for validity if (node.hasAttribute('action')) { anchor.href = node.getAttribute('action'); if (anchor.protocol && !anchor.protocol.match(regex)) { node.removeAttribute('action'); } } // Check all xlink:href attributes for validity if (node.hasAttribute('xlink:href')) { anchor.href = node.getAttribute('xlink:href'); if (anchor.protocol && !anchor.protocol.match(regex)) { node.removeAttribute('xlink:href'); } } }); // Clean HTML string and write into our DIV const clean = DOMPurify.sanitize(dirty); document.getElementById('sanitized').innerHTML = clean;
```

--------------------------------

### Hook to white-list safe URI Schemes

Source: https://github.com/cure53/dompurify/blob/main/demos/README.md

This hook enforces an allow-list of URI schemes (http, https, ftp) by removing href, action, and xlink:href attributes that do not match. It uses an 'afterSanitizeAttributes' hook and a regex built from the allow-list.

```javascript
// allowed URI schemes
const allowlist = ['http', 'https', 'ftp'];

// build fitting regex
const regex = RegExp('^(' + allowlist.join('|') + '):', 'gim');

// Add a hook to enforce URI scheme allow-list
DOMPurify.addHook('afterSanitizeAttributes', function (node) {
  // build an anchor to map URLs to
  const anchor = document.createElement('a');

  // check all href attributes for validity
  if (node.hasAttribute('href')) {
    anchor.href = node.getAttribute('href');
    if (anchor.protocol && !anchor.protocol.match(regex)) {
      node.removeAttribute('href');
    }
  }
  // check all action attributes for validity
  if (node.hasAttribute('action')) {
    anchor.href = node.getAttribute('action');
    if (anchor.protocol && !anchor.protocol.match(regex)) {
      node.removeAttribute('action');
    }
  }
  // check all xlink:href attributes for validity
  if (node.hasAttribute('xlink:href')) {
    anchor.href = node.getAttribute('xlink:href');
    if (anchor.protocol && !anchor.protocol.match(regex)) {
      node.removeAttribute('xlink:href');
    }
  }
});

// Clean HTML string and write into our DIV
const clean = DOMPurify.sanitize(dirty);
```

--------------------------------

### Default ALLOWED_URI_REGEXP definition

Source: https://github.com/cure53/dompurify/blob/main/src/regexp.ts

IS_ALLOWED_URI in regexp.ts is the default regexp backing the ALLOWED_URI_REGEXP config option: it accepts the built-in protocols (http, https, ftp, ftps, mailto, tel, callto, sms, cid, xmpp, matrix) or any value that is not a scheme-like string, and is applied to attributes that are not URI-safe.

```typescript
export const IS_ALLOWED_URI = seal(
  /^(?:(?:(?:f|ht)tps?|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i // eslint-disable-line no-useless-escape
);
```

--------------------------------

### Allow Specific Protocols via ALLOWED_URI_REGEXP

Source: https://github.com/cure53/dompurify/blob/main/README.md

Allows specific protocol handlers in URL attributes via a custom regular expression (default is false). The default RegExp is /^(?:(?:(?:f|ht)tps?|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i;. The example extends the default with the sftp scheme. Keep the pattern linear-time because it runs against attacker-controlled values.

```javascript
// allow specific protocol handlers in URL attributes via regex (default is false, be careful, XSS risk)
// by default only (protocol-)relative URLs, http, https, ftp, ftps, tel, mailto, callto, sms, cid, xmpp and matrix are allowed.
// Default RegExp: /^(?:(?:(?:f|ht)tps?|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i;
// The example below extends the default with one additional scheme (sftp).
// Keep the pattern linear-time: it runs against attacker-controlled values.
const clean = DOMPurify.sanitize(dirty, {
  ALLOWED_URI_REGEXP:
    /^(?:(?:(?:f|ht)tps?|sftp|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i,
});
```

--------------------------------

### DOMPurify.sanitize with ALLOW_UNKNOWN_PROTOCOLS and ALLOWED_URI_REGEXP

Source: https://github.com/cure53/dompurify/blob/main/README.md

Controls permitted attribute values by allowing external protocol handlers or custom URI regex patterns.

```APIDOC
## DOMPurify.sanitize with ALLOW_UNKNOWN_PROTOCOLS and ALLOWED_URI_REGEXP

### Description
Controls permitted attribute values by allowing external protocol handlers or custom URI regex patterns.

### Method
sanitize

### Parameters
#### Options
- **ALLOW_UNKNOWN_PROTOCOLS** (boolean) - Optional - When true, allows external protocol handlers in URL attributes. Default is false.
- **ALLOWED_URI_REGEXP** (RegExp) - Optional - Custom regex to allow specific protocol handlers in URL attributes. Default regex allows http, https, ftp, ftps, tel, mailto, callto, sms, cid, xmpp, matrix, and relative URLs.

### Response
Returns the sanitized HTML string.

### Request Example
```js
// allow external protocol handlers in URL attributes (default is false, be careful, XSS risk)
// by default only http, https, ftp, ftps, tel, mailto, callto, sms, cid, xmpp and matrix are allowed.
const clean = DOMPurify.sanitize(dirty, { ALLOW_UNKNOWN_PROTOCOLS: true });

// allow specific protocol handlers in URL attributes via regex (default is false, be careful, XSS risk)
// by default only (protocol-)relative URLs, http, https, ftp, ftps, tel, mailto, callto, sms, cid, xmpp and matrix are allowed.
// Default RegExp: /^(?:(?:(?:f|ht)tps?|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i;
// The example below extends the default with one additional scheme (sftp).
// Keep the pattern linear-time: it runs against attacker-controlled values.
const clean = DOMPurify.sanitize(dirty, {
  ALLOWED_URI_REGEXP:
    /^(?:(?:(?:f|ht)tps?|sftp|mailto|tel|callto|sms|cid|xmpp|matrix):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i,
});
```
```
