# typescript — everyday types annotations union literal type inference

- Category: Core_TypeScript
- Library ID: /microsoft/typescript
- Source: Context7 MCP

### Inferred union of literal types for generic functions

Source: https://github.com/microsoft/typescript/wiki/Breaking-Changes

Demonstrates generic type parameters constrained by primitive types inferring a union of literal types instead of the base type.

```ts
declare function push<T extends string>(...args: T[]): T;

var x = push("A", "B", "C"); // inferred as "A" | "B" | "C" in TS 2.1, was string in TS 2.0
```

--------------------------------

### Inferring generic union types and intersection constraints in unionTypeInference.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/unionTypeInference.errors.txt

Tests type inference across generic functions with union and intersection arguments, including error diagnostics for incompatible parameter assignments.

```typescript
    declare const b: boolean;
    declare const s: string;
    declare const sn: string | number;
    
    declare function f1<T>(x: T, y: string | T): T;
    
    const a1 = f1(1, 2);  // 1 | 2
    const a2 = f1(1, "hello");  // 1
    const a3 = f1(1, sn);  // number
    const a4 = f1(undefined, "abc");  // undefined
    const a5 = f1("foo", "bar");  // "foo"
    const a6 = f1(true, false);  // boolean
    const a7 = f1("hello", 1);  // Error
                           ~
!!! error TS2345: Argument of type 'number' is not assignable to parameter of type 'string'.
    
    declare function f2<T>(value: [string, T]): T;
    
    var b1 = f2(["string", true]);  // boolean
    
    declare function f3<T>(x: string | false | T): T;
    
    const c1 = f3(5);  // 5
    const c2 = f3(sn);  // number
    const c3 = f3(true);  // true
    const c4 = f3(b);  // true
    const c5 = f3("abc");  // never
    
    declare function f4<T>(x: string & T): T;
    
    const d1 = f4("abc");
    const d2 = f4(s);
    const d3 = f4(42);  // Error
                  ~~
!!! error TS2345: Argument of type '42' is not assignable to parameter of type 'never'.
    
    export interface Foo<T> {
        then<U>(f: (x: T) => U | Foo<U>, g: U): Foo<U>;
    }
    export interface Bar<T> {
        then<S>(f: (x: T) => S | Bar<S>, g: S): Bar<S>;
    }
    
    function qux(p1: Foo<void>, p2: Bar<void>) {
        p1 = p2;
    }
    
    // Repros from #32434
    
    declare function foo<T>(x: T | Promise<T>): void;
    declare let x: false | Promise<true>;
    foo(x);
    
    declare function bar<T>(x: T, y: string | T): T;
    const y = bar(1, 2);
    
    // Repro from #32752
    
    const containsPromises: unique symbol = Symbol();
    
    type DeepPromised<T> =
        { [containsPromises]?: true } &
        { [TKey in keyof T]: T[TKey] | DeepPromised<T[TKey]> | Promise<DeepPromised<T[TKey]>> };
    
    async function fun<T>(deepPromised: DeepPromised<T>) {
        const deepPromisedWithIndexer: DeepPromised<{ [name: string]: {} | null | undefined }> = deepPromised;
        for (const value of Object.values(deepPromisedWithIndexer)) {
            const awaitedValue = await value;
            if (awaitedValue)
                await fun(awaitedValue);
        }
    }
    
    // Repro from #32752
    
    type Deep<T> = { [K in keyof T]: T[K] | Deep<T[K]> };
    
    declare function baz<T>(dp: Deep<T>): T;
    declare let xx: { a: string | undefined };
    
    baz(xx);
```

--------------------------------

### Contextual typing

Source: https://github.com/microsoft/typescript/wiki/reference/Reference-Checker-Inference

Contextual typing looks upward in the tree for a type based on a type
annotation. This is unlike initialiser inference, which looks at a *sibling*
node for a type based on a *value*. For example, in

The parameters `a` and `b` are contextually typed by the type
`Callback`. The checker discovers this by looking at the parent nodes
of `a` and `b` until it finds a type annotation on a variable declaration.

In fact, contextual typing only applies to two kinds of things:
parameters and literals (including JSX literals). But it may find a type in a variety of places.
Here are 3 typical ones:

1. A type annotation on a declaration:

2. The left-hand side of an assignment:

3. An argument in a function call:

The basic mechanism of contextual typing is a search for a type
annotation. Once a type annotation is found, contextual typing walks
down through the *type* by reversing the path it walked up through the
*tree*.

Aside: In example (2), contextual typing gives `'down'` the
*non-widening* type `'down'`; it would otherwise have the type
`string`. That means `['down']` will have the type `'down'[]`, which
is assignable to `steps`. So contextual typing lets programmers avoid
writing `['down' as 'down']` in some cases.

--------------------------------

### Type Inference and Diagnostics for Generic Function Return Types

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/inferFromGenericFunctionReturnTypes3.errors.txt

