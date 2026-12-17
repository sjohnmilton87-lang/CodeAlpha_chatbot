"""Retrieval-based chatbot for Cloud Cafe, runs on AWS Lambda."""
import json
import re

STOP_WORDS = {"the", "is", "a", "an", "do", "you", "me", "what", "of", "to",
              "are", "your", "i", "can", "have", "please", "there"}

FALLBACK = "Sorry, I did not understand. You can ask about our hours, menu or location."

INTENTS = [
    {"patterns": ["hello", "hi", "hey", "good morning"],
     "reply": "Hello! Welcome to Cloud Cafe. How can I help you?"},
    {"patterns": ["opening hours", "when do you open", "closing time", "timings"],
     "reply": "We are open every day from 8 AM to 10 PM."},
    {"patterns": ["show me the menu", "what food do you have", "coffee prices", "menu"],
     "reply": "We serve coffee, tea, sandwiches and cakes. Coffee starts at Rs. 120."},
    {"patterns": ["where are you located", "where is the cafe", "address", "location"],
     "reply": "We are at 12 Gandhi Street, Chennai."},
    {"patterns": ["thanks", "thank you"],
     "reply": "You're welcome! Have a great day."},
    {"patterns": ["bye", "goodbye", "see you"],
     "reply": "Goodbye! Visit us again."},
]

def words(text):
    return set(re.findall(r"[a-z]+", text.lower())) - STOP_WORDS

def reply(message):
    """Find the known pattern closest to the message and return its answer."""
    best_score, best_reply = 0, FALLBACK
    user = words(message)
    for intent in INTENTS:
        for pattern in intent["patterns"]:
            known = words(pattern)
            score = len(user & known) / len(user | known) if user | known else 0
            if score > best_score and score >= 0.4:
                best_score, best_reply = score, intent["reply"]
    return best_reply

def respond(code, body):
    return {"statusCode": code, "headers": {"Content-Type": "application/json"},
            "body": json.dumps(body)}

def lambda_handler(event, context):
    try:
        data = json.loads(event.get("body") or "")
    except json.JSONDecodeError:
        data = None
    message = data.get("message") if isinstance(data, dict) else None
    if not isinstance(message, str) or not message.strip():
        return respond(400, {"error": "send JSON like {\"message\": \"hi\"}"})
    return respond(200, {"reply": reply(message[:200])})
