# mdn-web-docs — javascript regex date intl numbers math string methods

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Format dates and numbers with Intl.DateTimeFormat and Intl.NumberFormat

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/intl/index.md

Use Intl to format dates and numbers in a form conventional for a specific language and region. The example logs formatted output for en-US and de-DE locales.

```javascript
const count = 26254.39;
const date = new Date("2012-05-24");

function log(locale) {
  console.log(
    `${new Intl.DateTimeFormat(locale).format(date)} ${new Intl.NumberFormat(
      locale,
    ).format(count)}`,
  );
}

log("en-US"); // 5/24/2012 26,254.39

log("de-DE"); // 24.5.2012 26.254,39
```

--------------------------------

### Match date with capturing groups

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/regular_expressions/capturing_group/index.md

Use a capturing group regex to parse a date in YYYY-MM-DD format. The function returns an array of numbers or null if the input does not match.

```javascript
function parseDate(input) {
  const parts = /^(\d{4})-(\d{2})-(\d{2})$/.exec(input);
  if (!parts) {
    return null;
  }
  return parts.slice(1).map((p) => parseInt(p, 10));
}

parseDate("2019-01-01"); // [2019, 1, 1]
parseDate("2019-06-19"); // [2019, 6, 19]
```

--------------------------------

### Formatting dates across locales with Intl.DateTimeFormat.prototype.format()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/format/index.md

Formats a Date object into locale-specific strings using defined formatting options across different locales including Serbian, British English, and US English.

```javascript
const options = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};
const date = new Date(2012, 5);

const dateTimeFormat1 = new Intl.DateTimeFormat("sr-RS", options);
console.log(dateTimeFormat1.format(date));
// Expected output: "петак, 1. јун 2012."

const dateTimeFormat2 = new Intl.DateTimeFormat("en-GB", options);
console.log(dateTimeFormat2.format(date));
// Expected output: "Friday, 1 June 2012"

const dateTimeFormat3 = new Intl.DateTimeFormat("en-US", options);
console.log(dateTimeFormat3.format(date));
// Expected output: "Friday, June 1, 2012"
```

--------------------------------

### Format numbers with style options using Intl.NumberFormat

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/internationalization/index.md

Formats numbers across decimal, percentage, currency, and unit styles. Currency formatting requires the currency option, while unit formatting requires the unit option.

```javascript
const results = [];
for (const options of [
  { style: "decimal" }, // Format the number as a dimensionless decimal
  { style: "percent" }, // Format the number as a percentage; it is multiplied by 100
  { style: "currency", currency: "USD" }, // Format the number as a US dollar amount
  { style: "unit", unit: "meter" }, // Format the number as a length in meters
]) {
  const nf = new Intl.NumberFormat("en-US", options);
  results.push({ style: options.style, output: nf.format(1234567.89) });
}
console.table(results);
```

--------------------------------

### Math.floor(x)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/math/floor/index.md

Calculates and returns the largest integer less than or equal to a given number. As a static method of Math, it is called directly on the Math namespace.

```APIDOC
## Math.floor(x)

### Description
The `Math.floor()` static method always rounds down and returns the largest integer less than or equal to a given number.

### Syntax
```js
Math.floor(x)
```

### Parameters
- **x** (number) - A number.

### Return Value
- **number** - The largest integer smaller than or equal to `x`. It's the same value as `-Math.ceil(-x)`.

### Examples
```js
Math.floor(5.95); // 5
Math.floor(5.05); // 5
Math.floor(5); // 5
Math.floor(-5.05); // -6

Math.floor(-Infinity); // -Infinity
Math.floor(-45.95); // -46
Math.floor(-45.05); // -46
Math.floor(-0); // -0
Math.floor(0); // 0
Math.floor(4); // 4
Math.floor(45.05); // 45
Math.floor(45.95); // 45
Math.floor(Infinity); // Infinity
```
```
