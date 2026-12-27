# mdn-web-docs — javascript map set weakmap intl datetimeformat numberformat

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### WeakMap() constructor

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/weakmap/index.md

Creates a new WeakMap object. The WeakMap constructor is used to instantiate a collection of key-value pairs where keys are weakly referenced.

```APIDOC
## WeakMap()

### Description
Creates a new `WeakMap` object.

### Method
Constructor

### Endpoint
`new WeakMap()`

### Parameters
No parameters are documented in the source.

### Response
Returns a new `WeakMap` instance.
```

--------------------------------

### Intl.DateTimeFormat with explicit timeZone and hourCycle options calling format()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/datetimeformat/index.md

From the Intl.DateTimeFormat() constructor docs. Shows constructing a formatter with explicit hourCycle: "h12" and timeZone: "UTC" options, then invoking the format() instance method (a formatting member) to produce a locale-aware string.

```javascript
const date = Date.UTC(2012, 11, 17, 4, 0, 42);

console.log(
  new Intl.DateTimeFormat("en-GB", {
    hour: "numeric",
    hourCycle: "h12",
    dayPeriod: "short",
    timeZone: "UTC",
  }).format(date),
);
// "4 at night"  (same formatting in en-GB for all dayPeriod values)
```

--------------------------------

### Formatting ruble (RUB) values with Intl.NumberFormat for a Russian locale

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/intl/numberformat/format/index.md

From the Intl.NumberFormat.prototype.format() reference page: creates a ru-RU currency formatter for RUB and uses format() to output a localized ruble value ("654 321,99 ₽"). This directly answers the ruble-formatting part of the query; the repo contains no single example combining it with the four-field filter/Set/[hidden]/dataset offerId/radio-change pattern described.

```javascript
const options = { style: "currency", currency: "RUB" };
const numberFormat = new Intl.NumberFormat("ru-RU", options);
console.log(numberFormat.format(654321.987));
// "654 321,99 ₽"
```

--------------------------------

### WeakMap.prototype.set()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/weakmap/index.md

Adds a new entry with a specified key and value to this WeakMap, or updates an existing entry if the key already exists.

```APIDOC
## WeakMap.prototype.set()

### Description
Adds a new entry with a specified key and value to this `WeakMap`, or updates an existing entry if the key already exists.

### Method
Instance method

### Endpoint
`weakMap.set(key, value)`

### Parameters
- **key** - The key of the entry to add or update.
- **value** - The value to associate with the key.

### Response
No return value is documented in the source.
```

--------------------------------

### Formatting timezone names including shortOffset with Intl.DateTimeFormat

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/datetimeformat/index.md

JavaScript example looping over all `timeZoneName` options (short, long, shortOffset, longOffset, shortGeneric, longGeneric) to format a date with a given timezone, showing output like `shortOffset: 12/16/2021, GMT-8`.

```javascript
const date = Date.UTC(2021, 11, 17, 3, 0, 42);
const timezoneNames = [
  "short",
  "long",
  "shortOffset",
  "longOffset",
  "shortGeneric",
  "longGeneric",
];

for (const zoneName of timezoneNames) {
  // Do something with currentValue
  const formatter = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/Los_Angeles",
    timeZoneName: zoneName,
  });
  console.log(`${zoneName}: ${formatter.format(date)}`);
}
```
