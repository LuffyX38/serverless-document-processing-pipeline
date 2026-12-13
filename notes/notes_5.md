
Amazon SQS

Allows FastAPI to submit processing jobs without waiting for document conversion to finish.


Today's tasks:
- [ x ] Create a Standard SQS queue.
- [ x ] Create a Dead Letter Queue (DLQ).
- [ x ] Configure a redrive policy.
- [ x ] Understand message visibility timeout.
- [ x ] Send a test message.
- [ x ] Receive the test message.
- [ x ] Delete the test message.
We'll use Standard Queue rather than FIFO because our application doesn't require strict message ordering.

The DLQ will help us isolate messages that repeatedly fail processing.

SQS currently provides a monthly allowance of one million requests under its Free Tier offer, subject to its conditions. 
Amazon Web Services, Inc.


1. send a test message - 

$queueUrl = aws sqs get-queue-url --queue-name document-processing-queue --region ap-southeast-2 --query QueueUrl --output text
aws sqs send-message --queue-url $queueUrl --region ap-southeast-2 --message-body "SQS verification test"

2. receive the sent message

aws sqs receive-message --queue-url $queueUrl --region ap-southeast-2 --max-number-of-messages 1 --wait-time-seconds 10

this will give u $receiptHandle along with the msg

3. delete the msg

for this requires msg $reciptHandle

$receiptHandle = 'PASTE_THE_FULL_RECEIPT_HANDLE_HERE'
aws sqs delete-message --queue-url $queueUrl --receipt-handle $receiptHandle --region ap-southeast-2