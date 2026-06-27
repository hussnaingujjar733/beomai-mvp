import streamlit as st

from ai_engine import generate_response, wellbeing_score, ai_match_score
from database import save_interaction, save_booking, get_interactions, get_bookings
from components import (
    PROFESSIONALS,
    metric_card,
    expert_card,
    ai_message,
    journey_timeline,
    chips,
    soft_panel,
    decision_card,
)


def render_dashboard(go):
    if not st.session_state.user_id:
        st.warning("Create your journey first.")
        if st.button("Go to Home"):
            go("home")
        return

    profile = st.session_state.profile
    interactions = get_interactions(st.session_state.user_id)
    bookings = get_bookings(st.session_state.user_id)

    score = wellbeing_score(profile)
    match = ai_match_score(profile)

    st.markdown("## Your Wellbeing Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        metric_card(score, "Wellbeing Score /100")
    with c2:
        metric_card("45%", "Journey Progress")
    with c3:
        metric_card(profile.get("mood", "😊").split()[0], "Mood Today")
    with c4:
        metric_card(len(interactions), "AI Interactions")
    with c5:
        metric_card(f"{match}%", "AI Match")

    st.progress(45)

    col1, col2 = st.columns([1.6, 1])

    with col1:
        st.markdown(
            """
            <div class="chat-box">
                <h3>🎙️ Ask AI Parent Assistant</h3>
                <p>Your AI companion is here to help you understand the next best step.</p>
            """,
            unsafe_allow_html=True,
        )

        question = st.text_area(
            "Your question",
            "I have been feeling very tired and have trouble sleeping at night. What can help?",
        )

        chips()

        if st.button("Generate AI Guidance"):
            result = generate_response(question, profile)

            save_interaction(
                st.session_state.user_id,
                question,
                result["risk"],
                result["professional"],
                result["journey"],
            )

            ai_message(
                result["answer"],
                result["professional"],
                result["journey"],
                result["risk"],
            )

            if result["risk"] == "High":
                st.error("High risk signal — medical orientation recommended.")
            elif result["risk"] == "Medium":
                st.warning("Medium risk signal — support recommended.")
            else:
                st.success("Low risk signal — guided support.")

            st.caption("Prototype disclaimer: this is not medical advice.")

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        soft_panel(
            "Recommended for You",
            "Based on your stage, mood and concern, Beomai could suggest a personalized journey.",
        )

        decision_card(
            "💤 Sleep Better Guide",
            "Personalized tips to improve sleep quality and reduce fatigue.",
        )

        decision_card(
            "🥗 Iron-Rich Meal Plan",
            "Nutrition guidance to support energy and wellbeing.",
        )

        decision_card(
            "🧘 Prenatal Relaxation",
            "Simple breathing and relaxation exercises for emotional balance.",
        )

        if st.button("Open AI Assistant"):
            go("ai")

    st.markdown("## Top Professionals for You")

    cols = st.columns(4)

    for col, pro in zip(cols, PROFESSIONALS):
        with col:
            expert_card(pro)

            if st.button("Book Now", key=f"dash_{pro['name']}"):
                save_booking(st.session_state.user_id, pro["name"], pro["role"])
                st.success(f"Support request saved for {pro['name']}.")

    st.markdown("## Your Journey")
    journey_timeline()

    col3, col4 = st.columns(2)

    with col3:
        soft_panel(
            "💗 You're doing amazing",
            "Every small step you take today is a big step for you and your family.",
        )

    with col4:
        soft_panel(
            "Next Step",
            "Continue the AI journey or request support from a recommended professional.",
        )

    st.markdown("## Saved Activity")

    tab1, tab2 = st.tabs(["AI History", "Support Requests"])

    with tab1:
        if len(interactions) > 0:
            st.dataframe(interactions, use_container_width=True)
        else:
            st.info("No AI interaction yet.")

    with tab2:
        if len(bookings) > 0:
            st.dataframe(bookings, use_container_width=True)
        else:
            st.info("No support request yet.")

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("🤖 Continue AI Journey"):
            go("ai")

    with c2:
        if st.button("👩‍⚕️ View Professionals"):
            go("professionals")

    with c3:
        if st.button("🧠 Founder Notes"):
            go("founder")