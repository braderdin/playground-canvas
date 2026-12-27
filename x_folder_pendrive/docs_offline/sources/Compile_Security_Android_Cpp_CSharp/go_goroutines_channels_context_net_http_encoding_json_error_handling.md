# go — goroutines channels context net/http encoding/json error handling

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /golang/go
- Source: Context7 MCP

### Streaming JSON decode from an HTTP body with errors.As on the underlying error

Source: https://github.com/golang/go/blob/master/src/encoding/json/v2_stream_test.go

TestDecoderMaxBytesError shows how to stream-decode JSON from an http request body wrapped in http.MaxBytesReader, and then use errors.As to extract the underlying *http.MaxBytesError from the Decoder error. Its comment also documents that when a stream read fails, Decode returns the underlying IO error rather than wrapping it in *SyntaxError. This directly answers the 'net/http Client Response Body streaming errors using errors.As' part of the query.

```go
func TestDecoderMaxBytesError(t *testing.T) {
	// Verify that Decoder.Decode returns the underlying IO error
	// (not wrapped in *SyntaxError) when http.MaxBytesReader
	// triggers a read limit, matching v1 behavior.
	oversized := strings.Repeat("x", 1<<20+1)
	body := `{"name":"` + oversized + `"}`

	req := httptest.NewRequest(http.MethodPost, "/", strings.NewReader(body))
	rec := httptest.NewRecorder()
	req.Body = http.MaxBytesReader(rec, req.Body, 1<<20)

	var v map[string]any
	err := NewDecoder(req.Body).Decode(&v)
	if err == nil {
		t.Fatal("expected error, got nil")
	}

	var maxBytesErr *http.MaxBytesError
	if !errors.As(err, &maxBytesErr) {
		t.Errorf("errors.As(err, *http.MaxBytesError) = false, want true\nerror type: %T\nerror: %v", err, err)
	}
}
```

--------------------------------

### Handler middleware wrapping a request with a context deadline (TimeoutHandler)

Source: https://github.com/golang/go/blob/master/src/net/http/server.go

timeoutHandler.ServeHTTP is the stdlib's middleware-style handler wrapper: it derives context.WithTimeout(r.Context(), h.dt), installs it on the request with r.WithContext, runs the wrapped handler, and selects on done vs <-ctx.Done(), writing 503 and ErrHandlerTimeout when ctx.Err() is context.DeadlineExceeded. This directly demonstrates request Context Done/deadline handling in a net/http handler middleware.

```go
func (h *timeoutHandler) ServeHTTP(w ResponseWriter, r *Request) {
	ctx := h.testContext
	if ctx == nil {
		var cancelCtx context.CancelFunc
		ctx, cancelCtx = context.WithTimeout(r.Context(), h.dt)
		defer cancelCtx()
	}
	r = r.WithContext(ctx)
	done := make(chan struct{})
	tw := &timeoutWriter{
		w:   w,
		h:   make(Header),
		req: r,
	}
	panicChan := make(chan any, 1)
	go func() {
		defer func() {
			if p := recover(); p != nil {
				panicChan <- p
			}
		}()
		h.handler.ServeHTTP(tw, r)
		close(done)
	}()
	select {
	case p := <-panicChan:
		panic(p)
	case <-done:
		tw.mu.Lock()
		defer tw.mu.Unlock()
		dst := w.Header()
		maps.Copy(dst, tw.h)
		if !tw.wroteHeader {
			tw.code = StatusOK
		}
		w.WriteHeader(tw.code)
		w.Write(tw.wbuf.Bytes())
	case <-ctx.Done():
		tw.mu.Lock()
		defer tw.mu.Unlock()
		switch err := ctx.Err(); err {
		case context.DeadlineExceeded:
			w.WriteHeader(StatusServiceUnavailable)
			io.WriteString(w, h.errorBody())
			tw.err = ErrHandlerTimeout
		default:
			w.WriteHeader(StatusServiceUnavailable)
			tw.err = err
		}
	}
}
```

--------------------------------

### net/http Transport roundTrip: ResponseHeaderTimeout timer with select on ctx.Done and channels to handle waiters

Source: https://github.com/golang/go/blob/master/src/net/http/transport.go

The client's RoundTrip waits for a response on the resc channel while a select loop also watches pc.closech (closed by CloseWithError/closeLocked to wake all waiting requests when the connection dies), respHeaderTimer (armed with Transport.ResponseHeaderTimeout once the request is fully written; when it fires, the connection is closed and the request fails with errTimeout), and req.ctx.Done() (which cancels the request via pc.cancelRequest when the caller's context is canceled). This is the canonical stdlib 'select on Done to handle waiters' plus 'close a channel to wake waiters' pattern, and where ResponseHeaderTimeout is enforced.

