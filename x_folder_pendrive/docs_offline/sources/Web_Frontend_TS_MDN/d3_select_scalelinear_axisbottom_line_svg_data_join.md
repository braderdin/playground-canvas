# d3 — select scaleLinear axisBottom line svg data join

- Category: Web_Frontend_TS_MDN
- Library ID: /d3/d3
- Source: Context7 MCP

### axisBottom(scale)

Source: https://github.com/d3/d3/blob/main/docs/d3-axis.md

Constructs a new bottom-oriented axis generator for the given scale. Ticks are drawn below the horizontal domain path.

```APIDOC
## axisBottom(scale)

### Description
Constructs a new bottom-oriented axis generator for the given scale, with empty tick arguments, a tick size of 6 and padding of 3. In this orientation, ticks are drawn below the horizontal domain path.

### Parameters
- **scale** (Scale) - Required - The scale to use for the axis.
```

--------------------------------

### Render axis to SVG context with d3.axisBottom

Source: https://github.com/d3/d3/blob/main/docs/d3-axis.md

Appends a G element to an SVG selection and calls the axis with the bottom orientation. The transform attribute positions the axis at the bottom of the chart using height and marginBottom variables.

```javascript
svg.append("g")
    .attr("transform", `translate(0,${height - marginBottom})`)
    .call(d3.axisBottom(x));
```

--------------------------------

### Dynamic axes with D3 data joins in Svelte (LinePlot.svelte)

Source: https://github.com/d3/d3/blob/main/docs/getting-started.md

Extends the previous example with reactive axes using d3.select and d3.axisLeft/axisBottom. Uses bind:this to attach axis groups. Updates axes efficiently as data changes.

```svelte
<script>
  import * as d3 from 'd3';

  export let data;
  export let width = 640;
  export let height = 400;
  export let marginTop = 20;
  export let marginRight = 20;
  export let marginBottom = 30;
  export let marginLeft = 40;

  let gx;
  let gy;

  $: x = d3.scaleLinear([0, data.length - 1], [marginLeft, width - marginRight]);
  $: y = d3.scaleLinear(d3.extent(data), [height - marginBottom, marginTop]);
  $: line = d3.line((d, i) => x(i), y);
  $: d3.select(gy).call(d3.axisLeft(y));
  $: d3.select(gx).call(d3.axisBottom(x));
</script>
<svg width={width} height={height}>
  <g bind:this={gx} transform="translate(0,{height - marginBottom})" />
  <g bind:this={gy} transform="translate({marginLeft},0)" />
  <path fill="none" stroke="currentColor" stroke-width="1.5" d={line(data)} />
  <g fill="white" stroke="currentColor" stroke-width="1.5">
    {#each data as d, i}
      <circle key={i} cx={x(i)} cy={y(d)} r="2.5" />
    {/each}
  </g>
</svg>
```

--------------------------------

### selection.join(enter, update, exit)

Source: https://github.com/d3/d3/blob/main/docs/d3-selection/joining.md

Appends, removes and reorders elements as necessary to match the data previously bound by selection.data, returning the merged enter and update selection. This method is a convenient alternative to the explicit general update pattern, replacing selection.enter, selection.exit, selection.append, selection.remove, and selection.order.

```APIDOC
## selection.join(enter, update, exit)

### Description
Appends, removes and reorders elements as necessary to match the data that was previously bound by selection.data, returning the merged enter and update selection. This method is a convenient alternative to the explicit general update pattern, replacing selection.enter, selection.exit, selection.append, selection.remove, and selection.order.

### Method
join

### Parameters
- **enter** (function or string) - Required - The enter function or a string shorthand for selection.append with the given element name.
- **update** (function) - Optional - The update function, defaults to the identity function.
- **exit** (function) - Optional - The exit function, defaults to calling selection.remove.

### Returns
- The merged enter and update selection.

### Request Example
```js
svg.selectAll("circle")
  .data(data)
  .join("circle")
    .attr("fill", "none")
    .attr("stroke", "black");
```

### Request Example
```js
svg.selectAll("circle")
  .data(data)
  .join(
    enter => enter.append("circle"),
    update => update,
    exit => exit.remove()
  )
    .attr("fill", "none")
    .attr("stroke", "black");
```

### Request Example
```js
svg.selectAll("circle")
  .data(data)
  .join(
    enter => enter.append("circle").attr("fill", "green"),
    update => update.attr("fill", "blue")
  )
    .attr("stroke", "black");
```
```

--------------------------------

### Create and call a bottom axis on a selection

Source: https://github.com/d3/d3/blob/main/docs/d3-axis.md

Appends a G element to an SVG selection and calls d3.axisBottom(x) to populate the axis. The axis is rendered at the origin, so a transform attribute is used to position it.

```js
const gx = svg.append("g")
    .attr("transform", `translate(0,${height - marginBottom})`)
    .call(d3.axisBottom(x));
```
