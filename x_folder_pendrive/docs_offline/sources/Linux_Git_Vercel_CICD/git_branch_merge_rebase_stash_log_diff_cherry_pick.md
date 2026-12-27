# git — branch merge rebase stash log diff cherry-pick

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/git-scm
- Source: Context7 MCP

### Typical Git integrator day commands

Source: https://git-scm.com/docs/everyday

Shows a typical daily workflow for an integrator: checking status, applying patches, merging topic branches, rebasing, cherry-picking, tagging, and pushing. Includes numbered steps with explanations in the source.

```shell
$ git status (1)
$ git show-branch (2)
$ mailx (3)
& s 2 3 4 5 ./+to-apply
& s 7 8 ./+hold-linus
& q
$ git checkout -b topic/one master
$ git am -3 -i -s -u ./+to-apply (4)
$ compile/test
$ git checkout -b hold/linus && git am -3 -i -s -u ./+hold-linus (5)
$ git checkout topic/one && git rebase master (6)
$ git checkout pu && git reset --hard next (7)
$ git merge topic/one topic/two && git merge hold/linus (8)
$ git checkout maint
$ git cherry-pick master~4 (9)
$ compile/test
$ git tag -s -m "GIT 0.99.9x" v0.99.9x (10)
$ git fetch ko && git show-branch master maint 'tags/ko-*' (11)
$ git push ko (12)
$ git push ko v0.99.9x (13)
```

--------------------------------

### Typical integrator's Git day commands

Source: https://git-scm.com/docs/giteveryday

A typical integrator's Git day showing commands to review, apply, merge, and publish changes. Includes numbered steps with explanations: check status, list unmerged branches, read mail, apply patches with git am, rebase topic branches, merge topic branches, cherry-pick a fix, create a signed tag, verify branches with git show-branch, and push with tags. The 'ko' shorthand refers to the Git maintainer's repository at kernel.org.

```shell
$ git status (1)
$ git branch --no-merged master (2)
$ mailx (3)
& s 2 3 4 5 ./+to-apply
& s 7 8 ./+hold-linus
& q
$ git switch -c topic/one master
$ git am -3 -i -s ./+to-apply (4)
$ compile/test
$ git switch -c hold/linus && git am -3 -i -s ./+hold-linus (5)
$ git switch topic/one && git rebase master (6)
$ git switch -C seen next (7)
$ git merge topic/one topic/two && git merge hold/linus (8)
$ git switch maint
$ git cherry-pick master~4 (9)
$ compile/test
$ git tag -s -m "GIT 0.99.9x" v0.99.9x (10)
$ git fetch ko && for branch in master maint next seen (11)
    do
	git show-branch ko/$branch $branch (12)
    done
$ git push --follow-tags ko (13)
```

--------------------------------

### Rebase with merge commits

Source: https://git-scm.com/docs/git-rebase

Rebases the side branch starting at A onto Q, recreating merge commits with -r.

```bash
$ git rebase -i -r --onto Q O
```

--------------------------------

### Backport a patch with conflict handling

Source: https://git-scm.com/docs/git-cherry-pick

Sequence that applies a patch, inspects the diff, aborts on conflict, then retries with extra context matching using -Xpatience. The first cherry-pick fails to apply cleanly, leaving conflict info in the index and working tree without a new commit.

```shell
$ git cherry-pick topic^             (1)
$ git diff                           (2)
$ git cherry-pick --abort            (3)
$ git cherry-pick -Xpatience topic^  (4)
```

--------------------------------

### DESCRIPTION

Source: https://git-scm.com/docs/git-rebase

Here is a simplified description of what `git` `rebase` _<upstream>_ does:

1. Make a list of all commits on your current branch since it branched off from _<upstream>_ that do not have an equivalent commit in _<upstream>_.

2. Check out _<upstream>_ with the equivalent of `git` `checkout` `--detach` _<upstream>_.

3. Replay the commits, one by one, in order. This is similar to running `git` `cherry-pick` _<commit>_ for each commit. See REBASING MERGES for how merges are handled.

4. Update your branch to point to the final commit with the equivalent of `git` `checkout` `-B` _<branch>_.
