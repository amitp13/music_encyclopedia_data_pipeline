terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }

  # Where Terraform keeps its state ("notebook").
  # Backend blocks can't use variables; values must be literal.
  backend "s3" {
    bucket       = "amit-music-tfstate"
    key          = "main/terraform.tfstate"
    region       = "us-east-2"
    use_lockfile = true
    encrypt      = true
  }
}

provider "aws" {
  region = "us-east-2"
}

# Raw landing zone for ListenBrainz (and later MusicBrainz) data
resource "aws_s3_bucket" "raw" {
  bucket = "amit-music-raw"
}

# Keep old versions of files, so a bad ingestion run can be rolled back
resource "aws_s3_bucket_versioning" "raw" {
  bucket = aws_s3_bucket.raw.id

  versioning_configuration {
    status = "Enabled"
  }
}

# Make sure this bucket can never be made public by accident
resource "aws_s3_bucket_public_access_block" "raw" {
  bucket = aws_s3_bucket.raw.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}