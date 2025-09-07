#1
import yfinance as yf

tesla_data = yf.download('TSLA', start='2010-01-01', end='2025-01-01')
tesla_data.reset_index(inplace=True)
print(tesla_data.head())

#2
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
html_data = requests.get(url, headers={'User-Agent':'Mozilla/5.0'}).text
soup = BeautifulSoup(html_data, "html.parser")

tables = soup.find_all("table")
tesla_revenue = pd.DataFrame(columns=["Date", "Revenue"])

for table in tables:
    if "Tesla Quarterly Revenue" in str(table):
        rows = table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$","").replace(",","")
                if revenue != "":
                    tesla_revenue = pd.concat([tesla_revenue, pd.DataFrame([[date, int(revenue)]], columns=["Date","Revenue"])], ignore_index=True)

print(tesla_revenue.tail())

#Question 3 – GameStop Stock Data (yfinance)
gme_data = yf.download('GME', start='2010-01-01', end='2025-01-01')
gme_data.reset_index(inplace=True)
print(gme_data.head())

# Question 4 – GameStop Revenue Data (Web Scraping)
url_gme = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
html_data_gme = requests.get(url_gme, headers={'User-Agent':'Mozilla/5.0'}).text
soup_gme = BeautifulSoup(html_data_gme, "html.parser")
tables_gme = soup_gme.find_all("table")

gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for table in tables_gme:
    if "GameStop Quarterly Revenue" in str(table):
        rows = table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$","").replace(",","")
                if revenue != "":
                    gme_revenue = pd.concat([gme_revenue, pd.DataFrame([[date, int(revenue)]], columns=["Date","Revenue"])], ignore_index=True)

print(gme_revenue.tail())

# Question 5 – Tesla Stock Graph
import matplotlib.pyplot as plt

def make_graph(df, title):
    plt.figure(figsize=(12,6))
    plt.plot(df['Date'], df['Close'])
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Stock Price")
    plt.xticks(rotation=45)
    plt.show()

# make_graph(tesla_data, "Tesla Stock Price Over Time")
# Question 6 – GameStop Stock Graph
make_graph(gme_data, "GameStop Stock Price Over Time")
