import streamlit as st
import polars as pl
import numpy as np
from plotnine import *
import seaborn as sns
import plotly.express as px
import time
from sklearn.linear_model import LinearRegression

st.title('Caching Demonstrations')

# remember streamlit reruns the script if anything. This applies to the button even nothing is bound to it
# notice the cache_this_function to run again and out after 2 seconds

# notice after we put the decorator the out data was not run again
st.button('Test cache')

st.subheader('st.cache_data')

@st.cache_data
def cache_this_function():
    time.sleep(2)
    out = 'i am done running'

    return out

out = cache_this_function()
st.write(out)

st.subheader('st.cache_resource')

# to cache unserializable objects likes API connections and machine learning models
@st.cache_resource
def create_simple_linear_regression():
    time.sleep(2)
    X = np.array([1,2,3,4,5,6,7]).reshape(-1, 1)
    y = np.array([1,2,3,4,5,6,7])

    model = LinearRegression().fit(X, y)

    return model

lr = create_simple_linear_regression()

X_pred = np.array([8]).reshape(-1, 1)

pred = lr.predict(X_pred)

st.write(f'The prediction is {pred[0]}')
