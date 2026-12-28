"""
Lesson: Your First OpenAI-SDK Call (using Gemini API Key)
==========================================================
Google's OpenAI-compatible endpoint supports /chat/completions
(it does not support OpenAI's /responses endpoint).
"""
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# ──────────────────────────────────────────────
# Simple single-prompt call
# ──────────────────────────────────────────────
response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[{"role": "user", "content": "Explain what an AI agent is in one paragraph."}],
)

print("=" * 60)
print("RESPONSE:")
print("=" * 60)
print(response.choices[0].message.content)
print()

# ──────────────────────────────────────────────
# Call with system instructions
# ──────────────────────────────────────────────
response2 = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role": "system", "content": "You are a helpful teacher who explains things simply."},
        {"role": "user", "content": "What is the difference between an agent and a chatbot?"},
    ],
)

print("=" * 60)
print("RESPONSE WITH INSTRUCTIONS:")
print("=" * 60)
print(response2.choices[0].message.content)
