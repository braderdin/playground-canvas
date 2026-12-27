# sortablejs — drag drop list handle onEnd group animation

- Category: Modern_Web_JS_Runners
- Library ID: /sortablejs/sortable
- Source: Context7 MCP

### Sortable.js options configuration

Source: https://github.com/sortablejs/sortable/blob/master/README.md

Configures a Sortable instance with all available options, including group, sorting, delay, animation, handle, filter, draggable, ghostClass, and event callbacks like onChoose, onStart, onEnd, onAdd, onUpdate, onSort, onRemove, onFilter, onMove, and onClone. The snippet shows the full option object with comments explaining each property and event.

```javascript
var sortable = new Sortable(el, {
	group: "name",  // or { name: "...", pull: [true, false, 'clone', array], put: [true, false, array] }
	sort: true,  // sorting inside list
	delay: 0, // time in milliseconds to define when the sorting should start
	delayOnTouchOnly: false, // only delay if user is using touch
	touchStartThreshold: 0, // px, how many pixels the point should move before cancelling a delayed drag event
	disabled: false, // Disables the sortable if set to true.
	store: null,  // @see Store
	animation: 150,  // ms, animation speed moving items when sorting, `0` — without animation
	easing: "cubic-bezier(1, 0, 0, 1)", // Easing for animation. Defaults to null. See https://easings.net/ for examples.
	handle: ".my-handle",  // Drag handle selector within list items
	filter: ".ignore-elements",  // Selectors that do not lead to dragging (String or Function)
	preventOnFilter: true, // Call `event.preventDefault()` when triggered `filter`
	draggable: ".item",  // Specifies which items inside the element should be draggable

	dataIdAttr: 'data-id', // HTML attribute that is used by the `toArray()` method

	ghostClass: "sortable-ghost",  // Class name for the drop placeholder
	chosenClass: "sortable-chosen",  // Class name for the chosen item
	dragClass: "sortable-drag",  // Class name for the dragging item

	swapThreshold: 1, // Threshold of the swap zone
	invertSwap: false, // Will always use inverted swap zone if set to true
	invertedSwapThreshold: 1, // Threshold of the inverted swap zone (will be set to swapThreshold value by default)
	direction: 'horizontal', // Direction of Sortable (will be detected automatically if not given)

	forceFallback: false,  // ignore the HTML5 DnD behaviour and force the fallback to kick in

	fallbackClass: "sortable-fallback",  // Class name for the cloned DOM Element when using forceFallback
	fallbackOnBody: false,  // Appends the cloned DOM Element into the Document's Body
	fallbackTolerance: 0, // Specify in pixels how far the mouse should move before it's considered as a drag.

	dragoverBubble: false,
	removeCloneOnHide: true, // Remove the clone element when it is not showing, rather than just hiding it
	emptyInsertThreshold: 5, // px, distance mouse must be from empty sortable to insert drag element into it


	setData: function (/** DataTransfer */dataTransfer, /** HTMLElement*/dragEl) {
		dataTransfer.setData('Text', dragEl.textContent); // `dataTransfer` object of HTML5 DragEvent
	},

	// Element is chosen
	onChoose: function (/**Event*/evt) {
		evt.oldIndex;  // element index within parent
	},

	// Element is unchosen
	onUnchoose: function(/**Event*/evt) {
		// same properties as onEnd
	},

	// Element dragging started
	onStart: function (/**Event*/evt) {
		evt.oldIndex;  // element index within parent
	},

	// Element dragging ended
	onEnd: function (/**Event*/evt) {
		var itemEl = evt.item;  // dragged HTMLElement
		evt.to;    // target list
		evt.from;  // previous list
		evt.oldIndex;  // element's old index within old parent
		evt.newIndex;  // element's new index within new parent
		evt.oldDraggableIndex; // element's old index within old parent, only counting draggable elements
		evt.newDraggableIndex; // element's new index within new parent, only counting draggable elements
		evt.clone // the clone element
		evt.pullMode;  // when item is in another sortable: `"clone"` if cloning, `true` if moving
	},

	// Element is dropped into the list from another list
	onAdd: function (/**Event*/evt) {
		// same properties as onEnd
	},

	// Changed sorting within list
	onUpdate: function (/**Event*/evt) {
		// same properties as onEnd
	},

	// Called by any change to the list (add / update / remove)
	onSort: function (/**Event*/evt) {
		// same properties as onEnd
	},

	// Element is removed from the list into another list
	onRemove: function (/**Event*/evt) {
		// same properties as onEnd
	},

	// Attempt to drag a filtered element
	onFilter: function (/**Event*/evt) {
		var itemEl = evt.item;  // HTMLElement receiving the `mousedown|tapstart` event.
	},

	// Event when you move an item in the list or between lists
	onMove: function (/**Event*/evt, /**Event*/originalEvent) {
		// Example: https://jsbin.com/nawahef/edit?js,output
		evt.dragged; // dragged HTMLElement
		evt.draggedRect; // DOMRect {left, top, right, bottom}
		evt.related; // HTMLElement on which have guided
		evt.relatedRect; // DOMRect
		evt.willInsertAfter; // Boolean that is true if Sortable will insert drag element after target by default
		originalEvent.clientY; // mouse position
		// return false; — for cancel
		// return -1; — insert before target
		// return 1; — insert after target
		// return true; — keep default insertion point based on the direction
		// return void; — keep default insertion point based on the direction
	},

	// Called when creating a clone of element
	onClone: function (/**Event*/evt) {
		var origEl = evt.item;
		var cloneEl = evt.clone;
	},
});
```

