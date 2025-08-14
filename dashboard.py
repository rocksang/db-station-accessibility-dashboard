import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title("DB Station Accessibility Dashboard")

# Fetch data from the database
conn = sqlite3.connect("facilities.db")
df = pd.read_sql_query(
    """
    SELECT stationnumber, type, state, timestamp
    FROM facilities
    WHERE timestamp > datetime('now', '-7 days')  -- Last 7 days for trend
    """,
    conn,
)
conn.close()

# Display raw data table
st.subheader("Facility Status (Last 7 Days)")
st.dataframe(df)

# Visualize inactive facilities by station (bar chart)
if not df.empty:
    outage_counts = df.groupby("stationnumber")["state"].value_counts().unstack().fillna(0)
    if "INACTIVE" in outage_counts.columns:
        fig_bar = px.bar(
            outage_counts,
            x=outage_counts.index,
            y="INACTIVE",
            title="Inactive Facilities by Station",
            labels={"INACTIVE": "Inactive Count", "stationnumber": "Station Number"}
        )
        st.plotly_chart(fig_bar)
    else:
        st.write("No inactive facilities in the last 7 days.")

    # Visualize trend over time (line chart)
    st.subheader("Inactive Facilities Trend Over Last Week")
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date
    trend_df = df[df['state'] == 'INACTIVE'].groupby('date').size().reset_index(name='inactive_count')
    fig_line = px.line(
        trend_df,
        x='date',
        y='inactive_count',
        title="Inactive Facilities Per Day (Last 7 Days)",
        labels={"inactive_count": "Inactive Count", "date": "Date"}
    )
    st.plotly_chart(fig_line)
else:
    st.write("No data available.")