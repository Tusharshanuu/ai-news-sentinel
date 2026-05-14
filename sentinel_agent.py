import os
import feedparser
import time
from openai import OpenAI
from dotenv import load_dotenv

# 1. Sabse pehle environment variables load karo
load_dotenv()

# 2. OpenAI client initialize karo
# Ye check karega ki .env file mein 'OPENAI_API_KEY' maujood hai
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class AINewsSentinel:
    def __init__(self):
        self.feed_url = "https://techcrunch.com/category/artificial-intelligence/feed/"
        self.seen_titles = set()

    def scanner_tool(self):
        print("\n[Log] TechCrunch se latest news fetch ho rahi hai...")
        feed = feedparser.parse(self.feed_url)
        return [entry.title for entry in feed.entries[:10]]

    # --- AB YAHAN AI BRAIN WALA FILTER AAYEGA ---
    def filter_agent(self, headlines):
        print(f"[Log] GPT-4o-mini scan kar raha hai {len(headlines)} headlines...")
        
        prompt = (
            "You are an expert AI Engineer. Out of the following headlines, "
            "pick ONLY those that are strictly about AI breakthroughs, LLMs, "
            "or significant tech updates. Return the selected titles separated by newlines. "
            "If none are relevant, return nothing.\n\n" + "\n".join(headlines)
        )

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            ai_news = response.choices[0].message.content.split('\n')
            return [n.strip() for n in ai_news if n.strip()]
        except Exception as e:
            print(f"[Error] AI Agent fail ho gaya: {e}")
            return []

    def messenger_tool(self, filtered_news):
        if not filtered_news:
            print("[Log] Koi nayi AI news nahi mili.")
            return

        print(f"\n🚀 --- [AI UPDATES FOUND] ---")
        for i, news in enumerate(filtered_news, 1):
            print(f"{i}. {news}")
        print("------------------------------\n")

    def run_agent_loop(self):
        print("--- AI News Sentinel Active ---")
        # Abhi ke liye 1 bar chalate hain testing ke liye
        raw_data = self.scanner_tool()
        important_news = self.filter_agent(raw_data)
        self.messenger_tool(important_news)
        print("--- Mission Accomplished ---")

if __name__ == "__main__":
    sentinel = AINewsSentinel()
    sentinel.run_agent_loop()