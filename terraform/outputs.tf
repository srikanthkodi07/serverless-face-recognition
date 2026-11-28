output "api_url" {
  description = "Base URL of the HTTP API."
  value       = aws_apigatewayv2_api.this.api_endpoint
}

output "input_bucket" {
  description = "Name of the S3 input bucket."
  value       = aws_s3_bucket.input.bucket
}

output "output_bucket" {
  description = "Name of the S3 output bucket."
  value       = aws_s3_bucket.output.bucket
}

output "lambda_function_name" {
  description = "Name of the Lambda function."
  value       = aws_lambda_function.this.function_name
}
