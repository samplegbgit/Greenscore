import pandas as pd
import os
from datetime import datetime

FILE = "data.csv"

def init_file():
    if not os.path.exists(FILE) or os.stat(FILE).st_size == 0:
        df = pd.DataFrame(columns=[
            "Date", "Travel_km", "Electricity_kWh",
            "Meals", "CO2"
        ])
        df.to_csv(FILE, index=False)

def calculate_co2(km, electricity, meals):

    travel_factor = 0.21   
    electricity_factor = 0.8
    meal_factor = 2.5         
    
    return (km * travel_factor) + \
           (electricity * electricity_factor) + \
           (meals * meal_factor)

def add_entry(km, electricity, meals):
    init_file()
    df = pd.read_csv(FILE)

    co2 = calculate_co2(km, electricity, meals)
    today = datetime.now().strftime("%Y-%m-%d")

    new_entry = {
        "Date": today,
        "Travel_km": km,
        "Electricity_kWh": electricity,
        "Meals": meals,
        "CO2": co2
    }

    df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
    df.to_csv(FILE, index=False)

    return co2