import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit Text Input")
name = st.text_input("Enter your name: ")


age = st.slider("Select Your Age", 0, 100, 25)
st.write(age)

options = ["Python", "Java", "C++", "JavaScript"]
choice = st.selectbox('Choose your favorite language:', options)
st.write(f'You Selected: {choice}')





if name:
    st.write(f'Hello, {name}')



df = pd.DataFrame({
    'Name':['Vikash Mehta', 'Ajit Gupta', 'Sanjeet Prem'],
    'Age': [24, 23, 31],
    'Scores': [99.9, 98.9, 97.13]
})
st.write(df)

uploaded_file = st.file_uploader('Choose a CSV file', type='csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    df.to_csv('uploaded_data.csv')
    st.write(df)