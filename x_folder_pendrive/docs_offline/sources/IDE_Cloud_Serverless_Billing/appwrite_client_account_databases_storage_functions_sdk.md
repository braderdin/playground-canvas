# appwrite — Client Account Databases Storage Functions sdk

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/appwrite_io
- Source: Context7 MCP

### useAppwrite

Source: https://appwrite.io/docs/products/auth/react

| Field | Type | Description |
| --- | --- | --- |
| `client` | `Client` | The Appwrite Web SDK `Client` configured by the provider. |
| `account` | `Account` | Web SDK `Account` service. |
| `avatars` | `Avatars` | Web SDK `Avatars` service. |
| `functions` | `Functions` | Web SDK `Functions` service. |
| `graphql` | `Graphql` | Web SDK `Graphql` service. |
| `locale` | `Locale` | Web SDK `Locale` service. |
| `messaging` | `Messaging` | Web SDK `Messaging` service. |
| `presences` | `Presences` | Web SDK `Presences` service. |
| `realtime` | `Realtime` | Web SDK `Realtime` service. |
| `storage` | `Storage` | Web SDK `Storage` service. |
| `tablesDB` | `TablesDB` | Web SDK `TablesDB` service. |
| `teams` | `Teams` | Web SDK `Teams` service. |
| `authenticated` | `boolean` | Whether the provider currently considers a user signed in. |
| `setAuthenticated` | `Dispatch<SetStateAction<boolean>>` | Update the authenticated flag manually. |
| `ssr.enabled` | `boolean` | Whether the provider was mounted with the `ssr` prop. |
| `ssr.basePath` | `string` | Mount path of the handler routes. |
| `ssr.session` | `string \| null` | Session secret read from the server cookie. |

--------------------------------

### Import Appwrite and Initialize Client

Source: https://appwrite.io/docs/quick-starts/refine

Add your Appwrite API endpoint and project ID to appwriteClient.ts. Creates the Appwrite client, account, and storage instances for use with Refine.

```ts
import { Account, Appwrite, Storage } from "@refinedev/appwrite";

const APPWRITE_URL = '<YOUR_API_ENDPOINT>'; // Replace with your Appwrite API Endpoint
const APPWRITE_PROJECT = "<PROJECT_ID>"; // Replace with your project ID

const appwriteClient = new Appwrite();

appwriteClient.setEndpoint(APPWRITE_URL).setProject(APPWRITE_PROJECT);
const account = new Account(appwriteClient);
const storage = new Storage(appwriteClient);

export { account, appwriteClient, storage };

```

--------------------------------

### Initialize SDK

Source: https://appwrite.io/docs/tutorials/nextjs-ssr-auth/step-3

Before you can use Appwrite, you need to create the Appwrite `Client` and set the project ID and endpoint.
The client is then used to create services like `Databases` and `Account`, so they all point to the same Appwrite project.

Create a function to build services you need in a file like `src/lib/server/appwrite.js` and **exporting the instances**.

--------------------------------

### Create session and admin clients in src/lib/server/appwrite.js

Source: https://appwrite.io/docs/tutorials/nextjs-ssr-auth/step-3

Defines `createSessionClient` and `createAdminClient` functions that build Appwrite `Client` instances with the project endpoint and ID from environment variables. The session client reads the `my-custom-session` cookie and throws an error if missing, then sets the session on the client. The admin client uses an API key. Both return an `account` getter for the `Account` service. Never share a `Client` instance between requests to avoid security vulnerabilities.

```js
// src/lib/server/appwrite.js
"use server";
import { Client, Account } from "node-appwrite";
import { cookies } from "next/headers";

export async function createSessionClient() {
  const client = new Client()
    .setEndpoint(process.env.NEXT_PUBLIC_APPWRITE_ENDPOINT)
    .setProject(process.env.NEXT_PUBLIC_APPWRITE_PROJECT);

  const session = (await cookies()).get("my-custom-session");
  if (!session || !session.value) {
    throw new Error("No session");
  }

  client.setSession(session.value);

  return {
    get account() {
      return new Account(client);
    },
  };
}

export async function createAdminClient() {
  const client = new Client()
    .setEndpoint(process.env.NEXT_PUBLIC_APPWRITE_ENDPOINT)
    .setProject(process.env.NEXT_PUBLIC_APPWRITE_PROJECT)
    .setKey(process.env.NEXT_APPWRITE_KEY);

  return {
    get account() {
      return new Account(client);
    },
  };
}
```

--------------------------------

### View File

Source: https://appwrite.io/docs/products/storage/upload-download

```client-flutter
import 'package:appwrite/appwrite.dart';

void main() { // Init SDK
  Client client = Client();
  Storage storage = Storage(client);

  client
    .setEndpoint('https://<REGION>.cloud.appwrite.io/v1') // Your API Endpoint
    .setProject('<PROJECT_ID>') // Your project ID
  ;
  // downloading file
  Future result = storage.getFileView(
    bucketId: '<BUCKET_ID>',
    fileId: '<FILE_ID>',
  ).then((bytes) {
    final file = File('path_to_file/filename.ext');
    file.writeAsBytesSync(bytes)
  }).catchError((error) {
      print(error.response);
  })
}

//displaying image preview
FutureBuilder(
  future: storage.getFileView(
    bucketId: '<BUCKET_ID>',
    fileId: '<FILE_ID>',
  ), //works for both public file and private file, for private files you need to be logged in
  builder: (context, snapshot) {
    return snapshot.hasData && snapshot.data != null
      ? Image.memory(
          snapshot.data,
        )
      : CircularProgressIndicator();
  },
);
```
