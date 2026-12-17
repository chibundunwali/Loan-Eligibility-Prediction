import streamlit as st
import pandas as pd
import joblib

model = joblib.load("loan_model.pkl")
scaler = joblib.load("loan_scaler.pkl")
model_columns = joblib.load("loan_columns.pkl")

st.title("Loan Eligibility Prediction System")
st.write("Enter applicant details below to predict loan approval.")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    married = st.selectbox("Married", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["No", "Yes"])

with col2:
    applicant_income = st.number_input("Applicant Income", min_value=0, value=3500)
    coapplicant_income = st.number_input("Coapplicant Income", min_value=0, value=1500)
    loan_amount = st.number_input("Loan Amount (in thousands)", min_value=1, value=120)
    loan_term = st.selectbox("Loan Amount Term (months)", [360, 180, 240, 120, 480, 84, 60, 36, 12])
    credit_history = st.selectbox("Credit History (1 = Good, 0 = Bad)", [1.0, 0.0])
    property_area = st.selectbox("Property Area", ["Semiurban", "Urban", "Rural"])

if st.button("Predict Loan Status"):
    total_income = applicant_income + coapplicant_income
    dep_val = 3 if dependents == "3+" else int(dependents)

    input_data = {
        "Gender": 1 if gender == "Male" else 0,
        "Married": 1 if married == "Yes" else 0,
        "Dependents": dep_val,
        "Education": 1 if education == "Graduate" else 0,
        "Self_Employed": 1 if self_employed == "Yes" else 0,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Total_Income": total_income,
        "Property_Area_Semiurban": 1 if property_area == "Semiurban" else 0,
        "Property_Area_Urban": 1 if property_area == "Urban" else 0
    }

    input_df = pd.DataFrame([input_data])[model_columns]
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]

    if prediction == 1:
        st.success("Loan Approved (Eligible)")
    else:
        st.error("Loan Rejected (High Credit Risk)")
