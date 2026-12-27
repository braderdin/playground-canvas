# mdn-web-docs — javascript urlsearchparams regexp named capture groups

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Syntax for named capturing group

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/regular_expressions/named_capturing_group/index.md

Defines a named capturing group in a regular expression. The name must be a valid identifier and the pattern can be any regex pattern.

```regex
(?<name>pattern)
```

--------------------------------

### Web/JavaScript/Reference/Regular_expressions/Named_capturing_group

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/regular_expressions/named_capturing_group/index.md

A **named capturing group** is a particular kind of [capturing group](/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Capturing_group) that allows you to give a name to the group. The group's matching result can later be identified by this name instead of by its index in the pattern.

--------------------------------

### Web/JavaScript/Reference/Regular_expressions/Named_capturing_group > Description

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/regular_expressions/named_capturing_group/index.md

Named capturing groups can be used just like capturing groups — they also have their match index in the result array, and they can be referenced through `\1`, `\2`, etc. The only difference is that they can be _additionally_ referenced by their name. The information of the capturing group's match can be accessed through:

- The `groups` property of the return value of {{jsxref("RegExp.prototype.exec()")}}, or {{jsxref("String.prototype.match()")}} when the regex does not have the `g` flag
- The `groups` property of each match array yielded by the iterator returned by {{jsxref("String.prototype.matchAll()")}}
- The `groups` parameter of the {{jsxref("String.prototype.replace()")}} and {{jsxref("String.prototype.replaceAll()")}} methods' `replacement` callback function
- [Named backreferences](/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_backreference) within the same pattern

--------------------------------

### Use match() with named capturing groups

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/global_objects/string/match/index.md

Captures "fox" or "cat" into a group named animal using a named capturing group. Access the captured value via found.groups.animal.

```javascript
const paragraph = "The quick brown fox jumps over the lazy dog. It barked.";

const capturingRegex = /(?<animal>fox|cat) jumps over/;
const found = paragraph.match(capturingRegex);
console.log(found.groups); // {animal: "fox"}
```

--------------------------------

### Match two words using named capturing groups

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/regular_expressions/groups_and_backreferences/index.md

Uses named capturing groups to remember matched words, allowing access by name. The `g` flag matches all occurrences.

```javascript
const personList = `First_Name: John, Last_Name: Doe
First_Name: Jane, Last_Name: Smith`;

const regexpNames =
  /First_Name: (?<firstName>\w+), Last_Name: (?<lastName>\w+)/g;
for (const match of personList.matchAll(regexpNames)) {
  console.log(`Hello ${match.groups.firstName} ${match.groups.lastName}`);
}
```
