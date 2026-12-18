import requests
import datetime
from bs4 import BeautifulSoup
import sqlite3
import pandas as pd
import numpy as np

url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'

table_attribs = ['Name', 'MC_USD_Billion']
db_name = 'Banks.db'
table_name = 'Largest_banks'
csv_path =  './exchange_rate.csv'
sql_connection = sqlite3.connect('Banks.db')

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S' # Year-Monthname-Day-Hour-Minute-Second 
    now = datetime.now() # get current timestamp 
    timestamp = now.strftime(timestamp_format)
    with open("./code_log.txt","a") as f: 
        f.write(timestamp + ' : ' + message + '\n')


def extract(url, table_attribs):
    Header = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/"
        }
    response = requests.get(url, headers=Header)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    tables = soup.find_all("tbody")

    rows = tables[0].find_all("tr")

    data = []

    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 3:
            data_dict = {
                "Name": cols[1].get_text(strip=True),
                "MC_USD_Billion": float(cols[2].get_text(strip=True))
            }

            data.append(data_dict)
    df = pd.DataFrame(data, columns=table_attribs)

    return df

df = extract(url, table_attribs)

def transform(df, csv_path):
    df1 = pd.read_csv(csv_path)
    dict = df1.set_index('Currency').to_dict()['Rate']
    
    eur_rate = float(dict['EUR'])
    gbp_rate = float(dict['GBP'])
    inr_rate = float(dict['INR'])

    df['MC_EUR_Billion'] = [np.round(x * eur_rate, 2) for x in df['MC_USD_Billion']]
    df['MC_GBP_Billion'] = [np.round(x * gbp_rate, 2) for x in df['MC_USD_Billion']]
    df['MC_INR_Billion'] = [np.round(x * inr_rate, 2) for x in df['MC_USD_Billion']]
    print(df)
    print(df['MC_EUR_Billion'][4])
    return df

transform(df, csv_path)

def load_to_csv(df, output_path):
    df.to_csv(output_path, index=False)

load_to_csv(df, './output.csv')

def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)
load_to_db(df, sql_connection, table_name)