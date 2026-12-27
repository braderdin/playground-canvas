# github-actions — secrets permissions concurrency artifact upload download release

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/github_en_actions
- Source: Context7 MCP

### Upload a release artifact with actions/upload-artifact@v4

Source: https://docs.github.com/en/actions/tutorials/build-and-test-code/rust

Add these steps to a workflow to upload the built application so another workflow can use it. The path uses the matrix.BUILD_TARGET value and the <my-app> placeholder.

```yaml
      - name: Upload release artifact
        uses: actions/upload-artifact@v4
        with:
          name: <my-app>
          path: target/${{ matrix.BUILD_TARGET }}/<my-app>
```

--------------------------------

### Download an artifact and publish the binary to GitHub releases

Source: https://docs.github.com/en/actions/tutorials/build-and-test-code/rust

Downloads the artifact uploaded by the previous workflow and publishes the built binary to GitHub releases with gh release create. The workflow needs the right repository permissions to use the uploaded artifact in a different job.

```yaml
      - uses: actions/checkout@v6
      - name: Download release artifact
        uses: actions/download-artifact@v5
        with:
          name: <my-app>
          path: ./<my-app>
      - name: Publish built binary to GitHub releases
      - run: |
          gh release create --generate-notes ./<my-app>/<my-project>#<my-app>
```

--------------------------------

### Download all workflow run artifacts with download-artifact

Source: https://docs.github.com/en/actions/tutorials/store-and-share-data

Omit the name to download all artifacts in a workflow run, which is useful when working with lots of artifacts. A directory is created for each artifact using its name.

```yaml
- name: Download all workflow run artifacts
  uses: actions/download-artifact@v5
```

--------------------------------

### Download Artifact and Comment on PR Using workflow_run Event

Source: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

This workflow triggers when the 'Upload data' workflow completes. It downloads the `pr_number` artifact using `actions/download-artifact@v5` and then comments on the pull request using `actions/github-script@v8`. It requires `actions: read` and `issues: write` permissions.

```yaml
name: Use the data

on:
  workflow_run:
    workflows: [Upload data]
    types:
      - completed

jobs:
  download:
    runs-on: ubuntu-latest
    permissions:
      actions: read
      issues: write
    steps:
      - name: 'Download artifact'
        uses: actions/download-artifact@v5
        with:
          name: pr_number
          # do not extract in the workspace dir that may contain executable scripts
          path: ${{ runner.temp }}/artifacts
          run-id: ${{ github.event.workflow_run.id }}
          github-token: ${{ secrets.GITHUB_TOKEN }}

      - name: 'Comment on PR'
        uses: actions/github-script@v8
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          script: |
            const fs = require('fs');
            const path = require('path');
            const temp = '${{ runner.temp }}/artifacts';
            const issue_number_raw = fs.readFileSync(path.join(temp, 'pr_number'), 'utf8').trim();
            const issue_number = Number(issue_number_raw);
            if (!Number.isInteger(issue_number)) {
              throw new Error(`Invalid PR number in pr_number artifact: "${issue_number_raw}"`);
            }
            await github.rest.issues.createComment({
              owner: context.repo.owner,
              repo: context.repo.repo,
              issue_number: issue_number,
              body: 'Thank you for the PR!'
            });
```

--------------------------------

### Packaging workflow data as artifacts

Source: https://docs.github.com/en/actions/tutorials/build-and-test-code/rust

To use the uploaded artifact in a different job, ensure your workflows have the right permissions for the repository, see [Use GITHUB\_TOKEN for authentication in workflows](/en/actions/tutorials/authenticate-with-github_token). You could use these example steps to download the app created in the previous workflow and publish it on GitHub.
