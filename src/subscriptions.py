import os, json
from pathlib import Path


class SubscriptionManager:
    def __init__(self, sub_path: Path) -> None:
        self.path = sub_path
        self.subscriptions = []
        
    def load_subs(self) -> list[str]:
        if os.path.exists(self.path):
            with self.path.open("r", encoding="utf-8") as f:
                self.subscriptions = json.load(f)
        return self.subscriptions
    
    def save_subs(self) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(self.subscriptions, f, indent=2)

    def add_subs(self, url: str) -> None:
        if url not in self.subscriptions:
            self.subscriptions.append(url)
            self.save_subs()
    
    def remove_subs(self, url:str) -> None:
        self.subscriptions.remove(url)
        self.save_subs()

    def no_subs(self) -> bool:
        return self.subscriptions == []



