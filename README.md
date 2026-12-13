# Serverless Document Processing Pipeline

A portfolio project for asynchronously converting documents with Python and AWS. The AWS storage and messaging integrations have been verified; the FastAPI application and conversion workflow are planned, not implemented yet.

## Planned architecture

1. FastAPI validates a document submission.
2. The original document is stored in S3.
3. Job metadata is stored in DynamoDB.
4. A message is sent to SQS.
5. Lambda processes the document and uploads the converted file to S3.
6. DynamoDB is updated with the job status.
7. FastAPI exposes job status and download endpoints.

## Technology stack

- Python, FastAPI, Pydantic, and Boto3
- Amazon S3, SQS, Lambda, and DynamoDB
- Pytest (planned)

## AWS resources

Region: `ap-southeast-2` (Sydney)

- S3 bucket: `amzn-s3-adz-first-bucket`
- SQS main queue: `document-processing-queue`
- SQS dead-letter queue: `document-processing-dlq`
- DynamoDB table: `document-processing-jobs`
  - Partition key: `job_id` (String)
  - Capacity mode: on-demand

## Local setup

Run these commands from the project root in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Environment configuration

Create a local `.env` file in the project root with these variables. Replace the placeholders with your own resource values. Do not put AWS access keys or secret keys in this file.

```dotenv
AWS_REGION=ap-southeast-2
S3_BUCKET_NAME=your-s3-bucket-name
SQS_QUEUE_URL=your-sqs-queue-url
DYNAMODB_TABLE_NAME=your-dynamodb-table-name
```

Configure AWS credentials through the AWS CLI or another Boto3 credential provider.

## AWS connectivity checks

From the project root with `.venv` active, run:

```powershell
python -m scripts.test_s3_connectivity
python -m scripts.test_sqs_connectivity
python -m scripts.test_dynamodb_connectivity
```

These scripts access real AWS resources and perform temporary test operations. AWS usage may incur charges; DynamoDB on-demand capacity is billed based on requests and storage. The project does not yet have a pytest suite or implemented FastAPI/Lambda workflow.