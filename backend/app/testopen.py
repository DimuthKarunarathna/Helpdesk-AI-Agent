# testopen.py
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://models.inference.ai.azure.com"  # GitHub/Enterprise endpoint
)

try:
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": "Hello, are you working?"}]
    )
    print("✅ Token works! Model responded:")
    print(resp.choices[0].message.content)
except Exception as e:
    print(f"❌ Token test failed: {e}")
