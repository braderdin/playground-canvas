# cppreference — smart pointers unique_ptr shared_ptr vector map lambdas raii

- Category: Core_Other_Languages
- Library ID: /websites/cppreference
- Source: Context7 MCP

### std::unique_ptr

Source: https://www.cppreference.com/cpp/memory/unique_ptr

`std::unique_ptr` is a smart pointer that owns (is responsible for) and manages another object via a pointer and subsequently disposes of that object when the `unique_ptr` goes out of scope.

The object is disposed of, using the associated deleter, when either of the following happens:

- the managing `unique_ptr` object is destroyed.
- the managing `unique_ptr` object is assigned another pointer via operator= or reset().

The object is disposed of, using a potentially user-supplied deleter, by calling `get_deleter()(ptr)`. The default deleter (`std::default_delete`) uses the `delete` operator, which destroys the object and deallocates the memory.

A `unique_ptr` may alternatively own no object, in which case it is described as _empty_.

--------------------------------

### std::shared_ptr

Source: https://www.cppreference.com/cpp/memory/shared_ptr

`std::shared_ptr` is a smart pointer that retains shared ownership of an object through a pointer. Several `shared_ptr` objects may own the same object. The object is destroyed and its memory deallocated when either of the following happens:

- the last remaining `shared_ptr` owning the object is destroyed;
- the last remaining `shared_ptr` owning the object is assigned another pointer via operator= or reset().

The object is destroyed using delete-expression or a custom deleter that is supplied to `shared_ptr` during construction.

--------------------------------

### std::shared_ptr constructors

Source: https://www.cppreference.com/cpp/header/memory

Constructs a shared_ptr object. Various overloads allow creating a shared_ptr from a raw pointer, with custom deleter and allocator, from another shared_ptr, weak_ptr, or unique_ptr, and aliasing constructors.

```APIDOC
## std::shared_ptr constructors

### Description
Constructs a shared_ptr object. Various overloads allow creating a shared_ptr from a raw pointer, with custom deleter and allocator, from another shared_ptr, weak_ptr, or unique_ptr, and aliasing constructors.

### Method
Constructor

### Signature
```cpp
constexpr shared_ptr() noexcept;
constexpr shared_ptr(nullptr_t) noexcept;
template<class Y> constexpr explicit shared_ptr(Y* p);
template<class Y, class D> constexpr shared_ptr(Y* p, D d);
template<class Y, class D, class A> constexpr shared_ptr(Y* p, D d, A a);
template<class D> constexpr shared_ptr(nullptr_t p, D d);
template<class D, class A> constexpr shared_ptr(nullptr_t p, D d, A a);
template<class Y> constexpr shared_ptr(const shared_ptr<Y>& r, element_type* p) noexcept;
template<class Y> constexpr shared_ptr(shared_ptr<Y>&& r, element_type* p) noexcept;
constexpr shared_ptr(const shared_ptr& r) noexcept;
template<class Y> constexpr shared_ptr(const shared_ptr<Y>& r) noexcept;
constexpr shared_ptr(shared_ptr&& r) noexcept;
template<class Y> constexpr shared_ptr(shared_ptr<Y>&& r) noexcept;
template<class Y> constexpr explicit shared_ptr(const weak_ptr<Y>& r);
template<class Y, class D> constexpr shared_ptr(unique_ptr<Y, D>&& r);
```

### Parameters
- **p** (Y*) - Required - Pointer to the object to manage.
- **d** (D) - Required - Custom deleter.
- **a** (A) - Required - Allocator.
- **r** (const shared_ptr<Y>&, shared_ptr<Y>&&, const weak_ptr<Y>&, unique_ptr<Y,D>&&) - Required - Another smart pointer to share ownership with.
- **p** (element_type*) - Required - Pointer for aliasing constructor.

### Return Value
None (constructor).

```

--------------------------------

### std::unique_ptr constructors

Source: https://www.cppreference.com/cpp/header/memory

Constructs a unique_ptr object. Various overloads allow creating an empty unique_ptr, wrapping a raw pointer, specifying a custom deleter, moving from another unique_ptr, or constructing from nullptr.

```APIDOC
## Constructors

### Description
Constructs a unique_ptr object. Various overloads allow creating an empty unique_ptr, wrapping a raw pointer, specifying a custom deleter, moving from another unique_ptr, or constructing from nullptr.

### Signatures
- `constexpr unique_ptr() noexcept;`
- `constexpr explicit unique_ptr(type_identity_t<pointer> p) noexcept;`
- `constexpr unique_ptr(type_identity_t<pointer> p, /* see description */ d1) noexcept;`
- `constexpr unique_ptr(type_identity_t<pointer> p, /* see description */ d2) noexcept;`
- `constexpr unique_ptr(unique_ptr&& u) noexcept;`
- `constexpr unique_ptr(nullptr_t) noexcept;`
- `template<class U, class E> constexpr unique_ptr(unique_ptr<U, E>&& u) noexcept;`

For the array specialization:
- `constexpr unique_ptr() noexcept;`
- `template<class U> constexpr explicit unique_ptr(U p) noexcept;`
- `template<class U> constexpr unique_ptr(U p, /* see description */ d) noexcept;`
- `template<class U> constexpr unique_ptr(U p, /* see description */ d) noexcept;`
- `constexpr unique_ptr(unique_ptr&& u) noexcept;`
- `template<class U, class E> constexpr unique_ptr(unique_ptr<U, E>&& u) noexcept;`
- `constexpr unique_ptr(nullptr_t) noexcept;`
```

--------------------------------

### shared_ptr(std::unique_ptr<Y, Deleter>&& r)

Source: https://www.cppreference.com/cpp/memory/shared_ptr/shared_ptr

Constructs a shared_ptr that acquires the ownership of the object managed by the unique_ptr r. After the call, r is empty.

```APIDOC
## shared_ptr(std::unique_ptr<Y, Deleter>&& r)

### Description
Constructs a shared_ptr that acquires the ownership of the object managed by the unique_ptr r. After the call, r is empty.

### Method
Constructor

### Signature
`template< class Y, class Deleter > shared_ptr( std::unique_ptr<Y, Deleter>&& r );`

### Parameters
- **r** (std::unique_ptr<Y, Deleter>&&) - Required - The unique_ptr to move ownership from.

### Response
No return value.
```
