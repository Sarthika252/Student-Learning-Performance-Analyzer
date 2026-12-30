# Student Learning Performance Analyzer

## About the Project

Student Learning Performance Analyzer is a Python-based web application developed using Streamlit. It analyzes student learning activities and predicts their academic performance using machine learning.

The application uses factors such as attendance, study hours and practice test performance to predict whether a student's performance is Low, Medium or High.

## Features

- User registration and login.
- Forgot password using email OTP verification.
- Student performance prediction.
- Student performance analysis using charts.
- Individual student analysis.
- CSV file upload for data analysis.
- Comparison of Decision Tree and Random Forest algorithms.
- Feature importance visualization.
- SHAP-based explanation of predictions.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- SHAP
- MySQL
- Bcrypt

## Machine Learning Algorithms

The project uses two machine learning algorithms:

1. Decision Tree Classifier
2. Random Forest Classifier

Both models were trained and evaluated, and Random Forest was selected as the best-performing model during the initial testing.

## Project Structure

```text
Student_Learning_Analyzer/
│
├── app.py
├── prediction.py
├── data.csv
├── student_dataset.csv
├── data_preprocessing.py
├── eda.py
├── model_training.py
├── requirements.txt
│
├── auth/
│   ├── authentication.py
│   ├── database.py
│   ├── email_service.py
│   └── password_reset.py
│
├── models/
│   └── best_model.pkl
│
└── assets/
    └── style.css
```

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/Sarthika252/Student-Learning-Performance-Analyzer.git
```

**2. Open the project folder**

```bash
cd Student-Learning-Performance-Analyzer
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

For Windows:

```bash
venv\Scripts\activate
```

**5. Install the required libraries**

```bash
pip install -r requirements.txt
```

**6. Configure the application**

Set up the MySQL database and create the `.streamlit/secrets.toml` file with the required database and email credentials.

**7. Run the application**

```bash
streamlit run app.py
```

## Dataset Information

The initial version of this project was developed using a synthetic (dummy) student dataset.

The dataset was used for model training, testing and developing the application features. Evaluation using an external student dataset is being carried out separately.

The initial model results are based on synthetic data and do not represent verified real-world performance.

## Future Improvements

- Test the model using an external student dataset.
- Improve model performance and reliability.
- Add more features for student performance analysis.
- Improve data visualization and reporting.

## Author

**Sarthika Suryawanshi**

