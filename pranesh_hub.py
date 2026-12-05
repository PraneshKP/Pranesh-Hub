import streamlit as st
import feedparser
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="PraneshOS | Intelligence & Analytics", page_icon="⚡", layout="wide")

# Custom SaaS Dark UI & Card Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #0B0F19; color: #F8FAFC; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem; max-width: 1200px; }

.hero-banner {
    background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
    border: 1px solid #334155; border-radius: 16px; padding: 24px 30px; margin-bottom: 24px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.4);
}
.hero-title { font-size: 2rem; font-weight: 800; background: linear-gradient(90deg, #38BDF8, #818CF8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; }
.hero-sub { color: #94A3B8; font-size: 0.95rem; margin-top: 6px; }

.news-card {
    background: #111827; border: 1px solid #1F2937; border-radius: 12px;
    padding: 18px; margin-bottom: 14px; transition: 0.2s ease;
}
.news-card:hover { border-color: #38BDF8; transform: translateY(-2px); }
.news-card a { color: #F1F5F9; text-decoration: none; font-weight: 600; font-size: 1.05rem; }
.news-card a:hover { color: #38BDF8; }
.news-meta { color: #64748B; font-size: 0.8rem; margin-top: 6px; }

.metric-box {
    background: #111827; border: 1px solid #1E293B; border-radius: 14px;
    padding: 20px; text-align: center;
}
.metric-val { font-size: 2.2rem; font-weight: 800; color: #38BDF8; }
.metric-lbl { font-size: 0.85rem; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px; }
</style>
""", unsafe_allow_html=True)

# Clean Login Gate
if "auth" not in st.session_state:
    st.session_state.auth = False

if not st.session_state.auth:
    st.markdown("<div class='hero-banner'><h1 class='hero-title'>PRANESH // OS</h1><p class='hero-sub'>Private Telemetry, Sports ML & Live Intelligence Portal</p></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        with st.form("login"):
            pwd = st.text_input("Access Passcode", type="password", placeholder="Enter key...")
            if st.form_submit_button("Launch Workspace →", use_container_width=True):
                if pwd == "pranesh123":
                    st.session_state.auth = True
                    st.rerun()
                else:
                    st.error("Invalid Passcode")
    st.stop()

# Top Hero Header
st.markdown("""
<div class="hero-banner">
    <h1 class="hero-title">⚡ PRANESH // OS</h1>
    <p class="hero-sub">Custom Engineering Ecosystem • Live Intelligence • Team Analytics • Biometric Core</p>
</div>
""", unsafe_allow_html=True)

# Navigation
page = st.radio("", ["📡 Live Intelligence", "🏆 Team ML Engine", "⌚ Biometric Core (Whoop)"], horizontal=True, label_visibility="collapsed")
st.markdown("<br>", unsafe_allow_html=True)

# PAGE 1: LIVE INTELLIGENCE
if page == "📡 Live Intelligence":
    FEEDS = {
        "Current Affairs": "https://www.indiatoday.in/rss/1206578",
        "Defense & Tech": "https://www.livefistdefence.com/feed",
        "Sports Wire": "https://www.espncricinfo.com/rss/content/story/feeds/0.xml",
        "Markets & Stocks": "https://www.moneycontrol.com/rss/MCtopnews.xml"
    }
    cols = st.columns(2)
    for idx, (cat, url) in enumerate(FEEDS.items()):
        with cols[idx % 2]:
            st.markdown(f"### {cat}")
            feed = feedparser.parse(url)
            for entry in feed.entries[:4]:
                st.markdown(f"""
                <div class="news-card">
                    <a href="{entry.link}" target="_blank">{entry.title}</a>
                    <div class="news-meta">{entry.get('published', 'Live Update')}</div>
                </div>
                """, unsafe_allow_html=True)

# PAGE 2: TEAM ML ENGINE
elif page == "🏆 Team ML Engine":
    c_left, c_right = st.columns([1.2, 1])
    with c_left:
        st.markdown("### Match Simulation Parameters")
        file = st.file_uploader("Upload Team CSV (Optional — uses built-in dataset by default)", type="csv")
        data = pd.read_csv(file) if file else pd.DataFrame({
            "Minutes": [60, 90, 45, 80, 70, 90, 50, 85],
            "Energy": [8, 9, 5, 7, 6, 9, 4, 8],
            "Opponent": [2, 1, 3, 2, 3, 1, 3, 2],
            "Score": [24, 45, 10, 32, 18, 50, 8, 38]
        })
        X, y = data[["Minutes", "Energy", "Opponent"]], data["Score"]
        model = RandomForestRegressor(n_estimators=50, random_state=42).fit(X, y)

        mins = st.slider("Minutes Played", 10, 120, 75)
        energy = st.slider("Player Readiness / Energy (1–10)", 1, 10, 8)
        opp = st.selectbox("Opponent Tier", [1, 2, 3], format_func=lambda x: {1:"Tier 3 (Easy)", 2:"Tier 2 (Balanced)", 3:"Tier 1 (Tough)"}[x])

    with c_right:
        pred = model.predict([[mins, energy, opp]])[0]
        win_prob = min(95, max(15, int((pred / 50) * 100)))
        st.markdown("### Model Output")
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-lbl">Projected Player Output</div>
            <div class="metric-val">{pred:.1f} PTS</div>
        </div><br>
        <div class="metric-box">
            <div class="metric-lbl">Impact Confidence Score</div>
            <div class="metric-val" style="color:#818CF8;">{win_prob}%</div>
        </div>
        """, unsafe_allow_html=True)

# PAGE 3: BIOMETRIC CORE (READY FOR YOUR HARDWARE BAND)
elif page == "⌚ Biometric Core (Whoop)":
    st.markdown("### Hardware Telemetry Sync (ESP32-C3 + MAX30102 + MPU6050)")
    m1, m2, m3 = st.columns(3)
    m1.markdown("<div class='metric-box'><div class='metric-lbl'>Recovery Score</div><div class='metric-val' style='color:#34D399;'>84%</div></div>", unsafe_allow_html=True)
    m2.markdown("<div class='metric-box'><div class='metric-lbl'>Resting Heart Rate</div><div class='metric-val'>62 BPM</div></div>", unsafe_allow_html=True)
    m3.markdown("<div class='metric-box'><div class='metric-lbl'>Daily Steps</div><div class='metric-val'>8,420</div></div>", unsafe_allow_html=True)
    st.info("Hardware API Endpoint ready: Once we wire your ESP32-C3 wrist band, live sensor readings will stream directly into these cards.")
    
