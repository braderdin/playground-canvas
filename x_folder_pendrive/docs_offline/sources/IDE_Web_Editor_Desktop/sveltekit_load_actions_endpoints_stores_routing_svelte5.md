# sveltekit — load actions endpoints stores routing svelte5

- Category: IDE_Web_Editor_Desktop
- Library ID: /sveltejs/kit
- Source: Context7 MCP

### Valid exports per route file (+page.ts, +page.server.ts, +server.ts API endpoints)

Source: https://github.com/sveltejs/kit/blob/main/packages/kit/src/utils/exports.js

The route-file validator maps which symbols may be exported from each routing file: +layout/+page (load, prerender, csr, ssr, trailingSlash, config, entries), +page.server (adds actions), and +server (HTTP verb handlers GET/POST/PATCH/PUT/DELETE/OPTIONS/HEAD/QUERY as API endpoints plus prerender/trailingSlash/config/entries). The .ts extension is derived from the actual file extension, so the same rules apply to +page.ts, +page.server.ts, +server.ts, etc.

```javascript
// ...
/**
 * Returns the route files in which `key` is a valid export
 * @param {string} key
 * @param {string} ext
 * @returns {string[]}
 */
function valid_locations(key, ext = '.js') {
	const locations = [];

	if (valid_layout_exports.has(key)) {
		locations.push(`+layout${ext}`);
	}

	if (valid_page_exports.has(key)) {
		locations.push(`+page${ext}`);
	}

	if (valid_layout_server_exports.has(key)) {
		locations.push(`+layout.server${ext}`);
	}

	if (valid_page_server_exports.has(key)) {
		locations.push(`+page.server${ext}`);
	}

	if (valid_server_exports.has(key)) {
		locations.push(`+server${ext}`);
	}

	return locations;
}

const valid_layout_exports = new Set([
	'load',
	'prerender',
	'csr',
	'ssr',
	'trailingSlash',
	'config'
]);
const valid_page_exports = new Set([...valid_layout_exports, 'entries']);
const valid_layout_server_exports = new Set([...valid_layout_exports]);
const valid_page_server_exports = new Set([...valid_layout_server_exports, 'actions', 'entries']);
const valid_server_exports = new Set([
	'GET',
	'POST',
	'PATCH',
	'PUT',
	'DELETE',
	'OPTIONS',
	'HEAD',
	'QUERY',
	'fallback',
	'prerender',
	'trailingSlash',
	'config',
	'entries'
]);
```

--------------------------------

### +page > +page.server.js

Source: https://github.com/sveltejs/kit/blob/main/documentation/docs/20-core-concepts/10-routing.md

If your `load` function can only run on the server — for example, if it needs to fetch data from a database or you need to access private [environment variables](environment-variables) like API keys — then you can rename `+page.js` to `+page.server.js` and change the `PageLoad` type to `PageServerLoad`.

During client-side navigation, SvelteKit will load this data from the server, which means that the returned value must be serializable using [devalue](https://github.com/rich-harris/devalue). See [`load`](load) for full details of the API.

Like `+page.js`, `+page.server.js` can export [page options](page-options) — `prerender`, `ssr` and `csr`.

A `+page.server.js` file can also export _actions_. If `load` lets you read data from the server, `actions` let you write data _to_ the server using the `<form>` element. To learn how to use them, see the [form actions](form-actions) section.

--------------------------------

### Action with load function and form data

Source: https://github.com/sveltejs/kit/blob/main/documentation/docs/20-core-concepts/30-form-actions.md

Each action receives a RequestEvent, allowing reading data with request.formData(). The load function reads a cookie, and the login action sets a session cookie and returns success data.

```javascript
/// file: src/routes/login/+page.server.js
// @filename: ambient.d.ts
declare module '#lib/server/db.js';

// @filename: index.js
// ---cut---
import * as db from '#lib/server/db.js';

/** @type {import('./$types').PageServerLoad} */
export async function load({ cookies }) {
	const user = await db.getUserFromSession(cookies.get('sessionid'));
	return { user };
}

/** @satisfies {import('./$types').Actions} */
export const actions = {
	login: async ({ cookies, request }) => {
		const data = await request.formData();
		const email = data.get('email');
		const password = data.get('password');

		const user = await db.getUser(email);
		cookies.set('sessionid', await db.createSession(user));

		return { success: true };
	},
	register: async (event) => {
		// TODO register the user
	}
};
```

--------------------------------

### POST request with fetch and +server.js handler

Source: https://github.com/sveltejs/kit/blob/main/documentation/docs/20-core-concepts/30-form-actions.md

Shows a client-side fetch POST to a +server.js endpoint as an alternative to form actions. The +server.js file exports a POST function typed as RequestHandler.

```svelte
<!--- file: src/routes/send-message/+page.svelte --->
<script>
	function rerun() {
		fetch('/api/ci', {
			method: 'POST'
		});
	}
</script>

<button onclick={rerun}>Rerun CI</button>
```

```js
// @errors: 2355 1360 2322
/// file: src/routes/api/ci/+server.js
/** @type {import('./$types').RequestHandler} */
export function POST() {
	// do something
}
```

--------------------------------

### +layout > +layout.js

Source: https://github.com/sveltejs/kit/blob/main/documentation/docs/20-core-concepts/10-routing.md

### +layout.js

Just like `+page.svelte` loading data from `+page.js`, your `+layout.svelte` component can get data from a [`load`](load) function in `+layout.js`.

```js
/// file: src/routes/settings/+layout.js
/** @type {import('./$types').LayoutLoad} */
export function load() {
	return {
		sections: [
			{ slug: 'profile', title: 'Profile' },
			{ slug: 'notifications', title: 'Notifications' }
		]
	};
}
```

If a `+layout.js` exports [page options](page-options) — `prerender`, `ssr` and `csr` — they will be used as defaults for child pages.

Data returned from a layout's `load` function is also available to all its child pages:

```svelte
<!--- file: src/routes/settings/profile/+page.svelte --->
<script>
	/** @type {import('./$types').PageProps} */
	let { data } = $props();

	console.log(data.sections); // [{ slug: 'profile', title: 'Profile' }, ...]
</script>
```

> [!NOTE] Often, layout data is unchanged when navigating between pages. SvelteKit will intelligently rerun [`load`](load) functions when necessary.
