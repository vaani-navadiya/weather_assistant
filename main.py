
import os
import pandas as pd

from nlp import understand_message
from recommendation import generate_recommendations

from visualization import (
    temperature_trend,
    city_temperature_comparison,
    rainfall_comparison,
    humidity_comparison
)

from database import (
    initialize_database,
    save_chat_history,
    show_chat_history
)


# -----------------------------------
# 1. LOAD WEATHER DATASET
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "weather_cleaned.csv"
)

weather_data = pd.read_csv(DATA_PATH)

weather_data["date"] = pd.to_datetime(
    weather_data["date"],
    errors="coerce"
)

weather_data["city"] = weather_data["city"].astype(str).str.strip()

available_cities = weather_data["city"].dropna().unique().tolist()


# -----------------------------------
# 2. FIND CITY WEATHER DATA
# -----------------------------------

def get_city_data(city):

    matching_data = weather_data[
        weather_data["city"].str.lower() == city.lower()
    ]

    return matching_data.sort_values("date")


# -----------------------------------
# 3. GENERATE WEATHER RESPONSE
# -----------------------------------

def generate_weather_response(intent, city):

    if intent in [
        "city_weather",
        "average_temperature",
        "highest_temperature",
        "lowest_temperature",
        "rainfall",
        "humidity"
    ]:

        if not city:
            return "Please mention a city name in your question."

        city_data = get_city_data(city)

        if city_data.empty:
            return "Sorry, I could not find weather data for " + city + "."

        latest = city_data.iloc[-1]

        if intent == "city_weather":

            return (
                "Historical weather information for " + city + "\n"
                "Latest available date: " + str(latest["date"].date()) + "\n"
                "Maximum temperature: " + str(latest["temperature_2m_max"]) + " °C\n"
                "Minimum temperature: " + str(latest["temperature_2m_min"]) + " °C\n"
                "Average temperature: " + str(latest["temperature_2m_mean"]) + " °C\n"
                "Rainfall: " + str(latest["precipitation_sum"]) + " mm\n"
                "Humidity: " + str(latest["relative_humidity_2m_mean"]) + "%"
            )

        elif intent == "average_temperature":

            average = city_data["temperature_2m_mean"].mean()

            return (
                "Average temperature in " + city +
                " across the available historical records is "
                + str(round(average, 2)) + " °C."
            )

        elif intent == "highest_temperature":

            highest = city_data["temperature_2m_max"].max()

            return (
                "Highest recorded maximum temperature in "
                + city + " is " + str(round(highest, 2)) + " °C."
            )

        elif intent == "lowest_temperature":

            lowest = city_data["temperature_2m_min"].min()

            return (
                "Lowest recorded minimum temperature in "
                + city + " is " + str(round(lowest, 2)) + " °C."
            )

        elif intent == "rainfall":

            rainfall = city_data["precipitation_sum"].mean()

            return (
                "Average daily rainfall in " + city +
                " across the available records is "
                + str(round(rainfall, 2)) + " mm."
            )

        elif intent == "humidity":

            humidity = city_data["relative_humidity_2m_mean"].mean()

            return (
                "Average relative humidity in " + city +
                " across the available records is "
                + str(round(humidity, 2)) + "%."
            )

    elif intent == "hottest_city":

        city_averages = weather_data.groupby("city")[
            "temperature_2m_mean"
        ].mean()

        city_name = city_averages.idxmax()
        temperature = city_averages.max()

        return (
            "The hottest city by average temperature in this dataset is "
            + city_name + " with "
            + str(round(temperature, 2)) + " °C."
        )

    elif intent == "coldest_city":

        city_averages = weather_data.groupby("city")[
            "temperature_2m_mean"
        ].mean()

        city_name = city_averages.idxmin()
        temperature = city_averages.min()

        return (
            "The coldest city by average temperature in this dataset is "
            + city_name + " with "
            + str(round(temperature, 2)) + " °C."
        )

    return "Sorry, I could not understand your question."


