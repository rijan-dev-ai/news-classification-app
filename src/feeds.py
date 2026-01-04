import json, feedparser
from pathlib import Path
import yaml
import pandas as pd
import streamlit as st
from pathlib import Path

class FeedManager:
    def __init__(self, path:Path) -> None:
        self.path = Path(path)
        self.feeds = []

    @st.cache_data(show_spinner=False)
    def load_feeds(self):
        if self.path.exists():
            with self.path.open("r") as f:
                self.feeds = yaml.safe_load(f) or []
        return self.feeds
    
    def save_feeds(self):
        with self.path.open("w") as f:
            yaml.safe_dump(self.feeds, f)
            
    def update_feeds(self, name:str, data: dict):
        self.feeds.append(data)
        self.save_feeds()

    @st.cache_data(ttl=300, show_spinner=True)
    def fetch_feed(self, url:str) -> pd.DataFrame:
        parsed = feedparser.parse(url)
        items = []
        for e in parsed.entries[:40]:
            title = getattr(e, "title", "") or ""
            summary = getattr(e, "summary", "") or getattr(e, "description", "") or ""
            link = getattr(e, "link", "")
            published = getattr(e, "published", "") or getattr(e, "updated", "")
            items.append({"source": url, "title": title, "summary": summary, "link": link, "published": published})
        return pd.DataFrame(items)
        
        