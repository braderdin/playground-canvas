# ruby — blocks modules enumerable rails activerecord

- Category: IDE_Languages_Build_Protocols
- Library ID: /ruby/ruby
- Source: Context7 MCP

### Modules

Source: https://github.com/ruby/ruby/blob/master/doc/syntax/modules_and_classes.rdoc

Modules serve two purposes in Ruby, namespacing and mix-in functionality.

A namespace can be used to organize code by package or functionality that separates common names from interference by other packages.  For example, the IRB namespace provides functionality for irb that prevents a collision for the common name "Context".

Mix-in functionality allows sharing common methods across multiple classes or modules.  Ruby comes with the Enumerable mix-in module which provides many enumeration methods based on the +each+ method and Comparable allows comparison of objects based on the <code><=></code> comparison method.

Note that there are many similarities between modules and classes.  Besides the ability to mix-in a module, the description of modules below also applies to classes.

--------------------------------

### Block binding difference between {} and do...end

Source: https://github.com/ruby/ruby/blob/master/doc/syntax/precedence.rdoc

Illustrates that a { ... } block binds to the nearest method call, while a do ... end block binds to the outermost one. The first prints [2, 4], the second prints an Enumerator.

```ruby
p [1, 2].map { |x| x * 2 }      # prints [2, 4]
p [1, 2].map do |x| x * 2 end   # prints an Enumerator
```

--------------------------------

### Core classes updates > Enumerable

Source: https://github.com/ruby/ruby/blob/master/doc/NEWS/NEWS-3.1.0.md

* Enumerable

    *   Enumerable#compact is added. [[Feature #17312]]

    *   Enumerable#tally now accepts an optional hash to count. [[Feature #17744]]

    *   Enumerable#each_cons and each_slice to return a receiver. [[GH-1509]]

        ```ruby
        [1, 2, 3].each_cons(2){}
        # 3.0 => nil
        # 3.1 => [1, 2, 3]

        [1, 2, 3].each_slice(2){}
        # 3.0 => nil
        # 3.1 => [1, 2, 3]
        ```

--------------------------------

### Enumerable#group_by and #each_with_object core implementations

Source: https://github.com/ruby/ruby/blob/master/enum.c

Both Enumerable methods requested are core, stable APIs: group_by builds a hash keyed by each block return value (returning an Enumerator when no block is given), and each_with_object calls the block with each element plus a memo object and returns the memo. Both present in Ruby 2.6.

```c
/*
 *  call-seq:
 *    group_by {|element| ... } -> hash
 *    group_by                  -> enumerator
 *
 *  With a block given returns a hash:
 *
 *  - Each key is a return value from the block.
 *  - Each value is an array of those elements for which the block returned that key.
 *
 *  Examples:
 *
 *    g = (1..6).group_by {|i| i%3 }
 *    g # => {1=>[1, 4], 2=>[2, 5], 0=>[3, 6]}
 *    h = {foo: 0, bar: 1, baz: 0, bat: 1}
 *    g = h.group_by {|key, value| value }
 *    g # => {0=>[[:foo, 0], [:baz, 0]], 1=>[[:bar, 1], [:bat, 1]]}
 *
 *  With no block given, returns an Enumerator.
 *
 */

static VALUE
enum_group_by(VALUE obj)
{
    RETURN_SIZED_ENUMERATOR(obj, 0, 0, enum_size);

    return enum_hashify(obj, 0, 0, group_by_i);
}

// ...

static VALUE
each_with_object_i(RB_BLOCK_CALL_FUNC_ARGLIST(i, memo))
{
    ENUM_WANT_SVALUE();
    return rb_yield_values(2, i, memo);
}

/*
 *  call-seq:
 *    each_with_object(object) { |(*args), memo_object| ... }  ->  object
 *    each_with_object(object)                                 ->  enumerator
 *
 *  Calls the block once for each element, passing both the element
 *  and the given object:
 *
 *    (1..4).each_with_object([]) {|i, a| a.push(i**2) }
 *    # => [1, 4, 9, 16]
 *
 *    {foo: 0, bar: 1, baz: 2}.each_with_object({}) {|(k, v), h| h[v] = k }
 *    # => {0=>:foo, 1=>:bar, 2=>:baz}
 *
 *  With no block given, returns an Enumerator.
 *
 */
static VALUE
enum_each_with_object(VALUE obj, VALUE memo)
{
    RETURN_SIZED_ENUMERATOR(obj, 1, &memo, enum_size);

    rb_block_call(obj, id_each, 0, 0, each_with_object_i, memo);

    return memo;
}
```

--------------------------------

### Enumerable#to_h documentation and implementation

Source: https://github.com/ruby/ruby/blob/master/enum.c

Documents Enumerable#to_h including the block form: when the elements are 2-element arrays each becomes a key-value pair, and when a block is given the block is called with each element and its 2-element array return value becomes a key-value pair. Includes the enum_to_h implementation which selects the block-based iterator (enum_to_h_ii) when a block is given.

```c
/*
 *  call-seq:
 *    to_h(*args) -> hash
 *    to_h(*args) {|element| ... }  -> hash
 *
 *  When +self+ consists of 2-element arrays,
 *  returns a hash each of whose entries is the key-value pair
 *  formed from one of those arrays:
 *
 *    [[:foo, 0], [:bar, 1], [:baz, 2]].to_h # => {foo: 0, bar: 1, baz: 2}
 *
 *  When a block is given, the block is called with each element of +self+;
 *  the block should return a 2-element array which becomes a key-value pair
 *  in the returned hash:
 *
 *    (0..3).to_h {|i| [i, i ** 2]} # => {0 => 0, 1 => 1, 2 => 4, 3 => 9}
 *
 *  Raises an exception if an element of +self+ is not a 2-element array,
 *  and a block is not passed.
 */

static VALUE
enum_to_h(int argc, VALUE *argv, VALUE obj)
{
    rb_block_call_func *iter = rb_block_given_p() ? enum_to_h_ii : enum_to_h_i;
    return enum_hashify(obj, argc, argv, iter);
}
```
