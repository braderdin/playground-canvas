# terraform — provider resource variable output state plan apply

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/developer_hashicorp_terraform
- Source: Context7 MCP

### Apply configuration

Source: https://developer.hashicorp.com/terraform/tutorials/cli/apply

When you approve the plan and apply this configuration, Terraform will:

1. Lock your workspace's state, so that no other instances of Terraform will attempt to modify your state or apply changes to your resources. If Terraform detects an existing lock file (`.terraform.tfstate.lock.info`), it will report an error and exit.
2. Create a plan, and wait for you to approve it. Alternatively, you can provide a saved plan created with the `terraform plan` command, in which case Terraform will not prompt for approval.
3. Execute the steps defined in the plan using the providers you installed when you initialized your configuration. Terraform executes steps in parallel when possible, and sequentially when one resource depends on another.
4. Update your workspace's state with a snapshot of the new state of your resources.
5. Unlock your workspace's state.
6. Report the changes it made, as well as any output values defined in your configuration.

--------------------------------

### Apply Terraform configuration with aws_region variable

Source: https://developer.hashicorp.com/terraform/tutorials/configuration-language/data-sources

Run terraform apply with the aws_region variable set to us-west-1 and confirm with yes. The output shows the applied resources and output values including app_security_group_ids, aws_region, lb_security_group_ids, private_subnet_ids, and public_subnet_ids.

```shell
$ terraform apply -var aws_region=us-west-1
##...

Plan: 34 to add, 0 to change, 0 to destroy.

##...

Do you want to perform these actions in workspace "learn-terraform-data-sources-vpc"?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

##...

Apply complete! Resources: 34 added, 0 changed, 0 destroyed.

Outputs:

app_security_group_ids = [
  "sg-00fc397fb1066b140",
]
aws_region = "us-west-1"
lb_security_group_ids = [
  "sg-0ab0e3a1416bac068",
]
private_subnet_ids = [
  "subnet-0e9855907f0bab6f4",
  "subnet-074a96820b50023bc",
]
public_subnet_ids = [
  "subnet-0303938fcbcdb0d16",
  "subnet-012e5c8724dfa5a0e",
]
```

--------------------------------

### Run terraform apply to create docker_image resource

Source: https://developer.hashicorp.com/terraform/tutorials/state/state-import

Run terraform apply and confirm with yes to create the image resource in state. The output shows the plan to create docker_image.nginx and the apply result.

```shell
$ terraform apply
docker_container.web: Refreshing state... [id=5cf0052f45a4c22e6b077ca476cd0f584f4e874b64c1a7c89e8a3ceb2e41bad6]

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  + create

Terraform will perform the following actions:

  # docker_image.nginx will be created
  + resource "docker_image" "nginx" {
      + id          = (known after apply)
      + image_id    = (known after apply)
      + name        = "nginx:latest"
      + repo_digest = (known after apply)
    }

Plan: 1 to add, 0 to change, 0 to destroy.

##...

Apply complete! Resources: 1 added, 0 changed, 0 destroyed
```

--------------------------------

### Provider configuration using input variables and local values

Source: https://developer.hashicorp.com/terraform/language/block/provider

Use this to set provider arguments from input variables and local values. The aws provider region is set from var.aws_region and default_tags from local.common_tags.

```terraform
variable "aws_region" {
  description = "The AWS region to deploy resources in"
  type        = string
  default     = "us-west-2"
}

locals {
  common_tags = {
    Environment = "production"
    Project     = "web-app"
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = local.common_tags
  }
}
```

--------------------------------

### Run terraform plan with aws_region variable

Source: https://developer.hashicorp.com/terraform/tutorials/configuration-language/functions

Run terraform plan with -var "aws_region=us-east-2" to review the execution plan. The output includes the selected AMI ID determined by the lookup function.

```shell
$ terraform plan -var "aws_region=us-east-2"
##...
Plan: 7 to add, 0 to change, 0 to destroy.

Changes to Outputs:
  + ami_value          = "ami-0ebc8f6f580a04647"
  + web_public_address = (known after apply)
  + web_public_ip      = (known after apply)
```
