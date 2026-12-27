# fake-useragent — UserAgent random chrome firefox headers

- Category: IDE_Scraping_Docs_PDF
- Library ID: /fake-useragent/fake-useragent
- Source: Context7 MCP

### Get random and browser-specific user-agent strings

Source: https://github.com/fake-useragent/fake-useragent/blob/main/README.md

Basic usage of fake-useragent: create a UserAgent instance and retrieve random or browser-specific user-agent strings. The example shows output for each call, including ua.random, ua.chrome, ua.google, ua['Chrome'], ua.firefox, ua.ff, ua.safari, ua.opera, and ua.edge.

```py
from fake_useragent import UserAgent
ua = UserAgent()

# Get a random browser user-agent string
print(ua.random)
# Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:132.0) Gecko/20100101 Firefox/132.0

# Or get user-agent string from a specific browser
print(ua.chrome)
# Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36
print(ua.google)
# Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/343.0.695551749 Mobile/15E148 Safari/604.1
print(ua['Chrome'])
# Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36
print(ua.firefox)
# Mozilla/5.0 (Android 14; Mobile; rv:133.0) Gecko/133.0 Firefox/133.0
print(ua.ff)
# Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:132.0) Gecko/20100101 Firefox/132.0
print(ua.safari)
# Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1 Ddg/17.6
print(ua.opera)
# Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36 OPR/114.0.0.0
print(ua.edge)
# Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0
```

--------------------------------

### String-valued properties (chrome, googlechrome, ff, firefox, safari, opera, google, edge, random)

Source: https://github.com/fake-useragent/fake-useragent/blob/main/_autodocs/api-reference/fake.md

All string-valued properties returning random user-agent strings. Each property filters by browser family; googlechrome and ff are aliases for chrome and firefox respectively.

```python
@property
def chrome(self) -> str:
    """Get a random Chrome user agent."""
    return self.__getattr__(["Chrome", "Chrome Mobile", "Chrome Mobile iOS"])

@property
def googlechrome(self) -> str:
    """Get a random Chrome user agent."""
    return self.chrome

@property
def ff(self) -> str:
    """Get a random Firefox user agent."""
    return self.firefox

@property
def firefox(self) -> str:
    """Get a random Firefox user agent."""
    return self.__getattr__(["Firefox", "Firefox Mobile", "Firefox iOS"])

@property
def safari(self) -> str:
    """Get a random Safari user agent."""
    return self.__getattr__(["Safari", "Mobile Safari"])

@property
def opera(self) -> str:
    """Get a random Opera user agent."""
    return self.__getattr__(["Opera", "Opera Mobile"])

@property
def google(self) -> str:
    """Get a random Google user agent."""
    return self.__getattr__(["Google"])

@property
def edge(self) -> str:
    """Get a random Edge user agent."""
    return self.__getattr__(["Edge", "Edge Mobile"])

@property
def random(self) -> str:
    """Get a random user agent."""
    return self.__getattr__("random")
```

--------------------------------

### Quick orientation: instantiate UserAgent and access UA strings and metadata

Source: https://github.com/fake-useragent/fake-useragent/blob/main/_autodocs/index.md

Quick orientation to the fake-useragent library: instantiate UserAgent, then access random or browser-specific user-agent strings, dict-style lookups, and full metadata rows.

```python
from fake_useragent import UserAgent

ua = UserAgent()            # loads bundled dataset; optional filters via kwargs
ua.random                   # str  — random UA from any allowed browser
ua.chrome, ua.ff, ua.edge   # str  — browser-family UAs
ua["Firefox"]               # str  — dict-style lookup
ua.getRandom                # dict — full BrowserUserAgentData row
ua.getBrowser("Firefox")    # dict — same, via explicit method call
```

--------------------------------

### Example: using string-valued properties

Source: https://github.com/fake-useragent/fake-useragent/blob/main/_autodocs/api-reference/fake.md

Example usage of the string-valued properties. Creates a UserAgent with desktop platforms and prints random user-agent strings for chrome, googlechrome, ff, and random.

```python
from fake_useragent import UserAgent

ua = UserAgent(platforms="desktop")
print(ua.chrome)       # Chrome desktop UA string
print(ua.googlechrome) # same as ua.chrome
print(ua.ff)           # same as ua.firefox
print(ua.random)       # any browser allowed by the instance filters
```

--------------------------------

### FakeUserAgent / UserAgent class

Source: https://github.com/fake-useragent/fake-useragent/blob/main/_autodocs/index.md

The main class of the fake-useragent library. Provides random user-agent generation and browser-specific lookups.

```APIDOC
## FakeUserAgent / UserAgent

### Description
Instantiate a random user-agent faker. Optional filters can be passed as keyword arguments to restrict the generated user agents.

### Constructor
`UserAgent(**filters)`

### Parameters
- **filters** (keyword arguments) - Optional - Filters to restrict the generated user agents (e.g., `browsers=['chrome', 'firefox']`).

### Usage Example
```python
from fake_useragent import UserAgent
ua = UserAgent()
```

### Properties
- **random** (str) - Returns a random user-agent string from any allowed browser.
- **chrome** (str) - Returns a Chrome user-agent string.
- **ff** (str) - Returns a Firefox user-agent string.
- **edge** (str) - Returns an Edge user-agent string.
- **getRandom** (dict) - Returns a full `BrowserUserAgentData` row as a dictionary.

### Methods
- **getBrowser(browser_name)** (dict) - Returns a full `BrowserUserAgentData` row for the specified browser.
- **__getitem__(browser_name)** (str) - Dict-style lookup returning a user-agent string for the given browser name.
- **__getattr__(browser_name)** (str) - Attribute-style lookup returning a user-agent string for the given browser name.

### Example
```python
ua.random                   # str  — random UA from any allowed browser
ua.chrome, ua.ff, ua.edge   # str  — browser-family UAs
ua["Firefox"]               # str  — dict-style lookup
ua.getRandom                # dict — full BrowserUserAgentData row
ua.getBrowser("Firefox")    # dict — same, via explicit method call
```
```
