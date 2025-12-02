# simple_etl.py
import requests
import pandas as pd
from datetime import datetime

API_KEY = "4ff7abb2cd202badcf303f6264c2325e"

def extract():
    url = f"https://api.openweathermap.org/data/2.5/weather?q=Muscat&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()
    return data

def transform(data):
    df = pd.DataFrame([{
        "time": datetime.now(),
        "temp_kelvin": data["main"]["temp"],
        "temp_celsius": data["main"]["temp"] - 273.15,
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["main"]
    }])
    return df

def load(df):
    df.to_csv("weather_output.csv", mode="a", index=False)
    print("Saved to weather_output.csv")

def run_etl():
    print("Extracting...")
    data = extract()
    print("Transforming...")
    df = transform(data)
    print("Loading...")
    load(df)
    print("ETL Completed.")

if __name__ == "__main__":
    run_etl()