--------------------------------

### Sortable Constructor Options

Source: https://github.com/sortablejs/sortable/blob/master/README.md

Configuration options for creating a Sortable instance. These options control behavior such as grouping, sorting, animation, drag handles, and filtering.

```APIDOC
## Sortable Constructor Options

### Description
Options to configure a Sortable instance when creating it with `new Sortable(el, options)`.

### Constructor
`new Sortable(el, options)`

### Parameters
- **el** (HTMLElement) - Required - The element to make sortable.
- **options** (Object) - Optional - Configuration options.

### Options
- **group** (string|Object) - Optional - Group name or object with `name`, `pull`, `put` properties.
- **sort** (boolean) - Optional - Enable sorting inside the list. Default: true.
- **delay** (number) - Optional - Time in milliseconds before sorting starts.
- **delayOnTouchOnly** (boolean) - Optional - Only delay if user is using touch.
- **touchStartThreshold** (number) - Optional - Pixels the point must move before cancelling a delayed drag event.
- **disabled** (boolean) - Optional - Disables the sortable if set to true.
- **store** (Store) - Optional - Store instance for persisting sort order.
- **animation** (number) - Optional - Animation speed in ms for moving items. 0 means no animation.
- **easing** (string) - Optional - Easing function for animation. Defaults to null.
- **handle** (string) - Optional - Drag handle selector within list items.
- **filter** (string|Function) - Optional - Selectors that do not lead to dragging.
- **preventOnFilter** (boolean) - Optional - Call `event.preventDefault()` when filter is triggered.
- **draggable** (string) - Optional - Specifies which items inside the element should be draggable.
- **dataIdAttr** (string) - Optional - HTML attribute used by `toArray()` method.
- **ghostClass** (string) - Optional - Class name for the drop placeholder.
- **chosenClass** (string) - Optional - Class name for the chosen item.
- **dragClass** (string) - Optional - Class name for the dragging item.
- **swapThreshold** (number) - Optional - Threshold of the swap zone.
- **invertSwap** (boolean) - Optional - Always use inverted swap zone if set to true.
- **invertedSwapThreshold** (number) - Optional - Threshold of the inverted swap zone.
- **direction** (string) - Optional - Direction of Sortable (auto-detected if not given).
- **forceFallback** (boolean) - Optional - Ignore HTML5 DnD and force fallback.
- **fallbackClass** (string) - Optional - Class name for cloned DOM Element when using forceFallback.
- **fallbackOnBody** (boolean) - Optional - Append cloned DOM Element to Document's Body.
- **fallbackTolerance** (number) - Optional - Pixels mouse must move before considered a drag.
- **dragoverBubble** (boolean) - Optional - Whether to bubble dragover event.
- **removeCloneOnHide** (boolean) - Optional - Remove clone element when not showing.
- **emptyInsertThreshold** (number) - Optional - Distance mouse must be from empty sortable to insert drag element.
- **setData** (Function) - Optional - Function to set data on the DataTransfer object.

### Example
```js
var sortable = new Sortable(el, {
  group: "name",
  sort: true,
  delay: 0,
  delayOnTouchOnly: false,
  touchStartThreshold: 0,
  disabled: false,
  store: null,
  animation: 150,
  easing: "cubic-bezier(1, 0, 0, 1)",
  handle: ".my-handle",
  filter: ".ignore-elements",
  preventOnFilter: true,
  draggable: ".item",
  dataIdAttr: 'data-id',
  ghostClass: "sortable-ghost",
  chosenClass: "sortable-chosen",
  dragClass: "sortable-drag",
  swapThreshold: 1,
  invertSwap: false,
  invertedSwapThreshold: 1,
  direction: 'horizontal',
  forceFallback: false,
  fallbackClass: "sortable-fallback",
  fallbackOnBody: false,
  fallbackTolerance: 0,
  dragoverBubble: false,
  removeCloneOnHide: true,
  emptyInsertThreshold: 5,
  setData: function (dataTransfer, dragEl) {
    dataTransfer.setData('Text', dragEl.textContent);
  }
});
```
```

