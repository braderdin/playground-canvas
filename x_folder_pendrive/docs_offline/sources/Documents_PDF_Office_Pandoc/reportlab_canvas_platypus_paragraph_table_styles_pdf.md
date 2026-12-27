# reportlab — canvas platypus paragraph table styles pdf

- Category: Documents_PDF_Office_Pandoc
- Library ID: /websites/reportlab
- Source: Context7 MCP

### class ParagraphStyle(PropertySet)

Source: https://docs.reportlab.com/reportlab/userguide/ch6_paragraphs/

Container class for paragraph formatting attributes. Provides defaults for font, spacing, alignment, borders, and more.

```APIDOC
## class ParagraphStyle(PropertySet)

### Description
Defines the style attributes for a Paragraph. Instances are typically created via a stylesheet, e.g., `stylesheet['BodyText']`.

### Defaults
- **fontName** (str) - Base font name.
- **fontSize** (int) - Font size in points (default 10).
- **leading** (int) - Line leading (default 12).
- **leftIndent** (int) - Left indent (default 0).
- **rightIndent** (int) - Right indent (default 0).
- **firstLineIndent** (int) - First line indent (default 0).
- **alignment** (int) - Text alignment (default TA_LEFT).
- **spaceBefore** (int) - Space before paragraph (default 0).
- **spaceAfter** (int) - Space after paragraph (default 0).
- **bulletFontName** (str) - Font for bullet text.
- **bulletFontSize** (int) - Bullet font size (default 10).
- **bulletIndent** (int) - Bullet indent (default 0).
- **textColor** (Color) - Text color (default black).
- **backColor** (Color) - Background color (default None).
- **wordWrap** (str) - Word wrap mode (default None).
- **borderWidth** (int) - Border width (default 0).
- **borderPadding** (int) - Border padding (default 0).
- **borderColor** (Color) - Border color (default None).
- **borderRadius** (int) - Border radius (default None).
- **allowWidows** (int) - Allow widows (default 1).
- **allowOrphans** (int) - Allow orphans (default 0).
- **textTransform** (str) - Text transform (default None).
- **endDots** (str) - End dots (default None).
- **splitLongWords** (int) - Split long words (default 1).
- **underlineWidth** (int) - Underline width.
- **bulletAnchor** (str) - Bullet anchor (default 'start').
- **justifyLastLine** (int) - Justify last line (default 0).
- **justifyBreaks** (int) - Justify breaks (default 0).
- **spaceShrinkage** (float) - Space shrinkage.
- **strikeWidth** (int) - Strike width.
- **underlineOffset** (float) - Underline offset fraction.
- **underlineGap** (int) - Gap for double/triple underline.
- **strikeOffset** (float) - Strike offset fraction.
- **strikeGap** (int) - Gap for double/triple strike.
- **linkUnderline** (bool) - Underline links.
- **hyphenationLang** (str) - Hyphenation language.
- **uriWasteReduce** (float) - URI waste reduce.
- **embeddedHyphenation** (bool) - Embedded hyphenation.

### Example
```python
from reportlab.lib.styles import ParagraphStyle
style = ParagraphStyle(
    'Custom',
    fontName='Helvetica',
    fontSize=12,
    leading=14,
    alignment=1
)
```
```

--------------------------------

### Using a Frame directly with a Canvas to create a PDF

Source: https://docs.reportlab.com/reportlab/userguide/ch5_platypus/

This example shows how to use Frame.addFromList to handle wrap and drawOn calls, creating a PDF without the full Platypus machinery. It creates a Canvas, a Frame with showBoundary=1, and adds a heading and a paragraph to the frame.

```python
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Frame
styles = getSampleStyleSheet()
styleN = styles['Normal']
styleH = styles['Heading1']
story = []

#add some flowables
story.append(Paragraph("This is a Heading",styleH))
story.append(Paragraph("This is a paragraph in <i>Normal</i> style.",
    styleN))
c  = Canvas('mydoc.pdf')
f = Frame(inch, inch, 6*inch, 9*inch, showBoundary=1)
f.addFromList(story,c)
c.save()
```

--------------------------------

### Paragraphs

Source: https://docs.reportlab.com/reportlab/userguide/ch6_paragraphs/

The `reportlab.platypus.Paragraph` class is one of the most useful of the Platypus `Flowables`; it can format fairly arbitrary text and provides for inline font style and colour changes using an XML style markup. The overall shape of the formatted text can be justified, right or left ragged or centered. The XML markup can even be used to insert greek characters or to do subscripts.

The following text creates an instance of the `Paragraph` class: `Paragraph(text, style, bulletText=None)` The `text` argument contains the text of the paragraph; excess white space is removed from the text at the ends and internally after linefeeds.

This allows easy use of indented triple quoted text in **`Python`** scripts. The `bulletText` argument provides the text of a default bullet for the paragraph. The font and other properties for the paragraph text and bullet are set using the style argument.

The `style` argument should be an instance of class `ParagraphStyle` obtained typically using

```
from reportlab.lib.styles import ParagraphStyle
```

This container class provides for the setting of multiple default paragraph attributes in a structured way. The styles are arranged in a dictionary style object called a `stylesheet` which allows for the styles to be accessed as `stylesheet['BodyText']`. A sample style sheet is provided.

```
from reportlab.lib.styles import getSampleStyleSheet
stylesheet=getSampleStyleSheet()
normalStyle = stylesheet['Normal']
```

The options which can be set for a `Paragraph` can be seen from the `ParagraphStyle` defaults. The values with leading underscore ('\_') are derived from the defaults in module `reportlab.rl_config` which are derived from module `reportlab.rl_settings`.

--------------------------------

### Using a Paragraph flowable on a canvas

Source: https://docs.reportlab.com/reportlab/userguide/ch5_platypus/

Shows how to create a Paragraph flowable, wrap it to available space, and draw it on a canvas. The example checks that the wrapped size fits before drawing and saving the PDF.

```python
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
from reportlab.pdfgen.canvas import Canvas
styleSheet = getSampleStyleSheet()
style = styleSheet['BodyText']
P=Paragraph('This is a very silly example',style)
canv = Canvas('doc.pdf')
aW = 460    # available width and height
aH = 800
w,h = P.wrap(aW, aH)    # find required space
if w<=aW and h<=aH:
    P.drawOn(canv,0,aH)
    aH = aH - h         # reduce the available height
    canv.save()
else:
    raise ValueError("Not enough room")
```

--------------------------------

### Paragraph(text, style, bulletText=None)

Source: https://docs.reportlab.com/reportlab/userguide/ch6_paragraphs/

Creates a Paragraph flowable instance with the given text, style, and optional bullet text. The text can include XML-style markup for inline formatting.

```APIDOC
## Paragraph(text, style, bulletText=None)

### Description
Creates a Paragraph flowable instance. The text argument contains the paragraph text; excess whitespace is removed. The style argument must be a ParagraphStyle instance. The bulletText argument provides the text of a default bullet.

### Parameters
- **text** (str) - Required - The text of the paragraph, may include XML markup.
- **style** (ParagraphStyle) - Required - An instance of ParagraphStyle defining formatting.
- **bulletText** (str) - Optional - Text for a default bullet.

### Example
```python
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet

stylesheet = getSampleStyleSheet()
normalStyle = stylesheet['Normal']
para = Paragraph('Hello <b>World</b>', normalStyle)
```
```
