# Reference: hono_dev_docs_getting_started_webassembly_wasi
> Source: https://hono.dev/docs/getting-started/webassembly-wasi | Category: Modern_Web_JS_Runners

WebAssembly (w/ WASI) - Hono

Skip to content

# WebAssembly (w/ WASI) ​

WebAssembly is a secure, sandboxed, portable runtime that runs inside and outside web browsers.

In practice:
- Languages (like JavaScript) compile to WebAssembly (`.wasm` files)
- WebAssembly runtimes (like `wasmtime` or `jco`) enable running WebAssembly binaries

While core WebAssembly has no access to things like the local filesystem or sockets, the WebAssembly System Interface steps in to enable defining a platform under WebAssembly workloads.

This means that with WASI, WebAssembly can operate on files, sockets, and much more.

INFO

Want to peek at the WASI interface yourself? Check out `wasi:http`

Support for WebAssembly w/ WASI in JS is powered by StarlingMonkey, and thanks to the focus on Web standards in both StarlingMonkey and Hono, Hono works *out of the box with WASI-enabled WebAssembly ecosystems.

## 1. Setup ​

The WebAssembly JS ecosystem provides tooling to make it easy to get started building WASI-enabled WebAssembly components:
- StarlingMonkey is a fork of SpiderMonkey that compiles to WebAssembly and enables components
- `componentize-js` turns JavaScript ES modules into WebAssembly components
- `jco` is a multi-tool that builds components, generates types, and runs components in environments like Node.js or the browser

INFO

WebAssembly has an open ecosystem and is open source, with core projects stewarded primarily by the Bytecode Alliance and its members.

New features, issues, pull requests and other types of contributions are always welcome.

While a starter for Hono on WebAssembly is not yet available, you can start a WebAssembly Hono project just like any other:

npmyarnpnpmbun

sh

```
mkdir my-app
cd my-app
npm init
npm i hono
npm i -D @bytecodealliance/jco @bytecodealliance/componentize-js @bytecodealliance/jco-std
npm i -D rolldown
```

sh

```
mkdir my-app
cd my-app
npm init
yarn add hono
yarn add -D @bytecodealliance/jco @bytecodealliance/componentize-js @bytecodealliance/jco-std
yarn add -D rolldown
```

sh

```
mkdir my-app
cd my-app
pnpm init --init-type module
pnpm add hono
pnpm add -D @bytecodealliance/jco @bytecodealliance/componentize-js @bytecodealliance/jco-std
pnpm add -D rolldown
```

sh

```
mkdir my-app
cd my-app
npm init
bun add hono
bun add -D @bytecodealliance/jco @bytecodealliance/componentize-js @bytecodealliance/jco-std
```

INFO

To ensure your project uses ES modules, ensure `type` is set to `"module"` in `package.json`

After entering the `my-app` folder, install dependencies, and initialize TypeScript:

npmyarnpnpmbun

sh

```
npm i
npx tsc --init
```

sh

```
yarn
yarn tsc --init
```

sh

```
pnpm i
pnpm exec tsc --init
```

sh

```
bun i
```

Once you have a basic TypeScript configuration file (`tsconfig.json`), please ensure it has the following configuration:
- `compilerOptions.module` set to `"nodenext"`

Since `componentize-js` (and `jco` which re-uses it) supports only single JS files, bundling is necessary, so `rolldown` can be used to create a single file bundle.

A Rolldown configuration (`rolldown.config.mjs`) like the following can be used:

js

```
import { defineConfig } from 'rolldown'

export default defineConfig({
  input: 'src/component.ts',
  external: /wasi:.*/,
  output: {
    file: 'dist/component.js',
    format: 'esm',
  },
})
```

INFO

Feel free to use any other bundlers that you're more comfortable with (`rolldown`, `esbuild`, `rollup`, etc)

## 2. Set up WIT interface & dependencies ​

WebAssembly Interface Types (WIT) is an Interface Definition Language ("IDL") that governs what functionality a WebAssembly component uses ("imports"), and what it provides ("exports").

