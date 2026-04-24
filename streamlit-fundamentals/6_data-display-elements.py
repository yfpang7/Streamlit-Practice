import streamlit as st
import polars as pl
import seaborn as sns

data = sns.load_dataset('iris')

data_pl = pl.from_pandas(data)

# Display the DataFrame using Streamlit
# more robust than st.write() and allows for better interactivity
st.dataframe(data_pl.head(5))
st.divider()
st.write(data_pl.head(3))

# Display the DataFrame as a static table
st.table(data_pl.head(5))

# st.metrics
# used to display key performance indicators (KPIs) or metrics in a visually appealing way
st.divider()
st.subheader("Metrics")
st.metric(label="Accuracy", value="95%", delta="+5%", delta_color="normal")
st.metric(label="Precision", value="92%", delta="+3%", delta_color="normal")
st.metric(label="Recall", value="90%", delta="-2%", delta_color="normal") 

# we can change the delta_color to "off" to disable the color change based on the delta value
st.metric(label="F1 Score", value="91%", delta="+1%", delta_color="off")    

# or we can set delta_color to "inverse" to invert the color scheme (green for negative deltas and red for positive deltas)
st.metric(label="AUC", value="0.95", delta="+0.02", delta_color="inverse")      