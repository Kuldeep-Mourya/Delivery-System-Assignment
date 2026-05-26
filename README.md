# FastBox Delivery System

## Project Overview

This project is a logistics delivery simulation system built using:

- Python
- Django
- Django REST Framework
- PostgreSQL

The system assigns packages to the nearest delivery agent using Euclidean distance and generates a delivery performance report.

---

# Features

- Warehouse Management
- Agent Management
- Package Management
- Delivery Simulation
- Euclidean Distance Calculation
- JSON Upload API
- Report Generation
- Exception Handling
- PostgreSQL Integration

---

# APIs

## Upload JSON

POST:
`/delivery/upload-json/`

Upload JSON test file.

---

## Run Delivery Simulation

POST:
`/delivery/run/`

Runs:
- nearest agent assignment
- distance calculation
- delivery simulation
- report generation

---

# Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL

---

# Assumptions

1. Each package is assigned to the nearest agent.
2. Euclidean distance formula is used.
3. Agent does not return to warehouse after delivery.
4. Efficiency = total_distance / packages_delivered.
5. Lowest efficiency value is considered best agent.

---

# Setup Instructions

## Install dependencies

pip install -r requirements.txt

---

## Run migrations

python manage.py makemigrations

python manage.py migrate

---

## Start server

python manage.py runserver

---

# Test APIs

Use:
- Postman
OR
- Thunder Client

---

# Author

Kuldeep Mourya
# Delivery-System-Assignment
