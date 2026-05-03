#retained working code for RAG;

import os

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
load_dotenv()

def setup_qna_system(file_path):
    doc_loader = PyPDFLoader(file_path)
    docs = doc_loader.load_and_split()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
    chunks = text_splitter.split_documents(docs)

    #text_embeddings = OpenAIEmbeddings()
    text_embeddings = FastEmbedEmbeddings()
    vector_store = FAISS.from_documents(chunks, text_embeddings)


    retriever = vector_store.as_retriever()
    #llm = ChatOpenAI(temperature=0, model_name ='gpt-4o')
    llm = ChatGroq(model = "llama-3.1-8b-instant")
    

    QA_chain = RetrievalQA.from_chain_type(llm, retriever = retriever)

    return QA_chain

if __name__ == '__main__':
    pdfs = ['attention.pdf', 'APA1.pdf']
    #qa_chain = setup_qna_system(pdfs)
    #qa_chain = setup_qna_system('attention.pdf')
    #qa_chain = setup_qna_system('activity-mindful-walking.pdf')
    qa_chain = setup_qna_system('RAG.pdf')

    while True:
        question = input('\nAsk a question:')
        if question.lower() == 'exit':
            break

        answer = qa_chain.invoke(question)
        print('Answer: ')
        print(answer['result'])