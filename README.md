# Government Scheme Assistant (Karam AI)

##  Overview
This project is an AI-powered web application that helps users find relevant government welfare schemes using natural language queries.

It uses a Retrieval-Augmented Generation (RAG) system to understand user queries and return accurate, structured results.

---

##  Features
- Natural language search for government schemes
- AI-based semantic retrieval (RAG)
- Multi-agent pipeline (query processing + filtering)
- Category-based results (Pregnancy, Girl Child, Transgender, Disabled Women, etc.)
- Clean and modern UI (React)
- Fast API backend (FastAPI)

---

##  Technologies Used
### Backend
- FastAPI
- LangChain
- FAISS (Vector Database)
- HuggingFace Embeddings
- Python

### Frontend
- React.js
- JavaScript
- CSS

---

##  Project Structure
scheme/
│
├── backend/
│ ├── rag.py
│ ├── main.py
│ ├── agents/
│ ├── utils/
│ └── data/
│ └── schemes.csv
│
├── frontend/
│ ├── src/
│ │ ├── pages/
│ │ ├── components/
│ │ ├── layout/
│ │ └── styles/



---

## How It Works
1. User enters a query (e.g., "schemes for disabled women")
2. Query Agent processes the input
3. FAISS retrieves similar scheme data
4. Filter Agent refines results based on category
5. Final structured response is returned to UI

---

## ▶ How to Run

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload