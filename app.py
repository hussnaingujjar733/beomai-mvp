import streamlit as st

from styles import load_css
from database import init_db
from pages.home import render_home
from pages.onboarding import render_onboarding
from pages.dashboard import render_dashboard
from pages.ai_chat import render_ai_chat
from pages.professionals import render_professionals
from pages.founder import render_founder

st.set_page_config(
    page_title="AI Parent Companion — Product & Tech POC",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

init_db()
load_css()

if "page" not in st.session_state:
    st.session_state.page = "home"

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "profile" not in st.session_state:
    st.session_state.profile = {}


def go(page_name):
    st.session_state.page = page_name
    st.rerun()


def top_nav():
    st.markdown(
        """
        <div class="topbar">
            <div class="brand">🌸 AI Parent Companion</div>
            <div class="nav">
                <span>Product & Tech POC</span>
                <span>Guided Journey</span>
                <span>AI Orientation</span>
                <span>First Stack</span>
            </div>
            <div class="pill">Interview MVP</div>
        </div>
        """,
        unsafe_allow_html=True
    )


top_nav()

page = st.session_state.page

if page == "home":
    render_home(go)

elif page == "onboarding":
    render_onboarding(go)

elif page == "dashboard":
    render_dashboard(go)

elif page == "ai":
    render_ai_chat(go)

elif page == "professionals":
    render_professionals(go)

elif page == "founder":
    render_founder(go)

else:
    render_home(go)