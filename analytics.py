import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

FILE = "data.csv"

def eco_score(co2):
    score = max(0, 100 - (co2 * 2))
    return round(score, 2)

def show_trend():
    df = pd.read_csv(FILE)

    if df.empty:
        print("No data available.")
        return

    df["Day"] = range(1, len(df) + 1)

    plt.figure()
    plt.plot(df["Day"], df["CO2"])
    plt.title("Carbon Emission Trend")
    plt.xlabel("Day")
    plt.ylabel("CO2 Emission (kg)")
    plt.show()

def predict_next_emission():
    df = pd.read_csv(FILE)

    if len(df) < 2:
        print("Not enough data for prediction.")
        return None

    df["Day"] = range(1, len(df) + 1)

    X = df[["Day"]]
    y = df["CO2"]

    model = LinearRegression()
    model.fit(X, y)

    next_day = [[len(df) + 1]]
    prediction = model.predict(next_day)

    return round(prediction[0], 2)

def eco_tip(co2):
    if co2 > 25:
        return "High emission! Reduce travel and energy use."
    elif co2 > 15:
        return "Moderate emission. Consider greener alternatives."
    else:
        return "Excellent! You are eco-friendly today"