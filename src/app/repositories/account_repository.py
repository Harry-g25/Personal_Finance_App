""" This files handles all SQL logic for the users table """
import sqlite3
from app.database.schema import get_connection

#* Insert data to users table 

def insert():
    """ Inserts data into the users table """
    conn = get_connection()
    
    conn.execute(""" INSERT INTO users (
        
        )""")