# mdn-web-docs — javascript array map filter reduce find sort spread destructuring

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Array map, filter, and reduce

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/indexed_collections/index.md

Demonstrates the three core array transformation methods: map() returns a new array of callback results, filter() returns items for which the callback returned true, and reduce() folds the array down to a single accumulated value.

```javascript
const a1 = ["a", "b", "c"];
const a2 = a1.map((item) => item.toUpperCase());
console.log(a2); // ['A', 'B', 'C']
// ...
const a1 = ["a", 10, "b", 20, "c", 30];
const a2 = a1.filter((item) => typeof item === "number");
console.log(a2); // [10, 20, 30]
// ...
const a = [10, 20, 30];
const total = a.reduce(
  (accumulator, currentValue) => accumulator + currentValue,
  0,
);
console.log(total); // 60
```

--------------------------------

### Shallow copy before sort to avoid mutation

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/array/sort/index.md

Uses spread syntax to create a shallow copy so sort() does not mutate the original array.

```javascript
const numbers = [3, 1, 4, 1, 5];
// [...numbers] creates a shallow copy, so sort() does not mutate the original
const sorted = [...numbers].sort((a, b) => a - b);
sorted[0] = 10;
console.log(numbers[0]); // 3
```

--------------------------------

### Find an object using arrow function and destructuring

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/array/find/index.md

Uses an arrow function with parameter destructuring to find the object named "cherries" in an inventory array.

```javascript
const inventory = [
  { name: "apples", quantity: 2 },
  { name: "bananas", quantity: 0 },
  { name: "cherries", quantity: 5 },
];

const result = inventory.find(({ name }) => name === "cherries");

console.log(result); // { name: 'cherries', quantity: 5 }
```

--------------------------------

### Destructure an array into variables

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/operators/destructuring/index.md

Declares each element of an array as a separate variable using array destructuring.

```js
const arr = [1, 2, 3];
const [a, b, c] = arr;
// a = 1, b = 2, c = 3
```

--------------------------------

### Transform array elements using map()

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/scripting/loops/index.md

Applies a callback function to each item in an array and returns a new array with the transformed items.

```javascript
function toUpper(string) {
  return string.toUpperCase();
}

const cats = ["Leopard", "Serval", "Jaguar", "Tiger", "Caracal", "Lion"];

const upperCats = cats.map(toUpper);

console.log(upperCats);
// [ "LEOPARD", "SERVAL", "JAGUAR", "TIGER", "CARACAL", "LION" ]
```

```javascript
[ "LEOPARD", "SERVAL", "JAGUAR", "TIGER", "CARACAL", "LION" ]
```
