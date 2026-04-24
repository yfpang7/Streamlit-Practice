import streamlit as st
import polars as pl
import plotly.express as px
from plotnine import *

st.title("Example Forms in Streamlit")

st.divider()

## grouping widgets together
# with st.form("my_form"):
#     st.write("Inside the form")
#     slider_val = st.slider("Form slider")
#     checkbox_val = st.checkbox("Form checkbox")

#     # Every form must have a submit button.
#     submitted = st.form_submit_button("Submit")
#     if submitted:
#         st.write("Slider value:", slider_val)
#         st.write("Checkbox value:", checkbox_val)       

## exercise
with st.form("form"):
    st.text('What would you like to order?')
    appetizer = st.selectbox(
        "Select an appetizer",
        options=["Bruschetta", "Stuffed Mushrooms", "Garlic Bread"],
    )
    st.text('Main Course')
    main_course = st.selectbox(
        "Select a main course",
        options=["Grilled Salmon", "Steak", "Pasta Primavera"],
    )
    st.text('Dessert')
    dessert = st.selectbox(
        "Select a dessert",
        options=["Tiramisu", "Cheesecake", "Chocolate Lava Cake"],
    )
    wine = st.checkbox("Are you bringing your wine?")

    date = st.date_input("When are you coming?",)

    time = st.time_input("At what time are you coming?",)

    allergies_box = st.text_area("Any allergies?")

    submitted = st.form_submit_button("Submit")
    
    if submitted:
        st.write("Your order:")
        st.write(f"Appetizer: {appetizer}")
        st.write(f"Main Course: {main_course}")
        st.write(f"Dessert: {dessert}")
        st.write(f"Bringing wine: {'Yes' if wine else 'No'}")
        st.write(f"Date: {date}")
        st.write(f"Time: {time}")
        st.write(f"Allergies: {allergies_box}") 