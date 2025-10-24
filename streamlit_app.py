import streamlit as st
import requests
from datetime import date

st.set_page_config(page_title="Plan Your Itineraries", layout="centered")
st.title("Plan Your Itineraries")

# Trip type selection
trip_type = st.radio("Trip Type", ["One Way", "Round Trip"], horizontal=True)

# Expanded From and To city options
from_location = st.selectbox(
    "From",
    [
        "Mumbai, India", "Delhi, India", "Bangalore, India",
        "Chennai, India", "Kolkata, India", "Pune, India",
        "Hyderabad, India", "Ahmedabad, India", "Jaipur, India",
        "Nagpur, India", "Goa, India", "Lucknow, India"
    ]
)
to_location = st.selectbox(
    "To",
    [
        "Nagpur, India", "Pune, India", "Hyderabad, India",
        "Ahmedabad, India", "Jaipur, India", "Mumbai, India",
        "Delhi, India", "Bangalore, India", "Chennai, India",
        "Kolkata, India", "Goa, India", "Lucknow, India"
    ]
)

# Departure and Return dates
departure_date = st.date_input("Departure", date.today())
return_date = st.date_input("Return", date.today()) if trip_type == "Round Trip" else None

# Travellers and class
travelers = st.selectbox(
    "Travelers", ["1 Traveler", "2 Travelers", "3 Travelers", "4 Travelers"], index=0
)
travel_class = st.selectbox("Class", ["Economy", "Premium Economy", "Business", "First Class"])

# Search button
if st.button("🔍 Search Flights"):
    st.success("✅ Sending flight search request to backend...")
    payload = {
        "from_city": from_location,
        "to_city": to_location,
        "departure_date": str(departure_date),
        "return_date": str(return_date) if return_date else "",
        "travelers": int(travelers.split()[0]),
        "travel_class": travel_class,
        "trip_type": trip_type
    }
    try:
        response = requests.post("http://127.0.0.1:8000/search_flights", json=payload)
        if response.status_code == 200:
            st.success("Flight agent started! Check Chromium browser.")
        else:
            st.error(f"Backend error: {response.text}")
    except Exception as e:
        st.error(f"Failed to connect to backend: {e}")
