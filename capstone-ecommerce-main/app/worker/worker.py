import boto3
import pymysql
import os
import json
import time

#  Database Connection (RDS MySQL) 
def get_db_connection():
    connection = pymysql.connect(
        host=os.environ.get('DB_HOST'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME'),
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection

#  SQS Connection 
def get_sqs_client():
    return boto3.client('sqs', region_name=os.environ.get('AWS_REGION', 'us-east-1'))

#Process a Single Order 
def process_order(order):
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = """
                INSERT INTO orders (product_id, quantity, status)
                VALUES (%s, %s, %s)
            """
            cursor.execute(sql, (
                order.get('product_id'),
                order.get('quantity'),
                'processed'
            ))
        connection.commit()
        print(f"✅ Order processed: {order}")
    except Exception as e:
        print(f"❌ Failed to process order: {e}")
    finally:
        connection.close()

#  Main Polling Loop 
def main():
    sqs = get_sqs_client()
    queue_url = os.environ.get('SQS_QUEUE_URL')

    print("🚀 Worker started — polling SQS queue...")

    while True:
        # Poll SQS for messages
        response = sqs.receive_message(
            QueueUrl=queue_url,
            MaxNumberOfMessages=10,
            WaitTimeSeconds=20        # Long polling — saves cost
        )

        messages = response.get('Messages', [])

        if not messages:
            print("⏳ No messages — waiting...")
            continue

        for message in messages:
            try:
                # Parse the order from the message
                order = json.loads(message['Body'])

                # Process the order into RDS MySQL
                process_order(order)

                # Delete message from SQS after successful processing
                sqs.delete_message(
                    QueueUrl=queue_url,
                    ReceiptHandle=message['ReceiptHandle']
                )
                print(f"🗑️ Message deleted from queue")

            except Exception as e:
                print(f"❌ Error handling message: {e}")

        # Small pause before next poll
        time.sleep(1)


if __name__ == '__main__':
    main()
