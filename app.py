
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("aquaguard_model.pkl")
scaler = joblib.load("aquaguard_scaler.pkl")
features = joblib.load("aquaguard_features.pkl")
model_name = joblib.load("aquaguard_model_name.pkl")

st.set_page_config(page_title="AquaGuard", page_icon="💧")

st.title("💧 AquaGuard")
st.subheader("AI-Based Water Quality Prediction System")

st.write("Enter water quality parameters:")

input_values = {}

for feature in features:
    input_values[feature] = st.number_input(
        f"Enter {feature}", value=0.0
    )

if st.button("Predict Water Quality"):

    input_df = pd.DataFrame([input_values])

    if model_name in ["Logistic Regression", "XGBoost"]:
        input_data = scaler.transform(input_df)
    else:
        input_data = input_df

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Potable Water")
    else:
        st.error("Not Potable Water")

st.warning("Academic demo only. Laboratory testing is required to confirm water safety.")
