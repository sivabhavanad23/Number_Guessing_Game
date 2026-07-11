import streamlit as st
import random

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Guess The Number | Bhavana",
    page_icon="🐘",
    layout="centered"
)

# ---------- CUSTOM CSS FOR VIBE (BEIGE + ELEPHANT THEME) ----------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Poppins:wght@400;500&display=swap');

    .stApp {
        background-color: #f3e8d6;
        background-image:
            linear-gradient(135deg, rgba(245,236,223,0.92), rgba(232,220,200,0.92)),
            url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220' viewBox='0 0 220 220'%3E%3Cg fill='%23a97142' fill-opacity='0.18'%3E%3Cpath d='M70 120c-8-2-14-9-14-18 0-9 6-15 13-18-2-6-1-13 3-18 5-6 13-8 20-5 3-8 11-13 20-13 12 0 22 9 23 21 7 1 13 6 15 13 6 0 11 4 12 10 1 7-3 13-9 15 2 5 1 11-3 15-4 5-11 7-17 5-2 6-8 10-15 10-3 0-6-1-8-2-3 5-9 8-15 8-6 0-11-3-14-8-6 2-13 0-17-5-3-4-4-9-3-14-3-1-5-3-6-6z'/%3E%3Ccircle cx='128' cy='95' r='3'/%3E%3Cpath d='M60 130l-10 15M155 128l8 18' stroke='%23a97142' stroke-opacity='0.18' stroke-width='3' fill='none'/%3E%3C/g%3E%3C/svg%3E");
        background-repeat: repeat;
        background-size: 220px 220px;
        color: #3e3226;
        font-family: 'Poppins', sans-serif;
    }

    .title-text {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        font-family: 'Poppins', sans-serif;
        background: -webkit-linear-gradient(45deg, #a97142, #c9a06f, #8c6a4f, #d4b483);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: glow 3s ease-in-out infinite alternate;
    }
    @keyframes glow {
        from { filter: drop-shadow(0 0 5px #c9a06f); }
        to { filter: drop-shadow(0 0 18px #a97142); }
    }

    .subtitle {
        text-align: center;
        font-size: 16px;
        color: #6b5745;
        margin-bottom: 10px;
        letter-spacing: 0.5px;
    }

    /* Professional signature-style name badge */
    .author-badge {
        text-align: center;
        margin-bottom: 30px;
    }
    .author-name {
        font-family: 'Playfair Display', serif;
        font-size: 22px;
        font-weight: 700;
        color: #5c4630;
        letter-spacing: 3px;
        text-transform: uppercase;
        border-top: 1px solid #a97142;
        border-bottom: 1px solid #a97142;
        padding: 6px 24px;
        display: inline-block;
    }

    .footer {
        text-align: center;
        margin-top: 40px;
        font-size: 14px;
        color: #6b5745;
        opacity: 0.9;
    }
    .footer .author-name {
        font-size: 15px;
        padding: 3px 14px;
        letter-spacing: 2px;
    }

    div.stButton > button {
        background: linear-gradient(90deg, #d4b483, #c9a06f);
        color: #3e3226;
        font-weight: 700;
        border-radius: 12px;
        border: none;
        padding: 10px 25px;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 15px #a97142;
    }

    div[data-baseweb="input"] {
        background-color: #fbf6ee !important;
        border-radius: 10px;
    }
    .streamlit-expanderHeader {
        background-color: #ece0cc;
        border-radius: 8px;
        color: #3e3226 !important;
    }
    div[data-testid="stNotification"] {
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown('<div class="title-text">🐘 Guess The Number</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">A fun little game, thoughtfully crafted</div>', unsafe_allow_html=True)
st.markdown('<div class="author-badge"><span class="author-name">Bhavana</span></div>', unsafe_allow_html=True)

# ---------- GAME STATE ----------
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []

# ---------- GAME LOGIC ----------
st.write("I'm thinking of a number between **1 and 100**. Can you crack it? 🔥")

guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1, key="guess_input")

col1, col2 = st.columns([1, 1])
with col1:
    guess_btn = st.button("🚀 Submit Guess")
with col2:
    reset_btn = st.button("🔄 Restart Game")

if reset_btn:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []
    st.rerun()

if guess_btn and not st.session_state.game_over:
    st.session_state.attempts += 1
    target = st.session_state.number

    if guess < target:
        st.session_state.history.append(f"🔻 {guess} — Too low!")
        st.warning("📉 Too low! Try a higher number.")
    elif guess > target:
        st.session_state.history.append(f"🔺 {guess} — Too high!")
        st.warning("📈 Too high! Try a lower number.")
    else:
        st.session_state.history.append(f"🎉 {guess} — Correct!")
        st.session_state.game_over = True
        st.balloons()
        st.success(f"🏆 Boom! You nailed it in {st.session_state.attempts} attempts!")

# ---------- HISTORY ----------
if st.session_state.history:
    with st.expander("📜 Guess History"):
        for h in reversed(st.session_state.history):
            st.write(h)

# ---------- SCORE / STATUS ----------
if not st.session_state.game_over:
    st.info(f"Attempts so far: {st.session_state.attempts}")
else:
    st.markdown("### 🎊 Great job! Hit Restart to play again.")

# ---------- FOOTER ----------
st.markdown(
    '<div class="footer">Made with 💛 by <span class="author-name">Bhavana Dachepalli</span> | Powered by Streamlit</div>',
    unsafe_allow_html=True
)