
import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("safride_model.pkl", "rb"))

st.title("🛵 SafeRide AI")
st.subheader("Boda Boda Accident Severity Predictor")

weather = st.selectbox(
    "Weather Condition",
    ["Normal", "Raining", "Fog"]
)

light = st.selectbox(
    "Light Condition",
    ["Daylight", "Darkness"]
)

experience = st.selectbox(
    "Driving Experience",
    ["1-2yr", "2-5yr", "5+yr"]
)

vehicles = st.slider(
    "Vehicles Involved",
    1,
    5
)

casualties = st.slider(
    "Casualties",
    1,
    5
)

road = st.selectbox(
    "Road Surface",
    ["Dry", "Wet"]
)

input_data = np.array([[
    0 if weather == "Normal" else 1,
    0 if light == "Daylight" else 1,
    0 if experience == "1-2yr" else 1,
    vehicles,
    casualties,
    0 if road == "Dry" else 1
]])

if st.button("Predict Severity"):

    prediction = model.predict(input_data)

    labels = {
        0: "Fatal Injury",
        1: "Serious Injury",
        2: "Slight Injury"
    }

    st.success(
        f"Prediction: {labels[prediction[0]]}"
    )
