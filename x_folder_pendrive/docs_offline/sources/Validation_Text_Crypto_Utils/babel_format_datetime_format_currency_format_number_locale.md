# babel — format_datetime format_currency format_number locale

- Category: Validation_Text_Crypto_Utils
- Library ID: /python-babel/babel
- Source: Context7 MCP

### format_decimal and format_currency: locale-aware number and currency formatting

Source: https://github.com/python-babel/babel/blob/master/babel/numbers.py

babel.numbers.format_decimal and babel.numbers.format_currency format numbers and currency values according to a locale (a babel.core.Locale object or an identifier such as 'en_US'). format_decimal applies the locale's decimal/grouping separators and decimal format pattern; format_currency applies the locale's currency symbol and currency format pattern (or an explicit pattern), honoring currency_digits, format_type (standard/accounting/name) and numbering_system.

```python
def format_decimal(
    number: float | decimal.Decimal | str,
    format: str | NumberPattern | None = None,
    locale: Locale | str | None = None,
    decimal_quantization: bool = True,
    group_separator: bool = True,
    *,
    numbering_system: Literal["default"] | str = "latn",
) -> str:
    """Return the given decimal number formatted for a specific locale.
    # ...
    """
    locale = Locale.parse(locale or LC_NUMERIC)
    if format is None:
        format = locale.decimal_formats[format]
    pattern = parse_pattern(format)
    return pattern.apply(
        number,
        locale,
        decimal_quantization=decimal_quantization,
        group_separator=group_separator,
        numbering_system=numbering_system,
    )
# ...
def format_currency(
    number: float | decimal.Decimal | str,
    currency: str,
    format: str | NumberPattern | None = None,
    locale: Locale | str | None = None,
    currency_digits: bool = True,
    format_type: Literal["name", "standard", "accounting"] = "standard",
    decimal_quantization: bool = True,
    group_separator: bool = True,
    *,
    numbering_system: Literal["default"] | str = "latn",
) -> str:
    """Return formatted currency value.
    # ...
    """
    locale = Locale.parse(locale or LC_MONETARY)

    if format_type == 'name':
        return _format_currency_long_name(
            number,
            currency,
            locale=locale,
            format=format,
            currency_digits=currency_digits,
            decimal_quantization=decimal_quantization,
            group_separator=group_separator,
            numbering_system=numbering_system,
        )

    if format:
        pattern = parse_pattern(format)
    else:
        try:
            pattern = locale.currency_formats[format_type]
        except KeyError:
            raise UnknownCurrencyFormatError(
                f"{format_type!r} is not a known currency format type",
            ) from None

    return pattern.apply(
        number,
        locale,
        currency=currency,
        currency_digits=currency_digits,
        decimal_quantization=decimal_quantization,
        group_separator=group_separator,
        numbering_system=numbering_system,
    )
```

--------------------------------

### format_currency numbering_system parameter defaults to 'latn'

Source: https://github.com/python-babel/babel/blob/master/babel/numbers.py

The keyword-only numbering_system parameter of format_currency (and other formatters in babel.numbers) defaults to the string 'latn' (Latin digits). Passing the special value 'default' selects the locale's own default numbering system.

```python
def format_currency(
    number: float | decimal.Decimal | str,
    currency: str,
    format: str | NumberPattern | None = None,
    locale: Locale | str | None = None,
    currency_digits: bool = True,
    format_type: Literal["name", "standard", "accounting"] = "standard",
    decimal_quantization: bool = True,
    group_separator: bool = True,
    *,
    numbering_system: Literal["default"] | str = "latn",
) -> str:
```

--------------------------------

### Locale-bound date and number formatting via the Format class

Source: https://github.com/python-babel/babel/blob/master/babel/support.py

The Format wrapper class binds Babel's date and number formatting functions (format_date, format_decimal, etc.) to a specific locale and time zone, so you can call fmt.date(...), fmt.datetime(...), fmt.number(...), fmt.decimal(...) and get locale-correct output. Other methods (datetime, time, timedelta) were elided between date and number.

```python
class Format:
    """Wrapper class providing the various date and number formatting functions
    bound to a specific locale and time-zone.

    >>> from babel.util import UTC
    >>> from datetime import date
    >>> fmt = Format('en_US', UTC)
    >>> fmt.date(date(2007, 4, 1))
    'Apr 1, 2007'
    >>> fmt.decimal(1.2345)
    '1.234'
    """

    def __init__(
        self,
        locale: Locale | str,
        tzinfo: _datetime.tzinfo | None = None,
        *,
        numbering_system: Literal["default"] | str = "latn",
    ) -> None:
        """Initialize the formatter.

        :param locale: the locale identifier or `Locale` instance
        :param tzinfo: the time-zone info (a `tzinfo` instance or `None`)
        :param numbering_system: The numbering system used for formatting number symbols. Defaults to "latn".
                                 The special value "default" will use the default numbering system of the locale.
        """
        self.locale = Locale.parse(locale)
        self.tzinfo = tzinfo
        self.numbering_system = numbering_system

    def date(
        self,
        date: _datetime.date | None = None,
        format: _PredefinedTimeFormat | str = 'medium',
    ) -> str:
        """Return a date formatted according to the given pattern.

        >>> from datetime import date
        >>> fmt = Format('en_US')
        >>> fmt.date(date(2007, 4, 1))
        'Apr 1, 2007'
        """
        return format_date(date, format, locale=self.locale)

# ...

    def number(self, number: float | Decimal | str) -> str:
        """Return an integer number formatted for the locale.

        >>> fmt = Format('en_US')
        >>> fmt.number(1099)
        '1,099'
        """
        return format_decimal(
            number,
            locale=self.locale,
            numbering_system=self.numbering_system,
        )

    def decimal(self, number: float | Decimal | str, format: str | None = None) -> str:
        """Return a decimal number formatted for the locale.

        >>> fmt = Format('en_US')
        >>> fmt.decimal(1.2345)
        '1.234'
        """
        return format_decimal(
            number,
            format,
            locale=self.locale,
            numbering_system=self.numbering_system,
        )
```

--------------------------------

### Date and Time

Source: https://github.com/python-babel/babel/blob/master/docs/dates.rst

When working with date and time information in Python, you commonly use the
classes `date`, `datetime` and/or `time` from the datetime package.
Babel provides functions for locale-specific formatting of those objects in its
`dates` module:

As this example demonstrates, Babel will automatically choose a date format
that is appropriate for the requested locale.

The `format_*()` functions also accept an optional `format` argument, which
allows you to choose between one of four format variations:

> * `short`,
> * `medium` (the default),
> * `long`, and
> * `full`.

For example:

--------------------------------

### Number Formatting

Source: https://github.com/python-babel/babel/blob/master/docs/numbers.rst

Support for locale-specific formatting and parsing of numbers is provided by
the `babel.numbers` module:
