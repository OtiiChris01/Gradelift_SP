"""
GradeLift Study Planner
A mobile-first Streamlit landing page.
Run locally with: streamlit run app.py
"""

from pathlib import Path
import streamlit as st

# ---------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="GradeLift Study Planner",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
LOGO_PATH = ROOT / "assets" / "gradelift_logo.png"

# GradeLift visual palette
INK = "#211536"
PURPLE = "#7138D8"
PURPLE_DARK = "#5422B5"
LAVENDER = "#EDE4FF"
CREAM = "#FFF9F0"
MUTED = "#716982"
LINE = "#E8DDF6"

# ---------------------------------------------------------------------
# Global styling
# ---------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

    :root {{
        --ink: {INK};
        --purple: {PURPLE};
        --purple-dark: {PURPLE_DARK};
        --cream: {CREAM};
        --muted: {MUTED};
        --line: {LINE};
    }}

    html, body, [class*="st-"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    .stApp {{
        background:
            radial-gradient(circle, rgba(113,56,216,.10) 1.15px, transparent 1.3px) 0 0 / 24px 24px,
            var(--cream);
        color: var(--ink);
    }}

    #MainMenu, footer, header {{ visibility: hidden; }}
    [data-testid="stHeader"] {{ height: 0; }}
    .block-container {{
        max-width: 1120px;
        padding: 1.2rem 1.25rem 3rem 1.25rem;
    }}

    /* Header */
    .topbar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: .35rem 0 1.2rem 0;
        border-bottom: 1px solid rgba(33,21,54,.10);
        margin-bottom: 2.5rem;
    }}
    .brand-fallback {{
        font-family: 'Manrope', sans-serif;
        color: var(--ink);
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -1.2px;
    }}
    .navlinks {{
        display: flex;
        gap: 1.6rem;
        align-items: center;
        font-weight: 700;
        color: #5E5471;
        font-size: .95rem;
    }}
    .navlinks a {{
        color: inherit;
        text-decoration: none;
    }}
    .navlinks a:hover {{ color: var(--purple); }}

    /* Hero */
    .hero {{
        text-align: center;
        padding: 1.2rem 0 3.7rem 0;
        max-width: 900px;
        margin: 0 auto;
    }}
    .eyebrow {{
        display: inline-block;
        background: #FFFFFF;
        border: 2px solid var(--ink);
        color: var(--ink);
        border-radius: 999px;
        padding: .55rem 1.05rem;
        font-size: .92rem;
        font-weight: 800;
        box-shadow: 4px 5px 0 var(--ink);
        margin-bottom: 1.7rem;
    }}
    .hero h1 {{
        font-family: 'Manrope', sans-serif;
        color: var(--ink);
        font-weight: 800;
        font-size: clamp(2.8rem, 8vw, 5.7rem);
        line-height: .99;
        letter-spacing: -3.5px;
        margin: 0 auto 1.25rem auto;
        max-width: 850px;
    }}
    .gradient-text {{
        background: linear-gradient(95deg, #7138D8 5%, #A64CD7 52%, #E16C9B 100%);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }}
    .hero-copy {{
        max-width: 760px;
        margin: 0 auto;
        color: var(--muted);
        font-size: clamp(1.05rem, 2.5vw, 1.3rem);
        line-height: 1.75;
    }}
    .trust-note {{
        color: #776C85;
        font-size: .98rem;
        text-align: center;
        margin-top: 1.1rem;
    }}

    /* Streamlit buttons */
    div.stButton > button {{
        width: 100%;
        min-height: 3.55rem;
        border-radius: 15px;
        font-weight: 800;
        font-size: 1rem;
        border: 2px solid var(--ink);
        box-shadow: 4px 5px 0 var(--ink);
        transition: transform .15s ease, box-shadow .15s ease;
    }}
    div.stButton > button:hover {{
        transform: translate(2px, 2px);
        box-shadow: 2px 3px 0 var(--ink);
    }}
    div.stButton > button[kind="primary"] {{
        background: var(--purple);
        color: #FFFFFF;
        border-color: var(--ink);
    }}
    div.stButton > button[kind="primary"]:hover {{
        background: var(--purple-dark);
        color: #FFFFFF;
    }}
    div.stButton > button[kind="secondary"] {{
        background: #FFFFFF;
        color: var(--ink);
    }}

    /* Sections */
    .section {{
        padding: 3.3rem 0 1.5rem 0;
    }}
    .section-kicker {{
        color: var(--purple);
        text-transform: uppercase;
        letter-spacing: 1.7px;
        font-size: .78rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: .6rem;
    }}
    .section h2 {{
        font-family: 'Manrope', sans-serif;
        color: var(--ink);
        text-align: center;
        font-size: clamp(2rem, 5vw, 3rem);
        font-weight: 800;
        letter-spacing: -1.5px;
        line-height: 1.12;
        margin: 0 0 .8rem 0;
    }}
    .section-intro {{
        color: var(--muted);
        text-align: center;
        max-width: 680px;
        margin: 0 auto 2rem auto;
        font-size: 1.08rem;
        line-height: 1.7;
    }}

    /* Feature cards */
    .feature-card {{
        height: 100%;
        min-height: 190px;
        background: rgba(255,255,255,.88);
        border: 1.5px solid var(--line);
        border-radius: 22px;
        padding: 1.35rem;
        box-shadow: 0 8px 22px rgba(46,25,79,.045);
    }}
    .feature-icon {{
        display: inline-flex;
        width: 43px;
        height: 43px;
        align-items: center;
        justify-content: center;
        border-radius: 14px;
        background: var(--lavender, #EDE4FF);
        color: var(--purple);
        font-size: 1.25rem;
        font-weight: 800;
        margin-bottom: .85rem;
    }}
    .feature-card h3 {{
        color: var(--ink);
        font-size: 1.08rem;
        font-weight: 800;
        margin: 0 0 .45rem 0;
    }}
    .feature-card p {{
        color: var(--muted);
        line-height: 1.6;
        font-size: .95rem;
        margin: 0;
    }}

    /* How it works */
    .steps-wrap {{
        max-width: 760px;
        margin: 0 auto;
        background: rgba(255,255,255,.72);
        border: 1.5px solid var(--line);
        border-radius: 26px;
        padding: 1.5rem 1.5rem .8rem 1.5rem;
    }}
    .step {{
        display: grid;
        grid-template-columns: 54px 1fr;
        gap: 1rem;
        position: relative;
        padding: .45rem 0 1.65rem 0;
    }}
    .step:not(:last-child):before {{
        content: "";
        position: absolute;
        left: 25px;
        top: 54px;
        bottom: -2px;
        width: 2px;
        background: linear-gradient(var(--purple), #DCCBFA);
    }}
    .step-number {{
        z-index: 1;
        width: 52px;
        height: 52px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        background: var(--purple);
        border: 5px solid #EDE4FF;
        color: #FFFFFF;
        font-weight: 800;
        font-size: 1rem;
    }}
    .step h3 {{
        color: var(--ink);
        font-size: 1.08rem;
        margin: .15rem 0 .35rem 0;
        font-weight: 800;
    }}
    .step p {{
        color: var(--muted);
        line-height: 1.55;
        margin: 0;
    }}

    .closing {{
        background: var(--ink);
        color: #FFFFFF;
        border-radius: 26px;
        padding: 2.2rem 1.5rem;
        text-align: center;
        margin-top: 3.5rem;
    }}
    .closing h2 {{
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.8rem, 5vw, 2.7rem);
        font-weight: 800;
        margin: 0 0 .65rem 0;
        color: #FFFFFF;
        letter-spacing: -1px;
    }}
    .closing p {{
        color: #E5DDF2;
        margin: 0 auto;
        max-width: 650px;
        line-height: 1.65;
    }}
    .footer {{
        border-top: 1px solid rgba(33,21,54,.12);
        margin-top: 3rem;
        padding: 1.4rem 0 .5rem 0;
        text-align: center;
        color: #82778F;
        font-size: .86rem;
    }}

    /* Mobile refinements */
    @media (max-width: 640px) {{
        .block-container {{ padding: .8rem 1rem 2rem 1rem; }}
        .topbar {{ margin-bottom: 1.4rem; padding-bottom: .8rem; }}
        .navlinks {{ gap: .85rem; font-size: .78rem; }}
        .brand-fallback {{ font-size: 1.25rem; }}
        .hero {{ padding: .7rem 0 2.5rem 0; }}
        .hero h1 {{ letter-spacing: -1.8px; }}
        .eyebrow {{ font-size: .78rem; margin-bottom: 1.3rem; }}
        .feature-card {{ min-height: 0; margin-bottom: .2rem; }}
        .steps-wrap {{ padding: 1.1rem 1rem .4rem 1rem; }}
        .step {{ grid-template-columns: 46px 1fr; gap: .75rem; }}
        .step-number {{ width: 44px; height: 44px; }}
        .step:not(:last-child):before {{ left: 21px; top: 48px; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------
# Header / brand
# ---------------------------------------------------------------------
left, right = st.columns([1.15, 1.4], vertical_alignment="center")
with left:
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=205)
    else:
        st.markdown('<div class="brand-fallback">GradeLift</div>', unsafe_allow_html=True)
with right:
    st.markdown(
        """
        <div class="navlinks">
            <a href="#features">Features</a>
            <a href="#how-it-works">How it works</a>
            <a href="#about">About</a>
            <a href="#signin">Sign in</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------
st.markdown(
    """
    <section class="hero">
        <div class="eyebrow">✦ &nbsp; Your smarter study companion</div>
        <h1>Your academic life,<br><span class="gradient-text">organised.</span></h1>
        <p class="hero-copy">
            Plan your studies. Track your progress. Make time for what matters.
            GradeLift helps university students organise courses, manage academic
            workload and build realistic study habits — with room for rest.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

cta1, cta2, spacer = st.columns([1, 1, 1.15])
with cta1:
    if st.button("Get started for free  →", type="primary", key="hero_start"):
        st.info("Student registration is coming in the next development stage.")
with cta2:
    if st.button("I already have an account", type="secondary", key="hero_login"):
        st.info("Student login will be available when account features are added.")

st.markdown('<div class="trust-note">Free for students. Start small, build consistency, and keep your rest.</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------
# Features
# ---------------------------------------------------------------------
st.markdown('<div id="features"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <section class="section">
        <div class="section-kicker">Everything in one place</div>
        <h2>A better way to stay<br>on top of your studies.</h2>
        <p class="section-intro">
            Bring your academic workload together and turn it into a plan
            you can realistically follow.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

features = [
    ("01", "Organise your courses", "Keep your courses and topics structured, and add new material as your semester progresses."),
    ("02", "Manage study materials", "Keep track of lecture notes, slides, textbook chapters, videos and question banks."),
    ("03", "Build realistic timetables", "Create study plans around your available time, workload, priorities and breaks."),
    ("04", "Track your progress", "Record what you complete, see what needs revision and understand your study patterns."),
    ("05", "Stay flexible", "Move sessions and reschedule unfinished work when your day changes."),
    ("06", "Make room for rest", "Include breaks and personal time so your plan supports sustainable study habits."),
]
for start in range(0, len(features), 2):
    c1, c2 = st.columns(2, gap="medium")
    for col, item in zip((c1, c2), features[start:start+2]):
        number, title, description = item
        with col:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{number}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ---------------------------------------------------------------------
# How it works
# ---------------------------------------------------------------------
st.markdown('<div id="how-it-works"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <section class="section">
        <div class="section-kicker">Simple to get started</div>
        <h2>From scattered tasks<br>to a clear study plan.</h2>
        <p class="section-intro">
            GradeLift is designed to help you move from knowing what to study
            to making steady progress.
        </p>
    </section>
    <div class="steps-wrap">
        <div class="step">
            <div class="step-number">1</div>
            <div><h3>Add your courses and topics</h3><p>Start with the courses you're taking now. You can add more topics whenever you need to.</p></div>
        </div>
        <div class="step">
            <div class="step-number">2</div>
            <div><h3>Add your study materials</h3><p>Record pages, slides, videos or questions so the planner can understand the size of your workload.</p></div>
        </div>
        <div class="step">
            <div class="step-number">3</div>
            <div><h3>Generate your study plan</h3><p>Build a daily timetable around your available time, priorities, study pace and essential breaks.</p></div>
        </div>
        <div class="step">
            <div class="step-number">4</div>
            <div><h3>Track progress and adjust</h3><p>Record what you completed, reschedule unfinished work and keep your plan realistic.</p></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------
# About / closing CTA
# ---------------------------------------------------------------------
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="closing">
        <h2>Make progress, not pressure.</h2>
        <p>
            Your timetable should work with your life, not against it.
            GradeLift helps you plan with intention, study consistently
            and remember that rest is part of the process.
        </p>
    </div>
    <div class="footer">
        <strong>GradeLift Study Planner</strong><br>
        Plan smarter. Study consistently. Make room for rest.<br><br>
        © 2026 GradeLift. All rights reserved.
    </div>
    """,
    unsafe_allow_html=True,
)
