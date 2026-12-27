# b2sdk — backblaze b2 python sdk authorize_account upload download bucket

- Category: Cloudflare_Edge_R2
- Library ID: /websites/deepwiki_backblaze_b2-sdk-python
- Source: Context7 MCP

### Authorize B2 account with B2Api

Source: https://deepwiki.com/Backblaze/b2-sdk-python/1.1-getting-started-and-installation

Initialize InMemoryAccountInfo and B2Api, then authorize with application key ID and key. Uses AuthInfoCache for bucket name-to-ID mappings.

```python
from b2sdk.v3 import B2Api, InMemoryAccountInfo, AuthInfoCache
 
# 1. Initialize storage for account info
info = InMemoryAccountInfo()
 
# 2. Initialize the API object
# AuthInfoCache is used to cache bucket name-to-ID mappings
b2_api = B2Api(info, cache=AuthInfoCache(info))
 
# 3. Authorize
# realm is typically "production"
b2_api.authorize_account("production", application_key_id, application_key)
```

--------------------------------

### Upload a Local File with upload_local_file

Source: https://deepwiki.com/Backblaze/b2-sdk-python/1.1-getting-started-and-installation

Upload a local file to a bucket using the upload_local_file method. The SDK automatically selects between the standard upload and Large File APIs based on the server's absoluteMinimumPartSize. Provide local path, remote file name, and optional file info metadata.

```python
local_path = '/path/to/file.txt'
b2_file_name = 'remote_file.txt'
file_info = {'customer-id': '12345'}
 
bucket.upload_local_file(
    local_file=local_path,
    file_name=b2_file_name,
    file_infos=file_info
)
```

--------------------------------

### Download a File by Name and Save to Disk

Source: https://deepwiki.com/Backblaze/b2-sdk-python/1.1-getting-started-and-installation

Download a file from a bucket using its name. The returned DownloadVersion object provides a save_to method to write the content to a local destination path.

```python
download_dest = '/path/to/downloaded_file.txt'
downloaded_file = bucket.download_file_by_name(b2_file_name)
downloaded_file.save_to(download_dest)
```

--------------------------------

### Create and Retrieve a Bucket with B2Api

Source: https://deepwiki.com/Backblaze/b2-sdk-python/1.1-getting-started-and-installation

Use the B2Api facade to create a new bucket with a unique name and privacy setting, or retrieve an existing bucket by name. The bucket object is the primary handle for file operations.

```python
# Create a bucket
bucket = b2_api.create_bucket("my-unique-bucket-name", "allPrivate")
 
# Retrieve an existing bucket
bucket = b2_api.get_bucket_by_name("my-unique-bucket-name")
```

--------------------------------

### B2Api.create_bucket(name, type, ...)

Source: https://deepwiki.com/Backblaze/b2-sdk-python/3.1-bucket-management

Creates a new bucket in the B2 account. Requires a bucket name and bucket type (e.g., allPublic or allPrivate). Returns a Bucket object.

```APIDOC
## B2Api.create_bucket(name, type, ...)

### Description
Creates a new bucket in the B2 account. Requires a bucket name and bucket type (e.g., allPublic or allPrivate). Returns a Bucket object.

### Method
create_bucket

### Endpoint
B2Api.create_bucket(name, type, ...)

### Parameters
- **name** (string) - Required - The name of the bucket.
- **type** (string) - Required - The bucket type, e.g., `allPublic` or `allPrivate`.

### Response
Returns a `Bucket` object representing the newly created bucket.
```
