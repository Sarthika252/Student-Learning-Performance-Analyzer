import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from auth.database import get_connection
from auth.email_service import send_reset_otp

from auth.password_reset import (
    generate_otp,
    save_otp,
    verify_otp,
    update_password,
    clear_reset_data
)


from auth.authentication import(
    register_user,
    login_user
)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

if "auth_page" not in st.session_state:
    st.session_state.auth_page = "Login"



def load_css():
    with open("assets/style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Authentication interface

# if not st.session_state.logged_in:

#     st.title("Student Learning Performance Analyzer")

#     auth_choice = st.radio(
#         "Choose an option",
#         ["Login", "Register"],
#         horizontal=True,
#         key="auth_choice"
#     )

#     if auth_choice == "Login":

#         st.subheader("Welcome Back")

#         email = st.text_input("Email Address")
#         password = st.text_input(
#             "Password",
#             type="password"
#         )

#         if st.button("Login", use_container_width=True):

#             success, result = login_user(email, password)

#             if success:
#                 st.session_state.logged_in = True
#                 st.session_state.user = result
#                 st.rerun()
#             else:
#                 st.error(result)

#     else:

#         st.subheader("Create Your Account")

#         full_name = st.text_input("Full Name")
#         email = st.text_input("Email Address")
#         password = st.text_input(
#             "Password",
#             type="password"
#         )
#         confirm_password = st.text_input(
#             "Confirm Password",
#             type="password"
#         )

#         if st.button("Register", use_container_width=True):

#             if not full_name.strip() or not email.strip():
#                 st.warning("Please enter your name and email.")

#             elif len(password) < 8:
#                 st.warning("Password must contain at least 8 characters.")

#             elif password != confirm_password:
#                 st.error("Passwords do not match.")

#             else:
#                 success, message = register_user(
#                     full_name.strip(),
#                     email.strip(),
#                     password
#                 )

#                 if success:
#                     st.success(message)
#                     st.info("Please select Login to access your account.")
#                 else:
#                     st.error(message)

#     st.stop()
if not st.session_state.logged_in:

    st.markdown(
        '<div class="auth-logo">🎓</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-heading">Student Learning Analyzer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-subtitle">Analyze. Understand. Improve.</div>',
        unsafe_allow_html=True
    )

    _, auth_col, _ = st.columns([1, 2, 1])

    with auth_col:

        auth_choice = st.radio(
            "Choose an option",
            ["Login", "Register", "Forgot Password"],
            horizontal=True,
            label_visibility="collapsed"
        )

        if auth_choice == "Login":

            st.subheader("Welcome Back")

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            if st.button("Login", use_container_width=True):

                success, result = login_user(email.strip(), password)

                if success:
                    st.session_state.logged_in = True
                    st.session_state.user = result
                    st.rerun()
                else:
                    st.error(result)

        elif auth_choice == "Forgot Password":

            st.subheader("Reset Your Password")

            if "otp_verified" not in st.session_state:
                st.session_state.otp_verified = False

            if not st.session_state.get("reset_email"):

                email = st.text_input(
                "Registered Email Address",
                placeholder="Enter your registered email"
               )

                if st.button("Send OTP", use_container_width=True):

                   if not email.strip():
                     st.warning("Please enter your registered email.")

                   else:
                      connection=None
                      cursor=None
                    # otp = generate_otp()
                    # success, message = send_reset_otp(email.strip(), otp)
                      try:
                          connection = get_connection()
                          cursor = connection.cursor()

                          cursor.execute(
                              "SELECT email FROM users WHERE email = %s",
                              (email.strip(),)
                          )
                          user= cursor.fetchone()
                          if user:
                                otp = generate_otp()
                                success, message = send_reset_otp(email.strip(), otp)

                                if success:
                                    save_otp(email.strip(), otp)
                                    st.success(message)
                                else:
                                    st.error(message)
                          else:
                                st.error("No account found with this email.")
                      except Exception as e:
                          st.error("Unable to process your request. Please try again later.")
                          st.exception(e)
                      finally:
                          if cursor:
                              cursor.close()
                          if connection and connection.is_connected():
                              connection.close()

            elif not st.session_state.get("otp_verified", False):

                    st.info("A verification code has been sent to your email.")

                    entered_otp = st.text_input(
                        "Enter 6-digit OTP",
                        max_chars=6)

                    if st.button("Verify OTP", use_container_width=True):

                        success, message = verify_otp(st.session_state.reset_email, entered_otp)
                        if success:
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)

                    if st.button("Resend OTP"):
                        clear_reset_data()
                        st.rerun()
            else:

              st.success("Email verified successfully!")

              new_password = st.text_input(
                "New Password",
                 type="password"
              )

              confirm_password = st.text_input(
                "Confirm New Password",
                 type="password"
             )

              if st.button("Update Password", use_container_width=True):

                 if len(new_password) < 8:
                   st.warning("Password must contain at least 8 characters.")

                 elif new_password != confirm_password:
                   st.error("Passwords do not match.")

                 else:
                    success, message = update_password(new_password)

                    if success:
                        st.success(message)
                        st.info("Please go to Login and sign in with your new password.")
                    else:
                       st.error(message)

        else:

            st.subheader("Create Your Account")

            full_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            if st.button("Create Account", use_container_width=True):

                if not full_name.strip() or not email.strip():
                    st.warning("Please fill in all required fields.")

                elif len(password) < 8:
                    st.warning("Password must contain at least 8 characters.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success, message = register_user(
                        full_name.strip(),
                        email.strip(),
                        password
                    )

                    if success:
                        st.success(message)
                        st.info("Please select Login to continue.")
                    else:
                        st.error(message)

    st.stop()

