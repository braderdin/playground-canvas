# python — decimal Decimal getcontext fractions Fraction precision

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### Set decimal precision with getcontext().prec

Source: https://github.com/python/cpython/blob/main/Doc/library/decimal.rst

Use getcontext().prec to change the precision of decimal arithmetic. The default precision is 28 places; setting it to 6 makes Decimal(1) / Decimal(7) produce Decimal('0.142857').

```pycon
>>> from decimal import *
>>> getcontext().prec = 6
>>> Decimal(1) / Decimal(7)
Decimal('0.142857')
>>> getcontext().prec = 28
>>> Decimal(1) / Decimal(7)
Decimal('0.1428571428571428571428571429')
```

--------------------------------

### Import decimal and view/set context precision

Source: https://github.com/python/cpython/blob/main/Doc/library/decimal.rst

Start by importing the decimal module and inspecting the current context with getcontext(). Set a new precision by assigning to getcontext().prec.

```python
>>> from decimal import *
>>> getcontext()
Context(prec=28, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
        capitals=1, clamp=0, flags=[], traps=[Overflow, DivisionByZero,
        InvalidOperation])

>>> getcontext().prec = 7       # Set a new precision
```

--------------------------------

### decimal.getcontext()

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.4.rst

Returns the current thread-local default context for decimal operations. The context's properties (precision, rounding, traps) can be modified to alter default behavior.

```APIDOC
## decimal.getcontext()

### Description
Returns the current thread-local default context for decimal operations. The context's properties (precision, rounding, traps) can be modified to alter default behavior.

### Method
decimal.getcontext()

### Parameters
None

### Response
- **Context** - The current default context instance.

### Example
```python3
>>> decimal.getcontext().prec
28
>>> decimal.Decimal(1) / decimal.Decimal(7)
Decimal("0.1428571428571428571428571429")
>>> decimal.getcontext().prec = 9
>>> decimal.Decimal(1) / decimal.Decimal(7)
Decimal("0.142857143")
```
```

--------------------------------

### Change default decimal context precision

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.4.rst

Shows the effect of changing the precision of the thread-local default context via getcontext().prec. The default precision is 28; setting it to 9 changes the result of dividing Decimal(1) by Decimal(7).

```python3
>>> decimal.getcontext().prec
28
>>> decimal.Decimal(1) / decimal.Decimal(7)
Decimal("0.1428571428571428571428571429")
>>> decimal.getcontext().prec = 9
>>> decimal.Decimal(1) / decimal.Decimal(7)
Decimal("0.142857143")
```

--------------------------------

### Set decimal precision with getcontext().prec

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/stdlib2.rst

The decimal module provides arithmetic with as much precision as needed. Setting getcontext().prec to 36 makes Decimal(1) / Decimal(7) produce a 36-digit result.

```python3
>>> getcontext().prec = 36
>>> Decimal(1) / Decimal(7)
Decimal('0.142857142857142857142857142857142857')
```
