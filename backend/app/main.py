from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import camelot
import pandas as pd

from app.pdfReader.pdf_reader import test_pdf
from app.comparePrice.compare_price import test_compare_price


app = FastAPI()

GOV_URL = "https://www.bb.go.th/en/topic3.php?gid=709&mid=456"
MARKET_API = "https://serpapi.com/search.json"

@app.get("/")
def read_root():
    return {"message": "Hello"}

def clean_currency(value):
    return float(value.replace(',', '').split(' ')[0])

def get_market_price():
    return 5000.0

@app.get("/pdf")
def test():
    return test_pdf();

@app.get("/compare")
def test2():
    return test_compare_price();