Tests generic return type inference across array methods, promises, literal types, and union types. Highlights TS2345 and TS2322 errors when passing incompatible argument types or returning incompatible union branch types.

```typescript
    // Repros from #5487
    
    function truePromise(): Promise<true> {
        return Promise.resolve(true);
    }
    
    interface Wrap<T> {
        value: T;
    }
    
    function wrap<T>(value: T): Wrap<T> {
        return { value };
    }
    
    function wrappedFoo(): Wrap<'foo'> {
        return wrap('foo');
    }
    
    function wrapBar(value: 'bar'): Wrap<'bar'> {
        return { value };
    }
    
    function wrappedBar(): Wrap<'bar'> {
        const value = 'bar';
        const inferred = wrapBar(value);
        const literal = wrapBar('bar');
        const value2: string = 'bar';
        const literal2 = wrapBar(value2);  // Error
                                 ~~~~~~
!!! error TS2345: Argument of type 'string' is not assignable to parameter of type '"bar"'.
        return wrap(value);
    }
    
    function wrappedBaz(): Wrap<'baz'> {
        const value: 'baz' = 'baz';
        return wrap(value);
    }
    
    // Repro from #11152
    
    interface FolderContentItem {
        type: 'folder' | 'file';
    }
    
    let a: FolderContentItem[] = [];
    a = [1, 2, 3, 4, 5].map(v => ({ type: 'folder' }));
    
    // Repro from #11312
    
    let arr: Array<[number, number]> = [[1, 2]]
    
    let mappedArr: Array<[number, number]> = arr.map(([x, y]) => {
        return [x, y];
    })
    
    // Repro from #13594
    
    export namespace DiagnosticSeverity {
    	export const Error = 1;
    	export const Warning = 2;
    	export const Information = 3;
    	export const Hint = 4;
    }
    
    export type DiagnosticSeverity = 1 | 2 | 3 | 4;
    
    export interface Diagnostic {
    	severity?: DiagnosticSeverity;
    	code?: number | string;
    	source?: string;
    	message: string;
    }
    
    function bug(): Diagnostic[] {
    	let values: any[] = [];
    	return values.map((value) => {
    		return {
    			severity: DiagnosticSeverity.Error,
    			message: 'message'
    		}
    	});
    }
    
    // Repro from #22870
    
    function objectToMap(obj: any) {
    	return new Map(Object.keys(obj).map(key => [key, obj[key]]));
    };
    
    // Repro from #24352
    
    interface Person {
      phoneNumbers: {
        __typename: 'PhoneNumber';
      }[];
    }
    
    function createPerson(): Person {
      return {
        phoneNumbers: [1].map(() => ({
          __typename: 'PhoneNumber'
        }))
      };
    }
    
    // Repro from #26621
    
    type Box<T> = { value: T };
    declare function box<T>(value: T): Box<T>;
    
    type WinCondition =
        | { type: 'win', player: string }
        | { type: 'draw' };
    
    let zz: Box<WinCondition> = box({ type: 'draw' });
    
    type WinType = 'win' | 'draw';
    
    let yy: Box<WinType> = box('draw');
    
    // Repro from #27074
    
    interface OK<T> {
        kind: "OK";
        value: T;
    }
    export function ok<T>(value: T): OK<T> {
        return {
            kind: "OK",
            value: value
        };
    }
    
    let result: OK<[string, number]> = ok(["hello", 12]);
    
    // Repro from #25889
    
    interface I {
        code: 'mapped',
        name: string,
    }
    
    const a3: I[] = ['a', 'b'].map(name => {
        return {
            code: 'mapped',
            name,
        }
    });
    
    // Repro from https://www.memsql.com/blog/porting-30k-lines-of-code-from-flow-to-typescript/
    	
    type Player = {
        name: string;
        age: number;
        position: "STRIKER" | "GOALKEEPER",
    };
     
    type F = () => Promise<Array<Player>>;
     
    const f1: F = () => {
        return Promise.all([
            {
                name: "David Gomes",
                age: 23,
                position: "GOALKEEPER",
            }, {
                name: "Cristiano Ronaldo",
                age: 33,
                position: "STRIKER",
            }
        ]);
    };
    
    // Breaking change repros from #29478
    
    declare function foldLeft<U>(z: U, f: (acc: U, t: boolean) => U): U;
    let res: boolean = foldLeft(true, (acc, t) => acc && t);  // Error
    
    enum State { A, B }
    type Foo = { state: State }
    declare function bar<T>(f: () => T[]): T[];
    let x: Foo[] = bar(() => !!true ? [{ state: State.A }] : [{ state: State.B }]);  // Error
```

--------------------------------

### Permit Comparison by Annotating Union Literal Type

Source: https://github.com/microsoft/typescript/wiki/Breaking-Changes

Work around the comparison error by explicitly adding the literal type to the parameter annotation.

```ts
enum E {
  A = 0,
  B = 1,
}

// Include -1 in the type, if we're really certain that -1 can come through.
function doSomething(x: E | -1) {
  if (x === -1) {
    // ...
  }
}
```
