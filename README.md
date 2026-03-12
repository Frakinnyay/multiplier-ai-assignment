# Fullstack Data Pipeline & Analytics Dashboard

This project implements an end-to-end data pipeline that cleans raw datasets, performs analytical processing, exposes results through a REST API, and visualizes insights through a web dashboard.

The goal of this assignment is to demonstrate skills in **data engineering, backend development, and frontend visualization**.

---

## Project Architecture

```
Raw CSV Data
      ↓
Data Cleaning (clean_data.py)
      ↓
Data Merging & Analysis (analyze.py)
      ↓
Processed Analytics CSV Files
      ↓
FastAPI Backend APIs
      ↓
React Dashboard Visualization
```

---

## Technologies Used

### Backend

* Python 3.9+
* Pandas
* NumPy
* FastAPI
* Uvicorn

### Frontend

* React (Vite)
* Chart.js
* Fetch API

---

## Dataset Description

Three datasets are used in this project.

| File          | Description                                                              |
| ------------- | ------------------------------------------------------------------------ |
| customers.csv | Contains customer records including duplicates and missing values        |
| orders.csv    | Contains transaction records with mixed date formats and missing amounts |
| products.csv  | Product catalog with categories and pricing                              |

---

## Part 1 — Data Cleaning

Script: `clean_data.py`

This script performs data preprocessing and cleaning tasks:

### Customers Dataset

* Removes duplicate customers based on `customer_id`
* Keeps the most recent `signup_date`
* Standardizes email addresses to lowercase
* Flags invalid emails using `is_valid_email`
* Parses `signup_date` into datetime format
* Removes whitespace from `name` and `region`
* Fills missing region values with `"Unknown"`

### Orders Dataset

* Parses `order_date` supporting multiple formats
* Removes rows where both `customer_id` and `order_id` are null
* Fills missing `amount` using the median value per product
* Normalizes order `status`
* Adds derived column `order_year_month`

### Output Files

```
data/processed/customers_clean.csv
data/processed/orders_clean.csv
```

---

## Part 2 — Data Merging & Analysis

Script: `analyze.py`

This script merges datasets and generates analytical outputs.

### Data Merging

1. `orders_clean` joined with `customers_clean`
2. Result joined with `products.csv`

### Analytical Outputs

| File                     | Description                                         |
| ------------------------ | --------------------------------------------------- |
| monthly_revenue.csv      | Monthly revenue from completed orders               |
| top_customers.csv        | Top 10 customers by total spending                  |
| category_performance.csv | Revenue, order count, and average value by category |
| regional_analysis.csv    | Customer count, orders, and revenue by region       |

All outputs are saved in:

```
data/processed/
```

---

## Part 3 — Backend API

Backend built using **FastAPI**.

### Available API Endpoints

| Endpoint           | Description          |
| ------------------ | -------------------- |
| /health            | API health check     |
| /api/revenue       | Monthly revenue data |
| /api/top-customers | Top customer list    |
| /api/categories    | Category performance |
| /api/regions       | Regional analysis    |

Run backend server:

```
uvicorn backend.main:app --reload
```

Backend runs on:

```
http://127.0.0.1:8000
```

API documentation available at:

```
http://127.0.0.1:8000/docs
```

---

## Part 4 — Frontend Dashboard

Frontend built using **React + Chart.js**.

Dashboard features:

* Monthly revenue trend (line chart)
* Top customers table
* Revenue by category (bar chart)

Start the frontend:

```
cd frontend
npm install
npm run dev
```

Frontend runs on:

```
http://localhost:5173
```

---

## Project Setup

### 1. Install Python dependencies

```
pip install pandas numpy fastapi uvicorn
```

### 2. Run Data Cleaning

```
python clean_data.py
```

### 3. Run Data Analysis

```
python analyze.py
```

### 4. Start Backend

```
uvicorn backend.main:app --reload
```

### 5. Start Frontend

```
cd frontend
npm install
npm run dev
```

---

## Key Features

* Automated data cleaning pipeline
* Multi-format date parsing
* Analytical dataset generation
* REST API for data access
* Interactive frontend dashboard

---

## Assumptions

* Orders with status other than `"completed"` are excluded from revenue calculations.
* Missing order amounts are filled using median values for the corresponding product.
* Invalid emails are flagged but not removed.

---

## Future Improvements

* Add date range filtering for revenue charts
* Implement search functionality for the top customers table
* Add automated unit tests using pytest
* Dockerize the backend service

---

## Author

Sunny Kumar Singh

B.Tech Computer Science Engineering (AI & ML)
Sharda University
