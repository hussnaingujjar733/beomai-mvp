import streamlit as st


PROFESSIONALS = [
    {
        "name": "Dr. Sarah Johnson",
        "role": "Midwife",
        "icon": "🤰",
        "need": "Pregnancy & birth support",
        "match": "96%",
        "availability": "Available today",
    },
    {
        "name": "Emma Martinez",
        "role": "Nutritionist",
        "icon": "🥗",
        "need": "Pregnancy nutrition",
        "match": "88%",
        "availability": "Available tomorrow",
    },
    {
        "name": "Dr. Lisa Park",
        "role": "Psychologist",
        "icon": "🧠",
        "need": "Stress & emotional support",
        "match": "92%",
        "availability": "Available today",
    },
    {
        "name": "Sophie Bernard",
        "role": "Doula",
        "icon": "🌿",
        "need": "Birth preparation",
        "match": "84%",
        "availability": "Available tomorrow",
    },
]


def hero_section():
    st.markdown("""
    <div class="hero">
        <div class="kicker">✨ Product & Tech Proof of Concept</div>
        <h1>Compassionate support for every step of <span class="pink">your journey</span></h1>
        <p>
        A premium MVP concept for guided parenthood journeys: AI-assisted orientation,
        professional recommendations, journey tracking and product-first stack decisions.
        </p>
        <div class="hero-art">🤱</div>
        <div class="float-card f1">AI Match<br><span class="pink">90%</span></div>
        <div class="float-card f2">Trusted Experts<br><span class="pink">100+</span></div>
        <div class="float-card f3">Available<br><span class="pink">24/7</span></div>
        <div class="float-card f4">Personalized<br><span class="pink">Journey</span></div>
    </div>
    <div class="notice">
        Independent proof of concept built for interview discussion. This is not an official Beomai product.
    </div>
    """, unsafe_allow_html=True)


def feature_cards():
    features = [
        ("✨", "AI-Powered Guidance", "Smart orientation based on user needs."),
        ("🛡️", "Trusted & Secure", "Private and safe user journey."),
        ("👩‍⚕️", "Expert Network", "Connection with verified professionals."),
        ("💗", "Emotional Support", "Care for mental wellbeing."),
    ]

    cols = st.columns(4)
    for col, item in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="icon-ball">{item[0]}</div>
                <h3>{item[1]}</h3>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)


def metric_card(value, label):
    st.markdown(f"""
    <div class="metric-card">
        <h2>{value}</h2>
        <p>{label}</p>
    </div>
    """, unsafe_allow_html=True)


def expert_card(pro):
    st.markdown(f"""
    <div class="expert-card">
        <div class="icon-ball">{pro['icon']}</div>
        <h3>{pro['name']}</h3>
        <p><b>{pro['role']}</b></p>
        <p>{pro['need']}</p>
        <div class="match">{pro['match']} Match</div>
        <p>{pro['availability']}</p>
    </div>
    """, unsafe_allow_html=True)


def ai_message(answer, professional, journey, risk):
    st.markdown(f"""
    <div class="ai-msg">
        <b>Personalized guidance</b><br><br>
        {answer}<br><br>
        ✅ Recommended expert: <b>{professional}</b><br>
        ✅ Suggested journey: <b>{journey}</b><br>
        ✅ Risk signal: <b>{risk}</b>
    </div>
    """, unsafe_allow_html=True)


def journey_timeline():
    st.markdown("""
    <div class="timeline">
        <div class="step"><div class="dot done-dot">✓</div>Preconception<br><small>Completed</small></div>
        <div class="step"><div class="dot done-dot">✓</div>1st Trimester<br><small>Completed</small></div>
        <div class="step"><div class="dot active-dot">🤰</div>2nd Trimester<br><small>Current</small></div>
        <div class="step"><div class="dot">3</div>3rd Trimester<br><small>Upcoming</small></div>
        <div class="step"><div class="dot">4</div>Birth & Beyond<br><small>Upcoming</small></div>
        <div class="step"><div class="dot">5</div>Parenting<br><small>Upcoming</small></div>
    </div>
    """, unsafe_allow_html=True)


def soft_panel(title, body):
    st.markdown(f"""
    <div class="soft-panel">
        <h3>{title}</h3>
        <p>{body}</p>
    </div>
    """, unsafe_allow_html=True)


def decision_card(title, body):
    st.markdown(f"""
    <div class="decision">
        <h3>{title}</h3>
        <p>{body}</p>
    </div>
    """, unsafe_allow_html=True)


def chips():
    st.markdown("""
    <div>
        <span class="chip">😟 I feel anxious</span>
        <span class="chip">😣 Back pain relief</span>
        <span class="chip">🥗 Healthy diet</span>
        <span class="chip">👶 Baby movements</span>
    </div>
    """, unsafe_allow_html=True)