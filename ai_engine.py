from typing import Dict


# -----------------------------
# Knowledge Base
# -----------------------------

HIGH_RISK = [
    "bleeding",
    "blood",
    "fever",
    "severe pain",
    "can't breathe",
    "emergency",
    "hospital",
    "collapse",
    "unconscious",
    "heavy pain"
]

MEDIUM_RISK = [
    "stress",
    "anxiety",
    "panic",
    "depressed",
    "sad",
    "sleep",
    "insomnia",
    "tired",
    "burnout",
    "lonely"
]

NUTRITION = [
    "food",
    "diet",
    "nutrition",
    "vitamin",
    "iron",
    "protein",
    "weight"
]

PREGNANCY = [
    "pregnant",
    "pregnancy",
    "baby",
    "kick",
    "movement",
    "contraction",
    "fertility",
    "conception"
]


# -----------------------------
# Intent Detection
# -----------------------------

def detect_intent(question: str):

    q = question.lower()

    if any(word in q for word in HIGH_RISK):
        return "medical"

    if any(word in q for word in MEDIUM_RISK):
        return "mental"

    if any(word in q for word in NUTRITION):
        return "nutrition"

    if any(word in q for word in PREGNANCY):
        return "pregnancy"

    return "general"


# -----------------------------
# Risk Detection
# -----------------------------

def detect_risk(question):

    q = question.lower()

    if any(w in q for w in HIGH_RISK):
        return "High", 95

    if any(w in q for w in MEDIUM_RISK):
        return "Medium", 72

    return "Low", 28


# -----------------------------
# Professional Recommendation
# -----------------------------

def recommend_professional(intent):

    if intent == "medical":
        return "Midwife / Doctor", "Immediate medical orientation"

    if intent == "mental":
        return "Psychologist", "Mental wellbeing journey"

    if intent == "nutrition":
        return "Nutritionist", "Healthy nutrition journey"

    if intent == "pregnancy":
        return "Midwife", "Pregnancy guidance"

    return "Parental Coach", "General parent guidance"


# -----------------------------
# AI Response
# -----------------------------

def generate_response(question, profile):

    intent = detect_intent(question)

    risk, confidence = detect_risk(question)

    professional, journey = recommend_professional(intent)

    stage = profile.get("stage", "")
    concern = profile.get("concern", "")
    mood = profile.get("mood", "")

    if risk == "High":

        answer = (
            "Your message may indicate symptoms that require immediate medical attention. "
            "Please contact a healthcare professional or emergency service."
        )

    elif intent == "mental":

        answer = (
            "Feeling stressed during parenthood is common. "
            "Regular sleep, breathing exercises and talking with a mental health professional may help."
        )

    elif intent == "nutrition":

        answer = (
            "A balanced diet rich in iron, protein and hydration is generally important during pregnancy. "
            "A nutritionist can provide personalized advice."
        )

    elif intent == "pregnancy":

        answer = (
            "Based on your stage, your question relates to pregnancy guidance. "
            "Following a structured journey with a qualified professional would be beneficial."
        )

    else:

        answer = (
            "Based on your current profile, a personalized parent journey can guide you through your next steps."
        )

    return {

        "intent": intent,

        "risk": risk,

        "confidence": confidence,

        "professional": professional,

        "journey": journey,

        "answer": answer,

        "profile_summary": {
            "stage": stage,
            "concern": concern,
            "mood": mood
        }

    }


# -----------------------------
# Wellbeing Score
# -----------------------------

def wellbeing_score(profile):

    score = 100

    mood = profile.get("mood", "").lower()

    if "tired" in mood:
        score -= 12

    if "stress" in mood:
        score -= 18

    if "anxious" in mood:
        score -= 22

    if "support" in mood:
        score -= 15

    return max(score, 45)


# -----------------------------
# AI Match Score
# -----------------------------

def ai_match_score(profile):

    score = 82

    if "pregnancy" in profile.get("stage", "").lower():
        score += 6

    if "stress" in profile.get("concern", "").lower():
        score += 4

    return min(score, 98)


# -----------------------------
# Suggested Next Actions
# -----------------------------

def next_actions(intent):

    if intent == "medical":

        return [

            "Book Midwife",

            "Emergency Guidance",

            "Daily Monitoring"

        ]

    if intent == "mental":

        return [

            "Talk to Psychologist",

            "Breathing Exercise",

            "Sleep Program"

        ]

    if intent == "nutrition":

        return [

            "Meal Plan",

            "Iron Guide",

            "Book Nutritionist"

        ]

    return [

        "Read Articles",

        "Continue Journey",

        "Book Professional"

    ]