# kotlin — coroutines flow data class sealed class null safety

- Category: Android_ADB_Mobile_Automation
- Library ID: /jetbrains/kotlin
- Source: Context7 MCP

### Kotlin IR representation of casts inside coroutine inference

Source: https://github.com/jetbrains/kotlin/blob/master/compiler/testData/ir/irText/types/castsInsideCoroutineInference.kt.txt

Defines coroutine abstractions such as ChannelCoroutine, Flow, and FlowCollector alongside builders like produce, flow, scopedFlow, and asFairChannel to verify IR tree structure and type inference.

```kotlin
open class ChannelCoroutine<E : Any?> {
  constructor() /* primary */ {
    super/*Any*/()
    /* <init>() */

  }

  suspend fun sendFair(element: E) {
  }

}

class SafeCollector<T : Any?> : FlowCollector<T> {
  internal val collector: FlowCollector<T>
    field = collector
    internal get

  constructor(collector: FlowCollector<T>) /* primary */ {
    super/*Any*/()
    /* <init>() */

  }

  override suspend fun emit(value: T) {
  }

}

interface CoroutineScope {
}

interface Flow<out T : Any?> {
  abstract suspend fun collect(collector: FlowCollector<T>)

}

interface FlowCollector<in T : Any?> {
  abstract suspend fun emit(value: T)

}

interface ProducerScope<in E : Any?> : CoroutineScope, SendChannel<E> {
  abstract val channel: SendChannel<E>
    abstract get

}

interface ReceiveChannel<out E : Any?> {
}

interface SendChannel<in E : Any?> {
  abstract suspend fun send(e: E)

}

private fun CoroutineScope.asChannel(flow: Flow<*>): ReceiveChannel<Any> {
  return produce<Any>(/* <this> = <this>, */ block = local suspend fun ProducerScope<Any>.<anonymous>() {
    collect<Any?>(/* <this> = flow, */ action = local suspend fun <anonymous>(value: Any?) {
      return $this$produce.<get-channel>().send(e = { // BLOCK
        val tmp_0: Any? = value
        when {
          EQEQ(arg0 = tmp_0, arg1 = null) -> Any()
          else -> tmp_0
        }
      })
    }
)
  }
)
}

private fun CoroutineScope.asFairChannel(flow: Flow<*>): ReceiveChannel<Any> {
  return produce<Any>(/* <this> = <this>, */ block = local suspend fun ProducerScope<Any>.<anonymous>() {
    val channel: ChannelCoroutine<Any> = $this$produce.<get-channel>() as ChannelCoroutine<Any>
    collect<Any?>(/* <this> = flow, */ action = local suspend fun <anonymous>(value: Any?) {
      return channel.sendFair(element = { // BLOCK
        val tmp_1: Any? = value
        when {
          EQEQ(arg0 = tmp_1, arg1 = null) -> Any()
          else -> tmp_1
        }
      })
    }
)
  }
)
}

suspend inline fun <T : Any?> Flow<T>.collect(crossinline action: SuspendFunction1<@ParameterName(name = "value") T, Unit>) {
}

@OptIn(markerClass = [ExperimentalTypeInference::class])
fun <T : Any?> flow(block: @ExtensionFunctionType SuspendFunction1<FlowCollector<T>, Unit>): Flow<T> {
  return TODO()
}

@OptIn(markerClass = [ExperimentalTypeInference::class])
suspend fun <R : Any?> flowScope(block: @ExtensionFunctionType SuspendFunction1<CoroutineScope, R>): R {
  return TODO()
}

suspend fun <T : Any?> FlowCollector<T>.invokeSafely(action: @ExtensionFunctionType SuspendFunction2<FlowCollector<T>, @ParameterName(name = "cause") Throwable?, Unit>) {
}

fun <T : Any?> Flow<T>.onCompletion(action: @ExtensionFunctionType SuspendFunction2<FlowCollector<T>, @ParameterName(name = "cause") Throwable?, Unit>): Flow<T> {
  return unsafeFlow<T>(block = local suspend fun FlowCollector<T>.<anonymous>() {
    val safeCollector: SafeCollector<T> = SafeCollector<T>(collector = $this$unsafeFlow)
    invokeSafely<T>(/* <this> = safeCollector, */ action = action)
  }
)
}

@Deprecated(message = "binary compatibility with a version w/o FlowCollector receiver", level = DeprecationLevel.HIDDEN)
fun <T : Any?> Flow<T>.onCompletion(action: SuspendFunction1<@ParameterName(name = "cause") Throwable?, Unit>): Flow<T> {
  return onCompletion<T>(/* <this> = <this>, */ action = local suspend fun FlowCollector<T>.<anonymous>(it: Throwable?) {
    action.invoke(p1 = it)
  }
)
}

@OptIn(markerClass = [ExperimentalTypeInference::class])
fun <E : Any?> CoroutineScope.produce(block: @ExtensionFunctionType SuspendFunction1<ProducerScope<E>, Unit>): ReceiveChannel<E> {
  return TODO()
}

@OptIn(markerClass = [ExperimentalTypeInference::class])
fun <R : Any?> scopedFlow(block: @ExtensionFunctionType SuspendFunction2<CoroutineScope, FlowCollector<R>, Unit>): Flow<R> {
  return flow<R>(block = local suspend fun FlowCollector<R>.<anonymous>() {
    val collector: FlowCollector<R> = $this$flow
    flowScope<Unit>(block = local suspend fun CoroutineScope.<anonymous>() {
      block.invoke(p1 = $this$flowScope, p2 = collector)
    }
)
  }
)
}

@OptIn(markerClass = [ExperimentalTypeInference::class])
inline fun <T : Any?> unsafeFlow(crossinline block: @ExtensionFunctionType SuspendFunction1<FlowCollector<T>, Unit>): Flow<T> {
  return TODO()
}
```

