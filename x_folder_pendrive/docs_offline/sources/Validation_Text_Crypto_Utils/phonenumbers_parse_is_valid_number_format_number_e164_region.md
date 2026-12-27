# phonenumbers — parse is_valid_number format_number E164 region

- Category: Validation_Text_Crypto_Utils
- Library ID: /websites/pypi_project_phonenumbers
- Source: Context7 MCP

### Parse Phone Number with Region

Source: https://pypi.org/project/phonenumbers/9.0.9

Parses a phone number string with an optional region code. The PhoneNumber object is created from a string representing a phone number using the parse function. You need to specify the country that the phone number is being dialled from unless the number is in E.164 format.

```python
>>> import phonenumbers
>>> x = phonenumbers.parse("+442083661177", None)
>>> print(x)
Country Code: 44 National Number: 2083661177 Leading Zero: False
>>> type(x)
<class 'phonenumbers.phonenumber.PhoneNumber'>
>>> y = phonenumbers.parse("020 8366 1177", "GB")
>>> print(y)
Country Code: 44 National Number: 2083661177 Leading Zero: False
>>> x == y
True
>>> z = phonenumbers.parse("00 1 650 253 2222", "GB")  # as dialled from GB, not a GB number
>>> print(z)
Country Code: 1 National Number: 6502532222 Leading Zero(s): False

```

--------------------------------

### Format Phone Numbers

Source: https://pypi.org/project/phonenumbers

Format a PhoneNumber object into different standard formats like NATIONAL, INTERNATIONAL, or E.164 using the format_number function.

```python
phonenumbers.format_number(x, phonenumbers.PhoneNumberFormat.NATIONAL)
phonenumbers.format_number(x, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
phonenumbers.format_number(x, phonenumbers.PhoneNumberFormat.E164)

```

--------------------------------

### Validate Phone Numbers

Source: https://pypi.org/project/phonenumbers

Validate parsed phone numbers to check if they are possible or valid. This involves checking digit count and assigned exchanges.

```python
z = phonenumbers.parse("+120012301", None)
print(z)
phonenumbers.is_possible_number(z)  # too few digits for USA
phonenumbers.is_valid_number(z)
z = phonenumbers.parse("+12001230101", None)
print(z)
phonenumbers.is_possible_number(z)
phonenumbers.is_valid_number(z)  # NPA 200 not used

```

--------------------------------

### phonenumbers Python Library > Example Usage

Source: https://pypi.org/project/phonenumbers/9.0.9

The phonenumbers library deals with PhoneNumber objects, which can be created using the `parse` function. This function requires a phone number string and optionally a default region (country code). If the number is in E.164 format, the region is not needed as it's globally unique. The parsed PhoneNumber object may need further validation to check if it's a possible or valid number.

--------------------------------

### Parse Phone Numbers

Source: https://pypi.org/project/phonenumbers

Parse phone numbers from strings, specifying the default country if the number is not in E.164 format. Handles international and national formats.

```python
import phonenumbers
x = phonenumbers.parse("+442083661177", None)
print(x)
type(x)
y = phonenumbers.parse("020 8366 1177", "GB")
print(y)
x == y
z = phonenumbers.parse("00 1 650 253 2222", "GB")  # as dialled from GB, not a GB number
print(z)

```
