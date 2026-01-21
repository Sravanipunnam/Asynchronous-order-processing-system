import pika
import json
import time
import random
import os
import logging
from db import upsert_order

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

def callback(ch, method, properties, body):
    order = json.loads(body)
    order_id = order["order_id"]

    try:
        logging.info(f"Processing order {order_id}")

        upsert_order(
            order_id,
            order["customer_id"],
            order["items"],
            "PROCESSING"
        )

        time.sleep(random.randint(1, 3))

        if random.random() < 0.2:
            raise Exception("Simulated failure")

        status = "COMPLETED"
    except Exception as e:
        logging.error(f"Order failed {order_id}: {e}")
        status = "FAILED"

    upsert_order(
        order_id,
        order["customer_id"],
        order["items"],
        status
    )

    event = {
        "order_id": order_id,
        "new_status": status,
        "timestamp": time.time()
    }

    ch.basic_publish(
        exchange="order_events",
        routing_key="",
        body=json.dumps(event)
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_worker():
    connection = connect_rabbitmq()
    channel = connection.channel()

    channel.queue_declare(queue="order_submissions", durable=True)
    channel.exchange_declare(exchange="order_events", exchange_type="fanout")

    channel.basic_consume(
        queue="order_submissions",
        on_message_callback=callback
    )

    logging.info("Worker started. Waiting for messages...")
    channel.start_consuming()

if __name__ == "__main__":
    start_worker()
