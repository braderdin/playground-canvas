# recharts — ResponsiveContainer LineChart BarChart Tooltip Legend

- Category: IDE_Web_Editor_Desktop
- Library ID: /websites/recharts_github_io
- Source: Context7 MCP

### ComposedChart with ResponsiveContainer

Source: https://recharts.github.io/en-US/examples/ComposedResponsiveContainer/

Renders a composed chart (Area, Bar, Line) inside a ResponsiveContainer. The chart uses sample data with keys 'amt', 'pv', and 'uv'. The container is set to 100% width and 300px height.

```jsx
import {

ResponsiveContainer,

ComposedChart,

Line,

Area,

Bar,

XAxis,

YAxis,

CartesianGrid,

Tooltip,

Legend,

} from 'recharts';

// #region Sample data…// #endregion

const Example \= () => {

return (

<div style\={{ width: '100%', height: 300 }}>

<ResponsiveContainer\>

<ComposedChart

width\={500}

height\={400}

data\={data}

margin\={{

top: 20,

right: 20,

bottom: 20,

left: 20,

}}

\>

<CartesianGrid />

<XAxis dataKey\="name" scale\="band" />

<YAxis />

<Tooltip />

<Legend />

<Area type\="monotone" dataKey\="amt" fill\="#8884d8" stroke\="#8884d8" />

<Bar dataKey\="pv" barSize\={20} fill\="#413ea0" />

<Line type\="monotone" dataKey\="uv" stroke\="#ff7300" />

</ComposedChart\>

</ResponsiveContainer\>

</div>

);

};

export default Example;
```

--------------------------------

### LineChart

Source: https://recharts.github.io/api/LineChart/

LineChart is a chart component that displays data as a line series. It consumes context from ResponsiveContainer and provides context for child components like Line, XAxis, YAxis, Tooltip, etc. This component accepts various props to configure the chart's appearance and behavior.

```APIDOC
## LineChart

### Description
LineChart is a chart component that displays data as a line series. It consumes context from ResponsiveContainer and provides context for child components like Line, XAxis, YAxis, Tooltip, etc. This component accepts various props to configure the chart's appearance and behavior.

### Props

#### accessibilityLayer (boolean, optional)
Turn on accessibility support for keyboard-only and screen reader users. Default: `true`.

#### barCategoryGap (number | string, optional)
The gap between two bar categories, which can be a percent value or a fixed value. Default: `"10%"`.

#### barGap (number | string, optional)
The gap between two bars in the same category. Default: `4`.

#### barSize (number | string, optional)
The width or height of each bar. If not specified, the size of the bar will be calculated by the barCategoryGap, barGap and the quantity of bar groups.

#### baseValue ("dataMax" | "dataMin" | number, optional)
Configures the starting value used to build the internal baseline for non-ranged, non-stacked areas. Note: `dataMin` and `dataMax` actually read the domain instead. This uses the same `BaseValue` resolution as the `baseValue` prop on `<Area />`, but acts as a fallback: item-level `Area.baseValue` takes precedence over the chart-level `baseValue`. Ignored for stacked areas and for ranged areas where `dataKey` already returns `[min, max]` tuples. Note that the baseValue does not interact with `animationInterpolateFn`; baseValue is always animated by linear interpolation.

#### children (ReactNode, optional)
The child components of the LineChart.

#### className (string, optional)
Additional CSS class name for the chart container.

#### compact (boolean, optional)
Whether to use compact mode.

#### cursor (union of 45 variants, optional)
The CSS cursor style applied to the chart container. Useful for setting the mouse cursor when hovering over the chart (e.g. `"pointer"`, `"crosshair"`).

#### data (ReadonlyArray<DataPointType>, optional)
The source data. Each element should be an object. The properties of each object represent the values of different data dimensions. Use the `dataKey` prop to specify which properties to use.

Format:
```
data={[{ name: 'a', value: 12 }]}
data={[{ label: 'foo', measurements: [5, 12] }]}
```

#### dataKey (Function | number | string, optional)
The key to access the data value in each data object.

#### desc (string, optional)
Description of the chart.

#### height (`${number}%` | number, optional)
The height of chart container. Can be a number or a percent string like "100%".

### Parent Components
LineChart consumes context provided by these components:
- `<ResponsiveContainer />`

### Child Components
LineChart provides context for these components:
- `<Area />`
- `<Bar />`
- `<Brush />`
- `<CartesianGrid />`
- `<Label />`
- `<Line />`
- `<ReferenceArea />`
- `<ReferenceDot />`
- `<ReferenceLine />`
- `<Scatter />`
- `<Tooltip />`
- `<XAxis />`
- `<YAxis />`
- `<ZAxis />`

### Example
```jsx
import { Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, createHorizontalChart } from 'recharts';
import { generateMockData, MockDataType, RechartsDevtools } from '@recharts/devtools';

