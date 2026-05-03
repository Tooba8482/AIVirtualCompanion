import os
import gradio as gr
import uuid


from src.RAG import setup_qna_system
from src.sentiment_analysis import sentiment_analysis
from src.route_query import route_query
from src.pii.anonymizer import anonymize_text
from src.database.logs import log_chat_to_db
from src.chat_memory.memory import load_memory , build_chat_history , log_message

from langchain_groq import ChatGroq



# FASTEMBED CACHE FIX to prevent conflicts

os.environ["FASTEMBED_CACHE_PATH"] = "C:/fastembed_clean_cache"


# ---------------------------
# system initialization ; setting up RAG chain and defining LLM for normal responses
# ---------------------------

# RAG pipeline
rag_chain = setup_qna_system("RAG.pdf")

# LLM (Groq)
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)



# ---------------------------
# HELPER: extract response safely
# ---------------------------
def extract_response(response):
    if isinstance(response, dict):
        return response.get("result") or response.get("answer") or str(response)

    if hasattr(response, "content"):
        return response.content

    return str(response)



# MAIN CHATBOT

def chatbot_response(user_prompt, session_id):

    # mask PII in user input
    clean_input = anonymize_text(user_prompt)

    #Loading memory from MongoDB
    memory = load_memory(session_id, limit=10)
    chat_history = build_chat_history(memory)

    #print to terminal for tests
    print("MEMORY:", memory)

    # main intelligence layer; evaluate sentiment and route
    sentiment, confidence = sentiment_analysis(clean_input)
    route = route_query(clean_input)

    # context injection in prompt using memory
    prompt_with_context = f"""Conversation history:{chat_history}User message:{clean_input}"""

    #print to terminal for tests
    print("FINAL PROMPT:\n", prompt_with_context)

    # generating responses using route classification
    if route == "rag":
        response = rag_chain.invoke({"query": prompt_with_context})
    else:
        response = llm.invoke(prompt_with_context)

    
    final_response_text = extract_response(response)

    # save anonymized data to memory
    log_message(session_id, "user", clean_input)
    log_message(session_id, "assistant", final_response_text)

    # 6. ASYNC LOGGING TO MONGODB ATLAS
    log_chat_to_db(
        session_id=session_id,
        user_clean=clean_input,
        sentiment=sentiment,
        confidence=float(confidence),
        route=route,
        response=final_response_text,
        model_info={
            "llm": "groq-llama3",
            "rag_source": "RAG.pdf"
        }
    )

    return final_response_text



# GRADIO chat wrapper using sessions

def chat(message, history):


    if not hasattr(chat, "session_id"):
        chat.session_id = str(uuid.uuid4())

    print("SESSION ID:", chat.session_id)

    return chatbot_response(message, chat.session_id)



# launch app
 
if __name__ == "__main__":
    gr.ChatInterface(
        fn=chat,
        title="AI-based virtual companion for anxious teens"
    ).launch()

#-----------------------------------------------------------------#

#working interface 
"""import os
os.environ["FASTEMBED_CACHE_PATH"] = "C:/fastembed_clean_cache"


from src.RAG import setup_qna_system
from src.sentiment_analysis import sentiment_analysis
from src.route_query import route_query

import gradio as gr
from langchain_groq import ChatGroq


# ---------------------------
# INITIALIZE SYSTEMS
# ---------------------------

rag_chain = setup_qna_system("RAG.pdf")


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)


# ---------------------------
# LLM RESPONSE
# ---------------------------

def normal_llm_response(user_input):
    response = llm.invoke(user_input)
    return response.content if hasattr(response, "content") else str(response)


# ---------------------------
# MAIN CHAT LOGIC
# ---------------------------

def chatbot_response(user_input):

    route = route_query(user_input)

    if route == "rag":
        response = rag_chain.invoke({"query": user_input})
    else:
        response = normal_llm_response(user_input)

    if isinstance(response, dict):
        return response.get("result") or response.get("answer") or str(response)

    return str(response)


# ---------------------------
# GRADIO WRAPPER
# ---------------------------

def chat(message, history):
    return chatbot_response(message)


# ---------------------------
# RUN APP
# ---------------------------

if __name__ == "__main__":
    gr.ChatInterface(
        fn=chat,
        title="RAG Chatbot"
    ).launch()"""