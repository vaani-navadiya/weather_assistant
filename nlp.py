
import re

# ----------------------------------
# 1. Text preprocessing
# ----------------------------------

def preprocess_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Split sentence into individual words
    words = text.split()

    return words


# ----------------------------------
# 2. Extract city name
# ----------------------------------

def extract_city(text, available_cities):

    text = text.lower()

    for city in available_cities:

        city_lower = city.lower()

        # Check whether city name exists in sentence
        pattern = r"\b" + re.escape(city_lower) + r"\b"

        if re.search(pattern, text):
            return city

    return None


# ----------------------------------
# 3. Identify user intention
# ----------------------------------


def identify_intent(text):

    # Convert list of words into a string if necessary
    if isinstance(text, list):
        text = " ".join(text)

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Convert text into words
    words = text.split()

    # Greeting
    if any(word in words for word in ["hello", "hi", "hey"]):
        return "greeting"

    # Average temperature
    elif any(phrase in text for phrase in [
        "average temperature",
        "mean temperature"
    ]):
        return "average_temperature"

    # Hottest city
    elif any(phrase in text for phrase in [
        "hottest city",
        "warmest city"
    ]):
        return "hottest_city"

    # Coldest city
    elif any(phrase in text for phrase in [
        "coldest city",
        "coolest city"
    ]):
        return "coldest_city"

    # Highest temperature
    elif any(phrase in text for phrase in [
        "highest temperature",
        "maximum temperature",
        "hottest temperature"
    ]):
        return "highest_temperature"

    # Lowest temperature
    elif any(phrase in text for phrase in [
        "lowest temperature",
        "minimum temperature",
        "coldest temperature"
    ]):
        return "lowest_temperature"

    # Rainfall
    elif any(word in words for word in ["rainfall", "rain"]):
        return "rainfall"

    # Humidity
    elif any(word in words for word in ["humidity", "humid"]):
        return "humidity"

    # Exit
    elif any(word in words for word in ["bye", "goodbye", "exit", "quit"]):
        return "exit"

    # General weather question
    elif any(word in words for word in ["weather", "temperature"]):
        return "city_weather"

    else:
        return "unknown"


# ----------------------------------
# 4. Understand user message
# ----------------------------------

def understand_message(text, available_cities):

    words = preprocess_text(text)

    intent = identify_intent(text)

    city = extract_city(text, available_cities)

    return {
        "words": words,
        "intent": intent,
        "city": city
    }


# ----------------------------------
# 5. Test NLP functions
# ----------------------------------

if __name__ == "__main__":

    cities = [
        "Mumbai",
        "Delhi",
        "Ahmedabad",
        "Pune",
        "Surat"
    ]

    print("WEATHER NLP CHATBOT - TEST")

    while True:

        user_input = input("\nYou: ")

        result = understand_message(
            user_input, cities
        )

        print("\nProcessed words:", result["words"])
        print("Detected intent:", result["intent"])
        print("Detected city:", result["city"])

        if result["intent"] == "exit":
            print("Chatbot: Goodbye!")
            break
