import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv

from tools.weather_tool import fetch_weather
from agents.content_agent import content_agent
from agents.pdf_agent import generate_pdf
from utils.text_utils import clean_text

# =================================================
# ENV SETUP
# =================================================
load_dotenv()

# =================================================
# PAGE CONFIG
# =================================================
st.set_page_config(
    page_title="WeatherMind AI",
    page_icon="🌦️",
    layout="wide"
)

# =================================================
# HEADER
# =================================================
st.title("🌦️ WeatherMind AI")
st.caption("Intelligent Weather Insights & Advisory Platform")
st.divider()

# =================================================
# CITY INPUT
# =================================================
st.header("📍 City Selection")

cities_input = st.text_area(
    "Enter CITY names only (comma or line separated)",
    placeholder="Delhi\nMumbai\nBengaluru\nChennai\nPanaji",
    height=120
)

st.divider()
st.header("📊 Weather Overview")

# =================================================
# MAIN ACTION
# =================================================
if st.button("🚀 Generate Dashboard"):

    # -----------------------------
    # Normalize input
    # -----------------------------
    cities = [
        c.strip()
        for c in cities_input.replace("\n", ",").split(",")
        if c.strip()
    ]

    if not cities:
        st.warning("Please enter at least one valid city name.")
        st.stop()

    # -----------------------------
    # Fetch weather data
    # -----------------------------
    weather_results = []

    with st.spinner("🌐 Fetching real-time weather data..."):
        for city in cities:
            data = fetch_weather(city)
            if "error" in data:
                st.error(f"Failed to fetch weather for {city}")
                st.stop()
            weather_results.append(data)

    # -----------------------------
    # Create DataFrame (df EXISTS HERE)
    # -----------------------------
    df = pd.DataFrame(weather_results)

    # -----------------------------
    # City filter (UI)
    # -----------------------------
    selected_cities = st.multiselect(
        "Select cities to compare",
        options=df["city"].tolist(),
        default=df["city"].tolist()
    )

    df = df[df["city"].isin(selected_cities)]

    if df.empty:
        st.warning("Please select at least one city.")
        st.stop()

    # =================================================
    # KPI ROW
    # =================================================
    k1, k2, k3, k4 = st.columns(4)

    k1.metric("🌡️ Avg Temp (°C)", round(df["temperature"].mean(), 1))
    k2.metric("🔥 Max Temp (°C)", round(df["temperature"].max(), 1))
    k3.metric("💧 Avg Humidity (%)", round(df["humidity"].mean(), 1))
    k4.metric("🌬️ Avg Wind (m/s)", round(df["wind_speed"].mean(), 1))

    st.divider()

    # =================================================
    # MAIN CHART
    # =================================================
    st.subheader("🌡️ Temperature Comparison")

    fig_temp = px.bar(
        df,
        x="city",
        y="temperature",
        color="city",
        text="temperature",
        title="Current Temperature by City",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig_temp.update_layout(
        height=380,
        showlegend=False,
        yaxis_title="Temperature (°C)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig_temp, use_container_width=True)

    st.divider()

    # =================================================
    # SECONDARY CHARTS
    # =================================================
    st.subheader("📈 Detailed Weather Insights")

    col1, col2 = st.columns(2)

    with col1:
        fig_humidity = px.bar(
            df,
            x="city",
            y="humidity",
            color="city",
            title="💧 Humidity (%)",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_humidity.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig_humidity, use_container_width=True)

    with col2:
        fig_wind = px.bar(
            df,
            x="city",
            y="wind_speed",
            color="city",
            title="🌬 Wind Speed (m/s)",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_wind.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig_wind, use_container_width=True)

    # =================================================
    # AI SUMMARY (STRUCTURED & SAFE)
    # =================================================
    st.divider()
    st.subheader("🧠 AI-Generated City-wise Weather Summary")

    # LLM → interpretation only
    with st.spinner("✍️ Generating professional interpretation..."):
        response = content_agent.run(
            f"""
            Generate short, professional interpretations of weather conditions.
            One sentence per city. No data repetition.

            Data:
            {df.to_dict(orient="records")}
            """
        )
        ai_text = clean_text(response.content)

    # Python → structure (GUARANTEED)
    for _, row in df.iterrows():
        st.markdown(f"### 📍 {row['city']}")
        st.markdown(
            f"""
            - **Temperature:** {row['temperature']} °C  
            - **Weather:** {row['condition']}  
            - **Humidity:** {row['humidity']} %  
            - **Wind Speed:** {row['wind_speed']} m/s  
            """
        )

    # =================================================
    # RAW DATA TABLE
    # =================================================
    st.divider()
    st.subheader("📋 Raw Weather Data")

    display_df = df[
        ["city", "temperature", "humidity", "wind_speed", "condition"]
    ].copy()

    display_df.columns = [
        "City",
        "Temperature (°C)",
        "Humidity (%)",
        "Wind Speed (m/s)",
        "Condition"
    ]

    with st.expander("🔎 View & Download Raw Data"):
        st.dataframe(display_df, use_container_width=True, hide_index=True)

        st.download_button(
            "⬇️ Download CSV",
            data=display_df.to_csv(index=False).encode("utf-8"),
            file_name="weather_data.csv",
            mime="text/csv"
        )

    # =================================================
    # PDF GENERATION (AGENT ONLY)
    # =================================================
    pdf_path = generate_pdf(df, "weather_report.pdf")

    st.download_button(
        "📄 Download Professional PDF Report",
        data=open(pdf_path, "rb"),
        file_name="weather_report.pdf"
    )

    st.divider()
    st.caption("WeatherMind AI • Intelligent Weather Insights • © 2026")

