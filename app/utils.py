import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("[ERROR] GROQ_API_KEY not found. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)


def mock_searxng_search(query: str):
    query = query.lower()

    if "crypto" in query:
        return [
            "Bitcoin hits new all-time high amid ETF approvals",
            "Ethereum surges with institutional demand"
        ]

    elif "ai" in query:
        return [
            "OpenAI launches new GPT model",
            "AI startups receive massive funding"
        ]

    elif "finance" in query:
        return [
            "Stock market rallies after policy changes",
            "AI trading algorithms dominate hedge funds"
        ]

    else:
        return [
            "Global economy shows mixed signals",
            "Tech industry continues rapid growth"
        ]