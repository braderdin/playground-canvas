# jq — reduce group_by sort_by unique_by walk arg json

- Category: Shell_PowerShell_Dev_Tools
- Library ID: /jqlang/jq
- Source: Context7 MCP

### Builtins for select and object/array aggregation

Source: https://github.com/jqlang/jq/blob/master/src/builtin.jq

builtin.jq defines the filter language's selection and aggregation primitives: select(f) keeps only inputs for which f is true (used for selection by structured field, e.g. select(.field == value)), while map/group_by/unique_by/add perform per-element mapping and object/array aggregation.

```jq
def map(f): [.[] | f];
def select(f): if f then . else empty end;
def sort_by(f): _sort_by_impl(map([f]));
def group_by(f): _group_by_impl(map([f]));
def unique_by(f): _unique_by_impl(map([f]));
def max_by(f): _max_by_impl(map([f]));
def min_by(f): _min_by_impl(map([f]));
def add(f): reduce f as $x (null; . + $x);
def add: add(.[]);
```

--------------------------------

### Definition of walk for older jq

Source: https://github.com/jqlang/jq/wiki/FAQ

Optimized definition of walk to include in ~/.jq if your jq lacks the builtin.

```jq
# Apply f to composite entities recursively, and to atoms
def walk(f):
  def w:
    if type == "array" then map(w)
    elif type == "object"
    then . as $in
    | reduce keys_unsorted[] as $key
        ( {}; . + { ($key):  ($in[$key] | walk(f)) } )
    else .
    end | f;
  w;
```

--------------------------------

### group_by builtin

Source: https://github.com/jqlang/jq/blob/master/src/builtin.jq

Groups elements of the input array by the result of f, delegating to the internal _group_by_impl helper on sorted [f] tuples.

```jq
def group_by(f): _group_by_impl(map([f]));
```

--------------------------------

### unique_by filter definition

Source: https://github.com/jqlang/jq/blob/master/src/builtin.jq

Defines `unique_by(f)` in jq's standard library: it maps every element to a `[f]` key array and delegates to the C implementation `_unique_by_impl`, which keeps only one element per distinct key (used e.g. on a slurped array of all inputs).

```jq
def unique_by(f): _unique_by_impl(map([f]));
```

--------------------------------

### Using -n --arg --argjson to create a JSON object

Source: https://github.com/jqlang/jq/blob/master/tests/shtest

Shell test showing the exact CLI recipe for building JSON from scratch: run jq with -n (--null-input, no input), pass variables with --arg (string value) and --argjson (JSON value), and construct an object with {$foo, $bar} syntax, producing {"foo":"1","bar":2} and comparing it to $ARGS.named.

```shell
# --arg, --argjson, $ARGS.named
$VALGRIND $JQ -n -c --arg foo 1 --argjson bar 2 '{$foo, $bar} | ., . == $ARGS.named' > $d/out
printf '{"foo":"1","bar":2}\ntrue\n' > $d/expected
cmp $d/out $d/expected
```
