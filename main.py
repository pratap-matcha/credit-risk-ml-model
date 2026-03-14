import streamlit as st
from predictions import predict

# Mobile-friendly config
st.set_page_config(page_title="Credit Risk Modeling", page_icon="🏦", layout="wide")

st.title("🏦 Credit Risk Modeling")
st.caption("Predict borrower default probability and credit risk")

st.divider()

categorical_options = {
    "residence_type": ['Owned', 'Mortgage', 'Rented'],
    "loan_purpose": ['Personal', 'Auto', 'Home', 'Education'],
    "loan_type": ['Unsecured', 'Secured']
}

row1 = st.columns(3)
row2 = st.columns(3)
row3 = st.columns(3)
row4 = st.columns(3)
row5 = st.columns(3)

with row1[0]:
    residence_type = st.selectbox('Residence Type', categorical_options['residence_type'])
with row1[1]:
    loan_purpose = st.selectbox('Loan Purpose', categorical_options['loan_purpose'])
with row1[2]:
    loan_type = st.selectbox('Loan Type', categorical_options['loan_type'])

with row2[0]:
    number_of_open_accounts = st.number_input('Numer Of Open Accounts', min_value=1, max_value=6, step=1)
with row2[1]:
    credit_utilization_ratio = st.number_input('Credit Utilization Ratio', min_value=0, max_value=100)
with row2[2]:
    age = st.number_input('Age', min_value=21, max_value=100, step=1)

with row3[0]:
    processing_fee = st.number_input('Processing Fee', min_value=1120, max_value=1698228)
with row3[1]:
    gst = st.number_input('GST', min_value=10080, max_value=12736710)
with row3[2]:
    net_disbursement = st.number_input('Net Disbursement', min_value=40000, max_value=56607600)

with row4[0]:
    loan_tenure_months = st.number_input('Loan Tenure (Months)', min_value=3, max_value=100)
with row4[1]:
    loan_amount = st.number_input('Loan Amount',min_value=22400, max_value=62164700)
with row4[2]:
    income = st.number_input('Income',min_value=18920, max_value=15598700)

with row5[0]:
    delinquent_months = st.number_input('Delinquent Months', max_value=24, step=1)
with row5[1]:
    total_loan_months = st.number_input('Total Loan Months', min_value=3, max_value=225, step=1)
with row5[2]:
    total_dpd = st.number_input('Total DPD', max_value=200, step=1)

st.divider()

# Create a dictionary for input values
input_dict = {
    'Residence type': residence_type,
    'Loan purpose': loan_purpose,
    'Loan type': loan_type,
    'Number of open accounts': number_of_open_accounts,
    'Credit utilization ratio': credit_utilization_ratio,
    'Age': age,
    'Processing Fee': processing_fee,
    'gst': gst,
    'Net disbursement': net_disbursement,
    'Loan tenure months': loan_tenure_months,
    'Loan amount': loan_amount,
    'Income': income,
    'Delinquent months': delinquent_months,
    'Total loan months': total_loan_months,
    'Total DPD': total_dpd
}

if st.button("🔍 Predict", use_container_width=True):

    prediction, prob, score, risk = predict(input_dict)

    st.subheader("Prediction Result")

    col1, col2, col3 = st.columns(3)

    col1.metric("Credit Score", score)
    col2.metric("Default Probability", f"{prob:.2f}")
    col3.metric("Risk Level", risk)

    st.progress(int(prob * 100))