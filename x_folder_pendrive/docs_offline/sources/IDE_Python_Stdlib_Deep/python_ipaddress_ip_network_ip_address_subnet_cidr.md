# python — ipaddress ip_network ip_address subnet cidr

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### ipaddress.ip_network(address, strict=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/ipaddress.rst

Return an IPv4Network or IPv6Network object depending on the IP address passed as argument. address is a string or integer representing the IP network. Either IPv4 or IPv6 networks may be supplied; integers less than 2**32 will be considered to be IPv4 by default. strict is passed to IPv4Network or IPv6Network constructor. A ValueError is raised if address does not represent a valid IPv4 or IPv6 address, or if the network has host bits set.

```APIDOC
## ipaddress.ip_network(address, strict=True)

### Description
Return an IPv4Network or IPv6Network object depending on the IP address passed as argument. address is a string or integer representing the IP network. Either IPv4 or IPv6 networks may be supplied; integers less than 2**32 will be considered to be IPv4 by default. strict is passed to IPv4Network or IPv6Network constructor. A ValueError is raised if address does not represent a valid IPv4 or IPv6 address, or if the network has host bits set.

### Parameters
- **address** - A string or integer representing the IP network.
- **strict** (bool) - Optional - If True, the network must not have host bits set. Defaults to True.

### Response
Returns an IPv4Network or IPv6Network object.

### Example
```pycon
>>> ipaddress.ip_network('192.168.0.0/28')
IPv4Network('192.168.0.0/28')
```
```

--------------------------------

### Create IPv4 and IPv6 networks with ip_network

Source: https://github.com/python/cpython/blob/main/Doc/howto/ipaddress.rst

Construct IPv4Network or IPv6Network objects from string definitions containing a network address and prefix length. The ipaddress.ip_network factory function automatically determines the IP version.

```python3
>>> ipaddress.ip_network('192.0.2.0/24')
IPv4Network('192.0.2.0/24')
>>> ipaddress.ip_network('2001:db8::0/96')
IPv6Network('2001:db8::/96')
```

--------------------------------

### ipaddress — IPv4/IPv6 manipulation library > Convenience factory functions > ipaddress.ip_network(address, strict=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/ipaddress.rst

Return an [`IPv4Network`](#ipaddress.IPv4Network) or [`IPv6Network`](#ipaddress.IPv6Network) object depending on
the IP address passed as argument.  *address* is a string or integer
representing the IP network.  Either IPv4 or IPv6 networks may be supplied;
integers less than `2**32` will be considered to be IPv4 by default.  *strict*
is passed to [`IPv4Network`](#ipaddress.IPv4Network) or [`IPv6Network`](#ipaddress.IPv6Network) constructor.  A
[`ValueError`](../builtins/exceptions.md#ValueError) is raised if *address* does not represent a valid IPv4 or
IPv6 address, or if the network has host bits set.

--------------------------------

### Create IPv4 network with ipaddress.ip_network

Source: https://github.com/python/cpython/blob/main/Doc/library/ipaddress.rst

Use ipaddress.ip_network to create an IPv4Network or IPv6Network object from a string or integer. The strict parameter is passed to the network constructor. Raises ValueError if the address is invalid or if host bits are set.

```pycon
>>> ipaddress.ip_network('192.168.0.0/28')
IPv4Network('192.168.0.0/28')
```

--------------------------------

### Create IP host addresses from strings with ip_address()

Source: https://github.com/python/cpython/blob/main/Doc/howto/ipaddress.rst

Uses the ipaddress.ip_address() factory function to automatically determine whether to create an IPv4Address or IPv6Address based on the input string format.

```pycon
>>> ipaddress.ip_address('192.0.2.1')
IPv4Address('192.0.2.1')
>>> ipaddress.ip_address('2001:DB8::1')
IPv6Address('2001:db8::1')
```
