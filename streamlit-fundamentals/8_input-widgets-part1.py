import seaborn as sns
import streamlit as st
from plotnine import *
import plotly.express as px

# load the data
penguins = sns.load_dataset("penguins")
# use polars instead of pandas
import polars as pl
penguins = pl.from_pandas(penguins)

st.title("Input widgets part 1")
st.divider()

# Buttons
st.header("Button")
if st.button("Click me!"):
    st.write("Button clicked!") 

st.divider()
# primary button
st.header("Primary button")
primary_btn = st.button("Primary button", type="primary")
secondary_btn = st.button("Secondary button", type="secondary")

#access these variables 
if primary_btn:
    st.write("Primary button clicked!")
if secondary_btn:
    st.write("Secondary button clicked!")

# Checkbox
st.header("Checkbox")
checkbox = st.checkbox("Check me!")
if checkbox:
    st.write("Checkbox checked!")
    st.dataframe(penguins.head())
else:
    st.write("Checkbox unchecked!")

# radio buttons
st.header("Radio buttons")
option = st.radio(
    "Select a penguin species",
    options=penguins["species"].unique(),
)
st.write(f"You selected: {option}") 

# radio buttons to select differnt columns to display
st.header("Radio buttons to select columns")
column = st.radio(
    "Select a column to display",
    options=penguins.columns[2:],
    horizontal=True,
)
st.write(f"You selected: {column}")
st.dataframe(penguins.select(column).head())


st.header("Selectbox")
option = st.selectbox(
    "Select a penguin species",
    options=penguins["species"].unique(),
)
st.write(f"You selected: {option}")
st.dataframe(penguins.filter(pl.col("species") == option).head())

# multiselect
st.header("Multiselect")
options = st.multiselect(
    "Select penguin species",
    options=penguins["species"].unique().to_list(),
    default='Adelie',
    max_selections=2,
)
st.write(f"You selected: {options}")
st.dataframe(penguins.filter(pl.col("species").is_in(options)).head())

# slider
st.header("Slider")
slider_value = st.slider(
    "Select a value for bill length (mm)",
    min_value=int(penguins["bill_length_mm"].min()),
    max_value=int(penguins["bill_length_mm"].max()),
    value=int(penguins["bill_length_mm"].mean()),
    step=1,
)
st.write(f"You selected: {slider_value} mm") 
st.dataframe(penguins.filter(pl.col("bill_length_mm") >= slider_value).head())

# text input
st.header("Text input")
text_input = st.text_input("Enter your name", placeholder='Karen')
if text_input:
    st.write(f"Hello, {text_input}!")

# number input
st.header("Number input")
number_input = st.number_input("Enter a number", min_value=0, max_value=100, value=50)
st.write(f"You entered: {number_input}")    

# text area
st.header("Text area")
text_area = st.text_area("Enter a description about penguins")
if text_area:
    st.write(f"You entered: {text_area}")       