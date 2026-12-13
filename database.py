
import sqlite3
import os

# Get the project folder location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database file path
DB_PATH = os.path.join(BASE_DIR, "weather_assistant.db")


# Function to create the database and table
def initialize_database():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            detected_intent TEXT,
            city TEXT,
            bot_response TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


# Function to save chatbot conversations
def save_chat_history(user_message, intent, city, bot_response):

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        INSERT INTO chat_history
        (user_message, detected_intent, city, bot_response)
        VALUES (?, ?, ?, ?)
    """, (user_message, intent, city, bot_response))

    connection.commit()
    connection.close()


# Function to display previous conversations
def show_chat_history(limit=10):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.execute("""
        SELECT id, user_message, detected_intent,
               city, bot_response, created_at
        FROM chat_history
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    records = cursor.fetchall()
    connection.close()

    if not records:
        print("No conversation history found.")
        return

    print("\n========== CHAT HISTORY ==========")

    for record in records:
        print("\nID:", record[0])
        print("User:", record[1])
        print("Intent:", record[2])
        print("City:", record[3])
        print("Bot:", record[4])
        print("Date:", record[5])

    print("\n==================================")


# Test the database
if __name__ == "__main__":

    initialize_database()

    save_chat_history(
        "What is the weather in Mumbai?",
        "city_weather",
        "Mumbai",
        "This is a sample database test response."
    )

    show_chat_history()
