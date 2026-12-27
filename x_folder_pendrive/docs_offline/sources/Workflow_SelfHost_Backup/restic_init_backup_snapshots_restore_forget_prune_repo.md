# restic — init backup snapshots restore forget prune repo

- Category: Workflow_SelfHost_Backup
- Library ID: /restic/restic
- Source: Context7 MCP

### Introduction > Quickstart guide

Source: https://github.com/restic/restic/blob/master/doc/010_introduction.rst

To get started with a local repository, first define some environment variables:

```console
export RESTIC_REPOSITORY=/srv/restic-repo
export RESTIC_PASSWORD=some-strong-password
```

Initialize the repository (first time only):

```console
restic init
```

Create your first backup:

```console
restic backup ~/work
```

You can list all the snapshots you created with:

```console
restic snapshots
```

You can restore a snapshot by noting the snapshot ID you want and running:

```console
restic restore --target /tmp/restore-work your-snapshot-ID
```

It is a good idea to periodically check your repository’s metadata:

```console
restic check
# or full data:
restic check --read-data
```

For more details continue reading the next sections.

--------------------------------

### Automate with `restic forget --keep-last 1 --prune`

Source: https://github.com/restic/restic/blob/master/doc/060_forget.rst

Combines the forget and prune steps into one command. The output shows the snapshots kept and removed, followed by the pruning progress. This automates the two-step process.

```console
$ restic forget --keep-last 1 --prune
snapshots for host mopped, directories /home/user/work:

keep 1 snapshots:
ID        Date                 Host        Tags        Directory
----------------------------------------------------------------------
4bba301e  2017-02-21 10:49:18  mopped                  /home/user/work

remove 1 snapshots:
ID        Date                 Host        Tags        Directory
----------------------------------------------------------------------
8c02b94b  2017-02-21 10:48:33  mopped                  /home/user/work

1 snapshots have been removed, running prune
loading all snapshots...
loading indexes...
finding data that is still in use for 1 snapshots
[0:00] 100.00%  1 / 1 snapshots
searching used packs...
collecting packs for deletion and repacking
[0:00] 100.00%  5 / 5 packs processed

to repack:           69 blobs / 1.078 MiB
this removes         67 blobs / 1.047 MiB
to delete:            7 blobs / 25.726 KiB
total prune:         74 blobs / 1.072 MiB
remaining:           16 blobs / 38.003 KiB
unused size after prune: 0 B (0.00% of remaining size)

repacking packs
[0:00] 100.00%  2 / 2 packs repacked
rebuilding index
[0:00] 100.00%  3 / 3 packs processed
deleting obsolete index files
[0:00] 100.00%  3 / 3 files deleted
removing 3 old packs
[0:00] 100.00%  3 / 3 files deleted
done
```

--------------------------------

### restic restore 79766175 --target /tmp/restore

Source: https://github.com/restic/restic/blob/master/doc/050_restore.rst

Restores the contents of the snapshot with ID 79766175 to the /tmp/restore directory. The command prompts for the repository password and then restores the snapshot.

```console
$ restic -r /srv/restic-repo restore 79766175 --target /tmp/restore
enter password for repository:
restoring snapshot of [/home/user/work] at 2015-05-08 21:40:19.884408621 +0200 CEST to /tmp/restore

```

--------------------------------

### Clean up unreferenced data with `restic prune`

Source: https://github.com/restic/restic/blob/master/doc/060_forget.rst

Removes unreferenced data from the repository. The output shows the pruning progress and the amount of data freed. After this, the repository is smaller.

```console
$ restic -r /srv/restic-repo prune
enter password for repository:
repository 33002c5e opened successfully
loading all snapshots...
loading indexes...
finding data that is still in use for 4 snapshots
[0:00] 100.00%  4 / 4 snapshots
searching used packs...
collecting packs for deletion and repacking
[0:00] 100.00%  5 / 5 packs processed

to repack:            69 blobs / 1.078 MiB
this removes:         67 blobs / 1.047 MiB
to delete:             7 blobs / 25.726 KiB
total prune:          74 blobs / 1.072 MiB
remaining:            16 blobs / 38.003 KiB
unused size after prune: 0 B (0.00% of remaining size)

repacking packs
[0:00] 100.00%  2 / 2 packs repacked
rebuilding index
[0:00] 100.00%  3 / 3 packs processed
deleting obsolete index files
[0:00] 100.00%  3 / 3 files deleted
removing 3 old packs
[0:00] 100.00%  3 / 3 files deleted
done
```

--------------------------------

### Removing backup snapshots

Source: https://github.com/restic/restic/blob/master/doc/060_forget.rst

All backup space is finite, so restic allows removing old snapshots. This can
be done either manually (by specifying a snapshot ID to remove) or by using a
policy that describes which snapshots to forget. For all remove operations, two
commands need to be called in sequence: `forget` to remove snapshots, and
`prune` to remove the remaining data that was referenced only by the removed
snapshots. The latter can be automated with the `--prune` option of `forget`,
which runs `prune` automatically if any snapshots were actually removed.
