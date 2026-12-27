# minio — python client fput_object fget_object presigned_get_object bucket

- Category: Cloudflare_Edge_R2
- Library ID: /websites/min_io_aistor
- Source: Context7 MCP

### fget_object(bucket_name, object_name, file_path, request_headers=None, ssec=None, version_id=None, extra_query_params=None, tmp_file_path=None)

Source: https://docs.min.io/aistor/developers/sdk/python/api

Downloads data of an object to a file. Supports optional headers, server-side encryption, version ID, extra query parameters, and a temporary file path.

```APIDOC
## fget_object(bucket_name, object_name, file_path, request_headers=None, ssec=None, version_id=None, extra_query_params=None, tmp_file_path=None)

### Description
Downloads data of an object to file.

### Method
fget_object

### Parameters
- **bucket_name** (_str_) - Required - Name of the bucket.
- **object_name** (_str_) - Required - Object name in the bucket.
- **file_path** (_str_) - Required - Name of file to download.
- **request_headers** (_dict_) - Optional - Any additional headers to be added with GET request.
- **ssec** (_SseCustomerKey_) - Optional - Server-side encryption customer key.
- **version_id** (_str_) - Optional - Version-ID of the object.
- **extra_query_params** (_dict_) - Optional - Extra query parameters for advanced usage.
- **tmp_file_path** (_str_) - Optional - Path to a temporary file.

### Return Value
Object information as _Object_.

### Example
```python
# Download data of an object.
client.fget_object("my-bucket", "my-object", "my-filename")

# Download data of an object of version-ID.
client.fget_object(
    "my-bucket", "my-object", "my-filename",
    version_id="dfbd25b3-abec-4184-a4e8-5a35a5c1174d",
)

# Download data of an SSE-C encrypted object.
client.fget_object(
    "my-bucket", "my-object", "my-filename",
    ssec=SseCustomerKey(b"32byteslongsecretkeymustprovided"),
)
```
```

--------------------------------

### presigned_get_object(bucket_name, object_name, expires=timedelta(days=7), response_headers=None, request_date=None, version_id=None, extra_query_params=None)

Source: https://docs.min.io/aistor/developers/sdk/python/api

Generates a presigned URL to download an object with configurable expiry and optional custom request parameters.

```APIDOC
## presigned_get_object(bucket_name, object_name, expires=timedelta(days=7), response_headers=None, request_date=None, version_id=None, extra_query_params=None)

### Description
Get presigned URL of an object to download its data with expiry time and custom request parameters.

### Method
presigned_get_object

### Parameters
- **bucket_name** (_str_) - Required - Name of the bucket.
- **object_name** (_str_) - Required - Object name in the bucket.
- **expires** (_datetime.timedelta_) - Optional - Expiry in seconds; defaults to 7 days.
- **response_headers** (_dict_) - Optional - Optional response_headers argument to specify response fields like date, size, type of file, data about server, etc.
- **request_date** (_datetime.datetime_) - Optional - Optional request_date argument to specify a different request date. Default is current date.
- **version_id** (_str_) - Optional - Version ID of the object.
- **extra_query_params** (_dict_) - Optional - Extra query parameters for advanced usage.

### Return Value
- URL string

### Example
```python
# Get presigned URL string to download 'my-object' in
# 'my-bucket' with default expiry (i.e. 7 days).
url = client.presigned_get_object("my-bucket", "my-object")
print(url)

# Get presigned URL string to download 'my-object' in
# 'my-bucket' with two hours expiry.
url = client.presigned_get_object(
    "my-bucket", "my-object", expires=timedelta(hours=2),
)
print(url)
```
```

--------------------------------

### fput_object

Source: https://docs.min.io/aistor/developers/sdk/python/api