# -----------------------------------
# 4. HANDLE EXTRA CHATBOT COMMANDS
# -----------------------------------

def get_extra_intent(message):

    message = message.lower()

    if any(word in message for word in ["history", "previous chats", "old conversations"]):
        return "history"

    if any(word in message for word in ["chart", "graph", "visualization", "visualisation"]):
        return "charts"

    if any(word in message for word in ["recommendation", "suggestion", "what should i wear", "what should i do"]):
        return "recommendation"

    return None


# -----------------------------------
# 5. SHOW CHART MENU
# -----------------------------------

def show_chart_menu():

    print("\n========== WEATHER CHARTS ==========")
    print("1. Temperature Trend")
    print("2. City Temperature Comparison")
    print("3. Rainfall Comparison")
    print("4. Humidity Comparison")
    print("====================================")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":

        city = input("Enter city name: ").strip()

        if city.lower() in [c.lower() for c in available_cities]:
            temperature_trend(city.title())
        else:
            print("City not found in the dataset.")

    elif choice == "2":
        city_temperature_comparison()

    elif choice == "3":
        rainfall_comparison()

    elif choice == "4":
        humidity_comparison()

    else:
        print("Invalid choice.")


# -----------------------------------
# 6. MAIN CHATBOT
# -----------------------------------

def start_chatbot():

    initialize_database()

    print("\n======================================")
    print("     WEATHER ASSISTANT CHATBOT")
    print("======================================")

    print("Hello! I am your Weather Assistant.")
    print("Ask me questions about historical weather data.")
    print("Type 'help' to see example questions.")
    print("Type 'exit' to close the chatbot.")

    while True:

        user_message = input("\nYou: ").strip()

        if not user_message:
            print("Bot: Please enter a question.")
            continue

        if user_message.lower() in ["exit", "quit", "bye"]:
            print("Bot: Thank you for using Weather Assistant. Goodbye!")
            break

        if user_message.lower() == "help":

            response = (
                "You can ask questions like:\n"
                "1. What is the weather in Mumbai?\n"
                "2. What is the average temperature in Delhi?\n"
                "3. What is the highest temperature in Pune?\n"
                "4. What is the lowest temperature in Surat?\n"
                "5. Tell me about rainfall in Mumbai.\n"
                "6. What is the humidity in Delhi?\n"
                "7. Which is the hottest city?\n"
                "8. Which is the coldest city?\n"
                "9. Give me weather recommendations for Mumbai.\n"
                "10. Show me weather charts.\n"
                "11. Show chat history."
            )

            print("\nBot:", response)
            continue

        # Check extra commands first
        extra_intent = get_extra_intent(user_message)

        if extra_intent == "history":

            show_chat_history()
            continue

        if extra_intent == "charts":

            show_chart_menu()
            continue

        # Use NLP to understand the question
        result = understand_message(
            user_message,
            available_cities
        )

        intent = result["intent"]
        city = result["city"]

        # Generate recommendation
        if extra_intent == "recommendation" or intent == "recommendation":

            if not city:
                print("Bot: Please mention a city for recommendations.")
                city = input("Enter city name: ").strip()

            city_data = get_city_data(city)

            if city_data.empty:
                response = "Sorry, I could not find that city in the dataset."

            else:
                latest = city_data.iloc[-1]

                response = generate_recommendations(
                    latest["temperature_2m_mean"],
                    latest["relative_humidity_2m_mean"],
                    latest["precipitation_sum"]
                )

        else:

            response = generate_weather_response(intent, city)

        print("\nBot:", response)

        # Save conversation in SQLite
        save_chat_history(
            user_message,
            intent,
            city,
            str(response)
        )


# -----------------------------------
# 7. START PROGRAM
# -----------------------------------

if __name__ == "__main__":
    start_chatbot()
