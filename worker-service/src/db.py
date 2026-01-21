import psycopg2
import json
import os

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)

def upsert_order(order_id, customer_id, items, status):
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO orders (id, customer_id, status, items_json)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (id)
        DO UPDATE SET status = %s, updated_at = NOW();
    """, (
        order_id,
        customer_id,
        status,
        json.dumps(items),
        status
    ))
    conn.commit()
