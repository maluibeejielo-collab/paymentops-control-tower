
# PaymentOps Control Tower

## Overview

PaymentOps Control Tower is a payment reconciliation and operational monitoring application built using Python, PostgreSQL, SQL, and Streamlit.

The project simulates a banking payment environment in which transactions and settlement records originate from separate systems. It automatically identifies discrepancies, calculates reconciliation performance, and presents operational insights through an interactive dashboard.

All transaction data is synthetic.

## Business Problem

Financial institutions must reconcile payment instructions against settlement records to identify discrepancies and investigate potential processing issues.

Common reconciliation exceptions include:

- Missing settlements: Payments marked as settled without corresponding settlement records.
- Amount mismatches: Payment amounts that differ from recorded settlement amounts.
- Orphan settlements: Settlement records without matching payment transactions.

Manual reconciliation can be time-consuming and difficult to scale.

## Solution

PaymentOps Control Tower demonstrates an automated reconciliation workflow that:

1. Generates synthetic payment and settlement transactions.
2. Stores structured transaction records in PostgreSQL.
3. Uses SQL joins to identify reconciliation discrepancies.
4. Calculates reconciliation performance metrics.
5. Displays results through an interactive Streamlit dashboard.
6. Enables filtering by exception type.

## Technology Stack

- Python: Synthetic data generation and application logic
- PostgreSQL: Relational data storage and reconciliation
- SQL: Joins, CTEs, views, conditional aggregation, and exception detection
- Psycopg: Python-to-PostgreSQL connectivity
- Streamlit: Interactive monitoring dashboard

## System Architecture

Payment Data Generator (Python)
        |
        v
Synthetic CSV Files
        |
        v
PostgreSQL Database
        |
        v
SQL Reconciliation View
        |
        v
Python / Psycopg
        |
        v
Streamlit Dashboard

## Reconciliation Results

The demonstration dataset contains 200 payment records and 160 settlement records.

| Metric | Result |
|---|---:|
| Total Payments | 200 |
| Settled Payments | 160 |
| Failed Payments | 20 |
| Pending Payments | 20 |
| Expected Settlements | 160 |
| Matched Settlements | 158 |
| Reconciliation Match Rate | 98.75% |
| Reconciliation Exceptions | 3 |

### Detected Exceptions

| Payment ID | Exception Type | Details |
|---|---|---|
| PAY-00001 | Missing Settlement | $580.21 payment without a settlement record |
| PAY-00003 | Amount Mismatch | $1,833.43 difference |
| PAY-99999 | Orphan Settlement | $500.00 settlement without a payment record |

These exceptions were intentionally introduced to validate the reconciliation logic.

## Dashboard Features

- Payment transaction monitoring
- Settled, failed, and pending payment KPIs
- Reconciliation match-rate calculation
- Transaction-level exception reporting
- Interactive exception-type filtering
- PostgreSQL-backed results

## Key SQL Concepts Demonstrated

- INNER JOIN and LEFT JOIN
- FULL OUTER JOIN
- Common Table Expressions (CTEs)
- Conditional aggregation using FILTER
- CASE expressions
- SQL views
- NULL handling
- Data validation and reconciliation

## Project Status

The local prototype has been tested successfully, including database connectivity, KPI calculations, exception detection, and interactive filtering.

The application uses synthetic data and is intended for demonstration and educational purposes. It is not connected to live banking infrastructure.

## Author

Ejielo Ogbuefi

Business Intelligence | Data Analytics | AI Solutions
