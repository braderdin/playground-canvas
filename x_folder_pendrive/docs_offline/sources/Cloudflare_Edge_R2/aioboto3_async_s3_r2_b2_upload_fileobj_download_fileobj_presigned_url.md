# aioboto3 — async s3 r2 b2 upload_fileobj download_fileobj presigned url

- Category: Cloudflare_Edge_R2
- Library ID: /terricain/aioboto3
- Source: Context7 MCP

### Upload file to S3 using aioboto3

Source: https://github.com/terricain/aioboto3/blob/main/docs/usage.rst

Uploads a file from a local path to an S3 bucket using aioboto3's client. The function returns the S3 URI or an empty string on failure. Requires an aioboto3 session and an open file object.

```python3
async def upload(
    suite: str,
    release: str,
    filename: str,
    staging_path: Path,
    bucket: str,
) -> str:
    blob_s3_key = f"{suite}/{release}/{filename}"

    session = aioboto3.Session()
    async with session.client("s3") as s3:
        try:
            with staging_path.open("rb") as spfp:
                LOG.info(f"Uploading {blob_s3_key} to s3")
                await s3.upload_fileobj(spfp, bucket, blob_s3_key)
                LOG.info(f"Finished Uploading {blob_s3_key} to s3")
        except Exception as e:
            LOG.error(f"Unable to s3 upload {staging_path} to {blob_s3_key}: {e} ({type(e)})")
            return ""

    return f"s3://{blob_s3_key}"
```

--------------------------------

### Create an aioboto3 S3 client pointing at a custom endpoint

Source: https://github.com/terricain/aioboto3/blob/main/tests/conftest.py

The s3_client test fixture shows the canonical way to use a custom S3-compatible endpoint (here the moto mock server, but the same endpoint_url argument works for MinIO/LocalStack etc.): build an aioboto3 Session, then open session.client('s3', ...) with endpoint_url set, and await the standard S3 operations (put_object, upload_fileobj, delete_object, multipart calls, etc.) on it.

```python
@pytest_asyncio.fixture
async def s3_client(request, region: str, config: AioConfig, moto_server: str, bucket_name: str) -> "S3":
    session = Session(region_name=region, **moto_config())

    async with session.client('s3', region_name=region, endpoint_url=moto_server, config=config) as client:
        yield client
```

--------------------------------

### README.rst

Source: https://github.com/terricain/aioboto3/blob/main/README.rst

As this library literally wraps boto3, its inevitable that some things won't magically be async.

Fixed:

- ``s3_client.download_file*``  This is performed by the s3transfer module. -- Patched with get_object
- ``s3_client.upload_file*``  This is performed by the s3transfer module. -- Patched with custom multipart upload
- ``s3_client.copy``  This is performed by the s3transfer module. -- Patched to use get_object -> upload_fileobject
- ``dynamodb_resource.Table.batch_writer``  This now returns an async context manager which performs the same function
- Resource waiters - You can now await waiters which are part of resource objects, not just client waiters, e.g. ``await dynamodbtable.wait_until_exists()``
- Resource object properties are normally autoloaded, now they are all co-routines and the metadata they come from will be loaded on first await and then cached thereafter.
- S3 Bucket.objects object now works and has been asyncified. Examples here - https://aioboto3.readthedocs.io/en/latest/usage.html#s3-resource-objects

--------------------------------

### Things that either dont work or have been patched

Source: https://github.com/terricain/aioboto3/blob/main/docs/readme.rst

## Things that either dont work or have been patched

As this library literally wraps boto3, its inevitable that some things won’t magically be async.

Fixed:

- `s3_client.download_file*`  This is performed by the s3transfer module. – Patched with get_object
- `s3_client.upload_file*`  This is performed by the s3transfer module. – Patched with custom multipart upload
- `s3_client.copy`  This is performed by the s3transfer module. – Patched to use get_object -> upload_fileobject
- `dynamodb_resource.Table.batch_writer`  This now returns an async context manager which performs the same function
- Resource waiters - You can now await waiters which are part of resource objects, not just client waiters, e.g. `await dynamodbtable.wait_until_exists()`
- Resource object properties are normally autoloaded, now they are all co-routines and the metadata they come from will be loaded on first await and then cached thereafter.
- S3 Bucket.objects object now works and has been asyncified. Examples here - [https://aioboto3.readthedocs.io/en/latest/usage.html#s3-resource-objects](https://aioboto3.readthedocs.io/en/latest/usage.html#s3-resource-objects)

--------------------------------

### Async AWS SDK for Python

Source: https://github.com/terricain/aioboto3/blob/main/README.rst

Updating to aiobotocore 1.0.1 also brings with it support for running inside EKS as well as asyncifying ``get_presigned_url``
