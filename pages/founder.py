import streamlit as st
from components import decision_card, soft_panel


def render_founder(go):
    st.markdown("""
    <div class="hero">
        <div class="kicker">🧠 Product Decisions</div>
        <h1>How I would approach building the <span class="pink">first stack</span></h1>
        <p>
        This page explains the thinking behind the prototype: MVP scope, user journey,
        AI workflow, technical choices, trade-offs and roadmap.
        </p>
        <div class="hero-art">🧩</div>
        <div class="float-card f1">MVP<br><span class="pink">Scope</span></div>
        <div class="float-card f2">AI<br><span class="pink">Logic</span></div>
        <div class="float-card f3">Stack<br><span class="pink">v0</span></div>
        <div class="float-card f4">Roadmap<br><span class="pink">v1</span></div>
    </div>

    <div class="notice">
        Independent proof of concept built for interview discussion.
        This is not an official Beomai product.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Why I built this prototype")

    col1, col2, col3 = st.columns(3)

    with col1:
        soft_panel(
            "Product",
            "Translate a broad vision into one clear user journey that can be tested quickly."
        )

    with col2:
        soft_panel(
            "Tech",
            "Choose a simple first stack that enables fast learning without blocking future scalability."
        )

    with col3:
        soft_panel(
            "AI",
            "Use AI to guide users toward clearer next actions, not to replace human experts."
        )

    st.markdown("## 🎯 MVP Hypothesis")

    decision_card(
        "Core hypothesis",
        """
If Beomai can guide a parent from a confusing concern to a clear next action,
then the platform creates real value before adding complex features like payment,
community or mobile apps.
"""
    )

    st.markdown("## 👤 Primary User Persona")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>👩 Future / Young Parent</h3>
            <p><b>Situation:</b> Pregnancy, postpartum, or early childhood.</p>
            <p><b>Problem:</b> Too much information, not enough clarity.</p>
            <p><b>Need:</b> A trusted, structured, reassuring journey.</p>
            <p><b>Desired outcome:</b> Know what to do next and who can help.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>👩‍⚕️ Professional</h3>
            <p><b>Situation:</b> Midwife, psychologist, doula, nutritionist, coach.</p>
            <p><b>Problem:</b> Needs qualified, relevant user demand.</p>
            <p><b>Need:</b> Better matching and context before interaction.</p>
            <p><b>Desired outcome:</b> Help the right users at the right moment.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 🔁 Core Product Loop")

    st.markdown("""
    <div class="timeline">
        <div class="step"><div class="dot done-dot">1</div>Onboarding<br><small>Understand context</small></div>
        <div class="step"><div class="dot done-dot">2</div>AI Guidance<br><small>Classify need</small></div>
        <div class="step"><div class="dot active-dot">3</div>Expert Match<br><small>Recommend support</small></div>
        <div class="step"><div class="dot">4</div>Dashboard<br><small>Track journey</small></div>
        <div class="step"><div class="dot">5</div>Follow-up<br><small>Automate next step</small></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## ✅ MVP Scope")

    col1, col2 = st.columns(2)

    with col1:
        soft_panel(
            "Included now",
            """
✅ Guided onboarding

✅ AI-assisted orientation

✅ Risk signal detection

✅ Professional recommendation

✅ Dashboard tracking

✅ SQLite persistence

✅ Founder/product explanation
"""
        )

    with col2:
        soft_panel(
            "Intentionally excluded",
            """
❌ Payments

❌ Real diagnosis

❌ Full community

❌ Video consultation

❌ Real marketplace

❌ Mobile app

❌ Complex authentication
"""
        )

    st.markdown("## ⚖️ Product Trade-offs")

    tradeoffs = [
        (
            "Speed vs scalability",
            "I chose Streamlit and SQLite for rapid validation. For production, I would migrate to Next.js, FastAPI and PostgreSQL."
        ),
        (
            "AI guidance vs medical advice",
            "The assistant should orient users and recommend professionals. It must not diagnose or replace qualified healthcare support."
        ),
        (
            "Marketplace vs guided recommendation",
            "A full marketplace is powerful but complex. First, I would validate whether users value guided expert orientation."
        ),
        (
            "Community vs trust",
            "Community can create engagement, but it adds moderation and safety complexity. I would add it after validating the core journey."
        ),
        (
            "Features vs clarity",
            "For a first MVP, fewer features can be better if the main journey is easier to understand and test."
        ),
    ]

    for title, body in tradeoffs:
        decision_card(title, body)

    st.markdown("## 📈 Product Metrics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <h2>North Star</h2>
            <p>Journey completion rate</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <h2>Activation</h2>
            <p>First AI guidance completed</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <h2>Intent</h2>
            <p>Support request rate</p>
        </div>
        """, unsafe_allow_html=True)

    decision_card(
        "Why these metrics?",
        """
At launch, the most important question is not how many features exist.
The most important question is whether users complete the journey,
understand their next step and show intent to continue with human support.
"""
    )

    st.markdown("## 🏗 Technical Architecture")

    st.markdown("""
    <div class="soft-panel">
        <h3>Current Prototype Architecture</h3>
        <p><b>User → Streamlit UI → AI Engine → SQLite → Dashboard</b></p>
        <p>
        The current architecture is intentionally simple. It allows fast validation of the core journey
        without over-engineering the first prototype.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        soft_panel(
            "Prototype Stack",
            """
Frontend: Streamlit

Backend logic: Python

Database: SQLite

AI: Rule-based intent + risk logic

Goal: Fast MVP validation
"""
        )

    with col2:
        soft_panel(
            "Production Stack",
            """
Frontend: Next.js

Backend: FastAPI

Database: PostgreSQL / Supabase

AI: LLM + RAG + recommendation engine

Automation: n8n / Make

Deployment: Vercel + Render / Railway
"""
        )

    st.markdown("## 🤖 AI Workflow")

    st.markdown("""
    <div class="timeline">
        <div class="step"><div class="dot done-dot">1</div>User Question<br><small>Raw input</small></div>
        <div class="step"><div class="dot done-dot">2</div>Intent<br><small>Need detection</small></div>
        <div class="step"><div class="dot active-dot">3</div>Risk<br><small>Safety signal</small></div>
        <div class="step"><div class="dot">4</div>Expert<br><small>Matching</small></div>
        <div class="step"><div class="dot">5</div>Journey<br><small>Next action</small></div>
    </div>
    """, unsafe_allow_html=True)

    decision_card(
        "Why not just a chatbot?",
        """
A generic chatbot can answer questions, but it does not necessarily create a structured product journey.

For Beomai, the AI should act as an orientation layer:
it understands the user's need, identifies urgency, recommends the right expert
and helps continue the journey.
"""
    )

    st.markdown("## 🗄 Data Model")

    col1, col2, col3 = st.columns(3)

    with col1:
        soft_panel(
            "Users",
            """
name

stage

concern

language

mood

created_at
"""
        )

    with col2:
        soft_panel(
            "Interactions",
            """
question

risk

recommendation

journey

created_at
"""
        )

    with col3:
        soft_panel(
            "Bookings",
            """
professional

role

status

created_at
"""
        )

    st.markdown("## ⚙️ Automation Opportunities")

    automation_items = [
        (
            "Follow-up reminders",
            "If a user receives a recommendation but does not request support, send a soft follow-up."
        ),
        (
            "Professional notifications",
            "When a support request is created, notify the relevant professional or internal team."
        ),
        (
            "Content personalization",
            "Automatically recommend content based on stage, mood and concern."
        ),
        (
            "Internal reporting",
            "Create weekly reports on activation, completion and support request rates."
        ),
    ]

    for title, body in automation_items:
        decision_card(title, body)

    st.markdown("## 🛣 Roadmap")

    st.markdown("""
    <div class="timeline">
        <div class="step"><div class="dot done-dot">v0</div>Prototype<br><small>POC</small></div>
        <div class="step"><div class="dot active-dot">v1</div>MVP<br><small>Core loop</small></div>
        <div class="step"><div class="dot">v2</div>Beta<br><small>Users + experts</small></div>
        <div class="step"><div class="dot">v3</div>Platform<br><small>Marketplace</small></div>
        <div class="step"><div class="dot">v4</div>Scale<br><small>Automation</small></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        soft_panel(
            "First 2 Weeks",
            """
Understand internal vision

Map user journeys

Define MVP scope

Compare stack options

Build clickable prototype

Validate first assumptions
"""
        )

    with col2:
        soft_panel(
            "First 3 Months",
            """
Launch MVP

Add analytics

Improve AI personalization

Create expert back-office

Add automation

Prepare scalable architecture
"""
        )

    st.markdown("## 💰 Possible Business Logic")

    col1, col2, col3 = st.columns(3)

    with col1:
        soft_panel(
            "B2C",
            "Parents access guided journeys, premium content and expert support."
        )

    with col2:
        soft_panel(
            "Marketplace",
            "Professionals receive qualified requests and pay commission or subscription."
        )

    with col3:
        soft_panel(
            "B2B",
            "Companies offer Beomai as parental wellbeing support for employees."
        )

    st.markdown("## 🧭 If I joined in two weeks")

    decision_card(
        "My starting point",
        """
I would not start by coding random features.

I would start by clarifying the core product loop, mapping the user journey,
identifying the smallest valuable MVP and choosing a stack that allows fast testing
without blocking future scalability.
"""
    )

    decision_card(
        "My first concrete actions",
        """
1. Understand the founders' vision and constraints.

2. Map the user journeys.

3. Define the MVP scope.

4. Compare no-code, low-code and custom development options.

5. Build or improve the prototype.

6. Document product and technical decisions clearly.

7. Set up simple metrics to measure whether the MVP creates value.
"""
    )

    st.markdown("""
    <div class="soft-panel">
        <h2>Final note</h2>
        <p>
        This prototype was built to demonstrate how I think about product, technology and AI
        in an early-stage startup context. The goal was not to copy Beomai, but to show
        how I would help turn a strong vision into a testable first product.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("🏠 Home"):
            go("home")

    with c2:
        if st.button("📊 Dashboard"):
            go("dashboard")

    with c3:
        if st.button("👩‍⚕️ Professionals"):
            go("professionals")