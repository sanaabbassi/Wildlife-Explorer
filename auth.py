import sqlite3
import bcrypt


# Create Wildlife Explorer database
def create_database():

    connection = sqlite3.connect("wildlife_users.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password BLOB NOT NULL
        )
    """)

    connection.commit()

    connection.close()


# Register a new user
def signup_user(username, email, password):

    connection = sqlite3.connect("wildlife_users.db")

    cursor = connection.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )

        connection.commit()

        connection.close()

        return True, "Account created successfully!"

    except sqlite3.IntegrityError:

        connection.close()

        return False, "Username or email already exists."


# Login an existing user
def login_user(username, password):

    connection = sqlite3.connect("wildlife_users.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    )

    result = cursor.fetchone()

    connection.close()

    if result:

        stored_password = result[0]

        if bcrypt.checkpw(
            password.encode(),
            stored_password
        ):

            return True, "Login successful!"

        else:

            return False, "Incorrect password."

    else:

        return False, "Username not found."