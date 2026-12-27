# typescript — utility types partial required pick omit record readonly

- Category: Core_TypeScript
- Library ID: /microsoft/typescript
- Source: Context7 MCP

### Generic utility types shipped with the type system

Source: https://github.com/microsoft/typescript/blob/main/tsc/internal/bundled/libs/lib.es5.d.ts

The canonical definitions of TypeScript's built-in generic utility types (Partial, Required, Readonly, Pick, Record, Exclude, Extract, Omit, NonNullable, Parameters, ConstructorParameters, ReturnType, InstanceType, and the string case-transform types) from the bundled standard library. These directly show how the type system implements utility types using generics, mapped types, conditional types, and infer.

```typescript
/**
 * Make all properties in T optional
 */
type Partial<T> = {
    [P in keyof T]?: T[P];
};

/**
 * Make all properties in T required
 */
type Required<T> = {
    [P in keyof T]-?: T[P];
};

/**
 * Make all properties in T readonly
 */
type Readonly<T> = {
    readonly [P in keyof T]: T[P];
};

/**
 * From T, pick a set of properties whose keys are in the union K
 */
type Pick<T, K extends keyof T> = {
    [P in K]: T[P];
};

/**
 * Construct a type with a set of properties K of type T
 */
type Record<K extends keyof any, T> = {
    [P in K]: T;
};

/**
 * Exclude from T those types that are assignable to U
 */
type Exclude<T, U> = T extends U ? never : T;

/**
 * Extract from T those types that are assignable to U
 */
type Extract<T, U> = T extends U ? T : never;

/**
 * Construct a type with the properties of T except for those in type K.
 */
type Omit<T, K extends keyof any> = Pick<T, Exclude<keyof T, K>>;

/**
 * Exclude null and undefined from T
 */
type NonNullable<T> = T & {};

/**
 * Obtain the parameters of a function type in a tuple
 */
type Parameters<T extends (...args: any) => any> = T extends (...args: infer P) => any ? P : never;

/**
 * Obtain the parameters of a constructor function type in a tuple
 */
type ConstructorParameters<T extends abstract new (...args: any) => any> = T extends abstract new (...args: infer P) => any ? P : never;

/**
 * Obtain the return type of a function type
 */
type ReturnType<T extends (...args: any) => any> = T extends (...args: any) => infer R ? R : any;

/**
 * Obtain the return type of a constructor function type
 */
type InstanceType<T extends abstract new (...args: any) => any> = T extends abstract new (...args: any) => infer R ? R : any;

/**
 * Convert string literal type to uppercase
 */
type Uppercase<S extends string> = intrinsic;

/**
 * Convert string literal type to lowercase
 */
type Lowercase<S extends string> = intrinsic;

/**
 * Convert first character of string literal type to uppercase
 */
type Capitalize<S extends string> = intrinsic;

/**
 * Convert first character of string literal type to lowercase
 */
type Uncapitalize<S extends string> = intrinsic;
```

--------------------------------

### Pick and Partial standard definitions (optional/readonly property modifiers)

Source: https://github.com/microsoft/typescript/blob/main/tsc/internal/bundled/libs/lib.es5.d.ts

The canonical lib.es5.d.ts definitions of the Partial, Required, Readonly, and Pick utility types. Partial makes every property optional via `[P in keyof T]?: T[P]` (with `-?` removing optionality in Required and `readonly` added in Readonly), while Pick selects a subset of keys K while preserving the source property modifiers. This is the source-level answer for how Pick/Partial express optional fields.

```typescript
/**
 * Make all properties in T optional
 */
type Partial<T> = {
    [P in keyof T]?: T[P];
};

/**
 * Make all properties in T required
 */
type Required<T> = {
    [P in keyof T]-?: T[P];
};

/**
 * Make all properties in T readonly
 */
type Readonly<T> = {
    readonly [P in keyof T]: T[P];
};

/**
 * From T, pick a set of properties whose keys are in the union K
 */
type Pick<T, K extends keyof T> = {
    [P in K]: T[P];
};
```

--------------------------------

### Utility type definitions: homomorphic mapped types and Omit

Source: https://github.com/microsoft/typescript/blob/main/tsc/internal/bundled/libs/lib.es5.d.ts

The built-in definitions in lib.es5.d.ts. Partial, Required, Readonly and Pick are homomorphic mapped types written with `[P in keyof T]` (so they preserve modifiers and array/tuple structure), and Omit is defined on top of them as Pick<T, Exclude<keyof T, K>>, which is why it combines with intersection types (keyof distributes) and with the homomorphic mapped-type machinery.

