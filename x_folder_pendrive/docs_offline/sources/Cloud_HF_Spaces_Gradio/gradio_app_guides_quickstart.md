# Reference: gradio_app_guides_quickstart
> Source: https://gradio.app/guides/quickstart | Category: Cloud_HF_Spaces_Gradio

Quickstart

## Getting Started

- Quickstart

## Building Interfaces

- The Interface Class
- More On Examples
- Flagging
- Interface State
- Reactive Interfaces
- Four Kinds Of Interfaces

## Building With Blocks

- Blocks And Event Listeners
- Controlling Layout
- State In Blocks
- Dynamic Apps With Render Decorator
- More Blocks Features
- Custom HTML Components
- Custom CSS And JS

## Additional Features

- Queuing
- Streaming Outputs
- Streaming Inputs
- Alerts
- Progress Bars
- Batch Functions
- Sharing Your App
- File Access
- Multipage Apps
- Environment Variables
- Resource Cleanup
- Themes
- Client Side Functions
- View Api Page
- Internationalization
- Custom Buttons
- Caching
- Workflows

## Chatbots

- Creating A Chatbot Fast
- Chatinterface Examples
- Agents And Tool Usage
- Creating A Custom Chatbot With Blocks
- Chatbot Specific Events
- Creating A Discord Bot From A Gradio App
- Creating A Slack Bot From A Gradio App
- Creating A Website Widget From A Gradio Chatbot

## Data Science And Plots

- Creating Plots
- Time Plots
- Filters Tables And Stats
- Connecting To A Database

## Streaming

- Streaming Ai Generated Audio
- Object Detection From Webcam With Webrtc
- Object Detection From Video
- Conversational Chatbot
- Real Time Speech Recognition
- Automatic Voice Detection

## Custom Components

- Custom Components In Five Minutes
- Key Component Concepts
- Configuration
- Backend
- Frontend
- Frequently Asked Questions
- Pdf Component Example
- Multimodal Chatbot Part1
- Documenting Custom Components

## Gradio Clients And Lite

- Getting Started With The Python Client
- Getting Started With The Js Client
- Querying Gradio Apps With Curl
- Gradio And Llm Agents
- Fastapi App With The Gradio Client
- Server Mode

## Mcp

- Building Mcp Server With Gradio
- File Upload Mcp
- Building An Mcp Client With Gradio
- Using Docs Mcp
- Building Chatgpt Apps With Gradio

## Other Tutorials

- Using Hugging Face Integrations
- Gradio And Comet
- Gradio And ONNX On Hugging Face
- Gradio And Wandb Integration
- Gradio Skills For Ai Coding Assistants
- Create Immersive Demo
- Create Your Own Friends With A Gan
- Creating A Dashboard From Bigquery Data
- Creating A Dashboard From Supabase Data
- Creating A Realtime Dashboard From Google Sheets
- Css Variables Reference
- Deploying Gradio With Disco
- Deploying Gradio With Docker
- Deploying Gradio With Modal
- Developing Faster With Reload Mode
- From Openapi Spec
- Gradio 6 Migration Guide
- Gradio Workflows Vs N8n Vs Comfyui
- How To Use 3D Model Component
- Image Classification In Pytorch
- Image Classification With Vision Transformers
- Installing Gradio In A Virtual Environment
- Named Entity Recognition
- Plot Component For Maps
- Running Background Tasks
- Running Gradio On Your Web Server With Nginx
- Setting Up A Demo For Maximum Performance
- Styling The Gradio Dataframe
- Theming Guide
- Understanding Gradio Share Links
- Using Flagging
- Using Gradio For Tabular Workflows
- Using Gradio In Other Programming Languages
- Wrapping Layouts

- Getting Started
- Quickstart

# Quickstart

Gradio is an open-source Python package that allows you to quickly build a demo or web application for your machine learning model, API, or any arbitrary Python function. You can then share a link to your demo or web application in just a few seconds using Gradio's built-in sharing features. No JavaScript, CSS, or web hosting experience needed!

It just takes a few lines of Python to create your own demo, so let's get started 💫

## Installation

Prerequisite: Gradio requires Python 3.10 or higher.

We recommend installing Gradio using `pip`, which is included by default in Python. Run this in your terminal or command prompt:

```
pip install --upgrade gradio
```

It is best to install Gradio in a virtual environment. Detailed installation instructions for all common operating systems are provided here.

## Building Your First Demo

You can run Gradio in your favorite code editor, Jupyter notebook, Google Colab, or anywhere else you write Python. Let's write your first Gradio app:

```
import gradio as gr

def greet(name, intensity):
    return "Hello, " + name + "!" * int(intensity)

demo = gr.Interface(
    fn=greet,
    inputs=["text", "slider"],
    outputs=["text"],
    api_name="predict"
)

demo.launch()

```

We shorten the imported name from `gradio` to `gr`. This is a widely adopted convention for better readability of code.

Now, run your code. If you've written the Python code in a file named `app.py`, then you would run `python app.py` from the terminal.

The demo below will open in a browser on http://localhost:7860 if running from a file. If you are running within a notebook, the demo will appear embedded within the notebook.

