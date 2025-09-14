#  Productivity Assistant – FastAPI Chat Backend

A lightweight, stateless productivity assistant built with FastAPI and Azure OpenAI. This backend maintains a conversational flow with users, responding to queries in a helpful and professional tone. The assistant continues the conversation until the user politely ends it.

---

##  Project Description

This project provides a backend API for a productivity-focused chatbot. It uses Azure OpenAI to generate responses based on user input and maintains a natural, ongoing conversation. The assistant does not store history or use a database, making it ideal for lightweight deployments and frontend integrations.

---

##  Prerequisites

- Python 3.10+
- Azure OpenAI resource with:
  - GPT-4 or GPT-3.5 deployment
- `.env` file with your Azure credentials

---

##  Setup Instructions

### 1. Clone the repository

### 2. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Create .env file
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_VERSION=your-api-version
AZURE_OPENAI_CHAT_MODEL=your-gpt-deployment-name

### 5. Run the server
uvicorn app.main:app --reload
Visit Swagger UI at: http://localhost:8000/docs

### 6. Features
Stateless chat assistant with Azure OpenAI

Friendly, professional tone in responses

Graceful conversation closure via "end chat" or similar

Modular codebase with clean separation of concerns

Easy to extend with session tracking or frontend integration

### 7. Project Structure
productivity-assistant/
├── app/
│   ├── main.py                 
│   ├── routers/
│   │   └── assistant.py         
│   ├── services/
│   │   └── chat_engine.py       
│   ├── models/
│   │   └── chat_response.py     
│   └── utils/
│       └── env_loader.py        
├── requirements.txt             
├── .env                         
├── .gitignore                  
