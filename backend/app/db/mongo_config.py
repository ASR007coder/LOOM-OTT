from motor.motor_asyncio import AsyncIOMotorClient
import datetime
from dotenv import load_dotenv
# I have URL-encoded your special characters (**$#)
import os

load_dotenv()

# 2. Fetch the URL from the environment instead of hard-coding
MONGO_URL = os.getenv("MONGO_URL")

# 3. Initialize the client
if not MONGO_URL:
    raise ValueError("MONGO_URL not found in .env file!")

client = AsyncIOMotorClient(MONGO_URL)
db = client.ott_analytics
events_collection = db.get_collection("user_events")

# 2. LOGGING HELPER
async def log_event(phone: str, event_type: str, details: dict = None):
    """Logs activity to Mongo: 'login', 'play', 'payment', 'registration'"""
    try:
        event = {
            "phone": phone,
            "event_type": event_type,
            "timestamp": datetime.datetime.utcnow(),
            "details": details or {}
        }
        await events_collection.insert_one(event)
        print(f"📊 MongoDB: Successfully logged {event_type} for {phone}")
    except Exception as e:
        print(f"❌ MongoDB Error: {e}")

# This ensures the connection is tested immediately
async def test_mongo():
    try:
        await client.admin.command('ping')
        print("✅ MongoDB Atlas: Connected Successfully!")
    except Exception as e:
        print(f"❌ MongoDB Connection Failed: {e}")