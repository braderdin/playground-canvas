# xtermjs — Terminal FitAddon websocket pty interactive console

- Category: IDE_Web_Editor_Desktop
- Library ID: /websites/xtermjs
- Source: Context7 MCP

### Import and load FitAddon with Terminal.loadAddon

Source: https://xtermjs.org/docs/guides/using-addons/

Shows the required steps to use an addon: import it and pass it to the static method Terminal.loadAddon. The example uses FitAddon to fit the terminal to its container after opening.

```javascript
import { Terminal } from '@xterm/xterm';
import { FitAddon } from '@xterm/addon-fit';

const term = new Terminal();
const fitAddon = new FitAddon();
term.loadAddon(fitAddon);

// Open the terminal in #terminal-container
term.open(document.getElementById('terminal-container'));

// Make the terminal's size and geometry fit the size of #terminal-container
fitAddon.fit();
```

--------------------------------

### Bridge node-pty data with xterm.js

Source: https://xtermjs.org/docs/guides/encoding/

Straightforward integration with `node-pty` for UTF-8 data. `node-pty` assumes UTF-8 as default encoding, so this works only when the OS-pty sends and expects UTF-8.

```Javascript
pty.onData(recv => terminal.write(recv));
terminal.onData(send => pty.write(send));
```

--------------------------------

### Typical encodings issues with xterm.js > Integration issues / PTY bridge

Source: https://xtermjs.org/docs/guides/encoding/

xterm.js is heavily tested against `node-pty` as it is shipped mostly with Node.js based solutions. With `node-pty` the integration is straight forward for most cases:

```Javascript
pty.onData(recv => terminal.write(recv));
terminal.onData(send => pty.write(send));
```

Note that `node-pty` assumes UTF-8 as default encoding, thus interprets any bytes from OS-pty as UTF-8. Of course this will not work anymore if the OS-pty does not send or expect UTF-8 data. To solve this on integration level, `luit` can be used by wrapping the initial shell command:

**before:**

```Javascript
const pty = node_pty.spawn(shell, [], {...});
```

**after:**

```Javascript
const pty = node_pty.spawn('luit', ['-encoding', 'ENCODING', '<other options>', '--', shell], {...});
```

With the npm package `iconv` a similar result can be achieved on individual chunk level:

```Javascript
const Iconv  = require('iconv').Iconv;
const receiveConverter = new Iconv('ISO-8859-1', 'UTF-8');
const sendConverter = new Iconv('UTF-8', 'ISO-8859-1');
...
const pty = node_pty.spawn(shell, {encoding=null, ...});
pty.onData(recv => terminal.write(receiveConverter.convert(recv)));
terminal.onData(send => pty.write(sendConverter.convert(send)));
```

Both solutions have several drawbacks that you will have to work around if you want legacy encoding support on integration level (e.g. for a runtime encoding switch offered to users):

- `luit`:
 - No Windows support.
 - Sits interactively on the pty stream, thus encoding cannot be switched easily without destroying/recreating the pty. To circumvent this, `luit` supports a `-c` cmdline switch where it can act as an independent subprocess. Your success with this might vary.
- `iconv`:
 - No stream support. For multibyte encodings (e.g. CJK) you have to implement countermeasures to catch partly transmitted byte sequences before transcoding the data.
 - `luit` supports rewriting of several terminal sequences (7bit rewrites, changing character sets) while `iconv` does not know anything about terminal sequences at all. In general this should not be a problem in conjunction with xterm.js, it supports 8-bit sequences just fine and will fall back to UTF-8 for unknown character set commands.

For integrations not based on `node-pty` please refer to Input and Output. A rule of thumb here is - always treat xterm.js side as UTF-8 and transcode non-UTF-8 OS-pty data accordingly in both directions. Since most languages and transports have proper UTF-8 support these days it might be a good idea to transcode the data as close as possible to the raw OS-pty byte sink. If in doubt check encoding support of every single component the data has to go through.

--------------------------------

### Flow control over websockets

Source: https://xtermjs.org/docs/guides/flowcontrol/

If a websocket is between your backend and xterm.js, additional work is needed to get proper flow control. The basic problem we have to work around is the non-blocking nature of message delivery, i.e. buffers on both ends of the websocket implementation might stock up data (sending and receiving side). This means we cannot reliably implement a flow control for those buffers directly (the websocket protocol also doesn’t offer hooks for this).

It is still possible to get some flow control working on top of websockets. For this we simply treat the websocket transport as a datasink with infinite buffers and unknown latency and skip it in the flow control handling. Instead we span the write callback accounting from client side to server side, schematically:

--------------------------------

### Server-side pty and socket flow control

Source: https://xtermjs.org/docs/guides/flowcontrol/

On the server, pause the pty when a stopCondition is met after writing data to the socket, and resume it when an ACK is received and the stopCondition is no longer true. The ACK must be distinguishable from normal data via a custom message protocol.

```javascript
pty.onData(chunk => {
  socket.write(chunk);
  if (stopCondition) {
    pty.pause();
  }
});
socket.onData(chunk => {
  if (isACK(chunk)) {
    condition.alter();
    if (!stopCondition) {
      pty.resume();
    }
  } else {
    pty.write(chunk);
  }
});
```
