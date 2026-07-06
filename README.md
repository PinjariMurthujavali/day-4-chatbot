# 🤖 Day 4: AI Chatbot with Multiple Personalities

![Progress](https://img.shields.io/badge/Progress-Day%204%2F90-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-yellow?style=for-the-badge&logo=python)
![Groq](https://img.shields.io/badge/AI-Groq%20API-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Working-brightgreen?style=for-the-badge)

---

## 🎭 About This Project

An AI chatbot that shifts personalities based on command-line arguments. Same AI model, completely different behavior — demonstrating the power of system prompts.

**Key Insight:** Every AI product feels different because of how they're instructed, not because they're different models.

---

## ✨ Features

✅ **5 Different AI Personalities**  
✅ **CLI Arguments** for personality selection  
✅ **Conversation Memory** (context preserved across turns)  
✅ **Auto-Save Chat History** to timestamped files  
✅ **System Prompts** for behavior control  

---

## 🎭 Available Personalities

| Personality | Emoji | Description |
|-------------|-------|-------------|
| **Mentor** | 🎓 | Patient, encouraging, teaching-focused |
| **Comedian** | 🤣 | Witty, funny, entertainment-driven |
| **Strict Teacher** | 👨‍🏫 | Direct, no-nonsense, demanding excellence |
| **Zen Master** | 🧘 | Philosophical, wise, big-picture thinker |
| **Enthusiast** | 🤩 | Hyped, emoji-filled, over-the-top positive |

---

## 🚀 How to Use

### Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install groq python-dotenv
```

### Run with Default Personality (Mentor)
```bash
python chatbot.py
```

### Run with Specific Personality
```bash
python chatbot.py comedian
python chatbot.py zen_master
python chatbot.py strict_teacher
python chatbot.py enthusiast
```

---

## 💾 Chat History

Every chat session auto-saves to a timestamped file with personality name included.

---

## 🧠 Key Concepts (Day 4)

- **CLI Arguments** (`sys.argv`) for dynamic personality selection
- **Dictionary lookup** for flexible configuration
- **System prompts** for behavior control
- **File management** with timestamps

---

## 📊 Tech Stack

- **Language:** Python 3.x
- **AI:** Groq Llama 3.3 70B
- **Libraries:** groq, python-dotenv, datetime, sys

---

**Part of 90-Day AI Challenge - Day 4** 🚀

`#100DaysOfCode` `#AI` `#Python` `#BuildInPublic`
