# 🛒 E-Commerce API

A production-inspired RESTful E-Commerce API built with **FastAPI**, **SQLAlchemy**, **PostgreSQL**, **JWT Authentication**, **Stripe Checkout**, and **Docker**.

This project was developed by following the **roadmap.sh E-Commerce API** project and extended with additional production-oriented features such as wishlist management, sales analytics, Dockerized deployment, secure authentication, and payment integration.

---

## Project Overview

This API provides a complete backend for an e-commerce platform where customers can browse products, manage shopping carts, place orders, make secure payments through Stripe, and maintain wishlists. Administrators can manage products, categories, inventory, and analyze sales data.

The project emphasizes clean architecture, modular design, authentication, payment processing, and containerized deployment.

---

# Features

## Authentication & Authorization

* JWT Authentication
* User Registration
* User Login
* Password Hashing using bcrypt
* Protected Routes
* Role-Based Authorization (Admin/User)

---

## Product Management

* Create Products
* Update Products
* Delete Products
* View Products
* Search Products
* Product Categories
* Inventory Management

---

## Shopping Cart

* Add Items to Cart
* Update Item Quantity
* Remove Items
* View Cart
* Automatic Total Price Calculation

---

## Wishlist

* Add Products to Wishlist
* Remove Wishlist Items
* View Wishlist
* Prevent Duplicate Wishlist Entries

---

## Order Management

* Create Orders
* Order History
* Order Status Tracking
* Checkout Validation

---

## Stripe Payment Integration

* Stripe Checkout Session
* Secure Payment Processing
* Payment Success Handling
* Stripe Webhooks
* Duplicate Payment Protection

---

## Sales Analytics

* Revenue Statistics
* Sales Summary
* Product Performance
* Order Analytics

---

## Database

* PostgreSQL
* SQLAlchemy ORM
* Relational Data Modeling

---

## Docker Support

* Dockerized FastAPI Application
* Dockerized PostgreSQL Database
* Docker Compose Configuration
* One-command project startup

---

## API Documentation

Interactive Swagger UI

```
/docs
```

Interactive ReDoc

```
/redoc
```

---

# Technology Stack

### Backend

* FastAPI
* Python

### Database

* PostgreSQL
* SQLAlchemy

### Authentication

* JWT
* Passlib (bcrypt)

### Payments

* Stripe

### Containerization

* Docker
* Docker Compose

### API Testing

* Swagger UI
* Postman

### Version Control

* Git
* GitHub

---

# Project Structure

```
ecommerce-api/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env
```

---

# Key Engineering Concepts Demonstrated

* REST API Design
* Dependency Injection
* Authentication & Authorization
* Password Security
* Database Relationships
* Payment Gateway Integration
* Webhooks
* Data Validation
* Error Handling
* Modular Project Structure
* Environment Variable Management
* Containerization
* API Documentation

---

# Security Features

* JWT Authentication
* Password Hashing
* Protected Endpoints
* Environment Variable Configuration
* Stripe Webhook Verification
* Input Validation
* SQL Injection Protection through SQLAlchemy ORM

---

# Docker

Run the entire application with:

```bash
docker compose up
```

This starts:

* FastAPI API
* PostgreSQL Database

---

# Future Improvements

* Refresh Tokens
* Email Verification
* Password Reset
* Product Images
* Reviews & Ratings
* Coupons & Discounts
* Pagination
* Redis Caching
* Background Tasks (Celery)
* Unit & Integration Testing
* CI/CD Pipeline
* Kubernetes Deployment

---

# Learning Outcomes

Through this project, I gained hands-on experience with:

* Building scalable REST APIs using FastAPI
* Designing relational database schemas
* Implementing secure JWT authentication
* Integrating third-party payment gateways (Stripe)
* Developing shopping cart and order management workflows
* Containerizing applications using Docker
* Working with PostgreSQL and SQLAlchemy ORM
* Structuring large backend applications using modular architecture
* Managing environment variables and production-ready configurations

---

# Roadmap.sh Project

This project is based on the **roadmap.sh E-Commerce API Project** and extends it with production-oriented features such as Docker, PostgreSQL, Wishlist, Sales Analytics, and Stripe payment integration.

https://roadmap.sh/projects/ecommerce-api

---

# Author

**Sai Pavan Mudrakola**

Backend Developer | Python | FastAPI | PostgreSQL | Docker
