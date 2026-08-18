# ==============================
# IMPORTS
# ==============================
import os
import json
from groq import Groq   # Groq AI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client (reads key from environment variable, never hardcoded)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


# ==============================
# CLASS (OOP)
# ==============================
class EventManager:
    def __init__(self):
        self.events = []
        self.participants = []

    # --------------------------
    # EVENT MANAGEMENT
    # --------------------------
    def add_event(self):
        print("\n--- Add Event ---")
        name = input("Enter event name: ")
        date = input("Enter event date: ")
        location = input("Enter location: ")

        self.events.append({
            "name": name,
            "date": date,
            "location": location
        })

        print("✅ Event added successfully!\n")

    def view_events(self):
        print("\n--- Event List ---")
        if not self.events:
            print("⚠ No events available\n")
        else:
            for i, e in enumerate(self.events):
                print(f"{i+1}. {e['name']} | {e['date']} | {e['location']}")
            print()

    def delete_event(self):
        self.view_events()
        if not self.events:
            return

        try:
            index = int(input("Enter event number to delete: ")) - 1
            if 0 <= index < len(self.events):
                removed = self.events.pop(index)
                print(f"✅ Deleted: {removed['name']}\n")
            else:
                print("❌ Invalid number\n")
        except:
            print("❌ Invalid input\n")

    # --------------------------
    # PARTICIPANTS
    # --------------------------
    def register_participant(self):
        print("\n--- Register Participant ---")
        name = input("Enter name: ")
        email = input("Enter email: ")
        contact = input("Enter contact: ")
        event_name = input("Enter event name: ")

        # Duplicate check
        for p in self.participants:
            if p["email"] == email:
                print("❌ Duplicate entry!\n")
                return

        self.participants.append({
            "name": name,
            "email": email,
            "contact": contact,
            "event": event_name
        })

        print("✅ Participant registered!\n")

    # --------------------------
    # SAVE / LOAD
    # --------------------------
    def save_data(self):
        with open("data.json", "w") as file:
            json.dump({
                "events": self.events,
                "participants": self.participants
            }, file)

        print("✅ Data saved!\n")

    def load_data(self):
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
                self.events = data.get("events", [])
                self.participants = data.get("participants", [])
        except:
            print("No previous data found.\n")

    # --------------------------
    # DATA ANALYSIS
    # --------------------------
    def analyze_data(self):
        print("\n--- Data Analysis ---")

        if not self.participants:
            print("⚠ No data available!\n")
            return

        count = {}

        for p in self.participants:
            event = p["event"]
            count[event] = count.get(event, 0) + 1

        print("\nParticipants per event:")
        for k, v in count.items():
            print(f"{k} : {v}")

        print("\nMost popular event:")
        print(max(count, key=count.get), "\n")

    # --------------------------
    # GROQ AI INTEGRATION
    # --------------------------
    def ai_suggestion(self):
        print("\n--- AI Suggestion (Groq) ---")
        event_name = input("Enter event name: ")

        prompt = f"""
        Suggest ideas for organizing a {event_name}.
        Give:
        1. Event planning tips
        2. Budget suggestions
        3. Engagement ideas
        """

        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}]
            )

            result = response.choices[0].message.content

            print("\n💡 AI Suggestions:\n")
            print(result)

        except Exception as e:
            print("❌ Error connecting to AI:", e)


# ==============================
# MAIN MENU
# ==============================
def main():
    manager = EventManager()
    manager.load_data()

    while True:
        print("===== EVENT PLANNER MENU =====")
        print("1. Add Event")
        print("2. View Events")
        print("3. Delete Event")
        print("4. Register Participant")
        print("5. Analyze Data")
        print("6. AI Suggestion")
        print("7. Save Data")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_event()
        elif choice == "2":
            manager.view_events()
        elif choice == "3":
            manager.delete_event()
        elif choice == "4":
            manager.register_participant()
        elif choice == "5":
            manager.analyze_data()
        elif choice == "6":
            manager.ai_suggestion()
        elif choice == "7":
            manager.save_data()
        elif choice == "8":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice\n")


# Run program
main()
