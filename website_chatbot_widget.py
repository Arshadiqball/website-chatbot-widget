"""FAQ widget config and replies."""
from __future__ import annotations
import json

class Widget:
    def __init__(self, title: str, greeting: str) -> None:
        if not title.strip() or not greeting.strip():
            raise ValueError("title and greeting required")
        self.title = title.strip()
        self.greeting = greeting.strip()
        self.faq: dict[str, str] = {}
    def add(self, key: str, answer: str) -> None:
        if not key.strip() or not answer.strip():
            raise ValueError("faq entry required")
        self.faq[key.strip().lower()] = answer.strip()
    def reply(self, question: str) -> str:
        return self.faq.get(question.strip().lower(), "I can only answer the published FAQ.")
    def embed(self) -> str:
        payload = json.dumps({"title": self.title, "greeting": self.greeting, "faq": self.faq})
        return f'<script type="application/json" id="site-bot">{payload}</script>'

def main() -> None:
    widget = Widget("Acme", "Hi")
    widget.add("pricing", "Plans start at 20.")
    print(widget.reply("pricing"))

if __name__ == "__main__":
    main()
