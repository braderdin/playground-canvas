# networkx — Graph DiGraph add_edge shortest_path pagerank bfs

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /networkx/networkx
- Source: Context7 MCP

### pagerank

Source: https://github.com/networkx/networkx/blob/main/doc/reference/algorithms/link_analysis.rst

Computes the PageRank of nodes in a graph. This function is part of the networkx.algorithms.link_analysis.pagerank_alg module.

```APIDOC
## pagerank

### Description
Computes the PageRank of nodes in a graph.

### Method
Function call

### Endpoint
networkx.algorithms.link_analysis.pagerank_alg.pagerank

```

--------------------------------

### shortest_path

Source: https://github.com/networkx/networkx/blob/main/doc/reference/algorithms/shortest_paths.rst

Computes the shortest paths between nodes in the graph. Supports various query types based on source and target parameters.

```APIDOC
## [FUNCTION] shortest_path

### Description
Computes the shortest paths between nodes in the graph. Supports various query types based on source and target parameters.

### Parameters
- **source** (node) - Optional - Starting node for the path.
- **target** (node) - Optional - Ending node for the path.
- **weight** (string or function) - Optional - Edge weight attribute or function.
- **method** (string) - Optional - Algorithm to use: 'unweighted', 'dijkstra', or 'bellman-ford'.

### Returns
- **paths** (list or generator) - Shortest paths as lists of nodes.
```

--------------------------------

### add_edge() with attributes

Source: https://github.com/networkx/networkx/blob/main/doc/release/api_1.0.rst

add_edge() now accepts optional keyword=value attributes or a dictionary of attributes.

```pycon
>>> G.add_edge(1, 2, weight=4.7 )
```

--------------------------------

### Add edge attributes

Source: https://github.com/networkx/networkx/blob/main/doc/reference/classes/digraph.rst

Add edge attributes using add_edge(), add_edges_from(), subscript notation, or G.edges. Warning: G.edges[1, 2] is read-only dict-like; use two sets of brackets to assign attributes.

```python
G.add_edge(1, 2, weight=4.7)
G.add_edges_from([(3, 4), (4, 5)], color="red")
G.add_edges_from([(1, 2, {"color": "blue"}), (2, 3, {"weight": 8})])
G[1][2]["weight"] = 4.7
G.edges[1, 2]["weight"] = 4
```

--------------------------------

### Methods changed > add_edge()

Source: https://github.com/networkx/networkx/blob/main/doc/release/api_1.0.rst

### add_edge()

> Now takes optional keyword=value attributes or a dictionary of attributes.

> ```pycon
> >>> G.add_edge(1, 2, weight=4.7 )
> ```