# Authenticated user information

st.sidebar.success(
    f"Welcome, {st.session_state.user['full_name']}!"
)

if st.sidebar.button("Logout", use_container_width=True):

    st.session_state.logged_in = False
    st.session_state.user = None
    st.rerun()

# st.title("Student Learning Analytics")

# st.markdown(
#     f"""
#     Welcome back, **{st.session_state.user['full_name']}**!

#     Monitor student performance, explore learning patterns,
#     and understand predictions using Explainable AI.
#     """
# )

st.divider()
    
# STEP 1: PAGE CONFIGURATION
st.set_page_config(
    page_title="Student Learning Analyzer",
    page_icon="🎓",
    layout="wide"
)
# ==========================================
# CUSTOM DASHBOARD STYLING
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #F5F7FB;
}

h1 {
    color: #17365D;
    font-weight: 700;
}

h2, h3 {
    color: #23476B;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}

.stButton > button {
    background-color: #2463A6;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #174A80;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# STEP 2: LOAD DATA AND MODEL
@st.cache_data
def load_data():
    return pd.read_csv("student_dataset.csv")


@st.cache_resource
def load_model():
    return joblib.load("models/best_model.pkl")


df = load_data()
model = load_model()

# STEP 3: SIDEBAR NAVIGATION
st.sidebar.title("🎓 Student Analyzer")

st.sidebar.write("Navigation")

page = st.sidebar.radio(
    "Select a page:",
    [
        "Home",
        "Student Prediction",
        "Performance Analysis",
        "Individual Student Analysis",
        "Upload Dataset",
        "Feature Importance",
        "SHAP Prediction Explanation",
        "Model Comparison"
    ]
)
#st.write("Selected page:",page)


# STEP 4: HOME PAGE

if page == "Home":

    st.title("🎓 Student Learning Performance Analyzer")

    st.write(
        "Analyze student learning patterns and "
        "predict their academic performance using Machine Learning."
    )

    st.divider()
    #st.title("Dashboard Overview")

    # Display summary metrics

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        len(df)
    )

    col2.metric(
        "Average Marks",
        round(df["marks"].mean(), 2)
    )

    col3.metric(
        "Average Attendance",
        str(round(df["attendance"].mean(), 2)) + "%"
    )

    col4.metric(
        "Average Study Hours",
        round(df["study_hours"].mean(), 2)
    )

    st.divider()

    st.subheader("Student Performance Distribution")

    performance_counts = (
        df["performance"]
        .value_counts()
        .reindex(["Low", "Medium", "High"], fill_value=0)
    )

    col1, col2 = st.columns(2)

    with col1:

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.bar(
            performance_counts.index,
            performance_counts.values
        )

        ax.set_xlabel("Performance Category")
        ax.set_ylabel("Number of Students")
        ax.set_title("Performance Distribution")

        st.pyplot(fig)
        plt.close(fig)

    with col2:

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.pie(
            performance_counts.values,
            labels=performance_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Student Performance Percentage")

        st.pyplot(fig)
        plt.close(fig)

    st.info(
        "Use the sidebar to explore student predictions, "
        "performance analysis and model comparison."
    )

# STEP 5: STUDENT PREDICTION PAGE

elif page == "Student Prediction":

    st.title("Student Performance Prediction")

    st.write(
        "Enter student learning information "
        "to predict the performance category."
    )

    with st.form("student_form"):

        attendance = st.number_input(
            "Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=80.0,
            step=1.0
        )

        study_hours = st.number_input(
            "Daily Study Hours",
            min_value=0.0,
            max_value=12.0,
            value=4.0,
            step=0.5
        )

        practice_tests = st.number_input(
            "Number of Practice Tests",
            min_value=0,
            max_value=20,
            value=6,
            step=1
        )

        submitted = st.form_submit_button(
            "Predict Student Performance"
        )

    if submitted:

        student_data = pd.DataFrame({
            "attendance": [attendance],
            "study_hours": [study_hours],
            "practice_tests": [practice_tests]
        })

        # Predict category

        prediction = model.predict(student_data)[0]

        # Get model probabilities

        probabilities = model.predict_proba(student_data)[0]

        confidence = max(probabilities) * 100

        st.divider()

        st.subheader("Prediction Result")

        if prediction == "High":

            st.success("High Performance")

        elif prediction == "Medium":

            st.warning("Medium Performance")

        else:

            st.error("Low Performance")

        st.metric(
            "Model Confidence",
            f"{confidence:.2f}%"
        )

        st.subheader("Student Information")

        result_col1, result_col2, result_col3 = st.columns(3)

        result_col1.metric("Attendance", f"{attendance}%")
        result_col2.metric("Study Hours", study_hours)
        result_col3.metric("Practice Tests", practice_tests)

        # Display class probabilities

        probability_df = pd.DataFrame({
            "Performance": model.classes_,
            "Probability (%)": probabilities * 100
        }).set_index("Performance")

        st.subheader("Prediction Probability by Category")

        st.bar_chart(probability_df)

        # Basic learning suggestions

        st.subheader("Learning Suggestions")

        if attendance < 75:
            st.write("• Try to improve class attendance.")

        if study_hours < 3:
            st.write("• Try to increase daily study time.")

        if practice_tests < 5:
            st.write("• Practice more mock tests.")

        if (
            attendance >= 75
            and study_hours >= 3
            and practice_tests >= 5
        ):
            st.write(
                "• Maintain your current learning habits "
                "and continue regular practice."
            )

        st.caption(
            "Predictions are based on a model trained using "
            "synthetic sample data. They are not guaranteed "
            "academic outcomes."
        )

# STEP 6: PERFORMANCE ANALYSIS PAGE

elif page == "Performance Analysis":

    st.title("Student Performance Analysis")

    st.write(
        "Explore relationships between student learning "
        "activities and performance."
    )

    st.subheader("Filter Performance Category")

    selected_category = st.selectbox(
        "Select category:",
        ["All", "Low", "Medium", "High"]
    )

    if selected_category == "All":

        filtered_df = df.copy()

    else:

        filtered_df = df[
            df["performance"] == selected_category
        ]

    st.write(
        "Number of selected students:",
        len(filtered_df)
    )

    # Marks vs study hours

    st.subheader("Study Hours vs Marks")

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.scatterplot(
        data=filtered_df,
        x="study_hours",
        y="marks",
        hue="performance",
        ax=ax
    )

    ax.set_title("Study Hours vs Marks")

    st.pyplot(fig)
    plt.close(fig)

    # Attendance by category

    st.subheader("Attendance vs Performance")

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.boxplot(
        data=filtered_df,
        x="performance",
        y="attendance",
        hue="performance",
        order=["Low", "Medium", "High"],
        ax=ax
    )

    ax.set_title("Attendance Distribution")

    st.pyplot(fig)
    plt.close(fig)

    # Average statistics

    st.subheader("Average Student Statistics")

    if not filtered_df.empty:

        summary = (
            filtered_df.groupby("performance")[
                ["marks", "attendance", "study_hours", "practice_tests"]
            ]
            .mean()
            .round(2)
        )

        st.dataframe(summary)

    st.subheader("Student Records")

    st.dataframe(
        filtered_df.head(100),
        width="stretch"
    )

# ==========================================
# INDIVIDUAL STUDENT ANALYSIS PAGE
# ==========================================

elif page == "Individual Student Analysis":

    st.title("Individual Student Analysis")

    st.write(
        "Search for a student and analyze "
        "their individual learning performance."
    )

    st.divider()

    # STEP 1: Select Student ID

    student_ids = sorted(df["student_id"].unique())

    selected_id = st.selectbox(
        "Select Student ID:",
        student_ids
    )

    # STEP 2: Get selected student record

    student = df[
        df["student_id"] == selected_id
    ].iloc[0]

    st.subheader(
        f"Student ID: {selected_id}"
    )

    # STEP 3: Display student information

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Marks",
        round(student["marks"], 2)
    )

    col2.metric(
        "Attendance",
        f"{student['attendance']:.2f}%"
    )

    col3.metric(
        "Study Hours",
        round(student["study_hours"], 2)
    )

    col4.metric(
        "Practice Tests",
        int(student["practice_tests"])
    )

    st.divider()

    # STEP 4: Display actual performance

    st.subheader("Student Performance Category")

    category = student["performance"]

    if category == "High":

        st.success("High Performance")

    elif category == "Medium":

        st.warning("Medium Performance")

    else:

        st.error("Low Performance")

    st.divider()

    # STEP 5: Compare with class average

    st.subheader("Comparison with Class Average")

    average_marks = df["marks"].mean()
    average_attendance = df["attendance"].mean()
    average_study = df["study_hours"].mean()
    average_tests = df["practice_tests"].mean()

    comparison = pd.DataFrame({
        "Metric": [
            "Marks",
            "Attendance",
            "Study Hours",
            "Practice Tests"
        ],

        "Selected Student": [
            student["marks"],
            student["attendance"],
            student["study_hours"],
            student["practice_tests"]
        ],

        "Class Average": [
            average_marks,
            average_attendance,
            average_study,
            average_tests
        ]
    })

    comparison = comparison.set_index("Metric")

    st.dataframe(
        comparison.round(2),
        width="stretch"
    )

    # STEP 6: Display comparison chart

    st.subheader("Student vs Class Average")

    st.bar_chart(comparison)

    st.divider()

    # STEP 7: Learning suggestions

    st.subheader("Personalized Learning Suggestions")

    suggestions = []

    if student["attendance"] < average_attendance:
        suggestions.append(
            "Improve attendance compared with the class average."
        )

    if student["study_hours"] < average_study:
        suggestions.append(
            "Consider increasing daily study hours."
        )

    if student["practice_tests"] < average_tests:
        suggestions.append(
            "Attempt more practice tests."
        )

    if student["marks"] < average_marks:
        suggestions.append(
            "Focus on improving academic performance."
        )

    if suggestions:

        for suggestion in suggestions:
            st.write("•", suggestion)

    else:

        st.success(
            "This student's metrics are at or above "
            "the class averages."
        )

    st.caption(
        "This analysis describes historical synthetic "
        "dataset records. Suggestions are based on "
        "class averages, not proven causes of performance."
    )

# ==========================================
# CSV DATASET UPLOAD PAGE
# ==========================================

elif page == "Upload Dataset":

    st.title("Upload Student Dataset")

    st.write(
        "Upload a CSV file to analyze student "
        "learning performance."
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            uploaded_df = pd.read_csv(uploaded_file)

            st.success("Dataset uploaded successfully!")

            # Required columns

            required_columns = [
                "student_id",
                "marks",
                "attendance",
                "study_hours",
                "practice_tests",
                "performance"
            ]

            missing_columns = [
                col for col in required_columns
                if col not in uploaded_df.columns
            ]

            if missing_columns:

                st.error(
                    "Missing required columns: "
                    + ", ".join(missing_columns)
                )

            elif uploaded_df.empty:

                st.error("The uploaded dataset is empty.")

            else:

                # Convert required fields to numeric

                numeric_columns = [
                    "student_id",
                    "marks",
                    "attendance",
                    "study_hours",
                    "practice_tests"
                ]

                for col in numeric_columns:

                    uploaded_df[col] = pd.to_numeric(
                        uploaded_df[col],
                        errors="coerce"
                    )

                uploaded_df["performance"] = (
                    uploaded_df["performance"]
                    .astype("string")
                    .str.strip()
                    .str.title()
                )

                if uploaded_df[required_columns].isna().any().any():

                    st.error(
                        "Dataset contains missing or invalid values. "
                        "Please clean the data and upload again."
                    )

                elif not uploaded_df["performance"].isin(
                    ["Low", "Medium", "High"]
                ).all():

                    st.error(
                        "Performance must contain only "
                        "Low, Medium or High."
                    )

                elif (
                    not uploaded_df["attendance"].between(0, 100).all()
                    or not uploaded_df["marks"].between(0, 100).all()
                    or not uploaded_df["study_hours"].between(0, 12).all()
                    or not uploaded_df["practice_tests"].between(0, 20).all()
                ):

                    st.error("Some dataset values are outside valid ranges.")

                else:

                    st.subheader("Dataset Summary")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Students",
                        len(uploaded_df)
                    )

                    col2.metric(
                        "Average Marks",
                        round(uploaded_df["marks"].mean(), 2)
                    )

                    col3.metric(
                        "Average Attendance",
                        f"{uploaded_df['attendance'].mean():.2f}%"
                    )

                    st.divider()

                    st.subheader("Uploaded Dataset")

                    st.dataframe(
                        uploaded_df,
                        width="stretch"
                    )

                    st.subheader("Performance Distribution")

                    counts = (
                        uploaded_df["performance"]
                        .value_counts()
                        .reindex(
                            ["Low", "Medium", "High"],
                            fill_value=0
                        )
                    )

                    st.bar_chart(counts)

                    st.subheader("Average Student Statistics")

                    summary = uploaded_df.groupby(
                        "performance"
                    )[
                        [
                            "marks",
                            "attendance",
                            "study_hours",
                            "practice_tests"
                        ]
                    ].mean().round(2)

                    st.dataframe(summary)

                    # Download processed dataset

                    csv_data = uploaded_df.to_csv(index=False)

                    st.download_button(
                        "Download Validated Dataset",
                        data=csv_data,
                        file_name="validated_student_dataset.csv",
                        mime="text/csv"
                    )

        except Exception as e:

            st.error(f"Unable to process CSV file: {e}")

# ==========================================
# FEATURE IMPORTANCE ANALYSIS
# ==========================================

elif page == "Feature Importance":

    st.title("Machine Learning Feature Importance")

    st.write(
        "Understand how different student learning "
        "features contribute to Random Forest predictions."
    )

    st.divider()

    # Get feature importance from trained model

    feature_names = [
        "Attendance",
        "Study Hours",
        "Practice Tests"
    ]

    importance_values = model.feature_importances_

    # Create DataFrame

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance_values
    })

    # Sort values

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    st.subheader("Feature Importance Results")

    st.dataframe(
        importance_df,
        width="stretch"
    )

    # Display chart

    st.subheader("Feature Importance Chart")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    ax.set_xlabel("Importance Score")
    ax.set_ylabel("Student Learning Features")
    ax.set_title("Random Forest Feature Importance")

    ax.invert_yaxis()

    st.pyplot(fig)

    plt.close(fig)

    st.divider()

    # Identify most important feature

    most_important = importance_df.iloc[0]["Feature"]

    st.success(
        f"Most influential feature in this model: {most_important}"
    )

    st.info(
        "Feature importance indicates how much the model "
        "relies on each feature across its decision trees. "
        "It does not establish a causal relationship."
    )


