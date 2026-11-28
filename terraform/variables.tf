variable "project_name" {
  description = "Short name used as a prefix for all resources."
  type        = string
  default     = "face-recognition"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)."
  type        = string
  default     = "dev"
}

variable "aws_region" {
  description = "AWS region to deploy into."
  type        = string
  default     = "us-east-1"
}

variable "image_uri" {
  description = "ECR image URI for the Lambda container image (build and push it first)."
  type        = string
}
