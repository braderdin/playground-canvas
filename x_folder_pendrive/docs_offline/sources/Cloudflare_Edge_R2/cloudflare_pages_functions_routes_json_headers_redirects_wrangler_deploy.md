# cloudflare-pages — functions _routes.json _headers _redirects wrangler deploy

- Category: Cloudflare_Edge_R2
- Library ID: /websites/developers_cloudflare_pages
- Source: Context7 MCP

### Functions invocation routes > Create a `_routes.json` file

Source: https://developers.cloudflare.com/pages/functions/routing/

Create a `_routes.json` file to control when your Function is invoked. It should be placed in the build directory of your project.

--------------------------------

### Example _routes.json excluding /build directory

Source: https://developers.cloudflare.com/pages/functions/routing/

Example of a _routes.json file that excludes routes inside the /build directory from invoking Functions, avoiding Functions invocation charges for those routes.

```json
{
	"version": 1,
	"include": ["/*"],
	"exclude": ["/build/*"]
}
```

--------------------------------

### Example _routes.json configuration

Source: https://developers.cloudflare.com/pages/functions/routing/

Example of a _routes.json file that invokes Functions on all routes. The file includes version, include, and exclude properties; exclude takes priority over include.

```json
{
	"version": 1,
	"include": ["/*"],
	"exclude": []
}
```

--------------------------------

### Functions invocation routes

Source: https://developers.cloudflare.com/pages/functions/routing/

On a purely static project, Pages offers unlimited free requests. However, once you add Functions on a Pages project, all requests by default will invoke your Function. To continue receiving unlimited free static requests, exclude your project's static routes by creating a `_routes.json` file. This file will be automatically generated if a `functions` directory is detected in your project when you publish your project with Pages CI or Wrangler.

--------------------------------

### Functions invocation routes > Create a `_routes.json` file > Example configuration

Source: https://developers.cloudflare.com/pages/functions/routing/

Below is another example of a `_routes.json` file. Any route inside the `/build` directory will not invoke the Function and will not incur a Functions invocation charge.

```json
{
	"version": 1,
	"include": ["/*"],
	"exclude": ["/build/*"]
}
```