# ==========================================
# FEATURE IMPORTANCE ANALYSIS
# ==========================================

elif page == "Feature Importance":

    st.title("Machine Learning Feature Importance")

    st.write(
        "Understand how different student learning "
        "features contribute to Random Forest predictions."
    )

    st.divider()

    # Get feature importance from trained model

    feature_names = [
        "Attendance",
        "Study Hours",
        "Practice Tests"
    ]

    importance_values = model.feature_importances_

    # Create DataFrame

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance_values
    })

    # Sort values

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    st.subheader("Feature Importance Results")

    st.dataframe(
        importance_df,
        width="stretch"
    )

    # Display chart

    st.subheader("Feature Importance Chart")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    ax.set_xlabel("Importance Score")
    ax.set_ylabel("Student Learning Features")
    ax.set_title("Random Forest Feature Importance")

    ax.invert_yaxis()

    st.pyplot(fig)

    plt.close(fig)

    st.divider()

    # Identify most important feature

    most_important = importance_df.iloc[0]["Feature"]

    st.success(
        f"Most influential feature in this model: {most_important}"
    )

    st.info(
        "Feature importance indicates how much the model "
        "relies on each feature across its decision trees. "
        "It does not establish a causal relationship."
    )

# ==========================================
# SHAP INDIVIDUAL PREDICTION EXPLANATION
# ==========================================

