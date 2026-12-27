# scapy — sniff IP TCP UDP DNS packet layers send sr1

- Category: Network_WebSockets_Security
- Library ID: /secdev/scapy
- Source: Context7 MCP

### Send DNS query with sr1() and show response

Source: https://github.com/secdev/scapy/blob/master/doc/scapy/usage.rst

Sends a DNS query (rd=1) to 192.168.5.1 using sr1(). The response includes a DNS answer with the IP for www.slashdot.org and non-null padding, noted as an Etherleak flaw from the Linksys router.

```python
>>> sr1(IP(dst="192.168.5.1")/UDP()/DNS(rd=1,qd=DNSQR(qname="www.slashdot.org")))
Begin emission:
Finished to send 1 packets.
..*
Received 3 packets, got 1 answers, remaining 0 packets
<IP version=4L ihl=5L tos=0x0 len=78 id=0 flags=DF frag=0L ttl=64 proto=UDP chksum=0xaf38
 src=192.168.5.1 dst=192.168.5.21 options='' |<UDP sport=53 dport=53 len=58 chksum=0xd55d
 |<DNS id=0 qr=1L opcode=QUERY aa=0L tc=0L rd=1L ra=1L z=0L rcode=ok qdcount=1 ancount=1
 nscount=0 arcount=0 qd=<DNSQR qname='www.slashdot.org.' qtype=A qclass=IN |>
 an=<DNSRR rrname='www.slashdot.org.' type=A rclass=IN ttl=3560L rdata='66.35.250.151' |>
 ns=0 ar=0 |<Padding load='\xc6\x94\xc7\xeb' |>>>>
```

--------------------------------

### sr1() - Send and receive one packet

Source: https://github.com/secdev/scapy/blob/master/doc/scapy/usage.rst

Sends a layer 3 packet and returns the first answer received. If no response is received within the timeout, returns None.

```APIDOC
## sr1()

### Description
Sends a layer 3 packet and returns the first answer received. If no response is received within the timeout, returns None.

### Method
Function call

### Parameters
- **pkt** (Packet) - Required - The packet to send.
- **timeout** (int) - Optional - Time to wait for a response.
- **inter** (float) - Optional - Time interval between packets.
- **retry** (int) - Optional - Number of retries for unanswered packets.

### Response
Returns the first answer packet, or None if no answer is received.

### Request Example
```default
>>> p = sr1(IP(dst="www.slashdot.org")/ICMP()/"XXXXXXXXXXX")
```

### Response Example
```default
<IP version=4L ihl=5L tos=0x0 len=39 id=15489 flags= frag=0L ttl=42 proto=ICMP
 chksum=0x51dd src=66.35.250.151 dst=192.168.5.21 options='' |<ICMP type=echo-reply
 code=0 chksum=0xee45 id=0x0 seq=0x0 |<Raw load='XXXXXXXXXXX'
 |<Padding load='\x00\x00\x00\x00' |>>>
```
```

--------------------------------

### Send DNS query with sr1() and get answer

Source: https://github.com/secdev/scapy/blob/master/doc/notebooks/Scapy in 15 minutes.ipynb

Uses sr1() to send a packet and return the corresponding answer. The example queries 8.8.8.8 for www.example.com's IPv4 address and accesses the answer record.

```python
p = sr1(IP(dst="8.8.8.8")/UDP()/DNS(qd=DNSQR()))
p[DNS].an
```

```text
Output:

Received 19 packets, got 1 answers, remaining 0 packets
Begin emission:
Finished to send 1 packets.

```

```text
Result:
<DNSRR  rrname='www.example.com.' type=A rclass=IN ttl=10011 rdata='93.184.216.34' |>
```

--------------------------------

### Simple one-liners > DNS Requests

Source: https://github.com/secdev/scapy/blob/master/doc/scapy/usage.rst

### DNS Requests

**IPv4 (A) request:**

This will perform a DNS request looking for IPv4 addresses

```pycon
>>> ans = sr1(IP(dst="8.8.8.8")/UDP(sport=RandShort(), dport=53)/DNS(rd=1,qd=DNSQR(qname="secdev.org",qtype="A")))
>>> ans.an[0].rdata
'217.25.178.5'
```

**SOA request:**

```pycon
>>> ans = sr1(IP(dst="8.8.8.8")/UDP(sport=RandShort(), dport=53)/DNS(rd=1,qd=DNSQR(qname="secdev.org",qtype="SOA")))
>>> ans.an[0].mname
b'dns.ovh.net.'
>>> ans.an[0].rname
b'tech.ovh.net.'
```

**MX request:**

```pycon
>>> ans = sr1(IP(dst="8.8.8.8")/UDP(sport=RandShort(), dport=53)/DNS(rd=1,qd=DNSQR(qname="google.com",qtype="MX")))
>>> results = [x.exchange for x in ans.an]
>>> results
[b'alt1.aspmx.l.google.com.',
 b'alt4.aspmx.l.google.com.',
 b'aspmx.l.google.com.',
 b'alt2.aspmx.l.google.com.',
 b'alt3.aspmx.l.google.com.']
```

--------------------------------

### Send and receive packets (sr)

Source: https://github.com/secdev/scapy/blob/master/doc/scapy/usage.rst

Now, let’s try to do some fun things. The sr() function is for sending packets and receiving answers. The function returns two lists: pairs of sent packets and their answers, and unanswered packets. The function sr1() is a variant that only returns one packet that answered the packet (or the packet set) sent. The packets must be layer 3 packets (IP, IPv6, etc.). The function srp() does the same for layer 2 packets (Ethernet, 802.3, etc.). If there is no response, a None value will be assigned instead when the timeout is reached.
