# zig — allocators comptime error union struct std

- Category: IDE_Languages_Build_Protocols
- Library ID: /ziglang/zig
- Source: Context7 MCP

### std.mem.Allocator — runtime-known dispatch via *const fn function pointers in a vtable

Source: https://github.com/ziglang/zig/blob/master/lib/std/mem/Allocator.zig

In contrast to comptime generics, when the concrete implementation is only known at runtime (e.g. which allocator is in use), Zig stores *const fn function pointers in a VTable struct and calls through them. Allocator carries a vtable pointer plus a type-erased userdata pointer, so the same data structure can dispatch to different function bodies selected at runtime.

```zig
ptr: *anyopaque,
vtable: *const VTable,

pub const VTable = struct {
    // ...
    alloc: *const fn (*anyopaque, len: usize, alignment: Alignment, ret_addr: usize) ?[*]u8,
    // ...
    free: *const fn (*anyopaque, memory: []u8, alignment: Alignment, ret_addr: usize) void,
};
```

--------------------------------

### array_list.Aligned — the comptime function body that constructs the generic ArrayList struct type

Source: https://github.com/ziglang/zig/blob/master/lib/std/array_list.zig

This is the function body behind ArrayList: with T and alignment both comptime-known, it returns an anonymous struct type containing items/capacity/etc. The comptime logic even normalizes alignment (recursing to the default when the requested alignment equals @alignOf(T)). This is exactly Zig's 'function body builds a type at comptime' mechanism for generic data structures.

```zig
pub fn Aligned(comptime T: type, comptime alignment: ?mem.Alignment) type {
    if (alignment) |a| {
        if (a.toByteUnits() == @alignOf(T)) {
            return Aligned(T, null);
        }
    }
    return struct {
        const Self = @This();
        // ...
        items: Slice,
        // ...
        capacity: usize,
```

--------------------------------

### std.ArrayList declaration

Source: https://github.com/ziglang/zig/blob/master/lib/std/std.zig

In Zig 0.15, ArrayList is not a struct but a comptime function that returns a type: std.ArrayList(T) is an alias for array_list.Aligned(T, null), the managed struct that owns its memory with an Allocator. The doc comment shows init with `empty`/`initCapacity` and cleanup with `deinit` or `toOwnedSlice`.

```zig
/// A contiguous, growable list of items in memory. This is a wrapper around a
/// slice of `T` values.
///
/// The same allocator must be used throughout its entire lifetime. Initialize
/// directly with `empty` or `initCapacity`, and deinitialize with `deinit` or
/// `toOwnedSlice`.
pub fn ArrayList(comptime T: type) type {
    return array_list.Aligned(T, null);
}
```

--------------------------------

### Parsed(T) and Parsed.deinit

Source: https://github.com/ziglang/zig/blob/master/lib/std/json/static.zig

`parseFromSlice` returns a `std.json.Parsed(T)`, which owns an arena allocator. Its `deinit` method frees all allocations made during parsing and destroys the arena; callers typically use `defer parsed.deinit()`.

```zig
pub fn Parsed(comptime T: type) type {
    return struct {
        arena: *ArenaAllocator,
        value: T,

        pub fn deinit(self: @This()) void {
            const allocator = self.arena.child_allocator;
            self.arena.deinit();
            allocator.destroy(self.arena);
        }
    };
}
```

--------------------------------

### Errors

Source: https://github.com/ziglang/zig/blob/master/lib/docs/index.html

anyerror means the error set is known only at runtime.
