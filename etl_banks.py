import requests
import pandas as pd
import numpy as np
import sqlite3
from bs4 import BeautifulSoup
from datetime import datetime


url = 'https://web.archive.org/web/20230908091635%20/https://en.wikipedia.org/wiki/List_of_largest_banks'
table_attribs = ["Name", "MC_USD_Billion"]
db_name = 'Banks.db'
table_name = 'Largest_banks'
output_path = './Largest_banks_data.csv'


def log_progress(message):
    timestamp_format = '%Y-%m-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format) 
    with open("./code_log.txt","a") as f: 
        f.write(timestamp + ' : ' + message + '\n')

log_progress("Preliminaries complete. Initiating ETL process")


def extract(url, table_attribs):
    page = requests.get(url).text
    data = BeautifulSoup(page, 'html.parser')

    rows_list = []
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')

    for row in rows:
        col = row.find_all('td')
        if len(col) != 0:
            bank_name = col[1].find_all('a')[1].get_text() if col[1].find_all('a') else col[1].get_text().strip()
            market_cap = col[2].get_text().strip()

            rows_list.append({
                "Name": bank_name,
                "MC_USD_Billion": float(market_cap)
            })

    df = pd.DataFrame(rows_list, columns=table_attribs)
    return df

df = extract(url,table_attribs)

log_progress("Data extraction complete. Initiating Transformation process")


csv_path = './exchange_rate.csv'

def transform(df, csv_path):
    exchange_rate_df = pd.read_csv(csv_path)
    exchange_rate = exchange_rate_df.set_index('Currency').to_dict()['Rate']

    df['MC_GBP_Billion'] = [np.round(x * exchange_rate['GBP'], 2) for x in df['MC_USD_Billion']]
    df['MC_EUR_Billion'] = [np.round(x * exchange_rate['EUR'], 2) for x in df['MC_USD_Billion']]
    df['MC_INR_Billion'] = [np.round(x * exchange_rate['INR'], 2) for x in df['MC_USD_Billion']]

    return df

df = transform(df,csv_path)
print(df)

log_progress("Data transformation complete. Initiating Loading process")

print(f"Market Capitalization of the 5th largest bank in EUR: {df['MC_EUR_Billion'][4]}")


def load_to_csv(df, output_path):
    df.to_csv(output_path, index=False)

load_to_csv(df,output_path)
log_progress("Data saved to CSV file")


def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)

conn = sqlite3.connect('Banks.db')
log_progress("SQL Connection initiated")

load_to_db(df, conn, table_name)
log_progress("Data loaded to Database as a table, Executing queries")
conn.close()

conn = sqlite3.connect('Banks.db')

def run_queries(query_statement, sql_connection):
    print(query_statement)
    print(pd.read_sql(query_statement, sql_connection))
    print()

query_1 = "SELECT * FROM Largest_banks"
run_queries(query_1, conn)

query_2 = "SELECT AVG(MC_GBP_Billion) FROM Largest_banks"
run_queries(query_2, conn)

query_3 = "SELECT Name FROM Largest_banks LIMIT 5"
run_queries(query_3, conn)

log_progress("Process Complete")

conn.close()
log_progress("Server Connection closed")