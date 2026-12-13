
# ----------------------------------
# WEATHER RECOMMENDATION SYSTEM
# ----------------------------------




# ==========================================
# WEATHER RECOMMENDATION SYSTEM
# ==========================================

def generate_recommendations(temperature, humidity, rainfall):

    recommendations = []

    # Temperature-based recommendations
    if temperature >= 35:
        recommendations.append(
            "It is very hot. Drink plenty of water and avoid direct sunlight."
        )

    elif temperature >= 30:
        recommendations.append(
            "The weather is warm. Wear light cotton clothes."
        )

    elif temperature <= 15:
        recommendations.append(
            "It is cold. Wear warm clothes."
        )

    else:
        recommendations.append(
            "The temperature is comfortable."
        )

    # Humidity-based recommendations
    if humidity >= 80:
        recommendations.append(
            "Humidity is high. Stay hydrated."
        )

    elif humidity <= 30:
        recommendations.append(
            "Humidity is low. Drink enough water."
        )

    else:
        recommendations.append(
            "Humidity is moderate."
        )

    # Rainfall-based recommendations
    if rainfall >= 20:
        recommendations.append(
            "Heavy rainfall was recorded. Carry an umbrella."
        )

    elif rainfall > 0:
        recommendations.append(
            "Some rainfall was recorded. Consider carrying an umbrella."
        )

    else:
        recommendations.append(
            "No rainfall was recorded in this observation."
        )

    # Return numbered recommendations
    result = "Weather Recommendations:\n"

    for number, item in enumerate(recommendations, start=1):
        result += str(number) + ". " + item + "\n"

    return result


# ==========================================
# TEST THE RECOMMENDATION SYSTEM
# ==========================================

if __name__ == "__main__":

    print("====================================")
    print("     WEATHER RECOMMENDATION TEST")
    print("====================================")

    temperature = float(input("Enter temperature in Celsius: "))
    humidity = float(input("Enter humidity percentage: "))
    rainfall = float(input("Enter rainfall in mm: "))

    response = generate_recommendations(
        temperature,
        humidity,
        rainfall
    )

    print("\n" + response)
