provider "aws" {
  region = "us-east-1" # Or your desired AWS region
}

resource "aws_s3_bucket" "example_bucket" {
  bucket = "nishtech-terraform-demo-bucket-12345" # Replace with a globally unique bucket name
  acl    = "private"

  tags = {
    Name        = "nishtechDemoBucket"
    Environment = "Demo"
  }
}

output "bucket_name" {
  value       = aws_s3_bucket.example_bucket.bucket
  description = "The name of the S3 bucket"
}