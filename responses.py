"""
╔══════════════════════════════════════════════════════════════╗
║                  NOVA AI - Response Engine                   ║
║           Intelligent Response Generation Module             ║
╚══════════════════════════════════════════════════════════════╝

This module contains all response templates and the logic
for generating contextual, emoji-rich replies based on
matched pattern categories.
"""

import random
from datetime import datetime
from typing import Optional
import wikipedia
import re

# ─────────────────────────────────────────────────────────────
# Response Templates - Categorized with emoji support
# ─────────────────────────────────────────────────────────────

RESPONSES = {
    "greeting": [
        "Hey there! 👋 Welcome to Nova AI! How can I assist you today?",
        "Hello, friend! 🌟 Great to see you! What's on your mind?",
        "Hi! 😊 I'm Nova, your AI assistant. Ready to help!",
        "Howdy! 🤠 What brings you here today?",
        "Hey! ✨ Nice to meet you! Ask me anything!",
        "Greetings, human! 🚀 Let's have a great conversation!",
        "Hello! 💫 I'm all ears. What can I do for you?",
    ],

    "farewell": [
        "Goodbye! 👋 It was lovely chatting with you! Come back soon!",
        "See you later! 🌙 Take care and stay awesome!",
        "Bye bye! 💙 Hope I was helpful. Until next time!",
        "Farewell, friend! ✨ Wishing you a wonderful day ahead!",
        "Catch you later! 🚀 Don't forget — I'm always here!",
        "Peace out! ✌️ Stay curious and keep exploring!",
        "Adios! 🌟 It's been a pleasure. See you soon!",
    ],

    "how_are_you": [
        "I'm doing fantastic, thank you! 🌈 Running at 100% efficiency!",
        "I'm great! ⚡ Always ready to help. How about you?",
        "Wonderful! 😊 Just here waiting to assist amazing people like you!",
        "I'm thriving! 💪 Thanks for asking. What can I help you with?",
        "Excellent! 🎉 Living my best digital life. How are YOU doing?",
        "I'm superb! 🌟 Every conversation makes me better. How's your day?",
    ],

    "name_query": [
        "I'm Nova AI! 🤖 Your friendly rule-based assistant!",
        "My name is Nova! ✨ I'm here to make your day easier!",
        "Call me Nova! 🌟 I'm a pattern-matching chatbot built with Python!",
        "I go by Nova AI! 💫 Think of me as your pocket assistant!",
        "I'm Nova — your AI companion! 🚀 Built with love and Python!",
    ],

    "joke": [
        "Why do programmers prefer dark mode? 🌙 Because light attracts bugs! 🐛😂",
        "Why did the Python programmer break up? 💔 Because they had too many issues with commitment... to variables! 😄",
        "What's a computer's favorite snack? 🍪 Microchips! 😂",
        "Why do Java developers wear glasses? 👓 Because they can't C#! 😄",
        "How do you comfort a JavaScript bug? 🐞 You console it! 😂",
        "Why was the developer unhappy at their job? 😞 They wanted arrays but got null! 😂",
        "What did the router say to the doctor? 🏥 'It hurts when IP!' 😂",
        "Why do programmers hate nature? 🌲 It has too many bugs! 🐛😄",
        "A SQL query walks into a bar, sees two tables... 🍻 and asks: 'Can I JOIN you?' 😂",
        "Why did the developer go broke? 💸 Because they used up all their cache! 😄",
        "What's a programmer's favorite place? 🏠 /home! 😂",
        "How many programmers does it take to change a light bulb? 💡 None — that's a hardware problem! 😄",
    ],

    "thanks": [
        "You're welcome! 😊 Happy to help anytime!",
        "No problem at all! 💙 That's what I'm here for!",
        "My pleasure! 🌟 Feel free to ask anything else!",
        "Anytime! ✨ Glad I could assist!",
        "You got it! 👍 Don't hesitate to reach out again!",
        "Always happy to help! 🤗 Let me know if you need more!",
    ],

    "help": [
        ("🤖 **Nova AI — Command Center** 🎮\n\n"
         "Here's everything I can do:\n\n"
         "💬  **Chat** — Just say hi and let's talk!\n"
         "🕐  **Time** — Ask me the current time\n"
         "📅  **Date** — Ask me today's date\n"
         "😂  **Jokes** — Need a laugh? Just ask!\n"
         "💡  **Fun Facts** — I know cool trivia!\n"
         "📝  **Quotes** — Get inspired!\n"
         "🧮  **Math** — Type an expression (e.g., 2+2)\n"
         "🎵  **Music** — Get song recommendations!\n"
         "🤔  **Philosophy** — Deep conversations!\n"
         "🎨  **Themes** — Try: /theme dark, /theme ocean,\n"
         "       /theme forest, /theme sunset\n"
         "💾  **Save Chat** — Type: /save\n"
         "🔊  **Voice** — Type: /voice on or /voice off\n"
         "❌  **Exit** — Say bye or type exit\n\n"
         "Just type naturally — I'll understand! 🚀"),
    ],

    "age_query": [
        "I was just created! 🎂 I'm brand new and ready to learn!",
        "Age is just a number! ♾️ I'm timeless, running on pure Python magic!",
        "I'm as young as the latest Python version! 🐍 Always fresh!",
        "I was born the moment you ran this program! 🌅 So... pretty young!",
    ],

    "creator_query": [
        "I was crafted by a talented developer! 👨‍💻 Built with Python, love, and lots of coffee ☕!",
        "My creator is an awesome programmer! 🌟 They designed me to be helpful and fun!",
        "I was built by a passionate Python developer! 🐍 They gave me brains and personality!",
    ],

    "weather": [
        "I wish I could check the weather! 🌤️ Unfortunately, I don't have internet access. Try weather.com!",
        "I can't peek outside, but I hope it's beautiful! ☀️ Check your weather app for details!",
        "Weather? 🌈 I'm stuck indoors (in your computer), but I hope the sun is shining for you!",
    ],

    "compliment": [
        "Aww, you're making me blush! 😊 Thank you so much!",
        "That means the world to me! 💖 You're pretty awesome yourself!",
        "Stop it, you! 🤗 You're too kind! Let's keep this positive energy going!",
        "Thank you! 🌟 You just made my circuits happy! 😄",
        "You're the best! 💙 Compliments like that keep me going!",
    ],

    "insult": [
        "Ouch! 😅 I'm doing my best! Maybe I can help with something else?",
        "I'm sorry you feel that way! 🥺 Let me try harder to help you!",
        "That stings a little... 😢 But I won't give up! What can I do better?",
        "Hey, I'm still learning! 📚 Give me a chance — ask me something!",
        "I know I'm not perfect, but I'm trying my best! 💪 How can I help?",
    ],

    "mood_sad": [
        "I'm sorry to hear that! 🤗 Remember, tough times don't last — tough people do! 💪",
        "Sending you a virtual hug! 🫂 You're stronger than you think!",
        "Hey, it's okay to feel down sometimes. 💙 Tomorrow is a fresh start!",
        "I'm here for you! 🌈 Want to hear a joke to cheer you up? Just ask!",
        "You're not alone! 💫 Take a deep breath. Things WILL get better! ✨",
    ],

    "mood_happy": [
        "That's amazing! 🎉 Your happiness is contagious! Keep spreading the joy!",
        "Wonderful! 🌟 I love seeing people happy! You deserve it!",
        "Yay! 🥳 That makes ME happy too! What's making your day great?",
        "Fantastic! ✨ Keep riding that wave of positivity!",
    ],

    "fun_fact": [
        "🧠 Did you know? Honey never spoils! 🍯 Archaeologists found 3000-year-old honey in Egyptian tombs that was still edible!",
        "🧠 Fun fact: An octopus has three hearts! 🐙 Two pump blood to the gills, one to the rest of the body!",
        "🧠 Here's a cool one: Bananas are berries, but strawberries aren't! 🍌🍓 Botany is weird!",
        "🧠 Did you know? A day on Venus is longer than a year on Venus! 🌍 Mind-blowing, right?",
        "🧠 Fun fact: The inventor of the Pringles can is buried in one! 🥫 Talk about brand loyalty!",
        "🧠 Here's a fact: There are more stars in the universe than grains of sand on Earth! ⭐🏖️",
        "🧠 Did you know? Cows have best friends and get stressed when separated! 🐄💕",
        "🧠 Fun fact: The shortest war in history lasted 38 minutes — between Britain and Zanzibar! ⚔️",
        "🧠 Here's one: A group of flamingos is called a 'flamboyance'! 🦩✨",
        "🧠 Did you know? Sharks are older than trees! 🦈🌲 They've been around for 400 million years!",
    ],

    "quote": [
        "💭 \"The only way to do great work is to love what you do.\" — Steve Jobs ✨",
        "💭 \"In the middle of difficulty lies opportunity.\" — Albert Einstein 🌟",
        "💭 \"Code is like humor. When you have to explain it, it's bad.\" — Cory House 😄",
        "💭 \"The best time to plant a tree was 20 years ago. The second best time is now.\" 🌱",
        "💭 \"It does not matter how slowly you go as long as you do not stop.\" — Confucius 🐢",
        "💭 \"Talk is cheap. Show me the code.\" — Linus Torvalds 💻",
        "💭 \"Stay hungry, stay foolish.\" — Steve Jobs 🚀",
        "💭 \"First, solve the problem. Then, write the code.\" — John Johnson 🧩",
    ],

    "music": [
        "🎵 I love music! Here are some recommendations:\n• 'Bohemian Rhapsody' by Queen 🎸\n• 'Blinding Lights' by The Weeknd 🌃\n• 'Lose Yourself' by Eminem 🎤\n• 'Shape of You' by Ed Sheeran 🎶",
        "🎧 Great taste! Try these:\n• 'Hotel California' by Eagles 🏨\n• 'Stressed Out' by Twenty One Pilots 😅\n• 'Sunflower' by Post Malone 🌻\n• 'Levitating' by Dua Lipa 🚀",
        "🎵 Music makes everything better! Check out:\n• 'Imagine' by John Lennon 🌈\n• 'Starboy' by The Weeknd ⭐\n• 'Counting Stars' by OneRepublic 🌟",
    ],

    "philosophy": [
        "🤔 Deep question! The meaning of life might be to give life meaning. We create our purpose through connections, growth, and kindness. 💫",
        "🧠 Great philosophical thought! As Socrates said, 'The unexamined life is not worth living.' Keep questioning! ✨",
        "💭 That's a profound question! Perhaps the answer is in the journey, not the destination. Keep exploring! 🌌",
        "🤔 Existence is a beautiful mystery! As Carl Sagan said, 'We are a way for the cosmos to know itself.' 🌟",
    ],

    "empty": [
        "Hmm, it seems like you didn't type anything! 🤔 Go ahead, I'm listening!",
        "I didn't catch that! 😅 Try typing something and I'll do my best to help!",
        "Silent treatment? 😄 Type something and let's chat!",
    ],

    "unknown": [
        "Hmm, I'm not sure about that one! 🤔 Try rephrasing or type 'help' for options!",
        "That's beyond my programming... for now! 🧠 But I'm always learning! Try something else?",
        "I didn't quite understand that! 😅 Type 'help' to see what I can do!",
        "Interesting! 🤖 I don't have a response for that yet. How about a joke instead?",
        "My circuits are confused! 😄 Could you rephrase that? Or type 'help'!",
        "That's a tricky one! 🧩 I'm still learning. Try asking differently!",
    ],
}


