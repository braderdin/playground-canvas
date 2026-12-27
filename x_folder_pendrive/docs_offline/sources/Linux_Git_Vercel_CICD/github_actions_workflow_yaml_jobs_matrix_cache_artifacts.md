# github-actions — workflow yaml jobs matrix cache artifacts

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/github_en_actions
- Source: Context7 MCP

### Use a job output to define matrices for multiple jobs

Source: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations

Defines a matrix of colors in one job, uses it in a second job to produce artifacts, and consumes those artifacts in a third job. Each artifact is associated with a value from the matrix.

```yaml
name: shared matrix
on:
  push:
  workflow_dispatch:

jobs:
  define-matrix:
    runs-on: ubuntu-latest

    outputs:
      colors: ${{ steps.colors.outputs.colors }}

    steps:
      - name: Define Colors
        id: colors
        run: |
          echo 'colors=["red", "green", "blue"]' >> "$GITHUB_OUTPUT"

  produce-artifacts:
    runs-on: ubuntu-latest
    needs: define-matrix
    strategy:
      matrix:
        color: ${{ fromJSON(needs.define-matrix.outputs.colors) }}

    steps:
      - name: Define Color
        env:
          color: ${{ matrix.color }}
        run: |
          echo "$color" > color
      - name: Produce Artifact
        uses: actions/upload-artifact@v4
        with:
          name: ${{ matrix.color }}
          path: color

  consume-artifacts:
    runs-on: ubuntu-latest
    needs:
    - define-matrix
    - produce-artifacts
    strategy:
      matrix:
        color: ${{ fromJSON(needs.define-matrix.outputs.colors) }}

    steps:
    - name: Retrieve Artifact
      uses: actions/download-artifact@v5
      with:
        name: ${{ matrix.color }}

    - name: Report Color
      run: |
        cat color
```

--------------------------------

### Cache Ruby gems with actions/cache in a matrix build

Source: https://docs.github.com/en/actions/tutorials/build-and-test-code/ruby

When using a matrix strategy for different Ruby versions and operating systems, include the matrix variables in the cache key. Caches vendor/bundle and runs bundle install with configuration and retry options.

```yaml
steps:
- uses: actions/cache@v4
  with:
    path: vendor/bundle
    key: bundle-use-ruby-${{ matrix.os }}-${{ matrix.ruby-version }}-${{ hashFiles('**/Gemfile.lock') }}
    restore-keys: |
      bundle-use-ruby-${{ matrix.os }}-${{ matrix.ruby-version }}-
- name: Bundle install
  run: |
    bundle config path vendor/bundle
    bundle install --jobs 4 --retry 3
```

--------------------------------

### Use strategy.job-index to set unique log file names in a matrix workflow

Source: https://docs.github.com/en/actions/reference/workflows-and-actions/contexts

This workflow uses the strategy.job-index property to set a unique name for a log file for each job in a matrix. It runs a mock test and uploads the log as an artifact.

```yaml
name: Test strategy
on: push

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        test-group: [1, 2]
        node: [14, 16]
    steps:
      - run: echo "Mock test logs" > test-job-${{ strategy.job-index }}.txt
      - name: Upload logs
        uses: actions/upload-artifact@v4
        with:
          name: Build log for job ${{ strategy.job-index }}
          path: test-job-${{ strategy.job-index }}.txt
```

--------------------------------

### Workflow artifacts > Artifacts versus dependency caching

Source: https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts

Artifacts and caching are similar because they provide the ability to store files on GitHub, but each feature offers different use cases and cannot be used interchangeably.

* Use caching when you want to reuse files that don't change often between workflow runs, such as dependencies downloaded by a package management system, intermediate build outputs, or other files that are expensive to regenerate. Caching these files can speed up your workflow runs, though a job should always be able to re-download or regenerate these files if a cache isn't available.
* Use artifacts when you want to save files produced by a job to use or view after a workflow run has ended, such as built binaries or build logs, or when you want to pass files between jobs in a workflow.

For more information on dependency caching, see [Dependency caching reference](/en/actions/reference/workflows-and-actions/dependency-caching).

--------------------------------

### Installing dependencies with Bundler > Caching dependencies

Source: https://docs.github.com/en/actions/tutorials/build-and-test-code/ruby

If you're using a matrix build, you will want to include the matrix variables in your cache key. For example, if you have a matrix strategy for different ruby versions (`matrix.ruby-version`) and different operating systems (`matrix.os`), your workflow steps might look like this:
