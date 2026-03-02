import mariadb
import sys


# 1. Connection Helper
def get_connection():
    try:
        return mariadb.connect(
            user="LocalReader",
            password="Tamer@2006",
            host="192.168.1.60",
            port=3306,
            database="KnowYourNames"
        )
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB: {e}")
        sys.exit(1)

def log_user_vote(user_id, name_str, wiki_links, array_index, is_known):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # 1. Look up the name to get its ID
        cursor.execute("SELECT id FROM names WHERE name = ?", (name_str,))
        result = cursor.fetchone()

        if result:
            name_id = result[0]
        else:
            # 2. If it's not in the DB yet, insert it and grab the new ID
            cursor.execute(
                "INSERT INTO names (name, wiki_links, array_index) VALUES (?, ?, ?)", 
                (name_str, wiki_links, array_index)
            )
            name_id = cursor.lastrowid

        # 3. Save the yes/no response 
        cursor.execute("""
            REPLACE INTO user_responses (user_id, name_id, is_known) 
            VALUES (?, ?, ?)
        """, (user_id, name_id, is_known))
        
        conn.commit()
        
    except mariadb.Error as e:
        print(f"Database error: {e}")
    finally:
        conn.close()
import bcrypt
import mariadb

# 1. Check if a username is available
def is_username_free(username):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    
    conn.close()
    print(result)
    # Returns True if the user doesn't exist, False if they do
    return result is None 


def create_user(username, plain_password):
   
    salt = bcrypt.gensalt()
    hashed_pw = bcrypt.hashpw(plain_password.encode('utf-8'), salt)
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)", 
            (username, hashed_pw.decode('utf-8'))
        )
        conn.commit()
        return cursor.lastrowid # Returns the new user's ID
        
    except mariadb.Error as e:
        print(f"Database error: {e}")
        return None
        
    finally:
        conn.close()


def login_user_sql(username, plain_password):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    conn.close()
    
    # If the username doesn't exist
    if result is None:
        return False
        
    user_id = result[0]
    stored_hash = result[1]
    
    # Check if the provided password matches the hash
    if bcrypt.checkpw(plain_password.encode('utf-8'), stored_hash.encode('utf-8')):
        return user_id
    else:
        return False # Wrong password
def get_username_by_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT username FROM users WHERE id = ?", (user_id,))
        result = cursor.fetchone()
        
        if result:
            return result[0] # Returns just the string (e.g., "Alice")
        return None # Returns None if the ID doesn't exist
        
    except mariadb.Error as e:
        print(f"Database error: {e}")
        return None
    finally:
        conn.close()
