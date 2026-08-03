""" This file initiates the database tables for the application """
import sqlite3
from pathlib import Path

project_root = Path(__file__).resolve().parents[3]
database_path = project_root / "database.db"

def get_connection():
    """ Handles SQLite database connection """
    conn = sqlite3.connect('database.db')
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def delate_database():
    if database_path.is_file():
        database_path.unlink()

def users_table(): 
    """ Creates users table in database.db """
    conn = get_connection()
    
    conn.execute(""" CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY, 
                first_name TEXT, 
                last_name TEXT, 
                username TEXT, 
                password TEXT, 
                created_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )""")
    
    conn.commit()
    conn.close()

def transactions_table(): 
    """ Create transactions table in database.db """
    conn = get_connection()
    
    conn.execute(""" CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL, 
                transaction_date TEXT, 
                transaction_type TEXT, 
                description TEXT, 
                transaction_value INTEGER, 
                account_balance INTEGER, 
                account_name TEXT, 
                account_number TEXT,
                import_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                
                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE
                )""")
    
    conn.commit()
    conn.close()

def create_database():
    users_table()
    transactions_table()


if __name__ == "__main__":
    delate_database()
    users_table()
    transactions_table()