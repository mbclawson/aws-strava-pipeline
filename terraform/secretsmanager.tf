resource "aws_secretsmanager_secret" "simple-strava-secret" {
  name = "simple-strava-api-secrets"
  tags = {
    Name = "Project: simple-strava-pipeline"
  }
}
