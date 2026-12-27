# rsync — archive compress delete exclude dry-run itemize-changes

- Category: Workflow_SelfHost_Backup
- Library ID: /rsyncproject/rsync
- Source: Context7 MCP

### OPTIONS > --dry-run, -n

Source: https://github.com/rsyncproject/rsync/blob/master/rsync.1.md

This makes rsync perform a trial run that doesn't make any changes, and produces mostly the same output as a real run.  It is most commonly used in combination with the [`--verbose`](#opt) (`-v`) and/or [`--itemize-changes`](#opt) (`-i`) options to see what an rsync command is going to do before one actually runs it.

The output of [`--itemize-changes`](#opt) is supposed to be exactly the same on a dry run and a subsequent real run (barring external changes to the source or destination and system call failures); if it isn't, that's a bug.  Other output should be mostly unchanged, but may differ in some areas.  Notably, a dry run does not send the actual data for file transfers, so [`--progress`](#opt) has no effect, the "bytes sent", "bytes received", "literal data", and "matched data" statistics are too small, and the "speedup" value is equivalent to a run where no file transfers were needed.

--------------------------------

### --itemize-changes: building the itemized change string

Source: https://github.com/rsyncproject/rsync/blob/master/log.c

When -i/--itemize-changes is on, this code composes the 11-column change summary shown per file (e.g. '>f+++++++++', '*deleting', 'cL....T......'). Column 1 is the update direction ('<' receive, '>' send, 'c' local change, 'h' hardlink, '.' no change, and '*deleting' for deletions), column 2 the file type (d/S/D/f/L), and the remaining columns report checksum/change 'c', size 's', time 't'/'T', perms 'p', owner 'o', group 'g', atime/crtime 'u'/'n'/'b', ACL 'a' and xattr 'x' changes, with '.' meaning unchanged.

```c
		case 'i':
			if (iflags & ITEM_DELETED) {
				n = "*deleting  ";
				break;
			}
			n  = c = buf2 + MAXPATHLEN - 32;
			c[0] = iflags & ITEM_LOCAL_CHANGE
			     ? iflags & ITEM_XNAME_FOLLOWS ? 'h' : 'c'
			     : !(iflags & ITEM_TRANSFER) ? '.'
			     : !local_server && *op == 's' ? '<' : '>';
			if (S_ISLNK(file->mode)) {
				c[1] = 'L';
				c[3] = '.';
				c[4] = !(iflags & ITEM_REPORT_TIME) ? '.'
				     : !preserve_mtimes || !receiver_symlink_times
				    || (iflags & ITEM_REPORT_TIMEFAIL) ? 'T' : 't';
			} else {
				c[1] = S_ISDIR(file->mode) ? 'd'
				     : IS_SPECIAL(file->mode) ? 'S'
				     : IS_DEVICE(file->mode) ? 'D' : 'f';
				c[3] = !(iflags & ITEM_REPORT_SIZE) ? '.' : 's';
				c[4] = !(iflags & ITEM_REPORT_TIME) ? '.'
				     : !preserve_mtimes ? 'T' : 't';
			}
			c[2] = !(iflags & ITEM_REPORT_CHANGE) ? '.' : 'c';
			c[5] = !(iflags & ITEM_REPORT_PERMS) ? '.' : 'p';
			c[6] = !(iflags & ITEM_REPORT_OWNER) ? '.' : 'o';
			c[7] = !(iflags & ITEM_REPORT_GROUP) ? '.' : 'g';
			c[8] = !(iflags & (ITEM_REPORT_ATIME|ITEM_REPORT_CRTIME)) ? '.'
			     : BITS_SET(iflags, ITEM_REPORT_ATIME|ITEM_REPORT_CRTIME) ? 'b'
			     : iflags & ITEM_REPORT_ATIME ? 'u' : 'n';
			c[9] = !(iflags & ITEM_REPORT_ACL) ? '.' : 'a';
			c[10] = !(iflags & ITEM_REPORT_XATTR) ? '.' : 'x';
			c[11] = '\0';
```

--------------------------------

### --delete: remove receiver files that are not in the transfer list

Source: https://github.com/rsyncproject/rsync/blob/master/generator.c

delete_in_dir() is used by all the --delete-WHEN options (--delete, --delete-before, --delete-during, --delete-after, --delete-delay). It lists each destination directory and, as the comment says, 'If an item in dirlist is not found in flist, delete it from the filesystem', calling delete_item() for every entry the sender did not include.

```c
/* This function is used to implement per-directory deletion, and is used by
 * all the --delete-WHEN options.  Note that the fbuf pointer must point to a
 * MAXPATHLEN buffer with the name of the directory in it (the functions we
 * call will append names onto the end, but the old dir value will be restored
 * on exit). */
static void delete_in_dir(char *fbuf, struct file_struct *file, dev_t fs_dev)
{
// ...
	/* If an item in dirlist is not found in flist, delete it
	 * from the filesystem. */
	for (i = dirlist->used; i--; ) {
		struct file_struct *fp = dirlist->files[i];
		if (!F_IS_ACTIVE(fp))
			continue;
		if (fp->flags & FLAG_MOUNT_DIR && S_ISDIR(fp->mode)) {
			if (INFO_GTE(MOUNT, 1))
				rprintf(FINFO, "cannot delete mount point: %s\n",
					f_name(fp, NULL));
			continue;
		}
		/* Here we want to match regardless of file type.  Replacement
		 * of a file with one of another type is handled separately by
		 * a delete_item call with a DEL_MAKE_ROOM flag. */
		if (flist_find_ignore_dirness(cur_flist, fp) < 0) {
			int flags = DEL_RECURSE;
			if (!(fp->mode & S_IWUSR) && !am_root && fp->flags & FLAG_OWNED_BY_US)
				flags |= DEL_NO_UID_WRITE;
			f_name(fp, delbuf);
			if (delete_during == 2) {
				if (!remember_delete(fp, delbuf, flags))
					break;
			} else
				delete_item(delbuf, fp->mode, flags);
		}
	}

	flist_free(dirlist);
}
```

--------------------------------

### NEWS

Source: https://github.com/rsyncproject/rsync/blob/master/NEWS.md

 - Added the `--itemize-changes` (`-i`) option, which is a way to output a more
   detailed list of what files changed and in what way. The effect is the same
   as specifying a `--log-format` of `%i %n%L` (see both the rsync and
   rsyncd.conf manpages). Works with `--dry-run` too.

--------------------------------

### PER-DIRECTORY RULES AND DELETE

Source: https://github.com/rsyncproject/rsync/blob/master/rsync.1.md

However, if you want to do a delete on the receiving side AND you want some
files to be excluded from being deleted, you'll need to be sure that the
receiving side knows what files to exclude.  The easiest way is to include the
per-directory merge files in the transfer and use [`--delete-after`](#opt),
because this ensures that the receiving side gets all the same exclude rules as
the sending side before it tries to delete anything:

>     rsync -avF --delete-after host:src/dir /dest
