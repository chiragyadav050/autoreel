import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location="us-central1"
)

models = [
    "gemini-3.1-flash-image-preview",
    "gemini-3.1-pro-image-preview",
    "gemini-3-pro-image-preview"
]

print("--- Multimodal Image Probe ---")
for m in models:
    try:
        print(f"Testing {m}...")
        response = client.models.generate_content(
            model=m,
            contents="Generate a single 9:16 high-resolution photorealistic image of a red luxury car. Response should only be the image data.",
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"],
            )
        )
        
        parts = response.candidates[0].content.parts
        img_parts = [p for p in parts if p.inline_data]
        
        if img_parts:
            print(f"SUCCESS: {m} generated {len(img_parts)} images!")
            # Save one for proof
            with open(f"probe_{m.replace('/', '_')}.jpg", "wb") as f:
                f.write(img_parts[0].inline_data.data)
            break
        else:
            print(f"FAIL: {m} returned no image parts. Text was: {response.text}")
            
    except Exception as e:
        print(f"ERROR: {m} failed: {e}")
