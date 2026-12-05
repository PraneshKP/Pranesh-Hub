import streamlit as st
import feedparser

st.set_page_config(page_title="Pranesh Wire | Daily Intelligence", page_icon="🌐", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #0B0F19; color: #F8FAFC; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem; max-width: 1200px; }

.hero-banner {
    background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
    border: 1px solid #334155; border-radius: 14px; padding: 20px 28px; margin-bottom: 20px;
}
.hero-title { font-size: 1.8rem; font-weight: 800; background: linear-gradient(90deg, #38BDF8, #818CF8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; }
.hero-sub { color: #94A3B8; font-size: 0.9rem; margin-top: 4px; }

.news-card {
    background: #111827; border: 1px solid #1F2937; border-radius: 10px;
    padding: 15px 18px; margin-bottom: 12px; transition: 0.2s ease;
}
.news-card:hover { border-color: #38BDF8; transform: translateY(-2px); }
.news-card a { color: #F1F5F9; text-decoration: none; font-weight: 600; font-size: 0.98rem; line-height: 1.4; display: block; }
.news-card a:hover { color: #38BDF8; }
.news-meta { color: #64748B; font-size: 0.78rem; margin-top: 6px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-banner">
    <h1 class="hero-title">PRANESH WIRE</h1>
    <p class="hero-sub">One-Touch Daily Briefings • Current Affairs • Defense • Sports • Markets</p>
</div>
""", unsafe_allow_html=True)

FEEDS = {
    "📰 Current Affairs": "https://www.thehindu.com/news/national/feeder/default.rss",
    "🛡️ Defense": "https://www.livefistdefence.com/feed",
    "🏆 Sports": "https://www.thehindu.com/sport/feeder/default.rss",
    "📈 Stocks & Markets": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"
}

cols = st.columns(2)
for idx, (category, url) in enumerate(FEEDS.items()):
    with cols[idx % 2]:
        st.markdown(f"### {category}")
        feed = feedparser.parse(url)
        if feed.entries:
            for entry in feed.entries[:5]:
                st.markdown(f"""
                <div class="news-card">
                    <a href="{entry.link}" target="_blank">{entry.title}</a>
                    <div class="news-meta">{entry.get('published', 'Latest Update')}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.caption("Feed temporarily unavailable.")
