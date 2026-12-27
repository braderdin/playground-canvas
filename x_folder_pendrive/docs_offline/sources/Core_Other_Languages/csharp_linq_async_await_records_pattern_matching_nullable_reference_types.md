# csharp — linq async await records pattern matching nullable reference types

- Category: Core_Other_Languages
- Library ID: /razzmatazz/csharp-language-server
- Source: Context7 MCP

### Query-then-materialize with ToListAsync (redundant List<DBSalesOrder>? hint)

Source: https://github.com/razzmatazz/csharp-language-server/blob/main/plans/inlay-hint-reduction.md

Real-world handler method showing a redundant type hint on a var declaration. The element type DBSalesOrder is already spelled out earlier in the fluent chain at Query<DBSalesOrder>(), but the hint ': List<DBSalesOrder>?' is still shown. This motivated the new isElementTypeSpelledOutEarlierInInvocationChain rule.

```csharp
var orders = await db.Query<DBSalesOrder>()   // illustrative entity name
    .Where(o =>
        o.SalesOffice!.Webshop
        && o.Status == OrderStatus.NewOrder
        && o.CreateDate >= processFromDate
        && o.CreateDate < processToDate
        && o.PendingPayments.Any() == false)
    .ToListAsync();
```

--------------------------------

### Await-wrapped chain with FetchMany and ToListAsync (unfixed hint before await-unwrap fix)

Source: https://github.com/razzmatazz/csharp-language-server/blob/main/plans/inlay-hint-reduction.md

Second handler file exposing a gap in the chain-walking fix: the walk didn't unwrap await, so the hint ': List<DBBranchOffice>?' remained. The await keyword wraps the invocation chain in an AwaitExpressionSyntax, which the walkChain helper couldn't see through. Fixed by adding an AwaitExpressionSyntax unwrap arm.

```csharp
var masterOffices = await db.Query<DBBranchOffice>()   // illustrative entity name
    .Where(o => o.OfficeType == OfficeType.MASTER && o.Enabled)
    .FetchMany(o => o.Configuration)
    .ToListAsync();
```

--------------------------------

### Reducing Superfluous Inlay Hints

Source: https://github.com/razzmatazz/csharp-language-server/blob/main/plans/inlay-hint-reduction.md

# Reducing Superfluous Inlay Hints

  string, and the unary-negation negative control.
- ✅ **New rule (element type spelled out earlier in a fluent invocation chain, redundant `var`
  type hints on "materializing" calls)** — prompted by a ninth real `csharp-ls-rpc.log` example
  (see "Ninth Sample" below), `var orders = await
  db.Query<DBSalesOrder>().Where(o => ...).ToListAsync();` (illustrative entity name), which showed
  a `": List<DBSalesOrder>?"` hint even though `DBSalesOrder` is already spelled out two calls to
  the left, at `Query<DBSalesOrder>()`. This is the "materializing-call" sibling of rule #5
  (`isTypeSpelledOutInGenericInvocation`), which only inspects the initializer's own, outermost
  invocation's explicit type-argument list -- here the outermost call is `ToListAsync()`, which has
  no explicit type arguments of its own (its `List<T>` result is entirely inferred from the query).
  Added `isElementTypeSpelledOutEarlierInInvocationChain`, which fires when the inferred `var` type
  is a constructed generic type (e.g. `List<DBSalesOrder>`) one of whose own type arguments was
  already spelled out earlier in the same fluent chain, found by walking the chain's receiver
  expressions leftwards looking for any earlier invocation's explicit generic type-argument list
  containing a symbol-equal type. Deliberately doesn't hard-code `ToList`/`ToListAsync`/`ToArray`-
  style method names as an allow-list -- requiring the inferred type to be a constructed generic
  type whose element was spelled out is signal enough on its own, and needs no per-method
  maintenance. Covered by a positive test mirroring the real shape and a negative control where the
  explicit generic invocation happens in a separate statement (so it's outside this initializer's
  own invocation chain), which correctly keeps the hint.
- ✅ **Type hint label truncation** (see "Type Hint Label Truncation" below) — a presentational,
  not suppression, follow-up prompted by direct user feedback: type-hint labels longer than 40
  characters (anonymous types, tuples, and any unusually long named type alike) are now
  middle-truncated with a `"..."` ellipsis via `truncateMiddle`, with the full, untruncated name
  moved to the hint's `Tooltip` field rather than lost. Closes out the "anonymous-type hints can be
  very long" nuance raised in the third sample below.

**Affects:** `textDocument/inlayHint` — `Handlers/InlayHint.fs`, primarily the `toInlayHint`
function.

--------------------------------

### Real-World Evidence: Ninth Sample (Message/Event-Processing Handler Class, Follow-Up)

Source: https://github.com/razzmatazz/csharp-language-server/blob/main/plans/inlay-hint-reduction.md

**Follow-up bug found by re-checking the fix against a second file in the same session: the
walk didn't unwrap `await`.** The above fix landed with a test-first regression test, but that test
used a *synchronous* `.ToList()` call for simplicity, not the `await ... .ToListAsync()` shape the
real evidence actually used. A second handler file (illustrative description) from the same
session surfaced the gap directly:

→ still hinted `": List<DBBranchOffice>?"`, unfixed. The `await` keyword wraps the entire
invocation chain in an `AwaitExpressionSyntax`, which the chain-walking `walkChain` helper didn't
know how to see through -- it only unwrapped `ParenthesizedExpressionSyntax`, so `walkChain` was
being invoked on an `AwaitExpressionSyntax` node at the very first step and immediately fell
through to its `_ -> false` case, regardless of what was underneath. Since virtually every
real-world NHibernate `...Async()` call site is awaited, this was a near-total miss for the rule's
actual intended use case. Fixed by adding an `AwaitExpressionSyntax` unwrap arm to `walkChain`
(recursing into `await.Expression`), alongside the existing `ParenthesizedExpressionSyntax` unwrap.
Caught test-first: added a second positive test using the `await ... .ToListAsync()` shape
end-to-end (a new `ListRepository<T>.ToListAsync()` fixture method returning
`Task<List<T>>`), confirmed red before the `await`-unwrap fix, green after. This is a good
reminder that a synthetic test fixture mirroring an initializer-shape rule should match the real
evidence's *exact* syntactic shape (including `await`), not just its type-level structure -- the
original fixture's `.ToList()` (no `await`) exercised the new helper's core logic but missed this
specific, common wrapper.

--------------------------------

### Define PendingCall record with method, timeout, deadline, and reply channel

Source: https://github.com/razzmatazz/csharp-language-server/blob/main/plans/json-rpc-timeouts.md

Replaces the previous map entry with a richer record carrying the method name, original timeout duration, absolute deadline, and reply channel. Timeout and Deadline are option fields so a single map shape covers both timed and untimed calls; untimed calls are filtered out by the timer logic via Seq.choose _.Deadline.

```fsharp
type PendingCall =
    { Method: string
      Timeout: TimeSpan option           // None ⇒ infinite-wait, no deadline tracked
      Deadline: DateTimeOffset option    // Some only when Timeout is Some
      ReplyChannel: AsyncReplyChannel<Result<JToken, JToken>> }
```
