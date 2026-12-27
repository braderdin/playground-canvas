# cypress — cy.visit cy.get intercept fixtures commands e2e

- Category: IDE_Testing_Packaging_Infra
- Library ID: /cypress-io/cypress-documentation
- Source: Context7 MCP

===============
LIBRARY RULES
===============
From library maintainers:
- Select elements with dedicated `data-*` attributes, such as `cy.get('[data-cy=submit]')`. Do not select on `id`, `class`, `tag` or text content, which change as styles and copy change.
- Log in programmatically and wrap it in `cy.session()` so the session is cached and restored between tests. Do not drive the login UI in every test.
- Never use `cy.wait(<number>)` to wait for the application. Alias the network request with `cy.intercept()` and `cy.wait('@alias')`, or assert on the state you expect — Cypress commands already retry.
- Cypress commands are asynchronous and return a chainer, not a value. `const btn = cy.get('button')` does not work; use `.then()`, `cy.wrap()` or an alias with `cy.get('@alias')` instead.
- Keep every test independent. A test must pass when run on its own with `it.only`, and must not depend on state left behind by a previous test.
- Clean up state in `beforeEach` rather than in `after` or `afterEach`. Leaving state behind after a run is intentional — it lets you debug the application in the state the test left it.
- Set `baseUrl` in the Cypress config and use relative paths in `cy.visit()` and `cy.request()`.
- Test only the application you control. Instead of visiting third-party sites or logging in through a social provider's UI, use `cy.request()` or `cy.origin()` where cross-origin interaction is unavoidable.
- Keep secrets out of the spec bundle and out of source control. Read them with `cy.env()`, and supply them via `CYPRESS_*` environment variables in CI.
- Start the web server before running Cypress, as a separate process — do not start it from inside a test with `cy.exec()` or `cy.task()`.



### Stub an endpoint with a recorded fixture

Source: https://github.com/cypress-io/cypress-documentation/blob/main/docs/app/write-tests/api-testing.mdx

Use cy.intercept to stub an endpoint with a recorded fixture, making UI tests fast and deterministic against a real server payload. The test waits for the intercepted request and then checks the number of product cards against the fixture data.

```javascript
it('renders every product in the catalog', () => {
  cy.intercept('GET', '/products', { fixture: 'products.json' }).as('products')

  cy.visit('/catalog')
  cy.wait('@products')

  cy.fixture('products').then((products) => {
    cy.get('[data-cy="product-card"]').should('have.length', products.length)
  })
})
```

--------------------------------

### Notes > Intercept requests your app makes before `cy.visit()` resolves

Source: https://github.com/cypress-io/cypress-documentation/blob/main/docs/api/commands/visit.mdx

A common need is to visit a page and stub the requests your app makes as soon as
it starts. You might expect this to work:

```javascript
// this code may not work depending on implementation
cy.visit('/#/app')
cy.intercept('GET', '/users/**', { fixture: 'users.json' })
```

If your app makes a request while it starts up, the code above can miss it.
`cy.visit()` resolves once the page fires its `load` event, and Cypress doesn't
process the [`cy.intercept()`](/api/commands/intercept) command until _after_
that.

By then, many apps have already begun routing, initializing, and sending
requests, so Cypress registers the route too late to catch them.

Reverse the order of the commands:

```javascript
// this code is probably what you want
cy.intercept('GET', '/users/**', { fixture: 'users.json' }).as('getUsers')
cy.visit('/#/app')
cy.wait('@getUsers')
```

Routes you register before `cy.visit()` are already active when the page starts
loading, so they catch the requests your app makes as soon as it runs.

--------------------------------

### Load a fixture in beforeEach() and read it with cy.get()

Source: https://github.com/cypress-io/cypress-documentation/blob/main/docs/api/commands/fixture.mdx

Loads a fixture in a beforeEach() hook and reads the alias with cy.get(). This works with arrow functions, unlike the this context. Cypress clears aliases between tests.

```javascript
describe('User list', () => {
  beforeEach(() => {
    cy.fixture('users').as('users')
  })

  it('shows a row for every user', () => {
    cy.visit('/users')
    cy.get('@users').then((users) => {
      cy.get('[data-cy="user-row"]').should('have.length', users.length)
    })
  })
})
```

--------------------------------

### Stub a network response with fixture data

Source: https://github.com/cypress-io/cypress-documentation/blob/main/docs/api/commands/fixture.mdx

Uses cy.fixture() to load fixture data and cy.intercept() to stub a GET request. The fixture data is passed as the response body.

```javascript
cy.fixture('users').then((json) => {
  cy.intercept('GET', '/users/**', json)
})
```

--------------------------------

### Serve a fixture directly from cy.intercept()

Source: https://github.com/cypress-io/cypress-documentation/blob/main/docs/api/commands/fixture.mdx

Pass the fixture path as the `fixture` property of a `StaticResponse` to `cy.intercept()` to serve it without a `cy.fixture()` call. The Command Log's Routes panel lists the route as stubbed, and each request it answers appears in the test body without a live server behind it.

```javascript
cy.intercept('GET', '/users/**', { fixture: 'users' })
```
