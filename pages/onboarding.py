import streamlit as st

from database import save_user
from components import soft_panel, decision_card


def render_onboarding(go):
    st.markdown("## 🌸 Guided Onboarding")

    st.markdown("""
    <div class="notice">
        This onboarding simulates how Beomai could collect minimal context
        before creating a personalized parent journey.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.3, 1])

    with col1:
        st.markdown("### Create your parent profile")

        name = st.text_input("Parent name", "Sarah")

        stage = st.selectbox(
            "Current stage",
            [
                "Preconception / Fertility",
                "Pregnancy - 1st trimester",
                "Pregnancy - 2nd trimester",
                "Pregnancy - 3rd trimester",
                "Newborn",
                "0-2 years old",
                "2-6 years old",
            ],
        )

        concern = st.selectbox(
            "Main concern",
            [
                "Fertility / conception",
                "Pregnancy guidance",
                "Stress / anxiety",
                "Nutrition",
                "Postpartum support",
                "Breastfeeding",
                "Sleep",
                "Early childhood routines",
            ],
        )

        language = st.selectbox("Preferred language", ["English", "French"])

        mood = st.selectbox(
            "Mood today",
            [
                "😊 Positive",
                "😴 Tired",
                "😔 Stressed",
                "😟 Anxious",
                "🤍 Need support",
            ],
        )

        if st.button("Create Personalized Journey →"):
            user_id = save_user(name, stage, concern, language, mood)

            st.session_state.user_id = user_id
            st.session_state.profile = {
                "name": name,
                "stage": stage,
                "concern": concern,
                "language": language,
                "mood": mood,
            }

            st.success("Journey created successfully.")
            go("dashboard")

    with col2:
        soft_panel(
            "Why onboarding matters",
            """
Personalization starts with context.

Instead of asking too many questions,
the MVP collects only the minimum useful information:

• stage

• concern

• language

• mood
"""
        )

        decision_card(
            "Product decision",
            """
The onboarding is intentionally short.

The goal is to reduce friction while still collecting enough signal for AI orientation.
"""
        )

        decision_card(
            "Future improvement",
            """
Later versions could include:

• family situation

• pregnancy week

• location

• preferred professional type

• insurance

• availability
"""
        )

    st.markdown("---")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("🏠 Back to Home"):
            go("home")

    with c2:
        if st.button("🧠 Founder Notes"):
            go("founder")