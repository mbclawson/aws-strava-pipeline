# Package the Lambda function code
data "archive_file" "lambda_zip" {
  type        = "zip"
  source_dir  = "${path.module}/../src"
  output_path = "${path.module}/lambda_deployment.zip"
}

# Lambda function
resource "aws_lambda_function" "simple_strava_pipeline" {
  filename         = data.archive_file.lambda_zip.output_path
  function_name    = "simple-strava-pipeline"
  role             = var.lambda_role_arn
  handler          = "lambda_function.upload_csv_to_s3"
  source_code_hash = data.archive_file.lambda_zip.output_base64sha256
  runtime          = "python3.13"
  layers = [
    "arn:aws:lambda:us-west-2:336392948345:layer:AWSSDKPandas-Python313:4"
  ]
  timeout = 120

  tags = {
    Name = "Project: simple-strava-pipeline"
  }
}