```go
	handleResponse := func(re responseAndError) (*Response, error) {
		if (re.res == nil) == (re.err == nil) {
			panic(fmt.Sprintf("internal error: exactly one of res or err should be set; nil=%v", re.res == nil))
		}
		if debugRoundTrip {
			req.logf("resc recv: %p, %T/%#v", re.res, re.err, re.err)
		}
		if re.waitc != nil {
			<-re.waitc
		}
		if re.err != nil {
			return nil, pc.mapRoundTripError(req, startBytesWritten, re.err)
		}
		return re.res, nil
	}

	var writeErr error
	var respHeaderTimer <-chan time.Time
	ctxDoneChan := req.ctx.Done()
	pcClosed := pc.closech
	for {
		testHookWaitResLoop()
		select {
		case err := <-writeErrCh:
			if debugRoundTrip {
				req.logf("writeErrCh recv: %T/%#v", err, err)
			}
			timeout := pc.t.ResponseHeaderTimeout
			if err != nil {
				// If this is something other than a network write error
				// (presumably an error reading from the user-provided body),
				// then return immediately.
				//
				// Otherwise, it's possible that the server sent a response
				// and immediately closed the connection. Wait for a short
				// time to see if a response shows up.
				//
				// See #11745.
				if _, ok := errors.AsType[*net.OpError](err); !ok {
					pc.CloseWithError(fmt.Errorf("write error: %w", err))
					return nil, pc.mapRoundTripError(req, startBytesWritten, err)
				}
				writeErr = err
				if timeout == 0 {
					timeout = postRequestWriteErrorWaitTime
				} else {
					timeout = min(timeout, postRequestWriteErrorWaitTime)
				}
			}
			if timeout > 0 {
				if debugRoundTrip {
					req.logf("starting timer for %v", timeout)
				}
				timer := time.NewTimer(timeout)
				respHeaderTimer = timer.C
			}
		case <-pcClosed:
			select {
			case re := <-resc:
				// The pconn closing raced with the response to the request,
				// probably after the server wrote a response and immediately
				// closed the connection. Use the response.
				return handleResponse(re)
			default:
			}
			if debugRoundTrip {
				req.logf("closech recv: %T %#v", pc.closed, pc.closed)
			}
			return nil, pc.mapRoundTripError(req, startBytesWritten, pc.closed)
		case <-respHeaderTimer:
			if debugRoundTrip {
				req.logf("timeout waiting for response headers.")
			}
			if writeErr != nil {
				// Error writing request body, and we haven't read response
				// headers within postRequestWriteErrorWaitTime.
				pc.CloseWithError(fmt.Errorf("write error: %w", writeErr))
				return nil, pc.mapRoundTripError(req, startBytesWritten, writeErr)
			}
			pc.CloseWithError(errTimeout)
			return nil, errTimeout
		case re := <-resc:
			return handleResponse(re)
		case <-ctxDoneChan:
			select {
			case re := <-resc:
				// readLoop is responsible for canceling req.ctx after
				// it reads the response body. Check for a response racing
				// the context close, and use the response if available.
				return handleResponse(re)
			default:
			}
			pc.cancelRequest(context.Cause(req.ctx))
		}
	}
}

// ...

// CloseWithError closes the underlying TCP connection and closes
// the pc.closech channel.
//
// The provided err is only for testing and debugging; in normal
// circumstances it should never be seen by users.
func (pc *persistConn) CloseWithError(err error) {
	pc.mu.Lock()
	defer pc.mu.Unlock()
	pc.closeLocked(err)
}

func (pc *persistConn) closeLocked(err error) {
	if err == nil {
		panic("nil error")
	}
	if pc.closed == nil {
		pc.closed = err
		if err != errCallerOwnsConn {
			pc.conn.Close()
		}
		close(pc.closech)
	}
	pc.mutateHeaderFunc = nil
}
```

--------------------------------

### Context cancellation signals only by closing the Done channel

Source: https://github.com/golang/go/blob/master/src/context/context.go

cancelCtx.cancel stores the error and closes the done channel (or swaps in the shared closedchan); Err() explicitly waits for Done to be closed before reporting a non-nil error ('Ensure the done channel has been closed before returning a non-nil error'). This confirms there is no other signal: cancellation is delivered solely through the Done channel.

```go
func (c *cancelCtx) Err() error {
	// An atomic load is ~5x faster than a mutex, which can matter in tight loops.
	if err := c.err.Load(); err != nil {
		// Ensure the done channel has been closed before returning a non-nil error.
		// closedchan is closed at init and shared by every canceled context, so
		// receiving from it would take one process-global lock for nothing.
		if done := c.Done(); done != closedchan {
			<-done
		}
		return err.(error)
	}
	return nil
}
...
func (c *cancelCtx) cancel(removeFromParent bool, err, cause error) {
	if err == nil {
		panic("context: internal error: missing cancel error")
	}
	if cause == nil {
		cause = err
	}
	c.mu.Lock()
	if c.err.Load() != nil {
		c.mu.Unlock()
		return // already canceled
	}
	c.err.Store(err)
	c.cause = cause
	d, _ := c.done.Load().(chan struct{})
	if d == nil {
		c.done.Store(closedchan)
	} else {
		close(d)
	}
	for child := range c.children {
		// NOTE: acquiring the child's lock while holding parent's lock.
		child.cancel(false, err, cause)
	}
	c.children = nil
	c.mu.Unlock()

	if removeFromParent {
		removeChild(c.Context, c)
	}
}
```

--------------------------------

### context.WithCancel(Context) (Context, CancelFunc)

Source: https://github.com/golang/go/blob/master/api/go1.7.txt

Returns a copy of the parent context with a new Done channel. The returned context's Done channel is closed when the returned cancel function is called or when the parent context's Done channel is closed.

```APIDOC
## context.WithCancel

### Package
`context`

### Signature
`func WithCancel(Context) (Context, CancelFunc)`

### Parameters
- `Context` - Parent context

### Returns
- `Context` - Derived context with cancellation
- `CancelFunc` - Function to trigger cancellation
```
