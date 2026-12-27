# curl — flags headers json retry cookie jar verbose follow redirect

- Category: Linux_Git_Vercel_CICD
- Library ID: /curl/curl
- Source: Context7 MCP

### Follow Location header with curl --location

Source: https://github.com/curl/curl/blob/master/docs/TheArtOfHttpScripting.md

Makes curl follow the Location: header in HTTP responses. By default, curl does not follow redirects. When used with POST, curl only uses POST for the first request and then reverts to GET.

```bash
curl --location https://www.example.com
```

--------------------------------

### Read and write cookie files with --cookie and --cookie-jar

Source: https://github.com/curl/curl/blob/master/docs/TheArtOfHttpScripting.md

Use --cookie to read a Netscape/Mozilla cookie file and --cookie-jar to write a new cookie file at the end of the operation. The --cookie switch automatically detects if the file is a cookie file.

```bash
curl --cookie cookies.txt --cookie-jar newcookies.txt \
  https://www.example.com
```

--------------------------------

### CURLOPT_COOKIEJAR > DESCRIPTION

Source: https://github.com/curl/curl/blob/master/docs/libcurl/opts/CURLOPT_COOKIEJAR.md

Pass a *filename* as a char *, null-terminated. This makes libcurl write all internally known cookies to the specified file when curl_easy_cleanup(3) is called. If no cookies are kept in memory at that time, no file is created. Specify "-" as filename to instead have the cookies written to stdout. Using this option also enables cookies for this session, so if you for example follow a redirect it makes matching cookies get sent accordingly.

Note that libcurl does not read any cookies from the cookie jar specified with this option. To read cookies from a file, use CURLOPT_COOKIEFILE(3).

--------------------------------

### Follow HTTP redirects with -L

Source: https://github.com/curl/curl/blob/master/docs/FAQ.md

curl does not follow redirects by default; use -L/--location to interpret the Location: header.

```shell
curl -L https://example.com
```

--------------------------------

### CURLOPT_FOLLOWLOCATION > DESCRIPTION

Source: https://github.com/curl/curl/blob/master/docs/libcurl/opts/CURLOPT_FOLLOWLOCATION.md

This option tells the library to follow `Location:` header redirects that an
HTTP server sends in a 30x response. The `Location:` header can specify a
relative or an absolute URL to follow. The long parameter *mode* instructs how
libcurl should act on subsequent requests.

*mode* only had a single value (1L) for a long time that enables redirect
following. Since 8.13.0, two additional modes are also supported. See below.

When following redirects, libcurl issues another request for the new URL and
follows subsequent new `Location:` redirects all the way until no more such
headers are returned or the maximum limit is reached. CURLOPT_MAXREDIRS(3) is
used to limit the number of redirects libcurl follows.

libcurl restricts what protocols it automatically follow redirects to. The
accepted target protocols are set with CURLOPT_REDIR_PROTOCOLS_STR(3). By
default libcurl allows HTTP, HTTPS, FTP and FTPS on redirects.

When following a redirect, the specific 30x response code also dictates which
request method libcurl uses in the subsequent request: For 301, 302 and 303
responses libcurl switches method from POST to GET unless CURLOPT_POSTREDIR(3)
instructs libcurl otherwise. All other redirect response codes make libcurl
use the same method again.

When libcurl switches method to GET, it then uses that method without sending
any request body. If it does not change the method, it sends the subsequent
request the same way as the previous one; including the request body if one
was provided.

For users who think the existing location following is too naive, too simple
or lacking features, it is easy to instead implement your own redirect follow
logic with the use of curl_easy_getinfo(3)'s CURLINFO_REDIRECT_URL(3) option
instead of using CURLOPT_FOLLOWLOCATION(3).

By default, libcurl only sends `Authorization:` or explicitly set `Cookie:`
headers to the initial host given in the original URL, to avoid leaking
username + password to other sites. CURLOPT_UNRESTRICTED_AUTH(3) is provided
to change that behavior.

Due to the way HTTP works, almost any header can be made to contain data a
client may not want to pass on to other servers than the initially intended
host and for all other headers than the two mentioned above, there is no
protection from this happening when libcurl is told to follow redirects.

Pick one of the following modes:
