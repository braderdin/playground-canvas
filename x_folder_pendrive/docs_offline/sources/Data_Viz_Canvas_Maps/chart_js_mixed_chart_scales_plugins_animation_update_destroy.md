# chart.js — mixed chart scales plugins animation update destroy

- Category: Data_Viz_Canvas_Maps
- Library ID: /chartjs/chart.js
- Source: Context7 MCP

### .destroy()

Source: https://github.com/chartjs/chart.js/blob/master/docs/developers/api.md

Destroys a chart instance, cleaning up references and event listeners. Must be called before reusing the canvas for a new chart.

```APIDOC
## .destroy()

### Description
Use this to destroy any chart instances that are created. This will clean up any references stored to the chart object within Chart.js, along with any associated event listeners attached by Chart.js. This must be called before the canvas is reused for a new chart.

### Method
Instance method

### Parameters
None

### Example
```javascript
// Destroys a specific chart instance
myLineChart.destroy();
```
```

--------------------------------

### .update(mode?)

Source: https://github.com/chartjs/chart.js/blob/master/docs/developers/api.md

Triggers an update of the chart, updating scales, legends, and re-rendering. Can be called after modifying the data object. An optional mode can control transition animations.

```APIDOC
## .update(mode?)

### Description
Triggers an update of the chart. This can be safely called after updating the data object. This will update all scales, legends, and then re-render the chart.

### Method
Instance method

### Parameters
- **mode** (string | function) - Optional - A mode to indicate transition configuration should be used. Can be a string value: `'active'`, `'hide'`, `'reset'`, `'resize'`, `'show'`, `undefined`, or `'none'` to skip animations. Can also be a function that receives a context object `{ datasetIndex: number }` and returns a mode string.

### Examples
```javascript
myLineChart.data.datasets[0].data[2] = 50; // Would update the first dataset's value of 'March' to be 50
myLineChart.update(); // Calling update now animates the position of March from 90 to 50.
```

```javascript
// Using string mode
myChart.update('active');

// Using function mode for dataset-specific animations
myChart.update(ctx => ctx.datasetIndex === 0 ? 'active' : 'none');
```
```

--------------------------------

### API > .update(mode?)

Source: https://github.com/chartjs/chart.js/blob/master/docs/developers/api.md

Triggers an update of the chart. This can be safely called after updating the data object. This will update all scales, legends, and then re-render the chart.
A `mode` can be provided to indicate transition configuration should be used. This can be either:

- **string value**: Core calls this method using any of `'active'`, `'hide'`, `'reset'`, `'resize'`, `'show'` or `undefined`. `'none'` is also supported for skipping animations for single update. Please see [animations](../configuration/animations.md) docs for more details.

- **function**: that receives a context object `{ datasetIndex: number }` and returns a mode string, allowing different modes per dataset.

See [Updating Charts](updates.md) for more details.

--------------------------------

### Prevent Animation on Chart Update

Source: https://github.com/chartjs/chart.js/blob/master/docs/developers/updates.md

Call chart.update('none') to update the chart without animation.

```javascript
myChart.update('none');
```

--------------------------------

### Updating Charts > Preventing Animations

Source: https://github.com/chartjs/chart.js/blob/master/docs/developers/updates.md

Sometimes when a chart updates, you may not want an animation. To achieve this you can call `update` with `'none'` as mode.
