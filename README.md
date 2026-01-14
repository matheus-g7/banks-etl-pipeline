# Banks ETL Pipeline

## Overview
This project implements an ETL (Extract, Transform, Load) pipeline in Python that collects data about the largest banks in the world, transforms market capitalization values into multiple currencies, and stores the results in both CSV and SQLite formats.

## What This Project Demonstrates
- Web scraping with BeautifulSoup
- Data transformation with Pandas and NumPy
- Currency conversion using external data
- Data persistence using CSV and SQLite
- Basic logging and ETL workflow design

## Tech Stack
- Python
- Requests
- BeautifulSoup
- Pandas
- NumPy
- SQLite

## ETL Workflow
1. **Extract** data from an archived Wikipedia page
2. **Transform** market capitalization values from USD to GBP, EUR, and INR
3. **Load** the processed data into:
   - CSV file
   - SQLite database

## How to Run the Project
```bash
pip install -r requirements.txt
python etl_banks.py