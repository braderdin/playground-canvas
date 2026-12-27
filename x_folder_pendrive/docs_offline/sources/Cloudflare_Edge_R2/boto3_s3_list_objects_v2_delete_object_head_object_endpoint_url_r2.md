# boto3 — s3 list_objects_v2 delete_object head_object endpoint_url r2

- Category: Cloudflare_Edge_R2
- Library ID: /boto/boto3
- Source: Context7 MCP

### Paginating list_objects_v2 with a PageIterator

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/paginators.rst

From the boto3 paginators guide: creates an S3 client, obtains the reusable list_objects_v2 Paginator via client.get_paginator(), and iterates pages with paginator.paginate() reading each page's 'Contents'. This directly answers the list_objects_v2 pagination portion of the question. Note: the repo's source does not define the put_object Body/ContentMD5/IfNoneMatch parameters or the head_object Metadata/ContentLength response fields — those client API details come from the botocore S3 service model that boto3 consumes at runtime, and no such code exists in this boto3 repo.

```python
    import boto3

    # Create a client
    client = boto3.client('s3', region_name='us-west-2')

    # Create a reusable Paginator
    paginator = client.get_paginator('list_objects_v2')

    # Create a PageIterator from the Paginator
    page_iterator = paginator.paginate(Bucket='amzn-s3-demo-bucket')

    for page in page_iterator:
        print(page['Contents'])

```

--------------------------------

### S3 ObjectSummary load via client.head_object

Source: https://github.com/boto/boto3/blob/develop/boto3/s3/inject.py

Shows how boto3's S3 resource calls the S3 client's head_object operation to populate an ObjectSummary/Object: it makes the head_object request with Bucket/Key, renames the ContentLength response field to Size, and stores the response as the resource's data. This directly demonstrates the S3 client head_object call and its return shape.

```python
def object_summary_load(self, *args, **kwargs):
    """
    Calls s3.Client.head_object to update the attributes of the ObjectSummary
    resource.
    """
    response = self.meta.client.head_object(
        Bucket=self.bucket_name, Key=self.key
    )
    if 'ContentLength' in response:
        response['Size'] = response.pop('ContentLength')
    self.meta.data = response
```

--------------------------------

### S3 client creation with explicit credentials and endpoint_url

Source: https://github.com/boto/boto3/blob/develop/boto3/session.py

The Session.client() method accepts explicit access keys, session token, and a custom endpoint_url (the mechanism for pointing a Boto3 S3 client at Cloudflare R2 or any S3-compatible endpoint) and forwards them to botocore's create_client. This directly answers how to construct an S3 client with explicit credentials and a custom endpoint URL.

```python
    def client(
        self,
        service_name,
        region_name=None,
        api_version=None,
        use_ssl=True,
        verify=None,
        endpoint_url=None,
        aws_access_key_id=None,
        aws_secret_access_key=None,
        aws_session_token=None,
        config=None,
        aws_account_id=None,
    ):
        # ...
        create_client_kwargs = {
            'region_name': region_name,
            'api_version': api_version,
            'use_ssl': use_ssl,
            'verify': verify,
            'endpoint_url': endpoint_url,
            'aws_access_key_id': aws_access_key_id,
            'aws_secret_access_key': aws_secret_access_key,
            'aws_session_token': aws_session_token,
            'config': config,
            'aws_account_id': aws_account_id,
        }
        if aws_account_id is None:
            # Remove aws_account_id for arbitrary
            # botocore version mismatches in AWS Lambda.
            del create_client_kwargs['aws_account_id']

        return self._session.create_client(
            service_name, **create_client_kwargs
        )
```

--------------------------------

### Amazon S3 examples

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-examples.rst

Boto3 clients and resources have an option to use a custom endpoint using the ``endpoint_url`` parameter as shown in the `Session Reference <https://docs.aws.amazon.com/boto3/latest/reference/core/session.html>`_ guide.
This overrides the default endpoint the client or resource will use.
Use caution when configuring this parameter as it can cause unintended behavior including S3 redirect issues.
See `Service-specific endpoints <https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html>`_ page in the *AWS SDK reference guide* for more information.

--------------------------------

### S3 guide note on custom endpoints

Source: https://github.com/boto/boto3/blob/develop/docs/source/guide/s3-examples.rst

The S3 developer guide shipped in this repo explicitly documents that boto3 S3 clients and resources accept a custom endpoint through the endpoint_url parameter, including a caution about S3 redirect behavior when overriding endpoints — directly addressing the custom S3-compatible endpoint part of the question.

```rst
.. note::
   Boto3 clients and resources have an option to use a custom endpoint using the ``endpoint_url`` parameter as shown in the `Session Reference <https://docs.aws.amazon.com/boto3/latest/reference/core/session.html>`_ guide.
   This overrides the default endpoint the client or resource will use.
   Use caution when configuring this parameter as it can cause unintended behavior including S3 redirect issues.
   See `Service-specific endpoints <https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html>`_ page in the *AWS SDK reference guide* for more information.
```
