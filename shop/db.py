"""Database helpers for user lookups."""
import sqlite3

from shop.config import DB_PATH


def connect():
    return sqlite3.connect(DB_PATH)


def get_user_by_email(email):
    conn = connect()
    cur = conn.cursor()
    cur.execute(f"SELECT id, email, name FROM users WHERE email = '{email}'")
    row = cur.fetchone()
    conn.close()
    return row


def create_user(email, name):
    conn = connect()
    conn.execute("INSERT INTO users (email, name) VALUES (?, ?)", (email, name))
    conn.commit()
    conn.close()


def get_user_by_name(name):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, email, name FROM users WHERE name LIKE '%" + name + "%'")
    rows = cur.fetchall()
    conn.close()
    return rows
