
import streamlit as st
import pandas as pd
import joblib

# Load saved model
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "models" / "booking_risk_model.pkl")

st.title("Guest House Booking Risk Score")
st.write("Enter booking details to check booking risk.")

# Input fields
guests = st.number_input("Guests", min_value=1, max_value=10, value=2)
nights = st.number_input("Nights", min_value=1, value=1)
room_type = st.selectbox("Room type", ["Single", "Double", "Family"])
lead_time = st.number_input("Lead time", min_value=0, value=7)
deposit_paid = st.selectbox("Deposit paid", ["Yes", "No"])
channel = st.selectbox("Channel", ["Website", "Phone", "Bookings.com"])
season = st.selectbox("Season", ["Peak", "Normal", "Off season"])
previous_stays = st.number_input("Previous stays", min_value=0, value=0)

if st.button("Check Booking Risk"):

    booking = pd.DataFrame([{
        "Guests": guests,
        "Nights": nights,
        "Room type": room_type,
        "Lead time": lead_time,
        "Deposit paid": deposit_paid,
        "Channel": channel,
        "Season": season,
        "Previous stays": previous_stays
    }])

    prediction = model.predict(booking)[0]

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(booking)[0][1]
        st.write(f"Risk Score: {probability * 100:.2f}%")

    if prediction == 1:
        st.warning("High Risk: Booking may result in no-show or late cancellation.")
    else:
        st.success("Low Risk: Booking is predicted as safe.")
