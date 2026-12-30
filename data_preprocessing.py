import pandas as pd
df=pd.read_csv('student_dataset.csv')
print("First five student records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())