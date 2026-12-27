# mermaid — gantt pie mindmap gitgraph subgraph styling syntax

- Category: Data_Viz_Canvas_Maps
- Library ID: /mermaid-js/mermaid
- Source: Context7 MCP

### Graph with subgraph and style

Source: https://github.com/mermaid-js/mermaid/blob/develop/e2e/platform/subgraph.html

Defines a graph TD with a subgraph whose ID starts with a number, and applies a style to that subgraph.

```mermaid
    graph TD
      A[Christmas] -->|Get money| B(Go shopping)
      subgraph 1test["id starting with number"]
      A
      end
      style 1test fill:#F99,stroke-width:2px,stroke:#F0F
    
```

--------------------------------

### Graph with classDef and subgraph

Source: https://github.com/mermaid-js/mermaid/blob/develop/e2e/platform/subgraph.html

Defines a graph TD with a class definition and a subgraph, applying the class to nodes and styling the subgraph.

```mermaid
    graph TD
      A.a[Christmas]:::someclass -->|Get money| B(Go shopping):::someclass
      subgraph test["id starting with number"]
      A.a
      end
      style test fill:#F99,stroke-width:2px,stroke:#F0F
      classDef someclass fill:#f96;
    
```

--------------------------------

### EBNF: Style @Style = STYLE idList styles

Source: https://github.com/mermaid-js/mermaid/blob/develop/v13/docs/syntax/er.md

Defines a style statement for one entity or subgraph.

```ebnf
Style @Style = STYLE idList styles ;
```

--------------------------------

### Style today marker with todayMarker key

Source: https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/gantt.md

Set the `todayMarker` configuration to a CSS-like string to style the current date marker. The value includes stroke width, color, and opacity.

```gantt
todayMarker stroke-width:5px,stroke:#0f0,opacity:0.5
```

--------------------------------

### classDef style properties (e.g. `stroke-dasharray`) in the flowchart grammar

Source: https://github.com/mermaid-js/mermaid/blob/develop/packages/diagram-flowchart/grammar/flowchart.ebnf

Answers the `classDef stroke-dasharray` compatibility point: `ClassDef` parses `classDef name styles`, and `styles = style { COMMA style }` with each `style` being a run of NODE_STRING/`:`/number tokens — exactly the shape of 8.8.2-style declarations like `classDef C1 stroke-dasharray:4` (the grammar rule for `class`, `linkStyle` and `style` share the same styles list).

```ebnf
(** `subgraph id`, `subgraph id [title]` or `subgraph`, then statements, then `end`. *)
Subgraph @Subgraph = subgraph SPACE textNoTags [ SQS text SQE ] separator document end
  | subgraph separator document end ;

(** `style id fill:#f9f,stroke:#333`: styles one node or subgraph. *)
Style @Style = STYLE SPACE idString SPACE styles ;
(** `classDef name fill:#f9f,color:#000`: defines a class of styles; `classDef default …`
styles every node without a class. *)
ClassDef @ClassDef = CLASSDEF SPACE idString SPACE styles ;
(** `class A,B name`: gives nodes a class (as `A:::name` does). *)
Class @Class = CLASS SPACE idString SPACE idString ;
(** `linkStyle 0,2 stroke:#f00`: styles links by their position in the source, from 0;
`linkStyle default …` styles every link; `interpolate curve` sets their curve. *)
LinkStyle @LinkStyle = LINKSTYLE SPACE ( DEFAULT | numList ) SPACE
  ( styles | INTERPOLATE SPACE alphaNum [ SPACE styles ] ) ;
numList = NUM { COMMA NUM } ;
styles = style { COMMA style } ;
style = ( NUM | NODE_STRING | COLON | SPACE | BRKT | STYLE )+ ;
```
