# Terraform — AWS EKS foundation

This example provisions an EKS cluster and managed node group using the community EKS module. It is intentionally parameterized. Review AWS costs, region, IAM permissions, module versions and organizational policies before applying.

```bash
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
```

Use a remote encrypted S3 backend with state locking for a shared/production environment. The local backend in this starter is for learning only. Never commit state or real tfvars.
