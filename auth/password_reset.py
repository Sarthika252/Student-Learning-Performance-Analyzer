import time
import hmac
import hashlib
import bcrypt
import streamlit as st

from datetime import datetime, timedelta
from auth.database import get_connection


def hash_otp(otp):
    pepper = st.secrets["security"]["otp_pepper"]

    return hmac.new(
        pepper.encode(),
        otp.encode(),
        hashlib.sha256
    ).hexdigest()


def generate_otp():
    import secrets
    return str(secrets.randbelow(900000) + 100000)


def save_otp(email, otp):

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        now = datetime.utcnow()
        expiry = now + timedelta(minutes=5)

        cursor.execute(
            """
            INSERT INTO password_reset_otps
            (email, otp_hash, expires_at, attempts,
             last_sent_at, verified_at)
            VALUES (%s, %s, %s, 0, %s, NULL)
            ON DUPLICATE KEY UPDATE
                otp_hash = VALUES(otp_hash),
                expires_at = VALUES(expires_at),
                attempts = 0,
                last_sent_at = VALUES(last_sent_at),
                verified_at = NULL
            """,
            (email, hash_otp(otp), expiry, now)
        )

        connection.commit()

        # Keep only the email in the current browser session.
        st.session_state.reset_email = email

        return True

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def verify_otp(email, entered_otp):

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT otp_hash, expires_at, attempts, verified_at
            FROM password_reset_otps
            WHERE email = %s
            """,
            (email,)
        )

        record = cursor.fetchone()

        if not record:
            return False, "Please request a new OTP."

        if record["verified_at"] is not None:
            return False, "OTP has already been used."

        if datetime.utcnow() > record["expires_at"]:
            return False, "OTP expired. Please request a new one."

        if record["attempts"] >= 5:
            return False, "Too many attempts. Please request a new OTP."

        cursor.execute(
            """
            UPDATE password_reset_otps
            SET attempts = attempts + 1
            WHERE email = %s
            """,
            (email,)
        )

        if not hmac.compare_digest(
            hash_otp(entered_otp.strip()),
            record["otp_hash"]
        ):
            connection.commit()
            return False, "Invalid OTP. Please try again."

        cursor.execute(
            """
            UPDATE password_reset_otps
            SET verified_at = %s
            WHERE email = %s
            """,
            (datetime.utcnow(), email)
        )

        connection.commit()

        st.session_state.otp_verified = True

        return True, "OTP verified successfully!"

    except Exception as e:
        if connection:
            connection.rollback()
        print("OTP verification error:", e)
        return False, "Unable to verify OTP. Please try again."

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def update_password(new_password):

    email = st.session_state.get("reset_email")

    if not email or not st.session_state.get("otp_verified", False):
        return False, "Please verify your OTP first."

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT expires_at, verified_at
            FROM password_reset_otps
            WHERE email = %s
            """,
            (email,)
        )

        record = cursor.fetchone()

        if not record or record["verified_at"] is None:
            return False, "Please verify your OTP first."

        if datetime.utcnow() > record["expires_at"]:
            return False, "OTP expired. Please start again."

        password_hash = bcrypt.hashpw(
            new_password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        cursor.execute(
            """
            UPDATE users
            SET password_hash = %s
            WHERE email = %s
            """,
            (password_hash, email)
        )

        if cursor.rowcount != 1:
            connection.rollback()
            return False, "Unable to update password."

        cursor.execute(
            "DELETE FROM password_reset_otps WHERE email = %s",
            (email,)
        )

        connection.commit()

        clear_reset_data()

        return True, "Password updated successfully!"

    except Exception as e:
        if connection:
            connection.rollback()
        print("Password update error:", e)
        return False, "Unable to update password. Please try again."

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def clear_reset_data():
    st.session_state.pop("reset_email", None)
    st.session_state.pop("otp_verified", None)
    
# import secrets
# import hashlib
# import hmac
# import time
# import bcrypt
# import streamlit as st

# from auth.database import get_connection


# def generate_otp():
#     return str(secrets.randbelow(900000) + 100000)


# def save_otp(email, otp):

#     otp_hash = hashlib.sha256(otp.encode()).hexdigest()

#     st.session_state.reset_email = email
#     st.session_state.reset_otp_hash = otp_hash
#     st.session_state.reset_expiry = time.time() + 300
#     st.session_state.reset_attempts = 0


# def verify_otp(entered_otp):

#     if "reset_otp_hash" not in st.session_state:
#         return False, "Please request an OTP first."

#     if time.time() > st.session_state.reset_expiry:
#         clear_reset_data()
#         return False, "OTP expired. Please request a new one."

#     if st.session_state.reset_attempts >= 5:
#         clear_reset_data()
#         return False, "Too many attempts. Please request a new OTP."

#     st.session_state.reset_attempts += 1

#     entered_hash = hashlib.sha256(
#         entered_otp.strip().encode()
#     ).hexdigest()

#     if hmac.compare_digest(
#         entered_hash,
#         st.session_state.reset_otp_hash
#     ):
#         st.session_state.otp_verified = True
#         return True, "OTP verified successfully!"

#     return False, "Invalid OTP. Please try again."


# def update_password(new_password):

#     if not st.session_state.get("otp_verified", False):
#         return False, "Please verify your OTP first."

#     if time.time() > st.session_state.reset_expiry:
#         clear_reset_data()
#         return False, "OTP expired. Please start again."

#     email = st.session_state.reset_email
#     password_hash = bcrypt.hashpw(
#         new_password.encode("utf-8"),
#         bcrypt.gensalt()
#     ).decode("utf-8")

#     connection = None
#     cursor = None

#     try:
#         connection = get_connection()
#         cursor = connection.cursor()

#         cursor.execute(
#             "UPDATE users SET password_hash = %s WHERE email = %s",
#             (password_hash, email)
#         )

#         if cursor.rowcount != 1:
#             connection.rollback()
#             return False, "Unable to update password."

#         connection.commit()
#         clear_reset_data()

#         return True, "Password updated successfully!"

#     except Exception as e:
#         if connection:
#             connection.rollback()
#         print("Password update error:", e)
#         return False, "Something went wrong. Please try again."

#     finally:
#         if cursor:
#             cursor.close()
#         if connection and connection.is_connected():
#             connection.close()


# def clear_reset_data():

#     for key in [
#         "reset_email",
#         "reset_otp_hash",
#         "reset_expiry",
#         "reset_attempts",
#         "otp_verified"
#     ]:
#         st.session_state.pop(key, None)