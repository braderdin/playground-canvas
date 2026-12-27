# git — remote fetch pull push conflict resolve reflog

- Category: Linux_Git_Vercel_CICD
- Library ID: /git/htmldocs
- Source: Context7 MCP

### NOTE ABOUT FAST-FORWARDS

Source: https://github.com/git/htmldocs/blob/gh-pages/git-push.html

If you do not want to lose your work (history from X to B) or the work by the other person (history from X to A), you would need to first fetch the history from the repository, create a history that contains changes done by both parties, and push the result back.

You can perform "git pull", resolve potential conflicts, and "git push" the result. A "git pull" will create a merge commit C between commits A and B.

Updating A with the resulting merge commit will fast-forward and your push will be accepted.

Alternatively, you can rebase your change between X and B on top of A, with `git` `pull` `--rebase`, and push the result back. The rebase will create a new commit D that builds the change between X and B on top of A.

Again, updating A with this commit will fast-forward and your push will be accepted.

--------------------------------

### Undo a merge or pull: git reset --hard ORIG_HEAD

Source: https://github.com/git/htmldocs/blob/gh-pages/git-reset.adoc

Abort a conflicted pull or merge and restore the previous state. Use when a pull results in conflicts you are not ready to resolve.

```shell
$ git pull                         <1>
Auto-merging nitfol
CONFLICT (content): Merge conflict in nitfol
Automatic merge failed; fix conflicts and then commit the result.
$ git reset --hard                 <2>
$ git pull . topic/branch          <3>
Updating from 41223... to 13134...
Fast-forward
$ git reset --hard ORIG_HEAD       <4>
```

--------------------------------

### Error: failed to push some refs (fetch first)

Source: https://github.com/git/htmldocs/blob/gh-pages/gittutorial.adoc

Occurs when the remote repository has commits not present locally. Redo Step 12 and then Step 14 to resolve.

```shell
$ git push origin main
! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'example.com:username/repo.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally.
```

--------------------------------

### Update remote-tracking branches with git fetch origin

Source: https://github.com/git/htmldocs/blob/gh-pages/git-fetch.adoc

Copies all branches from the remote refs/heads/ namespace to the local refs/remotes/origin/ namespace, unless remote.<repository>.fetch specifies a non-default refspec.

```shell
$ git fetch origin
```

--------------------------------

### Fetch and merge remote changes separately

Source: https://github.com/git/htmldocs/blob/gh-pages/user-manual.adoc

Fetch changes to remote-tracking branches and merge origin/master into the current branch.

```shell
$ git fetch
$ git merge origin/master
```