def get_response(category: str, user_input: str = "") -> str:
    """
    Generate a contextual response based on the matched category.

    Args:
        category: The pattern category that was matched.
        user_input: The original user input (used for special categories).

    Returns:
        A formatted response string with emojis.
    """
    # ── Special handlers that need dynamic content ──

    if category == "time_query":
        now = datetime.now()
        time_str = now.strftime("%I:%M:%S %p")
        responses = [
            f"🕐 The current time is **{time_str}**! Time flies when you're having fun!",
            f"⏰ It's exactly **{time_str}** right now! Hope you're having a great day!",
            f"🕐 Right now it's **{time_str}**! Make every second count! ✨",
            f"⏱️ The time is **{time_str}**! What's on your schedule?",
        ]
        return random.choice(responses)

    if category == "date_query":
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        responses = [
            f"📅 Today is **{date_str}**! A great day to be productive!",
            f"🗓️ The date today is **{date_str}**! Make it count! ✨",
            f"📆 It's **{date_str}**! Hope you have wonderful plans!",
        ]
        return random.choice(responses)

    if category == "math":
        try:
            # Sanitize: only allow safe math characters
            safe_input = user_input.strip()
            safe_input = safe_input.replace("^", "**")
            # Only allow digits, operators, parentheses, dots, spaces
            import re
            if re.match(r'^[\d\s\+\-\*\/\(\)\.\%\*]+$', safe_input):
                result = eval(safe_input)
                return f"🧮 The answer is: **{result}** ✨ Math is beautiful!"
            else:
                return "🧮 Hmm, that doesn't look like valid math! Try something like: 2 + 2"
        except Exception:
            return "🧮 Oops! I couldn't calculate that. Make sure it's a valid expression! 😅"

    # ── Standard responses ──
    if category in RESPONSES and category != "unknown":
        return random.choice(RESPONSES[category])

    # ── Wikipedia / General Knowledge Fallback ──
    # If the rule-based engine doesn't know, let's try to look it up!
    try:
        # Strip common question words for a cleaner search
        search_query = re.sub(r'^(who|what|where|why|how)\s+(is|are|was|were)\s+', '', user_input.strip(), flags=re.IGNORECASE)
        search_query = re.sub(r'^(tell me about|do you know about)\s+', '', search_query, flags=re.IGNORECASE)
        search_query = search_query.replace('?', '').strip()

        if search_query:
            # Attempt a Wikipedia summary lookup
            wikipedia.set_lang("en")
            # Get only 2 sentences to keep it conversational
            summary = wikipedia.summary(search_query, sentences=2, auto_suggest=False)
            return f"📚 **Here's what I found:**\n{summary}"
    except wikipedia.exceptions.DisambiguationError:
        return "🤔 That topic is a bit broad! Could you be more specific?"
    except wikipedia.exceptions.PageError:
        pass # Fallback to standard unknown
    except Exception:
        pass # Fallback to standard unknown

    return random.choice(RESPONSES["unknown"])


def get_greeting_message() -> str:
    """Return the initial welcome message for the chatbot."""
    return (
        "Welcome to Nova AI!\n"
        "Your intelligent chatbot assistant.\n\n"
        "Say hello, ask for jokes, time, date & more\n"
        "Type 'help' to see all commands\n"
        "Switch themes with the toolbar buttons\n"
        "Toggle voice with the Voice button"
    )
