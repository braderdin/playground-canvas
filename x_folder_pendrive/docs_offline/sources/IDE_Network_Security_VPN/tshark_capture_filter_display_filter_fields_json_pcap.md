# tshark — capture filter display filter fields json pcap

- Category: IDE_Network_Security_VPN
- Library ID: /pocc/tshark.dev
- Source: Context7 MCP

### Protocol Layer Filter (-j) for JSON Output

Source: https://github.com/pocc/tshark.dev/blob/master/content/analyze/performance.md

Use -j to include only specific protocol layers in JSON output without expanding children. The first example includes only IP and TCP fields; the second includes only top-level HTTP fields.

```bash
# Only include IP and TCP fields in JSON
tshark -r capture.pcap -T json -j "ip tcp"

# Only top-level HTTP fields
tshark -r web.pcap -T json -j "http"
```

--------------------------------

### JSON/EK Output Optimization > Protocol Layer Filter (-j)

Source: https://github.com/pocc/tshark.dev/blob/master/content/analyze/performance.md

## JSON/EK Output Optimization

Reduce JSON output size with protocol filters.

### Protocol Layer Filter (`-j`)

Include only specific protocol layers (does not expand children):

```bash
# Only include IP and TCP fields in JSON
tshark -r capture.pcap -T json -j "ip tcp"

# Only top-level HTTP fields
tshark -r web.pcap -T json -j "http"
```

--------------------------------

### JSON/EK Output Optimization > Top-Level Protocol Filter (-J)

Source: https://github.com/pocc/tshark.dev/blob/master/content/analyze/performance.md

### Top-Level Protocol Filter (`-J`)

Include protocol layer and all children:

```bash
# Include HTTP and all its child fields
tshark -r web.pcap -T json -J "http tcp"

# Reduce output size for ELK ingestion
tshark -r huge.pcap -T ek -J "ip tcp dns" | \
    curl -XPOST "localhost:9200/_bulk" -H 'Content-Type: application/json' --data-binary @-
```

**Performance gain:** 50-70% reduction in JSON output size.

--------------------------------

### Display Filters > Introduction to Display Filters > Finding Components of Protocols

Source: https://github.com/pocc/tshark.dev/blob/master/content/analyze/packet_hunting/packet_hunting.md

Sometimes you know the protocol you're looking for, just not the relevant fields you need to filter with.
`tshark -G fields` will print all fields, and `tshark -G protocols` will print all protocols. You can use them in conjunction with grep to find items of interest.

--------------------------------

### Pre-filter with editcap and analyze with tshark

Source: https://github.com/pocc/tshark.dev/blob/master/content/analyze/performance.md

Use editcap to extract only packets matching a display filter (e.g., tcp.port==443) into a smaller file, then analyze that file with tshark. This reduces the data volume before analysis.

```bash
# Extract only specific packets
editcap -F pcap -Y "tcp.port==443" huge.pcap filtered.pcap

# Then analyze smaller file
tshark -r filtered.pcap -T json
```
