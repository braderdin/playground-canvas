# firebase — firestore auth storage admin sdk python javascript

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/firebase_google
- Source: Context7 MCP

### Initialize Admin SDK and get default bucket in Python

Source: https://firebase.google.com/docs/storage/admin/start

Initialize the Firebase Admin SDK with a default storage bucket and retrieve an authenticated bucket reference. The bucket name must not include the gs:// prefix.

```python
import firebase_admin
from firebase_admin import credentials
from firebase_admin import storage

cred = credentials.Certificate('path/to/serviceAccountKey.json')
firebase_admin.initialize_app(cred, {
    'storageBucket': 'PROJECT_ID.firebasestorage.app'
})

bucket = storage.bucket()

# 'bucket' is an object defined in the google-cloud-storage Python library.
# See https://googlecloudplatform.github.io/google-cloud-python/latest/storage/buckets.html
# for more details.
```

--------------------------------

### Initialize Cloud Firestore > Python > Initialize on your own server

Source: https://firebase.google.com/docs/firestore/enterprise/quickstart-server

- **Initialize on your own server**


  To use the Firebase Admin SDK on your own server, use a
  [service account](https://cloud.google.com/compute/docs/authentication).

  Go to
  [**IAM \& admin \> Service accounts**](https://console.cloud.google.com/iam-admin/serviceaccounts)
  in the Google Cloud console. Generate a new private key and save the JSON
  file. Then use the file to initialize the SDK:

  ```python
  import firebase_admin
  from firebase_admin import credentials
  from firebase_admin import firestore

  # Use a service account.
  cred = credentials.Certificate('path/to/serviceAccount.json')

  app = firebase_admin.initialize_app(cred)

  db = firestore.client()
  ```

--------------------------------

### Initialize Cloud Firestore on Google Cloud with Python using application default credentials

Source: https://firebase.google.com/docs/firestore/quickstart-server

Use this to initialize the Cloud Firestore Python SDK on Google Cloud with an existing application default credential.

```python
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Use the application default credentials.
cred = credentials.ApplicationDefault()

firebase_admin.initialize_app(cred)
db = firestore.client()
```

--------------------------------

### Write to Firestore from a Cloud Function using the Admin SDK in Python

Source: https://firebase.google.com/docs/firestore/extend-with-functions-2nd-gen

Use the Firebase Admin SDK to read and write Firestore data from a Cloud Function. The Admin SDK bypasses security rules and can access any part of the database.

```python
from firebase_admin import firestore, initialize_app
import google.cloud.firestore

initialize_app()

@on_document_written(document="some/doc")
def myfunction(event: Event[Change[DocumentSnapshot | None]]) -> None:
  firestore_client: google.cloud.firestore.Client = firestore.client()
  firestore_client.document("another/doc").set({
      # ...
  })
```

--------------------------------

### Set up your development environment > Python

Source: https://firebase.google.com/docs/firestore/enterprise/quickstart-server

1. Add the Firebase Admin SDK to your Python app:

   ```python
   pip install --upgrade firebase-admin
   ```
2. Follow the instructions below to initialize Cloud Firestore with the proper credentials in your environment.
