terraform {
  backend "s3" {
    bucket         = "amna-devops-tfstate" # your bucket name
    key            = "terraform/state.tfstate"
    region         = "us-east-1" # must match your AWS region
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}
