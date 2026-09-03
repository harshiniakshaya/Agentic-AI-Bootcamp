# AWS Integration Instructions

Follow these guidelines when building AWS integrations in Deep Agent workflows using Python `boto3`.

## 1. Authentication & Credentials Management
- Never hardcode `AWS_ACCESS_KEY_ID` or `AWS_SECRET_ACCESS_KEY` in code.
- Load credentials via environment variables (`.env`), IAM roles (for EC2/Lambda/ECS), or AWS CLI profiles (`~/.aws/credentials`).
- Explicitly pass `region_name` when instantiating `boto3.client` or `boto3.resource`.

## 2. Amazon S3 Best Practices
- Use `boto3.client('s3')` for file uploads/downloads, presigned URLs, and object metadata operations.
- Always handle `botocore.exceptions.ClientError` when checking object existence (`head_object`).
- Enable server-side encryption (`AES256` or `aws:kms`) when uploading sensitive documents.

## 3. Amazon Bedrock LLM Invocations
- Use `boto3.client('bedrock-runtime', region_name='us-east-1')`.
- Prefer the unified `converse()` API over model-specific `invoke_model()` calls for clean structured message payloads.
- Specify `inferenceConfig` (temperature, maxTokens, topP) explicitly.

## 4. Amazon DynamoDB Operations
- Use `boto3.resource('dynamodb')` for high-level object mapping and CRUD operations.
- Use `KeyConditionExpression` with `query()` rather than full table `scan()` operations for cost and latency efficiency.
- Handle `ProvisionedThroughputExceededException` with exponential backoff.
