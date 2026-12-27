# dayjs — format add subtract diff plugin relativeTime utc

- Category: Web_Browser_SQL_State_JS
- Library ID: /iamkun/dayjs
- Source: Context7 MCP

### Install and extend relativeTime plugin

Source: https://github.com/iamkun/dayjs

Import and extend the relativeTime plugin to enable fromNow, toNow, from, and to methods. Optionally extend with utc so fromNow/toNow on UTC instances reference a UTC 'now'.

```javascript
import relativeTime from 'dayjs/plugin/relativeTime'
dayjs.extend(relativeTime)
```

--------------------------------

### Plugin: `utc` > Overridden methods

Source: https://github.com/iamkun/dayjs

The plugin overrides these prototype methods for UTC-aware behavior:

- `plugin/utc.Dayjs.parse(cfg)` — sets `this.$u = true` when `cfg.utc`; carries over
  `cfg.$offset` from `wrapper`.
- `plugin/utc.Dayjs.init()` — reads UTC date parts (`getUTCFullYear`, `getUTCMonth`, ...)
  instead of local parts when `$u` is set.
- `plugin/utc.Dayjs.format(formatStr)` — defaults the template to `'YYYY-MM-DDTHH:mm:ss[Z]'` for
  UTC instances instead of `FORMAT_DEFAULT`.
- `plugin/utc.Dayjs.valueOf()` — subtracts the applied `$offset` (plus cached local offset) in
  milliseconds so the instant matches the displayed offset.
- `plugin/utc.Dayjs.toISOString()` / `plugin/utc.Dayjs.toString()` — delegate to `this.toDate()`.
- `plugin/utc.Dayjs.toDate(type)` — with `type === 's'` and a `$offset`, re-parses the
  `'YYYY-MM-DD HH:mm:ss:SSS'` format string so local methods see the offset
  wall time.
- `plugin/utc.Dayjs.diff(input, units, float)` — falls back to comparing via `local()` when one
  side is UTC and the other is not.

```javascript
// Full example with error-ish input handling
const d = dayjs.utc('2019-01-25')
console.log(d.format())                 // '2019-01-25T00:00:00Z'
console.log(d.utcOffset('not-an-offset').format()) // unchanged instance
console.log(d.isUTC())                  // true
const back = d.local()                  // local mode, same instant
```

--------------------------------

### Install and extend the UTC plugin

Source: https://github.com/iamkun/dayjs

Import the UTC plugin from 'dayjs/plugin/utc' and extend Day.js with it. Required before using any UTC methods.

```javascript
import utc from 'dayjs/plugin/utc'
dayjs.extend(utc)
```

--------------------------------

### diff usage examples

Source: https://github.com/iamkun/dayjs

JavaScript examples showing diff with no unit (milliseconds), with a month unit, and with a float flag. Month/day/week diffs account for UTC offsets; float false floors the result toward zero for negatives.

```javascript
date1.diff(date2)                    // 20214000000 (milliseconds)
date1.diff('2018-06-05', 'month')    // 7
date1.diff('2018-06-05', 'month', true) // 7.655...
```

--------------------------------

### dayjs#diff() — millisecond difference between two dates

Source: https://github.com/iamkun/dayjs/blob/dev/src/index.js

The core `diff` method subtracts one date from another and returns the difference. `const diff = this - that` is the raw millisecond difference (valueOf()/getTime()), and the switch's `default` branch returns that millisecond value directly when no unit is specified. It also computes all other units (second, minute, hour, day...) by dividing that same millisecond diff by the corresponding MS constants. The call is fully synchronous: it computes and returns a number immediately with no timers, deferred callbacks, or future scheduling — `dayjs('2020-01-01').diff('2019-01-01')` yields milliseconds right away.

```javascript
  diff(input, units, float) {
    const unit = Utils.p(units)
    const that = dayjs(input)
    const zoneDelta = (that.utcOffset() - this.utcOffset()) * C.MILLISECONDS_A_MINUTE
    const diff = this - that
    const getMonth = () => Utils.m(this, that)

    let result
    switch (unit) {
      case C.Y:
        result = getMonth() / 12
        break
      case C.M:
        result = getMonth()
        break
      case C.Q:
        result = getMonth() / 3
        break
      case C.W:
        result = (diff - zoneDelta) / C.MILLISECONDS_A_WEEK
        break
      case C.D:
        result = (diff - zoneDelta) / C.MILLISECONDS_A_DAY
        break
      case C.H:
        result = diff / C.MILLISECONDS_A_HOUR
        break
      case C.MIN:
        result = diff / C.MILLISECONDS_A_MINUTE
        break
      case C.S:
        result = diff / C.MILLISECONDS_A_SECOND
        break
      default:
        result = diff // milliseconds
        break
    }

    return float ? result : Utils.a(result)
  }
```
