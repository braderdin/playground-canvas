# zod — z.object z.string safeParse refine infer typescript schema

- Category: Modern_Web_JS_Runners
- Library ID: /colinhacks/zod
- Source: Context7 MCP

### Define an object schema with z.object

Source: https://github.com/colinhacks/zod/blob/main/packages/docs/content/api.mdx

All properties are required by default. Use z.infer to extract the TypeScript type.

```ts
  // all properties are required by default
  const Person = z.object({
    name: z.string(),
    age: z.number(),
  });

  type Person = z.infer<typeof Person>;
  // => { name: string; age: number; }
  
```

--------------------------------

### Infer a static type from a Zod schema with z.infer

Source: https://github.com/colinhacks/zod/blob/main/packages/docs/content/basics.mdx

Use z.infer<typeof Schema> to extract the inferred TypeScript type from a schema definition and apply it to your own variables.

```ts
const Player = z.object({ 
  username: z.string(),
  xp: z.number()
});

// extract the inferred type
type Player = z.infer<typeof Player>;

// use it in your code
const player: Player = { username: "billie", xp: 100 };
```

--------------------------------

### Object with optional field, keyof enum, inferred type, and safeParse

Source: https://github.com/colinhacks/zod/blob/main/packages/zod/src/v4/mini/tests/object.test.ts

Defines an object schema whose `email` field is optional via `z.optional(z.string())`, derives an enum schema from its keys with `z.keyof`, extracts the static type with `z.infer<>`, and checks values with `z.safeParse` — demonstrating object shape, optional, enum, infer, and safeParse together.

```typescript
const userSchema = z.object({
  name: z.string(),
  age: z.number(),
  email: z.optional(z.string()),
});

test("z.keyof", () => {
  // z.keyof returns an enum schema of the keys of an object schema
  const userKeysSchema = z.keyof(userSchema);
  type UserKeys = z.infer<typeof userKeysSchema>;
  expectTypeOf<UserKeys>().toEqualTypeOf<"name" | "age" | "email">();
  expect(userKeysSchema).toBeDefined();
  expect(userKeysSchema._zod.def.type).toBe("enum");
  expect(userKeysSchema._zod.def.entries).toEqual({
    name: "name",
    age: "age",
    email: "email",
  });
  expect(z.safeParse(userKeysSchema, "name").success).toBe(true);
  expect(z.safeParse(userKeysSchema, "age").success).toBe(true);
  expect(z.safeParse(userKeysSchema, "email").success).toBe(true);
  expect(z.safeParse(userKeysSchema, "isAdmin").success).toBe(false);
});
```

--------------------------------

### Inferring types

Source: https://github.com/colinhacks/zod/blob/main/packages/docs/content/basics.mdx

Zod infers a static type from your schema definitions. You can extract this type with the `z.infer<>` utility and use it however you like.

--------------------------------

### .refine() and .transform() on any ZodType

Source: https://github.com/colinhacks/zod/blob/main/packages/zod/src/v4/classic/schemas.ts

The ZodType interface declares refine() and transform() on every schema (including z.number() and z.string()), so z.number().refine(Number.isSafeInteger) is valid and .transform() is available for chaining in v4. The implementation of refine (method) delegates to the standalone refine() function via this.check(refine(check, params)).

```typescript
  // refinements
  refine<Ch extends (arg: core.output<this>) => unknown | Promise<unknown>>(
    check: Ch,
    params?: string | core.$ZodCustomParams
  ): Ch extends (arg: any) => arg is infer R ? this & ZodType<R, core.input<this>> : this;
  // ...
  transform<NewOut>(
    transform: (arg: core.output<this>, ctx: core.$RefinementCtx<core.output<this>>) => NewOut | Promise<NewOut>
  ): ZodPipe<this, ZodTransform<Awaited<NewOut>, core.output<this>>>;
```
