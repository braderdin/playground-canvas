# dnspython — resolver resolve A MX TXT CNAME records

- Category: Network_WebSockets_Security
- Library ID: /rthalley/dnspython
- Source: Context7 MCP

### Resolver.resolve() signature and exception documentation

Source: https://github.com/rthalley/dnspython/blob/main/dns/resolver.py

The core Resolver.resolve() method (also exposed as dns.resolver.resolve()). Its docstring directly answers the query: rdtype may be a string such as "MX", lifetime controls how long the query may run before timing out, and it documents exactly which exceptions are raised: LifetimeTimeout, NXDOMAIN, NoAnswer (when raise_on_no_answer is True and the name exists but has no RRset of the desired type), and NoNameservers.

```python
    def resolve(
        self,
        qname: dns.name.Name | str,
        rdtype: dns.rdatatype.RdataType | str = dns.rdatatype.A,
        rdclass: dns.rdataclass.RdataClass | str = dns.rdataclass.IN,
        tcp: bool = False,
        source: str | None = None,
        raise_on_no_answer: bool = True,
        source_port: int = 0,
        lifetime: float | None = None,
        search: bool | None = None,
    ) -> Answer:  # pylint: disable=arguments-differ
        """Query nameservers to find the answer to the question.

        The *qname*, *rdtype*, and *rdclass* parameters may be objects of
        the appropriate type, or strings that will be converted automatically.

        :param qname: The query name.
        :type qname: :py:class:`dns.name.Name` or str
        :param rdtype: The query type.
        :type rdtype: :py:class:`dns.rdatatype.RdataType` or str or int
        :param rdclass: The query class.
        :type rdclass: :py:class:`dns.rdataclass.RdataClass` or str or int
        :param tcp: If ``True``, use TCP to make the query.
        :type tcp: bool
        :param source: If not ``None``, bind to this IP address when making
            queries.
        :type source: str or ``None``
        :param raise_on_no_answer: If ``True``, raise
            :py:exc:`dns.resolver.NoAnswer` if there is no answer.
        :type raise_on_no_answer: bool
        :param source_port: The port from which to send the message.
        :type source_port: int
        :param lifetime: How many seconds a query should run before timing out.
        :type lifetime: float or ``None``
        :param search: Whether to use the search list for relative names.
            ``None`` uses the resolver's ``use_search_by_default`` setting.
        :type search: bool or ``None``
        :raises dns.resolver.LifetimeTimeout: If no answers could be found in
            the specified lifetime.
        :raises dns.resolver.NXDOMAIN: If the query name does not exist.
        :raises dns.resolver.YXDOMAIN: If the query name is too long after
            DNAME substitution.
        :raises dns.resolver.NoAnswer: If *raise_on_no_answer* is ``True`` and
            the query name exists but has no RRset of the desired type/class.
        :raises dns.resolver.NoNameservers: If no non-broken nameservers are
            available to answer the question.
        :rtype: :py:class:`dns.resolver.Answer`
        """
```

--------------------------------

### resolve_chaining: follows CNAME chain, answer RRset stays None if type not found

Source: https://github.com/rthalley/dnspython/blob/main/dns/message.py

QueryMessage.resolve_chaining() walks the CNAME chain in the response's answer section looking for the requested rdtype; if the chain ends without such an RRset, answer remains None, so the resulting Answer.rrset is None while answer.response still holds the response containing the CNAME chain.

```python
        answer = None
        count = 0
        cnames = []
        while count < MAX_CHAIN:
            try:
                answer = self.find_rrset(
                    self.answer, qname, question.rdclass, question.rdtype
                )
                min_ttl = min(min_ttl, answer.ttl)
                break
            except KeyError:
                if question.rdtype != dns.rdatatype.CNAME:
                    try:
                        crrset = self.find_rrset(
                            self.answer, qname, question.rdclass, dns.rdatatype.CNAME
                        )
                        cnames.append(crrset)
                        min_ttl = min(min_ttl, crrset.ttl)
                        for rd in crrset:
                            qname = rd.target
                            break
                        count += 1
                        continue
                    except KeyError:
                        # Exit the chaining loop
                        break
                else:
                    # Exit the chaining loop
                    break
```

