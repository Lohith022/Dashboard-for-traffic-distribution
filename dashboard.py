import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import time

st.set_page_config(page_title="Traffic Distribution Dashboard", layout="wide")

# Your live servers
SERVERS = {
        "Server-A": "https://servera-8jhq.onrender.com/metrics",
    "Server-B": "https://serverb-0r4o.onrender.com/metrics",
    "Server-C": "https://serverc-acln.onrender.com/metrics"
}

REFRESH_INTERVAL = 5

st.title("🚦 Real-Time Traffic Distribution Dashboard")

placeholder = st.empty()

while True:
    data = []
    for name, url in SERVERS.items():
        try:
            res = requests.get(url, timeout=5)
            if res.status_code == 200:
                metrics = res.json()
                data.append(metrics)
            else:
                data.append({"server_name": name, "requests": 0})
        except Exception:
            data.append({"server_name": name, "requests": 0})

    df = pd.DataFrame(data)

    with placeholder.container():
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("📊 Requests Handled per Server")
            bar_fig = px.bar(df, x="server_name", y="requests",
                             color="server_name", text="requests",
                             title="Traffic Volume (Requests)")
            st.plotly_chart(bar_fig, use_container_width=True)

        with col2:
            st.subheader("🍕 Traffic Share")
            pie_fig = px.pie(df, names="server_name", values="requests",
                             title="Traffic Distribution (%)")
            st.plotly_chart(pie_fig, use_container_width=True)

        st.caption(f"🔄 Refreshing every {REFRESH_INTERVAL} seconds")

    time.sleep(REFRESH_INTERVAL)
    st.rerun()
