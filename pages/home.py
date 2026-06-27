import streamlit as st

from database import save_user
from components import hero_section, feature_cards, soft_panel, decision_card


def render_home(go):
    hero_section()
    feature_cards()

    st.markdown("## Create your journey")

    col1, col2, col3 = st.columns(3)

    with col1:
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

    with col2:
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

    with col3:
        mood = st.selectbox(
            "Mood today",
            ["😊 Positive", "😴 Tired", "😔 Stressed", "😟 Anxious", "🤍 Need support"],
        )

        st.write("")
        st.write("")

        if st.button("Start Your Journey →"):
            user_id = save_user(name, stage, concern, language, mood)

            st.session_state.user_id = user_id
            st.session_state.profile = {
                "name": name,
                "stage": stage,
                "concern": concern,
                "language": language,
                "mood": mood,
            }

            go("dashboard")

    st.markdown("---")

    st.markdown("## Why this MVP matters")

    c1, c2, c3 = st.columns(3)

    with c1:
        soft_panel(
            "Guided Journey",
            "Parents do not only need information. They need structured next steps adapted to their context.",
        )

    with c2:
        soft_panel(
            "AI Orientation",
            "AI helps classify user needs, detect risk signals and recommend the right journey or professional.",
        )

    with c3:
        soft_panel(
            "Human Support",
            "The goal is not to replace experts, but to guide users toward the right human support faster.",
        )

    st.markdown("## Product loop")

    st.markdown(
        """
        <div class="timeline">
            <div class="step"><div class="dot done-dot">1</div>Onboarding<br><small>Understand context</small></div>
            <div class="step"><div class="dot done-dot">2</div>AI Guidance<br><small>Classify need</small></div>
            <div class="step"><div class="dot active-dot">3</div>Expert Match<br><small>Recommend support</small></div>
            <div class="step"><div class="dot">4</div>Dashboard<br><small>Track journey</small></div>
            <div class="step"><div class="dot">5</div>Follow-up<br><small>Automate care</small></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## Founder note")

    decision_card(
        "Independent Proof of Concept",
        "This prototype was built to explore product thinking, first-stack decisions and MVP prioritization. It is not an official Beomai product.",
    )

    if st.button("View Founder Notes"):
        go("founder")