Type your name in the textbox on the left, drag the slider, and then press the Submit button. You should see a friendly greeting on the right.

When developing locally, you can run your Gradio app in hot reload mode, which automatically reloads the Gradio app whenever you make changes to the file. To do this, simply type in `gradio` before the name of the file instead of `python`. In the example above, you would type: `gradio app.py` in your terminal. You can also enable vibe mode by using the `--vibe` flag, e.g. `gradio --vibe app.py`, which provides an in-browser chat that can be used to write or edit your Gradio app using natural language. Learn more in the Hot Reloading Guide.

Understanding the `Interface` Class

You'll notice that in order to make your first demo, you created an instance of the `gr.Interface` class. The `Interface` class is designed to create demos for machine learning models which accept one or more inputs, and return one or more outputs.

The `Interface` class has three core arguments:
- `fn`: the function to wrap a user interface (UI) around
- `inputs`: the Gradio component(s) to use for the input. The number of components should match the number of arguments in your function.
- `outputs`: the Gradio component(s) to use for the output. The number of components should match the number of return values from your function.

The `fn` argument is very flexible -- you can pass any Python function that you want to wrap with a UI. In the example above, we saw a relatively simple function, but the function could be anything from a music generator to a tax calculator to the prediction function of a pretrained machine learning model.

The `inputs` and `outputs` arguments take one or more Gradio components. As we'll see, Gradio includes more than 30 built-in components (such as the `gr.Textbox()`, `gr.Image()`, and `gr.HTML()` components) that are designed for machine learning applications.

For the `inputs` and `outputs` arguments, you can pass in the name of these components as a string (`"textbox"`) or an instance of the class (`gr.Textbox()`).

If your function accepts more than one argument, as is the case above, pass a list of input components to `inputs`, with each input component corresponding to one of the arguments of the function, in order. The same holds true if your function returns more than one value: simply pass in a list of components to `outputs`. This flexibility makes the `Interface` class a very powerful way to create demos.

We'll dive deeper into the `gr.Interface` on our series on building Interfaces.

## Sharing Your Demo

What good is a beautiful demo if you can't share it? Gradio lets you easily share a machine learning demo without having to worry about the hassle of hosting on a web server. Simply set `share=True` in `launch()`, and a publicly accessible URL will be created for your demo. Let's revisit our example demo, but change the last line as follows:

```
import gradio as gr

def greet(name):
    return "Hello " + name + "!"

demo = gr.Interface(fn=greet, inputs="textbox", outputs="textbox")

demo.launch(share=True)  # Share your demo with just 1 extra parameter 🚀
```

When you run this code, a public URL will be generated for your demo in a matter of seconds, something like:

👉 `https://a23dsf231adb.gradio.live`

Now, anyone around the world can try your Gradio demo from their browser, while the machine learning model and all computation continues to run locally on your computer.

To learn more about sharing your demo, read our dedicated guide on sharing your Gradio application.

## An Overview of Gradio

So far, we've been discussing the `Interface` class, which is a high-level class that lets you build demos quickly with Gradio. But what else does Gradio include?

### Custom Demos with `gr.Blocks`

Gradio offers a low-level approach for designing web apps with more customizable layouts and data flows with the `gr.Blocks` class. Blocks supports things like controlling where components appear on the page, handling multiple data flows and more complex interactions (e.g. outputs can serve as inputs to other functions), and updating properties/visibility of components based on user interaction — still all in Python.

You can build very custom and complex applications using `gr.Blocks()`. For example, the popular image generation Automatic1111 Web UI is built using Gradio Blocks. We dive deeper into the `gr.Blocks` on our series on building with Blocks.

### Chatbots with `gr.ChatInterface`

Gradio includes another high-level class, `gr.ChatInterface`, which is specifically designed to create Chatbot UIs. Similar to `Interface`, you supply a function and Gradio creates a fully working Chatbot UI. If you're interested in creating a chatbot, you can jump straight to our dedicated guide on `gr.ChatInterface`.

### The Gradio Python & JavaScript Ecosystem

That's the gist of the core `gradio` Python library, but Gradio is actually so much more! It's an entire ecosystem of Python and JavaScript libraries that let you build machine learning applications, or query them programmatically, in Python or JavaScript. Here are other related parts of the Gradio ecosystem:
- Gradio Python Client (`gradio_client`): query any Gradio app programmatically in Python.
- Gradio JavaScript Client (`@gradio/client`): query any Gradio app programmatically in JavaScript.
- Hugging Face Spaces: the most popular place to host Gradio applications — for free!
- Server mode (`gradio.Server`): build a completely custom frontend using only Gradio's backend (queue, streaming, MCP, ZeroGPU, and Spaces hosting included).

## What's Next?

Keep learning about Gradio sequentially using the Gradio Guides, which include explanations as well as example code and embedded interactive demos. Next up: let's dive deeper into the Interface class.

Or, if you already know the basics and are looking for something specific, you can search the more technical API documentation.

The Interface Class →

Quickstart
- Installation
- Building Your First Demo
- Sharing Your Demo
- An Overview of Gradio
- Custom Demos with gr.Blocks
- Chatbots with gr.ChatInterface
- The Gradio Python & JavaScript Ecosystem
- What's Next?