# elif page == "SHAP Prediction Explanation":

#     st.title("SHAP Prediction Explanation")

#     st.write(
#         "Understand how attendance, study hours and "
#         "practice tests influence an individual prediction."
#     )

#     st.divider()

#     # Select a student

#     student_ids = sorted(df["student_id"].unique())

#     selected_id = st.selectbox(
#         "Select Student ID",
#         student_ids,
#         key="shap_student_id"
#     )

#     # Get student information

#     student = df[
#         df["student_id"] == selected_id
#     ].iloc[0]

#     # Prepare model input

#     feature_columns = [
#         "attendance",
#         "study_hours",
#         "practice_tests"
#     ]

#     student_input = pd.DataFrame(
#         [[
#             student["attendance"],
#             student["study_hours"],
#             student["practice_tests"]
#         ]],
#         columns=feature_columns
#     )

#     # Predict performance

#     predicted_class = model.predict(
#         student_input
#     )[0]

#     st.subheader("Student Information")

#     col1, col2, col3 = st.columns(3)

#     col1.metric(
#         "Attendance",
#         f"{student['attendance']:.2f}%"
#     )

#     col2.metric(
#         "Study Hours",
#         f"{student['study_hours']:.2f}"
#     )

#     col3.metric(
#         "Practice Tests",
#         int(student["practice_tests"])
#     )

