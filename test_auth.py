from auth.authentication import register_user

success, message = register_user(
    "Test User",
    "test@example.com",
    "Test@12345"
)

print(message)