import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location="us-central1"
)

models = [
    "gemini-3.1-pro-preview",
    "gemini-3.1-pro",
    "gemini-3-pro-preview",
    "gemini-2.5-pro",
    "gemini-1.5-pro-002",
    "gemini-1.5-flash-002"
]

print("--- Model Probe ---")
for m in models:
    try:
        client.models.generate_content(model=m, contents="status check")
        print(f"SUCCESS: {m}")
        # Stop at the first success
        break
    except Exception as e:
        print(f"FAIL: {m}")