#     st.success(
#         f"Predicted Performance: {predicted_class}"
#     )

#     st.divider()

#     # SHAP explanation

#     st.subheader("Why did the model make this prediction?")

#     try:

#         import shap

#         explainer = shap.TreeExplainer(model)

#         shap_explanation = explainer(
#             student_input
#         )

#         # Identify predicted class

#         if hasattr(model, "classes_"):
#             class_index = list(model.classes_).index(
#                 predicted_class
#             )
#         else:
#             class_index = 0

#         # Extract SHAP values for predicted class

#         if shap_explanation.values.ndim == 3:

#             shap_values = shap_explanation.values[
#                 0, :, class_index
#             ]

#             base_value = shap_explanation.base_values[
#                 0, class_index
#             ]

#         else:

#             shap_values = shap_explanation.values[0]

#             base_value = shap_explanation.base_values[0]

#         # Create individual SHAP explanation

#         individual_explanation = shap.Explanation(
#             values=shap_values,
#             base_values=base_value,
#             data=student_input.iloc[0].values,
#             feature_names=feature_columns
#         )

#         # Display waterfall chart

#         import matplotlib.pyplot as plt

#         fig, ax = plt.subplots(figsize=(10, 5))

#         shap.plots.waterfall(
#             individual_explanation,
#             show=False
#         )

