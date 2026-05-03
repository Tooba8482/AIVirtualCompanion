import os
from pymongo import MongoClient

from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["chatbot_db"]

chat_logs = db["chat_logs"]
sessions = db["sessions"]