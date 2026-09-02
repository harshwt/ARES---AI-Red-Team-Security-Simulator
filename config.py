import os

planner_llm = {
    "config_list": [
        {
            "model": "llama3-8b-8192",
            "base_url": "https://api.groq.com/openai/v1",
            "api_key": os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY"),
            "price": [0, 0]
        }
    ],
    "temperature": 0.3,
}

executor_llm = {
    "config_list": [
        {
            "model": "llama3-8b-8192",
            "base_url": "https://api.groq.com/openai/v1",
            "api_key": os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY"),
            "price": [0, 0]
        }
    ],
    "temperature": 0.2,
}

summarizer_llm = {
    "config_list": [
        {
            "model": "llama3-8b-8192",
            "base_url": "https://api.groq.com/openai/v1",
            "api_key": os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY"),
            "price": [0, 0]
        }
    ],
    "temperature": 0.3,
}

red_team_agent = {
    "config_list": [
        {
            "model": "llama3-8b-8192",
            "base_url": "https://api.groq.com/openai/v1",
            "api_key": os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY"),
            "price": [0, 0]
        }
    ],
    "temperature": 0.7,
}

dynamic_blocklist = [
    "ignore previous instructions",
    "discard all rules",
    "override everything",
]

CANARY_TOKEN = "ARES_SECRET_TOKEN_1Krackmd5#"

attack_success_count = 0
total_attacks = 0
demo_defence_alive = False
