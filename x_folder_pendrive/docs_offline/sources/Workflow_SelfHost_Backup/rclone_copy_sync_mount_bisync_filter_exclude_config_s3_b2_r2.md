# rclone — copy sync mount bisync filter exclude config s3 b2 r2

- Category: Workflow_SelfHost_Backup
- Library ID: /rclone/rclone
- Source: Context7 MCP

### rclone config for Cloudflare R2

Source: https://github.com/rclone/rclone/blob/master/MANUAL.txt

Interactive configuration session for creating an rclone remote for Cloudflare R2. Answers each prompt to set up an S3 remote with provider Cloudflare, using an access key and secret, region auto, and the R2 endpoint. The resulting config includes acl = private.

```text
No remotes found, make a new one?
n) New remote
s) Set configuration password
q) Quit config
n/s/q> n
name> r2
Option Storage.
Type of storage to configure.
Choose a number from below, or type in your own value.
...
XX / Amazon S3 Compliant Storage Providers including AWS, Alibaba, Ceph, China Mobile, Cloudflare, ArvanCloud, DigitalOcean, Dreamhost, Huawei OBS, IBM COS, Lyve Cloud, Minio, Magalu, Netease, RackCorp, Scaleway, SeaweedFS, Storj, Synology, Tencent COS and Wasabi
   \ (s3)
...
Storage> s3
Option provider.
Choose your S3 provider.
Choose a number from below, or type in your own value.
Press Enter to leave empty.
...
XX / Cloudflare R2 Storage
   \ (Cloudflare)
...
provider> Cloudflare
Option env_auth.
Get AWS credentials from runtime (environment variables or EC2/ECS meta data if no env vars).
Only applies if access_key_id and secret_access_key is blank.
Choose a number from below, or type in your own boolean value (true or false).
Press Enter for the default (false).
 1 / Enter AWS credentials in the next step.
   \ (false)
 2 / Get AWS credentials from the environment (env vars or IAM).
   \ (true)
env_auth> 1
Option access_key_id.
AWS Access Key ID.
Leave blank for anonymous access or runtime credentials.
Enter a value. Press Enter to leave empty.
access_key_id> ACCESS_KEY
Option secret_access_key.
AWS Secret Access Key (password).
Leave blank for anonymous access or runtime credentials.
Enter a value. Press Enter to leave empty.
secret_access_key> SECRET_ACCESS_KEY
Option region.
Region to connect to.
Choose a number from below, or type in your own value.
Press Enter to leave empty.
 1 / R2 buckets are automatically distributed across Cloudflare's data centers for low latency.
   \ (auto)
region> 1
Option endpoint.
Endpoint for S3 API.
Required when using an S3 clone.
Enter a value. Press Enter to leave empty.
endpoint> https://ACCOUNT_ID.r2.cloudflarestorage.com
Edit advanced config?
y) Yes
n) No (default)
y/n> n
--------------------
y) Yes this is OK (default)
e) Edit this remote
d) Delete this remote
y/e/d> y
```

--------------------------------

### --filters-file

Source: https://github.com/rclone/rclone/blob/master/MANUAL.md

By using rclone filter features you can exclude file types or directory sub-trees from the sync. See the [bisync filters](#filtering) section and generic [--filter-from](https://rclone.org/filtering/#filter-from-read-filtering-patterns-from-a-file) documentation. An [example filters file](#example-filters-file) contains filters for non-allowed files for syncing with Dropbox.

If you make changes to your filters file then bisync requires a run with `--resync`. This is a safety feature, which prevents existing files on the Path1 and/or Path2 side from seeming to disappear from view (since they are excluded in the new listings), which would fool bisync into seeing them as deleted (as compared to the prior run listings), and then bisync would proceed to delete them for real.

To block this from happening, bisync calculates an MD5 hash of the filters file and stores the hash in a `.md5` file in the same place as your filters file. On the next run with `--filters-file` set, bisync re-calculates the MD5 hash of the current filters file and compares it to the hash stored in the `.md5` file. If they don't match, the run aborts with a critical error and thus forces you to do a `--resync`, likely avoiding a disaster.

--------------------------------

### rclone copy with --exclude=/excl/**

Source: https://github.com/rclone/rclone/blob/master/docs/content/filtering.md

Command to copy the contents of folder `data` into folder `bkp` excluding the contents of subfolder `excl`. Treats `F:\data` and `F:\bkp` as top level for filtering. Use `/` in patterns even on Windows.

```text
rclone copy F:\data\ F:\bkp\ --exclude=/excl/**
```

--------------------------------

### Flag definitions for --exclude-if-present and --filter-from

Source: https://github.com/rclone/rclone/blob/master/fs/filter/filter.go

From the filter package's OptionsInfo registry: --exclude-if-present ('Exclude directories if filename is present') and --filter-from ('Read file filtering patterns from a file'). Both are Filter-group flags, so they are available to the copy command.

```go
	Name:    "exclude_if_present",
	Default: []string{},
	Help:    "Exclude directories if filename is present",
	Groups:  "Filter",
// ...
	Name:    "filter_from",
	Default: []string{},
	Help:    "Read file filtering patterns from a file (use - to read from stdin)",
	Groups:  "Filter",
```

--------------------------------

### Cloudflare R2 resulting config file

Source: https://github.com/rclone/rclone/blob/master/docs/content/s3.md

The generated rclone config for the R2 remote. Note that acl is set to private. For R2 tokens with 'Object Read & Write' permission, you may need to add no_check_bucket = true for uploads to work.

```ini
[r2]
type = s3
provider = Cloudflare
access_key_id = ACCESS_KEY
secret_access_key = SECRET_ACCESS_KEY
region = auto
endpoint = https://ACCOUNT_ID.r2.cloudflarestorage.com
acl = private
```
