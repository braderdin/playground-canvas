# echarts — option series tooltip grid responsive resize

- Category: Web_Frontend_TS_MDN
- Library ID: /apache/echarts-doc
- Source: Context7 MCP

### Media query options for responsive layout

Source: https://github.com/apache/echarts-doc/blob/master/en/option/option.md

Documents the `media` array option for responsive layouts: media queries (`query`) match container dimensions (`minWidth`, `maxWidth`, `minHeight`, `maxHeight`, `minAspectRatio`, `maxAspectRatio`; multiple properties mean "and") and apply a corresponding `option` when matched, which is how ECharts adapts charts on resize between breakpoints.

```markdown
# media(Array)

See [Responsive Mobile-End](tutorial.html#Responsive%20Mobile-End) for details.

## query(Object)

If more than one properties used, it means "and".

### minWidth(number) = undefined

### maxHeight(number) = undefined

### minAspectRatio(number) = undefined

That is the radio of `width / height`. The value can be like `1.3`.

## option(Object)

Each item of this array is an echarts option (`ECUnitOption`). It will be applied when this query is matched.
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

### Configure media query rules in option

Source: https://github.com/apache/echarts-doc/blob/master/en/tutorial/media-query.md

Defines baseOption alongside responsive media query rules. Simple options defined within media queries are merged with baseOption using chart.mergeOption() when query conditions match.

```javascript
option = {
    // here defines baseOption
    title: {...},
    legend: {...},
    series: [{...}, {...}, ...],
    ...,
    media: [ // each rule of media query is defined here
        {
            query: {...},   // write rule here
            option: {       // write options accordingly
                legend: {...},
                ...
            }
        },
        {
            query: {...},   // the second rule
            option: {       // the second option
                legend: {...},
                ...
            }
        },
        {                   // default with no rules,
            option: {       // when all rules fail, use this option
                legend: {...},
                ...
            }
        }
    ]
};
```

--------------------------------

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