--------------------------------

### FIR dump for exhaustiveness_sealedClass.kt

Source: https://github.com/jetbrains/kotlin/blob/master/compiler/testData/diagnostics/tests/exhaustiveness/positive/exhaustiveness_sealedClass.fir.txt

FIR representation showing when-expression branch combinations on non-nullable Base, nullable Base?, and combined condition branches.

```kotlin
    public sealed class Base : R|kotlin/Any| {
        protected constructor(): R|Base| {
            super<R|kotlin/Any|>()
        }

        public final class A : R|Base| {
            public constructor(): R|Base.A| {
                super<R|Base|>()
            }

            public final class B : R|Base| {
                public constructor(): R|Base.A.B| {
                    super<R|Base|>()
                }

            }

        }

    }
    public final class C : R|Base| {
        public constructor(): R|C| {
            super<R|Base|>()
        }

    }
    public final fun test_1(e: R|Base|): R|kotlin/Unit| {
        lval a: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
        }

        lval b: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
            ($subj$ is R|kotlin/String|) ->  {
                Int(3)
            }
        }

        lval c: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
            ($subj$ is R|C|) ->  {
                Int(3)
            }
        }

        lval d: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            else ->  {
                Int(2)
            }
        }

    }
    public final fun test_2(e: R|Base?|): R|kotlin/Unit| {
        lval a: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
            ($subj$ is R|C|) ->  {
                Int(3)
            }
        }

        lval b: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
            ($subj$ is R|C|) ->  {
                Int(3)
            }
            ==($subj$, Null(null)) ->  {
                Int(4)
            }
        }

        lval c: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/e|) {
            ($subj$ is R|Base.A|) ->  {
                Int(1)
            }
            ($subj$ is R|Base.A.B|) ->  {
                Int(2)
            }
            ($subj$ is R|C|) ->  {
                Int(3)
            }
            else ->  {
                Int(4)
            }
        }

    }
    public final fun test_3(e: R|Base|): R|kotlin/Unit| {
        lval a: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/e|) {
            ($subj$ is R|Base.A|) || ($subj$ is R|Base.A.B|) ->  {
                Int(1)
            }
            ($subj$ is R|C|) ->  {
                Int(2)
            }
        }

    }
```

