import pandas as pd
import matplotlib.pyplot as plt
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

from sklearn.base import clone


# STEP 1: Load dataset

df = pd.read_csv("student_dataset.csv")

print("Dataset loaded successfully!")


# STEP 2: Select input features and target

X = df[["attendance", "study_hours", "practice_tests"]]

y = df["performance"]


# STEP 3: Split dataset into training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# STEP 4: Create machine learning models

models = {
    "Decision Tree": DecisionTreeClassifier(
        max_depth=5,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=5,
        random_state=42
    )
}


# STEP 5: Train and evaluate both models

results = {}
trained_models = {}

for name, model in models.items():

    print("\n==============================")
    print(name)
    print("==============================")

    # Train model
    model.fit(X_train, y_train)

    # Predict test data
    y_pred = model.predict(X_test)

    # Calculate evaluation metrics
    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test, y_pred, average="weighted", zero_division=0
    )

    recall = recall_score(
        y_test, y_pred, average="weighted", zero_division=0
    )

    f1 = f1_score(
        y_test, y_pred, average="weighted", zero_division=0
    )

    # Store results
    results[name] = {
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    }

    trained_models[name] = model

    # Display results
    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))

    print("\nClassification Report:")
    print(classification_report(
        y_test, y_pred, zero_division=0
    ))


# STEP 6: Compare model performance

results_df = pd.DataFrame(results).T

print("\nMODEL COMPARISON")
print(results_df)

results_df.to_csv("model_comparison.csv")


# STEP 7: Select best model using weighted F1-score

best_model_name = results_df["F1 Score"].idxmax()

best_model = trained_models[best_model_name]

print("\nBest Model:", best_model_name)


# STEP 8: Display confusion matrix

y_best_pred = best_model.predict(X_test)

ConfusionMatrixDisplay.from_predictions(
    y_test,
    y_best_pred,
    labels=["Low", "Medium", "High"],
    cmap="Blues"
)

plt.title(best_model_name + " - Confusion Matrix")
plt.tight_layout()
plt.savefig("confusion_matrix.png")
plt.show()


# STEP 9: Retrain selected model on all records

final_model = clone(best_model)
final_model.fit(X, y)


# STEP 10: Save trained model

os.makedirs("models", exist_ok=True)

joblib.dump(final_model, "models/best_model.pkl")

print("\nBest model saved successfully!")

print("\nMachine Learning Training Completed!")