Amongst the standardized WIT interfaces, `wasi:http` is for dealing with HTTP requests (whether it's receiving them or sending them out), and since we intend to make a web server, our component must declare the use of `wasi:http/incoming-handler` in its WIT world:

First, let's set up the component's WIT world in a file called `wit/component.wit`:

txt

```
package example:hono;

world component {
    export wasi:http/incoming-handler@0.2.6;
}
```

Put simply, the WIT file above means that our component "provides" the functionality of "receiving"/"handling incoming" HTTP requests.

The `wasi:http/incoming-handler` interface relies on upstream standardized WIT interfaces (specifications on how requests are structured, etc).

To pull those third party (Bytecode Alliance maintained) WIT interfaces, one tool we can use is `wkg`:

sh

```
wkg wit fetch
```

Once `wkg` has finished running, you should find your `wit` folder populated with a new `deps` folder alongside `component.wit`:

```
wit
├── component.wit
└── deps
    ├── wasi-cli-0.2.6
    │   └── package.wit
    ├── wasi-clocks-0.2.6
    │   └── package.wit
    ├── wasi-http-0.2.6
    │   └── package.wit
    ├── wasi-io-0.2.6
    │   └── package.wit
    └── wasi-random-0.2.6
        └── package.wit
```

## 3. Hello Wasm ​

To build an HTTP server in WebAssembly, we can make use of the [`jco-std`][jco-std] project, which contains helpers that make the experience very similar to the standard Hono experience.

Let's fulfill our `component` world with a basic Hono application as a WebAssembly component in a file called `src/component.ts`:

ts

```
import { Hono } from 'hono'
import { fire } from '@bytecodealliance/jco-std/wasi/0.2.6/http/adapters/hono/server'

const app = new Hono()

app.get('/hello', (c) => {
  return c.json({ message: 'Hello from WebAssembly!' })
})

fire(app)

// Although we've called `fire()` with wasi HTTP configured for use above,
// we still need to actually export the `wasi:http/incoming-handler` interface object,
// as jco and componentize-js will be looking for the ES module export that matches the WASI interface.
export { incomingHandler } from '@bytecodealliance/jco-std/wasi/0.2.6/http/adapters/hono/server'
```

## 4. Build ​

Since we're using Rolldown (and it's configured to handle TypeScript compilation), we can use it to build and bundle:

npmyarnpnpmbun

sh

```
npx rolldown -c
```

sh

```
yarn rolldown -c
```

sh

```
pnpm exec rolldown -c
```

sh

```
bun build --target=bun --outfile=dist/component.js ./src/component.ts
```

INFO

The bundling step is necessary because WebAssembly JS ecosystem tooling only currently supports a single JS file, and we'd like to include Hono along with related libraries.

For components with simpler requirements, bundlers are not necessary.

To build your WebAssembly component, use `jco` (and indirectly `componentize-js`):

npmyarnpnpmbun

sh

```
npx jco componentize -w wit -o dist/component.wasm dist/component.js
```

sh

```
yarn jco componentize -w wit -o dist/component.wasm dist/component.js
```

sh

```
pnpm exec jco componentize -w wit -o dist/component.wasm dist/component.js
```

sh

```
bun run jco componentize -w wit -o dist/component.wasm dist/component.js
```

## 5. Run ​

To run your Hono WebAssembly HTTP server, you can use any WASI-enabled WebAssembly runtime:
- `wasmtime`
- `jco` (runs in Node.js)

In this guide, we'll use `jco serve` since it's already installed.

WARNING

`jco serve` is meant for development, and is not recommended for production use.

npmyarnpnpmbun

sh

```
npx jco serve dist/component.wasm
```

sh

```
yarn jco serve dist/component.wasm
```

sh

```
pnpm exec jco serve dist/component.wasm
```

sh

```
bun run jco serve dist/component.wasm
```

You should see output like the following:

```
$ npx jco serve dist/component.wasm
Server listening @ localhost:8000...
```

Sending a request to `localhost:8000/hello` will produce the JSON output you've specified in your Hono application.

You should see output like the following:

json

```
{ "message": "Hello from WebAssembly!" }
```

INFO

`jco serve` works by converting the WebAssembly component into a basic WebAssembly coremodule, so that it can be run in runtimes like Node.js and the browser.

This process is normally run via `jco transpile`, and is the way we can use JS engines like Node.js and the browser (which may use V8 or other JavaScript engines) as WebAssembly Component runtimes.

How `jco transpile` is outside the scope of this guide, you can read more about it in the Jco book

## More information ​

To learn more about WASI, WebAssembly components and more, see the following resources:
- BytecodeAlliance Component Model book
- `jco` codebase
- `jco` example components (in particular the Hono example)
- Jco book
- `componentize-js` codebase
- StarlingMonkey codebase

To reach out to the WebAssembly community with questions, comments, contributions or to file issues:
- Bytecode Alliance Zulip (consider posting in the #jco channel)
- Jco repository
- componentize-js repository
