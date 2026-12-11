
import streamlit as st
import joblib

# Page title
st.title("My Machine Learning Web App")

# Load the trained model
@st.cache_resource
def load_model():
    model = joblib.load("model.joblib")
    return model

# Connect to the model
try:
    model = load_model()
    st.success("Machine Learning Model Loaded Successfully!")

except FileNotFoundError:
    st.error("model.joblib file not found. Check your project folder.")
st.header("Passenger Information")

# Passenger class
pclass = st.selectbox(
    "Select Passenger Class",
    [1, 2, 3]
)

# Gender
sex = st.selectbox(
    "Select Gender",
    ["Male", "Female"]
)

# Age
age = st.slider(
    "Select Age",
    1, 80, 25
)if st.button("Predict"):

    try:
        model = load_model()

    except FileNotFoundError:
        st.error("Model file is missing. Please add model.joblib.")
        st.stop()
        if st.button("Predict"):
            

# Ticket fare
fare = st.number_input(
    "Enter Ticket Fare",
    min_value=0.0,
    max_value=600.0,
    value=50.0
)if st.button("Predict"):
    model = load_model()
    if st.button("Predict"):
    try:
        model = load_model()

    except FileNotFoundError:
        st.error("Model file is missing. Please add model.joblib.")
        st.stop()
        
