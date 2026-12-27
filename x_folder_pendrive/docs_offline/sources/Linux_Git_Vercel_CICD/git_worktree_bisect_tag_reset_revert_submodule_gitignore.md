# git — worktree bisect tag reset revert submodule gitignore

- Category: Linux_Git_Vercel_CICD
- Library ID: /git/htmldocs
- Source: Context7 MCP

### Reset Git bisect session

Source: https://github.com/git/htmldocs/blob/gh-pages/user-manual.adoc

Returns to the branch you were on before starting the bisect process.

```shell
$ git bisect reset
```

--------------------------------

### git-reset(1) > DESCRIPTION

Source: https://github.com/git/htmldocs/blob/gh-pages/git-reset.adoc

`--recurse-submodules`::
`--no-recurse-submodules`::
	When the working tree is updated, using `--recurse-submodules` will
	also recursively reset the working tree of all active submodules
	according to the commit recorded in the superproject, also setting
	the submodules' `HEAD` to be detached at that commit.

--------------------------------

### Reset bisection state with git bisect reset

Source: https://github.com/git/htmldocs/blob/gh-pages/git-bisect-lk2009.adoc

Use this command after finishing a bisection session to return the repository to the original branch checked out before bisecting.

```shell
$ git bisect reset
Checking out files: 100% (21549/21549), done.
Previous HEAD position was 2ddcca3... Linux 2.6.26-rc1
Switched to branch 'master'
```

--------------------------------

### DOCUMENTATION

Source: https://github.com/git/htmldocs/blob/gh-pages/git-bisect-lk2009.adoc

And when we are finished we can use "git bisect reset" to go back to
the branch we were in before we started bisecting:

--------------------------------

### git-restore(1) > OPTIONS

Source: https://github.com/git/htmldocs/blob/gh-pages/git-restore.adoc

`--recurse-submodules`::
`--no-recurse-submodules`::
	If _<pathspec>_ names an active submodule and the restore location
	includes the working tree, the submodule will only be updated if
	this option is given, in which case its working tree will be
	restored to the commit recorded in the superproject, and any local
	modifications overwritten. If nothing (or
	`--no-recurse-submodules`) is used, submodules working trees will
	not be updated. Just like linkgit:git-checkout[1], this will detach
	`HEAD` of the submodule.
