from src.database.mongo_client import db
from datetime import datetime


memory_collection = db["memory"]


#log current message and associated session id, content and role in collection
def log_message(session_id, content, role):

    memory_collection.insert_one({
        "session_id": session_id,
        "role": role,
        "content": content,
        "timestamp": datetime.utcnow()
    })


#function to fetch list of messages to provide context; limit to 10 to prevent latency
def load_memory(session_id, limit=10):

    messages = memory_collection.find(
        {"session_id": session_id}
    ).sort("timestamp", 1)

    return list(messages)[-limit:]

#
def build_chat_history(memory):
    chat_history = ""

    for msg in memory:
        role = msg["role"]
        content = msg["content"]
        history += f"{role}: {content}\n"

    return chat_history