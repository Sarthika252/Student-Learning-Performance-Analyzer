import smtplib
import streamlit as st
from email.message import EmailMessage


def send_reset_otp(receiver_email, otp):

    sender_email = st.secrets["email"]["sender"]
    app_password = st.secrets["email"]["app_password"]

    message = EmailMessage()

    message["Subject"] = "Password Reset - Student Learning Analyzer"
    message["From"] = sender_email
    message["To"] = receiver_email

    message.set_content(f"""
Hello,

We received a request to reset your password.

Your OTP verification code is: {otp}

This code is valid for 5 minutes.

If you did not request a password reset, please ignore this email.

Regards,
Student Learning Analyzer Team
""")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.send_message(message)

        return True, "OTP sent successfully!"

    except Exception as e:
        print("Email error:", e)
        return False, "Unable to send OTP. Please try again."