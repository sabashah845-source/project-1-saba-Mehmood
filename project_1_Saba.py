import streamlit as st

# Title
st.title("Project 1 – Saba Streamlit Portal")

st.write("Assignment 07: Streamlit Portal with 6 Components")

# Text Input
name = st.text_input("Enter your name")

# Number Input
age = st.number_input("Enter your age", min_value=1, max_value=100)

# Select Box
course = st.selectbox(
    "Select your course",
    ["Data Science", "AI", "Web Development", "Python"]
)

# Button
if st.button("Submit"):
    st.success("Details Submitted Successfully!")
    st.write("### Student Details")
    st.write(f"**Name:** {name}")
    st.write(f"**Age:** {age}")
    st.write(f"**Course:** {course}")