--------------------------------

### group Option

Source: https://github.com/sortablejs/sortable/blob/master/README.md

Configures how lists interact for dragging elements between them, including pull, put, and clone behavior.

```APIDOC
## group Option

### Description
To drag elements from one list into another, both lists must have the same `group` value. You can also define whether lists can give away, give and keep a copy (`clone`), and receive elements.

### Parameters
- **name** (String) - Group name.
- **pull** (true|false|["foo", "bar"]|'clone'|function) - Ability to move from the list. `clone` copies the item rather than move. Or an array of group names which the elements may be put in. Defaults to `true`.
- **put** (true|false|["baz", "qux"]|function) - Whether elements can be added from other lists, or an array of group names from which elements can be added.
- **revertClone** (boolean) - Revert cloned element to initial position after moving to another list.

### Demos
- https://jsbin.com/hijetos/edit?js,output
- https://jsbin.com/nacoyah/edit?js,output — use of complex logic in the `pull` and `put`
- https://jsbin.com/bifuyab/edit?js,output — use `revertClone: true`
```

--------------------------------

### Sortable Event Callbacks

Source: https://github.com/sortablejs/sortable/blob/master/README.md

Event callbacks that can be provided in the Sortable options to handle various drag-and-drop events. Each callback receives an event object with relevant properties.

