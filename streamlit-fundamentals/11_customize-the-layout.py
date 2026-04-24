import polars as pl
import streamlit as st
from plotnine import *
import plotly.express as px

st.header("Customizing the layout of your Streamlit app")

# raw_data = st.file_uploader("Upload a CSV file", type="csv")

# if raw_data is not None:
#     df = pl.read_csv(raw_data)
#     st.divider()
#     st.header("Inspect Dataframe")
#     st.dataframe(df)

# sidebar
with st.sidebar:
    st.header("Sidebar")
    st.write("This is the sidebar. You can add widgets here to create a more interactive app.")

    st.button("Sidebar button")
    st.checkbox("Sidebar checkbox")
    st.radio("Sidebar radio", options=["Option 1", "Option 2", "Option 3"])

    raw_data = st.file_uploader("Upload masterspreadsheet", type="csv")

if raw_data is not None:
    df = pl.read_csv(raw_data) 

# columns
col1, col2, col3 = st.columns(3)

col1.write("This is column 1")
slider = col1.write("This is a slider in column 1")
col2.write("This is column 2")
slider2 = col2.slider("Choose a number", min_value=0, max_value=100, value=50) 

col3.write("This is column 3")
col3.write(slider2)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["Line Plot", "Scatter Plot", "Box Plot", 'Box Plot Plotly Express'])

with tab1:
    st.header("Line Plot")
    st.line_chart(df, x="bill_length_mm", y="bill_depth_mm", color="species")

with tab2:
    st.header("Scatter Plot")
    # plotly scatter plot
    scatter = px.scatter(
        df.to_pandas(),
        x="bill_length_mm",
        y="bill_depth_mm",
        color="species",
        title="Scatter Plot",
    )
    st.plotly_chart(scatter)  

with tab3:
    st.header("Box Plot")
    box = (
        ggplot(df.to_pandas(), aes(x="species", y="bill_length_mm"))
        + geom_boxplot()
        + theme_minimal()
    )
    st.pyplot(box.draw())

with tab4:
    st.header("Box Plot with Plotly Express")
    box_plot = px.box(
        df.to_pandas(),
        x="species",
        y="bill_length_mm",
        title="Box Plot with Plotly Express",
        points="all",
        color="species",
    )
    st.plotly_chart(box_plot)

# expander
with st.expander("See dataframe summary"):
    st.dataframe(df.describe())

# container
with st.container():
    st.write("This is a container. You can use containers to group related content together.")
    # examples    st.write("You can add any Streamlit elements inside a container, such as text, charts, or widgets.")
    st.write("For example, you could add a chart here:")
    st.line_chart(df, x="bill_length_mm", y="bill_depth_mm", color="species")
    st.write("Or you could add some widgets here:")
    st.button("Container button")
    st.checkbox("Container checkbox")
    st.radio("Container radio", options=["Option A", "Option B", "Option C"])


st.write("This is outside the container. It will be displayed below the container.") 


st.divider()
st.header("Inspect Dataframe")
st.dataframe(df.head(slider2))  
