import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("Fleet Demand Prediction")

hour = st.slider("Hour", 0, 23)
day = st.slider("Day", 1, 31)
weekday = st.slider("Weekday", 0, 6)

input_data = pd.DataFrame({
    'hour': [hour],
    'day': [day],
    'weekday': [weekday]
})

prediction = model.predict(input_data)

st.write("Predicted Demand:", prediction[0])
