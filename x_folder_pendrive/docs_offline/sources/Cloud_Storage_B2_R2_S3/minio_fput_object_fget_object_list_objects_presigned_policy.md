# minio — fput_object fget_object list_objects presigned policy

- Category: Cloud_Storage_B2_R2_S3
- Library ID: /minio/minio-go
- Source: Context7 MCP

### FGetObject method signature

Source: https://github.com/minio/minio-go

Signature for the FGetObject method. Downloads an object to a local file. When the download carries a full-object checksum and opts.Checksum was requested, the file is verified before it is renamed into place.

```go
func (c *Client) FGetObject(ctx context.Context, bucketName, objectName, filePath string, opts GetObjectOptions) error
```

--------------------------------

### FGetObject

Source: https://github.com/minio/minio-go

Downloads an object to a local file. When the download carries a full-object checksum and opts.Checksum was requested, the file is verified before it is renamed into place.

```APIDOC
## FGetObject

### Description
Downloads an object to a local file. When the download carries a full-object checksum and `opts.Checksum` was requested, the file is verified before it is renamed into place.

### Method
FGetObject

### Endpoint
`func (c *Client) FGetObject(ctx context.Context, bucketName, objectName, filePath string, opts GetObjectOptions) error`

### Parameters
#### Path Parameters
- **bucketName** (string) - Required - The name of the bucket.
- **objectName** (string) - Required - The name of the object.
- **filePath** (string) - Required - The local file path to download to.

#### Request Body
- **opts** (GetObjectOptions) - Required - Options for the download, including Checksum.

### Response
#### Success Response
- **err** (error) - An error if the operation failed.
```

--------------------------------

### FPutObject function signature

Source: https://github.com/minio/minio-go

Signature for uploading a local file with PutObject semantics. MIME type is inferred from the file extension when opts.ContentType is empty.

```go
func (c *Client) FPutObject(ctx context.Context, bucketName, objectName, filePath string, opts PutObjectOptions) (info UploadInfo, err error)
```

--------------------------------

### PresignedPostPolicy method signature

Source: https://github.com/minio/minio-go

Signature for the PresignedPostPolicy method. Returns the POST URL and pre-signed form fields for a browser/form-based upload policy.

```go
func (c *Client) PresignedPostPolicy(ctx context.Context, p *PostPolicy) (u *url.URL, formData map[string]string, err error)
```

--------------------------------

### PresignedPostPolicy

Source: https://github.com/minio/minio-go

Returns the POST URL and pre-signed form fields for a browser/form-based upload policy built with [PostPolicy](post-policy.md). The returned form data must be sent as `multipart/form-data` fields alongside the file.

```APIDOC
## PresignedPostPolicy

### Description
Returns the POST URL and pre-signed form fields for a browser/form-based upload policy built with [PostPolicy](post-policy.md). The returned form data must be sent as `multipart/form-data` fields alongside the file.

### Method
PresignedPostPolicy

### Endpoint
func (c *Client) PresignedPostPolicy(ctx context.Context, p *PostPolicy) (u *url.URL, formData map[string]string, err error)

### Parameters
#### Path Parameters
- **ctx** (context.Context) - Required - Cancellation.
- **p** (*PostPolicy) - Required - The post policy.

### Response
#### Success Response
- **u** (*url.URL) - POST URL.
- **formData** (map[string]string) - Pre-signed form fields.
- **err** (error) - Error if any.

### Request Example
```go
policy := minio.NewPostPolicy()
if err := policy.SetBucket("bucket"); err != nil { log.Fatal(err) }
if err := policy.SetKey("uploads/myfile-${filename}"); err != nil { log.Fatal(err) }
if err := policy.SetExpires(time.Now().Add(10 * time.Minute)); err != nil { log.Fatal(err) }
if err := policy.SetContentLengthRange(1024, 10<<20); err != nil { log.Fatal(err) }

url, formData, err := client.PresignedPostPolicy(ctx, policy)
if err != nil { log.Fatal(err) }

// formData["key"], formData["x-amz-algorithm"], formData["policy"],
// formData["x-amz-signature"], ... are the hidden form fields for the upload form.
fmt.Println("POST to", url, "with", formData)
```
```
