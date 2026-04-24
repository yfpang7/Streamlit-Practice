import polars as pl
import pandas as pd
from lets_plot import *
from supabase import create_client, Client
import streamlit as st


@st.cache_resource
def init_supabase_client() -> Client:
    url = st.secrets["supabase_url"]
    key = st.secrets["supabase_key"]
    return create_client(url, key)

supabase = init_supabase_client()

@st.cache_data(ttl=600)
def run_query():
    return supabase.table('carparts_monthly_sales').select('*').execute()


st.title('Forecast Product Demand')

# show the data
row = run_query()

# store indataframe
df = pl.json_normalize(row)

st.write(df)
