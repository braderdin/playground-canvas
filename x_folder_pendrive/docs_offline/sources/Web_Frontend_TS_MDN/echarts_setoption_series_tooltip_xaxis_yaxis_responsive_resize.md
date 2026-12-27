# echarts — setOption series tooltip xAxis yAxis responsive resize

- Category: Web_Frontend_TS_MDN
- Library ID: /apache/echarts-doc
- Source: Context7 MCP

### Tooltip formatter and responsive window resize handling

Source: https://github.com/apache/echarts-doc/blob/master/en/tutorial/drag-example.md

Code from the 'Implement Dragging' tutorial: a `tooltip.formatter` function that customizes tooltip content, and a `window.addEventListener('resize', ...)` handler that re-syncs graphic elements so the chart stays responsive when the container size changes. The `// ...` marks omitted tutorial prose/other snippets between the two consecutive blocks.

```javascript
window.addEventListener('resize', function () {
    // Re-calculate the position of each circle and update chart using `setOption`.
    myChart.setOption({
        graphic: echarts.util.map(data, function (item, dataIndex) {
            return {
                position: myChart.convertToPixel('grid', item)
            };
        })
    });
});

// ...

myChart.setOption({
    ...,
    tooltip: {
        // Means disable default "show/hide rule".
        triggerOn: 'none',
        formatter: function (params) {
            return 'X: ' + params.data[0].toFixed(2) + '<br>Y: ' + params.data[1].toFixed(2);
        }
    }
});
```

--------------------------------

### React to container/window resize and re-render the chart

Source: https://github.com/apache/echarts-doc/blob/master/en/tutorial/drag-example.md

Verbatim resize-handling pattern from the official drag-example tutorial: it registers a window 'resize' listener and updates the chart when the canvas size changes (the tutorial states these lines make the graphic elements responsive to change of canvas size).

```typescript
window.addEventListener('resize', function () {
    // Re-calculate the position of each circle and update chart using `setOption`.
    myChart.setOption({
        graphic: echarts.util.map(data, function (item, dataIndex) {
            return {
                position: myChart.convertToPixel('grid', item)
            };
        })
    });
});
```

--------------------------------

### Set responsive layout options in media rules

Source: https://github.com/apache/echarts-doc/blob/master/en/tutorial/media-query.md

Applies layout options for components and series based on container aspect ratio and width. When multiple queries match, later defined rules merge later and take higher priority.

```javascript
media: [
    ...,
    {
        query: {
            maxAspectRatio: 1           // when length-to-width ratio is less than 1
        },
        option: {
            legend: {                   // legend is placed in middle-bottom
                right: 'center',
                bottom: 0,
                orient: 'horizontal'    // horizontal layout of legend
            },
            series: [                   // left and right layout of two pie charts
                {
                    radius: [20, '50%'],
                    center: ['50%', '30%']
                },
                {
                    radius: [30, '50%'],
                    center: ['50%', '70%']
                }
            ]
        }
    },
    {
        query: {
            maxWidth: 500               // when container width is smaller than 500
        },
        option: {
            legend: {
                right: 10,              // legend is placed in middle-right
                top: '15%',
                orient: 'vertical'      // vertical layout
            },
            series: [                   // top and bottom layout of two pie charts
                {
                    radius: [20, '50%'],
                    center: ['50%', '30%']
                },
                {
                    radius: [30, '50%'],
                    center: ['50%', '75%']
                }
            ]
        }
    },
    ...
]
```

--------------------------------

### echartsInstance.setOption

Source: https://github.com/apache/echarts-doc/blob/master/en/api/echarts-instance.md

Universal interface to configure items and data, update components, and trigger animations on chart state changes.

```APIDOC
## echartsInstance.setOption

### Description
Universal interface to update configuration items and data. ECharts merges new parameters and data, then refreshes the chart. If animation is enabled, ECharts presents data changes through transition animations.

### Signatures
```ts
chart.setOption(option: Object, notMerge?: boolean, lazyUpdate?: boolean)
```
or
```ts
chart.setOption(option: Object, opts?: {
    notMerge?: boolean;
    replaceMerge?: string | string[];
    lazyUpdate?: boolean;
    silent?: boolean;
})
```

### Parameters
- **option** (`Object` / `ECOption`) - Required - Configuration item and data.
- **notMerge** (`boolean`) - Optional - Whether not to merge with previous option. Default is `false`.
- **lazyUpdate** (`boolean`) - Optional - Whether to defer updating until next animation frame. Default is `false`.
- **opts** (`Object`) - Optional - Configuration options object:
  - **notMerge** (`boolean`) - Optional - Default is `false`. If `true`, existing components are removed and recreated according to new `option`.
  - **replaceMerge** (`string | string[]`) - Optional - Component main types (e.g., `'xAxis'`, `'series'`) to merge in `Replace Merge` mode.
  - **lazyUpdate** (`boolean`) - Optional - Default is `false`. If `true`, chart updates in next animation frame.
  - **silent** (`boolean`) - Optional - Default is `false`. Whether to prevent triggering events when updating option.
```

--------------------------------

### series > tooltip > trigger

Source: https://github.com/apache/echarts-doc/blob/master/en/option/partial/tooltip-common.md

Override the tooltip trigger type for this series.

Options:
+ `'item'`
+ `'axis'`
+ `'none'` or `false`: Do not trigger tooltip in this series.
