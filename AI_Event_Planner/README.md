# 🎉 AI Event Planner

A console-based event management system in Python that lets you create events, register participants, analyze turnout, and get AI-generated event planning suggestions powered by Groq's LLM API.

## 📌 Project Overview

This project combines simple, practical event management (add/view/delete events, register participants) with an AI-powered planning assistant. Instead of manually researching how to organize an event, users can request instant AI suggestions — covering planning tips, budget ideas, and engagement strategies — tailored to the specific event they're running.

## ✨ Features

- **Event Management** — add, view, and delete events (name, date, location)
- **Participant Registration** — register participants per event, with duplicate-email protection
- **Data Persistence** — save and load all data to/from a local `data.json` file
- **Data Analysis** — see participant counts per event and identify the most popular one
- **AI Suggestions** — get AI-generated planning tips, budget suggestions, and engagement ideas for any event, powered by Groq's `llama-3.1-8b-instant` model

## 🛠️ Tech Stack

- **Python 3** — core language, built with OOP (`EventManager` class)
- **Groq API** — LLM-powered event planning suggestions
- **python-dotenv** — secure environment variable management for the API key
- **JSON** — local data storage

## ▶️ How to Run

1. **Clone the repo and install dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Set up your API key:**
   - Get a free API key from [console.groq.com](https://console.groq.com)
   - Copy `.env.example` to a new file named `.env`
   - Paste your key into `.env`:
     ```
     GROQ_API_KEY=your_actual_key_here
     ```

3. **Run the program:**
   ```
   python code/main.py
   ```

4. **Use the menu** to add events, register participants, analyze data, or get AI suggestions.

## 📁 Repository Structure

```
AI_Event_Planner/
├── code/
│   └── main.py           # Main application
├── Presentation/          # Project presentation (.pptx)
├── Report/                # Project documentation (.docx)
├── requirements.txt       # Python dependencies
├── .env.example           # Template for API key setup
├── .gitignore              # Excludes .env, data.json, and cache files
└── README.md
```

## 🔒 Security Note

This project reads the Groq API key from an environment variable (via a `.env` file) rather than hardcoding it in source code. The `.env` file is excluded from version control via `.gitignore` — never commit your real API key.

## 👤 Author

**Vaibhav Satish Wairkar**
