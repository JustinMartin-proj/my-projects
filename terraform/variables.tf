variable "aws_region" {
  description = "near PH" 
  type        = string
  default     = "ap-southeast-1"
}

variable "portfolio" {
  description = "workspace"
  type        = string
  default     = "my-projects"
}

variable "vpc_cidr" {
  description = "Using /16 CIDR block"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidrs" {
  description = "Two public subnet CIDRs across two AZs for ALB + EC2"
  type        = list(string)
  default     = ["10.0.1.0/24", "10.0.3.0/24"]
}

variable "private_subnet_cidrs" {
  description = "Private subnet CIDRs reserved for future DB/internal tiers"
  type        = list(string)
  default     = ["10.0.2.0/24"]
}

variable "instance_type" {
  description = "EC2"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = " "
  type        = string
  default     = ""
}

variable "ssh_allowed_cidr" {
  description = "for specific users only"
  type        = string
  default     = "0.0.0.0/0"
}

variable "db_name" {
  description = "db-name"
  type        = string
  default     = "hostingdb"
}

variable "db_user" {
  description = "db-username"
  type        = string
  default     = "admin"
}

variable "db_password" {
  description = "db-password"
  type        = string
  sensitive   = true
}

variable "repo_url" {
  description = "portfolio-workspace"
  type        = string
  default     = "https://github.com/JustinMartin-proj/my-projects.git"
}
