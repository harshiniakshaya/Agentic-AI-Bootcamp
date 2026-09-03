# AWS Boto3 Code Examples

This document provides practical Python `boto3` code snippets for common AWS services.

## 1. Amazon S3 File Upload and Presigned URL Generation

```python
import boto3
from botocore.exceptions import ClientError
from typing import Optional

def upload_file_to_s3(
    file_path: str,
    bucket_name: str,
    object_name: str,
    region: str = "us-east-1"
) -> bool:
    s3_client = boto3.client('s3', region_name=region)
    try:
        s3_client.upload_file(file_path, bucket_name, object_name)
        print(f"Successfully uploaded {file_path} to s3://{bucket_name}/{object_name}")
        return True
    except ClientError as e:
        print(f"S3 Upload Error: {e}")
        return False

def generate_presigned_url(
    bucket_name: str,
    object_name: str,
    expiration_seconds: int = 3600,
    region: str = "us-east-1"
) -> Optional[str]:
    s3_client = boto3.client('s3', region_name=region)
    try:
        url = s3_client.generate_presigned_url(
            'get_object',
            Params={'Bucket': bucket_name, 'Key': object_name},
            ExpiresIn=expiration_seconds
        )
        return url
    except ClientError as e:
        print(f"Error generating presigned URL: {e}")
        return None
```

## 2. Amazon Bedrock Converse API Call

```python
import boto3
from botocore.exceptions import ClientError

def invoke_bedrock_converse(prompt_text: str, model_id: str = "anthropic.claude-3-5-sonnet-20240620-v1:0"):
    bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
    messages = [
        {
            "role": "user",
            "content": [{"text": prompt_text}]
        }
    ]
    try:
        response = bedrock.converse(
            modelId=model_id,
            messages=messages,
            inferenceConfig={"maxTokens": 500, "temperature": 0.3}
        )
        output_text = response['output']['message']['content'][0]['text']
        return output_text
    except ClientError as e:
        print(f"Bedrock API Error: {e}")
        return None

# Usage
res = invoke_bedrock_converse("Summarize CloudWatch log stream best practices.")
print("Bedrock Response:", res)
```

## 3. DynamoDB Item Retrieval

```python
import boto3
from botocore.exceptions import ClientError

def get_agent_session(session_id: str, table_name: str = "AgentSessions"):
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    table = dynamodb.Table(table_name)
    try:
        response = table.get_item(Key={'session_id': session_id})
        return response.get('Item')
    except ClientError as e:
        print(f"DynamoDB Error: {e}")
        return None
```
