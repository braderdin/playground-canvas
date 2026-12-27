# vue — composition api ref reactive computed watch component

- Category: IDE_Web_Editor_Desktop
- Library ID: /vuejs/vue
- Source: Context7 MCP

### Vue 3 Composition API TodoMVC Example

Source: https://github.com/vuejs/vue/blob/main/examples/composition/todomvc.html

Complete Vue 3 Composition API implementation of a TodoMVC app. It uses reactive state, computed properties, watchEffect for persistence, and lifecycle hooks. The code includes local storage integration, filtering, and custom directive for focus management.

```javascript
const { reactive, computed, watchEffect, onMounted, onUnmounted } = Vue
const STORAGE_KEY = 'todos-vuejs-3.x-composition'
const todoStorage = {
  fetch() {
    const todos = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]')
    todos.forEach((todo, index) => {
      todo.id = index
    })
    todoStorage.uid = todos.length
    return todos
  },
  save(todos) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(todos))
  }
}
const filters = {
  all(todos) {
    return todos
  },
  active(todos) {
    return todos.filter(todo => {
      return !todo.completed
    })
  },
  completed(todos) {
    return todos.filter(function (todo) {
      return todo.completed
    })
  }
}
function pluralize(n) {
  return n === 1 ? 'item' : 'items'
}
new Vue({
  setup() {
    const state = reactive({
      todos: todoStorage.fetch(),
      editedTodo: null,
      newTodo: '',
      beforeEditCache: '',
      visibility: 'all',
      remaining: computed(() => {
        return filters.active(state.todos).length
      }),
      remainingText: computed(() => {
        return ` ${pluralize(state.remaining)} left`
      }),
      filteredTodos: computed(() => {
        return filters[state.visibility](state.todos)
      }),
      allDone: computed({
        get: function () {
          return state.remaining === 0
        },
        set: function (value) {
          state.todos.forEach(todo => {
            todo.completed = value
          })
        }
      })
    })
    watchEffect(() => {
      todoStorage.save(state.todos)
    })
    onMounted(() => {
      window.addEventListener('hashchange', onHashChange)
      onHashChange()
    })
    onUnmounted(() => {
      window.removeEventListener('hashchange', onHashChange)
    })
    function onHashChange() {
      const visibility = window.location.hash.replace(/#\/?/, '')
      if (filters[visibility]) {
        state.visibility = visibility
      } else {
        window.location.hash = ''
        state.visibility = 'all'
      }
    }
    function addTodo() {
      const value = state.newTodo && state.newTodo.trim()
      if (!value) {
        return
      }
      state.todos.push({
        id: todoStorage.uid++,
        title: value,
        completed: false
      })
      state.newTodo = ''
    }
    function removeTodo(todo) {
      state.todos.splice(state.todos.indexOf(todo), 1)
    }
    function editTodo(todo) {
      state.beforeEditCache = todo.title
      state.editedTodo = todo
    }
    function doneEdit(todo) {
      if (!state.editedTodo) {
        return
      }
      state.editedTodo = null
      todo.title = todo.title.trim()
      if (!todo.title) {
        removeTodo(todo)
      }
    }
    function cancelEdit(todo) {
      state.editedTodo = null
      todo.title = state.beforeEditCache
    }
    function removeCompleted() {
      state.todos = filters.active(state.todos)
    }
    return {
      state,
      addTodo,
      removeTodo,
      editTodo,
      doneEdit,
      cancelEdit,
      removeCompleted
    }
  },
  directives: {
    'todo-focus': (el, { value }) => {
      if (value) {
        el.focus()
      }
    }
  }
}).$mount('#app')
```

--------------------------------

### watch — overloads and implementation of the Composition API watcher

Source: https://github.com/vuejs/vue/blob/main/src/v3/apiWatch.ts

The exported watch() API (with its overloads for a single source, an array of sources, and reactive objects) and its implementation, which warns about the moved watch(fn, options?) signature and delegates the actual effect setup to the internal doWatch().

