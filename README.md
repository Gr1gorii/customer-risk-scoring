# Customer Risk Scoring API

A simple FastAPI project for calculating customer credit or loan risk based on financial and behavioral factors.

The application takes customer data, calculates a risk score, assigns a risk level, and returns a recommendation with the main risk factors.

This project was built as a backend portfolio project to practice FastAPI, Pydantic models, API endpoints, basic business logic, and automated testing.

## Features

- Customer risk scoring based on multiple factors
- Single customer scoring endpoint
- Batch scoring endpoint for multiple customers
- Risk levels: low, medium, high, critical
- Explanation of the main risk factors
- Maximum approved amount calculation
- Simple web interface for testing the API
- Unit tests with pytest

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTML
- CSS
- JavaScript

## How It Works

The project uses a rule-based scoring system.

The risk score is calculated using several customer-related factors:

- Credit score
- Debt-to-income ratio
- Missed payments in the last 12 months
- Annual income
- Requested loan amount
- Employment status
- Number of active loans
- Account age
- Country risk score

Each factor receives a score and a weight. The weighted contributions are added together to calculate the final risk score.

The final score is then used to classify the customer into one of four risk levels:

| Score Range | Risk Level |
|---|---|
| 0 - 24.99 | Low |
| 25 - 49.99 | Medium |
| 50 - 74.99 | High |
| 75 - 100 | Critical |

## Project Structure

```text
customer_risk_scoring/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── scorer.py
│   └── static/
│       └── index.html
│
├── tests/
│   ├── __init__.py
│   └── test_scorer.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/customer-risk-scoring.git
cd customer-risk-scoring
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

On Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

### Score One Customer

```http
POST /score
```

Example request:

```json
{
  "customer_id": "cust-001",
  "age": 35,
  "annual_income": 80000,
  "credit_score": 720,
  "employment_status": "employed",
  "debt_to_income_ratio": 0.25,
  "missed_payments_last_12m": 0,
  "account_age_months": 48,
  "active_loans_count": 1,
  "requested_amount": 20000,
  "country_risk_score": 1
}
```

Example response:

```json
{
  "customer_id": "cust-001",
  "total_score": 17.6,
  "risk_level": "low",
  "factors": [
    {
      "name": "Credit Score",
      "score": 25,
      "weight": 0.25,
      "contribution": 6.25,
      "description": "Good credit score"
    },
    {
      "name": "Debt-to-Income Ratio",
      "score": 30,
      "weight": 0.2,
      "contribution": 6,
      "description": "Moderate debt-to-income ratio"
    }
  ],
  "recommendation": "Approve — low risk customer. Standard terms apply.",
  "max_approved_amount": 20000
}
```

### Score Multiple Customers

```http
POST /score/batch
```

This endpoint accepts a list of customers and returns a risk result for each customer.

The maximum batch size is 100 customers.

## Running Tests

Run the tests with:

```bash
pytest
```

The tests check:

- Low risk customer profile
- Medium or high risk customer profile
- Critical risk customer profile
- Score boundaries
- Whether factor contributions match the final score


