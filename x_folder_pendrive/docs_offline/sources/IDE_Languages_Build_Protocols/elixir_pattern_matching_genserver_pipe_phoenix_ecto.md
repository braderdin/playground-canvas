# elixir — pattern matching genserver pipe phoenix ecto

- Category: IDE_Languages_Build_Protocols
- Library ID: /elixir-lang/elixir
- Source: Context7 MCP

### The pipe operator

Source: https://github.com/elixir-lang/elixir/blob/main/lib/elixir/pages/getting-started/enumerable-and-streams.md

The `|>` symbol used in the snippet above is the **pipe operator**: it takes the output from the expression on its left side and passes it as the first argument to the function call on its right side. Its purpose is to highlight the data being transformed by a series of functions. To see how it can make the code cleaner, have a look at the example above rewritten without using the `|>` operator:

```elixir
iex> Enum.sum(Enum.filter(Enum.map(1..100_000, &(&1 * 3)), odd?))
7500000000
```

Find more about the pipe operator [by reading its documentation](`|>/2`).

--------------------------------

### GenServer client and server split for put

Source: https://github.com/elixir-lang/elixir/blob/main/lib/elixir/pages/mix-and-otp/genservers.md

Illustrates how the same put operation is split into a client function using GenServer.call and a server callback handle_call/3 in a GenServer.

```elixir
def put(bucket, key, value) do
  # Send the server a :put "instruction"
  GenServer.call(bucket, {:put, key, value})
end

# Server callback

def handle_call({:put, key, value}, _from, state) do
  {:reply, :ok, Map.put(state, key, value)}
end

```

--------------------------------

### KV.Bucket GenServer implementation

Source: https://github.com/elixir-lang/elixir/blob/main/lib/elixir/pages/mix-and-otp/genservers.md

Full rewritten KV.Bucket module using GenServer. It defines start_link/1, get/3, put/3, delete/3, and the callbacks init/1 and handle_call/3. Uses nested traversal functions get_in/1, put_in/2, and pop_in/1 to manipulate the state map.

```elixir
defmodule KV.Bucket do
  use GenServer

  @doc """
  Starts a new bucket.
  """
  def start_link(opts) do
    GenServer.start_link(__MODULE__, %{}, opts)
  end

  @doc """
  Gets a value from the `bucket` by `key`.
  """
  def get(bucket, key) do
    GenServer.call(bucket, {:get, key})
  end

  @doc """
  Puts the `value` for the given `key` in the `bucket`.
  """
  def put(bucket, key, value) do
    GenServer.call(bucket, {:put, key, value})
  end

  @doc """
  Deletes `key` from `bucket`.

  Returns the current value of `key`, if `key` exists.
  """
  def delete(bucket, key) do
    GenServer.call(bucket, {:delete, key})
  end

  ### Callbacks

  @impl true
  def init(bucket) do
    state = %{
      bucket: bucket
    }

    {:ok, state}
  end

  @impl true
  def handle_call({:get, key}, _from, state) do
    value = get_in(state.bucket[key])
    {:reply, value, state}
  end

  def handle_call({:put, key, value}, _from, state) do
    state = put_in(state.bucket[key], value)
    {:reply, :ok, state}
  end

  def handle_call({:delete, key}, _from, state) do
    {value, state} = pop_in(state.bucket[key])
    {:reply, value, state}
  end
end

```

--------------------------------

### Pattern matching on tuples

Source: https://github.com/elixir-lang/elixir/blob/main/lib/elixir/pages/getting-started/pattern-matching.md

Pattern matching on a tuple to destructure its elements into variables. The variables `a` and `b` are bound to the corresponding tuple values.

```elixir
iex> {a, b, c} = {:hello, "world", 42}
{:hello, "world", 42}
iex> a
:hello
iex> b
"world"
```

--------------------------------

### Pattern matching on specific tuple values

Source: https://github.com/elixir-lang/elixir/blob/main/lib/elixir/pages/getting-started/pattern-matching.md

Pattern matching on specific values: the pattern `{:ok, result}` only matches a tuple starting with the atom `:ok`. Matching against `{:error, :oops}` raises a `MatchError`.

```elixir
iex> {:ok, result} = {:ok, 13}
{:ok, 13}
iex> result
13

iex> {:ok, result} = {:error, :oops}
** (MatchError) no match of right hand side value: {:error, :oops}
```
