import streamlit as st
import pandas as pd
import altair as alt
import random
import time

# List of servers for our simulation
servers = ["Server A", "Server B", "Server C", "Server D", "Server E"]

# --- Function to generate random traffic data ---
def generate_traffic():
    """Generates a dictionary with random traffic data for each server."""
    return {server: random.randint(50, 200) for server in servers}

# --- Streamlit Dashboard Layout ---
st.set_page_config(layout="wide")
st.title("Server Traffic Dashboard")
st.write("Simulated traffic distribution between servers. The data updates every 5 seconds.")

# Create placeholders for our charts so we can update them in a loop
chart_placeholder = st.empty()

# Run the dashboard and update charts every few seconds
while True:
    # Simulate new traffic data
    traffic = generate_traffic()
    df = pd.DataFrame({
        "Server": list(traffic.keys()),
        "Requests": list(traffic.values())
    })

    # --- Create the Altair charts ---
    
    # Bar chart
    bar_chart = alt.Chart(df).mark_bar(
        cornerRadiusTopLeft=5, 
        cornerRadiusTopRight=5
    ).encode(
        x=alt.X('Server', axis=None),
        y='Requests',
        color=alt.Color('Server', legend=None),
        tooltip=['Server', 'Requests']
    ).properties(
        title="Traffic by Server"
    )

    # Pie chart
    pie_chart = alt.Chart(df).mark_arc(outerRadius=120).encode(
        theta=alt.Theta("Requests", stack=True),
        color=alt.Color("Server"),
        order=alt.Order("Requests", sort="descending"),
        tooltip=["Server", "Requests"]
    ).properties(
        title="Traffic Distribution (Total)"
    )

    # Combine charts and display in a single column
    col1, col2 = st.columns(2)
    with col1:
        st.altair_chart(bar_chart, use_container_width=True)
    with col2:
        st.altair_chart(pie_chart, use_container_width=True)

    # Wait for 5 seconds before the next update
    time.sleep(5)