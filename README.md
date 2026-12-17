# Intelligent Loan Eligibility and Credit Risk Prediction System

A machine learning classification project built for the Tech4Youth Advanced ICT Skills Training Programme (ML/AI Engineering Track) at Roar Hub, University of Nigeria, Nsukka (UNN).

## Overview
This project uses historical loan application records to predict whether a loan applicant is eligible for approval or poses a credit risk. The trained model is deployed in a simple Streamlit web app for real-time checks.

## Dataset
- **File:** `loan_dataset.csv` (381 applicant records, 13 columns)
- **Features:** Gender, Married, Dependents, Education, Self_Employed, ApplicantIncome, CoapplicantIncome, LoanAmount, Loan_Amount_Term, Credit_History, Property_Area, and Loan_Status.

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Run the Streamlit app: `streamlit run loan_app.py`
