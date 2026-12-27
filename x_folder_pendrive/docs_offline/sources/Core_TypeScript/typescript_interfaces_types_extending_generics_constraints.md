# typescript — interfaces types extending generics constraints

- Category: Core_TypeScript
- Library ID: /microsoft/typescript
- Source: Context7 MCP

### Validate generic constraint satisfaction in constraints0.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/constraints0.errors.txt

Shows generic interface C requiring type argument T to extend interface A. Passing type A satisfies the constraint, while passing type B triggers error TS2741 due to missing property 'a'.

```typescript
    interface A {
    	a: number;
    }
    
    interface B {
    	b: string;
    }
    
    interface C<T extends A> {
        x: T;
    }
    
    declare var v1: C<A>; // should work
    declare var v2: C<B>; // should not work
                      ~
!!! error TS2741: Property 'a' is missing in type 'B' but required in type 'A'.
!!! related TS2728 constraints0.ts:2:2: 'a' is declared here.
    
    var y = v1.x.a; // 'a' should be of type 'number'
```

--------------------------------

### Validate generic constraints and type argument arity in generics2.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/generics2.errors.txt

Tests type argument constraint validation and type parameter count checking for generic interface G<T, U extends B>. Demonstrates compiler errors TS2741 when type constraints are not met and TS2314 when insufficient type arguments are supplied.

```typescript
    interface A { a: string; }
    interface B extends A { b: string; }
    interface C extends B { c: string; }
    interface G<T, U extends B> {
        x: T;
        y: U;
    }
    
    
    var v1: {
        x: { a: string; }
        y: { a: string; b: string; c: string };
    }; // Ok
    
    
    var v2: G<{ a: string }, C>;   // Ok, equivalent to G<A, C>
    var v3: G<A, A>;               // Error, A not valid argument for U
                 ~
!!! error TS2741: Property 'b' is missing in type 'A' but required in type 'B'.
!!! related TS2728 generics2.ts:2:25: 'b' is declared here.
    var v4: G<G<A, B>, C>;         // Ok
    var v5: G<any, any>;           // Error, any does not satisfy constraint B
    var v6: G<any>;                // Error, wrong number of arguments
            ~~~~~~
!!! error TS2314: Generic type 'G<T, U>' requires 2 type argument(s).
    var v7: G;                     // Error, no type arguments
            ~
!!! error TS2314: Generic type 'G<T, U>' requires 2 type argument(s).
```

--------------------------------

### Interface extends type parameter and incompatible property errors

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/interfaceExtendsConstrainedTypeParameter.errors.txt

These interfaces trigger TypeScript errors: extending a constrained type parameter (TS2884), extending an unconstrained type parameter (TS2312), and extending an interface with an incompatible property type (TS2430).

```typescript
interface Constrained<T extends object> extends T {}
```

```typescript
interface Unconstrained<T> extends T {}
```

```typescript
interface Base { value: number }
interface Derived extends Base { value: string }
```

--------------------------------

### Validate numeric indexer subtyping and generic constraints

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/subtypingWithNumericIndexer2.errors.txt

Illustrates valid and invalid interface inheritance involving numeric index signatures and generic constraints. Extending interfaces fail when the derived numeric indexer is not assignable to the base indexer type.

```typescript
    // Derived type indexer must be subtype of base type indexer
    
    interface Base { foo: string; }
    interface Derived extends Base { bar: string; }
    interface Derived2 extends Derived { baz: string; }
    
    interface A {
        [x: number]: Derived;
    }
    
    interface B extends A {
              ~
!!! error TS2430: Interface 'B' incorrectly extends interface 'A'.
!!! error TS2430:   'number' index signatures are incompatible.
!!! error TS2430:     Property 'bar' is missing in type 'Base' but required in type 'Derived'.
!!! related TS2728 subtypingWithNumericIndexer2.ts:4:34: 'bar' is declared here.
        [x: number]: Base; // error
    }
    
    interface B2 extends A {
        [x: number]: Derived2; // ok
    }
    
    namespace Generics {
        interface A<T extends Derived> {
            [x: number]: T;
        }
    
        interface B extends A<Base> {
                              ~~~~
!!! error TS2741: Property 'bar' is missing in type 'Base' but required in type 'Derived'.
!!! related TS2728 subtypingWithNumericIndexer2.ts:4:34: 'bar' is declared here.
            [x: number]: Derived; // error
        }
    
        interface B2 extends A<Derived> {
            [x: number]: Derived2; // ok
        }
    
        interface B3<T extends Derived> extends A<T> {
                  ~~
!!! error TS2430: Interface 'B3<T>' incorrectly extends interface 'A<T>'.
!!! error TS2430:   'number' index signatures are incompatible.
!!! error TS2430:     Type 'Base' is not assignable to type 'T'.
!!! error TS2430:       'T' could be instantiated with an arbitrary type which could be unrelated to 'Base'.
            [x: number]: Base; // error
        }
    
        interface B4<T extends Derived> extends A<T> {
                  ~~
!!! error TS2430: Interface 'B4<T>' incorrectly extends interface 'A<T>'.
!!! error TS2430:   'number' index signatures are incompatible.
!!! error TS2430:     Type 'Derived' is not assignable to type 'T'.
!!! error TS2430:       'Derived' is assignable to the constraint of type 'T', but 'T' could be instantiated with a different subtype of constraint 'Derived'.
            [x: number]: Derived; // error
        }
    
        interface B5<T extends Derived2> extends A<T> {
                  ~~
!!! error TS2430: Interface 'B5<T>' incorrectly extends interface 'A<T>'.
!!! error TS2430:   'number' index signatures are incompatible.
!!! error TS2430:     Type 'Derived2' is not assignable to type 'T'.
!!! error TS2430:       'Derived2' is assignable to the constraint of type 'T', but 'T' could be instantiated with a different subtype of constraint 'Derived2'.
            [x: number]: Derived2; // error
        }
    }
```

--------------------------------

### Constrain Type Parameter with Another Type Parameter in TypeScript

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/typeParameterAsTypeParameterConstraint.errors.txt

Tests generic constraints where one type parameter extends another, or extends an object type property using the type parameter. Note that TS2454 errors are raised when unassigned variables are passed as arguments.

```typescript
    // using a type parameter as a constraint for a type parameter is valid
    // no errors expected except illegal constraints
    
    function foo<T, U extends T>(x: T, y: U): U { return y; }
    
    var r = foo(1, 2);
    var r = foo({}, 1);
    
    interface A {
        foo: string;
    }
    interface B extends A {
        bar: number;
    }
    var a: A;
    var b: B;
    
    var r2 = foo(a, b);
                 ~
!!! error TS2454: Variable 'a' is used before being assigned.
                    ~
!!! error TS2454: Variable 'b' is used before being assigned.
    var r3 = foo({ x: 1 }, { x: 2, y: 3 });
    
    function foo2<T, U extends { length: T }>(x: T, y: U) { return y; }
    foo2(1, '');
    foo2({}, { length: 2 }); 
    foo2(1, { width: 3, length: 2 }); 
    foo2(1, []);
    foo2(1, ['']);
```
