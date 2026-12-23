import streamlit as st
import pandas as pd
import numpy as np


# Title of the application
st.title('Hello Streamlit')

# Display a simple text
st.write("This is a simple text")

# Create a simple DataFrame
df = pd.DataFrame({
    'Name':['Vikash Mehta', 'Ajit Gupta', 'Sanjeet Prem'],
    'Age': [24, 23, 31],
    'Scores': [99.9, 98.9, 97.13]
})
st.write("Here is the DataFrame")
st.write(df)

# Create a line chart
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['a', 'b', 'c'])
st.line_chart(chart_data)