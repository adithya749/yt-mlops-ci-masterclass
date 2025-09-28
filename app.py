import streamlit as st

# Title
st.title("Square and Cube Calculator")

# Input number from user
num = st.number_input("Enter a number:", value=0)

# Calculate square and cube
square = num ** 2
cube = num ** 3

# Display results
st.write(f"Square of {num} = {square}")
st.write(f"Cube of {num} = {cube}")