###  fput_object(bucket_name, object_name, file_path, content_type=“application/octet-stream”, metadata=None, sse=None, progress=None, part_size=0, num_parallel_uploads=3, tags=None, retention=None, legal_hold=False) 
Uploads data from a file to an object in a bucket.
Param | Type | Description  
---|---|---  
`bucket_name` | _str_ | Name of the bucket.  
`object_name` | _str_ | Object name in the bucket.  
`file_path` | _str_ | Name of file to upload.  
`content_type` | _str_ | Content type of the object.  
`metadata` | _dict_ | Any additional metadata to be uploaded along with your PUT request.  
`sse` | _Sse_ | Server-side encryption.  
`progress` | _threading_ | A progress object.  
`part_size` | _int_ | Multipart part size.  
`tags` | _Tags_ | Tags for the object.  
`retention` | _Retention_ | Retention configuration.  
`legal_hold` | _bool_ | Flag to set legal hold for the object.  
**Return Value**
Return  
---  
_ObjectWriteResult_ object.  
**Example**
```
# Upload data.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with content-type.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    content_type="application/csv",
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with metadata.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    metadata={"My-Project": "one"},
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with customer key type of server-side encryption.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    sse=SseCustomerKey(b"32byteslongsecretkeymustprovided"),
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with KMS type of server-side encryption.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    sse=SseKMS("KMS-KEY-ID", {"Key1": "Value1", "Key2": "Value2"}),
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with S3 type of server-side encryption.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    sse=SseS3(),
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with tags, retention and legal-hold.
date = datetime.utcnow().replace(
    hour=0, minute=0, second=0, microsecond=0,
) + timedelta(days=30)
tags = Tags(for_object=True)
tags["User"] = "jsmith"
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    tags=tags,
    retention=Retention(GOVERNANCE, date),
    legal_hold=True,
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

# Upload data with progress bar.
result = client.fput_object(
    "my-bucket", "my-object", "my-filename",
    progress=Progress(),
)
print(
    "created {0} object; etag: {1}, version-id: {2}".format(
        result.object_name, result.etag, result.version_id,
    ),
)

```

--------------------------------

### fget_object

Source: https://docs.min.io/aistor/developers/sdk/python/api

###  fget_object(bucket_name, object_name, file_path, request_headers=None, ssec=None, version_id=None, extra_query_params=None, tmp_file_path=None) 
Downloads data of an object to file.
**Parameters**
Param | Type | Description  
---|---|---  
`bucket_name` | _str_ | Name of the bucket.  
`object_name` | _str_ | Object name in the bucket.  
`file_path` | _str_ | Name of file to download.  
`request_headers` | _dict_ | Any additional headers to be added with GET request.  
`ssec` | _SseCustomerKey_ | Server-side encryption customer key.  
`version_id` | _str_ | Version-ID of the object.  
`extra_query_params` | _dict_ | Extra query parameters for advanced usage.  
`tmp_file_path` | _str_ | Path to a temporary file.  
**Return Value**
Return  
---  
Object information as _Object_  
**Example**
```
# Download data of an object.
client.fget_object("my-bucket", "my-object", "my-filename")

# Download data of an object of version-ID.
client.fget_object(
    "my-bucket", "my-object", "my-filename",
    version_id="dfbd25b3-abec-4184-a4e8-5a35a5c1174d",
)

# Download data of an SSE-C encrypted object.
client.fget_object(
    "my-bucket", "my-object", "my-filename",
    ssec=SseCustomerKey(b"32byteslongsecretkeymustprovided"),
)

```

--------------------------------

### presigned_get_object(bucket_name, object_name, expires=timedelta(days=7), response_headers=None, request_date=None, version_id=None, extra_query_params=None)

Source: https://docs.min.io/aistor/developers/sdk/python/api

###  presigned_get_object(bucket_name, object_name, expires=timedelta(days=7), response_headers=None, request_date=None, version_id=None, extra_query_params=None) 
Get presigned URL of an object to download its data with expiry time and custom request parameters.
**Parameters**
Param | Type | Description  
---|---|---  
`bucket_name` | _str_ | Name of the bucket.  
`object_name` | _str_ | Object name in the bucket.  
`expires` | _datetime.timedelta_ | Expiry in seconds; defaults to 7 days.  
`response_headers` | _dict_ | Optional response_headers argument to specify response fields like date, size, type of file, data about server, etc.  
`request_date` | _datetime.datetime_ | Optional request_date argument to specify a different request date. Default is current date.  
`version_id` | _str_ | Version ID of the object.  
`extra_query_params` | _dict_ | Extra query parameters for advanced usage.  
**Return Value**
Return  
---  
URL string  
**Example**
```
# Get presigned URL string to download 'my-object' in
# 'my-bucket' with default expiry (i.e. 7 days).
url = client.presigned_get_object("my-bucket", "my-object")
print(url)

# Get presigned URL string to download 'my-object' in
# 'my-bucket' with two hours expiry.
url = client.presigned_get_object(
    "my-bucket", "my-object", expires=timedelta(hours=2),
)
print(url)

```
