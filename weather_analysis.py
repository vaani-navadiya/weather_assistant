
import os
import pandas as pd

# ----------------------------------
# 1. Load cleaned weather dataset
# ----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "weather_cleaned.csv"
)

weather_data = pd.read_csv(FILE_PATH)

weather_data["date"] = pd.to_datetime(
    weather_data["date"],
    errors="coerce"
)

# ----------------------------------
# 2. Get available cities
# ----------------------------------

def get_cities():

    cities = sorted(
        weather_data["city"].dropna().unique()
    )

    print("\nAvailable cities:")

    for city in cities:
        print("-", city)

    return cities


# ----------------------------------
# 3. Get weather information
# ----------------------------------

def city_weather(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nSorry, city not found.")
        print("Please check the available cities.")
        return

    latest_date = data["date"].max()

    latest = data[
        data["date"] == latest_date
    ].iloc[0]

    print("\nWeather information for", city)

    print("Latest available date:",
          latest_date.date())

    print("Maximum temperature:",
          latest["temperature_2m_max"], "°C")

    print("Minimum temperature:",
          latest["temperature_2m_min"], "°C")

    print("Average temperature:",
          latest["temperature_2m_mean"], "°C")

    print("Humidity:",
          latest["relative_humidity_2m_mean"], "%")

    print("Rainfall:",
          latest["precipitation_sum"], "mm")

    print("Wind speed:",
          latest["wind_speed_10m_max"], "km/h")


# ----------------------------------
# 4. Average temperature
# ----------------------------------

def average_temperature(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nCity not found.")
        return

    average = data["temperature_2m_mean"].mean()

    print(
        "\nAverage historical temperature in",
        city, "is",
        round(average, 2), "°C"
    )


# ----------------------------------
# 5. Highest temperature
# ----------------------------------

def highest_temperature(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nCity not found.")
        return

    hottest = data.loc[
        data["temperature_2m_max"].idxmax()
    ]

    print("\nHighest recorded dataset temperature in",
          city)

    print("Temperature:",
          hottest["temperature_2m_max"], "°C")

    print("Date:", hottest["date"].date())


# ----------------------------------
# 6. Lowest temperature
# ----------------------------------

def lowest_temperature(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nCity not found.")
        return

    coldest = data.loc[
        data["temperature_2m_min"].idxmin()
    ]

    print("\nLowest recorded dataset temperature in",
          city)

    print("Temperature:",
          coldest["temperature_2m_min"], "°C")

    print("Date:", coldest["date"].date())


# ----------------------------------
# 7. Rainfall analysis
# ----------------------------------

def rainfall_analysis(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nCity not found.")
        return

    rainfall = data["precipitation_sum"].mean()

    total_rainfall = data["precipitation_sum"].sum()

    print("\nRainfall analysis for", city)

    print("Average daily rainfall:",
          round(rainfall, 2), "mm")

    print("Total rainfall in dataset:",
          round(total_rainfall, 2), "mm")


# ----------------------------------
# 8. Humidity analysis
# ----------------------------------

def humidity_analysis(city):

    city = city.strip().title()

    data = weather_data[
        weather_data["city"] == city
    ]

    if data.empty:
        print("\nCity not found.")
        return

    humidity = data[
        "relative_humidity_2m_mean"
    ].mean()

    print("\nAverage humidity in",
          city, "is",
          round(humidity, 2), "%")


# ----------------------------------
# 9. Find hottest city
# ----------------------------------

def hottest_city():

    result = weather_data.groupby(
        "city"
    )["temperature_2m_mean"].mean()

    city = result.idxmax()

    print("\nHottest city by average historical temperature:",
          city)

    print("Average temperature:",
          round(result.max(), 2), "°C")


# ----------------------------------
# 10. Find coldest city
# ----------------------------------

def coldest_city():

    result = weather_data.groupby(
        "city"
    )["temperature_2m_mean"].mean()

    city = result.idxmin()

    print("\nColdest city by average historical temperature:",
          city)

    print("Average temperature:",
          round(result.min(), 2), "°C")


# ----------------------------------
# 11. Test the functions
# ----------------------------------

if __name__ == "__main__":

    print("WEATHER ANALYSIS MODULE")

    print("Total records:",
          len(weather_data))

    print("Total cities:",
          weather_data["city"].nunique())

    get_cities()

    # Change this city to one available in your dataset
    test_city = weather_data["city"].iloc[0]

    city_weather(test_city)
    average_temperature(test_city)
    highest_temperature(test_city)
    lowest_temperature(test_city)
    rainfall_analysis(test_city)
    humidity_analysis(test_city)

    hottest_city()
    coldest_city()
