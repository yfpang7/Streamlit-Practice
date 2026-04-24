import polars as pl
import streamlit as st
import seaborn as sns
import plotly.express as px
from plotnine import *
import matplotlib.pyplot as plt

# load the data from the seaborn library
df = sns.load_dataset("penguins")
data_pl = pl.from_pandas(df)
st.title("Charting Elements")
st.divider()
st.subheader("The DataFrame")
st.dataframe(data_pl)

st.divider()
st.subheader("Line Chart")
st.line_chart(data_pl, x="flipper_length_mm", y="body_mass_g")    

st.divider()
st.subheader("Bar Chart")
st.bar_chart(data_pl, x="species", y="body_mass_g") 

st.divider()
st.subheader("Plotly Express")
fig = px.scatter(data_pl.to_pandas(), x="flipper_length_mm", y="body_mass_g", color="species")
st.plotly_chart(fig)    

st.divider()
st.subheader("Plotnine")
plotnine_chart = (ggplot(data_pl.to_pandas(), aes(x="flipper_length_mm", y="body_mass_g", color="species")) + geom_point())
st.pyplot(plotnine_chart.draw())

st.divider()
st.subheader("Seaborn")
fig, ax = plt.subplots()
sns.scatterplot(data=data_pl.to_pandas(), x="flipper_length_mm", y="body_mass_g", hue="species", ax=ax)
st.pyplot(fig)  

# streamlit area chart
st.divider()
st.subheader("Area Chart")
st.area_chart(data_pl, x="flipper_length_mm", y="body_mass_g")  

st.divider()
st.subheader("Histogram")
st.bar_chart(data_pl, x="flipper_length_mm", y="body_mass_g")

st.divider()
st.subheader("Box Plot")
fig, ax = plt.subplots()
sns.boxplot(data=data_pl.to_pandas(), x="species", y="body_mass_g", ax=ax)
st.pyplot(fig)  

st.divider()
st.subheader("Violin Plot")
# using plotnine for violin plot
violin_plot = (ggplot(data_pl.to_pandas(), aes(x="species", y="body_mass_g", fill="species")) + geom_violin())
st.pyplot(violin_plot.draw())

# using pliotly express for violin plot
fig_violin = px.violin(data_pl.to_pandas(), x="species", y="body_mass_g", color="species", box=True)
st.plotly_chart(fig_violin)

# faceted plot using plotly express
st.divider()
st.subheader("Faceted Plot")
fig_facet = px.scatter(data_pl.to_pandas(), x="flipper_length_mm", y="body_mass_g", color="species", facet_col="species")
st.plotly_chart(fig_facet)

# facet plot using plotnine
facet_plot = (ggplot(data_pl.to_pandas(), aes(x="flipper_length_mm", y="body_mass_g", color="species")) + geom_point() + facet_wrap("~species"))
st.pyplot(facet_plot.draw())
