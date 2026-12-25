# Reference: docs_aws_amazon_com_boto3_latest_reference_services_s3
> Source: https://docs.aws.amazon.com/boto3/latest/reference/services/s3.html | Category: Cloudflare_Edge_R2

S3 - Boto3 1.45.8 documentation

Hide navigation sidebar

Hide table of contents sidebar  Skip to content

   Back to top

Toggle table of contents sidebar

# S3

## Client
   class S3.Client¶

A low-level client representing Amazon Simple Storage Service (S3)

###  Note

For information about using the Amazon S3 API—including authentication, signing requests, code examples, and error handling—see the Amazon S3 Developer Guide.

Welcome to the Amazon S3 API Reference. This guide explains the Amazon Simple Storage Service (Amazon S3) application programming interface (API).

You can use any toolkit that supports HTTP to use the REST API. You can even use a browser to fetch objects, as long as they are anonymously readable.

The REST API uses the standard HTTP headers and status codes, so that standard browsers and toolkits work as expected. In some areas, we have added functionality to HTTP (for example, we added headers to support access control). In these cases, we have done our best to add the new functionality in a way that matched the style of standard HTTP usage.

The current version of the Amazon S3 API is `2006-03-01`.

Amazon S3 supports the REST API.

###  Note

As announced on May 5, 2025, SOAP API support is discontinued. Requests that use the SOAP API return an HTTP `400 Bad Request` error. Use this REST API or the Amazon Web Services SDKs instead.

```
import boto3

client = boto3.client('s3')

```

These are the available methods:

- abort_multipart_upload
- can_paginate
- close
- complete_multipart_upload
- copy
- copy_object
- create_bucket
- create_bucket_metadata_configuration
- create_bucket_metadata_table_configuration
- create_multipart_upload
- create_session
- delete_bucket
- delete_bucket_analytics_configuration
- delete_bucket_cors
- delete_bucket_encryption
- delete_bucket_intelligent_tiering_configuration
- delete_bucket_inventory_configuration
- delete_bucket_lifecycle
- delete_bucket_metadata_configuration
- delete_bucket_metadata_table_configuration
- delete_bucket_metrics_configuration
- delete_bucket_ownership_controls
- delete_bucket_policy
- delete_bucket_replication
- delete_bucket_tagging
- delete_bucket_website
- delete_object
- delete_object_annotation
- delete_object_tagging
- delete_objects
- delete_public_access_block
- download_file
- download_fileobj
- generate_presigned_post
- generate_presigned_url
- get_bucket_abac
- get_bucket_accelerate_configuration
- get_bucket_acl
- get_bucket_analytics_configuration
- get_bucket_cors
- get_bucket_default_storage_class
- get_bucket_encryption
- get_bucket_intelligent_tiering_configuration
- get_bucket_inventory_configuration
- get_bucket_lifecycle
- get_bucket_lifecycle_configuration
- get_bucket_location
- get_bucket_logging
- get_bucket_metadata_configuration
- get_bucket_metadata_table_configuration
- get_bucket_metrics_configuration
- get_bucket_notification
- get_bucket_notification_configuration
- get_bucket_ownership_controls
- get_bucket_policy
- get_bucket_policy_status
- get_bucket_replication
- get_bucket_request_payment
- get_bucket_tagging
- get_bucket_versioning
- get_bucket_website
- get_object
- get_object_acl
- get_object_annotation
- get_object_attributes
- get_object_legal_hold
- get_object_lock_configuration
- get_object_retention
- get_object_tagging
- get_object_torrent
- get_paginator
- get_part
- get_public_access_block
- get_waiter
- head_bucket
- head_object
- list_bucket_analytics_configurations
- list_bucket_intelligent_tiering_configurations
- list_bucket_inventory_configurations
- list_bucket_metrics_configurations
- list_buckets
- list_directory_buckets
- list_multipart_uploads
- list_object_annotations
- list_object_versions
- list_objects
- list_objects_v2
- list_parts
- put_bucket_abac
- put_bucket_accelerate_configuration
- put_bucket_acl
- put_bucket_analytics_configuration
- put_bucket_cors
- put_bucket_default_storage_class
- put_bucket_encryption
- put_bucket_intelligent_tiering_configuration
- put_bucket_inventory_configuration
- put_bucket_lifecycle
- put_bucket_lifecycle_configuration
- put_bucket_logging
- put_bucket_metrics_configuration
- put_bucket_notification
- put_bucket_notification_configuration
- put_bucket_ownership_controls
- put_bucket_policy
- put_bucket_replication
- put_bucket_request_payment
- put_bucket_tagging
- put_bucket_versioning
- put_bucket_website
- put_object
- put_object_acl
- put_object_annotation
- put_object_legal_hold
- put_object_lock_configuration
- put_object_retention
- put_object_tagging
- put_public_access_block
- rename_object
- restore_object
- select_object_content
- update_bucket_metadata_annotation_table_configuration
- update_bucket_metadata_inventory_table_configuration
- update_bucket_metadata_journal_table_configuration
- update_object_encryption
- upload_file
- upload_fileobj
- upload_part
- upload_part_copy
- write_get_object_response

## Paginators

Paginators are available on a client instance via the `get_paginator` method. For more detailed instructions and examples on the usage of paginators, see the paginators user guide.

The available paginators are:

- ListBuckets
- ListDirectoryBuckets
- ListMultipartUploads
- ListObjectAnnotations
- ListObjectVersions
- ListObjects
- ListObjectsV2
- ListParts

## Waiters

Waiters are available on a client instance via the `get_waiter` method. For more detailed instructions and examples on the usage or waiters, see the waiters user guide.

The available waiters are:

- BucketExists
- BucketNotExists
- ObjectExists
- ObjectNotExists

