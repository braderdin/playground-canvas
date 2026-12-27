# rust — ownership borrowing Result Option serde tokio async

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /rust-lang/rust
- Source: Context7 MCP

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

### Returning Borrowed Data from Getters

Source: https://github.com/rust-lang/rust/blob/main/src/tools/rust-analyzer/docs/book/src/contributing/style.md

Enforce invariants with private fields and getters that return borrowed data such as &str or Option<&str>. Avoid cloning or returning references to owned wrappers like &Option<String>.

```rust
struct Person {
    // Invariant: never empty
    first_name: String,
    middle_name: Option<String>
}

// GOOD
impl Person {
    fn first_name(&self) -> &str { self.first_name.as_str() }
    fn middle_name(&self) -> Option<&str> { self.middle_name.as_ref() }
}

// BAD
impl Person {
    fn first_name(&self) -> String { self.first_name.clone() }
    fn middle_name(&self) -> &Option<String> { &self.middle_name }
}
```

--------------------------------

### Result::<Option<_>, _>::transpose

Source: https://github.com/rust-lang/rust/blob/main/RELEASES.md

Transposes a Result of an Option into an Option of a Result. This method is part of the Rust standard library's core::result module.

```APIDOC
## Result::<Option<_>, _>::transpose

### Description
Transposes a Result of an Option into an Option of a Result.

### Method
Result::<Option<_>, _>::transpose

### Endpoint
core::result::Result::<Option<_>, _>::transpose

### Parameters
- **self** (Result<Option<T>, E>) - The Result containing an Option.

### Response
- **Option<Result<T, E>>** - The transposed Option.
```

--------------------------------

### Borrow a value using an immutable reference

Source: https://github.com/rust-lang/rust/blob/main/compiler/rustc_error_codes/src/error_codes/E0382.md

Passes a reference (&String) to calculate_length to borrow the value without transferring ownership.

```rust
fn main() {
    let s1 = String::from("hello");

    let len = calculate_length(&s1);

    println!("The length of '{}' is {}.", s1, len);
}

fn calculate_length(s: &String) -> usize {
    s.len()
}
```

--------------------------------

### Option::take — &mut self moves the value out, enabling the later mutation step

Source: https://github.com/rust-lang/rust/blob/main/library/core/src/option.rs

Shows take requires &mut self and replaces the option with None, returning the owned value. This is how you take the value out when holding &mut, after the as_ref()/filter() borrow has ended.

```rust
    /// Takes the value out of the option, leaving a [`None`] in its place.
    ///
    /// # Examples
    ///
    /// ```
    /// let mut x = Some(2);
    /// let y = x.take();
    /// assert_eq!(x, None);
    /// assert_eq!(y, Some(2));
    ///
    /// let mut x: Option<u32> = None;
    /// let y = x.take();
    /// assert_eq!(x, None);
    /// assert_eq!(y, None);
    /// ```
    #[inline]
    #[stable(feature = "rust1", since = "1.0.0")]
    #[rustc_const_stable(feature = "const_option", since = "1.83.0")]
    #[expect(clippy::mem_replace_option_with_none, reason = "implements Option::take")]
    pub const fn take(&mut self) -> Option<T> {
        // FIXME(const-hack) replace `mem::replace` by `mem::take` when the latter is const ready
        mem::replace(self, None)
    }
```
