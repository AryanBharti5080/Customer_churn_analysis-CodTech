import streamlit as st
import pickle
import pandas as pd
import numpy as np

st.title("📊 Customer Churn Prediction")

st.markdown("""
This application predicts whether a telecom customer is likely to churn based on customer information and subscription details.
""")
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)
with open("model/churn_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("model/scaler.pkl", "rb") as file:
    scaler = pickle.load(file)

with open("model/feature_columns.pkl", "rb") as file:
    feature_columns = pickle.load(file)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

senior = st.selectbox(
    "Senior Citizen",
    [0, 1]
)

partner = st.selectbox(
    "Partner",
    ["Yes", "No"]
)

dependents = st.selectbox(
    "Dependents",
    ["Yes", "No"]
)

tenure = st.slider(
    "Tenure (Months)",
    0,
    72,
    12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    value=1000.0
)

internet_service = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

paperless = st.selectbox(
    "Paperless Billing",
    ["Yes", "No"]
)

payment = st.selectbox(
    "Payment Method",
    [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
)


if st.button("Predict Churn"):
    input_data = dict.fromkeys(feature_columns, 0)
    input_data["SeniorCitizen"] = senior
    input_data["tenure"] = tenure
    input_data["MonthlyCharges"] = monthly_charges
    input_data["TotalCharges"] = total_charges


    if gender == "Male":
        input_data["gender_Male"] = 1

    if partner == "Yes":
        input_data["Partner_Yes"] = 1

    if dependents == "Yes":
        input_data["Dependents_Yes"] = 1

    input_data["PhoneService_Yes"] = 1
    if internet_service == "Fiber optic":
        input_data["InternetService_Fiber optic"] = 1

    elif internet_service == "No":
        input_data["InternetService_No"] = 1

    if contract == "One year":
        input_data["Contract_One year"] = 1

    elif contract == "Two year":
        input_data["Contract_Two year"] = 1

    if paperless == "Yes":
        input_data["PaperlessBilling_Yes"] = 1  

    if payment == "Credit card (automatic)":
        input_data[
            "PaymentMethod_Credit card (automatic)"
        ] = 1

    elif payment == "Electronic check":
        input_data[
            "PaymentMethod_Electronic check"
        ] = 1

    elif payment == "Mailed check":
        input_data[
            "PaymentMethod_Mailed check"
        ] = 1

    # Convert to DataFrame and scale
    input_df = pd.DataFrame([input_data])
    num_cols = [
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    input_df[num_cols] = scaler.transform(
        input_df[num_cols]
    )

    st.write("Input Shape:", input_df.shape)
    st.write(input_df.head())
    # Make prediction
    prediction = model.predict(
        input_df
    )[0]

    probability = model.predict_proba(
        input_df
    )[0][1]

    st.subheader("Prediction Result")
    if prediction == 1:
     st.error("⚠️ Customer is likely to churn")
    else:
     st.success("✅ Customer is likely to stay")

    st.write(f"Prediction: {'Churn' if prediction == 1 else 'No Churn'}")
    st.write(
        f"Churn Probability: {probability:.2%}"
    )
    