```typescript
/**
 * Make all properties in T optional
 */
type Partial<T> = {
    [P in keyof T]?: T[P];
};

/**
 * Make all properties in T required
 */
type Required<T> = {
    [P in keyof T]-?: T[P];
};

/**
 * Make all properties in T readonly
 */
type Readonly<T> = {
    readonly [P in keyof T]: T[P];
};

/**
 * From T, pick a set of properties whose keys are in the union K
 */
type Pick<T, K extends keyof T> = {
    [P in K]: T[P];
};

/**
 * Construct a type with a set of properties K of type T
 */
type Record<K extends keyof any, T> = {
    [P in K]: T;
};

/**
 * Exclude from T those types that are assignable to U
 */
type Exclude<T, U> = T extends U ? never : T;

/**
 * Extract from T those types that are assignable to U
 */
type Extract<T, U> = T extends U ? T : never;

/**
 * Construct a type with the properties of T except for those in type K.
 */
type Omit<T, K extends keyof any> = Pick<T, Exclude<keyof T, K>>;
```

--------------------------------

### Declare mapped type modifier variants and test type assignability in mappedTypes6.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/mappedTypes6.errors.txt

Demonstrates variations of mapped types with standard, optional, and readonly modifier combinations, followed by assignability testing with Required<T> and Partial<T>.

```typescript
    type T00<T> = { [P in keyof T]: T[P] };
    type T01<T> = { [P in keyof T]?: T[P] };
    type T02<T> = { [P in keyof T]+?: T[P] };
    type T03<T> = { [P in keyof T]-?: T[P] };
    
    type T04<T> = { readonly [P in keyof T]: T[P] };
    type T05<T> = { readonly [P in keyof T]?: T[P] };
    type T06<T> = { readonly [P in keyof T]+?: T[P] };
    type T07<T> = { readonly [P in keyof T]-?: T[P] };
    
    type T08<T> = { +readonly [P in keyof T]: T[P] };
    type T09<T> = { +readonly [P in keyof T]?: T[P] };
    type T10<T> = { +readonly [P in keyof T]+?: T[P] };
    type T11<T> = { +readonly [P in keyof T]-?: T[P] };
    
    type T12<T> = { -readonly [P in keyof T]: T[P] };
    type T13<T> = { -readonly [P in keyof T]?: T[P] };
    type T14<T> = { -readonly [P in keyof T]+?: T[P] };
    type T15<T> = { -readonly [P in keyof T]-?: T[P] };
    
    function f1<T>(x: Required<T>, y: T, z: Partial<T>) {
        x = x;
        x = y;  // Error
        ~
```

--------------------------------

### Partial/Readonly/Required mapped types over tuples and arrays under strict compilation, with inference through them

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/tests/cases/conformance/types/mapped/mappedTypesArraysTuples.ts

Conformance test (`// @strict: true`) showing what homomorphic mapped types (Partial, Required, Readonly, and user-defined equivalents such as Boxified, which has the same shape as Pick) produce when applied to tuple/array types with optional, variadic, and readonly elements — e.g. `Partial<[number, string?, ...boolean[]]>`, `Partial<Readonly<string[]>>`, `Readonly<[number, number]>` — and how the original typed tuple is inferred back through such mapped types (`unboxify`, `nonpartial`).

```typescript
// @target: es2015
// @strict: true
// @declaration: true

type Box<T> = { value: T };
type Boxified<T> = { [P in keyof T]: Box<T[P]> };

type T00 = Boxified<[number, string?, ...boolean[]]>;
type T01 = Partial<[number, string?, ...boolean[]]>;
type T02 = Required<[number, string?, ...boolean[]]>;

type T10 = Boxified<string[]>;
type T11 = Partial<string[]>;
type T12 = Required<string[]>;
type T13 = Boxified<ReadonlyArray<string>>;
type T14 = Partial<ReadonlyArray<string>>;
type T15 = Required<ReadonlyArray<string>>;

type T20 = Boxified<(string | undefined)[]>;
type T21 = Partial<(string | undefined)[]>;
type T22 = Required<(string | undefined)[]>;
type T23 = Boxified<ReadonlyArray<string | undefined>>;
type T24 = Partial<ReadonlyArray<string | undefined>>;
type T25 = Required<ReadonlyArray<string | undefined>>;

type T30 = Boxified<Partial<string[]>>;
type T31 = Partial<Boxified<string[]>>;

type A = { a: string };
type B = { b: string };

type T40 = Boxified<A | A[] | ReadonlyArray<A> | [A, B] | string | string[]>;

type ReadWrite<T> = { -readonly [P in keyof T] : T[P] };

type T50 = Readonly<string[]>;
type T51 = Readonly<[number, number]>;
type T52 = Partial<Readonly<string[]>>;
type T53 = Readonly<Partial<string[]>>;
type T54 = ReadWrite<Required<T53>>;
// ...
declare function nonpartial<T>(x: Partial<T>): T;

declare let x20: [number | undefined, string?, ...boolean[]];
let y20 = nonpartial(x20);

declare let x21: (number | undefined)[];
let y21 = nonpartial(x21);

declare let x22: { a: number | undefined, b?: string[] };
let y22 = nonpartial(x22);
```
