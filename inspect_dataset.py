import pandas as pd
file_path="dataset/Students_Grading_Dataset.csv"

df= pd.read_csv(file_path)

print("\n====== Dataset Information ======\n")
print("\n1. Dataset Shape:")
print(df.shape)

print("\n2.Column Names:")
for col in df.columns:
    print(f" - {col}")
print("\n3. Data Types:")
print(df.dtypes)
print("\n4. First 5 Rows:")
print(df.head())
print("\n5. Missing Values:")
print(df.isnull().sum())
print("\n6. Duplicate Records:")
print(df.duplicated().sum())
print("\n7. Statistical Summary:")
print(df.describe(include='all'))