
import streamlit as st
import pandas as pd
import plotly.express as px
import snowflake.connector

st.set_page_config(
    page_title="GeoPulse Analytics",
    page_icon="📍",
    layout="wide"
)

st.title("📍 GeoPulse")
st.subheader("Hyper-Local Retail Mobility Analytics")
st.caption("Powered by Snowflake, dbt and Apache Sedona")

@st.cache_resource
def get_connection():
    return snowflake.connector.connect(
        **st.secrets["snowflake"]
    )

@st.cache_data(ttl=300)
def load_data(query):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        columns = [col[0] for col in cursor.description]
        return pd.DataFrame(cursor.fetchall(), columns=columns)
    finally:
        cursor.close()

try:
    store_df = load_data("""
        SELECT * FROM GEOPULSE_DB.RAW.MART_STORE_FOOTFALL
        ORDER BY STORE_ID
    """)

    hourly_df = load_data("""
        SELECT * FROM GEOPULSE_DB.RAW.MART_HOURLY_FOOTFALL
        ORDER BY EVENT_HOUR
    """)

    overlap_df = load_data("""
        SELECT * FROM GEOPULSE_DB.RAW.MART_STORE_OVERLAP_PERCENTAGE
    """)

    st.success("Connected to Snowflake successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Store Visitors",
        f"{store_df['UNIQUE_VISITORS'].sum():,}"
    )

    col2.metric(
        "Total GPS Pings",
        f"{store_df['TOTAL_GPS_PINGS'].sum():,}"
    )

    col3.metric("Number of Stores", len(store_df))

    st.divider()

    st.header("Store Performance")

    fig1 = px.bar(
        store_df,
        x="STORE_NAME",
        y="UNIQUE_VISITORS",
        color="STORE_NAME",
        title="Unique Visitors by Store"
    )
    st.plotly_chart(fig1, use_container_width=True)

    st.header("Hourly Customer Traffic")

    fig2 = px.line(
        hourly_df,
        x="EVENT_HOUR",
        y="UNIQUE_VISITORS",
        markers=True,
        title="Hourly Unique Visitors"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.header("Store Locations")

    map_df = pd.DataFrame({
        "latitude": [27.1767, 27.1844, 27.1908],
        "longitude": [78.0081, 78.0155, 78.0084],
        "store": ["Store_A", "Store_B", "Store_C"]
    })

    st.map(map_df)

    st.header("Store Cannibalization & Overlap")
    st.dataframe(overlap_df, use_container_width=True)

except Exception as e:
    st.error(f"Dashboard error: {e}")
