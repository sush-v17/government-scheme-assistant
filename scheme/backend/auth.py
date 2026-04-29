from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sqlite3
import bcrypt

router = APIRouter()


# -----------------------------
# DATABASE INIT
# -----------------------------
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# -----------------------------
# MODELS
# -----------------------------
class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


# -----------------------------
# REGISTER
# -----------------------------
@router.post("/register")
def register(user: UserCreate):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email=?", (user.email,))
    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password
    hashed_password = bcrypt.hashpw(
        user.password.encode(), bcrypt.gensalt()
    ).decode()

    # Insert new user
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (user.name, user.email, hashed_password),
    )

    conn.commit()
    conn.close()

    return {"message": "User registered successfully"}


# -----------------------------
# LOGIN
# -----------------------------
@router.post("/login")
def login(user: UserLogin):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email=?",
        (user.email,)
    )
    result = cursor.fetchone()

    conn.close()

    if not result:
        raise HTTPException(status_code=400, detail="User not found")

    stored_password = result[0]

    if not bcrypt.checkpw(
        user.password.encode(),
        stored_password.encode()
    ):
        raise HTTPException(status_code=400, detail="Invalid password")

    # 🔥 Return token (simple version for frontend)
    return {
        "access_token": user.email,
        "token_type": "bearer"
    }