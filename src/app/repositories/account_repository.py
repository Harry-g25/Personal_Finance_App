""" This files handles all SQL logic for the users table """
from app.database.schema import get_connection

def insert_user(username, password, recover_codes):
    """ Inserts data into the users table """
    conn = get_connection()
    
    conn.execute(""" INSERT INTO users (
        username, 
        password, 
        recovery_codes
        ) VALUES(?, ?, ?)
        """,(username, password, recover_codes))
    
    conn.commit()
    conn.close()

def update_password(username, new_password):
    """ Updates user password in users table """
    conn = get_connection()
    
    conn.execute(""" UPDATE users
        SET password = ?
        WHERE username = ?
        """,(new_password, username))

def get_password(username):
    """ Returns a users password """
    conn = get_connection()
    
    try:
        curser = conn.execute(""" SELECT password FROM users
                    WHERE username = ?
                    """, 
                    (username,)
                    )
    
        row = curser.fetchone()
        return row[0] if row else None
    
    finally:
        conn.close()
    