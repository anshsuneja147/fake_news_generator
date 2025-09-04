import random
import streamlit as st

# Data
subjects = [
    "Salman Khan", "Kapil Sharma", "Narendra Modi", "Amitabh Bachchan",
    "Virat Kohli", "Sachin Tendulkar", "Deepika Padukone", "Shah Rukh Khan",
    "APJ Abdul Kalam", "Ratan Tata"
]

actions = [
    "found chilling", "was gyming", "is not found", "is not placing",
    "was attending a meeting", "is driving a car", "was cooking food",
    "is watching a movie", "was playing cricket", "is studying for exams",
    "was giving an interview", "is shopping online", "was reading a book",
    "is dancing on stage", "was sleeping peacefully", "is traveling abroad",
    "was writing code", "is eating dinner", "was cleaning the house",
    "is talking on the phone"
]

places = [
    "at the park", "in the gym", "at the office", "in the library",
    "on the cricket ground", "in the classroom", "at the airport",
    "in the kitchen", "on the stage", "at the shopping mall",
    "in the stadium", "at home", "on the train", "in the garden",
    "at the restaurant", "on the beach", "in the hospital",
    "at the bus stop", "in the temple", "on the rooftop"
]

# Streamlit UI
st.set_page_config(page_title="Fake News Generator",
                   page_icon="📰", layout="centered")

st.title("📰 Fake News Generator")
st.write("Generate funny random fake news headlines instantly!")

# Number of headlines
num = st.slider("How many fake news headlines do you want?", 1, 10, 2)

if st.button("Generate Fake News"):
    for _ in range(num):
        headline = f"BREAKING NEWS: {random.choice(subjects)} {random.choice(actions)} {random.choice(places)}"
        st.success(headline)

st.info("Click the button to generate some fake news. Have fun! 😃")
