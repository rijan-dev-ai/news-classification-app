import streamlit as st
import pandas as pd
from model import NewsClassifier
from feeds import FeedManager
from subscriptions import SubscriptionManager
from feeds import FeedManager
from preprocessing import raw
import os
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent
MODEL_PATH = APP_DIR.parent / "models" / "news_clf.joblib"
SUB_PATH = APP_DIR.parent / "data" / "subscriptions.json"
FEEDS_YAML = APP_DIR.parent / "data" / "feeds.yaml"


LABEL_DISPLAY = {
    "sci_tech": "Science and Technology",
    "sports": "Sports",
    "entertainment": "Entertainment",
    "business": "Business",
    "world": "World",
    "health": "Health"
}

st.set_page_config(page_title = "News Feed Classifier", layout="wide")

st.title("📰 News/Blog Feeds Aggregation & Classification")
st.caption("Subscribe to RSS feeds, fetch headlines and classify by topic")


subs_manager = SubscriptionManager(SUB_PATH)
feed_manager = FeedManager(FEEDS_YAML)
classifier = NewsClassifier(MODEL_PATH)

with st.sidebar:
    st.header("Subscriptions")
    new_url = st.text_input("Add RSS URL")
    if st.button("Add"):
        subs_manager.add_subs(new_url)
        st.success("Added.")
    if not subs_manager.no_subs:
        rm = st.selectbox("Remove feed:",[""]+subs_manager.load_subs())
        if st.button("Remove") and rm:
            subs_manager.remove_subs(rm)
        st.write("Current feeds:", len(subs_manager.load_subs()))
        st.button("Reload feeds cache")

st.subheader("Fetch & Classify")
col1, col2 = st.columns([1,3])
with col1:
    st.write("Feeds:")
    st.write(subs_manager.load_subs())
    do_fetch = st.button("Fetch latest items")
with col2:
    min_conf = st.slider("Show top N items per feed",10, 100, 40, step = 10)

if do_fetch:
    frames = []
    for url in subs_manager.load_subs():
        try:
            df = feed_manager.fetch_feed(url).head(min_conf)
            frames.append(df)
        except:
            st.warning(f"Failed: {url}")
    
    if frames:
        df = pd.concat(frames, ignore_index=True)
        pred = classifier.predict(raw(df))
        classified = df.copy()["pred_label"] = pred
        st.success(f"Fetched {len(classified)} items.")

        for label in sorted(classified["pred_label"].unqiue()):
            st.markdown(f"### {LABEL_DISPLAY[label]}")
            view = classified[classified["pred_label"]==label].copy()
            view["text"] = view["title"].fillna("") + " — " + view["summary"].fillna("")
            st.dataframe(view.loc[:,["title","source","published","link"]], use_container_width=True)
else:
    st.info("Click 'Fetch latest items' to get and classifiy headlines.")

