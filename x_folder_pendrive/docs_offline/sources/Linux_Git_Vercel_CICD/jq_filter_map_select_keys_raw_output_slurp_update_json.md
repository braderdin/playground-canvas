# jq — filter map select keys raw output slurp update json

- Category: Linux_Git_Vercel_CICD
- Library ID: /jqlang/jq
- Source: Context7 MCP

### Collect external stream with slurp

Source: https://github.com/jqlang/jq/wiki/FAQ

Use `-s` (--slurp) to collect all input entities into an array.

```bash
jq -s .
```

--------------------------------

### Definitions of the map, select, arrays and all filters

Source: https://github.com/jqlang/jq/blob/master/src/builtin.jq

The jq-level builtin definitions from src/builtin.jq. map(f) applies f to every element of the input array; select(f) keeps the input when f is truthy, otherwise yields empty; arrays selects only inputs whose type is "array"; and all(condition) verifies that every element of the array satisfies condition (defined via isempty so it short-circuits and returns false as soon as any element fails). The 2-argument form all(generator; condition) is the underlying implementation.

```jq
def map(f): [.[] | f];
def select(f): if f then . else empty end;
# ...
def arrays: select(type == "array");
# ...
def all(generator; condition): isempty(generator|condition and empty);
def any(generator; condition): isempty(generator|condition or empty)|not;
def all(condition): all(.[]; condition);

```

--------------------------------

### General Questions

Source: https://github.com/jqlang/jq/wiki/FAQ

**𝑸**: How can a stream of JSON entities be collected together in an array?

**A**: For streams generated within a jq program, one approach is simply to wrap the generator within square brackets, e.g. `[range(0,10)]`.  Another option is to use `reduce`, e.g. `reduce range(0;10) as $i ([]; . + [$i])`.

For an external stream of JSON entities (e.g. in a file or from an invocation of `curl`), use the -s (--slurp) command-line option if you are using jq 1.4.  For example, the following jq command will emit an array consisting of the input entities:

```
jq -s .
```

jq 1.5 includes the streaming filter `inputs`, which would normally be used in conjunction with the -n option, as in these examples, which produce the same result, namely `[1,2]`:

```
$ (echo 1; echo 2) | jq -nc '[inputs]'

$ (echo 1; echo 2) | jq -nc 'reduce inputs as $row ([]; . + [$row])'

```

--------------------------------

### Convert JSONL to JSON with jq -s

Source: https://github.com/jqlang/jq/wiki/Cookbook

Converts a JSONL file to a JSON array. The -s (slurp) flag reads all input lines and wraps them into an array, which is then written to output.json.

```sh
jq -s '.' input.jsonl > output.json
```

--------------------------------

### select filter definition

Source: https://github.com/jqlang/jq/blob/master/src/builtin.jq

The `select(f)` filter passes the input value through unchanged only when the condition `f` evaluates to true; otherwise it emits nothing (`empty`). This is the core mechanism for row-filtering bounded JSON Lines input in a jq pipeline (e.g. `jq 'select(.type == "x") | .a, .b'`), letting you project only matching records to the output fields you want.

```jq
def select(f): if f then . else empty end;
```
