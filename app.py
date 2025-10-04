import streamlit as st
import pandas as pd
import joblib
st.title('Fraud Detection Model')
model = joblib.load('decision_tree_model.pkl')

st.header('Enter Transaction Details:')

type_mapping = {
    'PAYMENT': 0,
    'CASH_OUT': 1,
    'CASH_IN': 2,
    'TRANSFER': 3,
    'DEBIT': 4
}

type_options = list(type_mapping.keys())
transaction_type = st.selectbox('Transaction Type', type_options)
amount = st.number_input('Amount', min_value=0.0, format="%f")
oldbalanceOrg = st.number_input('Old Balance Sender', min_value=0.0, format="%f")
newbalanceOrig = st.number_input('New Balance Sender', min_value=0.0, format="%f")
oldbalanceDest = st.number_input('Old Balance Receiver', min_value=0.0, format="%f")
newbalanceDest = st.number_input('New Balance Receiver', min_value=0.0, format="%f")

type_encoded = type_mapping[transaction_type]

input_data = pd.DataFrame({
    'type': [type_encoded],
    'amount': [amount],
    'oldbalanceOrg': [oldbalanceOrg],
    'newbalanceOrig': [newbalanceOrig],
    'oldbalanceDest': [oldbalanceDest],
    'newbalanceDest': [newbalanceDest]
})

if st.button('Predict'):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error('Fraudulent Transaction')
    else:
        st.success('Legitimate Transaction')