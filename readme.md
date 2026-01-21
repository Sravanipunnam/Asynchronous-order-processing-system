# Asynchronous Order Processing System (Event-Driven Architecture)

## 📌 Overview
This project implements a **robust asynchronous order processing backend system** using an **Event-Driven Architecture (EDA)**.  
The system is designed to be **scalable, fault-tolerant, and loosely coupled**, leveraging **RabbitMQ** for message queuing and **Docker Compose** for orchestration.

Orders are accepted via a REST API and processed asynchronously by background workers, ensuring fast API responses and resilient backend processing.

---

## 🏗️ Architecture Overview

**Flow:**

Client  
→ Order API Service  
→ RabbitMQ Queue (`order_submissions`)  
→ Worker Service  
→ PostgreSQL Database  
→ RabbitMQ Exchange (`order_events`)  
→ Notification Service  

### Key Principles
- Asynchronous communication
- Event-driven design
- Service decoupling
- Fault tolerance
- Horizontal scalability

---

## 🧩 Services

### 1️⃣ Order Service (API)
- Built with **FastAPI**
- Endpoint: `POST /api/orders`
- Validates request payload
- Publishes order messages to RabbitMQ
- Responds immediately with `202 Accepted`

### 2️⃣ Worker Service
- Consumes messages from `order_submissions`
- Simulates order processing (delay + failure simulation)
- Persists order state in PostgreSQL
- Publishes events to `order_events` exchange

### 3️⃣ Notification Service
- Subscribes to `order_events`
- Logs order status updates

### 4️⃣ RabbitMQ
- Handles asynchronous message passing
- Ensures decoupling between services

### 5️⃣ PostgreSQL
- Stores order records and status lifecycle

---

## 📡 API Specification

### POST `/api/orders`

**Request Body**
```json
{
  "customer_id": "550e8400-e29b-41d4-a716-446655440000",
  "items": [
    {
      "product_id": "prod-abc",
      "quantity": 2
    }
  ]
}
```
## 🧪 Testing

### Unit Tests
- Implemented using **pytest**
- Validates API input validation and order submission behavior
- Executed **inside Docker containers** to ensure environment consistency


### Design Principles
- Asynchronous communication
- Event-driven architecture
- Loose coupling between services
- Fault tolerance and scalability

---

## 🧩 Services

### 1️⃣ Order Service (API)
- Built using **FastAPI**
- Exposes `POST /api/orders`
- Validates incoming request payload
- Publishes order messages to RabbitMQ
- Responds immediately with **202 Accepted**

### 2️⃣ Worker Service
- Consumes messages from `order_submissions` queue
- Simulates order processing with delay and failure handling
- Persists order data and status in PostgreSQL
- Publishes order status events to `order_events` exchange

### 3️⃣ Notification Service
- Subscribes to `order_events`
- Logs order status updates to console

### 4️⃣ RabbitMQ
- Handles asynchronous messaging
- Decouples API, worker, and notification services

### 5️⃣ PostgreSQL
- Stores order records and status lifecycle

---

## 🔐 Configuration

All sensitive and environment-specific configurations are managed using **environment variables**, including:
- Database credentials
- RabbitMQ host and ports
- Service connection details

This ensures:
- Improved security
- Easy environment switching
- Docker-friendly deployment

---

## ✅ Key Features

- Asynchronous, non-blocking order processing
- Event-driven communication using RabbitMQ
- Decoupled microservices architecture
- Simulated fault handling during order processing
- Clean service separation (API, Worker, Notification)
- Production-ready Docker Compose setup

---

## 🎯 Learning Outcomes

Through this project, the following skills were strengthened:
- Distributed systems design
- Message queue integration (RabbitMQ)
- Event-driven architecture (EDA)
- Docker-based microservices orchestration
- Backend system resilience and scalability

---

## 📌 Conclusion

This project demonstrates a **production-grade asynchronous backend system** built using modern backend engineering practices.  
It is well-suited for **high-throughput domains such as e-commerce, fintech, and logistics**, where scalability, fault tolerance, and responsiveness are critical.