#         st.pyplot(
#             plt.gcf(),
#             clear_figure=True
#         )

#         plt.close("all")

#         # SHAP Feature Importance Bar Chart

#         st.subheader("Feature Contribution Comparison")

#         fig2, ax2 = plt.subplots(figsize=(8, 4))

#         feature_importance = pd.DataFrame({
#              "Feature": student_input.columns,
#              "SHAP Value": values
#         })

#         feature_importance["Absolute Impact"] = (
#              feature_importance["SHAP Value"].abs()
#         )

#         feature_importance = feature_importance.sort_values(
#            "Absolute Impact",
#            ascending=True
#        )

#         ax2.barh(
#          feature_importance["Feature"],
#          feature_importance["SHAP Value"]
#         )

#         ax2.set_xlabel("SHAP Value")
#         ax2.set_title("Impact of Each Feature")

#         ax2.axvline(0, linestyle="--")

#         st.pyplot(fig2)
#         plt.close(fig2)

#         st.info(
#             "Positive SHAP values push the prediction "
#             "towards the selected class. Negative values "
#             "push it away from that class."
#         )

#     except Exception as e:

#         st.error(
#             f"Unable to generate SHAP explanation: {e}"
#         )

elif page == "SHAP Prediction Explanation":

    st.title("SHAP Prediction Explanation")

    import shap
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    student_id = st.selectbox(
        "Select Student ID",
        df["student_id"].unique()
    )

    student_input = df[
        df["student_id"] == student_id
    ][["attendance", "study_hours", "practice_tests"]]

    prediction = model.predict(student_input)[0]

    st.subheader("Prediction Result")
    st.success(f"Predicted Performance: {prediction}")

    try:
        explainer = shap.TreeExplainer(model)

        shap_values = explainer.shap_values(student_input)

        class_index = list(model.classes_).index(prediction)

        if isinstance(shap_values, list):
            values = shap_values[class_index][0]

        elif len(shap_values.shape) == 3:
            values = shap_values[0, :, class_index]

        else:
            values = shap_values[0]

        base_value = explainer.expected_value

        if np.ndim(base_value) > 0:
            base_value = np.asarray(base_value).reshape(-1)[class_index]

        explanation = shap.Explanation(
            values=values,
            base_values=base_value,
            data=student_input.iloc[0].values,
            feature_names=student_input.columns.tolist()
        )

        # Waterfall Chart
        st.subheader("Why Did the Model Make This Prediction?")

        fig = plt.figure(figsize=(10, 5))
        shap.plots.waterfall(explanation, show=False)
        st.pyplot(fig)
        plt.close(fig)

        # Feature Contribution Bar Chart
        st.subheader("Feature Contribution Comparison")

        feature_importance = pd.DataFrame({
            "Feature": student_input.columns,
            "SHAP Value": values
        })

        feature_importance["Absolute Impact"] = (
            feature_importance["SHAP Value"].abs()
        )

        feature_importance = feature_importance.sort_values(
            "Absolute Impact",
            ascending=True
        )

        fig2, ax2 = plt.subplots(figsize=(8, 4))

        ax2.barh(
            feature_importance["Feature"],
            feature_importance["SHAP Value"]
        )

        ax2.axvline(0, linestyle="--")
        ax2.set_xlabel("SHAP Value")
        ax2.set_title("Impact of Each Feature")

        st.pyplot(fig2)
        plt.close(fig2)

        # Automatic Explanation
        st.subheader("Automatic Explanation")

        strongest_feature = feature_importance.iloc[-1]

        st.write(
            f"The feature with the strongest impact on this "
            f"prediction is **{strongest_feature['Feature']}**."
        )

        st.write(
            "Positive SHAP values push the model output for "
            "the predicted class higher, while negative values "
            "push it lower."
        )

    except Exception as e:
        st.error(f"SHAP explanation error: {e}")

# STEP 7: MODEL COMPARISON PAGE

elif page == "Model Comparison":

    st.title("Machine Learning Model Comparison")

    st.write(
        "Compare the Decision Tree and Random Forest "
        "classification models."
    )

    comparison = pd.read_csv(
        "model_comparison.csv",
        index_col=0
    )

    comparison.index.name = "Model"

    st.subheader("Model Evaluation Results")

    st.dataframe(
        comparison.style.format("{:.4f}"),
        width="stretch"
    )

    st.subheader("Model Performance Chart")

    st.bar_chart(comparison)

    st.subheader("Best Model")

    best_model_name = comparison["F1 Score"].idxmax()

    st.success(
        f"Selected Model: {best_model_name}"
    )

    st.subheader("Confusion Matrix")

    st.image(
        "confusion_matrix.png",
        caption="Confusion Matrix of Selected Model",
        width="stretch"
    )

# STEP 8: FOOTER
st.sidebar.divider()

st.sidebar.caption(
    "Student Learning Performance Analyzer"
)

st.sidebar.caption(
    "Developed using Python, Scikit-learn and Streamlit"
)