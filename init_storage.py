import os
from dotenv import load_dotenv
from google.cloud import storage

load_dotenv()

def init_bucket():
    client = storage.Client()
    bucket_name = os.getenv('GCS_BUCKET_NAME', 'insta-ai-reels')
    location = os.getenv('GOOGLE_CLOUD_LOCATION', 'us-central1')
    
    print(f"--- Initializing Bucket: {bucket_name} ---")
    try:
        bucket = client.get_bucket(bucket_name)
        print(f"✅ Bucket '{bucket_name}' already exists.")
    except Exception:
        print(f"🚀 Creating bucket '{bucket_name}' in {location}...")
        try:
            bucket = client.create_bucket(bucket_name, location=location)
            print(f"✅ Bucket '{bucket_name}' created successfully.")
        except Exception as e:
            print(f"❌ FAILED to create bucket: {str(e)}")
            print("Please ensure your Service Account has 'Storage Admin' permissions.")

if __name__ == "__main__":
    init_bucket()