const data: Array<MockDataType> = generateMockData(6, 26213);

const Typed = createHorizontalChart<MockDataType, string, number>()({ XAxis, YAxis, Tooltip, Line });

export default function Example() {
  return (
    <Typed.LineChart
      style={{ width: '100%', maxWidth: '700px', height: '100%', maxHeight: '70vh', aspectRatio: 1.618 }}
      responsive
      data={data}
      margin={{
        top: 5,
        right: 0,
        left: 0,
        bottom: 5,
      }}
    >
      <CartesianGrid />
      <Typed.XAxis dataKey="label" />
    </Typed.LineChart>
  );
}
```
```

--------------------------------

### ResponsiveContainer > 子组件

Source: https://recharts.github.io/zh-CN/api/ResponsiveContainer/

ResponsiveContainer provides context for these components:

- `<AreaChart />`
- `<BarChart />`
- `<ComposedChart />`
- `<FunnelChart />`
- `<LineChart />`
- `<PieChart />`
- `<RadarChart />`
- `<RadialBarChart />`
- `<Sankey />`
- `<ScatterChart />`
- `<SunburstChart />`
- `<Treemap />`

--------------------------------

### Simple BarChart with RechartsDevtools

Source: https://recharts.github.io/en-US/examples/SimpleBarChart/

Renders a responsive bar chart with two bars (x and y) using mock data from @recharts/devtools. Includes CartesianGrid, XAxis, YAxis, Tooltip, Legend, and RechartsDevtools. The chart is constrained to a max width of 700px and a 1.618 aspect ratio.

```jsx
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

import { generateMockData, RechartsDevtools } from '@recharts/devtools';

const data = generateMockData(6, 823);

const SimpleBarChart = () => {

return (

<BarChart

style={{ width: '100%', maxWidth: '700px', maxHeight: '70vh', aspectRatio: 1.618 }}

responsive

data={data}

margin={{

top: 5,

right: 0,

left: 0,

bottom: 5,

}}

>

<CartesianGrid />

<XAxis dataKey="label" />

<YAxis width="auto" />

<Tooltip />

<Legend />

<Bar dataKey="x" radius={[10, 10, 0, 0]} />

<Bar dataKey="y" radius={[10, 10, 0, 0]} />

<RechartsDevtools />

</BarChart>

);

};

export default SimpleBarChart;
```

--------------------------------

### Simple Bar Chart with RechartsDevtools

Source: https://recharts.github.io/api/BarChart/

Example of a simple bar chart using BarChart with two Bar series. Uses generateMockData from @recharts/devtools and includes CartesianGrid, XAxis, YAxis, Tooltip, and Legend.

```jsx
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

import { generateMockData, RechartsDevtools } from '@recharts/devtools';

const data = generateMockData(6, 823);

const SimpleBarChart = () => {

return (

<BarChart

style={{ width: '100%', maxWidth: '700px', maxHeight: '70vh', aspectRatio: 1.618 }}

responsive

data={data}

margin={{

top: 5,

right: 0,

left: 0,

bottom: 5,

}}

>

<CartesianGrid />

<XAxis dataKey="label" />

<YAxis width="auto" />

<Tooltip />

<Legend />

<Bar dataKey="x" radius={[10, 10, 0, 0]} />

<Bar dataKey="y" radius={[10, 10, 0, 0]} />

</BarChart>

);

};
```
