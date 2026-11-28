variable "aws_region" {
  description = "AWS region for the EKS environment"
  type        = string
  default     = "ap-south-1"
}
variable "cluster_name" {
  description = "EKS cluster name"
  type        = string
  default     = "cloudops-pro"
}
variable "kubernetes_version" {
  description = "Supported Kubernetes version in the selected AWS region"
  type        = string
  default     = "1.31"
}
