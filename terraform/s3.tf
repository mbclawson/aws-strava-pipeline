resource "aws_s3_bucket" "simple-strava-bucket" {
  bucket = "simple-strava-activities"
  tags = {
    Name = "Project: simple-strava-pipeline"
  }
  force_destroy = false
}
