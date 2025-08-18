import streamlit as st
from main import TripCrew  # or import the class if placed differently

st.title("AI Trip Planner")

st.write("Fill in the details below to generate your travel itinerary:")

origin = st.text_input("Traveling From:")
cities = st.text_input("Cities you are interested in (comma-separated):")
date_range = st.text_input("Date Range (e.g. 20 July to 27 July):")
interests = st.text_input("Your interests/hobbies (comma-separated):")

if st.button("Generate Trip Plan"):
    with st.spinner("Planning your trip..."):
        trip_crew = TripCrew(origin, cities, date_range, interests)
        result = trip_crew.run()
        st.success("Trip Plan Generated!")
        st.write(result)
