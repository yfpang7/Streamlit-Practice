import polars as pl
from lets_plot import *
from supabase import create_client, Client
import streamlit as st
import streamlit.components.v1 as components
from statsforecast import StatsForecast
from statsforecast.models import CrostonOptimized

LetsPlot.setup_html()


# --- Database connection ---

@st.cache_resource
def init_connection() -> Client:
    url = st.secrets["supabase_url"]
    key = st.secrets["supabase_key"]
    return create_client(url, key)


@st.cache_data(ttl=600)
def run_query():
    supabase = init_connection()
    return supabase.table('carparts_monthly_sales').select('*').execute()


@st.cache_data(ttl=600)
def create_dataframe() -> pl.DataFrame:
    row = run_query()
    return pl.DataFrame(row.data)


# --- Plotting ---

def plot_volumes(df: pl.DataFrame, ids: list) -> str:
    filtered = (
        df.filter(pl.col('parts_id').is_in(ids))
        .with_columns(pl.col('volume').cast(pl.Int64))
        .with_columns(pl.col('parts_id').cast(pl.Utf8))
        .to_pandas()
    )
    p = (
        ggplot(filtered, aes(x='date', y='volume', color='parts_id', group='parts_id'))
        + geom_line()
        + geom_point()
        + ggtitle('Sales Volume by Product')
        + xlab('Date')
        + ylab('Volume')
        # + scale_x_discrete(breaks=filtered['date'].unique()[::max(1, len(filtered['date'].unique()) // 10)].tolist())
        + theme(axis_text_x=element_text(angle=90))
        + labs(color='Product ID')
    )
    return p._repr_html_()


# --- Forecasting ---

def format_for_statsforecast(df: pl.DataFrame):
    return (
        df.rename({'date': 'ds', 'volume': 'y', 'parts_id': 'unique_id'})
        .drop('id')
        .to_pandas()
    )


def make_prediction(df: pl.DataFrame, product_ids: list, horizon: int):
    model_df = format_for_statsforecast(df)
    sf = StatsForecast(models=[CrostonOptimized()], freq='MS', n_jobs=-1)
    forecast = sf.forecast(df=model_df, h=horizon)
    return forecast[forecast['unique_id'].isin(product_ids)]


# --- App ---

st.title('Forecast Product Demand')

df = create_dataframe()

st.subheader('Select Products')
product_ids = st.multiselect(
    'Select product IDs to forecast',
    options=df['parts_id'].unique().to_list(),
    default=df['parts_id'].unique().to_list()[:2],
)

if product_ids:
    st.subheader('Sales Volume')
    components.html(plot_volumes(df, product_ids), height=450)

    with st.expander('Make Prediction'):
        horizon = st.slider('Months to forecast', min_value=1, max_value=12, step=1, value=3)

        if st.button('Run Forecast', type='primary'):
            with st.spinner('Forecasting...'):
                forecast_df = make_prediction(df, product_ids, horizon)
            st.dataframe(forecast_df)
            st.download_button(
                label='Download CSV',
                data=forecast_df.to_csv(index=False),
                file_name='forecast.csv',
                mime='text/csv',
            )
else:
    st.warning('Please select at least one product ID.')

