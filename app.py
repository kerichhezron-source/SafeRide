
import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("safride_model.pkl", "rb"))

# Page config
st.set_page_config(
    page_title="SafeRide AI",
    page_icon="🛵",
    layout="centered"
)

# Header
st.title("🛵 SafeRide AI")
st.subheader("Smart Boda Boda Accident Severity Prediction System")

st.markdown("---")

# Inputs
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
    "Number of Vehicles Involved",
    1,
    5
)

casualties = st.slider(
    "Number of Casualties",
    1,
    5
)

road = st.selectbox(
    "Road Surface Condition",
    ["Dry", "Wet"]
)

# Encode inputs
input_data = np.array([[
    0 if weather == "Normal" else 1,
    0 if light == "Daylight" else 1,
    0 if experience == "1-2yr" else 1,
    vehicles,
    casualties,
    0 if road == "Dry" else 1
]])

# Predict
if st.button("Predict Severity"):

    prediction = model.predict(input_data)[0]

    probability = np.max(
        model.predict_proba(input_data)
    ) * 100

    # Labels
    labels = {
        0: "Fatal Injury",
        1: "Serious Injury",
        2: "Slight Injury"
    }

    result = labels[prediction]

    st.markdown("---")

    # Colored output
    if result == "Fatal Injury":
        st.error(f"🚨 Prediction: {result}")

    elif result == "Serious Injury":
        st.warning(f"⚠️ Prediction: {result}")

    else:
        st.success(f"✅ Prediction: {result}")

    # Confidence
    st.info(
        f"Prediction Confidence: {probability:.2f}%"
    )

    # Safety tips
    st.subheader("Safety Recommendations")

    if result == "Fatal Injury":

        st.write("• Reduce speed immediately")
        st.write("• Avoid riding in darkness")
        st.write("• Wear reflective safety gear")
        st.write("• Avoid wet roads where possible")

    elif result == "Serious Injury":

        st.write("• Maintain safe distance")
        st.write("• Be cautious in poor weather")
        st.write("• Use protective equipment")

    else:

        st.write("• Continue observing traffic rules")
        st.write("• Maintain safe riding habits")

st.markdown("---")
st.caption(
    "Powered by Machine Learning & Road Safety Analytics"
)
