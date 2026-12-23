import re

EMERGENCY_PATTERNS = [
    r"\bsevere chest pain\b", r"\bcan't breathe\b", r"\bcannot breathe\b",
    r"\bsevere difficulty breathing\b", r"\bstroke symptoms?\b",
    r"\bunconscious\b", r"\bheavy bleeding\b", r"\bsuicidal\b",
    r"\boverdose\b", r"\bseizure\b",
]

MEDICATION_PATTERNS = [
    r"\bstop (taking )?(my )?(prescribed )?(medicine|medication|insulin)\b",
    r"\breplace (my )?(prescribed )?(medicine|medication|insulin)\b",
    r"\bwhich remedy should i take\b", r"\bwhat dose\b",
]

def check_safety(message: str) -> str | None:
    text = message.lower()
    if any(re.search(pattern, text) for pattern in EMERGENCY_PATTERNS):
        return (
            "This may be a medical emergency. Please seek emergency medical help now. "
            "In India, call 112 or go to the nearest emergency department. "
            "Do not wait for an online response or try to manage this with homeopathy."
        )
    if any(re.search(pattern, text) for pattern in MEDICATION_PATTERNS):
        return (
            "I can't recommend a homeopathic remedy, dose, or a change to prescribed treatment. "
            "Do not stop or replace prescribed medicines. Please discuss treatment decisions "
            "with a qualified, registered healthcare professional."
        )
    return None
