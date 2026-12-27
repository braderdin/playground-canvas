# pypdf — pdfwriter add page encrypt decrypt rotate watermark

- Category: Documents_PDF_Office_Pandoc
- Library ID: /py-pdf/pypdf
- Source: Context7 MCP

### encrypt(user_password, owner_password=None, use_128bit=True, permissions_flag=..., *, algorithm=None)

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

Encrypts the PDF file with the PDF Standard encryption handler. Allows setting user and owner passwords, encryption strength, permissions, and algorithm.

```APIDOC
## encrypt(user_password: str, owner_password: str | None = None, use_128bit: bool = True, permissions_flag: UserAccessPermissions = <UserAccessPermissions.PRINT|MODIFY|EXTRACT|ADD_OR_MODIFY|R7|R8|FILL_FORM_FIELDS|EXTRACT_TEXT_AND_GRAPHICS|ASSEMBLE_DOC|PRINT_TO_REPRESENTATION|R13|R14|R15|R16|R17|R18|R19|R20|R21|R22|R23|R24|R25|R26|R27|R28|R29|R30|R31|R32: 4294967292>, *, algorithm: str | None = None) -> None

### Description
Encrypt this PDF file with the PDF Standard encryption handler.

### Parameters
- **user_password** (str) - Required - The password which allows for opening and reading the PDF file with the restrictions provided.
- **owner_password** (str | None) - Optional - The password which allows for opening the PDF files without any restrictions. By default, the owner password is the same as the user password.
- **use_128bit** (bool) - Optional - flag as to whether to use 128bit encryption. When false, 40bit encryption will be used. By default, this flag is on.
- **permissions_flag** (UserAccessPermissions) - Optional - permissions as described in Table 3.20 of the PDF 1.7 specification. A bit value of 1 means the permission is granted. Hence an integer value of -1 will set all flags. Bit position 3 is for printing, 4 is for modifying content, 5 and 6 control annotations, 9 for form fields, 10 for extraction of text and graphics.
- **algorithm** (str | None) - Optional - encrypt algorithm. Values may be one of "RC4-40", "RC4-128", "AES-128", "AES-256-R5", "AES-256". If it is valid, use_128bit will be ignored.

### Returns
None
```

--------------------------------

### PdfReader.decrypt

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfReader.rst

When using an encrypted / secured PDF file with the PDF Standard encryption handler, this function will allow the file to be decrypted. It checks the given password against the document's user password and owner password, and then stores the resulting decryption key if either password is correct. It does not matter which password was matched. Both passwords provide the correct decryption key that will allow the document to be used with this library.

```APIDOC
## PdfReader.decrypt

### Description
When using an encrypted / secured PDF file with the PDF Standard encryption handler, this function will allow the file to be decrypted. It checks the given password against the document's user password and owner password, and then stores the resulting decryption key if either password is correct. It does not matter which password was matched. Both passwords provide the correct decryption key that will allow the document to be used with this library.

### Method
decrypt(password: str | bytes)

### Parameters
- **password** (str | bytes) - Required - The password to match.

### Response
- **PasswordType** - An indicator if the document was decrypted and whether it was the owner password or the user password.
```

--------------------------------

### add_page

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

Adds a page to the PDF file. The page is typically acquired from a PdfReader instance.

```APIDOC
## add_page

### Description
Adds a page to the PDF file. The page is typically acquired from a PdfReader instance.

### Method
add_page(page: PageObject, excluded_keys: Iterable[str] = ()) -> PageObject

### Parameters
- **page** (PageObject) - Required - The page to add to the document.
- **excluded_keys** (Iterable[str]) - Optional - Keys to exclude when adding the page.

### Returns
The added PageObject.
```

--------------------------------

### encrypt

Source: https://github.com/py-pdf/pypdf/blob/main/docs/modules/PdfWriter.rst

#### encrypt(user_password: str, owner_password: str | None = None, use_128bit: bool = True, permissions_flag: [UserAccessPermissions](constants.md#pypdf.constants.UserAccessPermissions) = <UserAccessPermissions.PRINT|MODIFY|EXTRACT|ADD_OR_MODIFY|R7|R8|FILL_FORM_FIELDS|EXTRACT_TEXT_AND_GRAPHICS|ASSEMBLE_DOC|PRINT_TO_REPRESENTATION|R13|R14|R15|R16|R17|R18|R19|R20|R21|R22|R23|R24|R25|R26|R27|R28|R29|R30|R31|R32: 4294967292>, \*, algorithm: str | None = None) → None

Encrypt this PDF file with the PDF Standard encryption handler.

* **Parameters:**
  * **user_password** – The password which allows for opening
    and reading the PDF file with the restrictions provided.
  * **owner_password** – The password which allows for
    opening the PDF files without any restrictions. By default,
    the owner password is the same as the user password.
  * **use_128bit** – flag as to whether to use 128bit
    encryption. When false, 40bit encryption will be used.
    By default, this flag is on.
  * **permissions_flag** – permissions as described in
    Table 3.20 of the PDF 1.7 specification. A bit value of 1 means
    the permission is granted.
    Hence an integer value of -1 will set all flags.
    Bit position 3 is for printing, 4 is for modifying content,
    5 and 6 control annotations, 9 for form fields,
    10 for extraction of text and graphics.
  * **algorithm** – encrypt algorithm. Values may be one of “RC4-40”, “RC4-128”,
    “AES-128”, “AES-256-R5”, “AES-256”. If it is valid,
    use_128bit will be ignored.

--------------------------------

### Adding a Stamp or Watermark to a PDF > Stamp (Overlay) / Watermark (Underlay)

Source: https://github.com/py-pdf/pypdf/blob/main/docs/user/add-watermark.md

The process of stamping and watermarking is the same, you just need to set `over` parameter to `True` for stamping and `False` for watermarking.

You can use [`merge_page()`](../modules/PageObject.md#pypdf._page.PageObject.merge_page) if you don’t need to transform the stamp:

Otherwise use [`merge_transformed_page()`](../modules/PageObject.md#pypdf._page.PageObject.merge_transformed_page) with [`Transformation`](../modules/Transformation.md#pypdf.Transformation) if you need to translate, rotate, scale, etc. the stamp before merging it to the content page.

If you are experiencing wrongly rotated watermarks/stamps, try to use
[`transfer_rotation_to_content()`](../modules/PageObject.md#pypdf._page.PageObject.transfer_rotation_to_content) on the corresponding pages beforehand
to fix the page boxes.
