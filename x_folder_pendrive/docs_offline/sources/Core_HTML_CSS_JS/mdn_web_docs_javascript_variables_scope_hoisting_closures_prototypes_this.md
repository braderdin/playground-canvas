# mdn-web-docs — javascript variables scope hoisting closures prototypes this

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Observe var variable hoisting behavior

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/grammar_and_types/index.md

Shows how var declarations are hoisted to the top of their scope. Accessing the variable before its assignment returns undefined.

```javascript
console.log(x === undefined); // true
var x = 3;

(function () {
  console.log(x); // undefined
  var x = "local value";
})();
```

--------------------------------

### var hoisting: initialization not hoisted

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/statements/var/index.md

Demonstrates that only the declaration is hoisted, not the initialization. The variable is undefined until the assignment is reached. The code is implicitly understood as the following snippet.

```javascript
function doSomething() {
  console.log(bar); // undefined
  var bar = 111;
  console.log(bar); // 111
}
```

```javascript
function doSomething() {
  var bar;
  console.log(bar); // undefined
  bar = 111;
  console.log(bar); // 111
}
```

--------------------------------

### Equivalent interpretation of hoisted var declarations

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/grammar_and_types/index.md

Illustrates how JavaScript interprets hoisted var declarations by lifting the declaration to the top of the function or global scope while leaving assignment in place.

```javascript
var x;
console.log(x === undefined); // true
x = 3;

(function () {
  var x;
  console.log(x); // undefined
  x = "local value";
})();
```

--------------------------------

### Closures

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/functions/index.md

We also refer to the function body as a _closure_. A closure is any piece of source code (most commonly, a function) that refers to some variables, and the closure "remembers" these variables even when the scope in which these variables were declared has exited.

Closures are usually illustrated with nested functions to show that they remember variables beyond the lifetime of their parent scope; but in fact, nested functions are unnecessary. Technically speaking, all functions in JavaScript form closures—some just don't capture anything, and closures don't even have to be functions. The key ingredients for a _useful_ closure are the following:

- A parent scope that defines some variables or functions. It should have a clear lifetime, which means it should finish execution at some point. Any scope that's not the global scope satisfies this requirement; this includes blocks, functions, modules, and more.
- An inner scope defined within the parent scope, which refers to some variables or functions defined in the parent scope.
- The inner scope manages to survive beyond the lifetime of the parent scope. For example, it is saved to a variable that's defined outside the parent scope, or it's returned from the parent scope (if the parent scope is a function).
- Then, when you call the function outside of the parent scope, you can still access the variables or functions that were defined in the parent scope, even though the parent scope has finished execution.

--------------------------------

### Closures > Lexical scoping > Scoping with let and const

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/closures/index.md

Traditionally (before ES6), JavaScript variables only had two kinds of scopes: _function scope_ and _global scope_. Variables declared with `var` are either function-scoped or global-scoped, depending on whether they are declared within a function or outside a function. This can be tricky, because blocks with curly braces do not create scopes:

For people from other languages (e.g., C, Java) where blocks create scopes, the above code should throw an error on the `console.log` line, because we are outside the scope of `x` in either block. However, because blocks don't create scopes for `var`, the `var` statements here actually create a global variable. There is also [a practical example](#creating_closures_in_loops_a_common_mistake) introduced below that illustrates how this can cause actual bugs when combined with closures.

In ES6, JavaScript introduced the `let` and `const` declarations, which, among other things like [temporal dead zones](/en-US/docs/Web/JavaScript/Reference/Statements/let#temporal_dead_zone_tdz), allow you to create block-scoped variables.

In essence, blocks are finally treated as scopes in ES6, but only if you declare variables with `let` or `const`. In addition, ES6 introduced [modules](/en-US/docs/Web/JavaScript/Guide/Modules), which introduced another kind of scope. Closures are able to capture variables in all these scopes, which we will introduce later.
