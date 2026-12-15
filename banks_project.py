import requests
import datetime
from bs4 import BeautifulSoup
import sqlite3
import pandas as pd
import numpy as np

url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'

table_attribs = ['Name', 'MC_USD_Billion']
db_name = 'World_Economies.db'
table_name = 'Countries_by_GDP'
csv_path =  './exchange_rate.csv'



# Code for ETL operations on Country-GDP data

# Importing the required libraries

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

    df = pd.DataFrame(columns=table_attribs)
    response = requests.get(url, headers=Header)
    Data = BeautifulSoup(response.text, "lxml")
    tables = Data.find_all('tbody')
    rows = tables[0].find_all('tr')

    for row in rows:
        cols = row.find_all('td')
        if len(cols) >=2:
            data_dict = {
                "Name" : cols[1].contents[2].text,
                "MC_USD_Billion": float(cols[2].contents[0].text)
            }
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df,df1], ignore_index=True)
    return df

df = extract(url, table_attribs)
print(df)

def transform(df, csv_path):
    csv = pd.read_csv(csv_path)
    print(csv)
    return df

transform(df, csv_path)
