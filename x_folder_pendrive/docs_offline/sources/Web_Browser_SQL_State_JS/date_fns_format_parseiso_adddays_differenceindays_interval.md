# date-fns — format parseISO addDays differenceInDays interval

- Category: Web_Browser_SQL_State_JS
- Library ID: /date-fns/date-fns
- Source: Context7 MCP

### interval — create an interval between two dates

Source: https://github.com/date-fns/date-fns/blob/main/pkgs/core/src/interval/index.ts

Creates a normalized interval object ({ start, end }) between two dates and validates the values, throwing if either date is invalid or (with assertPositive) if the end is before the start. This is the building block for working with a range of dates.

```typescript
export function interval<
  StartDate extends DateArg<Date>,
  EndDate extends DateArg<Date>,
  Options extends IntervalOptions | undefined = undefined,
>(
  start: StartDate,
  end: EndDate,
  options?: Options,
): IntervalResult<StartDate, EndDate, Options> {
  const [_start, _end] = normalizeDates(options?.in, start, end);

  if (isNaN(+_start)) throw new TypeError("Start date is invalid");
  if (isNaN(+_end)) throw new TypeError("End date is invalid");

  if (options?.assertPositive && +_start > +_end)
    throw new TypeError("End date must be after start date");

  return { start: _start, end: _end } as IntervalResult<
    StartDate,
    EndDate,
    Options
  >;
}
```

--------------------------------

### addDays keeps local wall-clock time across DST changes

Source: https://github.com/date-fns/date-fns/blob/main/pkgs/core/src/addDays/index.ts

addDays mutates the local calendar day via _date.setDate(_date.getDate() + amount), which adds days to the local date while preserving the local time-of-day across daylight saving transitions. The comment notes that 0 days is a no-op specifically to avoid changing times in the hour before the end of DST.

```typescript
  const _date = toDate(date, options?.in);
  if (isNaN(amount)) return constructFrom(options?.in || date, NaN);

  // If 0 days, no-op to avoid changing times in the hour before end of DST
  if (!amount) return _date;

  _date.setDate(_date.getDate() + amount);
  return _date;
```

--------------------------------

### parseISO: date-only ISO strings become local midnight

Source: https://github.com/date-fns/date-fns/blob/main/pkgs/core/src/parseISO/index.ts

For a date-only input with no timezone component (e.g. "2014-02-11"), parseISO does not use JavaScript's default UTC parsing. Instead it takes the UTC components of the parsed instant and applies them with the local setFullYear/setHours, producing a Date at local midnight of that calendar day — so date-only inputs align with local calendar days rather than shifting by the UTC offset.

```typescript
  if (dateStrings.timezone) {
    offset = parseTimezone(dateStrings.timezone);
    if (isNaN(offset)) return invalidDate();
  } else {
    const tmpDate = new Date(timestamp + time);
    const result = toDate(0, options?.in);
    result.setFullYear(
      tmpDate.getUTCFullYear(),
      tmpDate.getUTCMonth(),
      tmpDate.getUTCDate(),
    );
    result.setHours(
      tmpDate.getUTCHours(),
      tmpDate.getUTCMinutes(),
      tmpDate.getUTCSeconds(),
      tmpDate.getUTCMilliseconds(),
    );
    return result;
  }
```

--------------------------------

### format tokens for yyyy-MM-dd

Source: https://github.com/date-fns/date-fns/blob/main/pkgs/core/src/_lib/format/lightFormatters/index.ts

The light formatters behind the format() function for the y, M and d tokens, which is how format(date, 'yyyy-MM-dd') renders a Date as a zero-padded calendar date string: yyyy pads the year to 4 digits, MM pads month+1 to 2 digits and dd pads the day to 2 digits (for a Date such as one produced by parseISO).

```typescript
export const lightFormatters = {
  // Year
  y(date: Date, token: string): string {
    // From http://www.unicode.org/reports/tr35/tr35-31/tr35-dates.html#Date_Format_tokens
    // | Year     |     y | yy |   yyy |  yyyy | yyyyy |
    // |----------|-------|----|-------|-------|-------|
    // | AD 1     |     1 | 01 |   001 |  0001 | 00001 |
    // | AD 12    |    12 | 12 |   012 |  0012 | 00012 |
    // | AD 123   |   123 | 23 |   123 |  0123 | 00123 |
    // | AD 1234  |  1234 | 34 |  1234 |  1234 | 01234 |
    // | AD 12345 | 12345 | 45 | 12345 | 12345 | 12345 |

    const signedYear = date.getFullYear();
    // Returns 1 for 1 BC (which is year 0 in JavaScript)
    const year = signedYear > 0 ? signedYear : 1 - signedYear;
    return addLeadingZeros(token === "yy" ? year % 100 : year, token.length);
  },

  // Month
  M(date: Date, token: string): string {
    const month = date.getMonth();
    return token === "M" ? String(month + 1) : addLeadingZeros(month + 1, 2);
  },

  // Day of the month
  d(date: Date, token: string): string {
    return addLeadingZeros(date.getDate(), token.length);
  },
```

--------------------------------

### Use main module with addDays

Source: https://github.com/date-fns/date-fns/blob/main/pkgs/core/docs/cdn.md

Loads the main CDN bundle and uses dateFns.addDays to add 10 days to a date. The output shows the resulting date.

```html
<script src="https://cdn.jsdelivr.net/npm/@date-fns/cdn@4.4.0/cdn.min.js"></script>
<script>
  dateFns.addDays(new Date(2014, 1, 11), 10);
  //=> Tue Feb 21 2014 00:00:00
</script>
```
