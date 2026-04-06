import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

def probe_multimodal(model_id):
    client = genai.Client(
        vertexai=True,
        project=os.getenv('GOOGLE_CLOUD_PROJECT'),
        location='us-central1'
    )
    
    print(f"--- Probing {model_id} ---")
    try:
        response = client.models.generate_content(
            model=model_id,
            contents='Generate a high-quality 9:16 portrait image of a red luxury car.',
            config=types.GenerateContentConfig(
                response_modalities=['IMAGE'],
            )
        )
        
        # Check if we got an image in the response
        img_count = 0
        for candidate in response.candidates:
            for part in candidate.content.parts:
                if part.inline_data:
                    img_count += 1
        
        if img_count > 0:
            print(f"✅ SUCCESS: {model_id} generated {img_count} images.")
            return True
        else:
            print(f"❌ FAILED: {model_id} returned no image parts.")
            return False
            
    except Exception as e:
        print(f"❌ ERROR with {model_id}: {str(e)}")
        return False

models_to_test = [
    'publishers/google/models/gemini-2.5-flash-image',
    'publishers/google/models/gemini-3.1-flash-image-preview',
    'gemini-2.5-flash-image',
    'gemini-3.1-flash-image-preview'
]

for m in models_to_test:
    if probe_multimodal(m):
        print(f"\nFOUND WORKING MODEL: {m}")
        break
