import pandas as pd
import numpy as np

np.random.seed(42)
n=1000
student_id = np.arange(1, n+1)

attendance = np.random.normal(82, 12, n)
attendance = np.clip(attendance, 40, 100)

study_hours = np.random.normal(4.5, 2, n)
study_hours = np.clip(study_hours, 0, 12)

practice_tests = np.random.poisson(6, n)
practice_tests = np.clip(practice_tests, 0, 20)

noise=np.random.normal(0,8,n)

marks =(
    10
    + 0.35 * attendance
    + 3.2 * study_hours
    + 1.2 * practice_tests 
    + noise)
marks = np.clip(marks, 0, 100)
marks=np.round(marks,2)

performance=[]
for mark in marks:
    if mark < 50:
        performance.append("Low")
    elif mark < 75:
        performance.append("Medium")
    else:
        performance.append("High")

df=pd.DataFrame({
    'student_id': student_id,
    'marks': marks,
    'attendance': np.round(attendance, 2),
    'study_hours': np.round(study_hours, 2),
    'practice_tests': practice_tests,
    'performance': performance
})

df.to_csv("student_dataset.csv", index=False)
print("Student dataset generated successfully!")

print("\nFirst five student records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nPerformance distribution:")
print(df['performance'].value_counts())

print("\nDataset saved as student_dataset.csv")