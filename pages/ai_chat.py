import streamlit as st

from ai_engine import generate_response, next_actions
from database import save_interaction
from components import ai_message, chips, soft_panel, decision_card


def render_ai_chat(go):
    st.markdown("## 🤖 AI-Assisted Guidance")

    if not st.session_state.user_id:
        st.warning("Create your journey first.")
        if st.button("Go to Home"):
            go("home")
        return

    profile = st.session_state.profile

    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown(
            f"""
            <div class="chat-box">
                <h3>Current Journey</h3>
                <p><b>Name:</b> {profile.get("name", "")}</p>
                <p><b>Stage:</b> {profile.get("stage", "")}</p>
                <p><b>Main concern:</b> {profile.get("concern", "")}</p>
                <p><b>Mood:</b> {profile.get("mood", "")}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Ask a question")

        question = st.text_area(
            "Your question",
            "I feel stressed and tired. What should I do?",
        )

        chips()

        if st.button("Generate Guidance"):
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

            st.markdown("### Suggested next actions")

            actions = next_actions(result["intent"])
            a1, a2, a3 = st.columns(3)

            with a1:
                decision_card(actions[0], "Recommended as the first next step.")

            with a2:
                decision_card(actions[1], "Useful support action based on the detected intent.")

            with a3:
                decision_card(actions[2], "Helps continue the guided parenthood journey.")

    with col2:
        soft_panel(
            "Product Decision",
            "This assistant is designed for orientation, not diagnosis. It helps users move from concern to next action.",
        )

        decision_card(
            "AI Logic",
            "Intent detection → risk scoring → expert matching → journey recommendation.",
        )

        decision_card(
            "Why it matters",
            "Parents often feel overwhelmed. The product should reduce uncertainty and make the next step clearer.",
        )

        if st.button("View Professionals"):
            go("professionals")

        if st.button("Back to Dashboard"):
            go("dashboard")