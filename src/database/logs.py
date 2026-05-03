from datetime import datetime
from .mongo_client import chat_logs
import threading


def _insert_log(data):
    chat_logs.insert_one(data)


def log_chat_to_db(
    session_id,
    user_clean,
    sentiment,
    confidence,
    route,
    response,
    model_info=None,
):
    doc = {
        "session_id": session_id,
        "timestamp": datetime.utcnow(),

        #"user_input_raw": user_raw,
        "user_input_anonymized": user_clean,

        "sentiment": sentiment,
        "confidence": confidence,

        "route": route,
        "response": response,

        "model": model_info or {}
    }

    thread = threading.Thread(target=_insert_log, args=(doc,))
    thread.start()