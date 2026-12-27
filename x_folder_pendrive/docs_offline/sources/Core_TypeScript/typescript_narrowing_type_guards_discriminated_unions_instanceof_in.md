# typescript — narrowing type guards discriminated unions instanceof in

- Category: Core_TypeScript
- Library ID: /microsoft/typescript
- Source: Context7 MCP

### Narrow union types using instanceof

Source: https://github.com/microsoft/typescript/wiki/reference/Reference-Checker-Widening-Narrowing

Standard narrowing rules apply when an instanceof check discriminates a union type. Inside the if block x is narrowed to C, and in the else block x is narrowed to string.

```typescript
class C { c: any }
function f(x: C | string) {
  if (x instanceof C) {
    // x is C here
  }
  else {
    // x is string here
  }
}
```

--------------------------------

### TypeScript 2.7 > `in` expressions are treated as type guards

Source: https://github.com/microsoft/typescript/wiki/Breaking-Changes

For a `n in x` expression, where `n` is a string literal or string literal type and `x` is a union type, the "true" branch narrows to types which have an optional or required property `n`, and the "false" branch narrows to types which have an optional or missing property `n`. This may result in cases where the type of a variable is narrowed to `never` in the false branch if the type is declared to always have the the property `n`.

--------------------------------

### Narrow types with instanceof in TypeScript (controlFlowInstanceof.ts)

Source: https://github.com/microsoft/typescript/blob/main/tsc/testdata/baselines/reference/compiler/controlFlowInstanceof.errors.txt

Tests type narrowing with instanceof on union types, class hierarchies, and generic instances such as Set and Promise. Demonstrates narrowing to subtypes, intersections, or never in unreachable branches.

```typescript
    // Repros from #10167
    
    function f1(s: Set<string> | Set<number>) {
        s = new Set<number>();
        s;  // Set<number>
        if (s instanceof Set) {
            s;  // Set<number>
        }
        s;  // Set<number>
        s.add(42);
    }
    
    function f2(s: Set<string> | Set<number>) {
        s = new Set<number>();
        s;  // Set<number>
        if (s instanceof Promise) {
            s;  // Set<number> & Promise<any>
        }
        s;  // Set<number>
        s.add(42);
    }
    
    function f3(s: Set<string> | Set<number>) {
        s;  // Set<string> | Set<number>
        if (s instanceof Set) {
            s;  // Set<string> | Set<number>
        }
        else {
            s;  // never
        }
    }
    
    function f4(s: Set<string> | Set<number>) {
        s = new Set<number>();
        s;  // Set<number>
        if (s instanceof Set) {
            s;  // Set<number>
        }
        else {
            s;  // never
        }
    }
    
    // More tests
    
    class A { a: string = "" }
    class B extends A { b: string = "" }
    class C extends A { c: string = "" }
    
    function foo(x: A | undefined) {
        x;  // A | undefined
        if (x instanceof B || x instanceof C) {
            x;  // B | C
        }
        x;  // A | undefined
        if (x instanceof B && x instanceof C) {
            x;  // B & C
        }
        x;  // A | undefined
        if (!x)
            return;
        }
        x;  // A
        if (x instanceof B) {
            x;  // B
            if (x instanceof C) {
                x;  // B & C
            }
            else {
                x;  // B
            }
            x;  // B
        }
        else {
            x;  // A
        }
        x;  // A
    }
    
    // X is neither assignable to Y nor a subtype of Y
    // Y is assignable to X, but not a subtype of X
    
    interface X {
        x?: string
    }
    
    class Y {
        y: string = "";
    }
    
    function goo(x: X) {
        x;
        if (x instanceof Y) {
            x.y;
        }
        x;
    }
    
    // Repro from #27282
    
    declare const x: (() => void)|null;
    declare const ctor: Function;
    
    if (x instanceof ctor) {
        x();
    }
    
    // Repro from #27550 (based on uglify code)
```

--------------------------------

### Narrowing types with `in` operator type guards

Source: https://github.com/microsoft/typescript/wiki/Breaking-Changes

The `in` expression narrows union types in the true branch to matching properties and narrows to `never` in the false branch if the property is guaranteed.

```ts
var x: { foo: number };

if ("foo" in x) {
    x; // { foo: number }
}
else {
    x; // never
}
```

--------------------------------

### In-operator narrowing of union types (including members with optional properties)

Source: https://github.com/microsoft/typescript/blob/main/tsc/internal/checker/flow.go

This is the checker's implementation of narrowing with the `in` operator. `narrowTypeByInKeyword` filters a union type to the constituents where the property is present (`assumeTrue`) or absent, and `isTypePresencePossible` decides whether a property can be present in a constituent: a property declared as optional (`SymbolFlagsOptional`) or partial (`CheckFlagsPartial`) counts as possibly present, so optional-field members survive `in` narrowing and are removed only when the check is negated. This is the core logic that makes `'prop' in obj` narrow unions whose members have optional fields.

```go
func (c *Checker) narrowTypeByInKeyword(f *FlowState, t *Type, nameType *Type, assumeTrue bool) *Type {
	name := getPropertyNameFromType(nameType)
	isKnownProperty := someType(t, func(t *Type) bool {
		return c.isTypePresencePossible(t, name, true /*assumeTrue*/)
	})
	if isKnownProperty {
		// If the check is for a known property (i.e. a property declared in some constituent of
		// the target type), we filter the target type by presence of absence of the property.
		return c.filterType(t, func(t *Type) bool {
			return c.isTypePresencePossible(t, name, assumeTrue)
		})
	}
	if assumeTrue {
		// If the check is for an unknown property, we intersect the target type with `Record<X, unknown>`,
		// where X is the name of the property.
		recordSymbol := c.getGlobalRecordSymbol()
		if recordSymbol != nil {
			return c.getIntersectionType([]*Type{t, c.getTypeAliasInstantiation(recordSymbol, []*Type{nameType, c.unknownType}, nil)})
		}
	}
	return t
}

func (c *Checker) isTypePresencePossible(t *Type, propName string, assumeTrue bool) bool {
	prop := c.getPropertyOfType(t, propName)
	if prop != nil {
		return prop.Flags()&ast.SymbolFlagsOptional != 0 || prop.CheckFlags()&ast.CheckFlagsPartial != 0 || assumeTrue
	}
	return c.getApplicableIndexInfoForName(t, propName) != nil || !assumeTrue
}
```
