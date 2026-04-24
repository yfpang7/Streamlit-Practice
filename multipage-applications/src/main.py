import streamlit as st
import pandas as pd
import polars as pl

# set page configuration
st.set_page_config(
    page_title='Homepage',
    page_icon='🏠',
    layout='wide',
    initial_sidebar_state='auto'
)

# initialize a sample df and sotre it in session state
df = pl.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35]
})

if 'df' not in st.session_state:
    st.session_state.df = df

# initialize state
if 'product' not in st.session_state:
    st.session_state.product = 0
if 'x1_val' not in st.session_state:
    st.session_state.x1_val = 0
if 'x2_val' not in st.session_state:
    st.session_state.x2_val = 0

def multiply(x1, x2):
    st.session_state.product = x1 * x2
    st.session_state.x1_val = x1  # snapshot into plain state key
    st.session_state.x2_val = x2


if __name__ == "__main__":

    st.title('Homepage')

    col1, col2 = st.columns(2)

    with col1:
        x1 = st.number_input('Pick a number', 0, 10, key='x1')
    with col2:
        x2 = st.number_input('Pick another number', 0, 10, key='x2')
    
    # when the button is clicked, call the multiply function
    # if st.button('Multiply', type='primary'):
    #     multiply(x1, x2)

    # alternatively we can do
    st.button('Multiply', type='primary', on_click=multiply, args=(x1, x2))

st.write(st.session_state)