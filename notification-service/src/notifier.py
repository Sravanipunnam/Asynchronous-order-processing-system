import pika
import json
import time
import os
import logging

logging.basicConfig(level=logging.INFO)

def connect_rabbitmq():
    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=os.getenv("RABBITMQ_HOST"),
                    heartbeat=600,
                    blocked_connection_timeout=300
                )
            )
            logging.info("Connected to RabbitMQ")
            return connection
        except pika.exceptions.AMQPConnectionError:
            logging.warning("RabbitMQ not ready, retrying in 5 seconds...")
            time.sleep(5)

def start_notifier():
    connection = connect_rabbitmq()
    channel = connection.channel()

    channel.exchange_declare(exchange="order_events", exchange_type="fanout")

    result = channel.queue_declare(queue="", exclusive=True)
    queue_name = result.method.queue

    channel.queue_bind(exchange="order_events", queue=queue_name)

    logging.info("Notification service started. Waiting for events...")

    def callback(ch, method, properties, body):
        event = json.loads(body)
        logging.info(
            f"Received order event: Order {event['order_id']} "
            f"→ {event['new_status']} at {event['timestamp']}"
        )
        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_consume(queue=queue_name, on_message_callback=callback)
    channel.start_consuming()

if __name__ == "__main__":
    start_notifier()
