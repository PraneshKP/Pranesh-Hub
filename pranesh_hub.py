import streamlit as st
import feedparser

st.set_page_config(page_title="Pranesh Hub", layout="wide")

# Simple Password Lock ("Pranesh Subscription")
pwd = st.sidebar.text_input("Pranesh Access Key", type="password")
if pwd != "pranesh123":
    st.warning("Enter your private access key in the sidebar.")
    st.stop()

st.title("⚡ Pranesh Daily Command Center")

FEEDS = {
    "📰 Current Affairs": "https://www.indiatoday.in/rss/1206578",
    "🛡️ Defense": "https://www.livefistdefence.com/feed",
    "🏏 Sports": "https://www.espncricinfo.com/rss/content/story/feeds/0.xml",
    "📈 Stocks & Markets": "https://www.moneycontrol.com/rss/MCtopnews.xml"
}

tabs = st.tabs(list(FEEDS.keys()))

for tab, (category, url) in zip(tabs, FEEDS.items()):
    with tab:
        feed = feedparser.parse(url)
        for entry in feed.entries[:8]:
            st.markdown(f"#### [{entry.title}]({entry.link})")
            st.caption(entry.get("published", ""))
            st.divider()
