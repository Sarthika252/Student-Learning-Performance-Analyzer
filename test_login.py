from auth.authentication import login_user

success, result = login_user(
    "test@example.com",
    "Test@12345"
)

if success:
    print("Login successful!")
    print("Welcome:", result["full_name"])
else:
    print(result)