import streamlit as st
import joblib
import numpy as np

model = joblib.load("loan_dt_model.pkl")
feature_names = joblib.load("loan_feature_names.pkl")

st.set_page_config(
    page_title="Loan Approval Prediction",
    layout="centered",
    page_icon="💰"
)

st.title("💰 Loan Approval Prediction (Decision Tree)")
st.markdown("Enter details below to check if the loan will be approved.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=80, value=30)
    income = st.number_input("Annual Income (in ₹)", min_value=0, value=500000)

with col2:
    loan_amount = st.number_input("Loan Amount (in ₹)", min_value=0, value=200000)
    credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=700)

existing_debt = st.number_input("Existing Debt (in ₹)", min_value=0, value=50000)

st.divider()

if st.button("🔍 Predict Loan Approval"):
    
    input_data = np.array([[age, income, loan_amount, credit_score, existing_debt]])

    input_df = {feature_names[i]: input_data[0][i] for i in range(len(feature_names))}
    final_input = np.array(list(input_df.values())).reshape(1, -1)

    prediction = model.predict(final_input)[0]

    if prediction == 1:
        st.success("✅ Loan Approved!")
    else:
        st.error("❌ Loan Not Approved")

