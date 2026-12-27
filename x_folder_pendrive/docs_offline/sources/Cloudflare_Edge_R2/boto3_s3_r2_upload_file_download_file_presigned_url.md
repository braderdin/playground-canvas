# boto3 — s3 r2 upload_file download_file presigned url

- Category: Cloudflare_Edge_R2
- Library ID: /boto/boto3
- Source: Context7 MCP

### Generate a presigned URL for an S3 object using generate_presigned_url

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-presigned-urls.rst

Generates a temporary presigned URL to share and download an S3 object. Configures the S3 client with Signature Version 4 (s3v4) and virtual-hosted style addressing.

```python
import logging
import boto3
from botocore.exceptions import ClientError
from botocore.config import Config


def create_presigned_url(
    bucket_name, object_name, region_name, expiration=3600
):
    """Generate a presigned URL to share an S3 object

    :param bucket_name: string
    :param object_name: string
    :param region_name: string
    :param expiration: Time in seconds for the presigned URL to remain valid
    :return: Presigned URL as string. If error, returns None.
    """

    # Generate a presigned URL for the S3 object
    s3_client = boto3.client(
        's3',
        region_name=region_name,
        config=Config(
            signature_version='s3v4',
            s3={'addressing_style': 'virtual'},
        ),
    )
    try:
        response = s3_client.generate_presigned_url(
            'get_object',
            Params={'Bucket': bucket_name, 'Key': object_name},
            ExpiresIn=expiration,
        )
    except ClientError as e:
        logging.error(e)
        return None

    # The response contains the presigned URL
    return response
```

--------------------------------

### Generate a presigned S3 POST URL using boto3

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-presigned-urls.rst

Generates a presigned S3 POST URL with expiration and optional upload conditions or fields. Returns a dictionary containing the upload URL and required form fields, or None if a ClientError occurs.

```python
import logging
import boto3
from botocore.exceptions import ClientError
from botocore.config import Config


def create_presigned_post(
    bucket_name,
    object_name,
    region_name,
    fields=None,
    conditions=None,
    expiration=3600,
):
    """Generate a presigned URL S3 POST request to upload a file

    :param bucket_name: string
    :param object_name: string
    :param region_name: string
    :param fields: Dictionary of prefilled form fields
    :param conditions: List of conditions to include in the policy
    :param expiration: Time in seconds for the presigned URL to remain valid
    :return: Dictionary with the following keys:
        url: URL to post to
        fields: Dictionary of form fields and values to submit with the POST
    :return: None if error.
    """

    # Generate a presigned S3 POST URL
    s3_client = boto3.client(
        's3',
        region_name=region_name,
        config=Config(
            signature_version='s3v4',
            s3={'addressing_style': 'virtual'},
        ),
    )
    try:
        response = s3_client.generate_presigned_post(
            bucket_name,
            object_name,
            Fields=fields,
            Conditions=conditions,
            ExpiresIn=expiration,
        )
    except ClientError as e:
        logging.error(e)
        return None

    # The response contains the presigned URL and required fields
    return response
```

--------------------------------

### Download an S3 object to a local file using download_file

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-example-download-file.rst

Downloads an object from an S3 bucket to a specified local filename using the S3 client.

```python
import boto3

s3 = boto3.client('s3')
s3.download_file('amzn-s3-demo-bucket', 'OBJECT_NAME', 'FILE_NAME')
```

--------------------------------

### Upload a file by path using upload_file

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-uploading-files.rst

Uploads a local file to an S3 bucket with automatic chunking for large files. Automatically derives the S3 object name from the file name if not explicitly provided and catches ClientError exceptions.

```python
import logging
import boto3
from botocore.exceptions import ClientError
import os


def upload_file(file_name, bucket, object_name=None):
    """Upload a file to an S3 bucket

    :param file_name: File to upload
    :param bucket: Bucket to upload to
    :param object_name: S3 object name. If not specified then file_name is used
    :return: True if file was uploaded, else False
    """

    # If S3 object_name was not specified, use file_name
    if object_name is None:
        object_name = os.path.basename(file_name)

    # Upload the file
    s3_client = boto3.client('s3')
    try:
        response = s3_client.upload_file(file_name, bucket, object_name)
    except ClientError as e:
        logging.error(e)
        return False
    return True
```

--------------------------------

### Upload a file to S3 using requests and a presigned POST URL

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-presigned-urls.rst

Demonstrates uploading a local file using a presigned POST URL and form fields with the requests library. Returns HTTP status code 204 upon successful upload.

```python
import requests  # To install: pip install requests

# Generate a presigned S3 POST URL
object_name = 'OBJECT_NAME'
response = create_presigned_post('amzn-s3-demo-bucket', object_name, 'us-east-1')
if response is None:
    exit(1)

# Demonstrate how another Python program can use the presigned URL to upload a file
with open(object_name, 'rb') as f:
    files = {'file': (object_name, f)}
    http_response = requests.post(response['url'], data=response['fields'], files=files)
# If successful, returns HTTP status code 204
logging.info(f'File upload HTTP status code: {http_response.status_code}')
```
