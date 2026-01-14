import streamlit as st
from utils.inference import predict
import pandas as pd

st.title('Loan Approval Prediction System')

col1,mid,col2 = st.columns(3)

with col1:

    app_income = st.number_input("Applicant Income :",min_value=1000)

    coapp_income = st.number_input("Coapplicant Income :",min_value=1000)

    age = st.number_input("Age :",min_value=20,max_value=100)

    dependents = st.slider('Dependents :',0,10,0)

    credit_sc = st.slider('Credit Score :',300,900,300)

    saving = st.number_input("Savings :",min_value=1000)

with mid :

    exist_loans = st.slider('Existing Loans :',0,10,0)

    dti = st.slider('Debit to Income Ratio :',0.0,1.0,0.2)

    loan_term = st.slider("Loan Term :",0,30,1)
    
    emp_status = st.selectbox("Employment Status :",['Salaried','Contract','Self-employed','Unemployed'])

    collateral = st.number_input("Collateral Value :",min_value=10000)

    loan_amount = st.number_input("Loan Amount :",min_value=1000)

with col2:
    
    purpose = st.selectbox("Loan Purpose",['Car','Business','Home','Personal','Education'])

    property_area = st.selectbox("Property Area :",['Urban','Rural','Semiurban'])

    edu = st.selectbox("Education Level :",['Graduate','Not Graduate'])

    sex = st.selectbox("Gender :",['Male','Female'])

    emp_cat = st.selectbox("Employer Category :",['Private','Government','MNC','Business','Unemployed'])

    married = st.checkbox("Married")

if mid.button('Predict ',width='stretch',type='primary'):
    marital = 'Married' if married else "Single"
    x = pd.DataFrame([{'Applicant_Income':app_income, 'Coapplicant_Income':coapp_income, 'Employment_Status':emp_status, 'Age':age,
       'Marital_Status':marital, 'Dependents':dependents, 'Credit_Score':credit_sc, 'Existing_Loans':exist_loans,
       'DTI_Ratio':dti, 'Savings':saving, 'Collateral_Value':collateral, 'Loan_Amount':loan_amount, 'Loan_Term':loan_term,
       'Loan_Purpose':purpose, 'Property_Area':property_area, 'Education_Level':edu, 'Gender':sex,
       'Employer_Category':emp_cat}])
    prediction = predict(x)
    if prediction:
        st.success("Congratulations, your loan has been approved")
    else:
        st.error("Sorry, your loan has been rejected")
