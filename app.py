import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("models/response_model.pkl")

st.title("Customer Response Predictor")
st.write("Predict if a customer will respond to a marketing campaign")

# User inputs
age = st.number_input("Age", 18, 100, 40)
income = st.number_input("Income", 1000, 200000, 50000)
kidhome = st.number_input("Kids at home", 0, 5, 0)
teenhome = st.number_input("Teens at home", 0, 5, 0)
recency = st.slider("Recency (days since last purchase)", 0, 100, 30)
mnt_wines = st.number_input("Wine Spend", 0, 2000, 100)
mnt_meat = st.number_input("Meat Spend", 0, 2000, 100)
mnt_fish = st.number_input("Fish Spend", 0, 2000, 50)
mnt_sweets = st.number_input("Sweet Spend", 0, 2000, 20)
mnt_gold = st.number_input("Gold Spend", 0, 2000, 20)
deals = st.number_input("Deals Purchases", 0, 20, 1)
web = st.number_input("Web Purchases", 0, 20, 2)
catalog = st.number_input("Catalog Purchases", 0, 20, 1)
store = st.number_input("Store Purchases", 0, 20, 3)

# Predict
if st.button("Predict"):
    data = [[age,income,kidhome,teenhome,recency,
             mnt_wines,mnt_meat,mnt_fish,mnt_sweets,mnt_gold,
             deals,web,catalog,store]]
    pred = model.predict(data)[0]
    st.success("✅ Will Respond" if pred==1 else "❌ Will Not Respond")
