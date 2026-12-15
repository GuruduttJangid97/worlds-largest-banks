import requests
import datetime
from bs4 import BeautifulSoup
import sqlite3
import pandas as pd
import numpy as np

url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
Header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.google.com/"
}
response = requests.get(url, headers=Header)
Data = BeautifulSoup(response.text, "lxml")
print(Data)