## Resources

Resources are available in boto3 via the `resource` method. For more detailed instructions and examples on the usage of resources, see the resources user guide.

The available resources are:

- Service Resource
- Bucket
- BucketAcl
- BucketCors
- BucketLifecycle
- BucketLifecycleConfiguration
- BucketLogging
- BucketNotification
- BucketPolicy
- BucketRequestPayment
- BucketTagging
- BucketVersioning
- BucketWebsite
- MultipartUpload
- MultipartUploadPart
- Object
- ObjectAcl
- ObjectSummary
- ObjectVersion

## Examples

### List objects in an Amazon S3 bucket

The following example shows how to use an Amazon S3 bucket resource to list the objects in the bucket.

```
import boto3

s3 = boto3.resource('s3')
bucket = s3.Bucket('amzn-s3-demo-bucket')
for obj in bucket.objects.all():
    print(obj.key)

```

### List top-level common prefixes in Amazon S3 bucket

This example shows how to list all of the top-level common prefixes in an Amazon S3 bucket:

```
import boto3

client = boto3.client('s3')
paginator = client.get_paginator('list_objects')
result = paginator.paginate(Bucket='amzn-s3-demo-bucket', Delimiter='/')
for prefix in result.search('CommonPrefixes'):
    print(prefix.get('Prefix'))

```

### Restore Glacier objects in an Amazon S3 bucket

The following example shows how to initiate restoration of glacier objects in an Amazon S3 bucket, determine if a restoration is on-going, and determine if a restoration is finished.

```
import boto3

s3 = boto3.resource('s3')
bucket = s3.Bucket('amzn-s3-demo-bucket')
for obj_sum in bucket.objects.all():
    obj = s3.Object(obj_sum.bucket_name, obj_sum.key)
    if obj.storage_class == 'GLACIER':
        # Try to restore the object if the storage class is glacier and
        # the object does not have a completed or ongoing restoration
        # request.
        if obj.restore is None:
            print('Submitting restoration request: %s' % obj.key)
            obj.restore_object(RestoreRequest={'Days': 1})
        # Print out objects whose restoration is on-going
        elif 'ongoing-request="true"' in obj.restore:
            print('Restoration in-progress: %s' % obj.key)
        # Print out objects whose restoration is complete
        elif 'ongoing-request="false"' in obj.restore:
            print('Restoration complete: %s' % obj.key)

```

### Uploading/downloading files using SSE KMS

This example shows how to use SSE-KMS to upload objects using server side encryption with a key managed by KMS.

We can either use the default KMS master key, or create a custom key in AWS and use it to encrypt the object by passing in its key id.

With KMS, nothing else needs to be provided for getting the object; S3 already knows how to decrypt the object.

```
import boto3
import os

BUCKET = 'amzn-s3-demo-bucket'
s3 = boto3.client('s3')
keyid = '<the key id>'

print("Uploading S3 object with SSE-KMS")
s3.put_object(Bucket=BUCKET,
              Key='encrypt-key',
              Body=b'foobar',
              ServerSideEncryption='aws:kms',
              # Optional: SSEKMSKeyId
              SSEKMSKeyId=keyid)
print("Done")

# Getting the object:
print("Getting S3 object...")
response = s3.get_object(Bucket=BUCKET,
                         Key='encrypt-key')
print("Done, response body:")
print(response['Body'].read())

```

### Uploading/downloading files using SSE Customer Keys

This example shows how to use SSE-C to upload objects using server side encryption with a customer provided key.

First, we’ll need a 32 byte key. For this example, we’ll randomly generate a key but you can use any 32 byte key you want. Remember, you must the same key to download the object. If you lose the encryption key, you lose the object.

Also note how we don’t have to provide the SSECustomerKeyMD5. Boto3 will automatically compute this value for us.

```
import boto3
import os

BUCKET = 'amzn-s3-demo-bucket'
KEY = os.urandom(32)
s3 = boto3.client('s3')

print("Uploading S3 object with SSE-C")
s3.put_object(Bucket=BUCKET,
              Key='encrypt-key',
              Body=b'foobar',
              SSECustomerKey=KEY,
              SSECustomerAlgorithm='AES256')
print("Done")

# Getting the object:
print("Getting S3 object...")
# Note how we're using the same ``KEY`` we
# created earlier.
response = s3.get_object(Bucket=BUCKET,
                         Key='encrypt-key',
                         SSECustomerKey=KEY,
                         SSECustomerAlgorithm='AES256')
print("Done, response body:")
print(response['Body'].read())

```

### Downloading a specific version of an S3 object

This example shows how to download a specific version of an S3 object.

```
import boto3
s3 = boto3.client('s3')

s3.download_file(
    "amzn-s3-demo-bucket", "key-name", "tmp.txt",
    ExtraArgs={"VersionId": "my-version-id"}
)

```

### Filter objects by last modified time using JMESPath

This example shows how to filter objects by last modified time using JMESPath.

```
import boto3
s3 = boto3.client("s3")

s3_paginator = s3.get_paginator('list_objects_v2')
s3_iterator = s3_paginator.paginate(Bucket='amzn-s3-demo-bucket')

filtered_iterator = s3_iterator.search(
    "Contents[?to_string(LastModified)>='\"2022-01-05 08:05:37+00:00\"'].Key"
)

for key_data in filtered_iterator:
    print(key_data)

```

## Client Context Parameters

Client context parameters are configurable on a client instance via the `client_context_params` parameter in the `Config` object. For more detailed instructions and examples on the exact usage of context params see the configuration guide.

The available `s3` client context params are:
-  `disable_s3_express_session_auth` (boolean) - Disables this client’s usage of Session Auth for S3Express

buckets and reverts to using conventional SigV4 for those.
