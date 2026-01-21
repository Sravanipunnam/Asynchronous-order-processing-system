import pika
import json
import os

def publish_order(order_data):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=os.getenv("RABBITMQ_HOST", "localhost")
        )
    )

    channel = connection.channel()
    channel.queue_declare(queue="order_submissions", durable=True)

    channel.basic_publish(
        exchange="",
        routing_key="order_submissions",
        body=json.dumps(order_data),
        properties=pika.BasicProperties(delivery_mode=2)
    )

    connection.close()
