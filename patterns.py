"""
╔══════════════════════════════════════════════════════════════╗
║                   NOVA AI - Pattern Engine                   ║
║         Regex & Keyword Pattern Matching Module              ║
╚══════════════════════════════════════════════════════════════╝

This module defines all chatbot conversation patterns using
regular expressions and keyword matching. Each pattern maps
to a category that the response engine uses to generate replies.
"""

import re
from typing import Optional, Tuple

PATTERNS = {
    "greeting": re.compile(
        r"\b(hello|hi|hey|howdy|hola|greetings|sup|what'?s?\s*up|yo|heya|hiya)\b",
        re.IGNORECASE
    ),

    "farewell": re.compile(
        r"\b(bye|goodbye|exit|quit|see\s*ya|later|farewell|adios|ciao|peace\s*out|gtg|gotta\s*go|leave)\b",
        re.IGNORECASE
    ),

    "how_are_you": re.compile(
        r"\b(how\s*are\s*you|how\s*do\s*you\s*do|how'?s?\s*it\s*going|how\s*you\s*doing|how\s*have\s*you\s*been|what'?s?\s*good)\b",
        re.IGNORECASE
    ),

    "name_query": re.compile(
        r"\b(what'?s?\s*your\s*name|who\s*are\s*you|your\s*name|tell\s*me\s*your\s*name|introduce\s*yourself)\b",
        re.IGNORECASE
    ),

    "time_query": re.compile(
        r"\b(what\s*time|current\s*time|tell\s*me\s*the\s*time|what'?s?\s*the\s*time|time\s*now|time\s*is\s*it)\b",
        re.IGNORECASE
    ),

    "date_query": re.compile(
        r"\b(what'?s?\s*the\s*date|today'?s?\s*date|current\s*date|what\s*date|what\s*day|which\s*day|today)\b",
        re.IGNORECASE
    ),

    "joke": re.compile(
        r"\b(tell\s*me\s*a\s*joke|joke|funny|make\s*me\s*laugh|humor|something\s*funny|crack\s*a\s*joke|comedian)\b",
        re.IGNORECASE
    ),

    "thanks": re.compile(
        r"\b(thank\s*you|thanks|thx|ty|appreciate\s*it|much\s*appreciated|grateful|cheers)\b",
        re.IGNORECASE
    ),

    "help": re.compile(
        r"\b(help|assist|support|what\s*can\s*you\s*do|capabilities|features|commands|menu|options)\b",
        re.IGNORECASE
    ),

    "age_query": re.compile(
        r"\b(how\s*old|your\s*age|when\s*were\s*you\s*(made|created|born|built)|age)\b",
        re.IGNORECASE
    ),

    "creator_query": re.compile(
        r"\b(who\s*(made|created|built|designed|developed)\s*you|your\s*(creator|developer|maker|author))\b",
        re.IGNORECASE
    ),

    "weather": re.compile(
        r"\b(weather|temperature|forecast|rain|sunny|cloudy|snow|storm|climate)\b",
        re.IGNORECASE
    ),

    "compliment": re.compile(
        r"\b(you'?re?\s*(awesome|great|cool|amazing|smart|brilliant|best|wonderful|fantastic)|good\s*bot|nice\s*bot|love\s*you|well\s*done)\b",
        re.IGNORECASE
    ),

    "insult": re.compile(
        r"\b(you'?re?\s*(stupid|dumb|bad|terrible|worst|useless|annoying|boring)|hate\s*you|bad\s*bot|shut\s*up)\b",
        re.IGNORECASE
    ),

    "mood_sad": re.compile(
        r"\b(i'?m?\s*(sad|depressed|unhappy|down|lonely|upset|crying)|feeling\s*(bad|low|terrible|awful|down))\b",
        re.IGNORECASE
    ),

    "mood_happy": re.compile(
        r"\b(i'?m?\s*(happy|great|good|wonderful|fantastic|excited|amazing)|feeling\s*(good|great|happy|wonderful|amazing))\b",
        re.IGNORECASE
    ),

    "fun_fact": re.compile(
        r"\b(fun\s*fact|tell\s*me\s*(a\s*fact|something\s*interesting|something\s*cool)|interesting\s*fact|did\s*you\s*know|trivia)\b",
        re.IGNORECASE
    ),

    "quote": re.compile(
        r"\b(quote|inspire\s*me|motivation|motivational|inspirational|wisdom|wise\s*words)\b",
        re.IGNORECASE
    ),

    "math": re.compile(
        r"^\s*[\d\s\+\-\*\/\(\)\.\^%]+\s*$",
        re.IGNORECASE
    ),

    "music": re.compile(
        r"\b(music|song|sing|playlist|recommend\s*a\s*song|favorite\s*song|listen)\b",
        re.IGNORECASE
    ),

    "philosophy": re.compile(
        r"\b(meaning\s*of\s*life|purpose|why\s*do\s*we\s*exist|what\s*is\s*life|existential|consciousness)\b",
        re.IGNORECASE
    ),
}


def match_pattern(user_input: str) -> Tuple[str, Optional[re.Match]]:
    """
    Match user input against all defined patterns.

    Args:
        user_input: The raw text input from the user.

    Returns:
        A tuple of (category_name, match_object).
        Returns ("unknown", None) if no pattern matches.
    """
    cleaned_input = user_input.strip()

    if not cleaned_input:
        return ("empty", None)

    for category, pattern in PATTERNS.items():
        match = pattern.search(cleaned_input)
        if match:
            return (category, match)

    return ("unknown", None)


def get_all_categories() -> list:
    """Return a list of all available pattern categories."""
    return list(PATTERNS.keys())


def highlight_match(user_input: str, category: str) -> str:
    """
    Return the matched portion of the input for debugging/logging.

    Args:
        user_input: The raw text input from the user.
        category: The matched category name.

    Returns:
        The matched substring, or empty string if no match.
    """
    if category in PATTERNS:
        match = PATTERNS[category].search(user_input)
        if match:
            return match.group()
    return ""
