import json
from datetime import datetime
import random
import os

# -------------------------------
# Data Storage
# -------------------------------
USERS_FILE = "users.json"
MOODS_FILE = "moods.json"
JOURNAL_FILE = "journal.json"
CONTACT_FILE = "emergency_contacts.json"
CRISIS_LOG = "crisis_alerts.json"

# Load safely
def load_data(filename, default):
    if os.path.exists(filename):
        try:
    
            with open(filename, "r") as f:
                return json.load(f)
        except:
            return default
    return default

users = load_data(USERS_FILE, [])
moods = load_data(MOODS_FILE, [])
journal = load_data(JOURNAL_FILE, [])
contacts = load_data(CONTACT_FILE, {})
crisis_alerts = load_data(CRISIS_LOG, [])

# -------------------------------
# Affirmations
# -------------------------------
affirmations = [
    "🌟 You are doing better than you think.",
    "💛 Your feelings matter. You matter.",
    "🌈 One difficult moment doesn’t define your entire story.",
    "🫶 You deserve rest and kindness — from yourself too.",
    "🌿 Slow growth is still growth.",
    "✨ You are stronger than everything you’ve survived.",
    "☀️ Your future needs you, not perfection.",
]

def show_affirmation():
    print("\n✨ Positive Affirmation ✨")
    print(random.choice(affirmations))
    print()

# -------------------------------
# Playlists
# -------------------------------
playlists = {
    "happy": [
        "Happy Vibes – https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC",
        "Positive Pop – https://open.spotify.com/playlist/37i9dQZF1DX7KNKjOK0o75"
    ],
    "sad": [
        "Heart Healing – https://open.spotify.com/playlist/37i9dQZF1DX7qK8ma5wgG1",
        "Rainy Chill – https://open.spotify.com/playlist/37i9dQZF1DXbvABJXBIyiY"
    ],
    "angry": [
        "Rage Release – https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634",
        "Workout Mode – https://open.spotify.com/playlist/37i9dQZF1DX76Wlfdnj7AP"
    ],
    "anxious": [
        "Calm Lo-Fi – https://open.spotify.com/playlist/37i9dQZF1DX9RwfGbeGQwP",
        "Mindful Relaxation – https://open.spotify.com/playlist/37i9dQZF1DX0SM0LYsmbMT"
    ]
}

def suggest_playlist(mood):
    if mood in playlists:
        print(f"\n🎧 Playlist for your {mood} mood:")
        print(random.choice(playlists[mood]), "\n")

# -------------------------------
# SOS System
# -------------------------------
danger_keywords = [
    "suicide", "kill myself", "end life", "die",
    "hurt myself", "no reason to live", "self harm"
]

