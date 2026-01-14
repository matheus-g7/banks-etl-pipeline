# Banks ETL Pipeline

## Overview
This project implements a complete **ETL (Extract, Transform, Load) pipeline** in Python to collect data about the world’s largest banks, transform market capitalization values into multiple currencies, and store the processed data in both **CSV** and **SQLite** formats.

The pipeline is designed to simulate a **real-world data engineering workflow**, covering web data extraction, structured data transformation, and data persistence for further analysis.

---

## Project Objectives
- Extract structured financial data from a web-based source
- Transform market capitalization values using external exchange rate data
- Load processed data into reusable and queryable storage formats
- Demonstrate practical Python and data engineering skills

---

## Skills Demonstrated
- Web scraping using **BeautifulSoup**
- Data transformation and analysis with **Pandas** and **NumPy**
- Currency conversion using external datasets
- Data persistence with **CSV** and **SQLite**
- Basic logging and ETL pipeline design
- Version control using **Git and GitHub**

---

## Tech Stack
- **Python 3**
- **Requests**
- **BeautifulSoup4**
- **Pandas**
- **NumPy**
- **SQLite**

---

## ETL Workflow

### 1. Extract
- Data is scraped from an archived Wikipedia page listing the largest banks by market capitalization.

### 2. Transform
- Market capitalization values are originally provided in USD.
- Values are converted into the following currencies:
  - GBP
  - EUR
  - INR
- Exchange rates are loaded from an external CSV file.

### 3. Load
- The transformed dataset is stored as:
  - A CSV file (`Largest_banks_data.csv`)
  - A SQLite database table (`Largest_banks`)

---

## How to Run the Project
```bash
pip install -r requirements.txt
python etl_banks.py
