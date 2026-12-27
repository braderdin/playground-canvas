# gradio — blocks interface event handlers file upload

- Category: Cloud_HF_Spaces_Gradio
- Library ID: /gradio-app/gradio
- Source: Context7 MCP

### Use gradio-pdf component in Blocks API

Source: https://github.com/gradio-app/gradio/blob/main/guides/08_custom-components/07_pdf-component-example.md

Install the component with pip and use it like the built-in gr.File() component, but it only accepts and displays PDF files. The demo creates a Blocks app with a PDF upload, a textbox, and an upload event that passes the file to the textbox.

```python
import gradio as gr
from gradio_pdf import PDF

with gr.Blocks() as demo:
    pdf = PDF(label="Upload a PDF", interactive=True)
    name = gr.Textbox()
    pdf.upload(lambda f: f, pdf, name)

demo.launch()
```

--------------------------------

### UploadButton > Event Listeners > .upload()

Source: https://github.com/gradio-app/gradio/blob/main/js/_website/src/lib/templates/gradio/03_components/uploadbutton.svx

### Event Listeners
#### `.upload()`
This listener is triggered when the user uploads a file to this UploadButton.

--------------------------------

### UploadButton > Behavior

Source: https://github.com/gradio-app/gradio/blob/main/js/_website/src/lib/templates/gradio/03_components/uploadbutton.svx

### Behavior
Since the UploadButton cannot be used with the .click() event, it must be used with the .upload() event, which takes in the file contents. The following section covers the preprocessing and postprocessing steps for the `.upload()` event.

--------------------------------

### Triggering Events and Custom Input Components

Source: https://github.com/gradio-app/gradio/blob/main/guides/03_building-with-blocks/06_custom-HTML-components.md

The `js_on_load` scope also includes an `upload` async function that lets you upload a JavaScript `File` object directly to the Gradio server. It returns a dictionary with `path` (the server-side file path) and `url` (the public URL to access the file).

--------------------------------

### Upload a file using upload() in js_on_load

Source: https://github.com/gradio-app/gradio/blob/main/guides/03_building-with-blocks/06_custom-HTML-components.md

The js_on_load scope includes an async upload function that uploads a JavaScript File object to the Gradio server. Returns an object with path (server-side path) and url (public URL). Use in event handlers for custom file-upload widgets.

```js
const { path, url } = await upload(file);
```
