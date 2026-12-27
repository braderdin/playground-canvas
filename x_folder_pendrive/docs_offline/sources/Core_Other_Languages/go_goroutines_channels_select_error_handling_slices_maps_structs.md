# go — goroutines channels select error handling slices maps structs

- Category: Core_Other_Languages
- Library ID: /golang/go
- Source: Context7 MCP

### Select statement with send, receive, and default cases

Source: https://github.com/golang/go/blob/master/doc/go_spec.html

A select statement with multiple communication cases, including a receive with assignment, a send, a receive with ok check, a receive assigned to a slice element, and a default case. Also includes a for loop sending random bits and a select{} that blocks forever.

```go
var a []int
var c, c1, c2, c3, c4 chan int
var i1, i2 int
select {
case i1 = <-c1:
	print("received ", i1, " from c1\n")
case c2 <- i2:
	print("sent ", i2, " to c2\n")
case i3, ok := (<-c3):  // same as: i3, ok := <-c3
	if ok {
		print("received ", i3, " from c3\n")
	} else {
		print("c3 is closed\n")
	}
case a[f()] = <-c4:
	// same as:
	// case t := <-c4
	//	a[f()] = t
default:
	print("no communication\n")
}

for {  // send random sequence of bits to c
	select {
	case c <- 0:  // note: no statement, no fallthrough, no folding of cases
	case c <- 1:
	}
}

select {}  // block forever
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

### errors.As and its as helper: pointer targets and unwrapping a wrapped cause

Source: https://github.com/golang/go/blob/master/src/errors/wrap.go

How errors.As finds a typed error in the wrapping chain. It returns false for a nil err, panics unless target is a non-nil pointer to an interface or a type implementing error, then walks Unwrap() error (and Unwrap() []error) until the concrete error value is assignable to the pointed-to type; a nil value returned from Unwrap() stops the search.

```go
func As(err error, target any) bool {
	if err == nil {
		return false
	}
	if target == nil {
		panic("errors: target cannot be nil")
	}
	val := reflectlite.ValueOf(target)
	typ := val.Type()
	if typ.Kind() != reflectlite.Ptr || val.IsNil() {
		panic("errors: target must be a non-nil pointer")
	}
	targetType := typ.Elem()
	if targetType.Kind() != reflectlite.Interface && !targetType.Implements(errorType) {
		panic("errors: *target must be interface or implement error")
	}
	return as(err, target, val, targetType)
}

func as(err error, target any, targetVal reflectlite.Value, targetType reflectlite.Type) bool {
	for {
		if reflectlite.TypeOf(err).AssignableTo(targetType) {
			targetVal.Elem().Set(reflectlite.ValueOf(err))
			return true
		}
		if x, ok := err.(interface{ As(any) bool }); ok && x.As(target) {
			return true
		}
		switch x := err.(type) {
		case interface{ Unwrap() error }:
			err = x.Unwrap()
			if err == nil {
				return false
			}
		case interface{ Unwrap() []error }:
			for _, err := range x.Unwrap() {
				if err == nil {
					continue
				}
				if as(err, target, targetVal, targetType) {
					return true
				}
			}
			return false
		default:
			return false
		}
	}
}
```

--------------------------------

### Concurrent Compute Calls with WaitGroup and Error Channel

Source: https://github.com/golang/go/blob/master/src/cmd/go/testdata/script/cgo_dynamic_library.txt

Runs 32 goroutines that call Compute on either mul or add based on index parity, collecting errors via a buffered channel. Exits with status 1 if any error occurs, otherwise prints 'concurrent: ok'.

```go
	var wg sync.WaitGroup
	errs := make(chan string, 64)
	for i := range 32 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			c, want := mul, int32(i*3)
			if i%2 == 1 {
				c, want = add, int32(i+3)
			}
			if got := c.Compute(int32(i), 3); got != want {
				errs <- fmt.Sprintf("%s.Compute(%d, 3) = %d, want %d", c.name, i, got, want)
			}
		}()
	}
	wg.Wait()
	close(errs)
	for e := range errs {
		fmt.Println(e)
		os.Exit(1)
	}
	fmt.Println("concurrent: ok")
}
```

--------------------------------

### Buffered channel semaphore example

Source: https://github.com/golang/go/blob/master/doc/go_mem.html

The _k_th receive from a channel with capacity _C_ is synchronized before the completion of the _k_+_C_th send on that channel. This program starts a goroutine for every entry in the work list, but the goroutines coordinate using the `limit` channel to ensure that at most three are running work functions at a time.

```go
var limit = make(chan int, 3)

func main() {
	for _, w := range work {
		go func(w func()) {
			limit <- 1
			w()
			<-limit
		}(w)
	}
	select{}
}
```
