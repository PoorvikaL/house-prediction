import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('model.pkl','rb'))

st.title("🏠 House Price Prediction")

st.markdown("### Enter Property Details")

area = st.number_input("Area", min_value=0.0)
bedrooms = st.number_input("Bedrooms", min_value=0, step=1)
bathrooms = st.number_input("Bathrooms", min_value=0, step=1)
floors = st.number_input("Floors", min_value=0, step=1)
parking = st.number_input("Parking", min_value=0, step=1)
age = st.number_input("Age", min_value=0, step=1)
location = st.number_input("Location", min_value=0)

if st.button("Predict"):
    if area == 0:
        st.warning("Please enter valid inputs")
    else:
        data = np.array([[area, bedrooms, bathrooms, floors, parking, age, location]])
        
        prediction = model.predict(data)
        price = np.exp(prediction[0])
        
        st.success(f"Estimated Price: ₹ {price:,.2f}")