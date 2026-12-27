# flyio — flyctl launch deploy fly.toml volumes secrets machine

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/fly_io
- Source: Context7 MCP

### fly.toml configuration for Livebook on Fly.io

Source: https://docs.fly.io/app-guides/livebook

Fly Launch configuration for deploying Livebook to a single Fly Machine. Sets the Livebook Docker image, environment variables for IPv6 and data paths, a persistent volume mount, and HTTP service settings including auto stop/start. Use with the speedrun commands: fly launch --no-deploy, fly secrets set LIVEBOOK_PASSWORD, fly deploy --vm-size shared-cpu-2x --volume-initial-size 1, and fly apps open.

```toml
[build]
  image = "ghcr.io/livebook-dev/livebook:0.13.0"
                                               # use a prebuilt Livebook Docker image

[env]
  ERL_AFLAGS = "-proto_dist inet6_tcp"         # enable ipv6 for Fly.io private networking
  LIVEBOOK_DATA_PATH = "/data"                 # /data is the mount point of the persistent volume
  LIVEBOOK_HOME = "/data"
  LIVEBOOK_ROOT_PATH = "/data"
  LIVEBOOK_IP = "::"                           # listen on all ipv6 interfaces
  PORT = "8080"                                # listen on port 8080

[[mounts]]
  source = "data"                              # first deployment creates a volume with this name
  destination = "/data"                        # mount location on the Machine file system

[http_service]
  internal_port = 8080                         # the Livebook app listens on [::]:8080
  force_https = true                           
  auto_stop_machines = true                    # when no http connections, the Machine stops
  auto_start_machines = true                   # Fly proxy restarts the Machine on request
  min_machines_running = 0                     # allow all Machines to stop
  processes = ["app"]                          # the default process group

```

--------------------------------

### Configure and deploy Redis app

Source: https://docs.fly.io/laravel/advanced-guides/multiple-applications

Sets a Redis password secret, creates a volume named redis_server, appends a mount configuration to fly.toml, and deploys the application. The password must be used when connecting from other apps.

```bash
# Add a required redis password
# (note this means using this password when connecting to Redis from your apps)
fly secrets set REDIS_PASSWORD=mypassword

# Add a volume so deploys of this redis app dont lose data
flyctl volumes create redis_server

# Configure the volume mount in fly.toml
cat <<EOT >> fly.toml
[mounts]
  source      = "redis_server"
  destination = "/data"
EOT

# Deploy it!
fly deploy
```

--------------------------------

### Add volume storage to a Fly Launch app > Launch a new app with a Fly Volume

Source: https://docs.fly.io/launch/volume-storage

Use [Fly Launch](https://docs.fly.io/launch/index) to create a new app with one Machine and an attached volume, and then clone the Machine to scale out.

1. Launch a new app from your project source directory with the `--no-deploy` option so it doesn't deploy automatically. Include any required options for deploying your app, like `--image` or `--dockerfile`.

   `fly launch` creates a `fly.toml` app configuration file in your project source directory.

2. After the app is created, add a [`[mounts]` section](https://docs.fly.io/reference/configuration#the-mounts-section) in the `fly.toml`, where `source` is the volume name and `destination` is the directory where the volume should be mounted on the Machine file system. For example:

   > [!NOTE]
   >
   > **Note:** You can't mount a volume with `destination="/"` since `/` is used for the root file system.

3. Deploy the app:

4. [Confirm that the volume is attached to a Machine](#confirm-the-volume-is-attached-to-a-machine).

5. (Recommended only if your app handles replication) Clone the first Machine to scale out to two Machines with volumes:

   List volumes to check the result:

   Example output showing two volumes with attached Machines:

   > [!WARNING]
   >
   > **Warning:** `fly machine clone` doesn't write data into the new volume.

--------------------------------

### Create volume, launch app, attach Consul, set secret

Source: https://docs.fly.io/blueprints/deno-kv-litefs

Commands to create a volume, launch the app without deploying, attach the Fly.io Consul server, and set the LITEFS_CLOUD_TOKEN secret. Replace 'yoursecrettoken' with your actual token.

```bash
# Create a volume
$ fly volumes create litefs --size 10

# Create your app without deploying
$ fly launch --no-deploy

# Attach the Fly.io provided Consul server to your app.
$ fly consul attach

# Set the secret for LiteFS cloud, replace the example value with your token from earlier
$ fly secrets set LITEFS_CLOUD_TOKEN=yoursecrettoken
```

--------------------------------

### fly secrets set

Source: https://docs.fly.io/flyctl/cmd/fly_secrets_set

Set one or more encrypted secrets for an app, passed as NAME=VALUE
arguments. Use NAME=- to read that secret's value from standard input
(piped input only, up to 64 KiB).

After saving the secrets, the command updates the app's Machines that Fly
Launch manages (not ones made with `fly machine run`), each with its current
configuration and image rather than your local fly.toml, so they pick up the
new values. Running Machines are restarted and stopped ones stay stopped,
unless the app's deployed configuration uses the bluegreen strategy, which
replaces the Machines. With `--detach`, it doesn't wait for health checks.
If the app has never been deployed and has no Machines, the secrets are
saved for the first deploy.

With `--stage`, the secrets are saved but no Machines are updated; run
`fly secrets deploy` or `fly deploy` to apply them.
