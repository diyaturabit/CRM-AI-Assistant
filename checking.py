# import os
# from google.generativeai import genai
from dotenv import load_dotenv

load_dotenv()
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# genai.configure(api_key=GEMINI_API_KEY)

# List models you can access
# models = genai.list_models()
# for m in models:
#     print(m)

import os
import google.generativeai as genai

# Load API key from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

# Configure the client
genai.configure(api_key=GEMINI_API_KEY)

# List all models
models = genai.list_models()  # returns a generator of Model objects

for model in models:
    print(model.name, "-", getattr(model, "type", "unknown"))


import asyncio
from connections.redis_connection import redis_client

async def test():
    await redis_client.set("test", "hello")
    print(await redis_client.get("test"))

asyncio.run(test())
