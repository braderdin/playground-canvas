# cppreference — stl vector unordered_map unique_ptr shared_ptr raii cpp20

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /websites/cppreference
- Source: Context7 MCP

### std::unique_ptr usage example

Source: https://www.cppreference.com/cpp/memory/unique_ptr

Demonstrates unique ownership, runtime polymorphism, custom deleters, array form, and linked list with std::unique_ptr. Includes helper classes B and D, pass_through function, custom deleter close_file, and List struct. The output shows expected behavior including destructor calls and exception safety.

```cpp
#include <cassert>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <locale>
#include <memory>
#include <stdexcept>

// helper class for runtime polymorphism demo below
struct B
{
    virtual ~B() = default;
    
    virtual void bar() { std::cout << "B::bar\n"; }
};

struct D : B
{
    D() { std::cout << "D::D\n"; }
    ~D() { std::cout << "D::~D\n"; }
    
    void bar() override { std::cout << "D::bar\n"; }
};

// a function consuming a unique_ptr can take it by value or by rvalue reference
std::unique_ptr<D> pass_through(std::unique_ptr<D> p)
{
    p->bar();
    return p;
}

// helper function for the custom deleter demo below
void close_file(std::FILE* fp)
{
    std::fclose(fp);
}

// unique_ptr-based linked list demo
struct List
{
    struct Node
    {
        int data;
        std::unique_ptr<Node> next;
    };
    
    std::unique_ptr<Node> head;
    
    ~List()
    {
        // destroy list nodes sequentially in a loop, the default destructor
        // would have invoked its “next”'s destructor recursively, which would
        // cause stack overflow for sufficiently large lists.
        while (head)
        {
            auto next = std::move(head->next);
            head = std::move(next);
        }
    }
    
    void push(int data)
    {
        head = std::unique_ptr<Node>(new Node{data, std::move(head)});
    }
};

int main()
{
    std::cout << "1) Unique ownership semantics demo\n";
    {
        // Create a (uniquely owned) resource
        std::unique_ptr<D> p = std::make_unique<D>();
        
        // Transfer ownership to “pass_through”,
        // which in turn transfers ownership back through the return value
        std::unique_ptr<D> q = pass_through(std::move(p));
        
        // “p” is now in a moved-from 'empty' state, equal to nullptr
        assert(!p);
    }
    
    std::cout << "\n" "2) Runtime polymorphism demo\n";
    {
        // Create a derived resource and point to it via base type
        std::unique_ptr<B> p = std::make_unique<D>();

        // Dynamic dispatch works as expected
        p->bar();
    }
    
    std::cout << "\n" "3) Custom deleter demo\n";
    std::ofstream("demo.txt") << 'x'; // prepare the file to read
    {
        using unique_file_t = std::unique_ptr<std::FILE, decltype(&close_file)>;
        unique_file_t fp(std::fopen("demo.txt", "r"), &close_file);
        if (fp)
            std::cout << char(std::fgetc(fp.get())) << '\n';
    } // “close_file()” called here (if “fp” is not null)
    
    std::cout << "\n" "4) Custom lambda expression deleter and exception safety demo\n";
    try
    {
        std::unique_ptr<D, void(*)(D*)> p(new D, [](D* ptr)
        {
            std::cout << "destroying from a custom deleter...\n";
            delete ptr;
        });
        
        throw std::runtime_error(""); // “p” would leak here if it were a plain pointer
    }
    catch (const std::exception&)
    {
        std::cout << "Caught exception\n";
    }
    
    std::cout << "\n" "5) Array form of unique_ptr demo\n";
    {
        std::unique_ptr<D[]> p(new D[3]);
    } // “D::~D()” is called 3 times
    
    std::cout << "\n" "6) Linked list demo\n";
    {
        List wall;
        const int enough{1'000'000};
        for (int beer = 0; beer != enough; ++beer)
            wall.push(beer);
        
        std::cout.imbue(std::locale("en_US.UTF-8"));
        std::cout << enough << " bottles of beer on the wall...\n";
    } // destroys all the beers
}
```

```text
1) Unique ownership semantics demo
D::D
D::bar
D::~D

2) Runtime polymorphism demo
D::D
D::bar
D::~D

3) Custom deleter demo
x

4) Custom lambda-expression deleter and exception safety demo
D::D
destroying from a custom deleter...
D::~D
Caught exception

5) Array form of unique_ptr demo
D::D
D::D
D::D
D::~D
D::~D
D::~D

6) Linked list demo
1,000,000 bottles of beer on the wall...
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

### Mutex lock/unlock vs RAII lock_guard

Source: https://www.cppreference.com/cpp/language/raii

Shows a non-RAII mutex usage that can leave the mutex locked on exceptions or early returns, and the RAII alternative using std::lock_guard that guarantees release.

```cpp
std::mutex m;

void bad() 
{
    m.lock();             // acquire the mutex
    f();                  // if f() throws an exception, the mutex is never released
    if (!everything_ok())
        return;           // early return, the mutex is never released
    m.unlock();           // if bad() reaches this statement, the mutex is released
}

void good()
{
    std::lock_guard<std::mutex> lk(m); // RAII class: mutex acquisition is initialization
    f();                               // if f() throws an exception, the mutex is released
    if (!everything_ok())
        return;                        // early return, the mutex is released
}                                      // if good() returns normally, the mutex is released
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