```typescript
// overload: array of multiple sources + cb
export function watch<
  T extends MultiWatchSources,
  Immediate extends Readonly<boolean> = false
>(
  sources: [...T],
  cb: WatchCallback<MapSources<T, false>, MapSources<T, Immediate>>,
  options?: WatchOptions<Immediate>
): WatchStopHandle

// overload: multiple sources w/ `as const`
// watch([foo, bar] as const, () => {})
// somehow [...T] breaks when the type is readonly
export function watch<
  T extends Readonly<MultiWatchSources>,
  Immediate extends Readonly<boolean> = false
>(
  source: T,
  cb: WatchCallback<MapSources<T, false>, MapSources<T, Immediate>>,
  options?: WatchOptions<Immediate>
): WatchStopHandle

// overload: single source + cb
export function watch<T, Immediate extends Readonly<boolean> = false>(
  source: WatchSource<T>,
  cb: WatchCallback<T, Immediate extends true ? T | undefined : T>,
  options?: WatchOptions<Immediate>
): WatchStopHandle

// overload: watching reactive object w/ cb
export function watch<
  T extends object,
  Immediate extends Readonly<boolean> = false
>(
  source: T,
  cb: WatchCallback<T, Immediate extends true ? T | undefined : T>,
  options?: WatchOptions<Immediate>
): WatchStopHandle

// implementation
export function watch<T = any, Immediate extends Readonly<boolean> = false>(
  source: T | WatchSource<T>,
  cb: any,
  options?: WatchOptions<Immediate>
): WatchStopHandle {
  if (__DEV__ && typeof cb !== 'function') {
    warn(
      `\`watch(fn, options?)\` signature has been moved to a separate API. ` +
        `Use \`watchEffect(fn, options?)\` instead. \`watch\` now only ` +
        `supports \`watch(source, cb, options?) signature.`
    )
  }
  return doWatch(source as any, cb, options)
}
```

--------------------------------

### TreeItem component with setup() and reactive state

Source: https://github.com/vuejs/vue/blob/main/examples/composition/tree.html

JavaScript component definition for TreeItem, using the Composition API. It uses reactive state for open and isFolder, and functions to toggle, change type, and add children.

```javascript
const { reactive, computed, toRefs } = Vue

const TreeItem = {
  name: 'TreeItem', // necessary for self-reference
  template: '#item-template',
  props: {
    model: Object
  },
  setup(props) {
    const state = reactive({
      open: false,
      isFolder: computed(() => {
        return props.model.children && props.model.children.length
      })
    })

    function toggle() {
      state.open = !state.open
    }

    function changeType() {
      if (!state.isFolder) {
        Vue.set(props.model, 'children', [])
        addChild()
        state.open = true
      }
    }

    function addChild() {
      props.model.children.push({ name: 'new stuff' })
    }

    return {
      ...toRefs(state),
      toggle,
      changeType,
      addChild
    }
  }
}
```

--------------------------------

### Watch multiple sources: computed + reactive getter + ref

Source: https://github.com/vuejs/vue/blob/main/test/unit/features/v3/apiWatch.spec.ts

Directly answers "watch computed props changes alongside reactive i18n locale": watch() accepts an array of sources mixing a reactive-derived getter, a ref, and a computed ref, receiving the new and old values of each source together in one callback.

```typescript
  it('watching multiple sources', async () => {
    const state = reactive({ count: 1 })
    const count = ref(1)
    const plus = computed(() => count.value + 1)

    let dummy
    watch([() => state.count, count, plus], (vals, oldVals) => {
      dummy = [vals, oldVals]
      // assert types
      vals.concat(1)
      oldVals.concat(1)
    })

    state.count++
    count.value++
    await nextTick()
    expect(dummy).toMatchObject([
      [2, 2, 3],
      [1, 1, 2]
    ])
  })
```

--------------------------------

### Tree

Source: https://github.com/vuejs/vue/blob/main/examples/composition/tree.html

const { reactive, computed, toRefs } = Vue

const TreeItem = {
  name: 'TreeItem', // necessary for self-reference
  template: '#item-template',
  props: {
    model: Object
  },
  setup(props) {
    const state = reactive({
      open: false,
      isFolder: computed(() => {
        return props.model.children && props.model.children.length
      })
    })

    function toggle() {
      state.open = !state.open
    }

    function changeType() {
      if (!state.isFolder) {
        Vue.set(props.model, 'children', [])
        addChild()
        state.open = true
      }
    }

    function addChild() {
      props.model.children.push({ name: 'new stuff' })
    }

    return {
      ...toRefs(state),
      toggle,
      changeType,
      addChild
    }
  }
}
