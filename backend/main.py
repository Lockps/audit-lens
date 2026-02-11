from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import camelot
import pandas as pd

app = FastAPI()

GOV_URL = "https://www.bb.go.th/en/topic3.php?gid=709&mid=456"
MARKET_API = "https://serpapi.com/search.json"

@app.get("/sync-and-audit")
def sync_data():
    response = requests.get(GOV_URL)
    soup = BeautifulSoup(response.text, 'html.parser')
    links = [a['href'] for a in soup.find_all('a', href=True) if '.pdf' in a['href']]
    
    target_pdf = links[0] 
    
    tables = camelot.read_pdf(target_pdf, pages='1-10', flavor='stream')
    df = tables[0].df
    
    results = []
    for index, row in df.iterrows():
        item_name = row[1]
        gov_price = clean_currency(row[5])
        
        if gov_price > 10000:
            market_price = get_market_price(item_name)
            markup = ((gov_price - market_price) / market_price) * 100
            
            results.append({
                "item": item_name,
                "gov_price": gov_price,
                "market_price": market_price,
                "markup": f"{markup:.2f}%",
                "status": "ALERT" if markup > 50 else "OK"
            })
            
    return {"latest_audit": results}

def clean_currency(value):
    return float(value.replace(',', '').split(' ')[0])

def get_market_price(item):
    return 5000.0