#retained working code for RAG; working on it now

import os
#import gradio as gr

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
#from langchain_classic.chains import retrieval_qa
from langchain_classic.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
#from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_groq import ChatGroq
from langchain.chat_models import init_chat_model
#from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


load_dotenv()

store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

def setup_qna_system(file_path):
    #new added line
    text_embeddings = FastEmbedEmbeddings()
    index_path = "faiss_index"

    #new added line
    if os.path.exists(index_path):
        print("Loading existing FAISS index...")
        vector_store = FAISS.load_local(index_path, text_embeddings, allow_dangerous_deserialization=True)

    else:
        doc_loader = PyPDFLoader(file_path)
        docs = doc_loader.load_and_split()

        text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
        chunks = text_splitter.split_documents(docs)

        #text_embeddings = OpenAIEmbeddings()
        text_embeddings = FastEmbedEmbeddings()
        vector_store = FAISS.from_documents(chunks, text_embeddings)

        #new added line
        vector_store.save_local(index_path)

    #performance tuning; k set b/w 4 and 6 for optimum performance and response
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})
    #llm = ChatOpenAI(temperature=0, model_name ='gpt-4o')
    llm = ChatGroq(model = "llama-3.1-8b-instant")
    

    QA_chain = RetrievalQA.from_chain_type(llm, retriever = retriever)

    return QA_chain


