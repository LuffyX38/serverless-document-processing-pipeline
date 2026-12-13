Amazon DynamoDB

Stores job information and processing status persistently.


Since we've decided to use DynamoDB instead of in-memory Python dictionaries, let's prepare it today.
- [ x ] Understand partition keys.
- [ x ] Create a table named document-processing-jobs.
- [ x ] Configure job_id as the partition key (String).
- [ x ] Select on-demand capacity.
- [ x ] Verify table access using Boto3.


chehck weather the table already exists or not 
`aws dynamodb describe-table --table-name document-processing-jobs --region ap-southeast-2 --query "Table.{Status:TableStatus,KeySchema:KeySchema,AttributeDefinitions:AttributeDefinitions,BillingMode:BillingModeSummary.BillingMode}" --output json`

create table

`aws dynamodb create-table --table-name document-processing-jobs --attribute-definitions AttributeName=job_id,AttributeType=S --key-schema AttributeName=job_id,KeyType=HASH --billing-mode PAY_PER_REQUEST --region ap-southeast-2`