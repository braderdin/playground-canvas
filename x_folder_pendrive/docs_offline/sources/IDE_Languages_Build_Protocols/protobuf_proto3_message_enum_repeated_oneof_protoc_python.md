# protobuf — proto3 message enum repeated oneof protoc python

- Category: IDE_Languages_Build_Protocols
- Library ID: /protobufjs/protobuf.js
- Source: Context7 MCP

### Proto schema with oneof

Source: https://github.com/protobufjs/protobuf.js/blob/master/README.md

Defines a Profile message with a oneof field named contact that can be either email or phone. This schema is used to demonstrate TypeScript type narrowing.

```proto
message Profile {
  oneof contact {
    string email = 1;
    string phone = 2;
  }
}
```

--------------------------------

### Example .proto schema

Source: https://github.com/protobufjs/protobuf.js/blob/master/README.md

A minimal proto3 schema used by the usage examples. Field names are converted to camelCase by default (awesome_field becomes awesomeField) unless the keepCase option is used.

```proto
syntax = "proto3";

package awesomepackage;

message AwesomeMessage {
  string awesome_field = 1;
}
```

--------------------------------

### Usage > Convert plain objects

Source: https://github.com/protobufjs/protobuf.js/blob/master/README.md

### Convert plain objects

Conversion is an explicit interoperability boundary. `fromObject` accepts common JavaScript inputs such as enum values by name, base64 bytes, decimal 64-bit strings, `Long`, and `BigInt`; `toObject` lets callers choose the output expected by their application or transport.

Common `ConversionOptions` are:

| Option | Effect |
|--------|--------|
| `longs: BigInt` | Converts 64-bit values to bigint values |
| `longs: String` | Converts 64-bit values to decimal strings |
| `longs: Number` | Converts 64-bit values to JS numbers (may lose precision) |
| `enums: String` | Converts enum values to names |
| `bytes: String` | Converts bytes to base64 strings |
| `defaults: true` | Includes default values for unset fields |
| `arrays: true` | Includes empty arrays for repeated fields |
| `objects: true` | Includes empty objects for map fields |
| `oneofs: true` | Includes virtual oneof discriminator properties |

--------------------------------

### Type.fromJSON — field descriptors: rule and map (keyType) fields

Source: https://github.com/protobufjs/protobuf.js/blob/master/src/type.js

Type.fromJSON (src/type.js) creates a Type from a message descriptor and adds each field, choosing MapField.fromJSON when the field descriptor has a `keyType` (map field) and Field.fromJSON otherwise. Field.fromJSON/Field (src/field.js) reads `json.rule` and `json.type` from the descriptor — the Field constructor validates rule against /^(?:required|optional|repeated)$/ and sets repeated=true for rule "repeated", while map fields carry keyType/value type via MapField.fromJSON.

```javascript
Type.fromJSON = function fromJSON(name, json, depth) {
    if (depth === undefined)
        depth = 0;
    if (depth > util.nestingLimit)
        throw Error("max depth exceeded");
    var type = new Type(name, json.options);
    type.extensions = json.extensions;
    type.reserved = json.reserved;
    var names = Object.keys(json.fields),
        i = 0;
    for (; i < names.length; ++i)
        type.add(
            ( typeof json.fields[names[i]].keyType !== "undefined"
            ? MapField.fromJSON
            : Field.fromJSON )(names[i], json.fields[names[i]])
        );
// ...

```

--------------------------------

### Usage > Encode and decode

Source: https://github.com/protobufjs/protobuf.js/blob/master/README.md

### Encode and decode

`encode` expects a message instance or equivalent plain object and does not verify input implicitly. Use `create` to create a message instance from already valid data when useful, `verify` for plain objects whose shape is not guaranteed, and `fromObject` when conversion from broader JavaScript objects is needed.

Plain objects can be encoded directly when they already use protobuf.js runtime types: numbers for 32-bit numeric fields, booleans for `bool`, strings for `string`, `Uint8Array` or `Buffer` for `bytes`, arrays for repeated fields, and plain objects for maps. Map keys are the string representation of the respective value or an 8-character hash string for 64-bit keys.

Note that, as with any structured binary format, decoded structures incur runtime memory overhead beyond their encoded representation. Applications processing untrusted input should therefore apply appropriate input-size and concurrency limits to bound memory use. For this reason, unknown fields present on the wire are intentionally discarded as the safer default, but can be retained by setting `reader.discardUnknown = false` per reader, or by setting `Reader.discardUnknown = false` to make it the default for subsequently created readers. Preserved unknown field data can also be explicitly dropped with `delete message.$unknowns`.
