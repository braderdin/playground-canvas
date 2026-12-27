# semgrep — rules yaml scan sast ci python javascript

- Category: IDE_Network_Security_VPN
- Library ID: /semgrep/semgrep-docs
- Source: Context7 MCP

### Configure your CI job > Customize rules and rulesets > Add rules to scan with `semgrep scan`

Source: https://github.com/semgrep/semgrep-docs/blob/main/docs/deployment/oss-deployment.mdx

You can customize what rules to run in your CI job. The rules and rulesets can come from the [Semgrep Registry](https://semgrep.dev/explore/), or your own rules. The sources for rules to scan with are:

* The value of the `SEMGREP_RULES` environment variable.
* The value passed after `--config`. You can use multiple `--config` arguments, one per value. For example: `semgrep scan --config p/default --config p/comment`.

The `SEMGREP_RULES` environment variable accepts a list of local and remote rules and rulesets to run. The `SEMGREP_RULES` list is delimited by a space (` `) if the variable is exported from a shell command or script block. For example, see the following BitBucket Pipeline snippet:

```yaml
# ...
  script:
    - export SEMGREP_RULES="p/nginx p/ci no-exec.yml"
    - semgrep ci
# ...
```

The line defining `SEMGREP_RULES` defines three different sources, delimited by a space:

```bash
- export SEMGREP_RULES="p/nginx p/ci no-exec.yml"
```

The example references two rulesets from Semgrep Registry (`p/nginx` and `p/ci`) and a rule available in the repository (`no-exec.yml`).

If the `SEMGREP_RULES` environment variable is defined from a YAML block, the list of rules and rulesets to run is delimited by a newline. See the following example of a GitLab CI/CD snippet:

```yaml
# ...
variables:
  SEMGREP_RULES: >-
    p/nginx
    p/ci
    no-exec.yml
# ...
```

--------------------------------

### Semgrep CE GitLab CI/CD configuration

Source: https://github.com/semgrep/semgrep-docs/blob/main/docs/snippets/semgrep-ci/sample-ci-configs.mdx

Use this YAML snippet to create a GitLab CI job that runs `semgrep scan --config auto .` for Semgrep CE scans using rules configured for your programming language. It includes rules for merge request and mainline branch scans. Customize the scan by entering custom rules or other rulesets.

```yaml
semgrep:
  # A Docker image with Semgrep installed.
  image: semgrep/semgrep
  # Run the "semgrep scan" command on the command line of the docker image.
  script: semgrep scan --config auto .

  rules:
  # Scan in MRs.
  - if: $CI_MERGE_REQUEST_IID

  # Scan mainline (default) branches and report all findings.
  - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH



```

--------------------------------

### GitLab CI job to upload Semgrep findings to GitLab Security Dashboard

Source: https://github.com/semgrep/semgrep-docs/blob/main/docs/kb/semgrep-ci/upload-ci-findings-to-gitlab.mdx

GitLab CI/CD job configuration that runs Semgrep with diff-aware scanning on merge requests and full scans on default branches. It sets SEMGREP_APP_TOKEN and SEMGREP_GITLAB_JSON to upload findings to the GitLab SAST dashboard, then runs `semgrep ci --code --gitlab-sast` and saves the report as a GitLab SAST artifact.

```yaml
semgrep:
  # A Docker image with Semgrep installed.
  image: semgrep/semgrep

  rules:
    # Scan changed files in MRs, (diff-aware scanning):
    - if: $CI_MERGE_REQUEST_IID

    # Scan mainline (default) branches and report all findings.
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

  variables:
    # Connect to Semgrep AppSec Platform through your SEMGREP_APP_TOKEN.
    # Generate a token from Semgrep AppSec Platform > Settings
    # and add it as a variable in your GitLab CI/CD project settings.
    SEMGREP_APP_TOKEN: $SEMGREP_APP_TOKEN

    # Upload findings to GitLab SAST Dashboard:
    SEMGREP_GITLAB_JSON: "1"

  # Run the "semgrep ci" command on the command line of the docker image and send findings
  # to GitLab SAST.
  script: semgrep ci --code --gitlab-sast > gl-sast-report.json || true
  artifacts:
    reports:
      sast: gl-sast-report.json
```

--------------------------------

### Run multiple rules and rulesets with --config

Source: https://github.com/semgrep/semgrep-docs/blob/main/docs/running-rules.mdx

Uses the --config flag multiple times to run a scan with multiple rules and rulesets. Example scans with Semgrep's Python ruleset and a custom rule saved to RULE_NAME.YAML. Update the placeholder values accordingly.

```bash
semgrep scan --config p/python --config PATH/TO/RULE_NAME.YAML
```

--------------------------------

### Scan with a custom rules file

Source: https://github.com/semgrep/semgrep-docs/blob/main/docs/customize-semgrep-ce.mdx

Use the --config flag with a local file path to scan with your own rules.

```bash
# Scan with the rules defined in your custom rules.yaml file
semgrep scan --config rules.yaml
```
