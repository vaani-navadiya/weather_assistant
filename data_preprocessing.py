
import os
import pandas as pd

# ----------------------------------
# 1. Set project folder paths
# ----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

WEATHER_FILE = os.path.join(DATASET_DIR, "weather_daily.csv")
AIR_FILE = os.path.join(DATASET_DIR, "air_quality_daily.csv")
CITIES_FILE = os.path.join(DATASET_DIR, "cities.csv")


# ----------------------------------
# 2. Function to load a CSV file
# ----------------------------------

def load_dataset(file_path, dataset_name):

    if not os.path.exists(file_path):
        print(dataset_name, "file not found!")
        return None

    try:
        data = pd.read_csv(file_path)

        print("\n", dataset_name, "loaded successfully.")
        print("Rows and columns:", data.shape)
        print("Column names:", list(data.columns))

        return data

    except Exception as error:
        print("Error loading", dataset_name, ":", error)
        return None


# ----------------------------------
# 3. Load all three datasets
# ----------------------------------

weather = load_dataset(WEATHER_FILE, "Weather dataset")
air_quality = load_dataset(AIR_FILE, "Air quality dataset")
cities = load_dataset(CITIES_FILE, "Cities dataset")


# ----------------------------------
# 4. Clean the weather dataset
# ----------------------------------

def clean_weather_data(data):

    if data is None:
        return None

    required_columns = [
        "date",
        "city",
        "temperature_2m_max",
        "temperature_2m_min",
        "temperature_2m_mean",
        "precipitation_sum",
        "relative_humidity_2m_mean",
        "wind_speed_10m_max",
        "weather_code"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        print("\nRequired weather columns are missing:")
        print(missing_columns)
        print("Please check the column names printed above.")
        return None

    # Keep required columns
    data = data[required_columns].copy()

    # Convert date into datetime format
    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    # Clean city names
    data["city"] = (
        data["city"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    # Convert weather values into numbers
    numeric_columns = [
        "temperature_2m_max",
        "temperature_2m_min",
        "temperature_2m_mean",
        "precipitation_sum",
        "relative_humidity_2m_mean",
        "wind_speed_10m_max",
        "weather_code"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    # Remove rows without essential information
    data = data.dropna(
        subset=["date", "city", "temperature_2m_mean"]
    )

    # Remove duplicate city-date records
    data = data.drop_duplicates(
        subset=["date", "city"]
    )

    # Sort data
    data = data.sort_values(
        by=["city", "date"]
    )

    return data


# ----------------------------------
# 5. Clean the other two datasets
# ----------------------------------

def clean_general_data(data):

    if data is None:
        return None

    data = data.copy()

    # Remove completely empty rows and columns
    data = data.dropna(how="all")
    data = data.dropna(axis=1, how="all")

    # Remove duplicate rows
    data = data.drop_duplicates()

    return data


# ----------------------------------
# 6. Save cleaned datasets
# ----------------------------------

cleaned_weather = clean_weather_data(weather)
cleaned_air_quality = clean_general_data(air_quality)
cleaned_cities = clean_general_data(cities)


def save_dataset(data, filename):

    if data is not None:
        output_path = os.path.join(
            DATASET_DIR, filename
        )

        data.to_csv(output_path, index=False)

        print("\nSaved successfully:", filename)


save_dataset(cleaned_weather, "weather_cleaned.csv")
save_dataset(cleaned_air_quality, "air_quality_cleaned.csv")
save_dataset(cleaned_cities, "cities_cleaned.csv")


# ----------------------------------
# 7. Display weather dataset summary
# ----------------------------------

if cleaned_weather is not None:

    print("\n========== WEATHER DATA SUMMARY ==========")

    print("Total records:", len(cleaned_weather))

    print(
        "Total cities:",
        cleaned_weather["city"].nunique()
    )

    print(
        "Date range:",
        cleaned_weather["date"].min(),
        "to",
        cleaned_weather["date"].max()
    )

    print("\nMissing values:")
    print(cleaned_weather.isnull().sum())

    print("\nFirst five records:")
    print(cleaned_weather.head())

print("\nDATA PREPROCESSING COMPLETED!")
