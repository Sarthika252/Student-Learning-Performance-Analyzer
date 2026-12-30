import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('student_dataset.csv')
print("Dataset loaded successfully.")

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nAverage Student Performance Details:")

print("Average Marks:", df['marks'].mean())
print("Average Attendance:", df['attendance'].mean())
print("Average Study Hours:", df['study_hours'].mean())
print("Average Practice Tests:", df['practice_tests'].mean())

print("\nPerformance Category Count:")
print(df['performance'].value_counts())

sns.set_style("whitegrid")

#Chart 1: Performance Category Distribution
plt.figure(figsize=(7, 5))
sns.countplot(
    data=df,
    x='performance',
    hue='performance',
    order=["Low", "Medium", "High"],
    palette="viridis",
    legend=False
) 

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("performance_distribution.png")
plt.show()

#Chart 2: Marks Distribution
plt.figure(figsize=(7, 5))
sns.histplot(
    data=df,
    x='marks',
    bins=10,
    kde=True,
    color='skyblue'
)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("marks_distribution.png")
plt.show()

#Chart 3: Study Hours vs Marks
plt.figure(figsize=(7, 5))
sns.scatterplot(
    data=df,
    x='study_hours',
    y='marks',
    hue='performance',
    s=100
)
plt.title("Study Hours vs Student Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("study_hours_vs_marks.png")
plt.show()

#Chart 4: Attendance vs Performance
plt.figure(figsize=(7, 5))
sns.boxplot(
    data=df,
    x='performance',
    y='attendance',
    order=["Low", "Medium", "High"],
    hue='performance',
    legend=False
)
plt.title("Attendance vs Student Performance")
plt.xlabel("Performance Category")
plt.ylabel("Attendance (%)")
plt.tight_layout()
plt.savefig("attendance_vs_performance.png")
plt.show()

#Chart 5: Correlation Heatmap
plt.figure(figsize=(8, 6))

numeric_data=df[
  ['marks', 'attendance', 'study_hours', 'practice_tests']
]

correlation=numeric_data.corr()

sns.heatmap(
    correlation,
    annot=True, 
    cmap="coolwarm", 
    fmt=".2f"
    )
plt.title("Student Data Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nEDA Completed Successfully!")

