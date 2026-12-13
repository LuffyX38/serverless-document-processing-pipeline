from app.adapters.aws.config import DYNAMODB_TABLE_NAME, dynamodb_client

def main() -> None:

    if not DYNAMODB_TABLE_NAME:
        raise RuntimeError("DYNAMODB_TABLE_NAME is not set in the environment variables.")

    table_name = DYNAMODB_TABLE_NAME
    job_id = "connectivity-test-001"
    item = {
        "job_id": {"S": job_id},
        "status": {"S": "connectivity-test"},
    }

    
    response = dynamodb_client.describe_table(TableName=table_name)
    print(f"complete table description: {response}")

    table = response.get("Table")
    if table["TableStatus"] != "ACTIVE":
        raise RuntimeError(f"DynamoDB table '{table_name}' is not active. Current status: {table['TableStatus']}")
    print("DynamoDB table is active and ready for operations.")

    record_created = False

    try:
        dynamodb_client.put_item(
            TableName=table_name,
            Item=item,
            ConditionExpression="attribute_not_exists(job_id)"  # Ensure no duplicate job_id
        )

        record_created = True

        response = dynamodb_client.get_item(
            TableName=table_name,
            Key={"job_id": {"S": job_id}},
            ConsistentRead=True #for strongly consistent read
        )

        if response.get("Item") != item:
            raise RuntimeError(f"Failed to retrieve the item from DynamoDB table, not found '{table_name}'.")
        print(f"Successfully created and retrieved item from DynamoDB table '{table_name}': {response['Item']}")

    finally:
        if record_created:
            dynamodb_client.delete_item(
                TableName=table_name,
                Key={"job_id": {"S": job_id}}
            )
            print(f"Successfully deleted item with job_id '{job_id}' from DynamoDB table '{table_name}'.")

            response = dynamodb_client.get_item(
                TableName=table_name,
                Key={"job_id": {"S": job_id}},
                ConsistentRead=True
            )

            if "Item" in response:
                raise RuntimeError(f"Failed to delete the item from DynamoDB table '{table_name}'.")
            print(f"Successfully verified deletion of item with job_id '{job_id}' from DynamoDB table '{table_name}'.")

if __name__ == "__main__":
    main()