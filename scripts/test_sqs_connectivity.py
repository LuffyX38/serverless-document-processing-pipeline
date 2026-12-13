from uuid import uuid4

from app.adapters.aws.config import sqs_client, SQS_QUEUE_URL

def main() -> None:

    if not SQS_QUEUE_URL:
        raise RuntimeError("SQS_QUEUE_URL not found in env variables")

    body = f"connection test: {uuid4().hex}"
    sqs_client.send_message(QueueUrl=SQS_QUEUE_URL, MessageBody=body)
    print(f"Message sent to SQS queue: {body}")

    receipt_handle = None

    try:

        for _ in range(6):
            response = sqs_client.receive_message(
                QueueUrl=SQS_QUEUE_URL,
                MaxNumberOfMessages=1,
                WaitTimeSeconds=20,
            )
            print("\n\n complete response:", response,"\n\n")

            for message in response.get("Messages",[]):
                if message["Body"] == body:
                    receipt_handle = message["ReceiptHandle"]
                    print(f"Message received from SQS queue: {message['Body']}")
                    break

            if receipt_handle:
                break

        if not receipt_handle:
            print("Message not found in SQS queue. Retrying...")
            raise RuntimeError("Test message not found in SQS: it may still be in the queue")

        print("SQS send and receive verified.")


    finally:
        if receipt_handle:
            sqs_client.delete_message(QueueUrl=SQS_QUEUE_URL, ReceiptHandle=receipt_handle)
            print("Temporary message deleted from SQS queue.")

if __name__ == "__main__":
    main()