```APIDOC
## Sortable Event Callbacks

### Description
Event callbacks that can be provided in the Sortable options to handle various drag-and-drop events. Each callback receives an event object with relevant properties.

### Events

#### onChoose
- **Description**: Element is chosen.
- **Callback**: `function(evt)`
- **Event Properties**:
  - `evt.oldIndex` (number) - Element index within parent.

#### onUnchoose
- **Description**: Element is unchosen.
- **Callback**: `function(evt)`
- **Event Properties**: Same as onEnd.

#### onStart
- **Description**: Element dragging started.
- **Callback**: `function(evt)`
- **Event Properties**:
  - `evt.oldIndex` (number) - Element index within parent.

#### onEnd
- **Description**: Element dragging ended.
- **Callback**: `function(evt)`
- **Event Properties**:
  - `evt.item` (HTMLElement) - Dragged element.
  - `evt.to` (HTMLElement) - Target list.
  - `evt.from` (HTMLElement) - Previous list.
  - `evt.oldIndex` (number) - Element's old index within old parent.
  - `evt.newIndex` (number) - Element's new index within new parent.
  - `evt.oldDraggableIndex` (number) - Element's old index within old parent, only counting draggable elements.
  - `evt.newDraggableIndex` (number) - Element's new index within new parent, only counting draggable elements.
  - `evt.clone` (HTMLElement) - The clone element.
  - `evt.pullMode` (string|boolean) - When item is in another sortable: `"clone"` if cloning, `true` if moving.

#### onAdd
- **Description**: Element is dropped into the list from another list.
- **Callback**: `function(evt)`
- **Event Properties**: Same as onEnd.

#### onUpdate
- **Description**: Changed sorting within list.
- **Callback**: `function(evt)`
- **Event Properties**: Same as onEnd.

#### onSort
- **Description**: Called by any change to the list (add / update / remove).
- **Callback**: `function(evt)`
- **Event Properties**: Same as onEnd.

#### onRemove
- **Description**: Element is removed from the list into another list.
- **Callback**: `function(evt)`
- **Event Properties**: Same as onEnd.

#### onFilter
- **Description**: Attempt to drag a filtered element.
- **Callback**: `function(evt)`
- **Event Properties**:
  - `evt.item` (HTMLElement) - Element receiving the `mousedown|tapstart` event.

#### onMove
- **Description**: Event when you move an item in the list or between lists.
- **Callback**: `function(evt, originalEvent)`
- **Event Properties**:
  - `evt.dragged` (HTMLElement) - Dragged element.
  - `evt.draggedRect` (DOMRect) - Rectangle of dragged element.
  - `evt.related` (HTMLElement) - Element on which have guided.
  - `evt.relatedRect` (DOMRect) - Rectangle of related element.
  - `evt.willInsertAfter` (boolean) - True if Sortable will insert drag element after target by default.
  - `originalEvent.clientY` (number) - Mouse position.
- **Return Values**:
  - `false` - Cancel.
  - `-1` - Insert before target.
  - `1` - Insert after target.
  - `true` - Keep default insertion point based on direction.
  - `void` - Keep default insertion point based on direction.

#### onClone
- **Description**: Called when creating a clone of element.
- **Callback**: `function(evt)`
- **Event Properties**:
  - `evt.item` (HTMLElement) - Original element.
  - `evt.clone` (HTMLElement) - Clone element.

### Example
```js
var sortable = new Sortable(el, {
  onChoose: function(evt) {
    evt.oldIndex;
  },
  onUnchoose: function(evt) {
    // same properties as onEnd
  },
  onStart: function(evt) {
    evt.oldIndex;
  },
  onEnd: function(evt) {
    var itemEl = evt.item;
    evt.to;
    evt.from;
    evt.oldIndex;
    evt.newIndex;
    evt.oldDraggableIndex;
    evt.newDraggableIndex;
    evt.clone;
    evt.pullMode;
  },
  onAdd: function(evt) {
    // same properties as onEnd
  },
  onUpdate: function(evt) {
    // same properties as onEnd
  },
  onSort: function(evt) {
    // same properties as onEnd
  },
  onRemove: function(evt) {
    // same properties as onEnd
  },
  onFilter: function(evt) {
    var itemEl = evt.item;
  },
  onMove: function(evt, originalEvent) {
    evt.dragged;
    evt.draggedRect;
    evt.related;
    evt.relatedRect;
    evt.willInsertAfter;
    originalEvent.clientY;
    // return false; // cancel
    // return -1; // insert before target
    // return 1; // insert after target
    // return true; // keep default insertion point
    // return void; // keep default insertion point
  },
  onClone: function(evt) {
    var origEl = evt.item;
    var cloneEl = evt.clone;
  }
});
```
```

--------------------------------

### handle Option

Source: https://github.com/sortablejs/sortable/blob/master/README.md

Defines a drag handler area within list items to allow text selection while still enabling dragging.

```APIDOC
## handle Option

### Description
To make list items draggable, Sortable disables text selection by the user. That's not always desirable. To allow text selection, define a drag handler, which is an area of every list element that allows it to be dragged around.

### Demo
https://jsbin.com/numakuh/edit?html,js,output

### Example
```js
Sortable.create(el, {
	handle: ".my-handle"
});
```

```html
<ul>
	<li><span class="my-handle">::</span> list item text one
	<li><span class="my-handle">::</span> list item text two
</ul>
```

```css
.my-handle {
	cursor: move;
	cursor: -webkit-grabbing;
}
```
```
