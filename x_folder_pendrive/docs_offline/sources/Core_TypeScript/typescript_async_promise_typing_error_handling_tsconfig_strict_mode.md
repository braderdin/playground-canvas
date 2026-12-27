# typescript — async promise typing error handling tsconfig strict mode

- Category: Core_TypeScript
- Library ID: /microsoft/typescript
- Source: Context7 MCP

### Validate return type and await constraints for async functions in ES6

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/asyncFunctionDeclaration15_es6.errors.txt

Async function return types must evaluate to the global Promise<T> type rather than arbitrary objects, primitives, or custom thenables. Returning or awaiting a non-promise type with a callable 'then' member triggers TS1058 and TS1320 errors.

```typescript
    declare class Thenable { then(): void; }
    declare let a: any;
    declare let obj: { then: string; };
    declare let thenable: Thenable;
    async function fn1() { } // valid: Promise<void>
    async function fn2(): { } { } // error
                          ~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<{}>'?
                          ~~~
!!! error TS2355: A function whose declared type is neither 'undefined', 'void', nor 'any' must return a value.
    async function fn3(): any { } // error
                          ~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<any>'?
    async function fn4(): number { } // error
                          ~~~~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<number>'?
                          ~~~~~~
!!! error TS2355: A function whose declared type is neither 'undefined', 'void', nor 'any' must return a value.
    async function fn5(): PromiseLike<void> { } // error
                          ~~~~~~~~~~~~~~~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<void>'?
    async function fn6(): Thenable { } // error
                          ~~~~~~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<void>'?
    async function fn7() { return; } // valid: Promise<void>
    async function fn8() { return 1; } // valid: Promise<number>
    async function fn9() { return null; } // valid: Promise<any>
    async function fn10() { return undefined; } // valid: Promise<any>
    async function fn11() { return a; } // valid: Promise<any>
    async function fn12() { return obj; } // valid: Promise<{ then: string; }>
    async function fn13() { return thenable; } // error
                   ~~~~
!!! error TS1058: The return type of an async function must either be a valid promise or must not contain a callable 'then' member.
    async function fn14() { await 1; } // valid: Promise<void>
    async function fn15() { await null; } // valid: Promise<void>
    async function fn16() { await undefined; } // valid: Promise<void>
    async function fn17() { await a; } // valid: Promise<void>
    async function fn18() { await obj; } // valid: Promise<void>
    async function fn19() { await thenable; } // error
                            ~~~~~~~~~~~~~~
!!! error TS1320: Type of 'await' operand must either be a valid promise or must not contain a callable 'then' member.
```

--------------------------------

### Async method returning imported Promise subclass across task.ts and test.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/conformance/asyncImportedPromise_es6.errors.txt

Demonstrates TS1064 and TS2322 errors when an async method specifies a custom Promise subclass instead of the global Promise<T> type. In ES6 target mode, the compiler rejects custom Promise subtypes as async return types and checks generic return values.

```typescript
    export class Task<T> extends Promise<T> { }
    
```

```typescript
    import { Task } from "./task";
    class Test {
        async example<T>(): Task<T> { return; }
                            ~~~~~~~
!!! error TS1064: The return type of an async function or method must be the global Promise<T> type. Did you mean to write 'Promise<T>'?
                                      ~~~~~~
!!! error TS2322: Type 'undefined' is not assignable to type 'T'.
!!! error TS2322:   'T' could be instantiated with an arbitrary type which could be unrelated to 'undefined'.
    }
```

--------------------------------

### Enable strictNullChecks in tsconfig.json and trigger TS2322 in foo.ts

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/tsconfigSimpleTest.errors.txt

Configures strictNullChecks in tsconfig.json and triggers error TS2322 in foo.ts when attempting to assign undefined to a string variable.

```json
    {
        "compilerOptions": {
            "target": "es2020",
            "strictNullChecks": true
        }
    }
```

```typescript
    export {};
    const x: string = undefined;
          ~
!!! error TS2322: Type 'undefined' is not assignable to type 'string'.
```

--------------------------------

### ES2022 Error `cause` option for preserving the original error (lib.es2022.error.d.ts)

Source: https://github.com/microsoft/typescript/blob/main/tsc/internal/bundled/libs/lib.es2022.error.d.ts

The current standard-library mechanism for preserving error properties when wrapping/rethrowing: ErrorOptions gains `cause?: unknown` (also exposed as Error.cause) and the ErrorConstructor accepts `new (message?, options?: ErrorOptions)`, enabling `new Error(msg, { cause: originalError })` so the underlying error (e.g. one rejected from an async call) is preserved and reportable.

```typescript
/// <reference lib="es2021.promise" />

interface ErrorOptions {
    cause?: unknown;
}

interface Error {
    cause?: unknown;
}

interface ErrorConstructor {
    new (message?: string, options?: ErrorOptions): Error;
    (message?: string, options?: ErrorOptions): Error;
}
```

--------------------------------

### New default: strict is enabled by default

Source: https://github.com/microsoft/typescript/blob/main/tools/scripts/tsc/options.ts

In the TypeScript 7 options model, the 'strict' option's defaultValueDescription is true, meaning all strict type-checking options are on by default (the generated tsconfig schema and --help use this default). Note the options model's target entry similarly defaults to core.ScriptTargetLatestStandard.

```typescript
        {
            name: "strict",
            type: "Tristate",
            declaration: {
                group: "optionsForCompiler",
                // Individual strict flags determine semantic diagnostics. Store strict in build info so their effective values can be recovered.
                affectsBuildInfo: true,
                showInSimplifiedHelpView: true,
                category: diagnostic("Type Checking"),
                description: diagnostic("Enable all strict type-checking options."),
                defaultValueDescription: true,
            },
        },
```
