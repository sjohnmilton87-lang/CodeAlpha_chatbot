"""Accuracy check: 15 questions, expected topic vs what the bot said."""
from lambda_function import FALLBACK, INTENTS, reply

# (question, expected answer keyword; None means the bot should not understand)
CASES = [
    ("hi", "Welcome"), ("hello there", "Welcome"), ("good morning", "Welcome"),
    ("what are your opening hours", "8 AM"), ("when do you open?", "8 AM"),
    ("closing time", "8 AM"), ("show me the menu", "coffee"),
    ("coffee prices", "coffee"), ("what food do you have", "coffee"),
    ("where is the cafe", "Gandhi"), ("address please", "Gandhi"),
    ("thank you", "welcome"), ("bye", "Goodbye"),
    ("cafe timing?", "8 AM"),        # harder: no known pattern uses "timing"
    ("can I fly a kite", None),      # out of scope
]

passed = 0
print(f"{'Question':32} {'Expected':10} {'Result'}")
for question, expected in CASES:
    answer = reply(question)
    ok = (answer == FALLBACK) if expected is None else (expected.lower() in answer.lower())
    passed += ok
    print(f"{question:32} {str(expected or 'fallback'):10} {'PASS' if ok else 'FAIL'}")
print(f"\nAccuracy: {passed}/{len(CASES)} = {passed / len(CASES):.0%}")
