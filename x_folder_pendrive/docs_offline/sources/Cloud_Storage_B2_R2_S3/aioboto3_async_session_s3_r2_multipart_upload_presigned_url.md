# aioboto3 — async session s3 r2 multipart upload presigned url

- Category: Cloud_Storage_B2_R2_S3
- Library ID: /terricain/aioboto3
- Source: Context7 MCP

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

### Multipart upload (create_multipart_upload/upload_part/complete_multipart_upload) on the custom-endpoint client

Source: https://github.com/terricain/aioboto3/blob/main/tests/test_s3.py

Forcing a multipart threshold via S3TransferConfig makes upload_fileobj drive create_multipart_upload, upload_part and complete_multipart_upload; this test runs that whole flow against the custom-endpoint client and asserts complete_multipart_upload is invoked with all uploaded parts (and any requested per-part checksums).

```python
@pytest.mark.parametrize('checksum_algo', ['CRC32', 'SHA1', None])
@pytest.mark.asyncio
async def test_s3_upload_fileobj_async_multipart_completes_with_checksum_on_parts(
    s3_client, bucket_name, region, checksum_algo):
    """This test verifies that when performing a multipart upload with a checksum algorithm:
    1. Each uploaded part includes the specified checksum type (e.g. CRC32 or SHA1)
    2. The complete_multipart_upload call receives all part checksums correctly

    Note that moto does not use checksums properly, hence unittest.mock was used to
    test the call args of `complete_multipart_upload`
    """
    await s3_client.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={'LocationConstraint': region})

    data = b'Hello World\n'

    tmpfile = tempfile.NamedTemporaryFile(delete=False)
    tmpfile.close()
    async with aiofiles.open(tmpfile.name, mode='wb') as fpw:
        await fpw.write(data)

    mock_complete_multipart_upload = AsyncMock()
    s3_client.complete_multipart_upload = mock_complete_multipart_upload
    async with aiofiles.open(tmpfile.name, mode='rb') as fpr:
        config = S3TransferConfig(multipart_threshold=4)

        upload_fileobj_kwargs = {}
        if checksum_algo:
            upload_fileobj_kwargs = {'ExtraArgs': {'ChecksumAlgorithm': checksum_algo}}
        await s3_client.upload_fileobj(fpr, bucket_name, 'test_file', Config=config, **upload_fileobj_kwargs)

    mock_complete_multipart_upload.assert_called_once()
    args, kwargs = mock_complete_multipart_upload.call_args
    parts = kwargs['MultipartUpload']['Parts']
    if checksum_algo:
        expected_checksum_key = 'Checksum' + checksum_algo
        for part in parts:
            assert expected_checksum_key in part
    else:
        for part in parts:
            for key in part:
                assert not key.startswith('Checksum')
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
