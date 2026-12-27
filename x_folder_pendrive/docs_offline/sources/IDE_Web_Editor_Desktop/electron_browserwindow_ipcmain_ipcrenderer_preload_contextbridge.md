# electron — BrowserWindow ipcMain ipcRenderer preload contextBridge

- Category: IDE_Web_Editor_Desktop
- Library ID: /electron/electron
- Source: Context7 MCP

### Expose ipcRenderer.on via contextBridge in preload script

Source: https://github.com/electron/electron/blob/main/docs/tutorial/ipc.md

Use this in the preload script to expose a safe listener function to the renderer. The exposed onUpdateCounter method wraps ipcRenderer.on and invokes the callback with only the value argument, avoiding leaking ipcRenderer.

```javascript
const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electronAPI', {
  onUpdateCounter: (callback) => ipcRenderer.on('update-counter', (_event, value) => callback(value))
})
```

--------------------------------

### Expose ipcRenderer.send via contextBridge in preload script

Source: https://github.com/electron/electron/blob/main/docs/tutorial/ipc.md

In the preload script, use contextBridge.exposeInMainWorld to expose a global window.electronAPI with a setTitle method that sends an IPC message on the 'set-title' channel. This limits the renderer's access to Electron APIs for security.

```javascript
const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electronAPI', {
  setTitle: (title) => ipcRenderer.send('set-title', title)
})
```

--------------------------------

### Expose API from preload to renderer using contextBridge

Source: https://github.com/electron/electron/blob/main/docs/api/context-bridge.md

Use in an isolated preload script to expose an API to the renderer's main world. The renderer can then call the exposed method, which sends an IPC message to the main process.

```javascript
// Preload (Isolated World)
const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electron', {
  doThing: () => ipcRenderer.send('do-a-thing')
})
```

```javascript
// Renderer (Main World)

window.electron.doThing()
```

--------------------------------

### Expose a safe ipcRenderer wrapper with contextBridge.exposeInMainWorld

Source: https://github.com/electron/electron/blob/main/docs/api/context-bridge.md

Use this to provide a safe wrapper around ipcRenderer instead of exposing the entire module, which would be a security footgun. The wrapper allows the renderer to listen for specific IPC events.

```javascript
// Preload (Isolated World)
contextBridge.exposeInMainWorld('electron', {
  onMyEventName: (callback) => ipcRenderer.on('MyEventName', (e, ...args) => callback(args))
})
```

--------------------------------

### contextBridge.exposeInMainWorld(apiKey, api)

Source: https://github.com/electron/electron/blob/main/docs/api/context-bridge.md

Exposes an API to the main world by injecting it onto the `window` object under the specified `apiKey`. The API can be any object, and its properties will be accessible in the main world. This method is used in preload scripts to safely expose functionality to the renderer.

```APIDOC
## contextBridge.exposeInMainWorld(apiKey, api)

### Description
Exposes an API to the main world by injecting it onto the `window` object under the specified `apiKey`. The API can be any object, and its properties will be accessible in the main world. This method is used in preload scripts to safely expose functionality to the renderer.

### Method
contextBridge.exposeInMainWorld

### Parameters
- **apiKey** (string) - Required - The key to inject the API onto `window` with. The API will be accessible on `window[apiKey]`.
- **api** (any) - Required - Your API, more information on what this API can be and how it works is available below.

### Example
```js
// Preload (Isolated World)
const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electron', {
  doThing: () => ipcRenderer.send('do-a-thing')
})
```

```js
// Renderer (Main World)

window.electron.doThing()
```
```
