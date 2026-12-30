import pandas as pd
import joblib

# STEP 1: Load the trained model

model = joblib.load("models/best_model.pkl")

print("Student Performance Prediction System")
print("--------------------------------------")
print("Random Forest Model Loaded Successfully!")


# STEP 2: Take student information

attendance = float(input("\nEnter student attendance (%): "))

study_hours = float(input("Enter daily study hours: "))

practice_tests = int(input("Enter number of practice tests: "))


# STEP 3: Validate input values

if not 0 <= attendance <= 100:
    raise ValueError("Attendance must be between 0 and 100.")

if not 0 <= study_hours <= 12:
    raise ValueError("Study hours must be between 0 and 12.")

if not 0 <= practice_tests <= 20:
    raise ValueError("Practice tests must be between 0 and 20.")


# STEP 4: Create input DataFrame

student_data = pd.DataFrame({
    "attendance": [attendance],
    "study_hours": [study_hours],
    "practice_tests": [practice_tests]
})


# STEP 5: Predict student performance

prediction = model.predict(student_data)

predicted_category = prediction[0]


# STEP 6: Calculate model confidence

probabilities = model.predict_proba(student_data)

confidence = max(probabilities[0]) * 100


# STEP 7: Display prediction

print("\n--------------------------------------")
print("STUDENT PERFORMANCE ANALYSIS")
print("--------------------------------------")

print("Attendance:", attendance, "%")
print("Study Hours:", study_hours)
print("Practice Tests:", practice_tests)

print("\nPredicted Performance:", predicted_category)

print("Model Confidence:", round(confidence, 2), "%")

print("--------------------------------------")
print("Prediction Completed Successfully!")