from pymongo import MongoClient
import os
from dotenv import load_dotenv
import certifi

load_dotenv()
uri = os.getenv("MONGO_URI")

try:
    client = MongoClient(
        uri,
        tls=True,
        tlsCAFile=certifi.where()
    )
    client.admin.command("ping")
    print("✅ Connected to MongoDB!")
except Exception as e:
    print("❌ MongoDB Connection Error:", e)
