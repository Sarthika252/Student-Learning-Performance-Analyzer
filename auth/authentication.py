import bcrypt
from auth.database import get_connection


def register_user(full_name, email, password):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Check whether email already exists
        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        if cursor.fetchone():
            return False, "Email already registered!"

        # Hash password
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Insert new user
        cursor.execute(
            """
            INSERT INTO users (full_name, email, password_hash)
            VALUES (%s, %s, %s)
            """,
            (full_name, email, password_hash)
        )

        connection.commit()

        return True, "Registration successful!"

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()

def login_user(email, password):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT user_id, full_name, email, password_hash, role
            FROM users
            WHERE email = %s
            """,
            (email,)
        )

        user = cursor.fetchone()

        if user is None:
            return False, "Email not registered!"

        # Verify password
        password_hash = user["password_hash"].encode("utf-8")

        if bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash
        ):
            user.pop("password_hash")

            return True, user

        return False, "Incorrect password!"

    except Exception as e:
        return False, str(e)

    finally:
        cursor.close()
        connection.close()