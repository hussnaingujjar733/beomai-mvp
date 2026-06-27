import streamlit as st

from database import save_booking, get_bookings
from components import PROFESSIONALS, expert_card, soft_panel, decision_card


def render_professionals(go):

    st.markdown("## 👩‍⚕️ Find the Right Professional")

    if not st.session_state.user_id:
        st.warning("Please create your journey first.")
        if st.button("Go to Home"):
            go("home")
        return

    profile = st.session_state.profile

    st.markdown(
        f"""
        <div class="soft-panel">
            <h3>Your AI Profile</h3>

            <p><b>Stage:</b> {profile['stage']}</p>
            <p><b>Main Concern:</b> {profile['concern']}</p>
            <p><b>Mood:</b> {profile['mood']}</p>

            <p>
            AI has selected professionals that best match your current
            situation.
            </p>

        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## Recommended Experts")

    cols = st.columns(2)

    for i, pro in enumerate(PROFESSIONALS):

        with cols[i % 2]:

            expert_card(pro)

            st.progress(int(pro["match"].replace("%", "")) / 100)

            st.write(f"**Availability:** {pro['availability']}")

            st.write(f"**Best for:** {pro['need']}")

            c1, c2 = st.columns(2)

            with c1:

                if st.button(
                    "Book Session",
                    key=f"book_{pro['name']}",
                ):

                    save_booking(
                        st.session_state.user_id,
                        pro["name"],
                        pro["role"],
                    )

                    st.success(
                        f"Appointment request sent to {pro['name']}."
                    )

            with c2:

                if st.button(
                    "View Profile",
                    key=f"profile_{pro['name']}",
                ):

                    st.info(
                        "Demo profile page. In production this would open the full professional profile."
                    )

    st.markdown("---")

    st.markdown("## AI Matching Explained")

    col1, col2 = st.columns(2)

    with col1:

        soft_panel(
            "How AI Matches Professionals",
            """
The recommendation engine considers:

• Current parenting stage

• Main concern

• Emotional state

• Previous AI conversations

• Risk level
            """,
        )

    with col2:

        soft_panel(
            "Future Version",
            """
Future versions could include:

• Real availability

• Insurance coverage

• Reviews

• Location

• AI ranking

• Calendar booking

• Video consultation
            """,
        )

    st.markdown("## Product Thinking")

    decision_card(
        "Why recommendations instead of search?",
        """
Parents often don't know which professional they actually need.

The AI reduces decision fatigue by suggesting the most relevant expert first instead of forcing users to browse dozens of profiles.
        """,
    )

    st.markdown("## Your Booking Requests")

    bookings = get_bookings(st.session_state.user_id)

    if len(bookings) > 0:

        st.dataframe(
            bookings,
            use_container_width=True,
        )

    else:

        st.info("No booking requests yet.")

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:

        if st.button("⬅ Dashboard"):

            go("dashboard")

    with c2:

        if st.button("🤖 AI Assistant"):

            go("ai")

    with c3:

        if st.button("🧠 Founder Notes"):

            go("founder")