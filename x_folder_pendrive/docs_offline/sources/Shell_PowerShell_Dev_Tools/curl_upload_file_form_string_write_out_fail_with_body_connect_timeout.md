# curl — upload-file form-string write-out fail-with-body connect-timeout

- Category: Shell_PowerShell_Dev_Tools
- Library ID: /curl/curl
- Source: Context7 MCP

### Example: --connect-timeout 20 $URL

Source: https://github.com/curl/curl/blob/master/docs/cmdline-opts/connect-timeout.md

Sets the maximum connection time to 20 seconds. The connection phase includes DNS lookup and TCP, TLS, or QUIC handshakes; for FTP it also includes authentication, but for HTTP it does not.

```bash
--connect-timeout 20 $URL
```

--------------------------------

### -T, --upload-file <file>

Source: https://github.com/curl/curl/blob/master/docs/cmdline-opts/upload-file.md

Uploads the specified local file to the remote URL. Supports HTTP PUT, FTP, SMTP, and other protocols. Can be used multiple times for multiple URLs and supports globbing.

```APIDOC
## -T, --upload-file <file>

### Description
Upload the specified local file to the remote URL. If the URL has no file part and no query string, curl appends the local filename to the end of the URL. Use `-` for stdin or `.` for stdin in non-blocking mode. With HTTP(S), the PUT method is used.

### Method
PUT (for HTTP/HTTPS)

### Parameters
#### Command Line Options
- **--upload-file <file>** (string) - Required - The local file to upload. Use `-` for stdin, `.` for stdin in non-blocking mode. Supports globbing patterns.

### Response
No response body is documented.

### Request Example
```
curl -T file $URL
```

```
curl -T "img[1-1000].png" ftp://ftp.example.com/
```

```
curl --upload-file "{file1,file2}" $URL
```

```
curl -T file -T file2 $URL $URL
```

```
curl --upload-file 'file{1,2,3}' ftp://ftp.example/
```

```
curl -T 'file{<num>1,2,3}' \
  https://upload.example/ -o 'response-#<num>'
```
```

--------------------------------

### Example: --connect-timeout 3.14 $URL

Source: https://github.com/curl/curl/blob/master/docs/cmdline-opts/connect-timeout.md

Sets the maximum connection time to 3.14 seconds using a decimal value. Decimal values are supported since curl 7.32.0 and must use a dot as the decimal separator.

```bash
--connect-timeout 3.14 $URL
```

--------------------------------

### Parsing --fail-with-body, --disable, and redirect control (--location/--follow)

Source: https://github.com/curl/curl/blob/master/src/tool_getparam.c

Boolean option handlers in the curl tool. --fail and --fail-with-body toggle config->fail between FAIL_WO_BODY (CURLOPT_FAILONERROR, no body on HTTP errors) and FAIL_WITH_BODY (still output the body); -q/--disable is a no-op stub because config-file reading is skipped before parsing; --location/--follow set config->followlocation (0 means no redirects are followed — i.e. default behavior, or --no-location).

```c
  case C_FAIL: /* --fail without body */
    if(toggle && (config->fail == FAIL_WITH_BODY))
      warnf("--fail deselects --fail-with-body here");
    config->fail = toggle ? FAIL_WO_BODY : FAIL_NONE;
    break;
  case C_FAIL_WITH_BODY: /* --fail-with-body */
    if(toggle && (config->fail == FAIL_WO_BODY))
      warnf("--fail-with-body deselects --fail here");
    config->fail = toggle ? FAIL_WITH_BODY : FAIL_NONE;
    break;
// ...
  case C_DISABLE: /* --disable */
    /* if used first, already taken care of, we do it like this so we do not
       cause an error! */
    break;
// ...
  case C_LOCATION_TRUSTED: /* --location-trusted */
    config->unrestricted_auth = toggle;
    FALLTHROUGH();
  case C_LOCATION: /* --location */
    if(config->followlocation == CURLFOLLOW_OBEYCODE)
      warnf("--location overrides --follow");
    config->followlocation = toggle ? CURLFOLLOW_ALL : 0;
    break;
  case C_FOLLOW: /* --follow */
    if(config->followlocation == CURLFOLLOW_ALL)
      warnf("--follow overrides --location");
    config->followlocation = toggle ? CURLFOLLOW_OBEYCODE : 0;
    break;
```

--------------------------------

### POST (HTTP)

Source: https://github.com/curl/curl/blob/master/docs/MANUAL.md

To send a field value literally without interpreting a leading `@` or `<`, or
an embedded `;type=`, use `--form-string` instead of `-F`. This is recommended
when the value is obtained from a user or some other unpredictable
source. Under these circumstances, using `-F` instead of `--form-string` could
allow a user to trick curl into uploading a file.
