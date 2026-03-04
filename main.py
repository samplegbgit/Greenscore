from tracker import add_entry
from analytics import eco_score, show_trend, predict_next_emission, eco_tip
import pandas as pd

print("GreenScore – Carbon Footprint Tracker")

while True:
    print("\n1. Add Daily Activity")
    print("2. View Eco Score")
    print("3. Show Emission Trend")
    print("4. Predict Next Day Emission")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        km = float(input("Travel distance (km): "))
        electricity = float(input("Electricity used (kWh): "))
        meals = float(input("Non-veg meals today: "))

        co2 = add_entry(km, electricity, meals)
        print(f"Total CO2 Emission Today: {round(co2,2)} kg")

    elif choice == "2":
        df = pd.read_csv("data.csv")
        if df.empty:
            print("No data available.")
        else:
            last_co2 = df.iloc[-1]["CO2"]
            score = eco_score(last_co2)
            tip = eco_tip(last_co2)

            print(f"Today's CO2: {round(last_co2,2)} kg")
            print(f"Eco Score: {score}/100")
            print(f"Suggestion: {tip}")

    elif choice == "3":
        show_trend()

    elif choice == "4":
        prediction = predict_next_emission()
        if prediction:
            print(f"Predicted CO2 for tomorrow: {prediction} kg")

    elif choice == "5":
        break