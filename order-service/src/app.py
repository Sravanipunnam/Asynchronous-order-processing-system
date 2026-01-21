from fastapi import FastAPI
from uuid import uuid4
import logging

from src.schemas import OrderRequest
from src.rabbitmq import publish_order

app = FastAPI()

logging.basicConfig(level=logging.INFO)

@app.post("/api/orders", status_code=202)
def create_order(order: OrderRequest):
    order_id = str(uuid4())

    payload = {
        "order_id": order_id,
        "customer_id": str(order.customer_id),
        "items": [item.dict() for item in order.items]
    }

    publish_order(payload)

    logging.info(f"Order submitted: {order_id}")

    return {
        "order_id": order_id,
        "message": "Order received for processing."
    }
