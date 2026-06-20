import streamlit as st
import pickle
import numpy as np

import joblib
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>🏡 House Price Prediction App</h1>",
    unsafe_allow_html=True
)
model = joblib.load("models/Best_HousePrice_Model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")

st.write("Predict house prices using Machine Learning.")

area = st.number_input("Area",500,20000,2500)

bedrooms = st.selectbox("Bedrooms",[1,2,3,4,5,6])

bathrooms = st.selectbox("Bathrooms",[1,2,3,4,5,6])

stories = st.selectbox("Stories",[1,2,3,4])

mainroad = st.selectbox("Main Road",["Yes","No"])

guestroom = st.selectbox("Guest Room",["Yes","No"])

basement = st.selectbox("Basement",["Yes","No"])

hotwaterheating = st.selectbox("Hot Water Heating",["Yes","No"])

airconditioning = st.selectbox("Air Conditioning",["Yes","No"])

parking = st.slider("Parking",0,5,2)

prefarea = st.selectbox("Preferred Area",["Yes","No"])

furnishing = st.selectbox(
    "Furnishing Status",
    ["Furnished","Semi-Furnished","Unfurnished"]
)

mainroad = 1 if mainroad=="Yes" else 0
guestroom = 1 if guestroom=="Yes" else 0
basement = 1 if basement=="Yes" else 0
hotwaterheating = 1 if hotwaterheating=="Yes" else 0
airconditioning = 1 if airconditioning=="Yes" else 0
prefarea = 1 if prefarea=="Yes" else 0

semi = 0
unfurnished = 0

if furnishing=="Semi-Furnished":
    semi = 1

elif furnishing=="Unfurnished":
    unfurnished = 1

input_data = np.array([[
    area,
    bedrooms,
    bathrooms,
    stories,
    mainroad,
    guestroom,
    basement,
    hotwaterheating,
    airconditioning,
    parking,
    prefarea,
    semi,
    unfurnished
]])

input_scaled = scaler.transform(input_data)

if st.button("Predict Price"):
    prediction = model.predict(input_scaled)[0]
    st.success(f"Estimated House Price: ₹ {prediction:,.0f}")

st.sidebar.title("📊 Model Info")
st.sidebar.write("Best Model: Gradient Boosting")
st.sidebar.write("Accuracy (R²): ~0.66")
st.sidebar.write("Trained on Housing Dataset")