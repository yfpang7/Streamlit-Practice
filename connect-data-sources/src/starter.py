import polars as pl
import pandas as pd
from lets_plot import *
from supabase import create_client, Client
import streamlit as st

LetsPlot.setup_html()

@st.cache_resource
def init_supabase_client() -> Client:
    url = st.secrets["supabase_url"]
    key = st.secrets["supabase_key"]
    return create_client(url, key)

supabase = init_supabase_client()

st.title('Query a database')

# query the database
@st.cache_data(ttl=600)
def run_query():
    return supabase.table('carparts_monthly_sales').select('*').execute()

# to filter the data by parts_id
def filter_parts_id_data(ttl=600, parts_id=2604):
    return supabase.table('carparts_monthly_sales').select('*').eq('parts_id', parts_id).execute()

# show the data
row = run_query()

# filter the data
# filtered_row = filter_parts_id_data(parts_id=2604)

# store indataframe
df = pl.json_normalize(row)

st.write(df)

