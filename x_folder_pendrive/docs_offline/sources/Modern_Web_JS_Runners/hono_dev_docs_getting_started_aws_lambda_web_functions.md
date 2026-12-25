# Reference: hono_dev_docs_getting_started_aws_lambda_web_functions
> Source: https://hono.dev/docs/getting-started/aws-lambda-web-functions | Category: Modern_Web_JS_Runners

AWS Lambda Web Functions - Hono

Skip to content

# AWS Lambda Web Functions ​

AWS Lambda Web Functions are a form of AWS Lambda that runs a standard HTTP server instead of an event handler. Your app listens on a port, and Lambda sends HTTPS requests to it.

Because a Web Function runs a normal Node.js HTTP server, you use Hono with the Node.js Adapter. You don't need `@hono/aws-lambda` or another event-to-HTTP adapter.

TIP

AWS has renamed the original Lambda functions to "Event Functions". If you want to use those, follow the AWS Lambda Event Functions guide instead.

## Hello World ​

Your server must listen on the host and port in the `AWS_LAMBDA_HTTP_ENDPOINT` environment variable. Its value has the format `host:port`.

ts

```
import { serve } from '@hono/node-server'
import { Hono } from 'hono'

const app = new Hono()

app.get('/', (c) => c.text('Hello Hono!'))

const [hostname, port] = (
  process.env.AWS_LAMBDA_HTTP_ENDPOINT || 'localhost:3000'
).split(':')

serve({ fetch: app.fetch, hostname, port: Number(port) })
```

## Streaming ​

Web Functions support streaming responses, so you can use the Streaming Helper as you do on Node.js. A request stays open until your app ends the response or the client disconnects, up to the timeout limit.

## Learn more ​

- Create a Web Function
- Web Function samples, including a Hono sample