def save_contact(user):
    print("\n📞 Add Emergency Contact")
    contacts[user["email"]] = {
        "name": input("Name: "),
        "phone": input("Phone: "),
        "relation": input("Relation: ")
    }
    with open(CONTACT_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print("\n💚 Emergency contact saved.\n")

def sos_alert(user, reason):
    contact = contacts.get(user["email"])
    crisis = {
        "user": user["email"],
        "time": str(datetime.now()),
        "reason": reason,
        "contact": contact
    }
    crisis_alerts.append(crisis)
    with open(CRISIS_LOG, "w") as f:
        json.dump(crisis_alerts, f, indent=4)

    print("\n🚨 SOS ALERT ACTIVATED!")
    if contact:
        print(f"📢 Notifying: {contact['name']} ({contact['relation']})")
        print(f"📱 Phone: {contact['phone']}")
    else:
        print("⚠ No emergency contact found. Please add one!")
    print()

# -------------------------------
# Chatbot
# -------------------------------
def chatbot_reply(text, user):
    t = text.lower()

    if "exit" in t:
        return "exit"

    # danger detection
    if any(d in t for d in danger_keywords):
        sos_alert(user, "Chat crisis keywords detected")
        return "🚨 You are NOT alone. Help is being contacted."

    if "sad" in t:
        suggest_playlist("sad")
        return "💙 I’m sorry you're hurting. Would you like to talk about it?"

    if "anxious" in t or "stress" in t:
        suggest_playlist("anxious")
        return "🌬 Breathe… You’re safe here."

    if "angry" in t:
        suggest_playlist("angry")
        return "🔥 It’s okay to feel angry. Let it out safely."

    if "happy" in t:
        suggest_playlist("happy")
        return "☀️ Love that for you! What made you smile?"

    if "lonely" in t:
        return "🌙 I’m here with you. You’re not alone."

    if "thank" in t:
        return "🤍 Always here for you."

    if "help" in t:
        return "Tell me how you feel: sad, anxious, angry, lonely. You can also say SOS."

    return "I’m listening… Tell me more."

def chat_with_bot(user):
    print("\n💬 Chat Mode On — type 'exit' to leave\n")
    while True:
        msg = input("You: ")
        if msg.lower() == "sos":
            sos_alert(user, "SOS triggered in chat")
            continue
        reply = chatbot_reply(msg, user)
        if reply == "exit":
            print("💛 Chat closed.\n")
            break
        print("SoulSupport AI:", reply, "\n")

# -------------------------------
# Mood System
# -------------------------------
def add_mood(user):
    score = int(input("How do you feel today (0–10)? "))
    notes = input("What’s on your heart today? ")

    entry = {
        "user": user["email"],
        "moodScore": score,
        "notes": notes,
        "timestamp": str(datetime.now())
    }
    moods.append(entry)
    with open(MOODS_FILE, "w") as f:
        json.dump(moods, f, indent=4)

    if score >= 8:
        mood = "happy"
    elif score >= 4:
        mood = "anxious"
    elif score >= 2:
        mood = "sad"
    else:
        mood = "angry"
        sos_alert(user, "Very low mood recorded")

    print(f"\n🧠 Recorded: {mood.upper()} ({score}/10)")
    suggest_playlist(mood)

def show_mood_history(user):
    print("\n📊 Your Mood Timeline:")
    for m in moods:
        if m["user"] == user["email"]:
            print(f"{m['timestamp']} → {m['moodScore']} | {m['notes']}")
    print()

# -------------------------------
# Journal
# -------------------------------
def add_journal(user):
    entry = {
        "user": user["email"],
        "date": str(datetime.now()),
        "reflection": input("What happened today? "),
        "gratitude": input("One good thing today: "),
        "advice": input("Comforting words to yourself: ")
    }
    journal.append(entry)
    with open(JOURNAL_FILE, "w") as f:
        json.dump(journal, f, indent=4)
    print("\n📘 Saved.\n")

def view_journal(user):
    print("\n📔 Your Journal:")
    for j in journal:
        if j["user"] == user["email"]:
            print(f"\n{j['date']}")
            print(f"Reflection: {j['reflection']}")
            print(f"Gratitude: {j['gratitude']}")
            print(f"Self Advice: {j['advice']}")
    print()

# -------------------------------
# User Auth
# -------------------------------
def register_user():
    users.append({
        "name": input("Name: "),
        "email": input("Email: "),
        "password": input("Password: "),
        "createdAt": str(datetime.now())
    })
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)
    print("\n🎉 Registration Complete!\n")

def login_user():
    email = input("Email: ")
    password = input("Password: ")
    for u in users:
        if u["email"] == email and u["password"] == password:
            print(f"\nWelcome back, {u['name']} 🌼\n")
            return u
    print("❌ Invalid Credentials\n")
    return None

# -------------------------------
# Main System
# -------------------------------
def main():
    print("\n🌿 Welcome to SoulSupport AI 🌿")
    print("Your emotional well-being matters 💛\n")

    while True:
        print("1️⃣ Register")
        print("2️⃣ Login")
        print("3️⃣ Exit\n")
        choice = input("Choose: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            user = login_user()
            if user:
                while True:
                    print("\n--- SoulSupport Dashboard ---")
                    print("1️⃣ Add Mood")
                    print("2️⃣ View Mood History")
                    print("3️⃣ Add Journal Entry")
                    print("4️⃣ View Journal")
                    print("5️⃣ Chat with SoulSupport")
                    print("6️⃣ Add Emergency Contact")
                    print("7️⃣ SOS Button 🆘")
                    print("8️⃣ Affirmation ✨")
                    print("9️⃣ Logout\n")

                    opt = input("Choose: ")

                    if opt == "1": add_mood(user)
                    elif opt == "2": show_mood_history(user)
                    elif opt == "3": add_journal(user)
                    elif opt == "4": view_journal(user)
                    elif opt == "5": chat_with_bot(user)
                    elif opt == "6": save_contact(user)
                    elif opt == "7": sos_alert(user, "SOS button pressed")
                    elif opt == "8": show_affirmation()
                    elif opt == "9":
                        print("\n🌸 Take care. You matter.\n")
                        break
                    else:
                        print("Invalid option.\n")

        elif choice == "3":
            print("\n💜 Stay safe — SoulSupport is here for you.\n")
            break

        else:
            print("Invalid Choice\n")

if __name__ == "__main__":
    main()
