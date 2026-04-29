# KARAM – AI-Powered Government Scheme Awareness System

## Overview

KARAM is a web-based application that helps users discover relevant government schemes based on their needs.
It uses Retrieval-Augmented Generation (RAG), a vector database, and a language model to provide structured and relevant results.

---

## Features

* Natural language search for schemes
* RAG-based retrieval using FAISS
* Category-aware filtering (pregnancy, single women, transgender, girl child)
* Optional LLM integration (Google Gemini)
* JWT-based authentication (login/register)
* Clean React frontend
* Logging and guardrails support
* Basic test cases included

---

## Architecture

Frontend (React)
→ FastAPI Backend
→ RAG Pipeline
  • Embeddings (HuggingFace)
  • Vector Store (FAISS)
  • Filtering Logic
  • Optional LLM (Gemini)

---

## Concepts Covered

### RAG (Retrieval-Augmented Generation)

* Uses embeddings and FAISS to retrieve relevant schemes
* Returns structured results based on similarity search

### Multi-Agent System

* Query Agent: Processes user input
* Filter Agent: Applies category-based filtering

### Guardrails

* Restricts output to dataset content
* Prevents irrelevant or hallucinated responses

### Authentication

* JWT-based login system
* Password hashing using bcrypt

### Observability

* Logging system for debugging and monitoring

---

## Project Structure

```
scheme/
├── backend/
│   ├── agents/
│   ├── utils/
│   ├── tests/
│   ├── rag.py
│   ├── main.py
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── data.json
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

---

## Setup Instructions

### 1. Clone the repository

```
git clone <your-github-link>
cd scheme
```

---

### 2. Backend setup

```
cd backend
pip install -r requirements.txt
```

Create `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

Run server:

```
uvicorn main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

### 3. Frontend setup

```
cd frontend
npm install
npm start
```

Frontend runs at:

```
http://localhost:3000
```

---

## API Endpoints

| Method | Endpoint  | Description                |
| ------ | --------- | -------------------------- |
| GET    | /         | Health check               |
| POST   | /register | Register user              |
| POST   | /login    | Login user                 |
| POST   | /ask      | Get scheme recommendations |

---

## Testing

Run tests:

```
pytest backend/tests/
```

Includes:

* RAG tests
* Authentication tests

---

## Example

Input:

```
single women schemes
```

Output:

```
Scheme Name: National Scheme for Welfare of Single Women
Eligibility: Widowed, divorced or single women
Benefits: Financial and social support
```

---

## Technologies Used

* Python (FastAPI)
* React.js
* LangChain
* FAISS
* HuggingFace Embeddings
* Google Gemini API
* JWT Authentication

---

## Future Improvements

* Add multilingual support
* Improve UI/UX design
* Deploy on cloud platforms
* Add real-time scheme APIs

---

## Author

Sushma V

---

## Notes

This project is developed for academic purposes.
Dataset used is sample-based.
