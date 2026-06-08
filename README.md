<div align="center">

# 🤖 RuleBot-AI
**A Modern, AI-Style Rule-Based Chatbot built with Python**

<img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Tkinter-GUI-FF6F00?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Regex-NLP_Simulation-E34F26?style=for-the-badge" />

*RuleBot-AI simulates a modern conversational assistant (like ChatGPT or Gemini) while running entirely on rule-based NLP concepts like Regex and keyword matching. Perfect for portfolio showcases!*

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Tech Stack](#-tech-stack)

</div>

---

## 🚀 Features

### 🎨 Modern UI/UX
- **ChatGPT-Style Chat Bubbles**: Responsive, embedded message bubbles.
- **Dark Mode Aesthetic**: 3 premium themes (Midnight Dark, Deep Ocean, Cyberpunk).
- **Typing Animation**: Realistic "RuleBot is typing..." indicator.
- **Sound Effects**: Notification sounds on message send/receive.

### 🧠 NLP & Logic
- **Regex Pattern Matching**: Handles greetings, jokes, time, date, math, mood, and more.
- **Fuzzy Understanding**: Graceful fallbacks for unknown queries.
- **Continuous Flow**: Chat loop without restarting.

### 🎙️ Advanced Capabilities
- **Voice Output (TTS)**: Reads messages aloud via `pyttsx3`.
- **Voice Input (STT)**: Microphone button to dictate messages via `SpeechRecognition`.
- **Chat History Save**: Export sessions to JSON.

## 📦 Project Structure

```bash
RuleBot-AI/
│
├── main.py             # Main Tkinter UI and App Logic
├── patterns.py         # Regex NLP patterns and intents
├── responses.py        # Response generation templates
├── assets/             # Folder for media/icons
├── requirements.txt    # Python dependencies
└── README.md           # Documentation
```

## 🛠️ Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/RuleBot-AI.git
cd RuleBot-AI

# Install requirements (for Voice support)
pip install -r requirements.txt

# Run the app
python main.py
```

## 🎮 Usage

Simply type naturally or use the **Microphone (🎤)** button to speak your query.

**Example Queries:**
- *"Hello there!"* -> Greets you.
- *"Tell me a programming joke"* -> Returns a tech joke.
- *"What time is it right now?"* -> Gives the live local time.
- *"I am feeling a bit sad today."* -> Detects mood and offers support.
- *"2 * (10 + 5)"* -> Calculates math expressions automatically.

**Slash Commands:**
- `/theme cyber` -> Change theme dynamically.
- `/clear` -> Clear the chat board.
- `/save` -> Export chat history.

## 💻 Tech Stack

- **Python** - Core logic
- **Tkinter** - GUI interface
- **Regex (`re`)** - Pattern matching & NLP
- **Datetime** - Dynamic time tracking
- **pyttsx3** - Text-to-speech engine
- **SpeechRecognition & pyaudio** - Speech-to-text engine

---
<div align="center">
Created with ❤️ by an AI Enthusiast.
</div>
