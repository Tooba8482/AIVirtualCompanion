#  AI-Powered Virtual Companion Chatbot


An AI-based conversational system incorporating sentiment-based routing and RAG (Retrieval-Augmented Generation) to provide emotional support to teenagers dealing with stress and anxiety while also integrating advice from trusted sources to help users ease their distress. The system follows a modular approach using Python and LangChain packages in addition to FastEmbed and FAISS for vector search and DistilBERT for sentiment analysis. Thus, the solution offers responses that are both safe and informative.

---
Installation:

1. Clone GitHub repo:

```bash
git clone https://github.com/Tooba8482/AIVirtualCompanion.git


2. create virtual environment 

python -m venv venv

Activate environment:

venv\Scripts\activate (Windows)
source venv/bin/activate (Mac/Linux)

3. install dependencies / packages:

pip install -r requirements.txt

4. create environment variables in an .env file in root directory:

.env should contain:

	MONGO_URI=your_mongodb_atlas_connection_string
	GROQ_API_KEY=your_groq_api_key
	HF_TOKEN=your_huggingface_token  

5. Obtain token / keys for required services:

MongoDB Atlas:  https://www.mongodb.com/atlas ( Create cluster and required collections: chat_logs, memory )

Groq API (LLM response)

Get API key: https://console.groq.com

Hugging Face 

Get token: https://huggingface.co/settings/tokens

Update .env file with these tokens. 

6. Run application

In root directory, run:

python app.py


