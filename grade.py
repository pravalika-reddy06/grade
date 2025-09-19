import streamlit as st

st.title("Grade System")

# Input fields
project = st.number_input("Enter Project Marks (0-100)", min_value=0, max_value=100, step=1)
internal = st.number_input("Enter Internal Marks (0-100)", min_value=0, max_value=100, step=1)
external = st.number_input("Enter External Marks (0-100)", min_value=0, max_value=100, step=1)

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

# Button to calculate
if st.button("Calculate Grade"):
    total = project + internal + external
    grade = calculate_grade(total / 3)  # average marks
    st.success(f"Total Marks: {total} | Grade: {grade}")