
import os
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------
# 1. Load cleaned weather dataset
# ----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "weather_cleaned.csv"
)

CHART_DIR = os.path.join(BASE_DIR, "charts")

os.makedirs(CHART_DIR, exist_ok=True)

weather_data = pd.read_csv(FILE_PATH)

weather_data["date"] = pd.to_datetime(
    weather_data["date"],
    errors="coerce"
)

print("Weather dataset loaded successfully!")


# ----------------------------------
# 2. Temperature trend of a city
# ----------------------------------

def temperature_trend(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ].copy()

    if data.empty:
        print("City not found!")
        return

    data = data.sort_values("date")

    plt.figure(figsize=(10, 5))

    plt.plot(
        data["date"],
        data["temperature_2m_mean"],
        label="Average Temperature"
    )

    plt.title("Temperature Trend - " + city)
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        os.path.join(
            CHART_DIR,
            "temperature_trend.png"
        )
    )

    plt.show()
    plt.close()


# ----------------------------------
# 3. Average temperature by city
# ----------------------------------

def city_temperature_comparison():

    result = weather_data.groupby(
        "city"
    )["temperature_2m_mean"].mean()

    result = result.sort_values(ascending=False).head(10)

    plt.figure(figsize=(10, 5))

    result.plot(kind="bar")

    plt.title("Top 10 Cities - Average Temperature")
    plt.xlabel("City")
    plt.ylabel("Average Temperature (°C)")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            CHART_DIR,
            "city_temperature.png"
        )
    )

    plt.show()
    plt.close()


# ----------------------------------
# 4. Rainfall analysis
# ----------------------------------

def rainfall_comparison():

    result = weather_data.groupby(
        "city"
    )["precipitation_sum"].mean()

    result = result.sort_values(
        ascending=False
    ).head(10)

    plt.figure(figsize=(10, 5))

    result.plot(kind="bar")

    plt.title("Top 10 Cities - Average Daily Rainfall")
    plt.xlabel("City")
    plt.ylabel("Average Daily Rainfall (mm)")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            CHART_DIR,
            "rainfall_comparison.png"
        )
    )

    plt.show()
    plt.close()


# ----------------------------------
# 5. Humidity comparison
# ----------------------------------

def humidity_comparison():

    result = weather_data.groupby(
        "city"
    )["relative_humidity_2m_mean"].mean()

    result = result.sort_values(
        ascending=False
    ).head(10)

    plt.figure(figsize=(10, 5))

    result.plot(kind="bar")

    plt.title("Top 10 Cities - Average Humidity")
    plt.xlabel("City")
    plt.ylabel("Average Humidity (%)")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            CHART_DIR,
            "humidity_comparison.png"
        )
    )

    plt.show()
    plt.close()


# ----------------------------------
# 6. Visualization menu
# ----------------------------------

def visualization_menu():

    while True:

        print("\n========== WEATHER VISUALIZATION ==========")

        print("1. Temperature trend of a city")
        print("2. Average temperature comparison")
        print("3. Rainfall comparison")
        print("4. Humidity comparison")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            city = input("Enter city name: ")
            temperature_trend(city)

        elif choice == "2":

            city_temperature_comparison()

        elif choice == "3":

            rainfall_comparison()

        elif choice == "4":

            humidity_comparison()

        elif choice == "5":

            print("Exiting visualization module.")
            break

        else:

            print("Invalid choice. Please try again.")


# ----------------------------------
# 7. Run program
# ----------------------------------

if __name__ == "__main__":

    visualization_menu()
