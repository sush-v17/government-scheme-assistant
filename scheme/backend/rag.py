import sqlite3
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from agents.query_agent import process_query
from agents.filter_agent import filter_results
from utils.guardrails import apply_guardrails
from utils.logger import log


def load_data():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name, eligibility, benefits, documents, category FROM schemes")
    rows = cursor.fetchall()

    conn.close()

    texts = [
        f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]}"
        for r in rows
    ]

    return texts


# 🔥 Build vector DB dynamically
def build_db():
    texts = load_data()
    embeddings = HuggingFaceEmbeddings()
    return FAISS.from_texts(texts, embeddings)


db = build_db()


def ask_rag(query):
    log("Received query")

    processed_query = process_query(query)

    docs = db.similarity_search(processed_query, k=5)

    filtered_docs = filter_results(docs, query)

    results = []

    for d in filtered_docs:
        parts = d.page_content.split("|")

        results.append(f"""Scheme Name: {parts[0].strip()}
Eligibility: {parts[1].strip()}
Benefits: {parts[2].strip()}
""")

    response = "\n\n".join(results)

    return apply_guardrails(response)