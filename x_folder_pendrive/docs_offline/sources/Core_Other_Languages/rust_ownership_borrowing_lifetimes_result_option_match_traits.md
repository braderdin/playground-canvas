# rust — ownership borrowing lifetimes result option match traits

- Category: Core_Other_Languages
- Library ID: /rust-lang/rust
- Source: Context7 MCP

### Moving a borrowed value (E0505 error)

Source: https://github.com/rust-lang/rust/blob/main/compiler/rustc_error_codes/src/error_codes/E0505.md

Fails to compile because `eat` takes ownership of `x` while `_ref_to_val` holds an active borrow needed for `borrow`.

```rust
struct Value {}

fn borrow(val: &Value) {}

fn eat(val: Value) {}

fn main() {
    let x = Value{};
    let _ref_to_val: &Value = &x;
    eat(x);
    borrow(_ref_to_val);
}
```

--------------------------------

### E0505

Source: https://github.com/rust-lang/rust/blob/main/compiler/rustc_error_codes/src/error_codes/E0505.md

A value was moved out while it was still borrowed.

Erroneous code example:

Here, the function `eat` takes ownership of `x`. However,
`x` cannot be moved because the borrow to `_ref_to_val`
needs to last till the function `borrow`.
To fix that you can do a few different things:

* Try to avoid moving the variable.
* Release borrow before move.
* Implement the `Copy` trait on the type.

Examples:

Or:

Or:

For more information on Rust's ownership system, take a look at the
[References & Borrowing][references-and-borrowing] section of the Book.

[references-and-borrowing]: https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html

--------------------------------

### Option::as_ref — borrow a reference to the value without consuming the Option

Source: https://github.com/rust-lang/rust/blob/main/library/core/src/option.rs

Shows how as_ref takes &self and returns Option<&T>, borrowing the value inside the option so the original can still be used later (before any later mutation moves it out).

```rust
    /// Converts from `&Option<T>` to `Option<&T>`.
    ///
    /// # Examples
    ///
    /// Calculates the length of an <code>Option<[String]></code> as an <code>Option<[usize]></code>
    /// without moving the [`String`]. The [`map`] method takes the `self` argument by value,
    /// consuming the original, so this technique uses `as_ref` to first take an `Option` to a
    /// reference to the value inside the original.
    ///
    /// [`map`]: Option::map
    /// [String]: ../../std/string/struct.String.html "String"
    /// [`String`]: ../../std/string/struct.String.html "String"
    ///
    /// ```
    /// let text: Option<String> = Some("Hello, world!".to_string());
    /// // First, cast `Option<String>` to `Option<&String>` with `as_ref`,
    /// // then consume *that* with `map`, leaving `text` on the stack.
    /// let text_length: Option<usize> = text.as_ref().map(|s| s.len());
    /// println!("still can print text: {text:?}");
    /// ```
    #[inline]
    #[expect(clippy::match_as_ref, reason = "implements as_ref")]
    #[rustc_const_stable(feature = "const_option_basics", since = "1.48.0")]
    #[stable(feature = "rust1", since = "1.0.0")]
    pub const fn as_ref(&self) -> Option<&T> {
        match *self {
            Some(ref x) => Some(x),
            None => None,
        }
    }
```

--------------------------------

### Limiting borrow lifetime with an explicit scope block

Source: https://github.com/rust-lang/rust/blob/main/compiler/rustc_error_codes/src/error_codes/E0506.md

Restricts the lifetime of `fancy_ref` within an inner block so that the borrow ends before `fancy_num` is reassigned.

```rust
struct FancyNum {
    num: u8,
}

let mut fancy_num = FancyNum { num: 5 };

{
    let fancy_ref = &fancy_num;
    println!("Ref: {}", fancy_ref.num);
}

// Works because `fancy_ref` is no longer in scope
fancy_num = FancyNum { num: 6 };
println!("Num: {}", fancy_num.num);
```

--------------------------------

### Derive trait return lifetime using explicit named lifetime annotations

Source: https://github.com/rust-lang/rust/blob/main/compiler/rustc_error_codes/src/error_codes/E0759.md

Explicitly connects the parameter lifetime `'a` to the returned `impl Trait` or `dyn Trait` bound.

```rust
# use std::fmt::Debug;
fn foo<'a>(x: &'a i32) -> impl Debug + 'a {
    x
}
fn bar<'a>(x: &'a i32) -> Box<dyn Debug + 'a> {
    Box::new(x)
}
```
