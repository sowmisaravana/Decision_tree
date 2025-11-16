# 📘 Loan Approval Prediction – Decision Tree Classifier
# 🚀 Machine Learning Project with Streamlit Web App

This project is a complete Loan Approval Prediction System built using Decision Tree Classifier and deployed with an interactive Streamlit UI.
Users can enter loan-related details such as income, credit score, debt, and more — and the model predicts whether the loan will be Approved or Not Approved.

# 📂 Project Structure
│── loan_dataset.csv  
│── model_build.ipynb  
│── loan_dt_model.pkl  
│── loan_feature_names.pkl  
│── app.py  
│── README.md

# 🧠 Machine Learning Model

A Decision Tree Classifier is trained using the following features:

Age

Annual Income

Loan Amount

Credit Score

Existing Debt

The target variable is:

LoanApproved (1 = Approved, 0 = Not Approved)

The model was trained with hyperparameter tuning:

DecisionTreeClassifier(
    criterion="gini",
    max_depth=4,
    min_samples_split=4,
    min_samples_leaf=2,
    random_state=42
)


Model & feature names were saved using:

joblib.dump(model, "loan_dt_model.pkl")
joblib.dump(feature_names, "loan_feature_names.pkl")

# 🎯 Features of the Project
# ✔ Clean and Modern Streamlit UI

Structured input form

Clear predictions

User-friendly layout

Works in any browser

# ✔ Fast & Lightweight ML Model

Decision Tree for transparency

Easy to interpret

No complex dependencies

# ✔ Easy Deployment

Works locally with:

streamlit run app.py

# 🖥️ Streamlit Application Preview

The UI contains:

Title & description

Input fields for all required loan attributes

Predict button

Output with success/error message

Automatic matching of input order to training data

# 🧪 How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Run Streamlit App
streamlit run app.py

# 🛠 Technologies Used

Python

Pandas

Scikit-Learn

Matplotlib

Joblib

Streamlit

# 📈 Model Evaluation

The model was evaluated using:

Accuracy Score

Classification Report

Visualized Decision Tree

Feature Importance Graph
# screenshort 
<img width="725" height="662" alt="Screenshot 2025-11-17 002847" src="https://github.com/user-attachments/assets/563d8f27-fa61-4af2-8254-6ae193e9d83f" />


# 🤝 Contribution

Feel free to fork the repo, open issues, or submit pull requests!
