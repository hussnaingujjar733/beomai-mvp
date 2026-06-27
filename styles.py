import streamlit as st


def load_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"],
[data-testid="stSidebar"],
[data-testid="collapsedControl"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu,
footer {
    display: none !important;
    visibility: hidden !important;
}

.block-container {
    padding-top: 0.8rem;
    padding-bottom: 3rem;
    max-width: 1280px;
}

.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(255, 120, 190, .30), transparent 28%),
        radial-gradient(circle at 88% 6%, rgba(145, 110, 255, .28), transparent 30%),
        radial-gradient(circle at 50% 90%, rgba(120, 220, 255, .20), transparent 35%),
        linear-gradient(135deg, #fff7fb 0%, #f6efff 45%, #eef7ff 100%);
    color: #17104a;
}

.topbar {
    position: sticky;
    top: 14px;
    z-index: 99;
    margin: 0 0 34px 0;
    padding: 14px 22px;
    border-radius: 999px;
    background: rgba(255,255,255,.72);
    backdrop-filter: blur(24px);
    border: 1px solid rgba(255,255,255,.88);
    box-shadow: 0 24px 65px rgba(66, 39, 125, .14);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.brand {
    font-size: 23px;
    font-weight: 950;
    color: #201152;
    letter-spacing: -0.6px;
}

.nav {
    display: flex;
    gap: 24px;
    font-weight: 800;
    color: #4f4771;
    font-size: 13px;
}

.pill {
    padding: 10px 16px;
    border-radius: 999px;
    background: linear-gradient(135deg, #7b4dff, #ef5da8);
    color: white;
    font-weight: 900;
    box-shadow: 0 14px 34px rgba(126, 81, 235, .30);
}

.hero {
    min-height: 540px;
    position: relative;
    overflow: hidden;
    padding: 76px 60px;
    border-radius: 48px;
    background:
        radial-gradient(circle at 76% 42%, rgba(255, 123, 190, .40), transparent 26%),
        radial-gradient(circle at 92% 24%, rgba(143, 112, 255, .32), transparent 25%),
        linear-gradient(135deg, rgba(255,255,255,.94), rgba(255,244,250,.84));
    border: 1px solid rgba(255,255,255,.92);
    box-shadow: 0 38px 110px rgba(66, 39, 125, .21);
    margin-bottom: 34px;
}

.kicker {
    display: inline-block;
    padding: 12px 18px;
    border-radius: 999px;
    background: rgba(255,255,255,.86);
    box-shadow: 0 16px 42px rgba(96, 63, 150, .14);
    color: #251856;
    font-weight: 900;
    margin-bottom: 28px;
}

.hero h1 {
    font-size: 64px;
    line-height: 1.03;
    max-width: 680px;
    font-weight: 950;
    letter-spacing: -2.4px;
    margin: 0 0 24px 0;
    color: #17104a;
}

.pink {
    background: linear-gradient(135deg, #ef3f99, #8d5cff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    font-size: 19px;
    line-height: 1.75;
    max-width: 630px;
    color: #50486f;
    margin-bottom: 30px;
}

.hero-art {
    position: absolute;
    right: 92px;
    top: 92px;
    width: 370px;
    height: 370px;
    border-radius: 50%;
    background:
        radial-gradient(circle at 50% 42%, #fff 0%, #ffd7eb 34%, #b98cff 72%, #ffffff 100%);
    box-shadow:
        inset 0 0 58px rgba(255,255,255,.96),
        0 38px 86px rgba(144, 80, 215, .38);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 150px;
}

.float-card {
    position: absolute;
    padding: 18px 20px;
    border-radius: 25px;
    background: rgba(255,255,255,.78);
    backdrop-filter: blur(20px);
    box-shadow: 0 26px 62px rgba(66, 39, 125, .20);
    border: 1px solid rgba(255,255,255,.92);
    font-weight: 900;
    color: #221754;
}

.f1 { right: 395px; top: 140px; }
.f2 { right: 42px; top: 168px; }
.f3 { right: 390px; top: 365px; }
.f4 { right: 44px; top: 372px; }

.notice {
    padding: 18px 22px;
    border-radius: 22px;
    background: #fff7df;
    color: #5f4300;
    border: 1px solid #ffe39a;
    font-weight: 800;
    margin-bottom: 26px;
    box-shadow: 0 14px 36px rgba(110, 90, 25, .08);
}

.feature-card,
.metric-card,
.expert-card,
.soft-panel,
.decision,
.journey-card {
    padding: 26px;
    border-radius: 30px;
    background: rgba(255,255,255,.86);
    border: 1px solid rgba(255,255,255,.92);
    box-shadow:
        14px 18px 42px rgba(70, 45, 120, .12),
        -8px -8px 24px rgba(255,255,255,.88);
    transition: .25s ease;
}

.feature-card:hover,
.metric-card:hover,
.expert-card:hover,
.soft-panel:hover {
    transform: translateY(-6px);
    box-shadow: 0 34px 82px rgba(70,45,120,.19);
}

.feature-card h3,
.expert-card h3,
.soft-panel h3,
.decision h3 {
    color: #17104a;
    margin-top: 0;
}

.feature-card p,
.expert-card p,
.soft-panel p,
.decision p {
    color: #625a7c;
    line-height: 1.6;
}

.icon-ball {
    width: 62px;
    height: 62px;
    border-radius: 22px;
    background: linear-gradient(135deg, #ffe1f0, #eee4ff);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    box-shadow: inset 0 0 15px rgba(255,255,255,.95), 0 15px 34px rgba(96, 63, 150, .15);
    margin-bottom: 14px;
}

.metric-card {
    min-height: 132px;
}

.metric-card h2 {
    font-size: 36px;
    margin: 0;
    color: #181050;
    letter-spacing: -1px;
}

.metric-card p {
    margin: 8px 0 0 0;
    color: #625a7c;
    font-weight: 700;
}

.chat-box {
    padding: 32px;
    border-radius: 36px;
    background: rgba(255,255,255,.88);
    border: 1px solid rgba(255,255,255,.92);
    box-shadow: 0 30px 82px rgba(66,39,125,.15);
}

.user-msg {
    margin-left: auto;
    max-width: 72%;
    padding: 17px 21px;
    border-radius: 24px 24px 4px 24px;
    background: #ffe5f2;
    color: #21174d;
    font-weight: 700;
    margin-bottom: 16px;
}

.ai-msg {
    max-width: 82%;
    padding: 22px 26px;
    border-radius: 24px 24px 24px 4px;
    background: linear-gradient(135deg, #ffffff, #f7f2ff);
    color: #231857;
    box-shadow: 0 16px 38px rgba(70,45,120,.11);
    margin-bottom: 18px;
    border-left: 7px solid #b667ff;
    line-height: 1.65;
}

.chip {
    display: inline-block;
    padding: 10px 14px;
    border-radius: 999px;
    background: white;
    box-shadow: 0 10px 25px rgba(70,45,120,.08);
    margin: 6px 5px 8px 0;
    font-weight: 800;
    color: #4c426b;
}

.expert-card h3 {
    margin-bottom: 6px;
    font-size: 21px;
}

.match {
    display: inline-block;
    padding: 8px 13px;
    border-radius: 999px;
    background: #e6fff2;
    color: #0a8550;
    font-weight: 950;
    margin: 8px 0;
}

.timeline {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 34px;
    border-radius: 34px;
    background: rgba(255,255,255,.80);
    border: 1px solid rgba(255,255,255,.92);
    box-shadow: 0 24px 66px rgba(66,39,125,.11);
    margin-top: 18px;
    margin-bottom: 24px;
}

.step {
    text-align: center;
    font-weight: 900;
    color: #29205c;
}

.dot {
    width: 54px;
    height: 54px;
    border-radius: 50%;
    background: white;
    border: 3px solid #ded8f3;
    margin: 0 auto 10px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.active-dot {
    background: linear-gradient(135deg, #ff5ca8, #8d5cff);
    color: white;
    border: none;
    box-shadow: 0 18px 40px rgba(230, 80, 170, .32);
}

.done-dot {
    background: #19c487;
    color: white;
    border: none;
}

.decision {
    border-left: 7px solid #ef4b9d;
    margin-bottom: 18px;
}

.stButton > button {
    border-radius: 999px;
    padding: .9rem 1.65rem;
    font-weight: 950;
    background: linear-gradient(135deg, #ff4f9d, #8d5cff);
    color: white;
    border: none;
    box-shadow: 0 18px 38px rgba(210, 80, 180, .31);
    transition: .2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 22px 48px rgba(210, 80, 180, .40);
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 18px !important;
}

hr {
    border: none;
    border-top: 1px solid #eee6ff;
    margin: 28px 0;
}

@media (max-width: 900px) {
    .nav {
        display: none;
    }

    .hero {
        padding: 42px 28px;
        min-height: auto;
    }

    .hero h1 {
        font-size: 42px;
    }

    .hero-art,
    .float-card {
        display: none;
    }

    .timeline {
        display: block;
    }

    .step {
        margin-bottom: 20px;
    }
}
</style>
""", unsafe_allow_html=True)