--------------------------------

### Handling NXDOMAIN: the exception resolve() raises for nonexistent names

Source: https://github.com/rthalley/dnspython/blob/main/dns/resolver.py

The Resolver.resolve() documentation lists the exceptions the call can raise; dns.resolver.NXDOMAIN ('The DNS query name does not exist') is raised when the queried name does not exist, so wrap the MX resolve() call in try/except dns.resolver.NXDOMAIN to handle that case.

```python
        :raises dns.resolver.NXDOMAIN: If the query name does not exist.
```

--------------------------------

### query_result: rrset None answer returned when raise_on_no_answer is False

Source: https://github.com/rthalley/dnspython/blob/main/dns/resolver.py

In _Resolution.query_result, when the answer's rrset is None (e.g. no record of the requested type), NoAnswer is raised only if raise_on_no_answer is True; otherwise the Answer object (with rrset None) is returned to the caller of resolve().

```python
            if self.resolver.cache:
                self.resolver.cache.put((self.qname, self.rdtype, self.rdclass), answer)
            if answer.rrset is None and self.raise_on_no_answer:
                raise NoAnswer(response=answer.response)
            return (answer, True)
```

--------------------------------

### 2.0.0

Source: https://github.com/rthalley/dnspython/blob/main/doc/whatsnew.rst

## 2.0.0

* Python 3.6 or newer is required.
* The license is now the ISC license.
* Rdata is now immutable.  Use `dns.rdata.Rdata.replace()` to make a new
  Rdata based on an existing one.
* dns.resolver.resolve() has been added, allowing control of whether search
  lists are used.  dns.resolver.query() is retained for
  backwards compatibility, but deprecated.  The default for search list
  behavior can be set at in the resolver object with the
  `use_search_by_default` parameter.  The default is False.
* DNS-over-TLS is supported with `dns.query.tls()`.
* DNS-over-HTTPS is supported with `dns.query.https()`, and the resolver
  will use DNS-over-HTTPS for a nameserver which is an HTTPS URL.
* Basic query and resolver support for the Trio, Curio, and asyncio
  asynchronous I/O libraries has been added in [`dns.asyncquery`](async-query.md#module-dns.asyncquery) and
  [`dns.asyncresolver`](async-resolver.md#module-dns.asyncresolver).  This API should be viewed as experimental as
  asynchronous I/O support in dnspython is still evolving.
* TSIG now defaults to using SHA-256.
* Basic type info has been added to some functions.  Future releases will
  have comprehensive type info.
* from_text() functions now have a `relativize_to` parameter.
* python-cryptography is now used for DNSSEC.
* Ed25519 and Ed448 signatures are now supported.
* A helper for NSEC3 generating hashes has been added.
* SHA384 DS records are supported.
* Rdatasets and RRsets are much faster.
* dns.resolver.resolve_address() has been added, allowing easy address-to-name
  lookups.
* dns.reversename functions now allow an alternate origin to be specified.
* The `repr` form of Rdatasets and RRsets now includes the rdata.
* A number of standard resolv.conf options are now parsed.
* The nameserver and port used to get a response are now part of the resolver’s
  `Answer` object.
* The NINFO record is supported.
* The `dns.hash` module has been removed; just use Python’s native
  `hashlib` module.
* Rounding is done in the standard python 3 fashion; dnspython 1.x rounded
  in the python 2 style on both python 2 and 3.
* The resolver will now do negative caching if a cache has been configured.
* TSIG and OPT now have rdata types.
* The class for query messages is now QueryMessage.  Class Message is now a
  base class, and is also used for messages for which we don’t have a better
  class.  Update messages are now class UpdateMessage, though class Update
  is retained for compatibility.
* Support for Windows 95, 98, and ME has been removed.
