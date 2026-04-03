import streamlit as st
import pandas as pd
import plotly.express as px

# Sample dataset
data = {
    "latitude": [10, 12, 14, 16],
    "longitude": [80, 82, 84, 86],
    "depth": [0, 50, 100, 200],
    "temperature": [28, 25, 20, 15],
    "salinity": [35, 34.8, 34.5, 34]
}

df = pd.DataFrame(data)

st.title("🌊 FloatChat Lite")
st.write("Simple ocean data query system")

query = st.text_input("Enter query (temperature / salinity / map):")

if query:
    q = query.lower()

    if "temperature" in q:
        st.subheader("Temperature vs Depth")
        fig = px.line(df, x="depth", y="temperature")
        st.plotly_chart(fig)

    elif "salinity" in q:
        st.subheader("Salinity vs Depth")
        fig = px.line(df, x="depth", y="salinity")
        st.plotly_chart(fig)

    elif "map" in q:
        st.subheader("Float Locations")
        st.map(df.rename(columns={"latitude": "lat", "longitude": "lon"}))

    else:
        st.write("Try: temperature / salinity / map")