--------------------------------

### Sealed Class Hierarchies and when-expressions > Discussion > Sealed Class Option

Source: https://github.com/jetbrains/kotlin/blob/master/spec-docs/sealed-hierarchies-and-when.md

**This option is chosen as final.**

Special `sealed` keyword is introduced to mark base classes for sealed hierarchies, like this:

It's assumed here that sealed class can be subclassed only by nested classes or objects, both with any level of nesting,
but not by local classes of any sort. So the `when` example would operate correctly.

Sealed classes are abstract by default, so abstract modifier is redundant 
(otherwise `when` requires additional case covering all other cases: is Type). 
Sealed classes can never be open or final.
Sealed interfaces are prohibited, otherwise Java classes could easily inherit them.
Sealed objects are also not possible, because we cannot inherit from object.

--------------------------------

### Define sealed class hierarchy and exhaustive when-expression

Source: https://github.com/jetbrains/kotlin/blob/master/spec-docs/sealed-hierarchies-and-when.md

Use the sealed modifier to restrict subclassing to nested classes and objects. This allows when-expressions to achieve exhaustiveness without an else branch.

```kotlin
sealed class Type () {
    class Named(val name: String) : Type()
    class Nested {
        class Function(val param: Type, val result: Type): Type()
    }
    object Top: Type()
}
// ...
when (type) {
    is Named -> println(name)
    is Nested.Function -> println("$param -> $result")
    // Alternatively, we can omit is here
    is Top -> println("TOP")
}
```

--------------------------------

### Verify sealed class exhaustiveness across multiple files (a.kt, b.kt, c.kt)

Source: https://github.com/jetbrains/kotlin/blob/master/compiler/testData/diagnostics/tests/exhaustiveness/negative/missingSealedInheritor.fir.txt

Defines sealed hierarchy `Base` with inheritors `A` in `a.kt` and `B` in `b.kt`, then tests exhaustiveness across non-nullable, nullable, and statement `when` expressions in `c.kt`.

```kotlin
    public sealed class Base : R|kotlin/Any| {
        protected constructor(): R|Base| {
            super<R|kotlin/Any|>()
        }

    }
    public final class A : R|Base| {
        public constructor(): R|A| {
            super<R|Base|>()
        }

    }
```

```kotlin
    public final object B : R|Base| {
        private constructor(): R|B| {
            super<R|Base|>()
        }

    }
```

```kotlin
    public final fun test_1(base: R|Base|): R|kotlin/Unit| {
        lval x: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
        }

        lval y: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/base|) {
            ==($subj$, Q|B|) ->  {
                Int(1)
            }
        }

        lval z: R|kotlin/Int| = when (lval <when-subject>: R|Base| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
            ==($subj$, Q|B|) ->  {
                Int(2)
            }
        }

    }
    public final fun test_2(base: R|Base?|): R|kotlin/Unit| {
        lval x: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
            ($subj$ is R|B|) ->  {
                Int(2)
            }
        }

        lval y: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
            ==($subj$, Q|B|) ->  {
                Int(2)
            }
        }

        lval z: R|kotlin/Int| = when (lval <when-subject>: R|Base?| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
            ==($subj$, Q|B|) ->  {
                Int(2)
            }
            ==($subj$, Null(null)) ->  {
                Int(3)
            }
        }

    }
    public final fun test_3(base: R|Base|): R|kotlin/Unit| {
        when (lval <when-subject>: R|Base| = R|<local>/base|) {
            ($subj$ is R|A|) ->  {
                Int(1)
            }
        }

    }
```
