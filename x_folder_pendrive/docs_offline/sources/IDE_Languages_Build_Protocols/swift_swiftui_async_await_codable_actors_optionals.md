# swift — swiftui async await codable actors optionals

- Category: IDE_Languages_Build_Protocols
- Library ID: /swiftlang/swift
- Source: Context7 MCP

### Optional: Decodable conformance — how optional enums are decoded

Source: https://github.com/swiftlang/swift/blob/main/stdlib/public/core/Codable.swift

The standard-library conformance that lets an optional enum property (e.g. MyEnum?) decode automatically with synthesized Codable: a missing/null value decodes to .none, otherwise the wrapped enum is decoded out of the single value container. This is the underlying mechanism for optional enum decoding, including in models consumed by SwiftUI Charts.

```swift
extension Optional: Decodable where Wrapped: Decodable {
  /// Creates a new instance by decoding from the given decoder.
  ///
  /// This initializer throws an error if reading from the decoder fails, or
  /// if the data read is corrupted or otherwise invalid.
  ///
  /// - Parameter decoder: The decoder to read data from.
  public init(from decoder: any Decoder) throws {
    let container = try decoder.singleValueContainer()
    if container.decodeNil() {
      self = .none
    }  else {
      let element = try container.decode(Wrapped.self)
      self = .some(element)
    }
  }
}
```

--------------------------------

### Actor isolation with Codable serialization and async/await

Source: https://github.com/swiftlang/swift/blob/main/benchmark/single-source/DistributedThunkHop.swift

From the distributed-actor benchmark: the actor system declares typealias SerializationRequirement = Codable, the actors are isolated (distributed actor Hopper/LessHopper with distributed func poke()), and a plain actor ActorCaller invokes them via await — demonstrating Swift actor isolation combined with Codable and async/await. The // ... marks omitted NonsendingSystem/Nop* declarations from the same file.

```swift
// ==== ------------------------------------------------------------------------
// MARK: Systems

@available(macOS 15, iOS 18, tvOS 18, watchOS 11, *)
final class HoppingSystem: DistributedActorSystem, @unchecked Sendable {
  typealias ActorID = String
  typealias InvocationEncoder = NopEncoder
  typealias InvocationDecoder = NopDecoder
  typealias SerializationRequirement = Codable
  typealias ResultHandler = NopResultHandler
...
// ==== ------------------------------------------------------------------------
// MARK: Targets

@available(macOS 15, iOS 18, tvOS 18, watchOS 11, *)
distributed actor Hopper {
  typealias ActorSystem = HoppingSystem
  distributed func poke() -> Int { 0 }
}

@available(macOS 15, iOS 18, tvOS 18, watchOS 11, *)
distributed actor LessHopper {
  typealias ActorSystem = NonsendingSystem
  distributed func poke() -> Int { 0 }
}

// ==== ------------------------------------------------------------------------
// MARK: Callers

@available(macOS 15, iOS 18, tvOS 18, watchOS 11, *)
actor ActorCaller {
  func hopping(_ n: Int, _ a: Hopper) async {
    var acc = 0
    for _ in 0..<n { acc += (try? await a.poke()) ?? 1 }
    check(acc == 0)
  }
  func nonsending(_ n: Int, _ a: LessHopper) async {
    var acc = 0
    for _ in 0..<n { acc += (try? await a.poke()) ?? 1 }
    check(acc == 0)
  }
}
```

--------------------------------

### Task.value is async throws and its Success type is Sendable, so it can be shared across actors

Source: https://github.com/swiftlang/swift/blob/main/stdlib/public/Concurrency/Task.swift

The Task type constrains `Success: Sendable`, and the internal `_task` handle is `@unchecked Sendable` "sharing it across isolations is safe". The `value` property is `get async throws` — accessing it awaits task completion (and rethrows errors thrown inside the task) via `_taskFutureGetThrowing(_task)`. Because `Success` is Sendable, awaiting `task.value` in any actor context safely shares the result across actor boundaries.

```swift
public struct Task<Success: Sendable, Failure: Error>: @unchecked Sendable {
  // _task is a reference to the runtime's task object, which synchronizes its own state. So,
  // sharing it across isolations is safe, even though Builtin.NativeObject is not Sendable.
  @usableFromInline
  @available(SwiftStdlib 5.1, *)
  internal let _task: Builtin.NativeObject

  @export(implementation)
  internal init(_ task: Builtin.NativeObject) {
    self._task = task
  }
}

@available(SwiftStdlib 5.1, *)
extension Task {
  /// The result from a throwing task, after it completes.
  ///
  /// If the task hasn't completed,
  /// accessing this property waits for it to complete
  /// and its priority increases to that of the current task.
  /// Note that this might not be as effective as
  /// creating the task with the correct priority,
  /// depending on the executor's scheduling details.
  ///
  /// If the task throws an error, this property propagates that error.
  /// Tasks that respond to cancellation by throwing `CancellationError`
  /// have that error propagated here upon cancellation.
  ///
  /// - Returns: The task's result.
  public var value: Success {
    @export(implementation)
    // This name is slightly different purely to avoid a clash with
    // the original property and keep the mangling concise.
    @_silgen_name("$sScT6_valuexvg")
    get async throws {
      return try await _taskFutureGetThrowing(_task)
    }
  }
```

--------------------------------

### Non-Sendable types and Objective-C interoperability (NonSendableObjCInterop) > Overview

Source: https://github.com/swiftlang/swift/blob/main/userdocs/diagnostics/non-sendable-types-and-objective-c-interoperability.md

Actor-isolated methods that are `async` can be exposed to Objective-C using `@objc`. These methods are imported into Objective-C with a completion handler parameter. When Objective-C code calls any of these methods, an unstructured task is created that calls the `async` Swift method in the actor's isolation and eventually forwards the results to the completion handler.

Since Objective-C does not have knowledge of actor isolation, any types involved in the method's signature —either as parameters or as results— are crossing an actor boundary, and are required to be `Sendable`. Otherwise, the crossing will be diagnosed under complete concurrency checking. This is an error in the Swift 6 language mode.

--------------------------------

### Non-Sendable type crossing actor boundary in @objc async methods

Source: https://github.com/swiftlang/swift/blob/main/userdocs/diagnostics/non-sendable-types-and-objective-c-interoperability.md

Shows the errors produced when an actor-isolated @objc async method returns or accepts a non-Sendable type. The compiler diagnoses the crossing of an actor boundary with non-Sendable types under complete concurrency checking.

```swift
@objc
class Succulent: NSObject {
    var waterLevel = 0
}

actor Nursery: NSObject {
    var storedSucculent = Succulent()

    @objc
    func getSucculent() async -> Succulent { // error: non-Sendable type 'Succulent' returned by actor-isolated '@objc' instance method 'getSucculent()' cannot cross actor boundary
        return storedSucculent
    }

    @objc
    func setSucculent(to succulent: Succulent) async { // error: non-Sendable parameter type 'Succulent' of actor-isolated '@objc' instance method 'setSucculent(to:)' cannot cross actor boundary
        storedSucculent = succulent
    }
}
```
