variable "aws_region" {
  default = "us-east-1"
}
variable "key_name" {
  description = "The name of the AWS key pair to use for EC2 instances"
  type        = string
}
# My public IP for bastion
variable "my_ip" {
  description = "203.130.22.162/32"
  type        = string
}

variable "jenkins_user" {
  description = "Admin username for Jenkins"
  type        = string
  sensitive   = true
}

variable "jenkins_password" {
  description = "Admin password for Jenkins"
  type        = string
  sensitive   = true
}

